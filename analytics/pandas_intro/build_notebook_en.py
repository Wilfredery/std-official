"""Builds the English notebook: intro_pandas_excel_en.ipynb.

Usage (from analytics/pandas_intro):
    python build_notebook_en.py intro_pandas_excel_en.ipynb
    python build_notebook_en.py /tmp/test.ipynb --with-solutions

--with-solutions fills the lab blanks with the solutions
(only to check that the notebook and its checks work).
"""
import sys
import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

WITH_SOLUTIONS = "--with-solutions" in sys.argv
OUTPUT = sys.argv[1]

COLAB_URL = (
    "https://colab.research.google.com/github/Wilfredery/std-official/blob/master/"
    "analytics/pandas_intro/intro_pandas_excel_en.ipynb"
)

START = "# ✏️ YOUR CODE HERE ↓"
END = "# ✏️ UP TO HERE ↑"

cells = []


def md(text):
    cells.append(new_markdown_cell(text.strip("\n")))


def code(text):
    cells.append(new_code_cell(text.strip("\n")))


# --------------------------------------------------------------------------
# Cover
# --------------------------------------------------------------------------
md(f'''
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)]({COLAB_URL})
''')

md(r'''
# Intro to pandas by reading Excel 🐼📊

This notebook takes you from zero to cleaning a "real life" Excel file with **pandas**.

**What you will learn**

1. pandas basics: `Series`, `DataFrame`, filtering, sorting, grouping.
2. How to read Excel with `pd.read_excel` and its most useful parameters.
3. **19 notes** on the most common things that go wrong when reading Excel in Python: symptom, cause and fix, each with code you can run.
4. A final recipe that puts it all together in a reusable function.
5. **Lab**: 8 challenges + 4 questions with a scoreboard so you can play with the code.

**Before you start**

- **In Google Colab** (recommended): nothing to install, pandas and openpyxl are already there. Use *File → Save a copy in Drive* to keep your lab answers.
- **On your computer:**

```bash
pip install pandas openpyxl jupyter
jupyter notebook intro_pandas_excel_en.ipynb
```

> Run the cells **in order** (Shift + Enter). The notebook creates its own Excel files in the `data/` folder, so there is nothing to download.
''')

code(r'''
import sys
import pandas as pd
import openpyxl

print("Python  :", sys.version.split()[0])
print("pandas  :", pd.__version__)
print("openpyxl:", openpyxl.__version__)
''')

md(r'''
> 📝 **About versions.** This notebook was tested with pandas 2.2 (the one in Colab) and pandas 3.x. Some messages differ: in pandas 3 text columns show as `str` (in pandas 2 as `object`), and "chained assignment" (note 16) warns differently.
''')

# --------------------------------------------------------------------------
# 1. Practice data
# --------------------------------------------------------------------------
md(r'''
## 1. Build a "messy" practice Excel file

Real Excel files are almost never clean: titles on top, merged cells, totals at the bottom, numbers stored as text…
The next cell creates `data/hardware_sales.xlsx` with **all of those problems on purpose**.

You don't need to understand this cell yet (it uses `openpyxl` to write the file). Just run it. If you like, open the file in Excel or Google Sheets to see it.
''')

code(r'''
import random
from datetime import date
from pathlib import Path

from openpyxl import Workbook

FOLDER = Path("data")
FOLDER.mkdir(exist_ok=True)
PATH = FOLDER / "hardware_sales.xlsx"

random.seed(42)

# code: (name, sale price, cost)
PRODUCTS = {
    101: ("16 oz Hammer", 450.00, 320.00),
    205: ("16 ft Tape Measure", 325.50, 210.00),
    37: ("Box of Screws", 180.00, 110.00),
    1250: ("Cordless Drill", 4850.00, 3600.00),
    88: ("3-inch Paintbrush", 95.00, 55.00),
    640: ("Gallon of Paint", 1250.00, 900.00),
}
BRANCHES = ["Downtown", "Northside", "Lakeview"]
# How people actually "type" each branch name (extra spaces, different casing)
VARIANTS = {
    "Downtown": ["Downtown", "downtown ", "DOWNTOWN"],
    "Northside": ["Northside", "Northside "],
    "Lakeview": ["Lakeview"],
}
SALESPEOPLE = ["Ana", "Mike", "Grace"]

# The "true" (clean) data. The lab uses it to check your answers.
TRUE_SALES = []
for i in range(30):
    day = 5 if i == 0 else 25 if i == 1 else random.randint(1, 28)
    code_ = random.choice(list(PRODUCTS))
    TRUE_SALES.append({
        "date": date(2026, 11, day),
        "branch": random.choice(BRANCHES),
        "code": code_,
        "product": PRODUCTS[code_][0],
        "quantity": None if i in (7, 16, 23) else random.randint(1, 12),
        "price": PRODUCTS[code_][1],
        "salesperson": SALESPEOPLE[i // 10],
    })

wb = Workbook()

# ---- "Sales" sheet: a report made for humans, not machines ----
ws = wb.active
ws.title = "Sales"
ws["A1"] = "Sales report - Hammer & Nail Hardware"
ws["A2"] = "Exported 30/11/2026 from the supplier portal"
headers = [" Date", "Branch ", "Code", "Product", "Quantity", "Unit Price", "Salesperson"]
for col, title in enumerate(headers, start=1):
    ws.cell(row=4, column=col, value=title)

for i, s in enumerate(TRUE_SALES):
    row = 5 + i
    ws.cell(row, 1, s["date"].strftime("%d/%m/%Y"))            # date as TEXT, day/month/year
    ws.cell(row, 2, random.choice(VARIANTS[s["branch"]]))      # inconsistent names
    cell = ws.cell(row, 3, s["code"])
    cell.number_format = "00000"                               # SHOWS 00101, but it is the number 101
    ws.cell(row, 4, s["product"])
    ws.cell(row, 5, s["quantity"])                             # some blanks
    ws.cell(row, 6, f"$ {s['price']:,.2f}" if i % 4 == 0 else s["price"])  # text mixed with numbers
    if i % 10 == 0:                                            # salesperson in merged cells
        ws.cell(row, 7, s["salesperson"])
        ws.merge_cells(start_row=row, start_column=7, end_row=row + 9, end_column=7)

TOTAL_ROW = 5 + len(TRUE_SALES) + 1                            # leaves one blank row before the total
ws.cell(TOTAL_ROW, 1, "TOTAL")
ws.cell(TOTAL_ROW, 5, f"=SUM(E5:E{TOTAL_ROW - 2})")            # formula

# ---- "Inventory" sheet: header on row 3 ----
ws2 = wb.create_sheet("Inventory")
ws2["A1"] = "Inventory as of 30/11/2026"
for col, title in enumerate(["Code", "Product ", "Stock", "Cost"], start=1):
    ws2.cell(3, col, title)

TRUE_INVENTORY = []
for i, (code_, (name, price, cost)) in enumerate(PRODUCTS.items()):
    stock = None if i in (2, 4) else random.randint(5, 80)
    TRUE_INVENTORY.append({"code": code_, "product": name, "stock": stock, "cost": cost})
    row = 4 + i
    cell = ws2.cell(row, 1, code_)
    cell.number_format = "00000"
    ws2.cell(row, 2, name)
    ws2.cell(row, 3, stock)
    ws2.cell(row, 4, f"$ {cost:,.2f}" if i % 2 == 0 else cost)

# ---- "Targets " sheet (note the trailing space in the name!) ----
ws3 = wb.create_sheet("Targets ")
ws3.append(["Salesperson", "Monthly target"])
for person, target in zip(SALESPEOPLE, [60000, 55000, 50000]):
    ws3.append([person, target])

wb.save(PATH)
print("File created:", PATH.resolve())
''')

