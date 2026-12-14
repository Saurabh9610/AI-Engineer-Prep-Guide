# Topic 29: Excel Automation Using Python

This is a **very high-priority topic for your AI Engineer interview** because the job description explicitly mentions automated MIS reporting, repetitive business process automation, data analysis and dashboard development.

Many organizations still maintain their operational, financial, sales and employee data in Excel. An AI Engineer should be capable of automating these workflows using Python and integrating AI where it adds value.

By the end of this topic, you should understand how to convert a manual Excel reporting process into a fully automated reporting system.

# Part A: Excel Automation Fundamentals

## 29.1 What is Excel automation?

Excel automation means programmatically performing spreadsheet-related operations that would otherwise require manual effort.

Imagine a manager who performs the following activities every morning:

- Downloads sales data from an ERP system.
- Opens multiple Excel files.
- Removes duplicate records.
- Applies formulas.
- Creates pivot tables.
- Calculates business KPIs.
- Highlights underperforming departments.
- Generates charts.
- Emails the final report to management.

Python can automate this entire workflow.

```text
ERP / CRM / Database / APIs
             ↓
       Extract Data
             ↓
       Clean Data
             ↓
       Calculate KPIs
             ↓
      Generate Excel
             ↓
       Apply Formatting
             ↓
       Generate Charts
             ↓
      AI-Generated Insights
             ↓
       Email Management
```

---

## 29.2 Python libraries for Excel automation

| Library | Primary purpose |
|---|---|
| Pandas | Reading, transforming and analyzing spreadsheet data |
| OpenPyXL | Creating and modifying Excel workbooks |
| XlsxWriter | Generating formatted Excel reports |
| xlwings | Interacting with installed Excel applications |
| Pywin32 | Automating Microsoft Excel through Windows COM |
| python-calamine | Reading supported spreadsheet formats |
| Polars | High-performance tabular data processing |

### Installation

```bash
pip install pandas openpyxl xlsxwriter
```

For most AI-powered business reporting applications, Pandas, OpenPyXL and XlsxWriter are sufficient.

---

## 29.3 Pandas vs OpenPyXL vs XlsxWriter

This is an important interview question.

| Feature | Pandas | OpenPyXL | XlsxWriter |
|---|---|---|---|
| Read Excel data | Yes | Yes | No |
| Create Excel files | Yes, through an engine | Yes | Yes |
| Modify existing workbooks | Through compatible engines | Yes | No |
| Data analysis | Excellent | Limited | No |
| Cell-level formatting | Limited direct support | Yes | Yes |
| Excel formulas | Through writing engines | Yes | Yes |
| Charts | Through writing engines | Yes | Yes |
| Conditional formatting | Through writing engines | Yes | Yes |
| Existing Excel templates | Limited | Suitable | Cannot read existing templates |
| Generate professional MIS reports | Yes | Yes | Excellent |

### Which should you choose?

| Requirement | Recommended library |
|---|---|
| Read employee data | Pandas |
| Clean financial transactions | Pandas |
| Calculate monthly revenue | Pandas |
| Modify an existing Excel report | OpenPyXL |
| Populate a predefined Excel template | OpenPyXL |
| Generate a new formatted MIS workbook | XlsxWriter |
| Generate a report containing multiple charts | XlsxWriter |
| Automate installed Microsoft Excel | xlwings or Pywin32 |

### Interview-ready answer

> I use Pandas for data manipulation and analytical calculations, OpenPyXL when I need to read or modify an existing Excel workbook, and XlsxWriter when I need to generate a new professionally formatted Excel report containing charts, formulas and conditional formatting.

---

# Part B: Understanding Excel File Structure

## 29.4 Workbook vs worksheet vs cell

```text
Workbook: Monthly_MIS.xlsx
│
├── Worksheet: Summary
│   ├── Cell A1
│   ├── Cell A2
│   └── Cell B1
│
├── Worksheet: Sales
│
├── Worksheet: Expenses
│
└── Worksheet: Alerts
```

| Term | Meaning |
|---|---|
| Workbook | Entire Excel file |
| Worksheet | Individual sheet |
| Cell | Individual spreadsheet position |
| Row | Horizontal collection of cells |
| Column | Vertical collection of cells |
| Range | Group of cells |
| Formula | Expression that calculates a value |
| Named range | A defined name referencing spreadsheet cells |

For example:

```text
A1       → Individual cell
A1:D10   → Range
Sales!A1 → Cell A1 in Sales worksheet
```

---

## 29.5 Excel file formats

| Format | Meaning |
|---|---|
| `.xls` | Older binary Excel format |
| `.xlsx` | Modern XML-based Excel workbook |
| `.xlsm` | Macro-enabled Excel workbook |
| `.xlsb` | Binary Excel workbook |
| `.csv` | Comma-separated text data |
| `.ods` | OpenDocument spreadsheet |

An `.xlsx` file is essentially a ZIP package containing XML files and related resources.

Conceptually:

```text
report.xlsx
│
├── Workbook definitions
├── Worksheet XML files
├── Styles
├── Shared strings, where used
├── Relationships
└── Charts and images
```

Libraries such as OpenPyXL manipulate these underlying workbook structures.

---

## 29.6 CSV vs Excel vs Parquet

| CSV | Excel | Parquet |
|---|---|---|
| Plain text | Spreadsheet workbook | Column-oriented binary format |
| Single tabular dataset | Multiple worksheets | Analytical dataset |
| No native formatting | Extensive formatting | No spreadsheet presentation |
| No native formulas | Supports formulas | No spreadsheet formulas |
| Easy data exchange | Suitable for business users | Suitable for large-scale analytics |

A modern `.xlsx` worksheet supports up to **1,048,576 rows and 16,384 columns**.

For your judicial datasets containing millions of records, Excel should generally be used for summarized reports or selected exports rather than as the primary storage format.

---

# Part C: Reading Excel Files Using Pandas

## 29.7 Read a workbook

```python
import pandas as pd

df = pd.read_excel("employees.xlsx")

print(df.head())
```

Read a specific sheet:

```python
df = pd.read_excel(
    "employees.xlsx",
    sheet_name="Employees"
)
```

Read by sheet position:

```python
df = pd.read_excel(
    "employees.xlsx",
    sheet_name=0
)
```

---

## 29.8 Read all worksheets

```python
sheets = pd.read_excel(
    "monthly_report.xlsx",
    sheet_name=None
)

for sheet_name, dataframe in sheets.items():

    print(sheet_name)
    print(dataframe.shape)
```

The result is a dictionary:

```python
{
    "Sales": sales_dataframe,
    "Expenses": expenses_dataframe,
    "Employees": employees_dataframe
}
```

This is useful when an organization provides a single workbook containing data for multiple departments.

---

## 29.9 Important `read_excel()` parameters

| Parameter | Purpose |
|---|---|
| `sheet_name` | Select worksheets |
| `usecols` | Select required columns |
| `skiprows` | Skip unnecessary rows |
| `nrows` | Limit rows read |
| `header` | Specify header row |
| `dtype` | Define column types |
| `parse_dates` | Parse date columns |
| `na_values` | Define missing-value representations |
| `converters` | Apply custom field conversions |
| `engine` | Select compatible reading engine |

Example:

```python
df = pd.read_excel(

    "transactions.xlsx",

    sheet_name="Sales",

    usecols=[
        "Transaction ID",
        "Revenue",
        "Date"
    ],

    dtype={
        "Transaction ID": "string"
    },

    parse_dates=["Date"]
)
```

### Important identifier issue

Invoice numbers, employee IDs, CNR numbers and case identifiers should not automatically be treated as numerical values.

```text
Original identifier: 0000123

Incorrect conversion: 123
```

If Excel has already stored the identifier as a number, merely reading it as a string may not recover the original leading zeros. You must understand the source format and identifier rules.

---

## 29.10 Combine multiple Excel files

Suppose a company provides one workbook per month.

```text
sales/
├── january.xlsx
├── february.xlsx
├── march.xlsx
└── april.xlsx
```

Combine them:

```python
from pathlib import Path
import pandas as pd

files = Path("sales").glob("*.xlsx")

dataframes = []

for file in files:

    df = pd.read_excel(file)

    df["source_file"] = file.name

    dataframes.append(df)

combined = pd.concat(
    dataframes,
    ignore_index=True
)
```

