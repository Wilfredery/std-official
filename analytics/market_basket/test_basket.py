import pandas as pd
import pytest

import basket


def tickets(rows):
    return pd.DataFrame(rows, columns=["ticket", "item"])


@pytest.fixture(scope="module")
def cafe():
    return basket.sample_cafe()


@pytest.fixture(scope="module")
def pairs(cafe):
    return basket.pair_metrics(cafe)


def pair(pairs, a, b):
    row = pairs[((pairs.a == a) & (pairs.b == b)) | ((pairs.a == b) & (pairs.b == a))]
    assert len(row) == 1
    return row.iloc[0]


def test_metrics_on_a_tiny_basket():
    # 4 tickets: A+B twice, A alone, B+C once.
    raw = tickets([("1", "A"), ("1", "B"), ("2", "A"), ("2", "B"), ("3", "A"), ("4", "B"), ("4", "C")])
    p = basket.pair_metrics(raw).set_index(["a", "b"])
    ab = p.loc[("A", "B")]
    assert ab.tickets == 2
    assert ab.support == pytest.approx(2 / 4)
    assert ab.conf_a_b == pytest.approx(2 / 3)  # 2 of the 3 tickets with A
    assert ab.conf_b_a == pytest.approx(2 / 3)
    assert ab.lift == pytest.approx((2 / 3) / (3 / 4))  # confidence / support(B)
    assert ("A", "C") not in p.index  # never together: no row


def test_lift_is_confidence_over_support_of_the_other_item(cafe, pairs):
    """The spreadsheet formula: lift = confidence / support(B)."""
    n = cafe["ticket"].nunique()
    for r in pairs.itertuples():
        assert r.lift == pytest.approx(r.conf_a_b / (r.tickets_b / n))
        assert r.lift == pytest.approx(r.conf_b_a / (r.tickets_a / n))


def test_repeated_lines_count_once_per_ticket():
    raw = tickets([("1", "A"), ("1", "A"), ("1", "B")])
    assert basket.pair_metrics(raw).iloc[0].tickets == 1


def test_validate_rejects_missing_columns_and_empty():
    with pytest.raises(ValueError, match="item"):
        basket.validate(pd.DataFrame({"ticket": ["1"]}))
    with pytest.raises(ValueError, match="No rows"):
        basket.validate(tickets([(None, "A")]))


def test_min_support_drops_rare_pairs(pairs, cafe):
    kept = basket.pair_metrics(cafe, 0.01)
    assert (kept.support >= 0.01).all()
    assert len(kept) < len(pairs)
    assert kept["lift"].is_monotonic_decreasing


def test_sample_is_reproducible():
    a = basket.sample_cafe(seed=3, n_tickets=500)
    b = basket.sample_cafe(seed=3, n_tickets=500)
    pd.testing.assert_frame_equal(a, b)


def test_cafe_size(cafe):
    """The figures the blog post quotes about the café."""
    assert cafe["ticket"].nunique() == 36_000
    assert len(cafe) == 53_689
    assert cafe["price"].sum() == pytest.approx(233_529.25)
    assert cafe["date"].min() == pd.Timestamp("2025-11-01")
    assert cafe["date"].max() == pd.Timestamp("2026-10-31")
    tv = basket.ticket_values(cafe)
    assert tv.mean() == pytest.approx(6.49, abs=0.005)
    m = basket.basket_matrix(cafe)
    size = m.sum(axis=1)
    assert size.mean() == pytest.approx(1.49, abs=0.005)
    assert (size == 1).sum() == 22_878  # 64% of tickets
    assert (size >= 2).sum() == 13_122  # 36% of tickets


def test_item_counts(cafe):
    m = basket.basket_matrix(cafe)
    assert m["drip"].sum() == 9_762
    assert m["latte"].sum() == 8_259
    assert m["cappuccino"].sum() == 3_564
    assert m["cold_brew"].sum() == 5_220
    assert m["tea"].sum() == 2_370
    assert m["croissant"].sum() == 4_280
    assert m["sandwich"].sum() == 4_907
    assert m["parfait"].sum() == 317
    assert m["water"].sum() == 2_017
    assert m["bagel"].sum() == 3_541
    assert m["banana_bread"].sum() == 2_232


def test_pair_counts(pairs):
    assert len(pairs) == 78  # every one of the 13 x 12 / 2 pairs shows up at least once
    assert (pairs.support >= 0.01).sum() == 21
    assert ((pairs.support >= 0.01) & (pairs.lift > 1)).sum() == 9


def test_top_pairs_by_lift(cafe):
    top = basket.pair_metrics(cafe, 0.01).head(8)
    got = [(r.a, r.b, r.tickets, round(r.lift, 2)) for r in top.itertuples()]
    assert got == [
        ("banana_bread", "tea", 418, 2.84),
        ("sandwich", "water", 762, 2.77),
        ("cold_brew", "sandwich", 1_584, 2.23),
        ("cold_brew", "cookie", 724, 1.81),
        ("cappuccino", "croissant", 739, 1.74),
        ("cold_brew", "water", 411, 1.41),
        ("croissant", "latte", 1_294, 1.32),
        ("drip", "muffin", 1_537, 1.27),
    ]


def test_worked_example_latte_and_croissant(pairs):
    """The step-by-step spreadsheet example in the post."""
    r = pair(pairs, "latte", "croissant")
    assert r.tickets == 1_294 and r.tickets_a + r.tickets_b in (8_259 + 4_280,)
    assert r.support == pytest.approx(0.036, abs=0.0005)  # 1,294 / 36,000
    latte_to_croissant = 1_294 / 8_259
    assert latte_to_croissant == pytest.approx(0.157, abs=0.0005)
    assert 4_280 / 36_000 == pytest.approx(0.119, abs=0.0005)
    assert r.lift == pytest.approx(1.32, abs=0.005)
    assert r.conf_a_b == pytest.approx(0.302, abs=0.0005) or r.conf_b_a == pytest.approx(0.302, abs=0.0005)