# --------------------------------------------------------------------------
# 2. pandas in 10 minutes
# --------------------------------------------------------------------------
md(r'''
## 2. pandas in 10 minutes

pandas has two main structures:

| Structure | What it is | Excel equivalent |
|---|---|---|
| `Series` | One labeled column (with an index) | A column |
| `DataFrame` | A table of `Series` sharing the same index | A sheet |

Let's start with a small, clean table typed by hand.
''')

code(r'''
sales_demo = pd.DataFrame({
    "product": ["Hammer", "Drill", "Paintbrush", "Hammer", "Paint"],
    "branch": ["Northside", "Downtown", "Northside", "Lakeview", "Downtown"],
    "quantity": [3, 1, 10, 2, 4],
    "price": [450.0, 4850.0, 95.0, 450.0, 1250.0],
})
sales_demo
''')

md(r'''
### 2.1 Look at the data (always first)
''')

code(r'''
print("Rows and columns:", sales_demo.shape)
print()
print(sales_demo.dtypes)   # data type of each column
''')

code(r'''
sales_demo.info()   # types + how many NON-empty values each column has
''')

code(r'''
sales_demo.describe()   # statistics for the numeric columns
''')

md(r'''
### 2.2 Select columns and rows

- `df["col"]` → one column (`Series`)
- `df[["col1", "col2"]]` → several columns (`DataFrame`; note the **double brackets**)
- `df.loc[rows, columns]` → by **label**
- `df.iloc[rows, columns]` → by **position** (starts at 0)
''')

code(r'''
sales_demo["product"]
''')

code(r'''
sales_demo[["product", "price"]]
''')

code(r'''
print(sales_demo.loc[0, "product"])      # row labeled 0, column "product"
print(sales_demo.iloc[-1, 0])            # last row, first column
''')

md(r'''
### 2.3 Filter

Write a condition that gives `True`/`False` per row and put it inside the brackets.
To combine conditions use `&` (and), `|` (or), `~` (not) and **parentheses** around each condition.
''')

code(r'''
sales_demo[(sales_demo["branch"] == "Northside") & (sales_demo["quantity"] > 2)]
''')

code(r'''
sales_demo[sales_demo["product"].isin(["Hammer", "Paint"])]
''')

md(r'''
### 2.4 New columns, sorting and grouping
''')

code(r'''
sales_demo["revenue"] = sales_demo["quantity"] * sales_demo["price"]
sales_demo.sort_values("revenue", ascending=False)
''')

code(r'''
# A simple "pivot table": total revenue per branch
sales_demo.groupby("branch")["revenue"].sum().sort_values(ascending=False)
''')

code(r'''
# Several metrics at once
sales_demo.groupby("branch").agg(
    sales=("revenue", "sum"),
    units=("quantity", "sum"),
    tickets=("product", "count"),
)
''')

code(r'''
sales_demo["product"].value_counts()   # how many times each value appears
''')

md(r'''
> 💡 **Golden rule:** almost everything in pandas returns a **new** object. `df.sort_values(...)` does not change `df`; to keep the result, assign it: `df = df.sort_values(...)`.
''')

# --------------------------------------------------------------------------
# 3. Reading Excel
# --------------------------------------------------------------------------
md(r'''
## 3. Reading Excel with `pd.read_excel`

The parameters you will use most:

| Parameter | What for | Example |
|---|---|---|
| `sheet_name` | Which sheet (name, position, or `None` for all) | `sheet_name="Sales"` |
| `header` | Row (counting from 0) that holds the column names | `header=3` |
| `skiprows` | Rows to skip at the top | `skiprows=3` |
| `usecols` | Only some columns | `usecols="A:D"` or `usecols=["Date", "Total"]` |
| `nrows` | Read only N rows (handy for exploring) | `nrows=100` |
| `dtype` | Force a column's type | `dtype={"code": str}` |
| `skipfooter` | Ignore N rows at the bottom | `skipfooter=2` |
| `engine` | Library that reads the file | `engine="openpyxl"` |

Let's read our file the naive way:
''')

code(r'''
df_raw = pd.read_excel(PATH)
df_raw.head(8)
''')

md(r'''
That doesn't look like a table: the title became a column name, there are `Unnamed: 1` columns, blank rows…
This is the typical starting point. Let's go through the most common problems one by one.
''')

