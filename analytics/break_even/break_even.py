"""Break-even analysis for a small bakery: fixed costs, contribution margin, product mix, what-ifs.

Pure functions, no plotting: the blog SVG export builds on these, so the numbers
in the post always match the code.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

# Fictional neighborhood bakery with a coffee counter, one location, one month.
DAYS_OPEN = 26  # Tuesday to Sunday, about 26 days a month
ITEMS_PER_TICKET = 2  # a typical sale: a pastry and a coffee

# Monthly fixed costs in dollars: they do not change with how much is sold.
FIXED_COSTS: dict[str, float] = {
    "rent": 4_200,  # storefront and kitchen lease
    "salaried_labor": 7_800,  # head baker and shop manager
    "equipment_loan": 1_150,  # ovens and display cases
    "utilities_software": 600,  # base utilities, point of sale, internet
    "insurance": 350,
    "permits": 150,  # health permit and business license, spread over 12 months
}


@dataclass(frozen=True)
class Product:
    key: str
    price: float
    ingredients: float  # per unit
    other_variable: float  # per unit: packaging, card fee, hourly counter hours
    units: int  # sold per month

    @property
    def variable_cost(self) -> float:
        return self.ingredients + self.other_variable

    @property
    def cm(self) -> float:
        """Contribution margin per unit = price - variable cost."""
        return self.price - self.variable_cost

    @property
    def cm_ratio(self) -> float:
        return self.cm / self.price


PRODUCTS: tuple[Product, ...] = (
    Product("bread", price=8.00, ingredients=2.20, other_variable=1.40, units=950),
    Product("pastries", price=4.50, ingredients=1.30, other_variable=0.70, units=2_000),
    Product("coffee", price=4.00, ingredients=0.75, other_variable=0.70, units=2_300),
    Product("cakes", price=45.00, ingredients=12.00, other_variable=9.00, units=100),
)


@dataclass(frozen=True)
class Business:
    fixed_costs: dict[str, float]
    products: tuple[Product, ...]
    days_open: int = DAYS_OPEN
    items_per_ticket: int = ITEMS_PER_TICKET

    @property
    def fixed_total(self) -> float:
        return sum(self.fixed_costs.values())

    @property
    def units(self) -> int:
        return sum(p.units for p in self.products)

    @property
    def revenue(self) -> float:
        return sum(p.price * p.units for p in self.products)

    @property
    def variable_total(self) -> float:
        return sum(p.variable_cost * p.units for p in self.products)

    @property
    def cm_total(self) -> float:
        return self.revenue - self.variable_total

    @property
    def profit(self) -> float:
        return self.cm_total - self.fixed_total

    @property
    def avg_price(self) -> float:
        """Weighted average price per item sold."""
        return self.revenue / self.units

    @property
    def avg_variable_cost(self) -> float:
        return self.variable_total / self.units

    @property
    def avg_cm(self) -> float:
        """Weighted contribution margin per item (Excel: SUMPRODUCT of CM and units / total units)."""
        return self.cm_total / self.units

    @property
    def cm_ratio(self) -> float:
        return self.cm_total / self.revenue

    @property
    def avg_ticket(self) -> float:
        return self.avg_price * self.items_per_ticket

    @property
    def break_even_units(self) -> float:
        """Fixed costs / contribution margin per item."""
        return self.fixed_total / self.avg_cm

    @property
    def break_even_revenue(self) -> float:
        """Fixed costs / contribution margin ratio."""
        return self.fixed_total / self.cm_ratio

    @property
    def break_even_units_per_day(self) -> float:
        return self.break_even_units / self.days_open

    @property
    def break_even_revenue_per_day(self) -> float:
        return self.break_even_revenue / self.days_open

    @property
    def break_even_tickets_per_day(self) -> float:
        return self.break_even_units_per_day / self.items_per_ticket

    @property
    def margin_of_safety(self) -> float:
        """Share of current revenue that can disappear before the bakery loses money."""
        return (self.revenue - self.break_even_revenue) / self.revenue

    def units_for_profit(self, target: float) -> float:
        """Items to sell in a month to earn `target` dollars: (fixed costs + target) / CM per item."""
        return (self.fixed_total + target) / self.avg_cm

    def revenue_for_profit(self, target: float) -> float:
        return (self.fixed_total + target) / self.cm_ratio

    def total_cost_at(self, units: float) -> float:
        """Total cost of selling `units` items at the current mix."""
        return self.fixed_total + self.avg_variable_cost * units

    def revenue_at(self, units: float) -> float:
        return self.avg_price * units


def sample_bakery() -> Business:
    return Business(fixed_costs=dict(FIXED_COSTS), products=PRODUCTS)


def whole_units(x: float) -> int:
    """Break-even in whole items (round up: 3,999.2 items means you need 4,000)."""
    return math.ceil(x)


# --- what-ifs -----------------------------------------------------------------

def bread_price_up(b: Business, dollars: float = 1.0) -> Business:
    return replace(b, products=tuple(
        replace(p, price=p.price + dollars) if p.key == "bread" else p for p in b.products))


def rent_up(b: Business, dollars: float = 600) -> Business:
    return replace(b, fixed_costs={**b.fixed_costs, "rent": b.fixed_costs["rent"] + dollars})


def ingredients_up(b: Business, pct: float = 0.10) -> Business:
    return replace(b, products=tuple(replace(p, ingredients=p.ingredients * (1 + pct)) for p in b.products))


def fewer_cakes(b: Business, cakes: int = 40) -> Business:
    """Mix shift: customers buy `cakes` fewer cakes and the same number of coffees instead."""
    def shift(p: Product) -> Product:
        if p.key == "cakes":
            return replace(p, units=p.units - cakes)
        if p.key == "coffee":
            return replace(p, units=p.units + cakes)
        return p
    return replace(b, products=tuple(shift(p) for p in b.products))


SCENARIOS = ("base", "bread_price", "rent", "ingredients", "both")


def scenario(b: Business, name: str) -> Business:
    return {
        "base": b,
        "bread_price": bread_price_up(b),
        "rent": rent_up(b),
        "ingredients": ingredients_up(b),
        "both": ingredients_up(rent_up(b)),
    }[name]


def sensitivity(b: Business) -> dict[str, dict[str, float]]:
    """Break-even revenue per month for each what-if, and its change against the base."""
    base = b.break_even_revenue
    out = {}
    for name in SCENARIOS:
        s = scenario(b, name)
        out[name] = {
            "break_even_revenue": s.break_even_revenue,
            "delta": s.break_even_revenue - base,
            "break_even_units": s.break_even_units,
            "profit": s.profit,
        }
    return out


def max_volume_loss_for_bread_price(b: Business, dollars: float = 1.0) -> float:
    """Share of bread loaves that can be lost before a +$dollars price rise stops paying off."""
    bread = next(p for p in b.products if p.key == "bread")
    return 1 - bread.cm / (bread.cm + dollars)


def single_product_break_even_units(b: Business, key: str) -> float:
    """Break-even if you (wrongly) price the whole business with one product's margin."""
    p = next(p for p in b.products if p.key == key)
    return b.fixed_total / p.cm


def mix_table(b: Business) -> list[dict[str, float | str]]:
    """Per product: units, share of units, contribution margin per unit, total CM and its share."""
    rows = []
    for p in b.products:
        rows.append({
            "key": p.key,
            "units": p.units,
            "unit_share": p.units / b.units,
            "cm": p.cm,
            "cm_ratio": p.cm_ratio,
            "cm_total": p.cm * p.units,
            "cm_share": p.cm * p.units / b.cm_total,
        })
    return rows
