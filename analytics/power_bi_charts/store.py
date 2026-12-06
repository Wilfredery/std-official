"""Illustrative monthly numbers for an auto parts store, used by the Power BI charts post.

Every figure in the post comes from here, so the five charts agree with each other:
the KPI cards, the trend line, the category bars, the waterfall and the scatter.
"""

from __future__ import annotations

from dataclasses import dataclass

MONTHS = 11  # January to November

# Monthly sales in dollars.
SALES_2025 = [35_000, 34_100, 38_000, 39_600, 40_200, 41_000, 42_300, 40_800, 40_100, 42_000, 44_100]
SALES_2026 = [38_200, 36_900, 41_500, 42_800, 44_000, 43_100, 39_400, 41_200, 43_900, 45_700, 48_600]

# Gross margin and average ticket per month in 2026, January to October
# (November comes from the category data below).
MARGIN_2026 = [0.371, 0.368, 0.366, 0.362, 0.360, 0.357, 0.352, 0.349, 0.347, 0.344]
TICKET_2026 = [57.10, 56.80, 58.20, 58.90, 59.30, 59.00, 58.40, 59.80, 60.70, 61.50]

SALES_TARGET = 45_000  # November sales goal
MARGIN_TARGET = 0.36  # gross margin goal
TICKETS = 779  # November sales receipts
TICKET_LAST_YEAR = 59.40  # average ticket, November 2025

# November sales and gross margin by category.
CATEGORIES = {
    "oil": (11_800, 0.32),
    "brakes": (9_400, 0.40),
    "batteries": (8_100, 0.24),
    "tires": (7_300, 0.20),
    "electrical": (5_600, 0.41),
    "accessories": (3_900, 0.55),
    "tools": (2_500, 0.45),
}

# November operating expenses after the cost of goods.
EXPENSES = {"payroll": 7_800, "rent": 3_200, "other": 2_100}


@dataclass(frozen=True)
class November:
    sales: float
    gross_margin: float
    cogs: float
    profit: float
    ticket: float

    @property
    def margin_rate(self) -> float:
        return self.gross_margin / self.sales


def november() -> November:
    sales = sum(s for s, _ in CATEGORIES.values())
    assert sales == SALES_2026[-1], "category sales must add up to November sales"
    gross = sum(round(s * m) for s, m in CATEGORIES.values())
    profit = gross - sum(EXPENSES.values())
    return November(sales=sales, gross_margin=gross, cogs=sales - gross, profit=profit, ticket=sales / TICKETS)


def waterfall_steps() -> list[tuple[str, float]]:
    """(key, signed amount) from sales down to profit; the last step is the total."""
    n = november()
    return [
        ("sales", n.sales),
        ("cogs", -n.cogs),
        ("payroll", -EXPENSES["payroll"]),
        ("rent", -EXPENSES["rent"]),
        ("other", -EXPENSES["other"]),
        ("profit", n.profit),
    ]


if __name__ == "__main__":
    n = november()
    print(n, f"margin {n.margin_rate:.1%}")
    print("vs target", n.sales / SALES_TARGET - 1, "ticket vs LY", n.ticket / TICKET_LAST_YEAR - 1)
    print("Nov YoY", SALES_2026[-1] / SALES_2025[-1] - 1)
    print("YTD", sum(SALES_2026), sum(SALES_2025), sum(SALES_2026) / sum(SALES_2025) - 1)
    print("July YoY", SALES_2026[6] / SALES_2025[6] - 1)