# --------------------------------------------------------------------------
# 4. Notes
# --------------------------------------------------------------------------
md(r'''
## 4. Notes: what goes wrong most often when reading Excel in Python ⚠️

Quick reference (each row has its own section with code below):

| # | Symptom | Typical cause | Fix |
|---|---|---|---|
| 1 | `ImportError: Missing optional dependency 'openpyxl'` | The "engine" for that format is missing | `pip install openpyxl` (or `xlrd`, `pyxlsb`…) |
| 2 | `FileNotFoundError` | Path relative to another folder, or `\` on Windows | `Path`, `Path.cwd()`, `r"C:\..."` |
| 3 | `PermissionError` | File open in Excel, or `~$` files | Close Excel, filter out `~$` |
| 4 | `Worksheet named '...' not found` | Sheet name differs (spaces, accents) | `pd.ExcelFile(path).sheet_names` |
| 5 | Columns `Unnamed: 0`, `Unnamed: 1`… | The header is not on row 1 | `header=` or `skiprows=` |
| 6 | `KeyError: 'Date'` | Spaces or casing in the names | `df.columns.str.strip()` |
| 7 | Blank rows and a `TOTAL` row | Report made for humans | `dropna(how="all")`, filter |
| 8 | Formula cells come back `NaN` | The value isn't stored in the file | Compute it in pandas |
| 9 | Column empty in many rows | Merged cells | `ffill()` |
| 10 | `00101` turns into `101` | Number with a format, not text | `str.zfill(5)` / `dtype=str` |
| 11 | Dates swapped or `ValueError` | `dd/mm` vs `mm/dd` | `pd.to_datetime(..., format="%d/%m/%Y")` |
| 12 | `46356` instead of a date | Excel serial number | `unit="D", origin="1899-12-30"` |
| 13 | `TypeError` when summing | Numbers stored as text (`"$ 1,250.00"`) | Clean + `pd.to_numeric` |
| 14 | `3.0` instead of `3` | One blank turns integers into floats | `astype("Int64")` |
| 15 | Duplicate groups in `groupby` | `"Northside"` vs `"Northside "` | `str.strip().str.title()` |
| 16 | Changes that "don't stick" | Chained assignment `df[...][...] =` | `df.loc[rows, col] =` |
| 17 | `to_excel` wiped my other sheets | It overwrites the whole file | `pd.ExcelWriter(mode="a")` |
| 18 | `Excel file format cannot be determined` | The `.xls` is really HTML/CSV | Check the first bytes |
| 19 | Very slow reads | Big file, every column | `usecols`, `nrows`, `calamine`, Parquet |
''')

md(r'''
### Note 1 — The reading engine is missing

**Symptom:** `ImportError: Missing optional dependency 'openpyxl'. Use pip or conda to install openpyxl.`

**Cause:** pandas doesn't read Excel by itself; it uses another library depending on the format:

| Format | Engine | Install |
|---|---|---|
| `.xlsx`, `.xlsm` | `openpyxl` | `pip install openpyxl` |
| `.xls` (Excel 97-2003) | `xlrd` | `pip install xlrd` |
| `.xlsb` (binary) | `pyxlsb` | `pip install pyxlsb` |
| `.ods` (LibreOffice) | `odf` | `pip install odfpy` |
| All of them, faster | `calamine` | `pip install python-calamine` |

> ⚠️ `xlrd` 2.0 **no longer reads `.xlsx`**. If you see `XLRDError: Excel xlsx file; not supported`, install `openpyxl` and drop `engine="xlrd"`.
>
> ⚠️ If you installed the package and it still fails in Jupyter, you probably installed it into **another Python**. Install from the notebook itself with `%pip install openpyxl` and restart the kernel.
''')

code(r'''
import importlib.util

engines = [
    ("openpyxl", ".xlsx / .xlsm"),
    ("xlrd", ".xls (Excel 97-2003)"),
    ("pyxlsb", ".xlsb (binary)"),
    ("odf", ".ods (LibreOffice)"),
    ("python_calamine", "fast, every format"),
]
for package, use in engines:
    status = "✅ installed" if importlib.util.find_spec(package) else "❌ not installed"
    print(f"{package:16} {use:28} {status}")
''')

md(r'''
### Note 2 — `FileNotFoundError`: the path is not where you think

**Cause 1:** a relative path (`"sales.xlsx"`) is looked up from the **current working directory**, which is not always the folder of your `.py` file or notebook. In Colab it is `/content`.

**Cause 2 (Windows):** in a normal Python string `\n` means "new line" and `\t` means "tab". The path `"C:\new\table.xlsx"` breaks silently.

**Fix:** use `pathlib.Path`, check `Path.cwd()`, and on Windows write paths with `r"..."` or with `/`.
''')

code(r'''
print("Current working directory:", Path.cwd())

try:
    pd.read_excel("hardware_sales.xlsx")      # it lives in data/, not here
except FileNotFoundError as e:
    print("❌ FileNotFoundError:", e)

print("✅ Exists?", PATH.exists(), "→", PATH)
''')

code(r'''
broken_path = "C:\new\table.xlsx"     # \n and \t are read as special characters
good_path = r"C:\new\table.xlsx"      # the r ("raw") keeps the backslashes
print("Broken:", repr(broken_path))
print("Good  :", repr(good_path))
print("Also fine:", Path("C:/new/table.xlsx"))
''')

md(r'''
### Note 3 — `PermissionError`: the file is open

**Symptom:** `PermissionError: [Errno 13] Permission denied: 'sales.xlsx'`

**Causes:**
- On Windows, Excel **locks** the file while it is open. It happens mostly when **writing** (`to_excel`).
- While Excel has `sales.xlsx` open, it creates a hidden `~$sales.xlsx` file. If you loop over a folder with `glob("*.xlsx")`, you will try to read it and fail.
- OneDrive/SharePoint files that haven't been downloaded yet.

**Fix:** close the file in Excel and filter out the temporary files:
''')

code(r'''
files_found = [p for p in FOLDER.glob("*.xlsx") if not p.name.startswith("~$")]
files_found
''')

md(r'''
### Note 4 — The sheet "doesn't exist"

**Symptom:** `ValueError: Worksheet named 'Targets' not found`

**Cause:** the real name has a trailing space, an accent, or different casing. You can't see it at a glance.

**Fix:** list the exact names with `pd.ExcelFile` and use `repr()` to reveal spaces.
''')

code(r'''
try:
    pd.read_excel(PATH, sheet_name="Targets")
except ValueError as e:
    print("❌ ValueError:", e)

book = pd.ExcelFile(PATH)
print("Real sheet names:", [repr(name) for name in book.sheet_names])
''')

