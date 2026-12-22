---
title: "How to Combine Multiple Excel Files Into One, Without Copy and Paste"
description: "Two ways to put all your reports into a single Excel file: Power Query, with no code, or nine lines of Python explained one by one. Includes a free notebook to practice."
seoTitle: "Combine Multiple Excel Files Into One: Step by Step"
seoDescription: "Combine multiple Excel files into one with Power Query or with 9 lines of Python explained in plain English. Includes a free Google Colab notebook."
sources:
  - excelCombineFolder
  - powerQueryCombineFiles
  - pandasConcat
cta:
  title: "Spending hours merging reports every month?"
  text: "Send us those Excel files and we'll send back a free descriptive analysis of your data within 3 business days, so you can see what they say together before you automate anything."
  button: "Get your free analysis"
  href: "/free-analysis/"
---

You have 12 sales files, one per month, and someone asks for the total for the year. You open January, copy, paste. You open February, copy, paste. By August you can't remember whether you pasted July once or twice.

There are two better ways: **Power Query**, which is already inside Excel and needs no code, and **Python**, which does it in nine lines. Here are both, in plain English.

![Twelve monthly Excel reports, January to December, combined into a single file with 1,460 rows](/images/blog/combine-multiple-excel-files/combine-excel-files.svg "The example in this article: 12 coffee shop reports and one file at the end.")

## Before you start: tidy up the folder

This applies to both methods and prevents most problems:

1. **Create a folder just for these files.** If there's another Excel file in there, it gets mixed in too.
2. **Check that the columns have the same names in every file.** If January says "Total" and February says "Amount", the computer sees two different things.
3. **Put the date in the file name**, like `sales_2026-01.xlsx`. The files sort themselves and you know which month is which.

## Option 1: combine Excel files with Power Query, no code

1. Open a blank Excel workbook and go to **Data > Get Data > From File > From Folder**.
2. Choose your folder. Excel shows you the list of files it found.
3. Click **Combine > Combine & Transform Data**.
4. Pick the sheet that has your data and click OK. You'll see all the rows together, with a column that tells you which file each one came from.
5. Click **Close & Load**. That's it: you have a single table.

The best part comes next month. Save the new file in the same folder, go to **Data > Refresh All**, and Excel repeats the steps for you.

One detail matters: Power Query uses [the first file in the list as its example](https://learn.microsoft.com/en-us/power-query/combine-files-overview) and treats the rest the same way. If a later file has a new column, it can be left out without any warning.

## Option 2: combine Excel files with Python

If you've never written code, this is a good first time. Here's the whole program:

```python
import pandas as pd
from glob import glob

files = sorted(glob("reports/*.xlsx"))

tables = []
for file in files:
    table = pd.read_excel(file)
    tables.append(table)

everything = pd.concat(tables)
everything.to_excel("sales_full_year.xlsx", index=False)
```

👉 **[Try it in Google Colab](https://colab.research.google.com/github/Wilfredery/std-official/blob/master/analytics/combine_excel/combine_excel_files.ipynb)**. It opens in your browser, there's nothing to install, and the notebook creates the 12 practice files for you.

### What each part does

Imagine that instead of files you have papers on a desk.

**Get the tools.** `pandas` knows how to read and write Excel. `glob` knows how to find files.

```python
import pandas as pd
from glob import glob
```

**Find the papers.** "Give me everything that ends in .xlsx inside the reports folder." The asterisk means "any name", and `sorted` puts them in order.

```python
files = sorted(glob("reports/*.xlsx"))
```

**Make a stack.** `tables = []` is the empty desk. Then, for each file: open it and put it on the stack. It doesn't matter if there are 3 or 300, the lines are the same.

```python
tables = []
for file in files:
    table = pd.read_excel(file)
    tables.append(table)
```

**Join the stack and save it.** `concat` puts one table below the other. `to_excel` saves the result. `index=False` just prevents an extra column of row numbers.

```python
everything = pd.concat(tables)
everything.to_excel("sales_full_year.xlsx", index=False)
```

Notice that the result is saved **outside** the `reports` folder. If you save it inside, next time it will be added to itself and you'll have everything twice.

### Check that nothing is missing

Ask how many rows you ended up with:

```python
print(len(everything))
```

In our example it's 1,460: 4 products times 365 days. Do the same math with your data, or compare one month's total with the original report.

If you want to know which file each row came from, add this line right after `pd.read_excel(file)`, with the same indentation:

```python
    table["File"] = file
```

### Now ask it a question

With everything together, finding out which product sold the most this year takes one line:

```python
everything.groupby("Product")["Total"].sum()
```

It reads almost the way you'd say it: "group by product and sum the total".

## Power Query or Python?

**Use Power Query if:**

- You don't want to touch code.
- The result is going to stay in Excel.
- Your files are already tidy and have the same columns.

**Use Python if:**

- The files are messy and need fixing before you join them.
- You want the work to keep going on its own: calculate, save, send.
- Your Excel doesn't have the "From Folder" option. In that case, Google Colab works from your browser.

If you're not sure, start with Power Query. Move to Python when you find yourself fixing the same thing by hand every month.

## The most common problems

### A column shows up twice, with gaps

One file calls it "Total" and another calls it "Amount". Python doesn't raise an error: it creates both columns and [leaves the missing values empty](https://pandas.pydata.org/docs/reference/api/pandas.concat.html). Give it the same name before you add it to the stack:

```python
table = table.rename(columns={"Amount": "Total"})
```

### The total is double what it should be

Each report probably has its own "TOTAL" row at the bottom, and you're adding it to the sales. Keep everything except that row:

```python
everything = everything[everything["Product"] != "TOTAL"]
```

### The columns are called `Unnamed`

The report has a title above the table. The fix is to say which row holds the headers. We explain it, along with other typical errors, in [how to read Excel in Python with pandas](/en/blog/read-excel-python-pandas/).

### You get an error, but the file is there

Close the files in Excel before you run the program. On Windows, while a file is open, Excel creates a hidden temporary file next to it that starts with `~$`, and Python tries to read that one too.

## Frequently asked questions

### How do I combine Excel files into one workbook with separate sheets?

If you want a single workbook with one sheet per file, use this after you create the `files` list:

```python
from pathlib import Path

with pd.ExcelWriter("workbook_by_month.xlsx") as workbook:
    for file in files:
        table = pd.read_excel(file)
        table.to_excel(workbook, sheet_name=Path(file).stem, index=False)
```

`Path(file).stem` is the file name without `.xlsx`, and it becomes the sheet name. Excel allows up to 31 characters there, so keep the names short.

### What if I have one file with many sheets?

Ask for all of them with `sheet_name=None` and join them just like before:

```python
sheets = pd.read_excel("workbook_by_month.xlsx", sheet_name=None)
everything = pd.concat(sheets.values())
```

### Is it a good idea to merge Excel files with a free online tool?

For files with nothing sensitive in them, it can work. But if they hold customers, prices or salaries, remember that you're uploading them to another company's server. Power Query does the same job on your computer without sending the file anywhere.

### Do I have to repeat all this every month?

No. In Power Query, you save the new file in the folder and refresh. In Python, you run the same program again.

## Your next step

Joining the files is half the job. The other half is a report that builds itself: see [how to automate an Excel report with Python](/en/blog/automate-excel-reports-python/) or, if you'd rather stay in Excel, [how to build an Excel dashboard that updates automatically](/en/blog/excel-dashboard-auto-refresh-power-bi/). And if someone at your company loses hours to this every month, it's a good candidate for [process automation](/en/services/process-automation/).
