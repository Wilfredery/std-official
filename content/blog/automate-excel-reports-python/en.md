---
title: "How to Automate an Excel Report with Python, Step by Step"
description: "Build the report you repeat every month just once: total by month, total by product and a chart, with short Python code explained in plain English. Includes a free notebook to practice."
seoTitle: "Automate Excel Reports with Python: Step by Step"
seoDescription: "Automate an Excel report with Python: totals by month, by product and a chart, with short code explained step by step. Free Google Colab notebook."
sources:
  - pandasGroupby
  - pandasExcelWriter
  - openpyxlBarCharts
cta:
  title: "Which report do you repeat every month?"
  text: "Send us that Excel file and we'll send back a free descriptive analysis of your data within 3 business days. It's a good way to see what's worth automating."
  button: "Get your free analysis"
  href: "/free-analysis/"
---

It's the first of the month. You open the sales file, add up each month, add up each product, make the chart, format it and send it. Next month, again. And the one after that.

There's something good about that work: it's always the same. And anything that's always the same, you can teach to the computer once. Eight lines of Python do the math, and a few more make the chart.

![Excel sheet with total sales for each month and, next to it, a bar chart from January to December](/images/blog/automate-excel-reports-python/automated-excel-report.svg "Illustration of the report we're going to create, with the example data.")

## What we're going to build

We start with a single file, `sales_full_year.xlsx`, with a coffee shop's sales: 1,460 rows with date, product, quantity and total. At the end we'll have `report.xlsx`, with:

- One sheet with the total for each month and its chart.
- One sheet with the total for each product.

If your sales are spread across several files, start by [combining your Excel files into one](/en/blog/combine-multiple-excel-files/) and come back here.

