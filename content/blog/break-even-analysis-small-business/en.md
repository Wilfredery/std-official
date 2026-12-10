---
title: "Break-even analysis for small business: how to calculate your break-even point, with a bakery example"
description: "What the break-even point is, its formula, contribution margin and how to calculate it in Excel step by step, applied to a neighborhood bakery with $14,250 in monthly fixed costs and four products."
seoTitle: "Break-Even Analysis for Small Business: Excel Example"
seoDescription: "Learn how to calculate your break-even point in Excel with a bakery example: formula, contribution margin and what happens if rent or ingredients go up."
sources:
  - sbcs2026
  - blsBakers2026
  - blsSurvival2024
cta:
  title: "Want your sales and costs analyzed?"
  text: "Send us your sales and costs in Excel and we'll send back a free descriptive analysis of your monthly numbers within 3 business days."
  button: "Get your free analysis"
  href: "/free-analysis/"
---

Almost every business owner knows how much they sold yesterday. Far fewer know how much they *had to* sell to avoid losing money. Without that number, a good day and a bad day look too alike: you can't tell whether a full register covers the rent, the loan and the payroll.

Break-even analysis answers that question. It's the fourth post in our series on business intelligence analyses for small businesses. In the [first one, Pareto analysis](/en/blog/pareto-analysis-small-business/), we ranked products. In the [second, RFM analysis](/en/blog/rfm-analysis-small-business/), we ranked customers. In the [third, cohort analysis](/en/blog/cohort-analysis-small-business/), we measured how many of them stay. Now we look at the money: how much you have to sell before you start to profit.

We apply it to a business you'll find in any American neighborhood: a bakery with a coffee counter.

## What is break-even analysis (and the break-even formula)

The break-even point is the level of sales where your revenue equals your costs. Below it, you lose money. Above it, you make money. To calculate it, you split your costs into two types:

- **Fixed costs:** you pay them whether you sell a lot or a little. Rent, insurance, the oven loan, permits and salaried labor.
- **Variable costs:** they grow with every item you sell. Ingredients, packaging, card fees and counter hours.

That leads to the key concept, **contribution margin**: what's left of each sale after it pays its own variable cost. It's what "contributes" to paying your fixed costs and, once those are covered, to your profit.

The break-even formula uses three calculations:

- **Contribution margin** = price − variable cost per item.
- **Break-even point in items** = fixed costs ÷ contribution margin.
- **Break-even point in dollars** = fixed costs ÷ contribution margin ratio, which is the margin divided by the price.

## Why break-even analysis is worth doing

According to the U.S. Bureau of Labor Statistics (BLS), 34.7% of private-sector establishments born in March 2013 were still in operation in March 2023. The biggest drop came in the first year: the survival rate fell by 20.4 percentage points from 2013 to 2014. Knowing how much you need to sell doesn't guarantee survival, but it tells you early whether the business adds up.

Today the calculation matters even more. In the Federal Reserve Banks' Small Business Credit Survey, 77% of employer firms reported rising costs, tariff-related costs, or both as a financial challenge. And the most common reason firms sought financing was to meet operating expenses, at 56%.

When costs rise, your break-even point rises with them. Knowing it tells you how much cushion you have before you start losing money.

## Break-even analysis example: a neighborhood bakery

According to the BLS, there were 262,400 bakers in the U.S. in 2025, and employment is projected to grow 6% from 2025 to 2035, faster than average. About 10% are self-employed. Anyone who opens their own bakery faces the same math: plenty of fixed costs and margins that differ from one product to the next.

Picture a bakery with one location, open Tuesday through Sunday, about 26 days a month. It sells four things: artisan bread loaves, individual pastries, coffee and drinks, and custom cakes. In a typical month it sells 5,350 items and brings in $30,300, with an average ticket of $11.33 per sale, two items: say, a pastry and a coffee.

Its fixed costs add up to **$14,250 a month**:

- Rent for the storefront and kitchen: $4,200.
- Salaried labor, the head baker and the shop manager: $7,800.
- Loan for the ovens and display cases: $1,150.
- Base utilities, point of sale and internet: $600.
- Insurance: $350.
- Health permit and business license, spread over 12 months: $150.

Variable costs differ by product. An $8.00 loaf costs $3.60 in ingredients, packaging, card fees and counter hours. A $4.00 coffee costs $1.45.

The data is illustrative, but the structure is the one any business with a storefront has: restaurants, cafes, food trucks, gyms or shops.

## How to calculate the break-even point in Excel, step by step

You can do it in Excel or Google Sheets, with no macros. This is the break-even analysis in Excel for the bakery, in one spreadsheet.