code(r'''
# Robust option: find the sheet ignoring spaces and casing
sheet = next(n for n in book.sheet_names if n.strip().lower() == "targets")
targets = pd.read_excel(book, sheet_name=sheet)
targets
''')

code(r'''
# sheet_name=None reads EVERY sheet and returns a dictionary {name: DataFrame}
all_sheets = pd.read_excel(PATH, sheet_name=None)
{name: table.shape for name, table in all_sheets.items()}
''')

md(r'''
### Note 5 — Columns named `Unnamed: 0`, `Unnamed: 1`…

**Cause:** pandas assumes the **first row** holds the column names. In our report rows 1-3 are a title, an export note and a blank row; the header is on **Excel row 4**.

**Fix:** `header=3` (pandas counts from 0: Excel row 4 → index 3). `skiprows=3` does the same here.

> 💡 If you don't know where the header is, read without one (`header=None, nrows=10`) and look.
''')

code(r'''
pd.read_excel(PATH, sheet_name="Sales", header=None, nrows=6)
''')

code(r'''
df = pd.read_excel(PATH, sheet_name="Sales", header=3)
df.head()
''')

md(r'''
### Note 6 — `KeyError` on a column that "does exist"

**Symptom:** `KeyError: 'Date'`, even though the column is called Date in Excel.

**Cause:** the real name is `" Date"` (with a space). Same with `"Branch "`, accents or casing.

**Fix:** normalize every name when you read: no surrounding spaces, lowercase, `_` instead of spaces.
''')

code(r'''
print([repr(c) for c in df.columns])

try:
    df["Date"]
except KeyError as e:
    print("❌ KeyError:", e)
''')

code(r'''
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
print(df.columns.tolist())
''')

md(r'''
### Note 7 — Blank rows and the `TOTAL` row

**Cause:** the report has a blank row and a totals row at the bottom. If you don't remove them you will **count the total twice** or end up with rows full of `NaN`.

**Fix:** drop fully blank rows with `dropna(how="all")` and filter out the totals row. (`skipfooter=` also works if it is always the same N rows at the bottom.)
''')

code(r'''
df.tail(4)
''')

code(r'''
df = df.dropna(how="all")
df = df[df["date"] != "TOTAL"].copy()
df.tail(3)
''')

md(r'''
> 💡 Why `.copy()`? After filtering, pandas 2 sometimes can't tell whether the result is a "view" or a copy, and warns with `SettingWithCopyWarning` when you modify it later. `.copy()` makes it clear it is a new table. pandas 3 no longer needs it, but it doesn't hurt.
''')

md(r'''
### Note 8 — Formulas come back as `NaN`

**Cause:** pandas **does not calculate formulas**. It reads the last value Excel saved in the file. If the file was produced by a program (like ours) and never opened and saved in Excel, that value doesn't exist → `NaN`.

**Fix:**
- Best option: **recompute in pandas** (`df["quantity"].sum()`). You don't depend on the Excel file.
- Open and save the file in Excel or LibreOffice so it stores the values.
- To see the formula itself: `openpyxl.load_workbook(path)` (with `data_only=True` you would see the stored value).
''')

code(r'''
from openpyxl import load_workbook

sales_sheet = load_workbook(PATH)["Sales"]
print("Formula in the cell:", sales_sheet[f"E{TOTAL_ROW}"].value)

values_sheet = load_workbook(PATH, data_only=True)["Sales"]
print("Stored value       :", values_sheet[f"E{TOTAL_ROW}"].value)

print("Computed in pandas :", df["quantity"].sum())
''')

md(r'''
### Note 9 — Merged cells

**Symptom:** the `salesperson` column has a value in the first row of each block and `NaN` in the rest.

**Cause:** in a merged cell only the **first** cell stores the value.

**Fix:** `ffill()` ("forward fill") copies the last value down.

> ⚠️ Only use it when you know a blank means "same as above". In other columns, a blank can mean "no data".
''')

code(r'''
print("Blank salespeople before:", df["salesperson"].isna().sum())
df["salesperson"] = df["salesperson"].ffill()
print("Blank salespeople after:", df["salesperson"].isna().sum())
df["salesperson"].value_counts()
''')

md(r'''
### Note 10 — Leading zeros disappear

**Symptom:** Excel shows `00101`, pandas gives `101` (or `101.0`).

**Cause:** the cell stores the **number** 101 with a format that displays 5 digits. pandas reads the number, not the format. It happens with product codes, ZIP codes, employee IDs, phone numbers.

**Fix:**
- If it is a number with a format in Excel → turn it into text and pad it: `.astype(str).str.zfill(5)`.
- If it is already **text** in Excel, or you are reading a **CSV** → `dtype={"code": str}` keeps the zeros.

Careful: `dtype=str` does **not** bring the zeros back if the cell is a number:
''')

code(r'''
with_dtype = pd.read_excel(PATH, sheet_name="Sales", header=3, dtype={"Code": str}, nrows=3)
print("With dtype=str:", with_dtype["Code"].tolist())
''')

code(r'''
print("Current type:", df["code"].dtype)   # float64 because there were blank rows (NaN) when reading
df["code"] = df["code"].astype("Int64").astype(str).str.zfill(5)
df["code"].head()
''')

md(r'''
> 💡 Why `astype("Int64")` first? If the column is `float64`, `astype(str)` gives `"101.0"` and `zfill` leaves `"101.0"`. Converting to integer first avoids that.
''')

md(r'''
### Note 11 — Swapped dates (`dd/mm` vs `mm/dd`)

**Symptom:** `ValueError: time data "25/11/2026" doesn't match format "%m/%d/%Y"`, or worse: **no error at all** and 05/11 (5 November) becomes May 11.

**Cause:** the date is stored as text in day/month order (common in files from Europe, Latin America, or international suppliers). pandas guesses the format from the first date and assumes US order (month/day) by default.

**Fix:** always state the format: `format="%d/%m/%Y"` (or `dayfirst=True`).

> ⚠️ The dangerous case is when **every** day is ≤ 12: no error, and every date is wrong.
''')

code(r'''
print("Column type:", df["date"].dtype, "| example:", repr(df["date"].iloc[0]))

try:
    pd.to_datetime(df["date"])
except ValueError as e:
    print("❌ ValueError:", str(e).splitlines()[0])
''')