def test_surprising_pair_cold_brew_and_sandwich(pairs):
    cb = pair(pairs, "cold_brew", "sandwich")
    assert cb.tickets == 1_584
    assert cb.support == pytest.approx(0.044, abs=0.0005)
    assert 1_584 / 5_220 == pytest.approx(0.303, abs=0.0005)  # cold brew -> sandwich
    assert cb.lift == pytest.approx(2.23, abs=0.005)
    drip = pair(pairs, "drip", "sandwich")
    assert drip.tickets == 702
    assert 702 / 9_762 == pytest.approx(0.072, abs=0.0005)  # drip -> sandwich
    assert 4_907 / 36_000 == pytest.approx(0.136, abs=0.0005)  # sandwich on any ticket
    assert drip.lift == pytest.approx(0.53, abs=0.005)


def test_confidence_is_not_lift(pairs):
    """Bagel tickets often have drip coffee, but no more than any other ticket."""
    r = pair(pairs, "bagel", "drip")
    assert r.tickets == 900
    assert 900 / 3_541 == pytest.approx(0.254, abs=0.0005)  # bagel -> drip
    assert 9_762 / 36_000 == pytest.approx(0.271, abs=0.0005)
    assert r.lift == pytest.approx(0.94, abs=0.005)


def test_low_support_noise(pairs):
    r = pair(pairs, "cold_brew", "parfait")
    assert r.tickets == 220
    assert r.support == pytest.approx(0.006, abs=0.0005)
    assert r.lift == pytest.approx(4.79, abs=0.005)
    assert r.lift > pair(pairs, "banana_bread", "tea").lift  # tops the ranking without the floor


def test_other_pairs_quoted(pairs):
    assert pair(pairs, "banana_bread", "tea").support == pytest.approx(0.012, abs=0.0005)
    assert pair(pairs, "sandwich", "water").support == pytest.approx(0.021, abs=0.0005)
    assert pair(pairs, "drip", "muffin").support == pytest.approx(0.043, abs=0.0005)
    assert pair(pairs, "drip", "muffin").conf_a_b == pytest.approx(0.157, abs=0.0005)  # drip -> muffin
    assert pair(pairs, "latte", "drip").tickets == 431
    assert pair(pairs, "latte", "drip").lift == pytest.approx(0.19, abs=0.005)
    assert pair(pairs, "cappuccino", "croissant").conf_a_b == pytest.approx(0.207, abs=0.0005)
    assert 418 / 2_370 == pytest.approx(0.176, abs=0.0005)  # tea -> banana bread
    # Sandwich tickets that carry water (16%) against all tickets that carry water (6%).
    sw = pair(pairs, "sandwich", "water")
    assert sw.tickets == 762 and sw.tickets_a + sw.tickets_b == 4_907 + 2_017
    assert round(762 / 4_907 * 100) == 16
    assert round(2_017 / 36_000 * 100) == 6


def test_food_attach(cafe):
    att = basket.food_attach(cafe)
    assert att.loc["cold_brew", "with_food"] == 2_843
    assert att.loc["cold_brew", "attach"] == pytest.approx(0.545, abs=0.0005)
    assert att.loc["tea", "attach"] == pytest.approx(0.413, abs=0.0005)
    assert att.loc["drip", "attach"] == pytest.approx(0.409, abs=0.0005)
    assert att.loc["latte", "attach"] == pytest.approx(0.383, abs=0.0005)
    assert att.loc["cappuccino", "attach"] == pytest.approx(0.375, abs=0.0005)
    assert att.loc["cappuccino", "with_food"] == 1_336
    assert basket.drink_ticket_attach(cafe) == pytest.approx(0.408, abs=0.0005)


def test_drink_and_food_ticket_values(cafe):
    m = basket.basket_matrix(cafe)
    tv = basket.ticket_values(cafe)
    has_drink = m[list(basket.DRINKS)].sum(axis=1) > 0
    has_food = m[list(basket.FOODS)].sum(axis=1) > 0
    assert has_drink.sum() == 27_316
    assert (~has_drink).sum() == 8_684
    assert (has_drink & has_food).sum() == 11_158
    assert (has_drink & ~has_food).sum() == 16_158
    assert tv[has_drink & has_food].mean() == pytest.approx(10.44, abs=0.005)
    assert tv[has_drink & ~has_food].mean() == pytest.approx(4.57, abs=0.005)


def test_latte_croissant_prompt_estimate(cafe):
    """If lattes added a croissant as often as cappuccinos do (20.7% vs 15.7%)."""
    m = basket.basket_matrix(cafe)
    latte, cap = m["latte"] == 1, m["cappuccino"] == 1
    rate_latte = (latte & (m["croissant"] == 1)).sum() / latte.sum()
    rate_cap = (cap & (m["croissant"] == 1)).sum() / cap.sum()
    extra = (rate_cap - rate_latte) * latte.sum()
    assert round(extra) == 419
    assert round(extra * basket.PRICES["croissant"], -1) == 1_650


def test_lift_grid_matches_pairs(cafe, pairs):
    grid = basket.lift_grid(cafe)
    assert grid.loc["cold_brew", "sandwich"] == pytest.approx(pair(pairs, "cold_brew", "sandwich").lift)
    assert grid.shape == (len(basket.DRINKS), len(basket.FOODS))
