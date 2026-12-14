# Topic 40: Matplotlib, Seaborn and Data Visualization

Data visualization is one of the most important skills for your target AI Engineer role because it directly addresses dashboard development, automated MIS reporting and converting raw business data into meaningful insights.

Knowing how to calculate KPIs is only half the job. You also need to communicate those results in a way that management can understand quickly.

In this topic, we will cover visualization fundamentals, Matplotlib, Seaborn, chart selection, customization, automated chart generation and AI-powered visualization.

# Part A: Data Visualization Fundamentals

## 40.1 What is data visualization?

Data visualization is the graphical representation of information using charts, graphs, tables and other visual elements to communicate patterns, trends and relationships.

Suppose management receives the following data:

| Month | Revenue | Expenses | Profit |
| --- | --- | --- | --- |
| August | ₹40L | ₹25L | ₹15L |
| September | ₹45L | ₹28L | ₹17L |
| October | ₹50L | ₹30L | ₹20L |
| November | ₹35L | ₹31L | ₹4L |

The same information can be represented visually:

RevenueExpensesProfit

₹0L₹15L₹30L₹45L₹60LAugSepOctNov

The chart immediately reveals that revenue and profit declined in November while expenses continued to increase.

A good visualization reduces the effort required to understand information.

## 40.2 Choosing the correct chart

| Business question | Suitable visualization |
| --- | --- |
| How has revenue changed over time? | Line chart |
| Which region generates the highest revenue? | Bar chart |
| What proportion of tokens does each AI module consume? | Donut or pie chart |
| How are API response times distributed? | Histogram |
| Are input tokens associated with latency? | Scatter plot |
| Which model has more variable response times? | Box plot |
| How are numerical variables correlated? | Heatmap |
| What is the cumulative contribution of failure categories? | Pareto chart |
| How do actual sales compare with targets? | Grouped bar chart |
| How did revenue become net profit? | Waterfall chart |
| How do customers progress through sales stages? | Funnel chart |
| What are the most important current business numbers? | KPI cards |

Chart selection should depend on the analytical question, not merely visual appearance.

## 40.3 Python visualization libraries

| Library | Best suited for |
| --- | --- |
| Matplotlib | Highly customizable charts and static reports |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts and dashboards |
| Bokeh | Interactive browser-based visualizations |
| Altair | Declarative statistical visualization |
| Pandas plotting | Quick exploratory charts |
| Streamlit | Complete interactive data applications |
| Plotly Dash | Customized analytical web applications |

For your interview, prioritize Matplotlib, Seaborn, Plotly and Streamlit.

# Part B: Matplotlib Fundamentals

## 40.4 What is Matplotlib?

Matplotlib is a Python library for creating static, animated and interactive visualizations.

It provides extensive control over charts, axes, labels, annotations, legends, colors, layout and export formats.

Installation:

```bash
pip install matplotlib seaborn pandas numpy
```

## 40.5 Your first Matplotlib chart

```python
import matplotlib.pyplot as pltmonths = ["Aug", "Sep", "Oct", "Nov"]revenue = [40, 45, 50, 35]plt.plot(months, revenue, marker="o")plt.title("Monthly Revenue")plt.xlabel("Month")plt.ylabel("Revenue (₹ lakh)")plt.show()
```

₹30L₹36L₹42L₹48L₹54LAugSepOctNov

## 40.6 Matplotlib architecture

Understanding the internal chart structure is a common interview topic.

| Component | Meaning |
| --- | --- |
| Figure | Entire visualization canvas |
| Axes | Individual plotting area |
| Axis | Coordinate axis controlling ticks and scale |
| Artist | Drawable Matplotlib object |
| Line2D | Object representing a plotted line |
| Legend | Identifies plotted data series |
| Ticks | Reference positions along axes |
| Backend | System responsible for rendering or displaying figures |

Important: Axes and Axis are different concepts. A Figure can contain multiple Axes, and each ordinary two-dimensional Axes has an X-axis and Y-axis.

## 40.7 Pyplot API vs object-oriented API

Matplotlib provides two common plotting interfaces.

Pyplot approach

```python
plt.plot(months, revenue)plt.title("Revenue")plt.xlabel("Month")plt.show()
```

Object-oriented approach

```python
fig, ax = plt.subplots(figsize=(8, 4))ax.plot(months, revenue, marker="o")ax.set_title("Revenue")ax.set_xlabel("Month")ax.set_ylabel("Revenue (₹ lakh)")plt.show()
```

| Pyplot API | Object-oriented API |
| --- | --- |
| Convenient for quick charts | Explicit control over figures and axes |
| Uses implicit current figure and axes | Uses explicit objects |
| Suitable for exploratory notebooks | Suitable for reusable application code |
| Simpler for basic plotting | Easier to manage complex layouts |

For production MIS report generation, prefer the object-oriented API.

## 40.8 Matplotlib backends

A backend is responsible for rendering a Matplotlib figure.

| Backend | Purpose |
| --- | --- |
| Agg | Non-interactive image rendering |
| TkAgg | Interactive desktop visualization using Tk |
| QtAgg | Interactive visualization using Qt |
| SVG | Vector graphic output |
| PDF | PDF output |
| Notebook backends | Visualization within notebooks |

For your FastAPI or AWS background-processing services, you generally do not need a graphical window. You need to generate charts and save them as files or return them through an API.

```python
import matplotlibmatplotlib.use("Agg")import matplotlib.pyplot as plt
```

Agg supports rendering images in environments without graphical displays.

Matplotlib 3.7.0 documentation

# Part C: Line Charts and Bar Charts

## 40.9 Line chart

Line charts are particularly suitable for displaying trends over time.

Applications include monthly revenue, daily LLM token consumption, CPU utilization, customer growth and processing throughput.

```python
fig, ax = plt.subplots(figsize=(9, 5))ax.plot(    months,    revenue,    marker="o",    linewidth=2,    label="Revenue")ax.set_title("Monthly Revenue Trend")ax.set_xlabel("Month")ax.set_ylabel("Revenue (INR lakh)")ax.legend()ax.grid(alpha=0.3)plt.show()
```