1. **List your monthly fixed costs** in cells H2 to H7 and add them up in `H8`: `=SUM(H2:H7)`. It comes to $14,250. Include your own salary. If you leave it out, the break-even point comes out lower than the real one.
2. **Build the product table** in rows 2 to 5: product (A), price (B), variable cost per item (C) and items sold per month (D). Take the variable cost from your recipes and your invoices.
3. **Calculate each product's contribution margin.** In `E2` enter `=B2-C2` and in `F2` enter `=E2/B2` to see the percentage. Copy the formulas down. Bread leaves $4.40 per loaf, pastries $2.50, coffee $2.55 and a cake $24.00.
4. **Calculate the weighted averages** in row 6, which weigh each product by what you actually sell: in `D6`, `=SUM(D2:D5)`; in `B6`, `=SUMPRODUCT(B2:B5,D2:D5)/D6`; in `C6`, `=SUMPRODUCT(C2:C5,D2:D5)/D6`; in `E6`, `=B6-C6`; and in `F6`, `=E6/B6`. The average price is $5.66, the variable cost $2.40, the contribution margin $3.26 and its ratio 57.6%.
5. **Calculate the break-even point in items.** In `B9` enter `=ROUNDUP(H8/E6,0)`. For the bakery that's 4,371 items a month. It rounds up because 4,370.2 items isn't enough.
6. **Calculate the break-even point in dollars.** In `B10` enter `=H8/F6`. That's $24,751 a month, the same as multiplying the items by the average price.
7. **Turn it into a day.** With the days open in `B11` (26), `=B10/B11` in `B12` gives the daily break-even revenue: $952.
8. **Calculate the margin of safety** in `B13`: `=(SUMPRODUCT(B2:B5,D2:D5)-B10)/SUMPRODUCT(B2:B5,D2:D5)`. It's the share of your sales that can disappear before you start losing money.

### Break-even formula in Excel: in items and in sales dollars

For a single product, put fixed costs in `B2`, price in `B3` and variable cost per item in `B4`. The break-even point in items is `=ROUNDUP(B2/(B3-B4),0)`. The break-even point in money, which is the sales you need, is `=B2/((B3-B4)/B3)`: fixed costs divided by the contribution margin ratio. The ratio tells you how many cents of each sales dollar are left to pay fixed costs.

## Break-even for several products: weighted contribution margin

With more than one product, you can't use a single price. Use the mix of what you actually sell:

1. Calculate the contribution margin of each product (price minus variable cost).
2. Work out each product's share of total items sold.
3. Multiply each margin by its share and add them up. That's the weighted contribution margin (`SUMPRODUCT` does it in one step). For the bakery it's $3.26.
4. Divide the fixed costs by that margin: 14,250 ÷ 3.26 gives 4,371 items.
5. Split the total by mix to see how many of each. If loaves are 18% of items sold, that's about 787 loaves.

If the mix changes, the break-even point changes too, as the cakes-versus-coffee example below shows.

## How to make a break-even chart in Excel

1. In column A, list the items from 0 to 7,000 in steps of 500.
2. In column B, calculate revenue: `=A2*$B$6`, with the average price in `B6`.
3. In column C, calculate total cost: `=$H$8+A2*$C$6`, with the fixed costs in `H8` and the average variable cost in `C6`.
4. Select the three columns and choose Insert > Scatter > Scatter with Straight Lines. A line chart also works if the steps are even.
5. The point where revenue crosses total cost is your break-even point. To the left you lose money; to the right you earn it.

For the bakery we did the calculations in Python and the charts in matplotlib. The logic is exactly the same as in the spreadsheet.

## What the bakery found

The break-even point is **4,371 items and $24,751 a month**. That's $952 a day, about 168 items or 84 sales. Today the bakery sells an average of $1,165 and 206 items a day.

![Classic break-even chart: the revenue line and the total cost line cross at 4,371 items and $24,751 a month; before that point there is a loss, after it there is a profit; today the bakery sells 5,350 items and the profit is $3,195 a month, with fixed costs of $14,250](/images/blog/break-even-analysis-small-business/break-even-chart.svg "Illustrative data. The two lines cross at the break-even point.")

Three findings:

- **Profit is $3,195 a month, 10.5% of sales.** The first 4,371 items of the month cover the $14,250 in fixed costs. The ones after that, 979 this month, are profit.
- **The margin of safety is 18%.** Sales can fall $5,549 a month, 18% of what the bakery sells today, before it starts losing money. That's a thin cushion: a slow season or a new competitor can eat it.
- **Not every item is worth the same.** Using only the bread loaf, the math would say 3,239 loaves. Using only pastries, 5,700. Neither is the real figure, because the business sells a mix.

The second chart shows why the mix matters. It compares what share of items sold and what share of contribution margin each product brings.

![Horizontal bars per product showing the share of items sold and of total contribution margin: bread loaves, 18% of items and 24% of margin; pastries, 37% and 29%; coffee and drinks, 43% and 34%; and custom cakes, 2% and 14%](/images/blog/break-even-analysis-small-business/contribution-margin-by-product.svg "Illustrative data. Each product has two bars: its share of items sold and its share of contribution margin.")

Custom cakes are just 2% of items but bring in 14% of the contribution margin: $2,400 a month, at $24.00 per cake. Coffee is 43% of items and 34% of the margin. That's why a change in the mix moves the break-even point even when the total number of items stays the same. If customers buy 40 fewer cakes and 40 more coffees, the break-even point rises from 4,371 to 4,597 items, and profit falls from $3,195 to $2,337.

The last chart answers the question every owner asks: what if costs change?

