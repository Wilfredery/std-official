"""Cohort analysis (retention by signup month) for a subscription business.

Pure data functions, no plotting: the blog SVG export builds on these, so the
numbers in the post always match the code.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

REQUIRED_COLUMNS = ("customer", "date", "amount")

# Fictional neighborhood fitness studio, one location, monthly memberships.
# Twelve signup cohorts: November 2025 to October 2026, tracked to the end of October.
AS_OF = pd.Timestamp("2026-10-31")
FIRST_COHORT = pd.Timestamp("2025-11-01")
N_COHORTS = 12
PROMO_COHORT = pd.Timestamp("2026-01-01")  # January promo: joining fee waived

# New members per cohort (Nov 2025 ... Oct 2026). January is the New Year rush.
SIGNUPS = (72, 58, 196, 84, 79, 76, 70, 64, 60, 66, 91, 77)

# Monthly dues per plan and how new members split across plans.
PLANS = {"basic": 49, "standard": 69, "unlimited": 99}
PLAN_MIX = {"regular": (0.45, 0.35, 0.20), "promo": (0.62, 0.28, 0.10)}

# Chance of cancelling before the next payment, by month since signup
# (0 -> 1, 1 -> 2, ...). The first renewal is the big drop.
HAZARD = {
    "regular": (0.24, 0.10, 0.07, 0.05, 0.04, 0.04, 0.03, 0.03, 0.03, 0.03, 0.03),
    "promo": (0.46, 0.17, 0.10, 0.07, 0.05, 0.04, 0.04, 0.03, 0.03, 0.03, 0.03),
}
# Basic members leave faster than unlimited ones.
PLAN_RISK = {"basic": 1.25, "standard": 1.0, "unlimited": 0.6}
# Monthly chance that a member who stays moves up one plan.
UPGRADE = {"basic": 0.04, "standard": 0.03}
_NEXT_PLAN = {"basic": "standard", "standard": "unlimited"}


def cohort_months() -> list[pd.Timestamp]:
    return [FIRST_COHORT + pd.DateOffset(months=i) for i in range(N_COHORTS)]


def sample_studio(seed: int = 7) -> pd.DataFrame:
    """Illustrative payments table: one row per monthly membership payment."""
    rng = np.random.default_rng(seed)
    rows = []
    customer = 0
    plans = list(PLANS)
    for start, size in zip(cohort_months(), SIGNUPS):
        kind = "promo" if start == PROMO_COHORT else "regular"
        observed = (AS_OF.year - start.year) * 12 + AS_OF.month - start.month  # last month index seen
        for _ in range(size):
            customer += 1
            plan = str(rng.choice(plans, p=PLAN_MIX[kind]))
            billing_day = int(rng.integers(1, 29))
            for m in range(observed + 1):
                rows.append(
                    {
                        "customer": f"M{customer:04d}",
                        "date": start + pd.DateOffset(months=m, days=billing_day - 1),
                        "amount": PLANS[plan],
                    }
                )
                if m == observed or m >= len(HAZARD[kind]):
                    break
                if rng.random() < min(HAZARD[kind][m] * PLAN_RISK[plan], 0.95):
                    break
                if plan in UPGRADE and rng.random() < UPGRADE[plan]:
                    plan = _NEXT_PLAN[plan]
    return pd.DataFrame(rows).sort_values(["date", "customer"], ignore_index=True)


def validate(df: pd.DataFrame) -> pd.DataFrame:
    """Check a payments table and return a clean copy (raises ValueError)."""
    missing = [c for c in REQUIRED_COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"Missing column(s): {', '.join(missing)}")
    out = df.copy()
    out["date"] = pd.to_datetime(out["date"], errors="coerce")
    out["amount"] = pd.to_numeric(out["amount"], errors="coerce")
    out = out.loc[out["date"].notna() & out["amount"].notna() & (out["amount"] > 0)]
    if out.empty:
        raise ValueError("No rows with a valid date and a positive amount")
    return out


def prepare(payments: pd.DataFrame) -> pd.DataFrame:
    """Add each payment's cohort (month of the customer's first payment) and month index.

    Same helper columns the spreadsheet steps build: first payment per
    customer (MINIFS), cohort month, and whole months since the cohort month.
    """
    out = validate(payments)
    out["first_payment"] = out.groupby("customer")["date"].transform("min")
    out["cohort"] = out["first_payment"].dt.to_period("M").dt.to_timestamp()
    pay_month = out["date"].dt.to_period("M")
    cohort_month = out["first_payment"].dt.to_period("M")
    out["month"] = [d.n for d in (pay_month - cohort_month)]
    return out


def triangle(prepared: pd.DataFrame) -> dict[str, pd.DataFrame]:
    """Cohort x month tables: members, revenue and both as a share of month 0.

    Cells that have not happened yet are NaN, so the table is a triangle.
    """
    members = prepared.groupby(["cohort", "month"])["customer"].nunique().unstack("month")
    revenue = prepared.groupby(["cohort", "month"])["amount"].sum().unstack("month")
    # Months a cohort has lived through; a month nobody paid in counts as 0, not "unknown".
    last = prepared["date"].max().to_period("M")
    age = pd.Series({c: (last - c.to_period("M")).n for c in members.index})
    months = range(int(age.max()) + 1)
    members, revenue = members.reindex(columns=months), revenue.reindex(columns=months)
    happened = pd.DataFrame({m: age >= m for m in members.columns})
    members = members.where(happened, np.nan).where(~happened | members.notna(), 0)
    revenue = revenue.where(happened, np.nan).where(~happened | revenue.notna(), 0)
    return {
        "members": members,
        "revenue": revenue,
        "retention": members.div(members[0], axis=0),
        "revenue_retention": revenue.div(revenue[0], axis=0),
    }


def pooled(tri: dict[str, pd.DataFrame], key: str = "members", exclude: tuple[pd.Timestamp, ...] = ()) -> pd.Series:
    """Retention by month across cohorts, weighted by size.

    For each month only the cohorts that have reached it count, so the curve
    is never pulled down by months that have not happened yet.
    """
    table = tri[key].drop(index=list(exclude))
    size = tri[key][0].drop(index=list(exclude))
    seen = table.notna()
    return table.sum().div(seen.mul(size, axis=0).sum())


def summary(tri: dict[str, pd.DataFrame]) -> pd.DataFrame:
    """One row per cohort: size, retention at months 1, 3 and 6, revenue retention at 6."""
    r, rr = tri["retention"], tri["revenue_retention"]
    out = pd.DataFrame({"size": tri["members"][0].astype(int)})
    for m in (1, 3, 6):
        out[f"m{m}"] = r[m]
    out["rev_m6"] = rr[6]
    return out