Important parameters:

| Parameter | Purpose |
| --- | --- |
| marker | Marker displayed at each observation |
| linewidth | Thickness of the line |
| linestyle | Solid, dashed or dotted line |
| color | Line color |
| label | Series name |
| alpha | Transparency |

## 40.10 Multiple line charts

Suppose management wants to compare revenue, expenses and profit.

```python
expenses = [25, 28, 30, 31]profit = [15, 17, 20, 4]fig, ax = plt.subplots(figsize=(9, 5))ax.plot(months, revenue, marker="o", label="Revenue")ax.plot(months, expenses, marker="s", label="Expenses")ax.plot(months, profit, marker="^", label="Profit")ax.set_title("Monthly Financial Performance")ax.set_ylabel("Amount (INR lakh)")ax.legend()plt.show()
```

RevenueExpensesProfit

015304560AugSepOctNov

Multiple lines are useful when the variables share comparable units and scales.

## 40.11 Vertical bar chart

Bar charts compare values across discrete categories.

```python
regions = ["West", "South", "North"]regional_revenue = [14, 12, 9]fig, ax = plt.subplots(figsize=(8, 5))bars = ax.bar(regions, regional_revenue)ax.bar_label(bars, fmt="%.0fL", padding=3)ax.set_title("Revenue by Region")ax.set_ylabel("Revenue (INR lakh)")plt.show()
```

₹0L₹4L₹8L₹12L₹16LWestSouthNorth

## 40.12 Horizontal bar chart

Horizontal bar charts are particularly useful when category names are long or when presenting ranked results.

```python
modules = ["Interact", "Ask", "Draft"]tokens = [143000, 30000, 24000]fig, ax = plt.subplots(figsize=(8, 4))bars = ax.barh(modules, tokens)ax.invert_yaxis()ax.bar_label(bars, padding=3)ax.set_title("Module-wise Token Consumption")ax.set_xlabel("Tokens")plt.show()
```

040K80K120K160KInteractAskDraft

This visualization is directly applicable to your LLM usage dashboard.

## 40.13 Grouped bar chart

Grouped bar charts compare multiple measurements within each category.

For example, compare actual sales with sales targets.

```python
import numpy as npregions = ["West", "South", "North"]actual = [14, 12, 9]target = [28, 17, 10]x = np.arange(len(regions))width = 0.35fig, ax = plt.subplots(figsize=(9, 5))ax.bar(x - width / 2, actual, width, label="Actual")ax.bar(x + width / 2, target, width, label="Target")ax.set_xticks(x, regions)ax.set_ylabel("Revenue (INR lakh)")ax.legend()plt.show()
```

Actual (₹L)

Target (₹L)

08162432WestSouthNorth

Management can immediately see that West has the largest absolute shortfall.

## 40.14 Stacked bar chart

A stacked bar chart displays the composition of a total across categories.

Suppose you want to compare input and output token consumption.

```python
modules = ["Ask", "Interact", "Draft"]input_tokens = [24000, 120000, 18000]output_tokens = [6000, 23000, 6000]fig, ax = plt.subplots(figsize=(8, 5))ax.bar(    modules,    input_tokens,    label="Input tokens")ax.bar(    modules,    output_tokens,    bottom=input_tokens,    label="Output tokens")ax.set_ylabel("Tokens")ax.legend()plt.show()
```

Input and output token consumption

Input tokens

Output tokens

A 100% stacked bar chart normalizes each bar to 100%, allowing comparison of relative composition instead of absolute totals.

# Part D: Pie Charts, Donut Charts and Composition Analysis

## 40.15 Pie chart

A pie chart represents categories as proportions of a whole.

```python
fig, ax = plt.subplots(figsize=(6, 6))ax.pie(    tokens,    labels=modules,    autopct="%1.1f%%",    startangle=90)ax.set_title("Token Consumption Share")plt.show()
```

Ask

Draft

Interact

## 40.16 Donut chart

A donut chart is a variation of a pie chart with a hollow center.

```python
fig, ax = plt.subplots(figsize=(6, 6))ax.pie(    tokens,    labels=modules,    autopct="%1.1f%%",    wedgeprops={"width": 0.4})ax.text(    0, 0,    "197K\nTokens",    ha="center",    va="center")plt.show()
```

Interact

1,43,000 tokens

72.59%

Ask

30,000 tokens

15.23%

Draft

24,000 tokens

12.18%

Pie and donut charts work best when there are relatively few categories, the values are nonnegative and the categories form a meaningful whole.

Avoid using them when precise comparisons between many similarly sized categories are required.

# Part E: Statistical Visualizations

## 40.17 Histogram

A histogram displays the distribution of numerical values.

Suppose you have LLM response latency measurements.

```python
latencies = [    1.2, 1.5, 2.1, 2.4, 2.6,    2.8, 3.1, 3.5, 4.2, 4.5,    5.1, 5.4, 7.8, 9.2, 15.0]fig, ax = plt.subplots(figsize=(8, 5))ax.hist(    latencies,    bins=8,    edgecolor="black")ax.set_xlabel("Latency (seconds)")ax.set_ylabel("Frequency")plt.show()
```

Understanding histogram bins

Interactive histogram

Same synthetic latency dataset, different bin sizes.Number of bins

10

Too few bins can hide important patterns. Too many bins can make random variation appear meaningful.

## 40.18 Scatter plot

Scatter plots display the relationship between two numerical variables.

Example: input tokens versus LLM latency.

```python
input_tokens = [    2000, 5000, 10000, 15000,    20000, 30000, 40000, 50000]latency = [    1.5, 2.1, 3.0, 3.8,    4.2, 6.1, 7.2, 9.0]fig, ax = plt.subplots(figsize=(8, 5))ax.scatter(    input_tokens,    latency,    s=60,    alpha=0.7)ax.set_xlabel("Input tokens")ax.set_ylabel("Latency (seconds)")plt.show()
```

