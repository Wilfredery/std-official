import pytest

import break_even as be


@pytest.fixture(scope="module")
def bakery():
    return be.sample_bakery()


def test_contribution_margin_is_price_minus_variable_cost():
    p = be.Product("x", price=8.0, ingredients=2.2, other_variable=1.4, units=10)
    assert p.variable_cost == pytest.approx(3.6)
    assert p.cm == pytest.approx(4.4)
    assert p.cm_ratio == pytest.approx(0.55)


def test_break_even_is_where_revenue_equals_total_cost(bakery):
    u = bakery.break_even_units
    assert bakery.revenue_at(u) == pytest.approx(bakery.total_cost_at(u))
    assert bakery.revenue_at(u) == pytest.approx(bakery.break_even_revenue)
    assert bakery.break_even_units * bakery.avg_cm == pytest.approx(bakery.fixed_total)


def test_zero_profit_at_break_even_and_positive_above(bakery):
    assert bakery.revenue_at(bakery.break_even_units) - bakery.total_cost_at(bakery.break_even_units) == pytest.approx(0)
    assert bakery.profit > 0


def test_whole_units_rounds_up():
    assert be.whole_units(4370.16) == 4371
    assert be.whole_units(10.0) == 10


def test_bakery_totals(bakery):
    """Figures the blog post quotes: the business."""
    assert bakery.fixed_total == 14_250
    assert bakery.fixed_costs == {
        "rent": 4_200, "salaried_labor": 7_800, "equipment_loan": 1_150,
        "utilities_software": 600, "insurance": 350, "permits": 150,
    }
    assert bakery.units == 5_350
    assert bakery.revenue == 30_300
    assert bakery.variable_total == 12_855
    assert bakery.cm_total == 17_445
    assert bakery.profit == 3_195
    assert bakery.profit / bakery.revenue == pytest.approx(0.105, abs=0.0005)
    assert bakery.revenue / bakery.days_open == pytest.approx(1_165, abs=0.5)
    assert bakery.units / bakery.days_open == pytest.approx(206, abs=0.5)
    assert bakery.days_open == 26


def test_weighted_averages(bakery):
    assert bakery.avg_price == pytest.approx(5.66, abs=0.005)
    assert bakery.avg_variable_cost == pytest.approx(2.40, abs=0.005)
    assert bakery.avg_cm == pytest.approx(3.26, abs=0.005)
    assert bakery.cm_ratio == pytest.approx(0.576, abs=0.0005)
    assert bakery.avg_ticket == pytest.approx(11.33, abs=0.005)


def test_break_even_figures(bakery):
    assert be.whole_units(bakery.break_even_units) == 4_371
    assert round(bakery.break_even_revenue) == 24_751
    assert round(bakery.break_even_revenue_per_day) == 952
    assert round(bakery.break_even_units_per_day) == 168
    assert round(bakery.break_even_tickets_per_day) == 84
    assert bakery.margin_of_safety == pytest.approx(0.183, abs=0.0005)
    assert round(bakery.revenue - bakery.break_even_revenue) == 5_549


def test_target_profit_and_fixed_cost_weight(bakery):
    assert be.whole_units(bakery.units_for_profit(5_000)) == 5_904
    assert round(bakery.revenue_for_profit(5_000)) == 33_435
    assert bakery.units_for_profit(0) == pytest.approx(bakery.break_even_units)
    # Each extra dollar of fixed cost needs 1 / CM ratio dollars of sales.
    assert 1 / bakery.cm_ratio == pytest.approx(1.74, abs=0.005)


def test_product_margins(bakery):
    by = {p.key: p for p in bakery.products}
    assert by["bread"].cm == pytest.approx(4.40)
    assert by["bread"].cm_ratio == pytest.approx(0.55)
    assert by["pastries"].cm == pytest.approx(2.50)
    assert by["pastries"].cm_ratio == pytest.approx(0.556, abs=0.0005)
    assert by["coffee"].cm == pytest.approx(2.55)
    assert by["coffee"].cm_ratio == pytest.approx(0.6375)
    assert by["cakes"].cm == pytest.approx(24.0)
    assert by["cakes"].cm_ratio == pytest.approx(0.533, abs=0.0005)