![Horizontal bars with the monthly break-even revenue in each scenario: today, $24,751; with bread $1 more expensive, $24,208; with rent $600 higher, $25,793; with ingredients 10% more expensive, $25,880; and with rent and ingredients both up, $26,970](/images/blog/break-even-analysis-small-business/what-if-costs-change.svg "Illustrative data. The dashed line marks today's break-even point.")

- **Raising bread by $1 lowers the break-even point by $542**, to $24,208. If nobody stops buying, profit rises $950 a month. The margin per loaf goes from $4.40 to $5.40, so the bakery can lose up to 18.5% of its loaves, about 175, and end up in the same place.
- **Rent $600 higher raises the break-even point by $1,042**, to $25,793. Every dollar of fixed cost needs $1.74 in sales, because only 57.6% of each sale goes toward paying fixed costs.
- **Ingredients 10% more expensive raise the break-even point by $1,130**, to $25,880, and to 4,570 items.
- **Both together raise it by $2,219**, to $26,970, and the margin of safety drops from 18% to 11%.

## What to do with the result

### Give the team a daily target

$952 and 84 sales a day is a number anyone can understand. Put it on the whiteboard in the kitchen. If at 2 p.m. you're already at $600, the day looks good. If you're at $300, there's still time to move something.

### Raise the price of what nobody argues about first

The bread loaf has loyal customers. Raising it $1 and watching how many leave is the cheapest test. The math above tells you how much you can lose before it stops paying off.

### Sell more of what leaves the most

A cake leaves $24.00, more than nine coffees. A coffee next to every pastry adds $2.55, with the lowest variable cost at the counter. Putting coffee next to the bread display is a mix decision, not a price decision.

### Calculate what you need to earn what you want

If the owner wants to earn $5,000 a month, the formula becomes (fixed costs + target) ÷ contribution margin: (14,250 + 5,000) ÷ 3.26 comes to about 5,904 items, or $33,435 a month. That's more than the bakery sells today, and it's information for deciding whether to open one more day, raise prices or cut costs.

### Recalculate before you sign anything

Before renewing the lease, buying another oven or hiring someone on a salary, change the fixed cost in the spreadsheet and look at the new break-even point. If there's no margin of safety, don't sign yet.

## Common mistakes

- **Putting every cost in one group.** If you treat rent as a cost that rises with sales, or ingredients as one that doesn't change, the result comes out wrong. Split fixed and variable before you calculate. Counter hours can be mixed: put them where they fit best.
- **Using a single price for everything.** With the margin of one bread loaf, the break-even point looks like 3,239 items, not 4,371. Always weight by what you sell of each product.
- **Leaving out your own salary.** If you work in the business and don't pay yourself, the break-even point comes out too low.
- **Assuming a price increase won't change sales.** Calculate how much volume you can lose, as we did with the bread, and test it on one product before raising everything.
- **Calculating it once.** Rent, ingredients and the product mix change. Recalculate every quarter or whenever a big cost changes.

## Frequently asked questions

### How do you calculate the break-even point of a business?

Add up your monthly fixed costs, calculate the contribution margin per item (price minus variable cost) and divide the fixed costs by that margin. The result is the number of items you must sell to avoid a loss. If you have several products, use the average margin weighted by what you sell of each.

### What is the break-even formula?

In items: fixed costs ÷ (price − variable cost). In dollars: fixed costs ÷ (contribution margin ÷ price). For the bakery, 14,250 ÷ 3.26 gives about 4,371 items, and 14,250 ÷ 0.5757 gives $24,751 a month.

### How can a bakery use fixed and variable costs for break-even analysis?

Split the costs first. Rent, fixed salaries, the oven loan and insurance are fixed. Ingredients, packaging and card fees are variable. Subtract the variable cost from the price to get the contribution margin per item, then divide the monthly fixed costs by it. In our bakery, $14,250 ÷ $3.26 gives 4,371 items a month.

### What is contribution margin?

It's what's left of a sale after paying its variable cost. An $8.00 loaf with a $3.60 variable cost leaves a contribution margin of $4.40. That money pays the fixed costs, and what's left over is profit.

### Can you do a break-even analysis in Excel or Google Sheets?

Yes, with simple formulas: `SUM`, `SUMPRODUCT` and `ROUNDUP`. They work the same in Google Sheets. The steps above work in both tools, and you can copy the sheet to test scenarios like higher rent.

## What's next in the series

Break-even analysis looks at the numbers of the whole business. The next post goes down to the ticket: [market basket analysis](/en/blog/market-basket-analysis-small-business/) shows which products are bought together and which ones are worth placing side by side. It's the last post in this series on business intelligence for small businesses.

If your costs and sales aren't in one place yet, start with our [business intelligence guide for small businesses](/en/blog/business-intelligence-small-business/).

## Your next step

Write down this month's fixed costs today, along with the price and variable cost of your three best-selling products. With that, in half an hour you'll have your first break-even point in Excel and you'll know how much you need to sell per day.

If you want the calculation to update itself with your sales and to warn you when the margin of safety drops, ShineTechData can build it with you. Take a look at our [data analysis](/en/services/data-analysis/) service.