0s3s6s9s12s0150003000045K60K

Scatter plots help identify relationships, clusters, outliers and nonlinear patterns.

They do not independently establish causation.

## 40.19 Box plot

A box plot summarizes a distribution using its median, quartiles, whiskers and potential outliers.

Suppose you compare API latency across three AI models.

```python
model_a = [2, 3, 3.5, 4, 5, 6, 15]model_b = [2, 2.5, 3, 3.5, 4, 4.5, 5]model_c = [4, 5, 6, 7, 8, 9, 12]fig, ax = plt.subplots(figsize=(8, 5))ax.boxplot([model_a, model_b, model_c])ax.set_xticks([1, 2, 3], ["Model A", "Model B", "Model C"])ax.set_ylabel("Latency (seconds)")plt.show()
```

Compare model latency distributions

Model B has a relatively compact latency distribution, while Model A contains an unusually slow observation.

## 40.20 Error bars

Error bars communicate variability or uncertainty around a measurement.

```python
models = ["Model A", "Model B", "Model C"]mean_latency = [5.2, 4.3, 7.1]standard_errors = [0.4, 0.2, 0.5]fig, ax = plt.subplots()ax.errorbar(    models,    mean_latency,    yerr=standard_errors,    fmt="o",    capsize=5)ax.set_ylabel("Mean latency (seconds)")plt.show()
```

Always specify what the error bars represent.

| Error bar type | Meaning |
| --- | --- |
| Standard deviation | Variability among observations |
| Standard error | Uncertainty in estimated mean |
| Confidence interval | Interval estimate for a parameter |
| Percentile interval | Selected range of observations |

These are not interchangeable.

# Part F: Seaborn Fundamentals

## 40.21 What is Seaborn?

Seaborn is a high-level statistical visualization library built on Matplotlib. It simplifies plotting relationships, distributions and grouped statistics from structured datasets.

seaborn 0.13.2 documentation

```python
import seaborn as snsimport pandas as pdimport matplotlib.pyplot as pltsns.set_theme(style="whitegrid")
```

## 40.22 Matplotlib vs Seaborn

| Matplotlib | Seaborn |
| --- | --- |
| General-purpose visualization | Statistical visualization |
| Extensive low-level control | Higher-level plotting interface |
| Often requires manual grouping | Supports convenient categorical grouping |
| Suitable for customized reporting | Suitable for exploratory analysis |
| Direct figure and axes management | Built on Matplotlib |

You can combine them in the same chart.

```python
fig, ax = plt.subplots()sns.histplot(    data=df,    x="revenue",    ax=ax)ax.set_title("Revenue Distribution")fig.savefig("revenue_distribution.png")plt.close(fig)
```

Seaborn creates the chart, while Matplotlib controls the figure, title and export.

## 40.23 Seaborn chart types

| Function | Purpose |
| --- | --- |
| lineplot() | Trend and relationship analysis |
| scatterplot() | Numerical relationships |
| barplot() | Statistical estimates across categories |
| countplot() | Category frequencies |
| histplot() | Numerical distributions |
| kdeplot() | Estimated density |
| boxplot() | Quartile-based distributions |
| violinplot() | Distribution shape and density |
| stripplot() | Individual categorical observations |
| swarmplot() | Individual observations with overlap reduction |
| heatmap() | Matrix visualization |
| pairplot() | Pairwise variable relationships |
| regplot() | Scatter plot with fitted regression |
| jointplot() | Joint and marginal distributions |
| FacetGrid() | Multiple plots across categories |

# Part G: Seaborn Relational and Categorical Charts

## 40.24 Seaborn sample business dataset

```python
df = pd.DataFrame({    "month": [        "2026-10", "2026-10", "2026-10",        "2026-11", "2026-11", "2026-11"    ],    "region": [        "West", "South", "North",        "West", "South", "North"    ],    "revenue": [25, 15, 10, 14, 12, 9],    "expenses": [15, 9, 6, 16, 9, 6]})df["profit"] = df["revenue"] - df["expenses"]
```

All monetary values in this dataset are measured in lakh rupees.

## 40.25 Seaborn lineplot

```python
sns.lineplot(    data=df,    x="month",    y="revenue",    hue="region",    marker="o",    errorbar=None)plt.show()
```

WestSouthNorth

612182430OctoberNovember

The hue parameter maps a variable to colors, allowing separate data series to be identified.

## 40.26 Important Seaborn parameters

| Parameter | Purpose |
| --- | --- |
| data | Input dataset |
| x | Variable mapped to X-axis |
| y | Variable mapped to Y-axis |
| hue | Group observations using color |
| style | Group using marker or line styles |
| size | Map a variable to marker or line size |
| palette | Color palette |
| estimator | Statistical aggregation |
| errorbar | Statistical interval or variability display |
| ax | Existing Matplotlib Axes |

## 40.27 Seaborn barplot vs countplot

This is a very common interview question.

barplot()

Displays an estimated numerical value for each category.

```python
sns.barplot(    data=df,    x="region",    y="revenue",    estimator="sum",    errorbar=None)
```

Result:

| Region | Total revenue |
| --- | --- |
| West | ₹39L |
| South | ₹27L |
| North | ₹19L |

countplot()

Displays the number of observations belonging to each category.

```python
sns.countplot(    data=df,    x="region")
```

Result:

| Region | Record count |
| --- | --- |
| West | 2 |
| South | 2 |
| North | 2 |

Important: Seaborn's barplot() uses the mean estimator by default, not the sum. Its lineplot() can also aggregate repeated observations at the same X-axis value. Specify the estimator explicitly when working with business totals.

seaborn 0.13.2 documentation+1

This distinction can prevent serious MIS reporting errors.

# Part H: Advanced Statistical Charts

## 40.28 KDE — Kernel Density Estimation

KDE estimates the probability density of a continuous variable.

Unlike a histogram, it produces a smooth curve.