def test_mix_shares(bakery):
    rows = {r["key"]: r for r in be.mix_table(bakery)}
    assert sum(float(r["unit_share"]) for r in rows.values()) == pytest.approx(1)
    assert sum(float(r["cm_share"]) for r in rows.values()) == pytest.approx(1)
    assert {k: round(float(r["unit_share"]) * 100) for k, r in rows.items()} == {
        "bread": 18, "pastries": 37, "coffee": 43, "cakes": 2}
    assert {k: round(float(r["cm_share"]) * 100) for k, r in rows.items()} == {
        "bread": 24, "pastries": 29, "coffee": 34, "cakes": 14}
    assert rows["cakes"]["cm_total"] == 2_400


def test_one_product_margin_gives_a_wrong_break_even(bakery):
    """Pricing the whole bakery with a single product's margin misses the real figure."""
    assert round(be.single_product_break_even_units(bakery, "bread")) == 3_239
    assert round(be.single_product_break_even_units(bakery, "pastries")) == 5_700
    assert round(be.single_product_break_even_units(bakery, "coffee")) == 5_588
    assert round(be.single_product_break_even_units(bakery, "cakes")) == 594


def test_bread_price_up_one_dollar(bakery):
    s = be.bread_price_up(bakery)
    assert round(s.break_even_revenue) == 24_208
    assert round(s.break_even_revenue - bakery.break_even_revenue) == -542
    assert s.profit == 4_145
    assert s.profit - bakery.profit == 950
    assert be.max_volume_loss_for_bread_price(bakery) == pytest.approx(0.185, abs=0.0005)
    assert int(950 * be.max_volume_loss_for_bread_price(bakery)) == 175


def test_rent_and_ingredient_increases(bakery):
    rent = be.rent_up(bakery)
    assert rent.fixed_total == 14_850
    assert round(rent.break_even_revenue) == 25_793
    assert round(rent.break_even_revenue - bakery.break_even_revenue) == 1_042
    assert be.whole_units(rent.break_even_units) == 4_555
    assert rent.profit == 2_595

    ing = be.ingredients_up(bakery)
    assert round(ing.break_even_revenue) == 25_880
    assert round(ing.break_even_revenue - bakery.break_even_revenue) == 1_130
    assert be.whole_units(ing.break_even_units) == 4_570

    both = be.ingredients_up(be.rent_up(bakery))
    assert round(both.break_even_revenue) == 26_970
    assert round(both.break_even_revenue - bakery.break_even_revenue) == 2_219
    assert both.margin_of_safety == pytest.approx(0.11, abs=0.0005)


def test_mix_shift_raises_break_even_units(bakery):
    s = be.fewer_cakes(bakery)
    assert s.units == bakery.units
    assert be.whole_units(s.break_even_units) == 4_597
    assert round(s.break_even_units - bakery.break_even_units) == 226
    assert s.profit == 2_337
    assert round(bakery.profit - s.profit) == 858
    assert s.margin_of_safety == pytest.approx(0.141, abs=0.0005)


def test_sensitivity_table_covers_every_scenario(bakery):
    s = be.sensitivity(bakery)
    assert tuple(s) == be.SCENARIOS
    assert s["base"]["delta"] == 0
    assert s["bread_price"]["delta"] < 0
    assert all(s[k]["delta"] > 0 for k in ("rent", "ingredients", "both"))


def test_charts_and_svg_export_build(bakery):
    import charts
    import export_svgs

    for name, (names, title_key) in export_svgs.FILES.items():
        for lang in names:
            fig = getattr(charts, name)(bakery, lang)
            svg = export_svgs.to_svg(fig, charts.LABELS[lang][title_key], export_svgs.describe(bakery, lang, name))
            charts.plt.close(fig)
            assert svg.startswith("<svg")
            assert 'width="960" height="560"' in svg
            assert "<title" in svg and "<desc" in svg