code(r'''
# The silent case: if every date had day <= 12...
no_format = pd.to_datetime(pd.Series(["05/11/2026"])).iloc[0]
with_format = pd.to_datetime(pd.Series(["05/11/2026"]), format="%d/%m/%Y").iloc[0]
print("No format   → day", no_format.day, "month", no_format.month, "  ❌ (May 11, no error at all)")
print("With format → day", with_format.day, "month", with_format.month, "  ✅ (November 5)")
''')

code(r'''
df["date"] = pd.to_datetime(df["date"], format="%d/%m/%Y")
df["date"].head()
''')

md(r'''
### Note 12 — Dates that show up as numbers (`46356`)

**Cause:** Excel stores dates as the **number of days** since 30/12/1899. If the column mixes dates with text, or comes from an exported CSV, you may see the number instead of the date.

**Fix:** `pd.to_datetime(number, unit="D", origin="1899-12-30")`.
''')

code(r'''
serials = pd.Series([46356, 46357])
pd.to_datetime(serials, unit="D", origin="1899-12-30")
''')

md(r'''
### Note 13 — Numbers stored as text

**Symptom:** `TypeError: can only concatenate str (not "int") to str` (or `unsupported operand type(s) for +`) when summing, or the average doesn't work.

**Cause:** some cells hold `"$ 1,250.00"` (text) and others `1250.0` (a number). The column becomes `object` (a mix).

**Fix:** strip symbols and thousands separators, then convert with `pd.to_numeric(..., errors="coerce")`. Afterwards, **check what couldn't be converted**: don't lose it without noticing.

> ⚠️ Separators: in `1,250.50` the comma is the thousands separator; in European format `1.250,50` it's the other way round. Don't apply the same cleaning to both.
''')

code(r'''
print("Type:", df["unit_price"].dtype)
print(df["unit_price"].head(5).tolist())

try:
    df["unit_price"].sum()
except TypeError as e:
    print("❌ TypeError:", e)
''')

code(r'''
def to_number(series):
    """Turns text like '$ 1,250.00' into numbers. Anything that can't be converted becomes NaN."""
    clean = (
        series.astype(str)
        .str.replace("$", "", regex=False)
        .str.replace(",", "", regex=False)
        .str.strip()
    )
    return pd.to_numeric(clean, errors="coerce")

price = to_number(df["unit_price"])

# Did anything that had a value become blank? That would need a manual look.
problems = df.loc[price.isna() & df["unit_price"].notna(), "unit_price"]
print("Values that couldn't be converted:", problems.tolist())

df["unit_price"] = price
df["unit_price"].describe()
''')

md(r'''
### Note 14 — Integers showing up as `3.0`

**Cause:** in numpy an integer can't be "blank". If an integer column has **a single** blank, pandas turns the whole column into floats (`float64`) so it can store `NaN`.

**Fix:** the `"Int64"` type (capital I) holds integers and blanks (`<NA>`).

Decide what a blank means: zero sales or missing data? Use `fillna(0)` only if it really is zero.
''')

code(r'''
print("Before:", df["quantity"].dtype, df["quantity"].head(3).tolist())
df["quantity"] = df["quantity"].astype("Int64")
print("After:", df["quantity"].dtype, df["quantity"].head(3).tolist())
print("Blanks:", df["quantity"].isna().sum())
''')

md(r'''
### Note 15 — The same value typed several ways

**Symptom:** when grouping, `"Northside"` and `"Northside "` show up as different branches.

**Cause:** invisible spaces and different casing.

**Fix:** normalize the text before grouping: `.str.strip()` + `.str.title()` (or `.str.lower()`).
''')

code(r'''
print(df["branch"].value_counts(), "\n")
df["branch"] = df["branch"].str.strip().str.title()
print(df["branch"].value_counts())
''')

md(r'''
### Note 16 — Changes that "don't stick" (chained assignment)

**Symptom:** you write `df[df["quantity"] > 10]["quantity"] = 10` and the table doesn't change. pandas 3 raises a `ChainedAssignmentError` warning; pandas 2 a `SettingWithCopyWarning`.

**Cause:** `df[filter]` creates a **new** table; the second `[...] =` changes that temporary table, not `df`.

**Fix:** select and assign in one step with `.loc[rows, column]`.
''')

code(r'''
import warnings

test = df.copy()
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    test[test["quantity"] > 10]["quantity"] = 10          # ❌ chained

print("Warning:", caught[0].category.__name__ if caught else "none")
print("Max still > 10?", test["quantity"].max())

test.loc[test["quantity"] > 10, "quantity"] = 10           # ✅ with .loc
print("With .loc, max:", test["quantity"].max())
''')

md(r'''
### Note 17 — `to_excel` wiped my other sheets

**Cause:** `df.to_excel("file.xlsx")` creates the file **from scratch**. If it already had other sheets, they are gone.

**Fix:**
- To write several sheets at once: `pd.ExcelWriter`.
- To add or replace one sheet in an existing file: `mode="a"` with `if_sheet_exists="replace"`.
- Use `index=False` if you don't want the index column (0, 1, 2…).
''')

code(r'''
SUMMARY_PATH = FOLDER / "summary.xlsx"

# 1) Create a file with two sheets
with pd.ExcelWriter(SUMMARY_PATH) as writer:
    df.to_excel(writer, sheet_name="Detail", index=False)
    df.groupby("branch")["quantity"].sum().to_excel(writer, sheet_name="By branch")

# 2) Add a third sheet WITHOUT deleting the others
with pd.ExcelWriter(SUMMARY_PATH, engine="openpyxl", mode="a", if_sheet_exists="replace") as writer:
    df.groupby("salesperson")["quantity"].sum().to_excel(writer, sheet_name="By salesperson")

pd.ExcelFile(SUMMARY_PATH).sheet_names
''')