```python
sns.kdeplot(    x=latencies,    fill=True,    bw_adjust=1)plt.xlabel("Latency")plt.show()
```

KDE bandwidth simulator

Bandwidth

1.0

Small bandwidths reveal local variation but may overfit noise. Large bandwidths smooth the distribution and may hide real patterns. Vertical scale adjusts to the curve.

KDE is not always appropriate for small samples, discrete measurements or bounded variables.

The Y-axis represents probability density rather than direct probability.

## 40.29 Violin plot

A violin plot combines distribution-density information with summary statistics.

```python
model_data = pd.DataFrame({    "model": (        ["A"] * len(model_a)        + ["B"] * len(model_b)        + ["C"] * len(model_c)    ),    "latency": model_a + model_b + model_c})sns.violinplot(    data=model_data,    x="model",    y="latency",    inner="quart",    cut=0)plt.show()
```

Conceptual violin shapes. Wider sections represent higher estimated density at those values.

Box plot vs violin plot

| Box plot | Violin plot |
| --- | --- |
| Shows quartiles and median | Shows estimated distribution shape |
| Compact and easy to compare | Reveals possible multiple peaks |
| Less dependent on smoothing | Sensitive to density estimation settings |
| Useful for executive comparisons | Useful for deeper exploratory analysis |

## 40.30 Strip plot vs swarm plot

Both display individual observations across categories.

```python
sns.stripplot(    data=model_data,    x="model",    y="latency",    jitter=True)
```

```python
sns.swarmplot(    data=model_data,    x="model",    y="latency")
```

A strip plot uses jitter to help separate overlapping observations.

A swarm plot attempts to position points without overlap along the categorical direction.

For very large datasets, swarm plots may be computationally expensive and visually crowded.

# Part I: Heatmaps and Multivariate Visualization

## 40.31 Heatmap

A heatmap displays values using color intensity.

Applications include correlation analysis, customer retention, hourly API usage and missing-value analysis.

Consider a hypothetical LLM usage matrix.

LLM request activity heatmap

|  | 9 AM | 11 AM | 1 PM | 3 PM | 5 PM |
| --- | --- | --- | --- | --- | --- |
| Mon | 20 | 85 | 65 | 90 | 40 |
| Tue | 30 | 95 | 70 | 100 | 45 |
| Wed | 25 | 80 | 60 | 85 | 35 |
| Thu | 35 | 90 | 75 | 95 | 50 |
| Fri | 20 | 70 | 55 | 65 | 30 |
| Sat | 5 | 15 | 20 | 12 | 8 |

Lower activity

Higher activity

This could help identify peak usage periods and support capacity planning.

Python implementation

```python
activity = pd.DataFrame(    [        [20, 85, 65, 90, 40],        [30, 95, 70, 100, 45],        [25, 80, 60, 85, 35],        [35, 90, 75, 95, 50],        [20, 70, 55, 65, 30],        [5, 15, 20, 12, 8]    ],    index=["Mon", "Tue", "Wed", "Thu", "Fri", "Sat"],    columns=["9 AM", "11 AM", "1 PM", "3 PM", "5 PM"])sns.heatmap(    activity,    annot=True,    fmt="d",    cmap="Blues")plt.show()
```

## 40.32 Correlation heatmap

```python
numeric = df.select_dtypes(include="number")correlation = numeric.corr()sns.heatmap(    correlation,    annot=True,    fmt=".2f",    cmap="coolwarm",    center=0,    vmin=-1,    vmax=1)plt.show()
```

For correlation matrices, use a diverging color palette centered at zero so that positive and negative relationships are clearly distinguishable.

## 40.33 Pair plot

A pair plot displays relationships between multiple numerical variables.

```python
sns.pairplot(    df,    vars=["revenue", "expenses", "profit"],    hue="region",    diag_kind="hist")plt.show()
```

Pair plots can contain scatter plots for pairs of variables and distributions along the diagonal.

For 20 numerical variables, a complete pair plot can contain 400 plotting areas. Restrict the number of variables for efficient exploration.

## 40.34 Regression plot

```python
sns.regplot(    x=input_tokens,    y=latency)plt.xlabel("Input tokens")plt.ylabel("Latency")plt.show()
```

Regression plots help visualize a fitted relationship between variables.

The fitted relationship should not be interpreted as a guaranteed prediction or evidence of causation.

## 40.35 Joint plot

A joint plot combines a relationship plot with marginal distributions.

```python
sns.jointplot(    data=df,    x="revenue",    y="expenses",    kind="scatter")plt.show()
```

It simultaneously helps answer:

How are revenue values distributed? How are expenses distributed? How are the two variables related?

## 40.36 FacetGrid

FacetGrid creates multiple visualizations grouped by categories.

For example, separate latency plots for Ask, Interact and Draft.

```python
g = sns.FacetGrid(    usage,    col="module",    col_wrap=3)g.map_dataframe(    sns.histplot,    x="latency_ms")
```

This is useful when an aggregated distribution hides differences between subgroups.

The usage DataFrame here represents your own request-level analytics dataset.

# Part J: Specialized Business Visualizations

## 40.37 Waterfall chart

A waterfall chart explains how positive and negative contributions produce a final total.

For example, how ₹50 lakh in revenue becomes ₹7 lakh in net profit.

From revenue to net profit

Matplotlib can construct waterfall charts using bar heights, starting positions and cumulative totals.

```python
labels = [    "Revenue", "COGS", "OPEX",    "D&A", "Interest", "Tax", "Profit"]heights = [50, 20, 15, 3, 2, 3, 7]bottoms = [0, 30, 15, 12, 10, 7, 0]fig, ax = plt.subplots(figsize=(10, 5))ax.bar(labels, heights, bottom=bottoms)ax.set_ylabel("Amount (INR lakh)")plt.show()
```

## 40.38 Pareto chart

A Pareto chart combines descending category frequencies with a cumulative percentage line.

