import pandas as pd
import pytest

import cohorts


def payments(rows):
    return pd.DataFrame(rows, columns=["customer", "date", "amount"])


@pytest.fixture(scope="module")
def raw():
    return cohorts.sample_studio()


@pytest.fixture(scope="module")
def prepared(raw):
    return cohorts.prepare(raw)


@pytest.fixture(scope="module")
def tri(prepared):
    return cohorts.triangle(prepared)


JAN = cohorts.PROMO_COHORT


def test_prepare_builds_cohort_and_month_index():
    raw = payments([
        ("a", "2026-01-20", 50), ("a", "2026-02-20", 50), ("a", "2026-04-20", 50),
        ("b", "2026-02-03", 70), ("b", "2026-03-03", 70),
        ("c", "bad date", 10), ("c", "2026-02-01", -5),
    ])
    out = cohorts.prepare(raw)
    assert sorted(out["customer"].unique()) == ["a", "b"]
    a = out[out["customer"] == "a"]
    assert (a["cohort"] == pd.Timestamp("2026-01-01")).all()
    assert list(a["month"]) == [0, 1, 3]
    b = out[out["customer"] == "b"]
    assert (b["cohort"] == pd.Timestamp("2026-02-01")).all()
    assert list(b["month"]) == [0, 1]


def test_validate_rejects_missing_columns():
    with pytest.raises(ValueError, match="amount"):
        cohorts.validate(pd.DataFrame({"customer": ["a"], "date": ["2026-01-01"]}))


def test_triangle_shape_and_month_zero(tri):
    r = tri["retention"]
    assert r.shape == (12, 12)
    assert (r[0] == 1).all()
    # Cohort i has been observed for 11 - i months: the rest of the row is empty.
    for i, row in enumerate(r.index):
        assert r.loc[row].notna().sum() == 12 - i
    assert tri["members"].loc[cohorts.FIRST_COHORT, 11] == 34


def test_months_that_have_not_happened_stay_empty_and_quiet_months_are_zero():
    raw = payments([
        ("a", "2026-01-10", 50), ("a", "2026-02-10", 50),
        ("b", "2026-01-12", 50),
        ("c", "2026-03-05", 50),
    ])
    tri = cohorts.triangle(cohorts.prepare(raw))
    jan = pd.Timestamp("2026-01-01")
    assert tri["members"].loc[jan, 0] == 2
    assert tri["members"].loc[jan, 1] == 1
    assert tri["members"].loc[jan, 2] == 0  # observed, nobody paid
    assert pd.isna(tri["members"].loc[pd.Timestamp("2026-03-01"), 1])


def test_pooled_weights_by_cohort_size():
    raw = payments(
        [("a%d" % i, "2026-01-10", 50) for i in range(10)]
        + [("a%d" % i, "2026-02-10", 50) for i in range(5)]
        + [("b%d" % i, "2026-02-10", 50) for i in range(10)]
    )
    tri = cohorts.triangle(cohorts.prepare(raw))
    # Month 1 only exists for the January cohort (5 of 10); February has no month 1 yet.
    assert cohorts.pooled(tri)[1] == pytest.approx(0.5)
    assert cohorts.pooled(tri)[0] == 1


def test_sample_studio_totals(raw):
    """The business figures the blog post quotes."""
    assert len(raw) == 4_071
    assert raw["customer"].nunique() == 993
    assert raw["amount"].sum() == 281_479
    assert sorted(raw["amount"].unique()) == [49, 69, 99]
    assert raw["date"].max() <= cohorts.AS_OF


def test_january_promo_cohort(tri):
    members = tri["members"]
    assert members[0][JAN] == 196
    assert members[0][JAN] / members[0].sum() == pytest.approx(0.20, abs=0.005)
    r = tri["retention"].loc[JAN]
    assert members.loc[JAN, 0] - members.loc[JAN, 1] == 94
    assert r[1] == pytest.approx(0.52, abs=0.005)
    assert r[6] == pytest.approx(0.34, abs=0.005)
    assert r[9] == pytest.approx(0.32, abs=0.005)
    assert members.loc[JAN, 6] == 67
    assert r.notna().sum() == 10  # months 0 to 9


def test_regular_cohorts_retention(tri):
    avg = cohorts.pooled(tri, "members", exclude=(JAN,))
    assert avg[1] == pytest.approx(0.73, abs=0.005)
    assert avg[2] == pytest.approx(0.66, abs=0.005)
    assert avg[6] == pytest.approx(0.51, abs=0.005)
    assert avg[11] == pytest.approx(0.47, abs=0.005)
    r1 = tri["retention"][1].drop(index=JAN)
    assert r1.min() == pytest.approx(0.67, abs=0.005)
    assert r1.max() == pytest.approx(0.85, abs=0.005)
    # The oldest cohorts end at 47% (Nov, month 11) and 48% (Dec, month 10).
    assert tri["retention"].loc[cohorts.FIRST_COHORT, 11] == pytest.approx(0.47, abs=0.005)
    assert tri["retention"].iloc[1, 10] == pytest.approx(0.48, abs=0.005)


def test_first_renewal_loses_more_than_the_next_five_months(tri):
    avg = cohorts.pooled(tri, "members", exclude=(JAN,))
    first = 1 - avg[1]
    next_five = avg[1] - avg[6]
    assert round(first * 100) == 27
    assert round(next_five * 100) == 22
    assert first > next_five


def test_january_vs_regular_gap(tri):
    avg = cohorts.pooled(tri, "members", exclude=(JAN,))
    jan = tri["retention"].loc[JAN]
    assert jan[1] < avg[1] - 0.15
    assert jan[6] < avg[6] - 0.15
    extra = tri["members"].loc[JAN, 0] * avg[6] - tri["members"].loc[JAN, 6]
    assert round(extra) == 33
    per_member = tri["revenue"].loc[JAN, 6] / tri["members"].loc[JAN, 6]
    assert round(extra * per_member, -2) == 2_300


def test_revenue_retention_beats_member_retention(tri):
    members = cohorts.pooled(tri, "members", exclude=(JAN,))
    revenue = cohorts.pooled(tri, "revenue", exclude=(JAN,))
    assert members[6] == pytest.approx(0.51, abs=0.005)
    assert revenue[6] == pytest.approx(0.57, abs=0.005)
    assert (revenue.loc[1:6] > members.loc[1:6]).all()
    # Revenue per member among the cohorts that reached month 6 (Nov, Dec, Feb, Mar, Apr).
    six = [c for c in tri["members"].index if c != JAN and pd.notna(tri["members"].loc[c, 6])]
    assert len(six) == 5
    rev, mem = tri["revenue"].loc[six], tri["members"].loc[six]
    assert round(rev[0].sum() / mem[0].sum()) == 66
    assert round(rev[6].sum() / mem[6].sum()) == 73


def test_promo_cohort_picks_the_basic_plan_more_often(prepared):
    first = prepared[prepared["month"] == 0]
    jan = first.loc[first["cohort"] == JAN, "amount"]
    rest = first.loc[first["cohort"] != JAN, "amount"]
    assert (jan == 49).mean() == pytest.approx(0.64, abs=0.005)
    assert (rest == 49).mean() == pytest.approx(0.44, abs=0.005)


def test_summary_columns(tri):
    s = cohorts.summary(tri)
    assert list(s.columns) == ["size", "m1", "m3", "m6", "rev_m6"]
    assert s.loc[JAN, "size"] == 196
    assert s["size"].sum() == 993