Adding `source_file` preserves information about where each record originated.

This is a simple example of **data lineage**, which we discussed in the ETL topic.

For large datasets, avoid retaining every workbook in memory simultaneously.

---

# Part D: Creating and Modifying Excel Files Using OpenPyXL

## 29.11 Create a workbook

```python
from openpyxl import Workbook

workbook = Workbook()

sheet = workbook.active

sheet.title = "Employees"

sheet["A1"] = "Employee"
sheet["B1"] = "Salary"

sheet["A2"] = "Amit"
sheet["B2"] = 50000

workbook.save("employees.xlsx")
```

Result:

| Employee | Salary |
|---|---:|
| Amit | 50,000 |

---

## 29.12 Access and update cells

```python
from openpyxl import load_workbook

workbook = load_workbook(
    "employees.xlsx"
)

sheet = workbook["Employees"]

print(sheet["A2"].value)
```

Update a cell:

```python
sheet["B2"] = 60000

workbook.save("employees.xlsx")
```

Alternative row-column syntax:

```python
sheet.cell(
    row=2,
    column=2,
    value=60000
)
```

OpenPyXL row and column positions are one-based.

---

## 29.13 Append multiple rows

```python
rows = [

    ["Neha", 70000],

    ["Priya", 80000],

    ["Rahul", 45000]
]

for row in rows:

    sheet.append(row)

workbook.save("employees.xlsx")
```

This is convenient for sequentially generating report rows.

---

## 29.14 Iterate through worksheet data

```python
for row in sheet.iter_rows(
    min_row=2,
    values_only=True
):

    print(row)
```

Output:

```text
('Amit', 60000)
('Neha', 70000)
('Priya', 80000)
('Rahul', 45000)
```

Using `values_only=True` returns cell values instead of complete cell objects.

---

## 29.15 Create multiple worksheets

```python
workbook = Workbook()

summary = workbook.active

summary.title = "Summary"

sales = workbook.create_sheet("Sales")

expenses = workbook.create_sheet("Expenses")

alerts = workbook.create_sheet("Alerts")

workbook.save("business_report.xlsx")
```

This is the foundation of a consolidated MIS report.

---

## 29.16 Copy an Excel worksheet

```python
workbook = load_workbook("template.xlsx")

original = workbook["Template"]

new_sheet = workbook.copy_worksheet(original)

new_sheet.title = "December Report"

workbook.save("monthly_report.xlsx")
```

This is useful when management requires the same report structure every month.