```python
failures = pd.Series({    "OCR": 450,    "Timeout": 250,    "JSON": 150,    "Metadata": 100,    "Other": 50}).sort_values(ascending=False)cumulative = failures.cumsum() / failures.sum() * 100fig, ax1 = plt.subplots(figsize=(9, 5))ax1.bar(failures.index, failures.values)ax1.set_ylabel("Failure count")ax2 = ax1.twinx()ax2.plot(    failures.index,    cumulative,    marker="o")ax2.set_ylim(0, 105)ax2.set_ylabel("Cumulative percentage")ax2.axhline(80, linestyle="--")plt.show()
```

This is particularly useful for your OCR, metadata extraction and JSON parsing failure analysis.

## 40.39 Funnel chart

A funnel chart displays movement through sequential business stages.

Contract lifecycle pipeline

Contracts created 1000

Under review 750

Approved 500

Sent for signature 400

Executed 350

Creation-to-execution conversion

35%

Illustrative cohort of contracts progressing through lifecycle stages.

Funnel charts should generally use a consistent cohort and meaningful sequential stages.

They should not arbitrarily combine unrelated current-stage counts.

# Part K: Chart Customization

## 40.40 Titles, labels, ticks and legends

```python
fig, ax = plt.subplots(figsize=(10, 5))ax.plot(months, revenue, label="Revenue")ax.set_title(    "Monthly Revenue Performance",    fontsize=16,    fontweight="bold")ax.set_xlabel("Reporting month", fontsize=11)ax.set_ylabel("Revenue (INR lakh)", fontsize=11)ax.tick_params(axis="x", labelrotation=30)ax.legend(loc="upper left")ax.grid(axis="y", alpha=0.2)plt.show()
```

A chart should communicate its subject, reporting period and measurement unit without requiring additional explanation.

## 40.41 Annotations

Annotations highlight important observations.

```python
fig, ax = plt.subplots(figsize=(9, 5))ax.plot(months, revenue, marker="o")ax.annotate(    "Revenue declined by 30%",    xy=("Nov", 35),    xytext=("Sep", 32),    arrowprops={"arrowstyle": "->"})plt.show()
```

Annotations are especially helpful in management reports, where the audience should quickly notice significant findings.

## 40.42 Axis formatting

Financial dashboards often contain large numbers.

Instead of displaying:

1000000

2000000

3000000

Use a formatter.

```python
from matplotlib.ticker import FuncFormatterformatter = FuncFormatter(    lambda value, pos: f"{value / 100000:.1f}L")ax.yaxis.set_major_formatter(formatter)
```

Other useful formatters include PercentFormatter, DateFormatter and StrMethodFormatter.

## 40.43 Linear vs logarithmic scale

A logarithmic scale is useful when numerical values span several orders of magnitude.

Suppose you compare document sizes.

Linear vs logarithmic scale

Linear scaleLogarithmic scale

Equal distances represent equal multiplicative changes. Log scales are unsuitable for ordinary zero or negative values.

```python
ax.set_yscale("log")
```

Clearly label logarithmic axes because visual distances have a different interpretation than linear scales.

## 40.44 Color palettes

Colors should communicate information consistently.

Qualitative palette

Distinct categories such as Ask, Interact and Draft

Sequential palette

Increasing intensity, frequency or magnitude

Diverging palette

Values around a meaningful midpoint such as zero

Seaborn:

```python
sns.set_palette("colorblind")
```

Avoid relying on color alone. Use labels, symbols or patterns to support accessibility.

# Part L: Subplots and Dashboard Layouts

## 40.45 What is a subplot?

A subplot is an individual plotting area within a larger figure.

Suppose you want to create a single monthly MIS visualization containing revenue, expenses, profit and target achievement.

```python
fig, axes = plt.subplots(    2,    2,    figsize=(12, 8),    layout="constrained")axes[0, 0].plot(months, revenue)axes[0, 0].set_title("Revenue Trend")axes[0, 1].bar(months, expenses)axes[0, 1].set_title("Monthly Expenses")axes[1, 0].plot(months, profit)axes[1, 0].set_title("Profit Trend")axes[1, 1].bar(    ["West", "South", "North"],    [50, 70.59, 90])axes[1, 1].set_title("Target Achievement (%)")fig.suptitle("Monthly Business Performance")plt.show()
```

Monthly Business Performance

Revenue (₹L)

Expenses (₹L)

Profit (₹L)

Target achievement

Illustrative static dashboard layout suitable for a periodic management report.

## 40.46 GridSpec

GridSpec allows more flexible layouts than equally sized subplots.

```python
fig = plt.figure(    figsize=(12, 8),    layout="constrained")gs = fig.add_gridspec(2, 3)main_chart = fig.add_subplot(gs[0, :])chart_1 = fig.add_subplot(gs[1, 0])chart_2 = fig.add_subplot(gs[1, 1])chart_3 = fig.add_subplot(gs[1, 2])
```

Main revenue trend

Spans all three columns

Regional sales

Profit margin

Token usage

GridSpec is useful when one primary business visualization should occupy more space than supporting charts.

## 40.47 twinx() vs secondary axis

twinx() creates another Axes sharing the X-axis with an independent Y-axis.

```python
fig, ax1 = plt.subplots()ax1.plot(months, revenue)ax2 = ax1.twinx()ax2.plot(    months,    [37.5, 37.78, 40, 11.43],    linestyle="--")
```

This can display revenue and profit margin together.

However, dual-axis charts can be misleading because changing either scale can make unrelated trends appear strongly associated.

Whenever possible, use aligned separate charts or clearly labeled axes.

A secondary axis is particularly useful when showing an equivalent unit conversion of the primary axis.

# Part M: Misleading Visualizations

## 40.48 Truncated Y-axis

Suppose Model A has 90% accuracy and Model B has 94% accuracy.

Misleading scale

Starts at 88%, exaggerating the difference in bar lengths.

Appropriate scale

Shows the four-percentage-point improvement in proportion.

