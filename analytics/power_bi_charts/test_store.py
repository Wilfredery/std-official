import pytest

import charts
import store


def test_categories_add_up_to_november_sales():
    assert sum(s for s, _ in store.CATEGORIES.values()) == store.SALES_2026[-1]


def test_waterfall_runs_from_sales_down_to_profit():
    steps = store.waterfall_steps()
    *changes, (last_key, profit) = steps
    assert last_key == "profit"
    assert sum(a for _, a in changes) == pytest.approx(profit)
    assert profit == store.november().profit


def test_numbers_quoted_in_the_post():
    n = store.november()
    assert (n.sales, n.cogs, n.profit) == (48_600, 32_094, 3_406)
    assert round(n.margin_rate, 2) == 0.34
    assert round(n.ticket, 2) == 62.39
    assert round(n.sales / store.SALES_TARGET - 1, 2) == 0.08
    assert round(store.SALES_2026[6] / store.SALES_2025[6] - 1, 3) == -0.069


def test_series_cover_every_month():
    for series in (store.SALES_2025, store.SALES_2026):
        assert len(series) == store.MONTHS
    assert len(store.MARGIN_2026) == len(store.TICKET_2026) == store.MONTHS - 1


@pytest.mark.parametrize("lang", ["es", "en"])
def test_money_format(lang):
    assert charts.money(48_600, lang) == {"es": "US$48.600", "en": "$48,600"}[lang]
    assert charts.money(62.3877, lang, 2) == {"es": "US$62,39", "en": "$62.39"}[lang]