However, OpenPyXL does not preserve or copy every possible Excel object. Complex templates containing shapes, charts, macros and other advanced features should be tested before automated modification. [openpyxl.readthedocs.io](https://openpyxl.readthedocs.io/en/stable/tutorial.html?utm_source=chatgpt.com)

---

# Part E: Excel Formatting

## 29.17 Cell formatting using OpenPyXL

A professional MIS report should not simply contain raw numbers. It should present information in an understandable format.

```python
from openpyxl.styles import (
    Font,
    PatternFill,
    Alignment,
    Border,
    Side
)

sheet["A1"].font = Font(
    bold=True,
    color="FFFFFF",
    size=12
)

sheet["A1"].fill = PatternFill(
    fill_type="solid",
    fgColor="1F4E78"
)

sheet["A1"].alignment = Alignment(
    horizontal="center",
    vertical="center"
)
```

### Formatting components

| Component | Purpose |
|---|---|
| Font | Text appearance |
| PatternFill | Background color |
| Alignment | Text positioning |
| Border | Cell boundaries |
| Number format | Numerical display |
| Column width | Horizontal spacing |
| Row height | Vertical spacing |

---

## 29.18 Number formatting

Suppose a cell contains:

```python
sheet["B2"] = 1500000
```

Apply formatting:

```python
sheet["B2"].number_format = '#,##0.00'
```

Percentage:

```python
sheet["C2"] = 0.85

sheet["C2"].number_format = "0.00%"
```

Displayed value:

```text
85.00%
```

Currency:

```python
sheet["D2"].number_format = '"₹"#,##0.00'
```

Date:

```python
sheet["E2"].number_format = "dd-mmm-yyyy"
```

### Tricky interview question

What happens if you apply percentage formatting to the value `85`?

Excel displays:

```text
8500%
```

The underlying value should be `0.85` when representing 85%.

**Formatting changes how a value is displayed, not the underlying numerical value.**

---

## 29.19 Column width, freeze panes and filters

```python
sheet.column_dimensions["A"].width = 25

sheet.column_dimensions["B"].width = 18

sheet.row_dimensions[1].height = 25
```

Freeze the header row:

```python
sheet.freeze_panes = "A2"
```

Freeze the header row and first column:

```python
sheet.freeze_panes = "B2"
```

Enable filters:

```python
sheet.auto_filter.ref = sheet.dimensions
```

Merge title cells:

```python
sheet.merge_cells("A1:F1")

sheet["A1"] = "Monthly Business Performance"
```

These features make large business reports easier to navigate.

---

# Part F: Excel Formulas

## 29.20 Writing Excel formulas using Python

```python
sheet["A1"] = "Revenue"
sheet["B1"] = "Expenses"
sheet["C1"] = "Profit"

sheet["A2"] = 100000
sheet["B2"] = 70000

sheet["C2"] = "=A2-B2"
```

When Excel recalculates the workbook:

```text
Profit = 30,000
```

For multiple rows:

```python
for row in range(2, 101):

    sheet[f"D{row}"] = (
        f"=B{row}-C{row}"
    )
```

This automatically generates 100 rows of calculations.

---

## 29.21 Important Excel formulas for MIS reporting

| Formula | Purpose |
|---|---|
| `SUM()` | Calculate totals |
| `AVERAGE()` | Calculate mean |
| `COUNT()` | Count numerical cells |
| `COUNTA()` | Count non-empty cells |
| `MIN()` | Find minimum |
| `MAX()` | Find maximum |
| `IF()` | Conditional logic |
| `IFS()` | Multiple conditions |
| `SUMIF()` | Conditional summation |
| `SUMIFS()` | Summation using multiple conditions |
| `COUNTIF()` | Conditional counting |
| `COUNTIFS()` | Counting using multiple conditions |
| `AVERAGEIF()` | Conditional average |
| `VLOOKUP()` | Vertical lookup |
| `XLOOKUP()` | Flexible lookup |
| `INDEX()` | Retrieve value at a position |
| `MATCH()` | Find matching position |
| `IFERROR()` | Handle formula errors |
| `TODAY()` | Current date |
| `EOMONTH()` | Calculate month-end date |
| `UNIQUE()` | Retrieve distinct values |
| `FILTER()` | Filter data dynamically |
| `SORT()` | Sort data |

Some newer functions require compatible spreadsheet applications.

---

## 29.22 Relative vs absolute cell references

Suppose column A contains revenue and cell B1 contains a tax rate.

```excel
=A2*$B$1
```

When copied to subsequent rows:

```excel
=A3*$B$1
=A4*$B$1
=A5*$B$1
```

The revenue row changes, but the tax rate reference remains fixed.

| Reference | Meaning |
|---|---|
| `A1` | Relative row and column |
| `$A$1` | Fixed row and column |
| `$A1` | Fixed column |
| `A$1` | Fixed row |

This is especially important when automatically generating formula-based reports.

---

## 29.23 SUMIF vs SUMIFS

Consider the following dataset.

| Region | Month | Revenue |
|---|---|---:|
| West | October | 250000 |
| South | October | 150000 |
| West | November | 140000 |
| North | November | 90000 |

Calculate total West region revenue:

```excel
=SUMIF(A2:A5,"West",C2:C5)
```

Result:

```text
390000
```

Calculate West region revenue specifically for November:

```excel
=SUMIFS(C2:C5,A2:A5,"West",B2:B5,"November")
```

Result:

```text
140000
```

### Equivalent Pandas

```python
result = df.loc[
    (df["region"] == "West")
    & (df["month"] == "November"),
    "revenue"
].sum()
```

### Equivalent SQL

```sql
SELECT SUM(revenue)
FROM sales
WHERE region = 'West'
AND month = 'November';
```

These are three different ways to perform the same business operation.

---

## 29.24 COUNTIF vs COUNTIFS

Suppose column A contains processing status.

```excel
=COUNTIF(A2:A100,"Completed")
```

Counts completed jobs.

Suppose column B contains the application module.

```excel
=COUNTIFS(A2:A100,"Completed",B2:B100,"Interact")
```

Counts completed Interact jobs.

This could be used for document processing, task management, case tracking and operational productivity reports.

---

## 29.25 IF and nested conditions

```excel
=IF(B2>=C2,"Target Achieved","Below Target")
```

For multiple conditions:

```excel
=IF(B2<0,"Critical",IF(B2<C2,"High","Normal"))
```

Equivalent Python:

```python
if revenue < 0:
    status = "Critical"

elif revenue < target:
    status = "High"

else:
    status = "Normal"
```

Excel formulas are essentially spreadsheet-level programming expressions.

---

# Part G: Excel Lookup Functions

## 29.26 What is VLOOKUP?

VLOOKUP retrieves corresponding information from another table using a lookup value.

Suppose you have an employee table.

| Employee ID | Employee |
|---|---|
| 101 | Amit |
| 102 | Neha |

And a salary master table.

| Employee ID | Salary |
|---|---:|
| 101 | 50000 |
| 102 | 80000 |

Formula:

```excel
=VLOOKUP(A2,SalaryMaster!A2:B100,2,FALSE)
```

| Argument | Meaning |
|---|---|
| `A2` | Lookup value |
| `SalaryMaster!A2:B100` | Lookup table |
| `2` | Return second column |
| `FALSE` | Require exact matching |

Result for employee 101:

```text
50000
```

### Limitations of VLOOKUP

The lookup column ordinarily needs to be the first column of the selected lookup range. The numerical column index can also become fragile when spreadsheet structure changes.

---

## 29.27 What is XLOOKUP?

XLOOKUP is a more flexible lookup function available in compatible modern spreadsheet applications.

```excel
=XLOOKUP(
    A2,
    SalaryMaster!A2:A100,
    SalaryMaster!B2:B100,
    "Not Found"
)
```

It separately specifies the lookup and return ranges.

| VLOOKUP | XLOOKUP |
|---|---|
| Uses column position | Uses explicit return range |
| Normally searches the first selected column | Can use independent lookup ranges |
| Exact match often explicitly specified | Exact match by default |
| More sensitive to column insertion | More flexible |
| Older Excel compatibility | Requires compatible newer Excel versions |

---

## 29.28 INDEX and MATCH

```excel
=INDEX(B2:B100,MATCH(E2,A2:A100,0))
```

`MATCH()` identifies the position of the lookup value.

`INDEX()` retrieves the corresponding value.

This combination provides a flexible alternative to VLOOKUP.

---

## 29.29 Excel lookups vs Pandas merges

Pandas equivalent:

```python
result = employees.merge(
    salaries,
    on="employee_id",
    how="left",
    validate="many_to_one"
)
```

SQL equivalent:

```sql
SELECT
    e.employee_id,
    e.name,
    s.salary
FROM employees e
LEFT JOIN salaries s
    ON e.employee_id = s.employee_id;
```

### Application to your judicial master data

Suppose an Excel workbook contains raw court names, while another contains verified court IDs.

```python
normalized = documents.merge(

    court_master,

    on="court_alias",

    how="left",

    validate="many_to_one"
)
```

This is conceptually similar to performing a lookup against an authoritative master dataset.

For millions of judicial records, database joins or Pandas merges are generally more appropriate than maintaining millions of spreadsheet lookup formulas.

---

# Part H: Formula Evaluation — Important Interview Concept

## 29.30 Can OpenPyXL calculate Excel formulas?

**No. OpenPyXL writes and reads formulas but does not execute Excel's calculation engine.**

```python
sheet["A1"] = 100

sheet["A2"] = 200

sheet["A3"] = "=SUM(A1:A2)"
```

OpenPyXL can save the formula, but it does not independently calculate the result as `300`.

The workbook generally needs to be recalculated by a compatible spreadsheet application. [openpyxl.readthedocs.io](https://openpyxl.readthedocs.io/en/2.6/usage.html?utm_source=chatgpt.com)

---

## 29.31 What is `data_only=True`?

```python
workbook = load_workbook(

    "report.xlsx",

    data_only=False
)
```

Reading a formula cell may return:

```text
=SUM(A1:A2)
```

Alternatively:

```python
workbook = load_workbook(

    "report.xlsx",

    data_only=True
)
```

This retrieves the cached result stored in the workbook, if available.

It may return:

```text
300
```

Or `None` if no calculated value has been stored.

The cached result may also be outdated.

**`data_only=True` does not recalculate formulas.** [openpyxl.readthedocs.io](https://openpyxl.readthedocs.io/en/stable/tutorial.html?utm_source=chatgpt.com)

---

## 29.32 Can XlsxWriter calculate formulas?

XlsxWriter also does not independently evaluate Excel formulas. By default, it stores a zero result and requests recalculation when the workbook is opened.

However, you can supply a calculated cached value yourself:

```python
worksheet.write_formula(
    "C2",
    "=A2-B2",
    None,
    30000
)
```

Here, `30000` is the result calculated separately by your application. [xlsxwriter.readthedocs.io](https://xlsxwriter.readthedocs.io/working_with_formulas.html?utm_source=chatgpt.com)

### Recommended architecture

```text
Python / SQL
     ↓
Calculate Verified Metrics
     ↓
Write Excel Values and Formulas
     ↓
Excel Recalculates When Edited
```

This is particularly important for automated reports that are generated and consumed on servers without Microsoft Excel installed.

---

# Part I: Conditional Formatting and Data Validation

## 29.33 What is conditional formatting?

Conditional formatting changes a cell's appearance based on specified conditions.

For example:

| Region | Target achievement | Status |
|---|---:|---|
| West | 50% | 🔴 Critical |
| South | 70% | 🟠 Below target |
| North | 100% | 🟢 Achieved |

This is commonly known as RAG status in business reporting:

**RAG = Red, Amber, Green.**

Do not confuse this with Retrieval-Augmented Generation.

### OpenPyXL example

```python
from openpyxl.formatting.rule import CellIsRule
from openpyxl.styles import PatternFill

red_fill = PatternFill(

    fill_type="solid",

    fgColor="FFC7CE"
)

sheet.conditional_formatting.add(

    "D2:D100",

    CellIsRule(

        operator="lessThan",

        formula=["0.75"],

        fill=red_fill
    )
)
```

Cells containing a percentage below 75% will receive the specified formatting when displayed by a compatible application.

---

## 29.34 Color scales and data bars

```python
from openpyxl.formatting.rule import ColorScaleRule

sheet.conditional_formatting.add(

    "D2:D100",

    ColorScaleRule(

        start_type="min",
        start_color="F8696B",

        mid_type="percentile",
        mid_value=50,
        mid_color="FFEB84",

        end_type="max",
        end_color="63BE7B"
    )
)
```

Color scales visualize relative performance.

However, for management alerts based on fixed business targets, explicit threshold-based rules are preferable because relative color scales can make poor results appear favorable when every region is underperforming.

---

## 29.35 What is data validation?

Data validation restricts the values users can enter through ordinary spreadsheet editing.

Suppose a contract status column should contain only:

```text
Draft
Review
Approved
Executed
```

Implementation:

```python
from openpyxl.worksheet.datavalidation import (
    DataValidation
)

validation = DataValidation(

    type="list",

    formula1='"Draft,Review,Approved,Executed"',

    allow_blank=False
)

validation.showErrorMessage = True

validation.errorStyle = "stop"

validation.errorTitle = "Invalid Status"

validation.error = "Select an approved status."

sheet.add_data_validation(validation)

validation.add("D2:D1000")
```

This creates a dropdown list and validation rule.

### Important limitation

Spreadsheet validation is not a substitute for backend validation.

A user could modify the file programmatically or use editing operations that bypass ordinary spreadsheet validation.

When importing an Excel file into your application, validate it again using Python, Pydantic or another appropriate validation mechanism.

---

# Part J: Pivot Tables and Excel Charts

## 29.36 What is a pivot table?

A pivot table summarizes large amounts of tabular information.

Consider:

| Region | Month | Revenue |
|---|---|---:|
| West | October | 25L |
| South | October | 15L |
| West | November | 14L |
| South | November | 12L |

A pivot-style report:

| Region | October | November |
|---|---:|---:|
| West | 25L | 14L |
| South | 15L | 12L |

### Generate using Pandas

```python
pivot = pd.pivot_table(

    df,

    index="region",

    columns="month",

    values="revenue",

    aggfunc="sum",

    margins=True,

    margins_name="Total"
)
```

Export:

```python
pivot.to_excel(
    "regional_summary.xlsx"
)
```

### Important distinction

`pd.pivot_table()` generates an aggregated DataFrame. Exporting it does not automatically create an interactive native Excel PivotTable object.

If interactive PivotTables are required, consider a compatible existing workbook template or Excel automation tools and verify that the required features are preserved.

---

## 29.37 Creating Excel charts with OpenPyXL

Suppose worksheet data contains:

| Month | Revenue |
|---|---:|
| August | 40 |
| September | 45 |
| October | 50 |
| November | 35 |

```python
from openpyxl.chart import (
    BarChart,
    Reference
)

chart = BarChart()

chart.title = "Monthly Revenue"

chart.x_axis.title = "Month"

chart.y_axis.title = "Revenue in Lakhs"

data = Reference(

    sheet,

    min_col=2,

    min_row=1,

    max_row=5
)

categories = Reference(

    sheet,

    min_col=1,

    min_row=2,

    max_row=5
)

chart.add_data(
    data,
    titles_from_data=True
)

chart.set_categories(categories)

sheet.add_chart(
    chart,
    "D2"
)
```

The generated workbook contains an embedded Excel chart.

### Choosing the correct chart

| Chart | Suitable use |
|---|---|
| Bar chart | Compare regions or departments |
| Line chart | Show monthly revenue trends |
| Stacked bar chart | Compare category contributions |
| Pie chart | Show limited categories contributing to a whole |
| Scatter chart | Investigate relationships |
| Histogram | Analyze distributions |
| Combo chart | Compare related metrics using different representations |

We will study visualization techniques in greater detail in Phase 3.

---

# Part K: XlsxWriter

## 29.38 Create a new workbook

```python
import xlsxwriter

workbook = xlsxwriter.Workbook(
    "business_report.xlsx"
)

worksheet = workbook.add_worksheet(
    "Summary"
)

worksheet.write("A1", "Revenue")

worksheet.write("B1", 1500000)

workbook.close()
```

XlsxWriter uses zero-based numerical coordinates:

```python
worksheet.write(
    0,
    0,
    "Revenue"
)
```

This writes to `A1`.

### OpenPyXL vs XlsxWriter indexing

| OpenPyXL | XlsxWriter |
|---|---|
| `sheet.cell(1, 1)` | `worksheet.write(0, 0, value)` |
| One-based coordinates | Zero-based coordinates |
| A1 notation supported | A1 notation supported |

---

## 29.39 Create reusable formatting objects

```python
header_format = workbook.add_format({

    "bold": True,

    "font_color": "white",

    "bg_color": "#17365D",

    "align": "center",

    "border": 1
})

currency_format = workbook.add_format({

    "num_format": '"₹"#,##0.00'

})

percentage_format = workbook.add_format({

    "num_format": "0.00%"

})
```

Apply:

```python
worksheet.write(
    "A1",
    "Revenue",
    header_format
)

worksheet.write(
    "A2",
    1500000,
    currency_format
)
```

Reusing formatting objects makes report generation more consistent and maintainable.

---

## 29.40 Generate an Excel report using Pandas and XlsxWriter

```python
with pd.ExcelWriter(

    "monthly_report.xlsx",

    engine="xlsxwriter"

) as writer:

    df.to_excel(

        writer,

        sheet_name="Sales",

        index=False
    )

    workbook = writer.book

    worksheet = writer.sheets["Sales"]

    worksheet.freeze_panes(1, 0)

    worksheet.set_column(
        "A:A",
        22
    )

    worksheet.set_column(
        "B:F",
        18
    )
```

This combines the analytical capabilities of Pandas with the formatting capabilities of XlsxWriter.

---

# Part L: Processing Large Excel Files

## 29.41 Why can Excel automation consume substantial memory?

An Excel workbook contains more than raw numerical values.

It may include cell objects, formatting, formulas, strings, charts, relationships and worksheet metadata.

A compressed workbook can expand significantly when parsed into Python objects.

Therefore, a 100 MB Excel file does not necessarily require only 100 MB of RAM.

---

## 29.42 OpenPyXL read-only mode

```python
from openpyxl import load_workbook

workbook = load_workbook(

    "large_dataset.xlsx",

    read_only=True,

    data_only=True
)

sheet = workbook.active

try:

    for row in sheet.iter_rows(
        values_only=True
    ):

        process_row(row)

finally:

    workbook.close()
```

This is useful when you need to process worksheet records sequentially without constructing ordinary editable cell objects for the entire sheet.

OpenPyXL also provides a write-only worksheet mode for large sequential exports. [openpyxl.readthedocs.io](https://openpyxl.readthedocs.io/en/stable/optimized.html?highlight=write_only\&utm_source=chatgpt.com)

---

## 29.43 OpenPyXL write-only mode

```python
from openpyxl import Workbook

workbook = Workbook(
    write_only=True
)

sheet = workbook.create_sheet(
    "Transactions"
)

sheet.append([
    "Transaction ID",
    "Revenue",
    "Expenses"
])

for record in transaction_generator():

    sheet.append([

        record["transaction_id"],

        record["revenue"],

        record["expenses"]

    ])

workbook.save("large_export.xlsx")
```

This avoids retaining all ordinary editable worksheet cells in memory.

However, random access and certain workbook operations are restricted in this mode.

---

## 29.44 XlsxWriter constant-memory mode

```python
workbook = xlsxwriter.Workbook(

    "large_report.xlsx",

    {
        "constant_memory": True
    }
)

worksheet = workbook.add_worksheet()

for row_index, record in enumerate(
    transaction_generator()
):

    worksheet.write_row(

        row_index,

        0,

        [
            record["transaction_id"],
            record["revenue"],
            record["expenses"]
        ]
    )

workbook.close()
```

In constant-memory mode, data should be written sequentially by row. Some features, including worksheet tables, are unavailable. [xlsxwriter.readthedocs.io](https://xlsxwriter.readthedocs.io/working_with_tables.html?utm_source=chatgpt.com)

### Interview question

Can you use `chunksize` with `pd.read_excel()` in the same way as `pd.read_csv()`?

Ordinary `pd.read_excel()` does not expose the same chunk iterator interface as `read_csv()`.

For very large Excel datasets, consider OpenPyXL read-only iteration or converting the data into a more suitable analytical format.

---

## 29.45 Exporting millions of records

Suppose your judicial dataset contains five million records.

A single Excel worksheet cannot accommodate all records.

Possible solutions:

| Approach | Suitable use |
|---|---|
| Multiple worksheets | Moderately large business exports |
| Multiple workbooks | Department-specific exports |
| CSV | Large tabular data exchange |
| Parquet | Large analytical datasets |
| PostgreSQL | Operational and relational storage |
| Aggregated Excel report | Management reporting |

For a five-million-document judicial dataset, I would generally generate an aggregated Excel summary and retain the complete dataset in PostgreSQL, Parquet or another appropriate storage system.

---

# Part M: Excel and Database Integration

## 29.46 PostgreSQL to Excel

Suppose management requests a monthly LLM usage report.

```python
import os
import pandas as pd

from sqlalchemy import create_engine, text

engine = create_engine(
    os.environ["DATABASE_URL"]
)
```

Query:

```python
query = text("""
    SELECT

        module,

        COUNT(*) AS requests,

        SUM(input_tokens) AS input_tokens,

        SUM(output_tokens) AS output_tokens

    FROM llm_usage

    WHERE created_at >= :start_date
      AND created_at < :end_date

    GROUP BY module
""")
```

Execute:

```python
with engine.connect() as connection:

    df = pd.read_sql_query(

        query,

        connection,

        params={
            "start_date": "2026-11-01T00:00:00+05:30",
            "end_date": "2026-12-01T00:00:00+05:30"
        }
    )
```

Export:

```python
df.to_excel(

    "november_llm_usage.xlsx",

    index=False
)
```

This is directly applicable to your administrative LLM usage dashboard covering Ask, Interact and Draft.

---

## 29.47 Excel to PostgreSQL

```python
df = pd.read_excel(
    "transactions.xlsx"
)

df.to_sql(

    "staging_transactions",

    engine,

    if_exists="append",

    index=False,

    chunksize=1000
)
```

This loads records into a staging table.

A production ETL pipeline should then validate and upsert the records into the authoritative transaction table.

```text
Excel Upload
     ↓
Read Workbook
     ↓
Validate Required Columns
     ↓
Normalize Data Types
     ↓
Check Duplicates
     ↓
Staging Table
     ↓
Validated Upsert
     ↓
Production Table
```

Avoid blindly using:

```python
if_exists="replace"
```

against an important production table, because replacing it can destroy existing table data and associated schema definitions.

---

## 29.48 Processing an uploaded Excel workbook through FastAPI

```python
from io import BytesIO

from fastapi import (
    FastAPI,
    UploadFile,
    File,
    HTTPException
)

import pandas as pd

app = FastAPI()

MAX_FILE_SIZE = 10 * 1024 * 1024


@app.post("/upload-transactions")
def upload_transactions(
    file: UploadFile = File(...)
):

    content = file.file.read(
        MAX_FILE_SIZE + 1
    )

    if len(content) > MAX_FILE_SIZE:

        raise HTTPException(
            status_code=413,
            detail="File is too large"
        )

    try:

        df = pd.read_excel(
            BytesIO(content),
            engine="openpyxl"
        )

    except Exception:

        raise HTTPException(
            status_code=400,
            detail="Invalid Excel workbook"
        )

    required = {
        "transaction_id",
        "revenue",
        "expenses"
    }

    if not required.issubset(df.columns):

        raise HTTPException(
            status_code=422,
            detail="Required columns are missing"
        )

    return {

        "filename": file.filename,

        "record_count": len(df),

        "status": "validated_columns"
    }
```

This example performs basic size, parsing and column checks. It does not yet validate every record or persist data.

For production, enforce upload limits at the infrastructure layer and protect parsers against oversized decompressed content and malicious files.

This approach could also support your case-tracking system, where users upload an Excel sheet containing multiple CNR numbers for processing.

---

# Part N: Excel Security

## 29.49 What is spreadsheet formula injection?

Spreadsheet formula injection occurs when untrusted text is interpreted as a spreadsheet formula instead of ordinary data.

For example, a customer name or scraped document title might begin with:

```text
=1+1
```

Instead of displaying that string as text, a spreadsheet-writing library may create a formula.

This is particularly relevant when exporting user-generated information, scraped records and LLM outputs.

### XlsxWriter protection

```python
workbook = xlsxwriter.Workbook(

    "safe_export.xlsx",

    {
        "strings_to_formulas": False,

        "strings_to_urls": False
    }
)
```

For untrusted text fields, explicitly using `write_string()` provides clearer control over their intended type.

```python
worksheet.write_string(
    "A2",
    untrusted_document_title
)
```

Trusted application-defined formulas can still be written explicitly using `write_formula()`.

### Other security considerations

| Risk | Protection |
|---|---|
| Formula injection | Write untrusted fields explicitly as text |
| Sensitive information exposure | Apply authorization before exporting |
| Malicious uploaded workbook | Validate and isolate parsing |
| Excessive file size | Apply resource and upload limits |
| Macro execution | Do not execute untrusted macros |
| Unauthorized report delivery | Validate report recipients |
| Temporary file exposure | Use restricted storage and cleanup |
| Leaked API credentials | Store credentials outside report content |

Spreadsheet password protection and sheet locking should not be treated as substitutes for application-level access control.

---

# Part O: Practical Project — Automated Monthly Business MIS Workbook

This is one of the most useful practical projects for your upcoming interview.

It demonstrates Python programming, Excel automation, analytical calculations, data visualization, business reporting and potential AI integration in one application.

## 29.50 Problem statement

A company wants an automatically generated monthly report containing:

| Worksheet | Information |
|---|---|
| Executive Summary | Overall company performance |
| Monthly KPIs | Revenue, expenses, profit and growth |
| Regional Performance | Region-wise calculations |
| Raw Data | Original analytical dataset |
| Alerts | Critical and underperforming regions |

The workbook should also contain charts, conditional formatting and consistent numerical representations.

---

## 29.51 Step 1: Create the business dataset

```python
import pandas as pd
import numpy as np

df = pd.DataFrame({

    "month": [
        "2026-10",
        "2026-10",
        "2026-10",
        "2026-11",
        "2026-11",
        "2026-11"
    ],

    "region": [
        "West",
        "South",
        "North",
        "West",
        "South",
        "North"
    ],

    "revenue": [
        2500000,
        1500000,
        1000000,
        1400000,
        1200000,
        900000
    ],

    "expenses": [
        1500000,
        900000,
        600000,
        1600000,
        900000,
        600000
    ],

    "target": [
        2600000,
        1600000,
        1000000,
        2800000,
        1700000,
        1000000
    ]
})
```

This is the same illustrative business scenario we have been using across Pandas, SQL and API development lessons.

---

## 29.52 Step 2: Calculate business metrics

```python
df["profit"] = (

    df["revenue"]

    - df["expenses"]
)

df["profit_margin"] = (

    df["profit"]

    / df["revenue"].replace(0, np.nan)
)

df["target_achievement"] = (

    df["revenue"]

    / df["target"].replace(0, np.nan)
)
```

Notice that profit margin and target achievement are stored as fractions.

For example:

```text
0.40 → 40%

0.1143 → 11.43%
```

This is intentional because Excel will apply percentage formatting.

---

## 29.53 Step 3: Generate monthly summaries

```python
monthly = (

    df.groupby(

        "month",

        as_index=False

    ).agg(

        revenue=("revenue", "sum"),

        expenses=("expenses", "sum"),

        profit=("profit", "sum"),

        target=("target", "sum")
    )

    .sort_values("month")
)
```

```python
monthly["profit_margin"] = (

    monthly["profit"]

    / monthly["revenue"].replace(0, np.nan)
)

monthly["target_achievement"] = (

    monthly["revenue"]

    / monthly["target"].replace(0, np.nan)
)

monthly["revenue_growth"] = (

    monthly["revenue"]

    .pct_change(fill_method=None)
)
```

Expected results:

| KPI | October | November |
|---|---:|---:|
| Revenue | ₹50 lakh | ₹35 lakh |
| Expenses | ₹30 lakh | ₹31 lakh |
| Profit | ₹20 lakh | ₹4 lakh |
| Profit margin | 40% | 11.43% |
| Target achievement | 96.15% | 63.64% |
| Revenue growth | N/A | -30% |

---

## 29.54 Step 4: Generate alerts

```python
conditions = [

    df["profit"] < 0,

    df["target_achievement"].isna()
    | df["profit_margin"].isna(),

    df["target_achievement"] < 0.75,

    df["profit_margin"] < 0.20
]

choices = [

    "Critical",

    "Data unavailable",

    "High",

    "Medium"
]

df["alert"] = np.select(

    conditions,

    choices,

    default="Normal"
)
```

```python
alerts = df[
    df["alert"] != "Normal"
].copy()
```

November alerts:

| Region | Alert | Reason |
|---|---|---|
| West | Critical | ₹2 lakh loss |
| South | High | 70.59% target achievement |
| North | Normal | No defined threshold triggered |

---

## 29.55 Step 5: Generate the professional Excel workbook

```python
def generate_mis_report(
    df,
    monthly,
    alerts,
    output_path
):

    with pd.ExcelWriter(

        output_path,

        engine="xlsxwriter",

        engine_kwargs={
            "options": {
                "strings_to_formulas": False,
                "strings_to_urls": False
            }
        }

    ) as writer:

        monthly.to_excel(

            writer,

            sheet_name="Monthly KPIs",

            index=False
        )

        df.to_excel(

            writer,

            sheet_name="Regional Performance",

            index=False
        )

        alerts.to_excel(

            writer,

            sheet_name="Alerts",

            index=False
        )

        workbook = writer.book

        currency_format = workbook.add_format({

            "num_format": '"₹"#,##0'

        })

        percentage_format = workbook.add_format({

            "num_format": "0.00%"

        })

        title_format = workbook.add_format({

            "bold": True,

            "font_size": 18,

            "font_color": "#17365D"

        })

        label_format = workbook.add_format({

            "bold": True,

            "bg_color": "#E7EEF8"

        })

        red_format = workbook.add_format({

            "bg_color": "#FFC7CE",

            "font_color": "#9C0006"

        })

        green_format = workbook.add_format({

            "bg_color": "#C6EFCE",

            "font_color": "#006100"

        })

        # Format the monthly KPI sheet

        monthly_sheet = writer.sheets[
            "Monthly KPIs"
        ]

        monthly_sheet.freeze_panes(1, 0)

        monthly_sheet.set_column(
            "A:A",
            18
        )

        monthly_sheet.set_column(
            "B:E",
            18,
            currency_format
        )

        monthly_sheet.set_column(
            "F:H",
            20,
            percentage_format
        )

        # Format regional performance

        regional_sheet = writer.sheets[
            "Regional Performance"
        ]

        regional_sheet.freeze_panes(1, 0)

        regional_sheet.set_column(
            "A:B",
            18
        )

        regional_sheet.set_column(
            "C:F",
            18,
            currency_format
        )

        regional_sheet.set_column(
            "G:H",
            20,
            percentage_format
        )

        regional_sheet.set_column(
            "I:I",
            22
        )

        regional_sheet.autofilter(

            0, 0,

            len(df),

            len(df.columns) - 1
        )

        regional_sheet.conditional_format(

            1, 5,

            len(df), 5,

            {

                "type": "cell",

                "criteria": "<",

                "value": 0,

                "format": red_format

            }
        )

        regional_sheet.conditional_format(

            1, 7,

            len(df), 7,

            {

                "type": "cell",

                "criteria": ">=",

                "value": 1,

                "format": green_format

            }
        )

        # Executive summary

        summary = workbook.add_worksheet(
            "Executive Summary"
        )

        summary.set_first_sheet()
        summary.activate()

        summary.set_column(
            "A:A",
            28
        )

        summary.set_column(
            "B:B",
            22
        )

        summary.write(

            "A1",

            "Monthly Business Performance",

            title_format
        )

        latest = monthly.iloc[-1]

        summary.write("A3", "Reporting Month", label_format)
        summary.write("B3", latest["month"])

        summary.write("A4", "Revenue", label_format)
        summary.write("B4", latest["revenue"], currency_format)

        summary.write("A5", "Expenses", label_format)
        summary.write("B5", latest["expenses"], currency_format)

        summary.write("A6", "Profit", label_format)
        summary.write("B6", latest["profit"], currency_format)

        summary.write("A7", "Profit Margin", label_format)
        summary.write(
            "B7",
            latest["profit_margin"],
            percentage_format
        )

        summary.write("A8", "Revenue Growth", label_format)
        summary.write(
            "B8",
            latest["revenue_growth"],
            percentage_format
        )

        # Revenue trend chart

        chart = workbook.add_chart({

            "type": "line"

        })

        chart.add_series({

            "name": "Revenue",

            "categories": [
                "Monthly KPIs",
                1, 0,
                len(monthly), 0
            ],

            "values": [
                "Monthly KPIs",
                1, 1,
                len(monthly), 1
            ]
        })

        chart.set_title({

            "name": "Monthly Revenue Trend"

        })

        chart.set_y_axis({

            "name": "Revenue (INR)"

        })

        summary.insert_chart(
            "D3",
            chart
        )
```

Execute:

```python
generate_mis_report(

    df,

    monthly,

    alerts,

    "monthly_mis_report.xlsx"
)
```

This example produces four worksheets, including the executive summary and embedded revenue chart. A separate raw-data worksheet could be added if the original input must be retained independently.

For the supplied dataset, all executive-summary values are available. A general-purpose implementation should explicitly handle missing KPI values and empty reporting periods.

---

# Part P: AI-Powered Excel Analysis

## 29.56 Can you send an entire Excel workbook to an LLM?

Depending on the application and model capabilities, you may be able to provide spreadsheet contents or extracted representations.

However, sending an entire large workbook directly to an LLM is not necessarily the best approach.

Problems include token consumption, context limits, numerical hallucinations, sensitive data exposure and difficulty performing precise aggregation.

### Better architecture

```text
User Uploads Excel
        ↓
Pandas / OpenPyXL Reads Workbook
        ↓
Identify Schema and Data Types
        ↓
Validate and Normalize Data
        ↓
SQL / Python Calculates Metrics
        ↓
LLM Interprets Verified Results
        ↓
Generate Insights / Charts / Report
```

---

## 29.57 Natural-language Excel analysis

Suppose a manager asks:

```text
Which region contributed most to the
November revenue decline?
```

Instead of sending thousands of transaction rows to the LLM, expose an analytical function.

```python
def compare_regional_revenue(df):

    comparison = df.pivot(

        index="region",

        columns="month",

        values="revenue"
    )

    comparison["change"] = (

        comparison["2026-11"]

        - comparison["2026-10"]
    )

    total_change = comparison[
        "change"
    ].sum()

    comparison["contribution_pct"] = (

        comparison["change"]

        / total_change

        * 100

        if total_change != 0

        else np.nan
    )

    return comparison.reset_index()
```

Expected output:

| Region | Revenue change | Contribution |
|---|---:|---:|
| West | -₹11 lakh | 73.33% |
| South | -₹3 lakh | 20% |
| North | -₹1 lakh | 6.67% |

The LLM receives these verified results and generates a natural-language explanation.

---

## 29.58 Excel analysis agent

For your proposed second interview project, you could implement an agent with the following tools.

| Tool | Responsibility |
|---|---|
| `inspect_workbook` | Identify worksheets and schemas |
| `profile_dataset` | Detect data quality issues |
| `calculate_kpis` | Calculate approved business metrics |
| `compare_periods` | Compare monthly performance |
| `analyze_region` | Calculate regional statistics |
| `detect_anomalies` | Identify unusual observations |
| `generate_chart` | Generate appropriate visualizations |
| `export_excel` | Generate a formatted workbook |
| `generate_summary` | Produce management insights |

The agent can determine which approved analytical operation is necessary to answer a question.

```text
User Question
      ↓
AI Agent
      ↓
Select Analytical Tool
      ↓
Execute Deterministic Python
      ↓
Validate Numerical Results
      ↓
Generate Explanation
      ↓
Display / Export Results
```

This demonstrates a much stronger engineering approach than building a chatbot that simply converts an Excel file into text and sends it to an LLM.

---

# Part Q: Automated Email Reporting

## 29.59 Send an Excel report as an email attachment

Python provides the `email` and `smtplib` modules for email construction and SMTP communication.

```python
import os
import smtplib
import ssl

from pathlib import Path
from email.message import EmailMessage


def send_report(report_path, recipient):

    path = Path(report_path)

    message = EmailMessage()

    message["Subject"] = (
        "Monthly Business Performance Report"
    )

    message["From"] = os.environ["SMTP_EMAIL"]

    message["To"] = recipient

    message.set_content(
        "Please find the monthly MIS report attached."
    )

    message.add_attachment(

        path.read_bytes(),

        maintype="application",

        subtype=(
            "vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        ),

        filename=path.name
    )

    with smtplib.SMTP_SSL(

        os.environ["SMTP_HOST"],

        465,

        context=ssl.create_default_context(),

        timeout=30

    ) as smtp:

        smtp.login(

            os.environ["SMTP_EMAIL"],

            os.environ["SMTP_PASSWORD"]
        )

        smtp.send_message(message)
```

For actual deployment, use the organization's approved email delivery service and authentication mechanism.

The recipient should also be authorized to receive the report.

---

## 29.60 Schedule automated reports

```cron
0 8 1 * * /opt/reporting/venv/bin/python /opt/reporting/main.py
```

This schedules report generation at 8 AM on the first day of every month, according to the applicable scheduler timezone.

A reliable implementation would calculate the previous completed reporting month.

```python
from datetime import date, timedelta

today = date.today()

current_month_start = today.replace(
    day=1
)

previous_month_end = (

    current_month_start

    - timedelta(days=1)
)

previous_month_start = (
    previous_month_end.replace(day=1)
)
```

### Production reporting workflow

```text
Scheduler
    ↓
Determine Reporting Period
    ↓
Extract Data
    ↓
Validate Completeness
    ↓
Calculate KPIs
    ↓
Generate AI Insights
    ↓
Create Excel Workbook
    ↓
Validate Generated Report
    ↓
Store Report
    ↓
Deliver to Authorized Recipients
    ↓
Record Delivery Status
```

Idempotency is important here too. If the scheduler retries a job, it should not unnecessarily send the same report multiple times.

---

# Part R: Performance Optimization

## 29.61 How to optimize Excel automation

| Problem | Recommended approach |
|---|---|
| Reading unnecessary columns | Use `usecols` |
| Loading every worksheet | Select required sheets |
| Very large workbook | Use sequential read-only processing |
| Large new workbook | Use write-only or constant-memory modes |
| Repeated formatting creation | Reuse style objects |
| Expensive row-by-row calculations | Use vectorized Pandas operations |
| Repeated database queries | Fetch appropriate aggregated datasets |
| Millions of raw records | Use Parquet or database storage |
| Huge email attachments | Use controlled report storage and authorized download links |
| Long-running report generation | Use durable background workers |
| Repeated LLM requests | Cache reusable validated insights where appropriate |

---

## 29.62 Estimate automation benefits

Suppose an organization manually generates a daily report.

| Activity | Manual time |
|---|---:|
| Download data | 15 minutes |
| Clean Excel files | 25 minutes |
| Calculate metrics | 20 minutes |
| Generate charts | 15 minutes |
| Write summary | 20 minutes |
| Send report | 5 minutes |
| **Total** | **100 minutes** |

Suppose the automated process requires five minutes of human oversight.

Daily human effort saved:

\[
100-5=95\text{ minutes}
\]

For 22 working days:

\[
95\times22=2090\text{ minutes}
\]

Approximately **34.83 hours of human effort saved per month**.

This is an illustrative ROI calculation. Actual savings should be measured against the organization's existing process.

Such calculations are useful during interviews because they demonstrate that you understand the business value of automation, not just its technical implementation.

---

# Part S: Practical Coding Interview Questions

## Question 1: Combine all Excel files in a folder

```python
from pathlib import Path
import pandas as pd

files = sorted(
    Path("reports").glob("*.xlsx")
)

if not files:
    raise ValueError("No Excel files found")

result = pd.concat(

    [
        pd.read_excel(file).assign(
            source_file=file.name
        )

        for file in files
    ],

    ignore_index=True
)
```

---

## Question 2: Remove duplicate invoice records

```python
df = pd.read_excel(
    "invoices.xlsx",
    dtype={
        "invoice_number": "string"
    }
)

df = df.drop_duplicates(

    subset=[
        "vendor_id",
        "invoice_number"
    ]
)
```

The appropriate uniqueness key depends on the business rules.

---

## Question 3: Generate department-wise worksheets

```python
with pd.ExcelWriter(

    "department_report.xlsx",

    engine="xlsxwriter"

) as writer:

    for department, group in df.groupby(
        "department"
    ):

        group.to_excel(

            writer,

            sheet_name=department,

            index=False
        )
```

For arbitrary department names, sanitize worksheet names and handle Excel's naming restrictions and duplicate names.

---

## Question 4: Highlight negative profits

```python
worksheet.conditional_format(

    "D2:D1000",

    {

        "type": "cell",

        "criteria": "<",

        "value": 0,

        "format": red_format

    }
)
```

---

## Question 5: Compare two Excel workbooks

```python
old = pd.read_excel(
    "previous.xlsx"
)

new = pd.read_excel(
    "current.xlsx"
)

comparison = old.merge(

    new,

    on="employee_id",

    how="outer",

    suffixes=("_old", "_new"),

    indicator=True,

    validate="one_to_one"
)
```

```python
added = comparison[
    comparison["_merge"] == "right_only"
]

removed = comparison[
    comparison["_merge"] == "left_only"
]
```

This is useful for employee reconciliation, subscription reconciliation, contract updates and judicial source synchronization.

---

## Question 6: Read formulas instead of their calculated values

```python
workbook = load_workbook(

    "report.xlsx",

    data_only=False
)
```

To retrieve available cached values:

```python
workbook = load_workbook(

    "report.xlsx",

    data_only=True
)
```

---

## Question 7: Add an Excel formula to every row

```python
for row in range(2, sheet.max_row + 1):

    sheet[f"E{row}"] = (
        f"=C{row}-D{row}"
    )
```

---

## Question 8: Generate Excel without saving it permanently to disk

```python
from io import BytesIO

buffer = BytesIO()

with pd.ExcelWriter(

    buffer,

    engine="xlsxwriter"

) as writer:

    df.to_excel(

        writer,

        index=False
    )

buffer.seek(0)
```

The buffer can be returned through an API or uploaded to object storage.

For large reports, disk-backed temporary files or object-storage workflows may provide better memory behavior.

---

# Part T: Important Interview Questions and Answers

| Interview question | Interview-ready answer |
|---|---|
| **1. What is Excel automation?** | Programmatically performing spreadsheet-related operations. |
| **2. Which Python libraries are used for Excel?** | Pandas, OpenPyXL, XlsxWriter and xlwings. |
| **3. Pandas vs OpenPyXL?** | Pandas focuses on data manipulation; OpenPyXL focuses on workbook-level operations. |
| **4. OpenPyXL vs XlsxWriter?** | OpenPyXL supports reading and modifying existing workbooks; XlsxWriter specializes in creating new workbooks. |
| **5. Can XlsxWriter edit an existing Excel file?** | No. |
| **6. What is a workbook?** | An entire Excel spreadsheet file. |
| **7. What is a worksheet?** | An individual sheet inside a workbook. |
| **8. What is a named range?** | A defined name that references cells or another supported spreadsheet expression. |
| **9. How do you read multiple worksheets?** | Use `pd.read_excel(..., sheet_name=None)`. |
| **10. How do you write multiple worksheets?** | Use `pd.ExcelWriter()`. |
| **11. Can OpenPyXL execute formulas?** | No. It reads and writes formula definitions. |
| **12. What does data_only=True do?** | Reads available cached formula values. |
| **13. What is conditional formatting?** | Cell appearance controlled by specified conditions. |
| **14. What is Excel data validation?** | Spreadsheet rules restricting supported user input. |
| **15. What is VLOOKUP?** | A vertical lookup function retrieving associated values. |
| **16. What is XLOOKUP?** | A flexible lookup function using explicit lookup and return ranges. |
| **17. SUMIF vs SUMIFS?** | Summation using one condition versus multiple conditions. |
| **18. COUNT vs COUNTA?** | Count numerical cells versus non-empty cells. |
| **19. What is a pivot table?** | A categorized aggregation and summarization of data. |
| **20. What is freeze panes?** | Keeping selected rows or columns visible while scrolling. |
| **21. What is read-only mode?** | A memory-efficient mode for sequential workbook reading. |
| **22. What is write-only mode?** | A memory-efficient mode for sequential worksheet generation. |
| **23. What is formula injection?** | Untrusted data being interpreted as spreadsheet formulas. |
| **24. How do you process large Excel files?** | Use selective reading, sequential processing and appropriate analytical storage formats. |
| **25. How do you export database data to Excel?** | Retrieve data using SQL or an ORM, then generate a workbook using Pandas or spreadsheet libraries. |
| **26. How do you automate report delivery?** | Use scheduled workflows and an approved email or notification service. |
| **27. Can Excel store five million rows in one worksheet?** | No. A modern worksheet is limited to 1,048,576 rows. |
| **28. What is an absolute reference?** | A cell reference with fixed row or column positions, such as `$A$1`. |
| **29. How do you integrate LLMs with Excel?** | Calculate and validate metrics through deterministic tools, then use the LLM for interpretation. |
| **30. How do you ensure report accuracy?** | Validate source data, reconcile totals, verify formulas and test generated outputs. |

---

# Part U: Scenario-Based Interview Questions

## Scenario 1: Management spends two hours every day creating Excel reports

**Suggested answer:**

I would first understand the manual reporting process, identify the source systems and define the required business metrics.

I would automate data extraction using APIs or SQL, perform data cleaning and transformation using Pandas, and generate formatted Excel reports using OpenPyXL or XlsxWriter.

I would introduce automated validation, scheduling and report delivery.

An LLM could additionally generate an executive summary based on verified business metrics.

---

## Scenario 2: Management provides an existing Excel template that cannot be changed

I would use OpenPyXL to populate the existing workbook instead of recreating it from scratch.

I would identify the required cells, named ranges and worksheets, then implement a reusable template-population service.

I would also test that important formatting, formulas, macros and other required workbook features remain intact.

---

## Scenario 3: Your generated report contains formulas, but the displayed values are zero

I would investigate whether the workbook has been recalculated.

Libraries such as OpenPyXL and XlsxWriter do not independently execute Excel's calculation engine.

For server-generated reports, I would calculate authoritative KPI values using Python or SQL and write those values directly or provide appropriate cached formula results.

---

## Scenario 4: You receive an Excel workbook containing 500,000 rows

I would first determine whether every column and row is needed.

For suitable workloads, I would use selective Pandas reads or OpenPyXL's read-only mode.

If the dataset needs repeated large-scale analysis, I would convert it to a more suitable format such as Parquet or load it into a database.

I would avoid loading and copying the complete dataset unnecessarily.

---

## Scenario 5: Your AI-generated Excel report contains incorrect numbers

I would separate numerical calculation from AI interpretation.

SQL or Python would calculate authoritative metrics, and the LLM would receive those verified results.

I would also validate generated numerical claims and use deterministic templates for critical financial figures.

---

## Scenario 6: Employees upload Excel sheets with incorrect or missing columns

I would introduce schema validation at the upload boundary.

The system would check required columns, data types, uniqueness and business rules.

Invalid records would be reported with row-level error information instead of silently entering the production database.

This would enable users to correct and resubmit the workbook.

---

## Scenario 7: Your daily report generation fails halfway through

I would generate the workbook into a temporary destination and publish it only after successful completion and validation.

The reporting job would have a persistent execution status.

A retry could regenerate the failed report using the same reporting-period identity without duplicating successful delivery events.

---

## Scenario 8: How would you build an AI-powered Excel chatbot?

I would extract worksheet data into structured DataFrames or an analytical database.

The LLM would identify the user's analytical intent and select from approved tools for aggregation, filtering, comparisons and chart generation.

Numerical computations would be performed deterministically.

The system would enforce data-access restrictions, validate results and allow users to export reports.

---

# Part V: Relating Excel Automation to Your Existing Projects

| Your project or feature | Excel automation application |
|---|---|
| Judicial metadata ingestion | Export normalized metadata |
| Supreme Court and High Court datasets | Generate aggregated court statistics |
| Court and judge master data | Import and reconcile master records |
| OCR benchmarks | Generate processing comparison reports |
| Document deduplication | Export duplicate and canonical mappings |
| Interact tabular mode | Export document-question answer matrices |
| LLM usage dashboard | Generate hourly, daily and monthly reports |
| Batch audit logs | Export success and failure summaries |
| Billing system | Generate subscription and quota reports |
| Case tracking | Import Excel files containing CNR numbers |
| Contract management | Generate renewal and expiry reports |
| Risk analysis | Export severity-based findings |
| Scraper monitoring | Generate successful and failed URL reports |
| OfflineLM | Export model benchmarking results |
| AI business analytics project | Automated executive MIS workbook |

## Interview-ready explanation

> I understand how to automate spreadsheet workflows using Python, including reading multiple data sources, transforming data with Pandas and generating structured Excel reports.
>
> I would use OpenPyXL for existing workbook templates and XlsxWriter for newly generated reports containing charts, conditional formatting and formulas.
>
> In an AI-powered reporting workflow, I would calculate business KPIs deterministically using SQL or Python, then use an LLM to generate executive insights from verified metrics.
>
> I would also implement validation, scheduling, error handling and monitoring to make the reporting process reliable and reduce repetitive manual effort.

Distinguish your existing implementations from proposed Excel automation capabilities when discussing your experience.

---

# Revision Cheat Sheet

| Operation | Python syntax |
|---|---|
| Read Excel | `pd.read_excel()` |
| Read all worksheets | `sheet_name=None` |
| Export DataFrame | `df.to_excel()` |
| Multiple worksheets | `pd.ExcelWriter()` |
| Open workbook | `load_workbook()` |
| Create workbook | `Workbook()` |
| Access cell | `sheet["A1"]` |
| Append row | `sheet.append()` |
| Create sheet | `create_sheet()` |
| Save workbook | `workbook.save()` |
| Freeze header | `sheet.freeze_panes = "A2"` |
| Apply filter | `sheet.auto_filter.ref` |
| Cell formatting | `Font()`, `PatternFill()` |
| Percentage format | `"0.00%"` |
| Write formula | `sheet["C2"] = "=A2-B2"` |
| Read cached results | `data_only=True` |
| Efficient reading | `read_only=True` |
| Efficient writing | `write_only=True` |
| XlsxWriter memory mode | `constant_memory=True` |
| Generate pivot summary | `pd.pivot_table()` |
| Conditional formatting | `conditional_format()` |
| Generate chart | `workbook.add_chart()` |
| Export in memory | `BytesIO()` |
| Send email | `EmailMessage`, `smtplib` |

---

# What Should You Prioritize for This Interview?

| Concept | Priority |
|---|---|
| Pandas Excel operations | Very High |
| OpenPyXL vs XlsxWriter | Very High |
| Multiple worksheet generation | Very High |
| Excel formulas | Very High |
| SUMIF and SUMIFS | Very High |
| VLOOKUP and XLOOKUP | Very High |
| Conditional formatting | Very High |
| Pivot tables | Very High |
| Automated MIS reporting | Very High |
| PostgreSQL-to-Excel integration | Very High |
| AI-powered Excel analysis | Very High |
| Scheduled report generation | Very High |
| Business KPI calculation | Very High |
| Large file optimization | High |
| Excel charts | High |
| Data validation | High |
| Formula evaluation limitations | High |
| Formula injection prevention | High |
| Excel template automation | High |
| Email delivery automation | High |
| Advanced VBA automation | Medium |
| Pywin32 and xlwings | Medium |

The examples are educational and have not been executed here. The business data and automation savings are illustrative, and the workbook-generation code is provided for implementation rather than as an already generated Excel file.

---

# The Most Important Takeaway

```text
PANDAS
    → Clean and analyze spreadsheet data

SQL
    → Retrieve and aggregate business information

OPENPYXL
    → Modify existing Excel workbooks

XLSXWRITER
    → Generate professional Excel reports

PYDANTIC
    → Validate uploaded information

LLM
    → Generate business insights

FASTAPI
    → Expose reporting capabilities

SCHEDULER
    → Automate recurring workflows

EMAIL SERVICE
    → Deliver reports

MONITORING
    → Track reliability and failures
```

**A strong AI Engineer should be able to replace hours of manual spreadsheet reporting with a reliable, automated Python and AI-powered workflow.**

---

# Preparation Progress: 29/48 Topics (60.42%)

| Phase | Completed | Progress |
|---|---:|---:|
| Phase 1: AI and Automation | 17/17 | ✅ 100% |
| Phase 2: Python Development | 12/17 | 70.59% |
| Phase 3: Dashboard and MIS Development | 0/14 | 0% |
| **Overall** | **29/48** | **60.42%** |

`████████████░░░░░░░░` **60.42%**

---

# Next: Topic 30 — PDF, CSV, JSON and Document Processing

This topic will be particularly relevant to your existing legal technology experience.

| Upcoming concept | What you will learn |
|---|---|
| File handling | Reading and writing files |
| Text vs binary files | Understanding file representations |
| Encoding | ASCII, UTF-8 and Unicode |
| CSV processing | Tabular file extraction |
| JSON processing | Structured information |
| JSONL | Large-scale incremental processing |
| Serialization | Convert objects into transferable representations |
| XML | Hierarchical structured information |
| YAML | Configuration files |
| PDF internal structure | Pages, objects, fonts and content streams |
| PyMuPDF | Fast PDF extraction |
| pdfplumber | Text and table extraction |
| pypdf | PDF manipulation |
| OCR | Extract text from scanned documents |
| Tesseract | Open-source OCR |
| AWS Textract | Document text and structure extraction |
| Layout analysis | Preserve document structure |
| Table extraction | Extract financial and legal tables |
| DOCX processing | Word document extraction |
| Document classification | Identify document types |
| Chunking | Prepare documents for LLMs |
| Streaming file processing | Handle large documents efficiently |
| S3 integration | Cloud document storage |
| Document extraction pipelines | Combine parsers, OCR and AI |
| Practical project | Intelligent Document Processing system |

This will help you explain how to build an **Intelligent Document Processing (IDP) system** capable of handling PDFs, scanned judgments, rental agreements, bank statements, invoices, Excel files and other business documents.

Say **Next** to continue with Topic 30.