Bar charts should generally use a zero baseline because bar length encodes magnitude.

Line charts can use nonzero baselines when appropriate and clearly labeled.

## 40.49 Common visualization mistakes

| Mistake | Better approach |
| --- | --- |
| Truncated bar-chart axis | Use a meaningful zero baseline |
| Too many pie-chart categories | Use a sorted bar chart |
| Unnecessary 3D effects | Use accurate two-dimensional charts |
| Missing measurement units | Clearly label units |
| Using inconsistent time intervals | Use a proper time axis |
| Comparing incomplete periods | Compare equivalent periods |
| Excessive colors | Use purposeful palettes |
| Hiding negative values | Include losses and negative measurements |
| Treating missing values as zero | Represent unavailable values explicitly |
| Plotting averages without variability | Add distributions or uncertainty intervals |
| Using misleading dual axes | Use aligned separate charts |
| Averaging percentages incorrectly | Calculate ratios from underlying totals |

# Part N: Exporting Charts and Production Integration

## 40.50 PNG vs SVG vs PDF

| Format | Type | Best suited for |
| --- | --- | --- |
| PNG | Raster | Excel reports, emails and general images |
| JPEG | Raster | Photographic content |
| SVG | Vector | Scalable web graphics |
| PDF | Supports vector and raster content | Printable management reports |

Vector graphics preserve the scalability of vector elements, while raster images have fixed pixel dimensions.

## 40.51 What is DPI?

DPI stands for Dots Per Inch and affects raster export resolution.

For example:

```python
fig, ax = plt.subplots(figsize=(10, 5))ax.plot(months, revenue)fig.savefig(    "revenue.png",    dpi=300,    bbox_inches="tight")
```

A 10 × 5 inch figure at 300 DPI ordinarily produces a 3,000 × 1,500 pixel image before any cropping or bounding-box adjustments.

## 40.52 Save charts in multiple formats

```python
fig.savefig("revenue.png", dpi=300)fig.savefig("revenue.svg")fig.savefig("revenue.pdf")plt.close(fig)
```

Matplotlib supports saving figures in raster and vector formats.

Matplotlib 3.11.2 documentation

Closing figures is particularly important in background services that generate many reports. Otherwise, pyplot can retain references to created figures.

Matplotlib 3.11.2 documentation

## 40.53 Generate charts without saving temporary files

You can create images directly in memory using BytesIO.

```python
from io import BytesIOimport matplotlibmatplotlib.use("Agg")import matplotlib.pyplot as pltdef generate_revenue_chart(months, revenue):    fig, ax = plt.subplots(figsize=(8, 4))    try:        ax.plot(months, revenue, marker="o")        ax.set_title("Monthly Revenue")        ax.set_ylabel("Revenue (INR lakh)")        buffer = BytesIO()        fig.savefig(            buffer,            format="png",            dpi=150,            bbox_inches="tight"        )        return buffer.getvalue()    finally:        plt.close(fig)
```

This avoids unnecessary temporary files.

## 40.54 Serve a generated chart through FastAPI

```python
from fastapi import FastAPI, Responseapp = FastAPI()@app.get("/analytics/revenue/chart")def revenue_chart():    image = generate_revenue_chart(        ["Aug", "Sep", "Oct", "Nov"],        [40, 45, 50, 35]    )    return Response(        content=image,        media_type="image/png"    )
```

The frontend can display the returned PNG directly.

For concurrent production workloads, remember that Matplotlib is not generally thread-safe. Use isolated rendering workers or appropriate synchronization rather than sharing mutable Figure objects across requests.

## 40.55 Generate charts for large datasets

| Problem | Optimization |
| --- | --- |
| Millions of scatter points | Sampling, density plots or hexbin |
| Millions of timestamps | Resample or aggregate appropriately |
| Thousands of categories | Top-N plus other categories |
| Too many correlation variables | Select relevant features |
| Slow chart API | Cache permission-aware generated output |
| Memory growth | Close figures and release buffers |
| Expensive rendering | Dedicated rendering workers |

For example:

```python
fig, ax = plt.subplots()ax.hexbin(    usage["input_tokens"],    usage["latency_ms"],    gridsize=50,    cmap="Blues")plt.show()
```

A hexbin plot aggregates nearby observations into hexagonal regions, making large numerical datasets easier to visualize.

# Part O: AI-Powered Automatic Chart Selection

## 40.56 How can an LLM generate visualizations?

Suppose a business user asks:

"Show how revenue changed over the last six months."

The LLM should identify that the user wants a time-series analysis and select an appropriate line chart.

```text
Natural-language question
          ↓
Identify analytical intent
          ↓
Select approved analytical metric
          ↓
Execute SQL or Python calculation
          ↓
Choose appropriate chart
          ↓
Validate chart specification
          ↓
Render visualization
          ↓
Generate supporting insights

```

Instead of asking the LLM to generate and execute arbitrary Python code, use a controlled visualization specification.

## 40.57 Structured chart specification

```python
from typing import Literalfrom pydantic import BaseModel, Fieldclass ChartSpecification(BaseModel):    chart_type: Literal[        "line",        "bar",        "scatter",        "histogram",        "boxplot"    ]    title: str = Field(max_length=120)    x_column: str    y_column: str | None = None    x_label: str    y_label: str
```

Example LLM-generated output:

```json
{
  "chart_type": "line",
  "title": "Monthly Revenue Trend",
  "x_column": "month",
  "y_column": "revenue",
  "x_label": "Month",
  "y_label": "Revenue (INR lakh)"
}
```

The application should verify that the requested columns exist and are suitable for the selected visualization.

## 40.58 Implement a controlled chart-generation engine

```python
from io import BytesIOimport pandas as pdimport matplotlib.pyplot as pltclass ChartEngine:    def generate(self, df, spec):        if df.empty:            raise ValueError("Dataset is empty")        required = [spec.x_column]        if spec.chart_type in {            "line", "bar", "scatter"        }:            if spec.y_column is None:                raise ValueError("Y column is required")            required.append(spec.y_column)        for column in required:            if column not in df.columns:                raise ValueError(                    f"Unknown column: {column}"                )        fig, ax = plt.subplots(figsize=(8, 5))        try:            x = df[spec.x_column]
```