md(r'''
### Note 18 — "Excel file format cannot be determined"

**Symptom:** `ValueError: Excel file format cannot be determined, you must specify an engine manually`, or odd `xlrd` errors with an `.xls`.

**Cause:** many systems (banks, ERPs, government portals) export an `.xls` file that is really a **web page (HTML)** or a **CSV** with another extension. Excel opens it anyway; pandas doesn't.

**Fix:** look at the first bytes to find out what it really is:

| Starts with | It is | How to read it |
|---|---|---|
| `b'PK'` | A real `.xlsx` (a zip) | `pd.read_excel` |
| `b'\xd0\xcf\x11\xe0'` | A real old `.xls` | `pd.read_excel(engine="xlrd")` |
| `b'<html'`, `b'<table'`, `b'<!DOC'` | HTML | `pd.read_html(path)` (needs `lxml`) |
| Text with commas or `;` | CSV | `pd.read_csv(path, sep=";")` |
''')

code(r'''
def what_is_it_really(path):
    start = Path(path).read_bytes()[:8]
    if start.startswith(b"PK"):
        return "real xlsx (zip)"
    if start.startswith(b"\xd0\xcf\x11\xe0"):
        return "real old xls"
    if start.lstrip().lower().startswith((b"<html", b"<table", b"<!doc")):
        return "HTML disguised as Excel"
    return f"probably text/CSV: {start!r}"

fake = FOLDER / "bank_export.xls"
fake.write_text("<html><table><tr><td>Date</td><td>Amount</td></tr></table></html>")

for file in [PATH, fake]:
    print(f"{file.name:22} → {what_is_it_really(file)}")
''')

md(r'''
### Note 19 — Very slow reads

**Cause:** `openpyxl` reads cell by cell in pure Python. A 200,000-row Excel file can take minutes.

**Fixes (from least to most work):**
1. Read only what you need: `usecols="A:F"`, `nrows=1000` to explore.
2. Use the `calamine` engine (written in Rust, much faster): `pip install python-calamine` and `engine="calamine"`.
3. Read the Excel file **once** and save it as Parquet or CSV; next time read that file instead.
''')

code(r'''
import time

start = time.perf_counter()
partial = pd.read_excel(PATH, sheet_name="Sales", header=3, usecols="A:E", nrows=10)
print(f"Read in {time.perf_counter() - start:.3f} s → {partial.shape}")

if importlib.util.find_spec("python_calamine"):
    fast = pd.read_excel(PATH, sheet_name="Sales", header=3, engine="calamine")
    print("calamine OK:", fast.shape)
else:
    print("Install python-calamine to try engine='calamine'")
''')

code(r'''
# Save a clean copy so you don't have to read the Excel file again
if importlib.util.find_spec("pyarrow"):
    df.to_parquet(FOLDER / "clean_sales.parquet", index=False)
    print("Saved as Parquet:", pd.read_parquet(FOLDER / "clean_sales.parquet").shape)
else:
    df.to_csv(FOLDER / "clean_sales.csv", index=False)
    print("Saved as CSV (install pyarrow to use Parquet)")
''')

md(r'''
> 📝 **openpyxl warnings you can ignore:** `UserWarning: Workbook contains no default style, apply openpyxl's default` or `Data Validation extension is not supported and will be removed`. They are warnings, not errors: the data is read fine.
''')

# --------------------------------------------------------------------------
# 5. Recipe
# --------------------------------------------------------------------------
md(r'''
## 5. Recipe: everything in one function

Once you know which fixes a file needs, put them in a function. Next month you read the new report with **one line**, and if something changes, you fix it in one place.
''')

code(r'''
def read_clean_sales(path):
    """Reads the 'Sales' sheet of the hardware store report and returns a clean table."""
    df = pd.read_excel(path, sheet_name="Sales", header=3)                        # note 5
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")         # note 6
    df = df.dropna(how="all")                                                     # note 7
    df = df[df["date"] != "TOTAL"].copy()                                         # notes 7 and 8
    df["salesperson"] = df["salesperson"].ffill()                                 # note 9
    df["code"] = df["code"].astype("Int64").astype(str).str.zfill(5)              # note 10
    df["date"] = pd.to_datetime(df["date"], format="%d/%m/%Y")                    # note 11
    df["unit_price"] = to_number(df["unit_price"])                                # note 13
    df["quantity"] = df["quantity"].astype("Int64")                               # note 14
    df["branch"] = df["branch"].str.strip().str.title()                           # note 15
    df["revenue"] = df["quantity"] * df["unit_price"]
    return df.reset_index(drop=True)


sales = read_clean_sales(PATH)
sales.info()
''')

code(r'''
sales.head()
''')

md(r'''
### 5.1 Now for the business questions
''')

code(r'''
sales.groupby("branch")["revenue"].sum().sort_values(ascending=False)
''')

code(r'''
# Pivot table: salesperson x branch
sales.pivot_table(index="salesperson", columns="branch", values="revenue", aggfunc="sum", fill_value=0)
''')

code(r'''
# Weekly sales
sales.set_index("date")["revenue"].resample("W").sum()
''')

# --------------------------------------------------------------------------
# 6. Lab
# --------------------------------------------------------------------------
md(r'''
## 6. 🧪 Lab: play with the code

Your turn. There are **8 challenges** (10 points each) and **4 prediction questions** (5 points each). Max score: **100 points**.

**How it works**
1. Run the setup cell below.
2. In each challenge, write your code between the `✏️ YOUR CODE HERE` and `✏️ UP TO HERE` marks.
3. Run the cell: the last line checks your answer and gives you ✅ or ❌ with a hint.
4. Try as many times as you like. At the end, `scoreboard()` tells you your score.

The solutions are at the end of the notebook. Try not to peek too early 😉
''')

