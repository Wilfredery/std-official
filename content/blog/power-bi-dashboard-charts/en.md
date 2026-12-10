---
title: "5 charts every Power BI dashboard needs (and what each one is worth to your business)"
description: "The five Power BI charts that drive the most decisions in a small business: KPI cards, a line against last year, category bars, a waterfall and a scatter chart. The question each one answers and how to build it, with an auto parts store example."
seoTitle: "5 Essential Charts for Your Power BI Dashboard"
seoDescription: "KPI cards, line, bar, waterfall and scatter charts: the business question each Power BI chart answers and how to build it, with a real small business example."
sources:
  - powerBiVisualsOverview
  - powerBiKpi
  - powerBiWaterfall
cta:
  title: "Want to see these five charts with your own numbers?"
  text: "Send us your sales spreadsheet and we'll send back a free descriptive analysis within 3 business days. You'll know which charts are worth putting on your dashboard before you build it."
  button: "Get your free analysis"
  href: "/free-analysis/"
---

Power BI ships with dozens of visuals, and the temptation with a first dashboard is to use a lot of them. The result is usually a colorful screen nobody knows how to read. A good dashboard isn't measured by how many charts it has, but by how many decisions it helps you make.

In this guide we picked the five charts that give a small business the most value. For each one you'll see the business question it answers, an example with data and how to build it in Power BI. The example is an auto parts store that sells about $48,600 a month; the data is illustrative, but the reasoning works for any business.

## 1. KPI cards: are we on track this month?

![Three November KPI cards: sales of $48,600, 8% over the goal; gross margin of 34%, 2 points under the 36% goal; average ticket of $62.39, 5% higher than last year](/images/blog/power-bi-dashboard-charts/kpi-cards.svg "Three numbers, each with its goal and its trend.")

**The question it answers:** whether the business is doing well or badly right now, in five seconds and without reading a table.

They go at the top of the dashboard, because they're the first thing the owner looks at. The difference between a plain card and a KPI is the comparison: a number on its own ($48,600) says nothing; the same number against a goal does. Power BI's KPI visual asks for exactly that: a base value, a target and a trend axis, usually the month.

**What it's worth to your business:** in the example, sales beat the goal by 8% and the first reaction would be to celebrate. But the card next to it shows gross margin dropped to 34% and has been falling all year. The store is selling more, but each sale keeps less. Without that second card, the problem would have shown up months later, in the income statement.

**How to build it:** use the **KPI** visual with your sales measure as the value, the month as the trend axis and the goal as the target. Pick three to five indicators, no more. If everything is a priority, nothing is.

## 2. Line chart: are we growing, or is it just the season?

![Line chart of monthly sales in 2026 and 2025, January to November. 2026 is ahead every month except July, which is down 6.9% from 2025](/images/blog/power-bi-dashboard-charts/monthly-sales-vs-last-year.svg "Comparing against the same month last year removes the seasonal effect.")

**The question it answers:** whether the business is really growing or just in its best season.

Almost every business has good and bad months because of the season. If you compare November with October, you can't tell whether you went up on your own merit or because November always sells more. The line for last year fixes that: it shows the same month, with the same season.

**What it's worth to your business:** the example store grows in almost every month, but July came in 6.9% below last year. That point is the question to ask: did a category run out of stock, did an employee leave, did a competitor open nearby? A twelve-month table hides it; the line points right at it.

**How to build it:** use a **line chart** with the month on the X axis, sales on the Y axis and the year in the legend. A last-year sales measure with `SAMEPERIODLASTYEAR` does the same job if you have a date table.

## 3. Horizontal bars: what sells the most?

![Horizontal bars of November sales by category, largest first: oil and filters $11,800, brakes $9,400, batteries $8,100, tires $7,300, electrical $5,600, accessories $3,900 and tools $2,500](/images/blog/power-bi-dashboard-charts/sales-by-category.svg "Sorted largest first, the top two categories make 44% of sales.")

**The question it answers:** where your sales are concentrated, by product, category, salesperson, location or customer.

It's the simplest chart and one of the most useful. Horizontal bars let you read long names without rotating them, and sorted largest first they show the ranking with no effort. It's the visual version of Pareto analysis: in almost every business, a few categories make most of the sales.

**What it's worth to your business:** oil and filters plus brakes add up to 44% of the store's sales. Those two categories can never run out of stock, and they're the first place to negotiate better prices with suppliers. To take this analysis further, see our [step-by-step guide to Pareto analysis and ABC classification](/en/blog/pareto-analysis-small-business/).

**How to build it:** use a **clustered bar chart**, put the category on the Y axis and sales on the X axis, and sort by sales, largest first, from the visual's more options menu. Turn on data labels so nobody has to guess the amounts.