This is a controlled tool rather than an unrestricted code-execution environment.

For production, additionally enforce maximum row counts, finite numerical values, time ordering, approved aggregation rules and chart-specific validation.

## 40.59 Automatic chart recommendation rules

| Analytical intent | Recommended chart |
| --- | --- |
| Time-series trend | Line chart |
| Ranking | Sorted horizontal bar chart |
| Category comparison | Bar chart |
| Actual vs target | Grouped bar chart |
| Contribution to total | Donut or stacked bar |
| Distribution | Histogram |
| Distribution comparison | Box or violin plot |
| Numerical association | Scatter plot |
| Correlation matrix | Heatmap |
| Sequential process | Funnel chart |
| Financial reconciliation | Waterfall chart |
| Exact numerical lookup | Table or KPI card |

A rule-based chart selector can handle many straightforward requests. An LLM becomes useful when interpreting ambiguous natural-language analytical requirements.

## 40.60 Interactive chart recommendation demonstration

Automatic business chart selector

What do you want to understand?

Revenue changes over time

Performance across regions

Module-wise token consumption share

Distribution of request latency

Relationship between tokens and latency

Actual sales versus target

Recommended visualizationLine chart

Shows how a numerical metric changes across ordered time periods.Rule-based educational demonstration using synthetic data.

This functionality would fit particularly well into your proposed AI Business Analyst project alongside OfflineLM.

# Part P: Practical Project — Automated MIS Visualization Engine

## 40.61 Project objective

Create a Python service that accepts business data, calculates KPIs and automatically generates charts suitable for Excel reports, PDF reports and management dashboards.

Architecture

Excel / CSV / PostgreSQL

Business data sources

Pandas processing

Validation, cleaning and aggregation

KPI calculation engine

Revenue, profit, growth and target achievement

AI analysis planner

Select relevant investigations and charts

Matplotlib and Seaborn

Generate controlled static visualizations

Report generation

Embed charts into Excel, PDF or HTML

Distribution

Dashboard API, object storage or scheduled email

## 40.62 Generate multiple business charts automatically

```python
from pathlib import Pathdef generate_monthly_charts(df, output_dir):    output = Path(output_dir)    output.mkdir(parents=True, exist_ok=True)    monthly = (        df.groupby("month", as_index=False)        [["revenue", "expenses"]]        .sum()        .sort_values("month")    )    monthly["profit"] = (        monthly["revenue"]        - monthly["expenses"]    )    configurations = [        ("revenue", "Monthly Revenue"),        ("expenses", "Monthly Expenses"),        ("profit", "Monthly Profit")    ]    generated_files = []    for metric, title in configurations:        fig, ax = plt.subplots(figsize=(8, 4))        try:            ax.plot(
```

Usage:

```python
files = generate_monthly_charts(    df,    "monthly_report")print(files)
```

Expected output paths when you run the code successfully:

monthly_report/revenue.png

monthly_report/expenses.png

monthly_report/profit.png

These charts can subsequently be embedded into Excel using XlsxWriter, PDF reports using ReportLab, HTML reports using templates or your Next.js frontend through an API.

# Part Q: Important Interview Questions and Answers

| Interview question | Interview-ready answer |
| --- | --- |
| What is data visualization? | Graphical representation of information to communicate trends, relationships and findings. |
| What is Matplotlib? | A Python library for creating customizable visualizations. |
| What is Seaborn? | A high-level statistical visualization library built on Matplotlib. |
| What is a Figure? | The complete visualization canvas. |
| What is an Axes? | An individual plotting area within a Figure. |
| What is an Artist? | A drawable object in Matplotlib. |
| What is a backend? | The rendering or display implementation used by Matplotlib. |
| Why use the object-oriented API? | It provides explicit figure and axes management. |
| When should you use a line chart? | For trends across ordered observations, especially time. |
| When should you use a bar chart? | For comparing discrete categories. |
| Histogram vs bar chart? | Numerical distribution versus categorical comparison. |
| What is a scatter plot? | A visualization of relationships between two numerical variables. |
| What is a box plot? | A summary of quartiles, median, whiskers and potential outliers. |
| What is a violin plot? | A visualization combining estimated density and distribution summaries. |
| What is KDE? | Kernel Density Estimation, a method for estimating probability density. |
| What is a heatmap? | A matrix visualization encoding values through color. |
| What is a pair plot? | A grid of pairwise variable relationships and marginal distributions. |
| What is a waterfall chart? | A chart showing sequential positive and negative contributions to a total. |
| What is a Pareto chart? | Descending category frequencies combined with cumulative percentages. |
| What is a funnel chart? | A chart showing progression through sequential stages. |
| What does hue mean in Seaborn? | Mapping a variable to distinct or graduated colors. |
| What is the default estimator in sns.barplot()? | Mean. |
| Barplot vs countplot? | Estimated numerical values versus category frequencies. |
| What are subplots? | Individual plotting areas within a figure. |
| What is GridSpec? | A mechanism for constructing flexible subplot layouts. |
| What is DPI? | Dots per inch, affecting raster rendering resolution. |
| PNG vs SVG? | Raster image versus scalable vector graphic. |
| Why use Agg? | To render images without requiring a graphical display. |
| Why call plt.close(fig)? | To release pyplot's retained figure reference. |
| What is BytesIO? | An in-memory binary stream. |
| How can AI select charts? | Interpret analytical intent and generate validated chart specifications. |
| How do you visualize millions of points? | Use appropriate aggregation, sampling or density representations. |

# Part R: Scenario-Based Interview Questions

## Scenario 1: Management wants to compare 100 product categories

Suggested answer:

I would use a sorted horizontal bar chart, potentially showing the top categories and aggregating the remainder into an "Other" category.