code(r'''
# ---- Lab setup (run this cell first) ----
POINTS = {}
REPORT_PATH = FOLDER / "report.xlsx"
REPORT_PATH.unlink(missing_ok=True)   # start without a report


def check(challenge, test, hint, value=10):
    try:
        correct = bool(test())
        detail = ""
    except Exception as e:
        correct = False
        detail = " (write your solution first)" if "NoneType" in str(e) else f" ({type(e).__name__}: {e})"
    POINTS[challenge] = value if correct else 0
    if correct:
        print(f"✅ {challenge}: correct! +{value} points")
    else:
        print(f"❌ {challenge}: not yet{detail}\n   💡 {hint}")


def scoreboard():
    total = sum(POINTS.values())
    if total == 100:
        level = "🏆 pandas-meets-Excel master!"
    elif total >= 70:
        level = "🥈 Great job! Almost there."
    elif total >= 40:
        level = "🥉 Good progress, keep practicing."
    else:
        level = "🌱 The game has just started."
    for challenge, pts in sorted(POINTS.items()):
        print(f"  {challenge:4} {'✅' if pts else '❌'} {pts:>3}")
    print(f"\nTotal: {total} / 100  →  {level}")


# Expected answers, computed from the "true" data (no cheating 😉)
_truth = pd.DataFrame(TRUE_SALES)
_truth["quantity"] = _truth["quantity"].fillna(0)
_truth["revenue"] = _truth["quantity"] * _truth["price"]
_costs = {r["code"]: r["cost"] for r in TRUE_INVENTORY}
_truth["margin"] = (_truth["price"] - _truth["code"].map(_costs)) * _truth["quantity"]
_EXPECTED = {
    "total_cost": sum(r["cost"] for r in TRUE_INVENTORY),
    "total_stock": sum(r["stock"] or 0 for r in TRUE_INVENTORY),
    "margin": _truth.groupby("branch")["margin"].sum().to_dict(),
    "top3": _truth.groupby("product")["revenue"].sum().nlargest(3).index.tolist(),
    "best_salesperson": (
        _truth[_truth["date"].map(lambda d: d.day) >= 16]
        .groupby("salesperson")["revenue"].sum().idxmax()
    ),
}
print("Lab ready. Let's play! 🎮")
''')

CHALLENGES = []  # (title_md, blank, solution, check)

CHALLENGES.append((
    r'''
### Challenge 1 — Read the Inventory sheet 📦

Read the `"Inventory"` sheet of the file `PATH` into a variable called `inventory`.
- The header is on **Excel row 3**.
- Normalize the column names: no surrounding spaces, lowercase.

It should end up with the columns `["code", "product", "stock", "cost"]`.
''',
    "inventory = None",
    r'''inventory = pd.read_excel(PATH, sheet_name="Inventory", header=2)
inventory.columns = inventory.columns.str.strip().str.lower()''',
    r'''check("C1", lambda: list(inventory.columns) == ["code", "product", "stock", "cost"] and len(inventory) == 6,
      "Excel row 3 = header=2. Did you strip the space from 'Product '? (Notes 5 and 6)")''',
))

CHALLENGES.append((
    r'''
### Challenge 2 — Bring the zeros back 0️⃣

Turn `inventory["code"]` into **5-digit** text with leading zeros (101 → `"00101"`).
''',
    "",
    r'''inventory["code"] = inventory["code"].astype(str).str.zfill(5)''',
    r'''check("C2", lambda: inventory["code"].tolist()[:2] == ["00101", "00205"] and inventory["code"].str.len().eq(5).all(),
      "astype(str) then .str.zfill(5) (Note 10)")''',
))

CHALLENGES.append((
    r'''
### Challenge 3 — Costs as numbers 💲

The `cost` column mixes numbers with text like `"$ 320.00"`. Convert it to numbers.

*Hint: we already wrote a function for this in Note 13.*
''',
    "",
    r'''inventory["cost"] = to_number(inventory["cost"])''',
    r'''check("C3", lambda: pd.api.types.is_numeric_dtype(inventory["cost"]) and abs(inventory["cost"].sum() - _EXPECTED["total_cost"]) < 0.01,
      "Use to_number(...) and save the result back into the same column (Note 13)")''',
))

CHALLENGES.append((
    r'''
### Challenge 4 — Stock without gaps 🕳️

In this inventory, a blank stock value means **zero units**.
Fill the blanks in `stock` with 0 and make the column the integer type `"Int64"`.
''',
    "",
    r'''inventory["stock"] = inventory["stock"].fillna(0).astype("Int64")''',
    r'''check("C4", lambda: str(inventory["stock"].dtype) == "Int64" and inventory["stock"].isna().sum() == 0
      and inventory["stock"].sum() == _EXPECTED["total_stock"],
      "fillna(0) then astype('Int64') (Note 14)")''',
))

CHALLENGES.append((
    r'''
### Challenge 5 — Which branch earns the most margin? 💰

Use the clean `sales` table (from section 5) and your `inventory`.

1. Join `sales` with the inventory `cost` on the `code` column (`merge`).
2. Compute `margin = (unit_price - cost) * quantity`.
3. Save in `margin_by_branch` a `Series` with the total margin per branch, **sorted from highest to lowest**.
''',
    "margin_by_branch = None",
    r'''with_cost = sales.merge(inventory[["code", "cost"]], on="code", how="left")
with_cost["margin"] = (with_cost["unit_price"] - with_cost["cost"]) * with_cost["quantity"]
margin_by_branch = with_cost.groupby("branch")["margin"].sum().sort_values(ascending=False)''',
    r'''check("C5", lambda: isinstance(margin_by_branch, pd.Series)
      and set(margin_by_branch.index) == set(_EXPECTED["margin"])
      and all(abs(float(margin_by_branch[k]) - v) < 0.01 for k, v in _EXPECTED["margin"].items())
      and margin_by_branch.is_monotonic_decreasing,
      "sales.merge(inventory[['code', 'cost']], on='code'), then groupby('branch')['margin'].sum().sort_values(ascending=False). Did you do Challenge 2? The codes must match.")''',
))

CHALLENGES.append((
    r'''
### Challenge 6 — Top 3 products 🥇🥈🥉

Save in `top3` a **list** with the names of the 3 products that brought in the most revenue, from highest to lowest.
''',
    "top3 = None",
    r'''top3 = sales.groupby("product")["revenue"].sum().nlargest(3).index.tolist()''',
    r'''check("C6", lambda: list(top3) == _EXPECTED["top3"],
      "groupby('product')['revenue'].sum(), then .nlargest(3) and .index.tolist()")''',
))

CHALLENGES.append((
    r'''
### Challenge 7 — Best of the second half of the month 📅

Which salesperson brought in the most revenue **from day 16 onwards**? Save their name (text) in `best_salesperson`.

*Hint: `sales["date"].dt.day` gives you the day of the month.*
''',
    "best_salesperson = None",
    r'''second_half = sales[sales["date"].dt.day >= 16]
best_salesperson = second_half.groupby("salesperson")["revenue"].sum().idxmax()''',
    r'''check("C7", lambda: best_salesperson == _EXPECTED["best_salesperson"],
      "Filter with sales['date'].dt.day >= 16, group by salesperson and use .idxmax()")''',
))

