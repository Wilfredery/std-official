"""Market basket analysis (support, confidence, lift) for a small business.

Pure data functions, no plotting: the blog SVG export builds on these, so the
numbers in the post always match the code. Pairs only, plain pandas/numpy.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

REQUIRED_COLUMNS = ("ticket", "item")

# Fictional neighborhood café, one location, 12 months of point-of-sale tickets.
DRINKS = ("drip", "latte", "cappuccino", "cold_brew", "tea")
FOODS = ("croissant", "muffin", "bagel", "sandwich", "cookie", "banana_bread", "parfait")
OTHER = ("water",)
ITEMS = DRINKS + FOODS + OTHER

# Menu prices in US dollars (one unit of each item per ticket line).
PRICES = {
    "drip": 3.25, "latte": 5.25, "cappuccino": 4.75, "cold_brew": 4.95, "tea": 3.25,
    "croissant": 3.95, "muffin": 3.75, "bagel": 4.50, "sandwich": 7.50, "cookie": 2.75,
    "banana_bread": 3.50, "parfait": 5.25, "water": 2.25,
}

PERIOD_START = pd.Timestamp("2025-11-01")
PERIOD_END = pd.Timestamp("2026-10-31")
N_TICKETS = 36_000

# Chance that a ticket starts with each drink; "none" = food or water only.
_DRINK_MIX = {"drip": 0.25, "latte": 0.21, "cappuccino": 0.09, "cold_brew": 0.13, "tea": 0.06, "none": 0.26}

# Chance of adding each food, given the drink on the ticket.
_FOOD_GIVEN_DRINK = {
    #              croissant muffin  bagel  sandwich cookie  banana parfait
    "drip":       (0.060,   0.150,  0.090, 0.060,   0.050,  0.045, 0.003),
    "latte":      (0.150,   0.060,  0.040, 0.040,   0.050,  0.060, 0.005),
    "cappuccino": (0.200,   0.040,  0.030, 0.030,   0.040,  0.050, 0.005),
    "cold_brew":  (0.040,   0.040,  0.050, 0.300,   0.120,  0.060, 0.045),
    "tea":        (0.060,   0.090,  0.040, 0.020,   0.070,  0.180, 0.006),
}
# Food-only tickets: exactly one of these, by weight.
_FOOD_ONLY = (0.15, 0.22, 0.22, 0.26, 0.10, 0.05, 0.0)
_GROUP_SHARE = 0.07  # two drinks plus food, a coworker or family order
_WATER = 0.04
_WATER_WITH_SANDWICH = 0.16
_WEEKDAY_WEIGHT = (1.15, 1.15, 1.1, 1.1, 1.15, 0.9, 0.7)  # Monday first


def sample_cafe(seed: int = 7, n_tickets: int = N_TICKETS) -> pd.DataFrame:
    """Illustrative POS export: one row per ticket-item (ticket, date, item, price)."""
    rng = np.random.default_rng(seed)
    days = pd.date_range(PERIOD_START, PERIOD_END)
    weights = np.array([_WEEKDAY_WEIGHT[d.weekday()] for d in days])
    ticket_days = rng.choice(len(days), size=n_tickets, p=weights / weights.sum())
    ticket_days = np.sort(ticket_days)

    keys = list(_DRINK_MIX)
    probs = np.array(list(_DRINK_MIX.values()))
    drink_probs = probs[:-1] / probs[:-1].sum()
    rows = []
    for t in range(n_tickets):
        items: set[str] = set()
        if rng.random() < _GROUP_SHARE:
            drinks = list(rng.choice(DRINKS, size=2, p=drink_probs))
        else:
            pick = keys[rng.choice(len(keys), p=probs)]
            drinks = [] if pick == "none" else [pick]
        items.update(drinks)
        for d in drinks:
            for food, p in zip(FOODS, _FOOD_GIVEN_DRINK[d]):
                if rng.random() < p:
                    items.add(food)
        if not drinks:
            items.add(FOODS[rng.choice(len(FOODS), p=_FOOD_ONLY)])
        if rng.random() < (_WATER_WITH_SANDWICH if "sandwich" in items else _WATER):
            items.add("water")
        for item in sorted(items):
            rows.append((f"T{t + 1:05d}", days[ticket_days[t]], item, PRICES[item]))
    return pd.DataFrame(rows, columns=["ticket", "date", "item", "price"])


def validate(df: pd.DataFrame) -> pd.DataFrame:
    """Check a ticket-item table and return a clean copy (raises ValueError)."""
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing column(s): {', '.join(missing)}")
    out = df.dropna(subset=list(REQUIRED_COLUMNS)).drop_duplicates(subset=list(REQUIRED_COLUMNS))
    if out.empty:
        raise ValueError("No rows with a ticket and an item")
    return out


def basket_matrix(rows: pd.DataFrame) -> pd.DataFrame:
    """Ticket x item matrix of 0/1: did the ticket include the item?"""
    rows = validate(rows)
    return pd.crosstab(rows["ticket"], rows["item"]).clip(upper=1).astype(int)


def pair_metrics(rows: pd.DataFrame, min_support: float = 0.0) -> pd.DataFrame:
    """One row per unordered item pair with support, confidence and lift.

    support     = tickets with both / all tickets
    confidence  = tickets with both / tickets with A   (and the same for B -> A)
    lift        = confidence / support(B) = support(A and B) / (support(A) * support(B))
    Rows below `min_support` are dropped; sorted by lift.
    """
    m = basket_matrix(rows)
    n = len(m)
    counts = m.T.to_numpy() @ m.to_numpy()
    solo = np.diag(counts)
    names = list(m.columns)
    out = []
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            both = int(counts[i, j])
            if both == 0:
                continue
            out.append(
                {
                    "a": names[i], "b": names[j], "tickets": both,
                    "tickets_a": int(solo[i]), "tickets_b": int(solo[j]),
                    "support": both / n,
                    "conf_a_b": both / solo[i], "conf_b_a": both / solo[j],
                    "lift": both * n / (solo[i] * solo[j]),
                }
            )
    df = pd.DataFrame(out)
    df = df[df["support"] >= min_support]
    return df.sort_values(["lift", "tickets"], ascending=False, ignore_index=True)


def item_support(rows: pd.DataFrame) -> pd.Series:
    """Share of tickets that include each item."""
    m = basket_matrix(rows)
    return m.mean().sort_values(ascending=False)


def lift_grid(rows: pd.DataFrame, rows_items=DRINKS, cols_items=FOODS) -> pd.DataFrame:
    """Lift of every (row item, column item) pair as a matrix; NaN if never together."""
    pairs = pair_metrics(rows)
    lookup = {}
    for r in pairs.itertuples():
        lookup[(r.a, r.b)] = lookup[(r.b, r.a)] = r.lift
    return pd.DataFrame(
        [[lookup.get((a, b), np.nan) for b in cols_items] for a in rows_items],
        index=list(rows_items), columns=list(cols_items),
    )


def food_attach(rows: pd.DataFrame) -> pd.DataFrame:
    """Per drink: tickets with that drink, tickets that also have a food, attach rate."""
    m = basket_matrix(rows)
    has_food = m[[f for f in FOODS if f in m.columns]].sum(axis=1) > 0
    data = []
    for d in DRINKS:
        with_drink = m[d] == 1
        data.append({"drink": d, "tickets": int(with_drink.sum()),
                     "with_food": int((with_drink & has_food).sum())})
    out = pd.DataFrame(data).set_index("drink")
    out["attach"] = out["with_food"] / out["tickets"]
    return out


def drink_ticket_attach(rows: pd.DataFrame) -> float:
    """Share of tickets with at least one drink that also have at least one food."""
    m = basket_matrix(rows)
    has_drink = m[list(DRINKS)].sum(axis=1) > 0
    has_food = m[list(FOODS)].sum(axis=1) > 0
    return float((has_drink & has_food).sum() / has_drink.sum())


def ticket_values(rows: pd.DataFrame) -> pd.Series:
    """Ticket total in dollars (needs a price column)."""
    rows = validate(rows)
    return rows.groupby("ticket")["price"].sum()
