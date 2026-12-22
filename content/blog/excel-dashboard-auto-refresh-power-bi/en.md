---
title: "How to Build an Excel Dashboard That Updates Automatically (and When to Move to Power BI)"
description: "Stop rebuilding the same report every Monday. Here's how to set up an Excel dashboard that refreshes on its own, step by step, and the signs that it's time to move to Power BI."
seoTitle: "How to Create an Excel Dashboard That Updates Automatically"
seoDescription: "Build an Excel dashboard that updates automatically in 5 steps with Power Query, tables and PivotTables. Plus how to link it to Power BI when you outgrow it."
sources:
  - excelRefresh
  - powerBiPricing
  - powerBiRefreshData
cta:
  title: "Want to know what your data says before you build the dashboard?"
  text: "Send us your Excel file and we'll send back a free descriptive analysis of your data within 3 business days, so you see which numbers are worth refreshing every week before you spend the hours."
  button: "Get your free analysis"
  href: "/free-analysis/"
---

For most small businesses, the first dashboard lives in Excel, and that's fine. The problem starts when someone spends every Monday morning copying last week's sales into the file, fixing the formulas and checking that the charts picked up the new rows.

The fix isn't more formulas. It's a structure where the raw data comes in through one door and everything else updates from it. This guide shows how to build that in Excel, step by step, and how to tell when Excel has done its job and it's time to move to Power BI.

## Why Excel dashboards stop updating

- **Data pasted by hand** on top of last week's, sometimes with a different column order.
- **Formulas pointing at fixed ranges** like A2:A500 that quietly miss row 501.
- **Charts built from copies** of the data instead of the data itself.
- **PivotTables nobody refreshes**, so they keep showing old numbers.

All four have the same root cause: the data, the calculations and the dashboard are mixed together.

## The structure: three layers

![Excel dashboard in three layers: a Data tab with an Excel table, a Calculations tab with PivotTables and a Dashboard tab with charts](/images/blog/excel-dashboard-auto-refresh-power-bi/excel-dashboard-three-layers.svg "Data comes in on one tab; everything else reads from it.")

1. **Data:** only raw data, formatted as an Excel table. Nobody types or calculates here.
2. **Calculations:** PivotTables and formulas that read from that table by name.
3. **Dashboard:** charts, key numbers and slicers. This is the only tab most people open.

## Step by step: how to make an Excel dashboard update automatically

1. **Bring the data in with Power Query instead of copy and paste.** In Data > Get Data, connect to your CSV export, [a folder of files](/en/blog/combine-multiple-excel-files/), a database or a file in OneDrive or SharePoint. Power Query saves every cleaning step (remove columns, fix dates, filter rows) and repeats them each time you refresh.
2. **Load it as a table.** Excel tables grow when new rows arrive, and formulas, PivotTables and charts that point at the table include those rows automatically. If you're not using Power Query yet, select the data and press Ctrl+T.
3. **Build PivotTables and PivotCharts from the table.** Sales by month, by product and by salesperson cover most first dashboards. Add slicers for date and product so people can filter without touching formulas.
4. **Add key numbers on top.** Total sales, average ticket and change versus last month, with formulas that reference the table by column name (for example, `=SUM(Sales[Amount])`) instead of a cell range.
5. **Turn on automatic refresh.** Go to Data > Queries & Connections, open the Connections tab, right-click the query and choose Properties. On the Usage tab, check **Refresh data when opening the file**, and if the file stays open during the day, **Refresh every** with the number of minutes. To refresh everything by hand, press Ctrl+Alt+F5 (Refresh All).

Two details worth knowing: these refresh options run in the Excel desktop app while the workbook is open, so a file nobody opens doesn't update. And if Excel has disabled external data on a computer, the connections have to be enabled from the Trust Center bar or the file kept in a trusted location.

## How to create a database in Excel that updates automatically

An Excel "database" that updates itself is a table fed by Power Query. Format your data as a table (Ctrl+T), import the source with Data > Get Data (CSV, a folder of files or a database) and set the query to refresh when the file opens. New rows then flow into the table, and everything built on it updates.

- **Keep one table per kind of record:** sales, customers, products. One row per record, one column per field, no blank rows or merged cells.
- **Add new records at the bottom of the table.** The table grows on its own, and formulas that use column names, like `Sales[Amount]`, include the new rows.
- **Check the source, not just the file.** The refresh only brings in what the CSV or database already has.