I would provide a detailed table or drill-down functionality for users who need to inspect all categories.

A pie chart would be difficult to interpret with so many categories.

## Scenario 2: Your application generates thousands of reports and runs out of memory

I would investigate whether Matplotlib figures remain open after rendering.

I would ensure that figures are closed using plt.close(fig) within a finally block, use a suitable non-interactive backend and avoid accumulating generated images unnecessarily.

I would also profile memory usage and introduce bounded rendering concurrency.

## Scenario 3: How would you automatically select the correct chart?

I would classify the analytical question into categories such as trend, comparison, distribution, composition or relationship.

An LLM could interpret the user's question and produce structured visualization arguments.

The application would validate the requested chart type, data columns, aggregation rules and measurement units before rendering.

## Scenario 4: Your Seaborn revenue chart displays incorrect totals

I would check whether Seaborn is implicitly calculating mean revenue instead of total revenue.

I would explicitly aggregate revenue using Pandas or SQL before plotting, or select the appropriate estimator where supported.

I would verify chart values against the underlying KPI calculation engine.

## Scenario 5: You need to visualize LLM latency across multiple models

I would use box plots or violin plots to compare latency distributions, together with P50, P95 and P99 measurements.

A bar chart of average latency alone could hide unusually slow requests and important distribution differences.

## Scenario 6: How would you generate daily management reports automatically?

I would schedule a Python workflow to retrieve business data, calculate verified KPIs and generate visualizations using Matplotlib or Seaborn.

The charts would be embedded into PDF or Excel reports. An LLM could generate a management summary from the same verified metrics.

I would implement monitoring, access controls and validation before distributing the reports.

# Part S: Application to Your Professional Experience

| Your project | Suitable visualization |
| --- | --- |
| LLM usage dashboard | Line charts for hourly and daily consumption |
| Ask, Interact and Draft | Grouped bar and donut charts |
| Input/output token tracking | Stacked bar charts |
| Model latency benchmarking | Box and violin plots |
| Input tokens vs response latency | Scatter plots |
| Judicial processing status | Bar and donut charts |
| OCR and JSON failures | Pareto charts |
| Court metadata completeness | Horizontal bar charts |
| Judicial ingestion trends | Time-series charts |
| Contract lifecycle management | Funnel charts |
| Contract risk classification | Bar charts and heatmaps |
| Billing and subscription analytics | Revenue and MRR trends |
| OfflineLM performance | Model-size, RAM and inference-speed comparisons |
| AI Business Analyst | Automated chart selection and reporting |

Interview-ready explanation

I understand how to convert raw business and technical data into meaningful visualizations using Python, Matplotlib and Seaborn.

I can select appropriate charts for trends, categorical comparisons, distributions, correlations and business performance metrics.

For AI-powered analytics applications, I would use an LLM to interpret the user's analytical intent and generate a validated chart specification, while Python and SQL perform the actual calculations.

I can integrate automated chart generation into FastAPI services, scheduled MIS reports and management dashboards while ensuring numerical accuracy, memory efficiency and consistent visual presentation.

Use examples from your actual projects to demonstrate these capabilities without claiming proposed dashboard features have already been implemented.

# Revision Cheat Sheet

| Requirement | Python function |
| --- | --- |
| Line chart | ax.plot() |
| Vertical bar chart | ax.bar() |
| Horizontal bar chart | ax.barh() |
| Pie chart | ax.pie() |
| Histogram | ax.hist() |
| Scatter plot | ax.scatter() |
| Box plot | ax.boxplot() |
| Error bars | ax.errorbar() |
| Dense scatter visualization | ax.hexbin() |
| Statistical bar chart | sns.barplot() |
| Category frequencies | sns.countplot() |
| Probability density | sns.kdeplot() |
| Violin plot | sns.violinplot() |
| Correlation heatmap | sns.heatmap() |
| Pairwise relationships | sns.pairplot() |
| Regression visualization | sns.regplot() |
| Multiple plotting areas | plt.subplots() |
| Flexible dashboard layout | GridSpec |
| Highlight findings | ax.annotate() |
| Export chart | fig.savefig() |
| Close figure | plt.close(fig) |
| In-memory image | BytesIO() |
| Non-interactive rendering | Agg |

Official references: Matplotlib documentation and Seaborn documentation.

The datasets and visual demonstrations in this lesson are illustrative. The Python snippets have not been independently executed here, and the proposed chart-generation service is an educational implementation rather than a production-tested application.

# Preparation Progress

Overall interview preparation83.33%

40 of 48 topics completed

Phase 1: AI and Automation

17/17

Phase 2: Python Development

17/17

Phase 3: Dashboard and MIS

6/14

# Next: Topic 41 — Plotly and Interactive Data Visualization

| Upcoming concept | What you will learn |
| --- | --- |
| Plotly fundamentals | Interactive browser-based visualization |
| Plotly.js | JavaScript visualization engine |
| Plotly Express | High-level Python plotting API |
| Graph Objects | Detailed figure customization |
| Traces and layouts | Internal chart structure |
| Hover tooltips | Display information interactively |
| Zooming and panning | Explore data visually |
| Interactive legends | Show and hide data series |
| Dropdown filters | Change displayed information |
| Range sliders | Explore time-series data |
| Candlestick charts | Financial visualization |
| Waterfall charts | Financial contribution analysis |
| Funnel charts | Business workflow analysis |
| Indicator charts | KPI cards and gauges |
| Treemaps | Hierarchical data visualization |
| Sunburst charts | Multilevel composition analysis |
| Sankey diagrams | Flow visualization |
| Animated charts | Explore changes over time |
| Plotly WebGL | Large interactive datasets |
| Plotly Dash | Interactive analytical applications |
| Callbacks | Event-driven dashboard updates |
| FastAPI integration | Serve interactive chart specifications |
| Next.js integration | Render Python-generated charts |
| AI-powered Plotly | Generate validated interactive visualizations |
| Practical project | Interactive executive MIS dashboard |