## 4. Waterfall chart: where does the money go?

![November waterfall chart: sales of $48,600, minus cost of goods $32,094, payroll $7,800, rent $3,200 and other expenses $2,100, for a profit of $3,406](/images/blog/power-bi-dashboard-charts/sales-to-profit-waterfall.svg "Each blue bar is a cost that takes a share of sales.")

**The question it answers:** why sales don't turn into profit, and which cost weighs the most.

A waterfall chart shows a running total as values are added and subtracted. Microsoft recommends it for showing changes in a measure over time or across categories, and for auditing what makes up a total. It's the clearest way to show someone without an accounting background how you get from what comes in to what's left.

**What it's worth to your business:** out of every $100 the store sells, about $66 goes to merchandise, $16 to payroll, $7 to rent and $4 to other expenses. About $7 is left as profit. Seen this way, the lever is obvious: winning back the two margin points lost this year would add about $970 a month, nearly 30% more profit, without selling a single extra part.

**How to build it:** use the **Waterfall** visual with the line item (sales, cost of goods, payroll…) as the category and the amount on the Y axis, with costs as negative values. It also works to explain the difference between two months: how much each category added to the rise or the drop.

## 5. Scatter chart: which products really make you money?

![Scatter chart with November sales on the horizontal axis and gross margin on the vertical axis. Brakes sells a lot and keeps 40%; oil and filters sells more but keeps 32%; batteries and tires sell well at 24% and 20%; accessories, tools and electrical keep over 40% but sell little](/images/blog/power-bi-dashboard-charts/sales-vs-margin-categories.svg "The dashed horizontal line is the store's average margin.")

**The question it answers:** which products or categories to push, which to review and which to watch, by crossing what they sell with what they keep.

The bar chart tells you what sells most. The scatter chart adds the second half of the story: margin. Each dot is a category (or a product, or a customer), and its position tells you which group it falls into.

**What it's worth to your business:** here's the explanation for the red card at the top. Tires and batteries are almost a third of sales, but they keep 20% and 24%, well under the average: they're what drags the overall margin down, and the first place to review prices and discounts. Accessories keeps 55% but sells little: putting it next to the register or suggesting it with every oil change raises margin without touching prices. Brakes sits in the best quadrant, selling a lot and keeping a lot, and deserves the best spot in the store.

**How to build it:** use the **scatter chart** with sales on the X axis, margin on the Y axis and the category in Values. Add an average line from the visual's analytics pane to split the quadrants.

## A chart worth avoiding: the pie with many slices

Microsoft recommends pie and donut charts for showing parts of a whole when there are only a few categories. With seven or more similar slices, the eye can't compare the angles and the chart becomes decoration. If you want to show how sales are split, sorted bars like chart 3 read much faster.

## How to lay them out on one page

1. **KPI cards at the top.** They answer "how are we doing?" before the reader looks down.
2. **The line against last year in the middle.** It gives the context of the trend.
3. **Bars and waterfall side by side at the bottom.** They explain where sales come from and where the money goes.
4. **The scatter chart on a second page** for margin analysis, with a month slicer.

Add a date slicer so every chart filters together, and use the same color for the same thing across the whole report: if purple means sales in one chart, it should mean sales in all of them.

If your data still lives in spreadsheets someone updates by hand, start with our guide to [building an Excel dashboard that refreshes itself and knowing when to move to Power BI](/en/blog/excel-dashboard-auto-refresh-power-bi/). And if you'd rather have help defining your indicators and building the report, see our [business intelligence](/en/services/business-intelligence/) service.

## Frequently asked questions

### Which Power BI visual is best for showing total sales at the top of a report?

Use a card for a plain total, such as $48,600 in sales. If you also want to show the goal and the trend, use the KPI visual instead: it takes a value, a target and a trend axis, usually the month. Place it at the top of the page so it's the first thing people read.

### What charts can a business dashboard display?

The most useful ones for a small business are KPI cards, a line chart for trends, bar charts to rank products or customers, a waterfall chart to show where money goes and a scatter chart to compare sales with margin. Power BI also offers tables, maps and pie charts, but you rarely need them.

### How many visuals should a Power BI dashboard have?

There's no official limit, but fewer reads better. As a rule of thumb, use three to five KPI cards and no more than five to eight charts per page. If a chart doesn't help someone make a decision, remove it. Move the extra detail to a second page with a slicer.

### Which tools are trustworthy for making a pie chart?

Choose a tool that draws from your own data, such as Power BI, Excel or Google's Data Studio, so the numbers aren't retyped by hand. Be careful with free online pie chart makers that ask you to upload sales data. And keep pie charts to a few slices: with seven or more, sorted bars are easier to read.