## Signs Excel is no longer enough

![Checklist comparing when to keep a small business dashboard in Excel and when to move it to Power BI](/images/blog/excel-dashboard-auto-refresh-power-bi/excel-vs-power-bi-when-to-switch.svg)

- **Several people need the same numbers** and you're emailing files back and forth, asking which version is the right one.
- **You combine three or more sources** every time: sales system, accounting and ads, for example.
- **The file got slow** and takes minutes to open or refresh.
- **The report has to update on a schedule**, even when nobody opens it.
- **Each person should see only their part**, like each salesperson seeing only their own accounts.
- **People want it on their phone.**

If two or more of these sound familiar, Excel has done its job.

## Does Power BI update automatically from Excel?

Yes, but how it updates depends on where the Excel file lives. This is the part that surprises most people.

- **File in OneDrive for work or school or SharePoint Online:** Power BI checks the file about every hour and picks up the changes you saved. Nothing to install. This is the simplest way to get Power BI to update automatically from Excel.
- **File on a local computer or a shared drive:** the Power BI service can't reach it on its own. You need an on-premises data gateway, a small program installed on a computer that stays on, so the service can read the file and run a scheduled refresh.
- **The data behind the file still has to be current.** If the workbook pulls from a CSV or a database, Power BI refreshes from that source on its schedule, but it doesn't refresh the data inside your workbook for you.

Scheduled refresh also has limits by license. Models on shared capacity, which is what Power BI Pro uses, get up to 8 scheduled refreshes a day. Premium Per User and Premium capacities get up to 48 a day. If the report must be fresh every hour of the workday, check which plan you are on.

To set it up: publish the report from Power BI Desktop, open the semantic model settings in the Power BI service, choose the gateway connection if the file is local, and turn on **Configure a refresh schedule**.

## How to link Excel to Power BI so it updates automatically

1. **Format the data as an Excel table** and save the workbook in OneDrive for work or school or SharePoint Online.
2. **Connect from Power BI Desktop.** Use Get data and pick the workbook and your table. For a file in OneDrive or SharePoint, connect with its web link instead of a local path, so the Power BI service can reach it without a gateway.
3. **Build the report and publish it** to the Power BI service.
4. **Set the credentials and the schedule.** In the semantic model settings, sign in to the data source and turn on **Configure a refresh schedule**.
5. **Save changes in Excel as usual.** Power BI picks them up on its next refresh, and the refresh history shows if one failed.

If the file stays on a local computer, step 4 also needs the gateway described above.

## What Power BI adds, and what it costs

- **Power BI Desktop is a free download** for building reports. A free account lets you create reports, but sharing them requires a paid license.
- **Power BI Pro costs $14 per user per month**, paid yearly, and lets you publish and share reports. Pro datasets can refresh on a schedule up to 8 times a day.
- **Premium Per User costs $24 per user per month**, paid yearly, with up to 48 refreshes a day and larger models.
- **Each person who views shared reports needs a license**, unless the company buys a large capacity plan. For a team of five, Pro comes to about $70 a month.

The good news: Power BI cleans data with the same Power Query you learned in Excel, so the work you did in step 1 carries over.

## Excel or Power BI?

Stay in Excel while one person owns the report, the data comes from one or two sources and refreshing when you open the file is enough. Move to Power BI when the dashboard becomes a shared tool for the team. Either way, the structure matters more than the tool: clean data in one place, calculations that read from it and a dashboard nobody types into.

If you're just getting started with indicators, our [practical guide to business intelligence for small businesses](/en/blog/business-intelligence-small-business/) helps you choose what to measure first.

## Frequently asked questions

### Can Excel build marketing dashboards that update automatically?

Yes. Export your ad and web numbers to CSV, or to a folder, and bring them into Excel with Power Query. Each refresh repeats your cleaning steps and updates the PivotTables and charts. The file has to be open for that to happen. If the dashboard must update on a schedule without anyone opening it, move it to Power BI.

### Does a dashboard have to be updated manually every month?

No. A dashboard built on a table and Power Query refreshes in one click, or by itself when the file opens, so nobody copies data each month. What stays manual is making sure the source export is current. Once several people depend on it, Power BI's scheduled refresh removes that step too.