CHALLENGES.append((
    r'''
### Challenge 8 — Deliver the report 📤

Create the file `REPORT_PATH` (`data/report.xlsx`) with **two sheets**:
- `"Summary"` with `margin_by_branch`
- `"Detail"` with the `sales` table (without the index column)
''',
    "",
    r'''with pd.ExcelWriter(REPORT_PATH) as writer:
    margin_by_branch.to_excel(writer, sheet_name="Summary")
    sales.to_excel(writer, sheet_name="Detail", index=False)''',
    r'''check("C8", lambda: REPORT_PATH.exists() and set(pd.ExcelFile(REPORT_PATH).sheet_names) == {"Summary", "Detail"}
      and len(pd.read_excel(REPORT_PATH, sheet_name="Detail")) == len(sales),
      "Use with pd.ExcelWriter(REPORT_PATH) as writer: ... and to_excel(writer, sheet_name=...) (Note 17)")''',
))

for title, blank, solution, check_ in CHALLENGES:
    md(title)
    body = solution if WITH_SOLUTIONS else (blank or "")
    lines = [START]
    if body:
        lines.append(body)
    lines.append("")
    lines.append(END)
    lines.append("")
    lines.append(check_)
    code("\n".join(lines))

md(r'''
### 🔮 Prediction questions (5 points each)

**Think of the answer first, write it down, and only then check it** in the experiments cell further down.

**Q1.** If you read the `"Sales"` sheet without `header=` (like we did at the start), what is the **second** column called?
`a)` `"Branch"` `b)` `"Unnamed: 1"` `c)` it raises an error

**Q2.** `pd.to_datetime("03/04/2026", dayfirst=True)`: which month is that date in?
`a)` March `b)` April

**Q3.** A cell holds the **number** 42 with the format `00000` (it shows `00042`). If you read it with `dtype=str`, what do you get?
`a)` `"00042"` `b)` `"42"` `c)` `42`

**Q4.** What does `df.dropna(how="all")` do?
`a)` drops rows with **any** blank `b)` drops rows where **everything** is blank `c)` fills blanks with 0
''')

ANSWERS = '''answer_q1 = "b"
answer_q2 = "b"
answer_q3 = "b"
answer_q4 = "b"'''
BLANK_ANSWERS = '''answer_q1 = ""   # "a", "b" or "c"
answer_q2 = ""
answer_q3 = ""
answer_q4 = ""'''

code("\n".join([
    START,
    ANSWERS if WITH_SOLUTIONS else BLANK_ANSWERS,
    END,
    "",
    r'''_key = {"Q1": "b", "Q2": "b", "Q3": "b", "Q4": "b"}
for q, a in zip(_key, [answer_q1, answer_q2, answer_q3, answer_q4]):
    check(q, lambda: str(a).strip().lower() == _key[q], "Check it in the experiments area below.", value=5)''',
]))

md(r'''
### 🧫 Experiments area (no points)

Use this cell to check your predictions and break things on purpose. Ideas:

- Change `header=3` to `header=2` in `read_clean_sales` and see which error you get.
- Remove `format="%d/%m/%Y"` from `pd.to_datetime`.
- Remove the salesperson `.ffill()` and redo Challenge 7: does the winner change?
- Read only `usecols="A:D"` or only the first `nrows=5` rows.
- Save `sales` with `to_excel` into `PATH` (on a copy!) and see what happens to the other sheets.
''')

code(r'''
# Check Q1
print(pd.read_excel(PATH, sheet_name="Sales").columns[1])

# Check Q2
print("Month:", pd.to_datetime("03/04/2026", dayfirst=True).month)

# Your experiments here 👇
''')

md(r'''
### 🏁 Final score
''')

code(r'''
scoreboard()
''')

md(r'''
---
## 7. Solutions

Click each challenge to see one possible solution. There is more than one right way to solve each.
''')

for i, (_, _, solution, _) in enumerate(CHALLENGES, start=1):
    md(f'''
<details>
<summary><b>Challenge {i}</b></summary>

```python
{solution}
```

</details>
''')

md(r'''
<details>
<summary><b>Questions</b></summary>

- **Q1: b.** pandas uses the first row as the header. Only cell A1 has text (the title), so the other columns are called `Unnamed: 1`, `Unnamed: 2`…
- **Q2: b.** With `dayfirst=True`, `03/04` is April 3.
- **Q3: b.** pandas reads the number 42 and turns it into the text `"42"`: the Excel format is lost. You need `zfill`.
- **Q4: b.** `how="all"` only drops fully blank rows. Without it (`how="any"`) it would drop any row with a blank.

</details>
''')

md(r'''
---
### Next steps: try your own Excel file

In Colab you can upload a file of your own. Set `UPLOAD_MY_EXCEL` to `True` and run the cell: a button will appear to pick the file.
On your computer there is nothing to upload: just use the file's path.
''')

code(r'''
UPLOAD_MY_EXCEL = False

if UPLOAD_MY_EXCEL:
    try:
        from google.colab import files
    except ImportError:
        print("This only works in Google Colab. On your computer use: pd.read_excel('path/to/your_file.xlsx')")
    else:
        uploaded = files.upload()                  # opens the file picker
        my_file = next(iter(uploaded))             # name of the file you uploaded
        print("Sheets:", pd.ExcelFile(my_file).sheet_names)
        my_table = pd.read_excel(my_file, header=None, nrows=10)   # first find the header row (Note 5)
        display(my_table)
''')

md(r'''
### Keep learning

- Official docs: [pandas.read_excel](https://pandas.pydata.org/docs/reference/api/pandas.read_excel.html) and [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html).
- Practice with one of your own files: apply the notes one by one and finish with your own `read_..._clean()` function.
''')

nb = new_notebook(cells=cells)
nb.metadata["kernelspec"] = {"display_name": "Python 3", "language": "python", "name": "python3"}
nb.metadata["language_info"] = {"name": "python"}
nb.metadata["colab"] = {"provenance": []}
nbformat.write(nb, OUTPUT)
print("Written:", OUTPUT, "cells:", len(cells))