👉 **[Open the notebook in Google Colab](https://colab.research.google.com/github/Wilfredery/std-official/blob/master/analytics/automate_excel_report/automate_excel_report.ipynb)**. It opens in your browser, there's nothing to install, and it creates the practice file for you.

## Step 1: the math

This is the program that makes the report:

```python
import pandas as pd

sales = pd.read_excel("sales_full_year.xlsx")
sales["Month"] = sales["Date"].dt.strftime("%Y-%m")

by_month = sales.groupby("Month")["Total"].sum()
by_product = sales.groupby("Product")["Total"].sum()

with pd.ExcelWriter("report.xlsx") as workbook:
    by_month.to_excel(workbook, sheet_name="By month")
    by_product.to_excel(workbook, sheet_name="By product")
```

Imagine you're explaining it to a new coworker. You'd say this:

**"Open the sales file."**

```python
sales = pd.read_excel("sales_full_year.xlsx")
```

**"Next to each sale, write down which month it belongs to."** `"%Y-%m"` means "year-month". A sale from March 15 gets marked as `2026-03`.

```python
sales["Month"] = sales["Date"].dt.strftime("%Y-%m")
```

**"Now group by month and sum the total. Then do the same by product."** `groupby` makes little piles: one for each month, or one for each product. `sum` adds up what's in each pile. It's the same thing a PivotTable does.

```python
by_month = sales.groupby("Month")["Total"].sum()
by_product = sales.groupby("Product")["Total"].sum()
```

**"Save it in a new Excel file, each result on its own sheet."** `ExcelWriter` is a blank workbook. You add sheets to it and, when you're done, it saves itself.

```python
with pd.ExcelWriter("report.xlsx") as workbook:
    by_month.to_excel(workbook, sheet_name="By month")
    by_product.to_excel(workbook, sheet_name="By product")
```

That's already a report. If you don't need a chart, you can stop here.

## Step 2: the chart

To draw it we use `openpyxl`, another tool that knows how to work with Excel files. This block goes below the previous one:

```python
from openpyxl import load_workbook
from openpyxl.chart import BarChart, Reference

workbook = load_workbook("report.xlsx")
sheet = workbook["By month"]

numbers = Reference(sheet, min_col=2, min_row=2, max_row=sheet.max_row)
months = Reference(sheet, min_col=1, min_row=2, max_row=sheet.max_row)

chart = BarChart()
chart.title = "Sales by month"
chart.title.overlay = False
chart.add_data(numbers)
chart.set_categories(months)
chart.legend = None
chart.x_axis.delete = False
chart.y_axis.delete = False
chart.y_axis.scaling.min = 0
chart.varyColors = False

sheet.add_chart(chart, "D2")
workbook.save("report.xlsx")
```

It looks longer, but it only says three things:

1. **Where the data is.** `Reference` is like selecting cells with the mouse. The numbers are in column 2 and the months in column 1. We start at row 2 because row 1 is the header.
2. **What the chart looks like.** Bars, with a title. The `overlay`, `legend` and `delete` lines are finishing touches: the title doesn't cover the bars, there's no unnecessary legend, and both axes are visible. With `scaling.min = 0` the bars start at zero; without it, Excel cuts the axis and a small difference looks huge. And `varyColors = False` keeps every bar the same color.
3. **Where it goes.** In cell D2, next to the table.

It's a normal Excel chart. Whoever gets the file can change its color or size as usual.

## Step 3: make it easy to read

A detail people appreciate: seeing `14,061` instead of `14061`.

```python
for sheet in workbook:
    sheet.column_dimensions["A"].width = 14
    sheet.column_dimensions["B"].width = 14
    for cell in sheet["B"][1:]:
        cell.number_format = "#,##0"

workbook.save("report.xlsx")
```

In words: "on each sheet, make columns A and B wider, and add a thousands separator to every number in B". The `[1:]` skips the first cell, which is the header.

## Check it before you send it

An automated report can be wrong too, it just gets there faster. This check takes two seconds:

```python
print(sales["Total"].sum())
print(by_month.sum())
print(by_product.sum())
```

The three numbers have to match. In our example, all three are 160,770. If one is different, there are probably sales with no date or no product, and they were left out of the piles.

## How to use it every month

1. **Save the code** in a file called `report.py`, in the same folder as your Excel file. You need Python on your computer and, just once, to install the tools with `pip install pandas openpyxl`.
2. **Every month, replace the sales file** with the updated one, using the same name.
3. **Run** `python report.py` in the terminal, from that folder. The new report shows up next to it.

For the first two or three months, do it this way and compare it with your usual report. Once you trust the result, you can have the computer run it by itself: on Windows, with Task Scheduler; on a Mac, with `cron`. The computer has to be on at that time.

## Other questions you can ask

With the sales already loaded, each question is one line.

**Which was the best month?**

```python
by_month.idxmax()
```

**What sold the most in December?** First you keep only December, then you group.

```python
december = sales[sales["Month"] == "2026-12"]
december.groupby("Product")["Total"].sum()
```

**How did each product do, month by month?**

```python
sales.pivot_table(index="Month", columns="Product", values="Total", aggfunc="sum")
```

## The most common problems

### `Can only use .dt accessor with datetimelike values`

The dates in your Excel file are stored as text. Convert them before you get the month, and say what order they come in (here, month/day/year):

```python
sales["Date"] = pd.to_datetime(sales["Date"], format="%m/%d/%Y")
```

### `KeyError: 'Total'`

The column isn't called exactly that. It could be "Amount", or "Total" with a space at the end. Type `print(sales.columns)` to see the real names. In [how to read Excel in Python with pandas](/en/blog/read-excel-python-pandas/) we solve this and other errors.

### `PermissionError` when saving

You have `report.xlsx` open in Excel. Close it and run the program again.

## Frequently asked questions

### Do I need to have Excel installed?

Not to create the report: Python writes the file on its own. You only need it to open the file, and Google Sheets works too.

### Does Python change my original file?

No. The program only reads `sales_full_year.xlsx`. What it does replace every time is `report.xlsx`, so if you want to keep the old ones, rename them.

### Python or Power Query to automate reports?

If the report stays in Excel and you don't want code, use Power Query: we explain how in [an Excel dashboard that updates automatically](/en/blog/excel-dashboard-auto-refresh-power-bi/). Python makes sense when the data needs a lot of cleaning, or when the report is just one step in something longer.

### How much time does it save?

Do the math for your case: if building the report takes you two hours a month, that's 24 hours a year. Setting it up the first time takes a while too, so start with the report you repeat the most.

## Your next step

Pick a single report, the one that bores you the most, and try it with the notebook. If you then want it to run by itself, connected to your systems and without anyone having to remember, that's what we do in [process automation](/en/services/process-automation/).
