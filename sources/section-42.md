# **Topic 42: Streamlit Dashboard Development**

In the previous topics, we learned how to calculate business KPIs, perform exploratory data analysis and create interactive visualizations using Plotly.

Now we will learn how to combine all these capabilities into a complete web application using **Streamlit**.

Streamlit is particularly useful for AI Engineers because it allows you to build analytical dashboards, LLM applications, RAG systems, AI agents and internal business tools using Python without writing a separate frontend.

For your proposed AI Business Analyst portfolio project, Streamlit is a practical way to quickly build a functional application.

# **Part A: Streamlit Fundamentals**

## **42.1 What is Streamlit?**

Streamlit is an open-source Python framework for developing interactive data applications and AI-powered web applications.

Suppose you have written a Python script that:

- Reads business information from Excel.
- Calculates revenue and profit.
- Detects unusual transactions.
- Generates Plotly charts.
- Uses an LLM to explain business findings.

Without Streamlit, you might need to create a FastAPI backend, a React frontend and several APIs connecting them.

With Streamlit, you can build a functional user interface directly in Python.

**Traditional application**

React / Next.js

REST API

FastAPI / Django

Python analytics

**Streamlit application**

Streamlit UI

Python analytics

Develop the interface and analytical logic using Python.

Streamlit reduces frontend development effort, although complex SaaS applications may still benefit from independently designed frontend and backend services.

## **42.2 What can you build with Streamlit?**

| Application            | Example                                  |
| ---------------------- | ---------------------------------------- |
| Business dashboards    | Revenue, expenses and profitability      |
| MIS applications       | Automated management reporting           |
| AI chatbot             | Conversational LLM interface             |
| RAG application        | Chat with uploaded legal documents       |
| AI agent interface     | Natural-language business analysis       |
| ML application         | Customer churn prediction                |
| Document processing    | PDF extraction and OCR                   |
| Model evaluation       | Compare extraction accuracy              |
| Data profiling         | Automated Excel and CSV analysis         |
| Operational monitoring | Judicial ingestion progress              |
| Financial analytics    | Subscription and billing reports         |
| Model benchmarking     | Compare inference speed and memory usage |

## **42.3 Streamlit vs Dash vs traditional frontend**

| Feature                   | Streamlit     | Dash                | Next.js                |
| ------------------------- | ------------- | ------------------- | ---------------------- |
| Primary language          | Python        | Python              | TypeScript/JavaScript  |
| Execution model           | Script reruns | Callbacks           | React rendering        |
| Development speed         | Very fast     | Fast                | Depends on complexity  |
| UI customization          | Moderate      | Good                | Extensive              |
| Data science applications | Excellent     | Excellent           | Requires integration   |
| AI prototypes             | Excellent     | Good                | Excellent with backend |
| Complex SaaS workflows    | Less suitable | Possible            | Highly suitable        |
| Frontend knowledge        | Minimal       | Minimal to moderate | Required               |

Streamlit is especially useful for prototypes, internal applications and demonstrating AI engineering capabilities.

# **Part B: Installation and First Application**

## **42.4 Install Streamlit**

```
pip install streamlit pandas numpy plotly
```

Create a file named `app.py`.

```
import streamlit as stst.title("AI Business Analyst")st.write(    "Welcome to the business analytics dashboard.")st.metric(    label="Monthly Revenue",    value="₹35,00,000",    delta="-30%")
```

Run the application:

```
streamlit run app.py
```

The development server normally opens the application at:

```
http://localhost:8501
```

## **42.5 Basic Streamlit application configuration**

```
import streamlit as stst.set_page_config(    page_title="AI Business Analyst",    page_icon="📊",    layout="wide",    initial_sidebar_state="expanded")st.title("Executive MIS Dashboard")st.caption(    "Business performance and AI-powered analytics")
```

| Configuration           | Purpose                    |
| ----------------------- | -------------------------- |
| `page_title`            | Browser tab title          |
| `page_icon`             | Browser tab icon           |
| `layout="wide"`         | Use a wider page layout    |
| `initial_sidebar_state` | Initial sidebar visibility |

## **42.6 Basic display functions**

| Function         | Purpose                          |
| ---------------- | -------------------------------- |
| `st.title()`     | Main application heading         |
| `st.header()`    | Section heading                  |
| `st.subheader()` | Smaller heading                  |
| `st.write()`     | Display different Python objects |
| `st.markdown()`  | Render Markdown                  |
| `st.text()`      | Display plain text               |
| `st.caption()`   | Supporting information           |
| `st.code()`      | Formatted source code            |
| `st.json()`      | Structured JSON                  |
| `st.latex()`     | Mathematical expressions         |
| `st.divider()`   | Separate sections                |
| `st.metric()`    | KPI indicator                    |

Example:

```
st.header("Monthly Performance")st.metric(    "Revenue",    "₹35 lakh",    "-30%")st.success("Data validation completed")st.warning("West region is below target")st.error("300 documents failed processing")st.info("Last updated: 10:30 AM")
```

# **Part C: Streamlit Architecture and Execution Model**

## **42.7 How does Streamlit work internally?**

Although developers write Python code, Streamlit applications run through a client-server architecture.

**Browser — Streamlit frontend**

Widgets, charts, tables and user interactions

WebSocket communication

**Streamlit Python server**

Script execution, session state and caching

Databases

AI models

External APIs

When a user changes a widget, the browser communicates the updated value to the Python server. Streamlit normally reruns the application script and sends updated interface elements back to the browser.

## **42.8 What is the Streamlit rerun mechanism?**

This is probably the most important Streamlit interview concept.

Unlike traditional web applications, Streamlit normally executes your Python script from top to bottom whenever a user interacts with a widget. Forms, fragments and certain widget configurations can modify this behaviour.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.streamlit.io\&sz=32)

Streamlit Docs+1



Consider this example:

```
import streamlit as stprint("Script execution started")name = st.text_input("Enter your name")st.write(f"Hello {name}")age = st.slider("Age", 18, 60)
```

Whenever the user changes the name or age, the script normally executes again.

**Initial execution**

Python script runs from top to bottom

**User changes widget**

For example, selects a different region

**Frontend sends updated widget value**

Server receives the interaction

**Script reruns**

Python variables and analytical calculations execute again

**Interface updates**

Dashboard displays the new results

## **42.9 Why can reruns become a problem?**

Consider the following implementation:

```
import streamlit as stimport pandas as pddf = pd.read_csv("business_data.csv")region = st.selectbox(    "Region",    ["West", "South", "North"])st.dataframe(    df[df["region"] == region])
```

Every time the region changes, the CSV file may be loaded again.

For a small file, this is acceptable. For a 3 GB judicial dataset, an expensive SQL query or an LLM request, repeatedly executing the operation would be inefficient.

Streamlit addresses this through caching, session state, forms and fragments.

# **Part D: Streamlit Widgets**

## **42.10 Important input widgets**

| Widget                 | Purpose                         |
| ---------------------- | ------------------------------- |
| `st.button()`          | Trigger an action               |
| `st.text_input()`      | Single-line text                |
| `st.text_area()`       | Multiline text                  |
| `st.number_input()`    | Numerical input                 |
| `st.selectbox()`       | Single selection                |
| `st.multiselect()`     | Multiple selections             |
| `st.radio()`           | Choose one option               |
| `st.checkbox()`        | Boolean selection               |
| `st.toggle()`          | Enable or disable a setting     |
| `st.slider()`          | Numerical range                 |
| `st.date_input()`      | Date or date-range selection    |
| `st.file_uploader()`   | Upload files                    |
| `st.download_button()` | Download generated output       |
| `st.chat_input()`      | Enter a conversational question |
| `st.color_picker()`    | Choose a color                  |

## **42.11 Dropdown filtering**

```
region = st.selectbox(    "Select region",    ["All", "West", "South", "North"])if region == "All":    filtered = dfelse:    filtered = df[df["region"] == region]st.dataframe(filtered)
```

## **42.12 Multiple filters**

```
regions = st.multiselect(    "Select regions",    options=["West", "South", "North"],    default=["West", "South", "North"])minimum_revenue = st.slider(    "Minimum revenue",    min_value=0,    max_value=3000000,    step=100000)filtered = df[    df["region"].isin(regions)    & (df["revenue"] >= minimum_revenue)]
```

Multiple filters should be applied consistently across KPI cards, charts, tables and downloadable reports.

## **42.13 Widget demonstration**

### **Business dashboard filters**

Select regions

West

South

North

Minimum regional revenue

**₹0L**

Total filtered revenue

# **₹35L**

Total filtered profit

# **₹4L**

| Region | Revenue | Profit |
| ------ | ------- | ------ |
| West   | ₹14L    | -2L    |
| South  | ₹12L    | 3L     |
| North  | ₹9L     | 3L     |

Illustrative equivalent of Streamlit multiselect and slider widgets.

# **Part E: Session State**

## **42.14 Why do we need session state?**

Ordinary Python variables are recreated during full-script reruns.

Consider this incorrect counter:

```
import streamlit as stcount = 0if st.button("Increment"):    count += 1st.write(count)
```

Clicking the button repeatedly will not produce a continuously increasing counter because `count` is initialized to zero during every rerun.

## **42.15 What is&#x20;**`st.session_state`**?**

Session State preserves values across reruns within an individual user session.

Correct implementation:

```
import streamlit as stif "count" not in st.session_state:    st.session_state.count = 0if st.button("Increment"):    st.session_state.count += 1st.write(st.session_state.count)
```

Session state counter demonstration

# **0**

− Decrement+ IncrementReset

The application retains the counter value across interactions.

## **42.16 Store conversational history**

Session State is particularly useful when building LLM chat applications.

```
if "messages" not in st.session_state:    st.session_state.messages = []st.session_state.messages.append({    "role": "user",    "content": "Analyze November revenue"})
```

Possible session-state values include:

| State              | Example                                   |
| ------------------ | ----------------------------------------- |
| Chat history       | Previous user and assistant messages      |
| Dashboard filters  | Selected month and region                 |
| Uploaded dataset   | Validated Pandas DataFrame                |
| AI analysis result | Previously generated summary              |
| Job identifier     | Background document-processing session ID |
| Workflow state     | Current processing stage                  |

## **42.17 Widget keys**

Widgets can have explicit keys that help identify and access their values.

```
st.selectbox(    "Region",    ["West", "South", "North"],    key="selected_region")st.write(    st.session_state.selected_region)
```

Keys should be unique within the relevant application context.

## **42.18 Session State vs database vs Redis**

| Session State               | PostgreSQL                          | Redis                                |
| --------------------------- | ----------------------------------- | ------------------------------------ |
| Session-specific UI state   | Durable application records         | Shared cache or transient state      |
| Suitable for active filters | Suitable for chat history           | Suitable for job progress            |
| Lost when session is reset  | Persists across reconnects          | Persistence depends on configuration |
| Convenient for prototypes   | Necessary for durable business data | Useful across services and workers   |

Streamlit Session State is associated with the application's WebSocket session. It should not be treated as permanent storage.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.streamlit.io\&sz=32)

Streamlit Docs



For an Interact-style document application, durable conversation records should remain in PostgreSQL rather than only in Streamlit Session State.

# **Part F: Streamlit Caching**

## **42.19 What is caching?**

Caching stores the result of an expensive operation so that repeated requests can reuse the previously computed result.

Consider a dataset that takes five seconds to load.

Without caching, 20 separate widget interactions could spend approximately 100 seconds repeatedly loading the same dataset.

With a valid cache entry, most of that loading time can be avoided.

Streamlit provides two principal caching decorators:

| Decorator            | Purpose                            |
| -------------------- | ---------------------------------- |
| `@st.cache_data`     | Cache data and computation results |
| `@st.cache_resource` | Reuse resource objects             |

## **42.20&#x20;**`st.cache_data`

Use this decorator for operations that return reusable data, such as database query results, DataFrames or computed statistics.

```
@st.cache_data(ttl=300)def load_data():    return pd.read_csv(        "business_data.csv"    )df = load_data()
```

Here, `ttl=300` specifies a cache lifetime of five minutes.

Example analytical function:

```
@st.cache_datadef calculate_monthly_revenue(df):    return (        df.groupby("month")["revenue"]        .sum()        .reset_index()    )
```

When the function receives compatible cached arguments, Streamlit can reuse the result instead of recalculating it.

## **42.21&#x20;**`st.cache_resource`

Use this decorator for expensive resource initialization.

For example, loading a local embedding model:

```
from sentence_transformers import (    SentenceTransformer)@st.cache_resourcedef load_embedding_model():    return SentenceTransformer(        "all-MiniLM-L6-v2"    )model = load_embedding_model()
```

Without resource caching, the application might repeatedly initialize the model during reruns.

Other suitable resources include database engines, connection pools and appropriately thread-safe model clients.

## **42.22&#x20;**`st.cache_data`**&#x20;vs&#x20;**`st.cache_resource`

| Feature            | `cache_data`                         | `cache_resource`                     |
| ------------------ | ------------------------------------ | ------------------------------------ |
| Intended purpose   | Computed data                        | Resource instances                   |
| Returned value     | Copy of cached data                  | Cached resource instance             |
| DataFrames         | Yes                                  | Usually unnecessary                  |
| Database engine    | No                                   | Yes                                  |
| ML model           | Usually no                           | Yes                                  |
| Mutation behaviour | Caller receives a separate data copy | Mutation may affect other callers    |
| Thread safety      | Data copies reduce shared mutation   | Global resources must be thread-safe |

By default, caches can be shared across user sessions. Current Streamlit versions also support session-scoped caching. Global resources must be safe for concurrent access.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.streamlit.io\&sz=32)

Streamlit Docs+2



## **42.23 Cache invalidation**

```
load_data.clear()
```

Clear all data-cache entries:

```
st.cache_data.clear()
```

Useful cache parameters:

| Parameter      | Purpose                                                  |
| -------------- | -------------------------------------------------------- |
| `ttl`          | Cache expiration interval                                |
| `max_entries`  | Limit retained entries                                   |
| `show_spinner` | Display loading feedback                                 |
| `scope`        | Global or session-specific caching in supported versions |

For file-based data, remember that caching a function using only a fixed file path may not automatically recognize that the file contents have changed. Include a file version, content hash or modification timestamp where necessary.

## **42.24 Multi-tenant caching security**

This is extremely important for enterprise AI applications.

An unsafe design would cache an organization's analytical results without including the organization or permission context in the cache identity.

A better pattern:

```
@st.cache_data(ttl=60, max_entries=500)def get_usage_summary(    organization_id,    permission_version,    start_date,    end_date):    return query_authorized_usage(        organization_id=organization_id,        start_date=start_date,        end_date=end_date    )
```

`query_authorized_usage()` represents an authenticated, permission-enforcing backend service.

Authorization should be checked before accessing cached results, and the cache identity must reflect all relevant access restrictions, not just the organization ID.

Caching is a performance mechanism, not an authorization mechanism.

# **Part G: Layout Management**

## **42.25 Sidebar**

Sidebars are useful for dashboard navigation, global filters and application settings.

```
with st.sidebar:    st.header("Dashboard Filters")    month = st.selectbox(        "Month",        ["October", "November"]    )    region = st.selectbox(        "Region",        ["All", "West", "South", "North"]    )    st.divider()    st.button("Refresh Data")
```

A typical business dashboard keeps filters in the sidebar and analytical results in the main content area.

## **42.26 Columns**

Columns allow you to arrange multiple elements horizontally.

```
col1, col2, col3, col4 = st.columns(4)col1.metric(    "Revenue",    "₹35L",    "-30%")col2.metric(    "Expenses",    "₹31L",    "+3.33%",    delta_color="inverse")col3.metric(    "Profit",    "₹4L",    "-80%")col4.metric(    "Profit Margin",    "11.43%",    "-28.57 pp")
```

Revenue

# **₹35L**

↓ 30%

Expenses

# **₹31L**

↑ 3.33%

Profit

# **₹4L**

↓ 80%

Profit margin

# **11.43%**

↓ 28.57 pp

Notice the use of `delta_color="inverse"` for expenses. Increasing expenses may be unfavorable, whereas increasing revenue is generally favorable.

## **42.27 Tabs**

Tabs organize related sections within a single dashboard.

```
overview, financial, operations, ai = st.tabs([    "Overview",    "Financial Analysis",    "Operations",    "AI Insights"])with overview:    st.header("Executive Summary")with financial:    st.header("Revenue and Profit")with operations:    st.header("Processing Statistics")with ai:    st.header("AI-generated Insights")
```

Do not assume that placing expensive operations inside an inactive tab automatically prevents their execution. Standard tab content is generally computed during the script run unless you implement conditional execution.

## **42.28 Expanders**

Expanders are useful for optional details, technical information and explanations.

```
with st.expander("View KPI calculation"):    st.latex(        r"ProfitMargin = \frac{Profit}{Revenue}\times100"    )    st.write(        "Profit margin is calculated from "        "aggregated revenue and profit."    )
```

Applications include displaying source citations, analytical methodology, SQL queries, AI tool execution details and calculation explanations.

## **42.29 Containers and placeholders**

Containers group multiple elements together.

```
with st.container(border=True):    st.subheader("Financial Performance")    st.metric("Revenue", "₹35 lakh")    st.metric("Profit", "₹4 lakh")
```

A placeholder created using `st.empty()` can be replaced with new content.

```
placeholder = st.empty()placeholder.info("Processing data...")result = calculate_metrics()placeholder.success("Processing completed")
```

This is useful for processing progress and incremental output.

# **Part H: Forms, Callbacks and Fragments**

## **42.30 What is a Streamlit form?**

Forms allow multiple inputs to be submitted together instead of triggering ordinary script reruns for each input change.

```
with st.form("report_configuration"):    month = st.selectbox(        "Reporting month",        ["October", "November"]    )    include_charts = st.checkbox(        "Include charts",        value=True    )    include_ai_summary = st.checkbox(        "Include AI summary",        value=True    )    submitted = st.form_submit_button(        "Generate Report"    )if submitted:    generate_report(        month,        include_charts,        include_ai_summary    )
```

Forms are especially useful when submitting inputs triggers expensive operations such as LLM inference, database analysis or PDF generation.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.streamlit.io\&sz=32)

Streamlit Docs



## **42.31 What are callbacks?**

Callbacks are functions executed in response to widget interactions.

```
def reset_filters():    st.session_state.region = "All"    st.session_state.month = "November"st.selectbox(    "Region",    ["All", "West", "South", "North"],    key="region")st.selectbox(    "Month",    ["October", "November"],    key="month")st.button(    "Reset Filters",    on_click=reset_filters)
```

Callbacks normally execute before the subsequent full-script rerun.

| Callback parameter | Purpose                                 |
| ------------------ | --------------------------------------- |
| `on_click`         | Execute when a button is clicked        |
| `on_change`        | Execute when a supported widget changes |
| `args`             | Positional callback arguments           |
| `kwargs`           | Keyword callback arguments              |

## **42.32 What is&#x20;**`st.rerun()`**?**

`st.rerun()` stops the current script execution and requests another run.

```
if st.button("Clear Conversation"):    st.session_state.messages = []    st.rerun()
```

Use explicit reruns carefully. Unconditional rerun statements can create infinite execution loops.

## **42.33 What is&#x20;**`st.stop()`**?**

`st.stop()` immediately stops the current script execution.

```
uploaded_file = st.file_uploader(    "Upload a business dataset")if uploaded_file is None:    st.info("Upload a dataset to continue.")    st.stop()# Executes only when a file is availabledf = pd.read_csv(uploaded_file)
```

It is useful for input validation, authentication guards and conditional workflows.

## **42.34 What are Streamlit fragments?**

Fragments allow a selected part of the application to rerun independently rather than rerunning the entire application.

```
@st.fragmentdef regional_analysis():    region = st.selectbox(        "Region",        ["West", "South", "North"]    )    st.dataframe(        df[df["region"] == region]    )regional_analysis()
```

**Normal rerun**

Header

Global KPIs

Revenue chart

Processing status

Entire application executes again.

**Fragment rerun**

Header

Global KPIs

Revenue chart

Processing status

Only the selected fragment executes.

## **42.35 Automatically refreshing fragments**

```
@st.fragment(run_every="10s")def live_processing_status():    status = fetch_processing_status()    st.metric(        "Completed Documents",        status["completed"]    )    st.metric(        "Pending Documents",        status["pending"]    )live_processing_status()
```

This fragment can refresh every ten seconds while the session is active.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.streamlit.io\&sz=32)

Streamlit Docs



It would be useful for displaying your judicial ingestion or Claude batch-processing status.

However, fragments are not replacements for durable background workers, Celery Beat or production job schedulers.

## **42.36 Caching vs fragments vs forms**

| Mechanism          | Purpose                                   |
| ------------------ | ----------------------------------------- |
| Session State      | Preserve session-specific information     |
| Data caching       | Avoid repeating expensive calculations    |
| Resource caching   | Avoid recreating expensive objects        |
| Forms              | Batch user input before submission        |
| Fragments          | Rerun only a selected part                |
| Callbacks          | Execute logic in response to interactions |
| Background workers | Execute durable independent jobs          |

These mechanisms solve different problems and can be combined.

# **Part I: File Upload and Document Processing**

## **42.37 Upload CSV and Excel files**

```
import streamlit as stimport pandas as pduploaded_file = st.file_uploader(    "Upload Business Dataset",    type=["csv", "xlsx"])if uploaded_file is not None:    if uploaded_file.name.lower().endswith(".csv"):        df = pd.read_csv(uploaded_file)    else:        df = pd.read_excel(uploaded_file)    st.success("Dataset loaded successfully")    st.dataframe(df)
```

Excel support may require:

```
pip install openpyxl
```

The uploaded file is available through a file-like Python object.

## **42.38 Upload multiple documents**

```
uploaded_files = st.file_uploader(    "Upload Legal Documents",    type=["pdf", "docx"],    accept_multiple_files=True)for file in uploaded_files:    st.write({        "filename": file.name,        "size_bytes": file.size    })
```

This could serve as the frontend for a simplified Interact document-analysis application.

## **42.39 Validate uploaded datasets**

Never assume uploaded data is correctly structured.

```
REQUIRED_COLUMNS = {    "month",    "region",    "revenue",    "expenses"}missing = REQUIRED_COLUMNS - set(df.columns)if missing:    st.error(        f"Missing required columns: {sorted(missing)}"    )    st.stop()
```

Production validation should additionally cover file signatures, file size, parser errors, malformed values, duplicate records, decompression limits, confidential information and authorization.

Restricting the displayed file extensions is not sufficient security validation.

## **42.40 Avoid repeatedly parsing uploaded files**

```
from io import BytesIO@st.cache_data(    scope="session",    max_entries=3)def parse_csv(file_bytes):    return pd.read_csv(        BytesIO(file_bytes)    )if uploaded_file is not None:    df = parse_csv(        uploaded_file.getvalue()    )
```

The cache identity includes the uploaded file bytes.

This example uses the session-scoped caching API supported by current Streamlit versions. For older versions, store validated private datasets in Session State instead.

For large datasets, prefer uploading to object storage and processing them through a separate ingestion pipeline rather than repeatedly retaining large files in application memory.

# **Part J: DataFrames and Editable Tables**

## **42.41 Display a DataFrame**

```
st.dataframe(    df,    hide_index=True,    width="stretch")
```

Streamlit's DataFrame component supports interactive exploration, including sorting and scrolling.

## **42.42 Format business columns**

```
st.dataframe(    df,    column_config={        "revenue": st.column_config.NumberColumn(            "Revenue (INR)",            format="%.2f"        ),        "expenses": st.column_config.NumberColumn(            "Expenses (INR)",            format="%.2f"        ),        "profit_margin": (            st.column_config.ProgressColumn(                "Profit Margin",                min_value=-100,                max_value=100,                format="%.2f%%"            )        )    },    hide_index=True)
```

Column configuration allows technical field names to be displayed as meaningful business labels.

## **42.43&#x20;**`st.dataframe()`**&#x20;vs&#x20;**`st.table()`**&#x20;vs&#x20;**`st.data_editor()`

| Function           | Purpose                      |
| ------------------ | ---------------------------- |
| `st.dataframe()`   | Interactive data exploration |
| `st.table()`       | Static table display         |
| `st.data_editor()` | User-editable data           |

## **42.44 Editable business targets**

```
targets = pd.DataFrame({    "region": ["West", "South", "North"],    "target": [2800000, 1700000, 1000000]})edited_targets = st.data_editor(    targets,    disabled=["region"],    column_config={        "target": st.column_config.NumberColumn(            "Sales Target",            min_value=0,            step=100000        )    })if st.button("Save Targets"):    save_validated_targets(        edited_targets    )
```

### **Editable sales targets**

Edit the target values to recalculate the business KPIs. All monetary values are in lakh rupees.

| Region | Actual | Target | Achievement |
| ------ | ------ | ------ | ----------- |
| West   | 14     |        | 50.0%       |
| South  | 12     |        | 70.6%       |
| North  | 9      |        | 90.0%       |

Revised total target

# **₹55.0L**

Overall achievement

# **63.64%**

Reset targets

Editable values must be validated at the backend before saving them to a database. Frontend input restrictions are not sufficient.

# **Part K: KPI Dashboards and Plotly Integration**

## **42.45 Create KPI cards**

```
total_revenue = df["revenue"].sum()total_expenses = df["expenses"].sum()profit = total_revenue - total_expensesprofit_margin = (    profit / total_revenue * 100    if total_revenue != 0    else None)col1, col2, col3 = st.columns(3)col1.metric(    "Revenue",    f"₹{total_revenue:,.0f}")col2.metric(    "Profit",    f"₹{profit:,.0f}")col3.metric(    "Profit Margin",    f"{profit_margin:.2f}%"    if profit_margin is not None    else "N/A")
```

## **42.46 Display built-in Streamlit charts**

```
monthly = (    df.groupby("month")["revenue"]    .sum())st.line_chart(monthly)st.bar_chart(monthly)
```

Common chart functions:

| Function             | Purpose                    |
| -------------------- | -------------------------- |
| `st.line_chart()`    | Time-series visualization  |
| `st.bar_chart()`     | Category comparisons       |
| `st.area_chart()`    | Area visualization         |
| `st.scatter_chart()` | Numerical relationships    |
| `st.pyplot()`        | Matplotlib figures         |
| `st.plotly_chart()`  | Interactive Plotly figures |
| `st.altair_chart()`  | Altair visualizations      |

## **42.47 Integrate Plotly charts**

```
import plotly.express as pxmonthly = (    df.groupby("month", as_index=False)    [["revenue", "expenses"]]    .sum()    .sort_values("month"))fig = px.line(    monthly,    x="month",    y=["revenue", "expenses"],    markers=True,    title="Monthly Financial Performance")st.plotly_chart(    fig,    width="stretch")
```

Revenue (₹L)Expenses (₹L)

1827364554AugSepOctNov

Streamlit directly supports rendering Plotly Figure objects.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.streamlit.io\&sz=32)

Streamlit Docs



## **42.48 Interactive chart selections**

Plotly selections can trigger further Streamlit analysis.

```
fig = px.scatter(    usage,    x="input_tokens",    y="latency_ms",    color="module")selection = st.plotly_chart(    fig,    key="latency_chart",    on_select="rerun",    selection_mode=["box", "lasso"])st.write(selection.selection.points)
```

The application can use selected observations to calculate additional statistics or display underlying records.

This is a foundation for dashboard cross-filtering.

# **Part L: PostgreSQL and API Integration**

## **42.49 Connect Streamlit to PostgreSQL**

Install the dependencies:

```
pip install sqlalchemy psycopg
```

Store database connection information in:

```
.streamlit/secrets.toml
```

Example configuration:

```
[connections.analytics]
url = "postgresql+psycopg://USER:PASSWORD@HOST:5432/DATABASE"
```

Python:

```
conn = st.connection(    "analytics",    type="sql")df = conn.query(    """    SELECT        module,        SUM(input_tokens + output_tokens)            AS total_tokens    FROM llm_usage    GROUP BY module    """,    ttl=60)st.dataframe(df)
```

Streamlit provides connection management and SQL query integration through `st.connection()`.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.streamlit.io\&sz=32)

Streamlit Docs+1



## **42.50 Parameterized SQL queries**

```
df = conn.query(    """    SELECT        module,        SUM(input_tokens + output_tokens)            AS total_tokens    FROM llm_usage    WHERE organization_id = :organization_id    GROUP BY module    """,    params={        "organization_id": authorized_org_id    },    ttl=60)
```

The organization ID must come from verified authorization context.

Do not concatenate user input directly into SQL queries.

Also ensure that cached query results respect tenant and user-level access restrictions.

## **42.51 Integrate an existing FastAPI service**

For your architecture, Streamlit does not need to directly implement every backend operation.

```
import requestsdef fetch_analytics(    access_token,    organization_id):    response = requests.get(        "https://api.example.com/analytics",        headers={            "Authorization":                f"Bearer {access_token}"        },        params={            "organization_id": organization_id        },        timeout=30    )    response.raise_for_status()    return response.json()
```

Streamlit can operate as an analytical frontend over a separate FastAPI or Django backend.

**Streamlit application**

Dashboard, file upload and conversational analytics

**FastAPI / Django**

Authentication, analytical APIs and AI orchestration

PostgreSQL

Redis

LLM provider

This separation is useful when the analytical backend must also support other applications.

# **Part M: Build LLM Chat Applications**

## **42.52 Streamlit chat components**

| Function            | Responsibility                      |
| ------------------- | ----------------------------------- |
| `st.chat_input()`   | Accept conversational user input    |
| `st.chat_message()` | Display user and assistant messages |
| `st.write_stream()` | Display incremental streamed output |
| `st.status()`       | Show processing stages              |
| `st.session_state`  | Maintain conversational history     |

Streamlit provides native components for conversational applications, including the ability to display charts and tables within chat messages.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.streamlit.io\&sz=32)

Streamlit Docs



## **42.53 Create a basic chatbot**

```
import streamlit as stst.title("AI Assistant")if "messages" not in st.session_state:    st.session_state.messages = []for message in st.session_state.messages:    with st.chat_message(message["role"]):        st.write(message["content"])if prompt := st.chat_input("Ask a question"):    st.session_state.messages.append({        "role": "user",        "content": prompt    })    with st.chat_message("user"):        st.write(prompt)    response = f"You asked: {prompt}"    with st.chat_message("assistant"):        st.write(response)    st.session_state.messages.append({        "role": "assistant",        "content": response    })
```

This example implements conversational state but does not yet call an LLM.

## **42.54 Chatbot architecture**

```
User enters a question
          ↓
Add question to Session State
          ↓
Display user message
          ↓
Call LLM or analytical agent
          ↓
Stream assistant response
          ↓
Save completed response
          ↓
Render conversation on next rerun
```

This is similar to the chat-history and streaming concepts we covered while discussing AI agents and FastAPI.

## **42.55 Integrate Claude streaming**

Since you already work with Anthropic models, consider the following simplified synchronous Streamlit integration.

Install the SDK:

```
pip install anthropic
```

Configure secrets:

```
ANTHROPIC_API_KEY = "YOUR_API_KEY"
ANTHROPIC_MODEL = "YOUR_SUPPORTED_MODEL_ID"
```

Python:

```
from anthropic import Anthropicimport streamlit as st@st.cache_resourcedef get_client():    return Anthropic(        api_key=st.secrets["ANTHROPIC_API_KEY"]    )client = get_client()def stream_claude(messages):    with client.messages.stream(        model=st.secrets["ANTHROPIC_MODEL"],        max_tokens=2048,        messages=messages    ) as stream:        yield from stream.text_stream
```

Inside your chatbot:

```
with st.chat_message("assistant"):    response = st.write_stream(        stream_claude(            st.session_state.messages        )    )st.session_state.messages.append({    "role": "assistant",    "content": response})
```

This displays generated text incrementally rather than waiting for the complete response.

For production, add token budgeting, exception handling, usage recording, request timeouts, history persistence and provider-specific configuration.

The example deliberately uses a configurable model ID instead of hardcoding a particular model version.

# **Part N: AI Agents and Conversational Analytics**

## **42.56 Display AI agent execution stages**

An AI Business Analyst may perform several operations before producing an answer.

For example:

```
with st.status(    "Analyzing business performance...",    expanded=True) as status:    st.write("Validating business dataset")    validated_data = validate_dataset(df)    st.write("Calculating financial KPIs")    metrics = calculate_kpis(validated_data)    st.write("Investigating regional performance")    analysis = analyze_regions(validated_data)    st.write("Generating management summary")    summary = generate_ai_summary(        metrics,        analysis    )    status.update(        label="Analysis completed",        state="complete",        expanded=False    )st.write(summary)
```

**Business analysis completed**

Validate uploaded dataset

Calculate revenue and profit

Compare reporting periods

Investigate regional contributions

Generate executive summary

**Analysis result**

November revenue declined by 30%, with West accounting for 73.33% of the total decline. Further investigation should focus on regional order volume and operating expenses.

Illustrative execution trace, not a live agent run.

An agent interface should display meaningful tool actions and status updates, rather than exposing private internal reasoning.

## **42.57 Display a chart inside an AI conversation**

```
with st.chat_message("assistant"):    st.write(        "Here is the revenue comparison "        "for each region."    )    fig = px.bar(        regional_data,        x="region",        y="revenue"    )    st.plotly_chart(        fig,        key="regional_analysis_chart"    )    st.dataframe(        regional_data    )
```

An AI analyst can return richer responses than plain text.

Possible outputs include:

| Output   | Example                       |
| -------- | ----------------------------- |
| Text     | Executive summary             |
| Table    | Regional revenue breakdown    |
| Chart    | Monthly financial trend       |
| KPI      | Overall profit margin         |
| Alert    | Unexpected cost increase      |
| Evidence | Source transaction references |
| File     | Generated Excel or PDF report |

## **42.58 AI analytical tools**

For your proposed AI Business Analyst project, you could define the following tools.

| Tool                     | Responsibility                           |
| ------------------------ | ---------------------------------------- |
| `profile_dataset`        | Understand uploaded data                 |
| `calculate_kpis`         | Calculate approved metrics               |
| `compare_periods`        | Compare reporting periods                |
| `analyze_segments`       | Compare business categories              |
| `detect_anomalies`       | Identify unusual observations            |
| `execute_approved_query` | Retrieve authorized business information |
| `generate_chart`         | Create an appropriate visualization      |
| `generate_report`        | Produce an exportable report             |
| `explain_findings`       | Generate evidence-based summaries        |

The Streamlit application acts as the user interface, while an agent orchestrates the required analytical tools.

# **Part O: Background Jobs and Live Status**

## **42.59 Why not execute every long-running task directly?**

Suppose a user uploads 800 PDF pages and requests a comprehensive document analysis.

If your Streamlit script directly performs the entire operation, the current execution remains occupied while processing continues.

Potential problems include slow interactions, lost progress after disconnection, duplicate processing and difficult cancellation handling.

A better architecture for long-running jobs is:

**Streamlit UI**

Submit analysis request

**FastAPI job endpoint**

Create durable session ID

**Queue**

SQS, Redis or another broker

**Background workers**

OCR, retrieval and LLM processing

**PostgreSQL**

Persist results and job status

**Streamlit status fragment**

Retrieve and display progress

## **42.60 Track a background job**

```
if st.button("Start Analysis"):    response = submit_analysis_job()    st.session_state.job_id = (        response["session_id"]    )
```

Display job status:

```
@st.fragment(run_every="5s")def show_job_progress():    job_id = st.session_state.get("job_id")    if not job_id:        return    status = get_job_status(job_id)    st.progress(        status["progress"] / 100    )    st.write(        status["status"]    )    if status["status"] == "completed":        st.success("Analysis completed")        st.write(status["result"])show_job_progress()
```

The submission and status functions represent your existing backend APIs.

This design would fit your Interact batch-processing architecture, where a session ID can be used to retrieve persisted results.

A production implementation should stop unnecessary polling after the job reaches a terminal state and provide appropriate cancellation and failure recovery.

# **Part P: Downloading Reports**

## **42.61 Download CSV data**

```
csv_bytes = df.to_csv(    index=False).encode("utf-8")st.download_button(    label="Download CSV Report",    data=csv_bytes,    file_name="business_report.csv",    mime="text/csv")
```

When exporting spreadsheet-compatible CSV files containing untrusted text, account for spreadsheet formula injection.

## **42.62 Download Excel reports**

```
from io import BytesIObuffer = BytesIO()with pd.ExcelWriter(    buffer,    engine="xlsxwriter",    engine_kwargs={        "options": {            "strings_to_formulas": False,            "strings_to_urls": False        }    }) as writer:    df.to_excel(        writer,        sheet_name="Business Data",        index=False    )st.download_button(    "Download Excel Report",    data=buffer.getvalue(),    file_name="business_report.xlsx",
```

## **42.63 Download generated PDF reports**

```
pdf_bytes = generate_pdf_report(    metrics,    analysis)st.download_button(    "Download PDF Report",    data=pdf_bytes,    file_name="management_report.pdf",    mime="application/pdf")
```

The `generate_pdf_report()` function represents the report-generation service we studied in earlier topics.

For large reports, store generated artifacts in S3 and provide authorized download URLs rather than retaining every report in Streamlit server memory.

# **Part Q: Multipage Streamlit Applications**

## **42.64 Why use multiple pages?**

A complete AI-powered business application should separate related functionality instead of putting everything into a single Python file.

A proposed project structure:

```
ai_business_analyst/
│
├── app.py
│
├── pages/
│   ├── overview.py
│   ├── financial.py
│   ├── operations.py
│   ├── data_explorer.py
│   ├── ai_analyst.py
│   └── reports.py
│
├── services/
│   ├── database.py
│   ├── llm_service.py
│   ├── analytics_service.py
│   ├── report_service.py
│   └── job_service.py
│
├── analytics/
│   ├── kpis.py
│   ├── eda.py
│   ├── statistics.py
│   ├── forecasting.py
│   └── anomalies.py
│
├── agents/
│   ├── planner.py
│   ├── tools.py
│   ├── prompts.py
│   └── schemas.py
│
├── components/
│   ├── charts.py
│   ├── filters.py
│   └── kpi_cards.py
│
├── tests/
│
├── .streamlit/
│   ├── config.toml
│   └── secrets.toml
│
├── requirements.txt
├── Dockerfile
└── README.md
```

## **42.65 Automatic pages directory**

Streamlit supports automatic multipage navigation using a `pages/` directory.

```
app.py

pages/
    1_Overview.py
    2_Financial_Analysis.py
    3_AI_Analyst.py
    4_Reports.py
```

## **42.66 Custom navigation using&#x20;**`st.navigation()`

For greater control:

```
import streamlit as stst.set_page_config(    page_title="AI Business Analyst",    layout="wide")pages = {    "Management": [        st.Page(            "pages/overview.py",            title="Executive Overview"        ),        st.Page(            "pages/financial.py",            title="Financial Analytics"        )    ],    "Artificial Intelligence": [        st.Page(            "pages/ai_analyst.py",            title="AI Analyst"        ),        st.Page(            "pages/data_explorer.py",            title="Data Explorer"        )    ],    "Reports": [
```

`st.Page()` defines pages, while `st.navigation()` manages page selection and execution.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.streamlit.io\&sz=32)

Streamlit Docs+1



This provides more flexibility than a single-page dashboard.

# **Part R: Authentication, Authorization and Security**

## **42.67 Streamlit authentication**

Streamlit supports authentication through configured OpenID Connect identity providers.

```
if not st.user.is_logged_in:    st.title("Login Required")    if st.button("Sign In"):        st.login()    st.stop()st.write(    f"Welcome, {st.user.name}")if st.button("Logout"):    st.logout()
```

The identity provider and application credentials must first be configured through Streamlit secrets.

OpenID Connect establishes the user's identity. Business authorization must still be implemented independently.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.streamlit.io\&sz=32)

Streamlit Docs+1



## **42.68 Authentication vs authorization**

| Authentication                    | Authorization                    |
| --------------------------------- | -------------------------------- |
| Who are you?                      | What are you allowed to access?  |
| Login through Google or Microsoft | Access Finance dashboard         |
| Verify user identity              | Verify organization membership   |
| Identity provider                 | Application permissions and RBAC |

For your multi-tenant legal technology platform, authenticating a user does not automatically authorize them to access every organization's documents, analytics or billing information.

## **42.69 Secrets management**

Do not write secrets directly into application source code.

Incorrect:

```
api_key = "actual-secret-api-key"
```

Better:

```
api_key = st.secrets["ANTHROPIC_API_KEY"]
```

Add the local secrets file to `.gitignore`.

```
.streamlit/secrets.toml
.env
__pycache__/
.venv/
```

For production AWS deployments, use appropriate secret-management services and IAM permissions.

## **42.70 Important security considerations**

| Risk                       | Mitigation                                      |
| -------------------------- | ----------------------------------------------- |
| Cross-tenant cached data   | Permission-aware caching                        |
| Unauthorized SQL queries   | Parameterized queries and read-only roles       |
| Malicious uploaded files   | File validation and resource limits             |
| Prompt injection           | Treat uploaded content as untrusted data        |
| API key exposure           | Server-side secret management                   |
| Excessive LLM requests     | Rate limits and quotas                          |
| Unauthorized exports       | Backend permission verification                 |
| Sensitive chart metadata   | Remove unauthorized fields before rendering     |
| Untrusted HTML             | Avoid unrestricted HTML or JavaScript execution |
| Arbitrary Python execution | Expose approved analytical tools                |

These considerations are essential when transitioning from a portfolio prototype to an enterprise application.

# **Part S: Performance Optimization**

## **42.71 Common Streamlit performance problems**

| Problem                   | Cause                               | Solution                              |
| ------------------------- | ----------------------------------- | ------------------------------------- |
| Slow filter changes       | Expensive full-script reruns        | Caching and fragments                 |
| Repeated LLM calls        | Inference inside unconditional code | Forms, buttons and Session State      |
| Large model memory usage  | Model repeatedly initialized        | Resource caching                      |
| Slow database queries     | Repeated aggregation                | Cached queries and materialized views |
| Application memory growth | Retaining large datasets            | External storage and bounded caches   |
| Slow chart rendering      | Too many observations               | Server-side aggregation               |
| Excessive API requests    | Frequent widget changes             | Forms and controlled refresh          |
| Lost job progress         | Job stored only in session          | Persistent job records                |
| Duplicate processing      | Repeated submission                 | Idempotency keys                      |
| Slow reports              | Synchronous generation              | Background workers                    |

## **42.72 Avoid repeated LLM inference**

Incorrect:

```
question = st.text_input("Question")if question:    answer = call_llm(question)    st.write(answer)
```

Any subsequent full-script rerun while the question remains populated may trigger another LLM call.

Better:

```
with st.form("ai_analysis"):    question = st.text_area(        "Business question"    )    submitted = st.form_submit_button(        "Analyze"    )if submitted and question.strip():    st.session_state.answer = (        call_llm(question)    )if "answer" in st.session_state:    st.write(        st.session_state.answer    )
```

This separates generating an answer from displaying an already generated answer.

## **42.73 Async programming in Streamlit**

Streamlit is primarily designed around synchronous script execution.

Async operations can be integrated, but you should carefully manage event-loop ownership and async client lifecycles.

Avoid casually caching asynchronous clients that may become associated with a closed or incompatible event loop.

For your existing AsyncAnthropic and asynchronous Bedrock-related workflows, a cleaner architecture may be to keep asynchronous orchestration inside FastAPI and call that service from Streamlit.

## **42.74 Scaling Streamlit applications**

For a production deployment, consider:

| Concern                       | Design approach                                |
| ----------------------------- | ---------------------------------------------- |
| Multiple users                | Server resource sizing                         |
| Multiple application replicas | Load balancing and appropriate session routing |
| Durable conversation history  | PostgreSQL                                     |
| Distributed cache             | Redis                                          |
| Long-running processing       | Background worker infrastructure               |
| Shared document files         | S3                                             |
| Model inference               | Separate inference service                     |
| Monitoring                    | Application logs and metrics                   |
| Authentication                | OIDC and backend RBAC                          |

Ordinary Streamlit caching and Session State should not be treated as distributed application state across multiple containers.

# **Part T: Deployment and Testing**

## **42.75 Streamlit configuration**

Create:

```
.streamlit/config.toml
```

Example:

```
[theme]
primaryColor = "#2563EB"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F3F4F6"
textColor = "#111827"

[server]
headless = true
maxUploadSize = 100

[browser]
gatherUsageStats = false
```

The configured upload size is measured in megabytes.

Application-level limits should still be enforced according to the workload and security requirements.

## **42.76 Deployment using Docker**

Example `requirements.txt`:

```
streamlit
pandas
numpy
plotly
openpyxl
xlsxwriter
anthropic
sqlalchemy
psycopg[binary]
requests
```

For production deployments, pin tested dependency versions.

Dockerfile:

```
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir \
    -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", \
     "--server.address=0.0.0.0", \
     "--server.port=8501", \
     "--server.headless=true"]
```

Build:

```
docker build -t ai-business-analyst .
```

Run:

```
docker run \
  -p 127.0.0.1:8501:8501 \
  ai-business-analyst
```

This starts the application on a locally accessible port.

Streamlit also documents container-based deployment for cloud environments.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.streamlit.io\&sz=32)

Streamlit Docs



Do not include local secrets inside the Docker image. Exclude them through `.dockerignore` and inject production credentials securely.

## **42.77 Deployment architecture on AWS**

**Business users**

**Application Load Balancer**

HTTPS and traffic routing

**ECS / EC2**

Containerized Streamlit application

**FastAPI analytics backend**

Business calculations and agent orchestration

RDS

Business data

Redis

Distributed cache

S3

Reports and documents

Bedrock / LLM API

AI inference

SQS / Workers

Background jobs

CloudWatch

Monitoring

This is a proposed enterprise deployment architecture, not a requirement for a small portfolio application.

## **42.78 Testing Streamlit applications**

Streamlit provides an application testing framework called `AppTest`.

Example application:

```
# counter_app.pyimport streamlit as stif "count" not in st.session_state:    st.session_state.count = 0if st.button("Increment"):    st.session_state.count += 1st.write(st.session_state.count)
```

Test:

```
# test_counter.pyfrom streamlit.testing.v1 import AppTestdef test_counter():    app = AppTest.from_file(        "counter_app.py"    ).run()    assert not app.exception    app.button[0].click().run()    assert app.session_state["count"] == 1
```

Run:

```
pytest -v
```

`AppTest` supports simulated application execution, widget interactions and state assertions.&#x20;

[image](https://www.google.com/s2/favicons?domain=https://docs.streamlit.io\&sz=32)

Streamlit Docs+1



You should also independently test your KPI calculations, database queries and AI analytical tools.

# **Part U: Practical Project — Complete AI Business Analyst Dashboard**

## **42.79 Project requirements**

Build an application where users can upload business datasets, calculate KPIs, explore financial performance and interact with an AI analyst.

Core features:

| Module              | Functionality                                |
| ------------------- | -------------------------------------------- |
| Data ingestion      | CSV and Excel upload                         |
| Validation          | Required columns and numeric data            |
| Executive dashboard | Revenue, expenses, profit and margins        |
| Filters             | Reporting period and region                  |
| Analytics           | Period comparisons and contribution analysis |
| Visualization       | Interactive Plotly charts                    |
| Data explorer       | Interactive tabular information              |
| AI analyst          | Natural-language business questions          |
| Reports             | CSV, Excel and PDF exports                   |
| Monitoring          | API errors and AI usage                      |
| Security            | Authentication and access controls           |

## **42.80 Interactive application demonstration**

## **AI Business Analyst**

Executive intelligence workspace

Demo

OverviewDataAI AnalystReports

Reporting periodNovember 2026

RegionAll regions

Total revenue

# **₹35L**

-30.0% MoM

Total expenses

# **₹31L**

Profit

# **₹4L**

Profit margin

# **11.43%**

Target achievement

**63.64%**

**Regional financial performance**

Revenue

Expenses

**Executive summary**

November revenue declined by 30%, while total expenses increased by ₹1 lakh. West accounted for 73.33% of the revenue decline.

Functional educational simulation using synthetic data. Analytical responses are calculated deterministically; no external LLM or database is connected.

This demonstrates how the concepts from our previous 41 topics can come together in a single analytical product.

## **42.81 Complete starter application**

The following is a runnable-style starter implementation for the dashboard. It supports CSV and Excel uploads, dataset validation, business filtering, KPI calculation, Plotly visualization and CSV export.

Create `app.py`:

```
from io import BytesIOimport numpy as npimport pandas as pdimport plotly.express as pximport streamlit as st# -----------------------------------# Application configuration# -----------------------------------st.set_page_config(    page_title="AI Business Analyst",    layout="wide")st.title("AI Business Analyst")st.caption(    "Interactive business intelligence "    "and management reporting")# -----------------------------------# Data ingestion# -----------------------------------@st.cache_data(    scope="session",    max_entries=3)def load_dataset(content, extension):    buffer = BytesIO(content)
```

Run:

```
streamlit run app.py
```

Example input dataset:

```
month,region,revenue,expenses
2026-10,West,2500000,1500000
2026-10,South,1500000,900000
2026-10,North,1000000,600000
2026-11,West,1400000,1600000
2026-11,South,1200000,900000
2026-11,North,900000,600000
```

For the complete six-row dataset, expected KPIs are:

| KPI            | Expected value |
| -------------- | -------------- |
| Total revenue  | ₹85,00,000     |
| Total expenses | ₹61,00,000     |
| Total profit   | ₹24,00,000     |
| Profit margin  | 28.24%         |

The starter assumes ISO-formatted reporting months and monetary values in rupees. The management summaries are currently deterministic. LLM tool calling, authentication, production-grade schema validation and background processing are proposed extensions.

# **Part V: Important Interview Questions and Answers**

| Interview question                            | Interview-ready answer                                                                             |
| --------------------------------------------- | -------------------------------------------------------------------------------------------------- |
| What is Streamlit?                            | A Python framework for building interactive data and AI applications.                              |
| Why use Streamlit?                            | It enables rapid application development without requiring a separate frontend implementation.     |
| How does Streamlit execute code?              | It normally reruns the application script from top to bottom on widget interactions.               |
| What is Session State?                        | Session-specific storage that preserves values across reruns.                                      |
| Does Session State provide permanent storage? | No. It is associated with the active application session.                                          |
| What is `st.cache_data`?                      | A decorator for caching reusable data and computed results.                                        |
| What is `st.cache_resource`?                  | A decorator for reusing initialized resources such as models and database engines.                 |
| Difference between the two cache decorators?  | Data caching returns copies, whereas resource caching returns cached resource instances.           |
| What is TTL?                                  | The lifetime of a cached entry before it becomes expired.                                          |
| What is a widget key?                         | An identifier used to distinguish and access widget state.                                         |
| What is a callback?                           | A function executed in response to a widget event.                                                 |
| What is a form?                               | A container that batches input values until submission.                                            |
| What is a fragment?                           | A section of an application that can rerun independently.                                          |
| What does `st.rerun()` do?                    | Stops the current execution and requests a rerun.                                                  |
| What does `st.stop()` do?                     | Immediately stops execution of the current script run.                                             |
| How do you upload files?                      | Use `st.file_uploader()` and validate the uploaded content.                                        |
| How do you display interactive charts?        | Use components such as `st.plotly_chart()`.                                                        |
| What is `st.data_editor()`?                   | A component for displaying and editing tabular information.                                        |
| How do you create KPI cards?                  | Use `st.metric()` with an appropriate value and optional delta.                                    |
| How do you create a chatbot?                  | Use chat input, chat message components and conversation state.                                    |
| How do you stream LLM output?                 | Pass an appropriate generator or stream to `st.write_stream()`.                                    |
| How do you connect PostgreSQL?                | Use `st.connection()`, SQLAlchemy or an authenticated backend API.                                 |
| How do you create multiple pages?             | Use the pages directory or `st.Page()` with `st.navigation()`.                                     |
| How do you protect credentials?               | Use secrets management and avoid committing credentials to source control.                         |
| How do you authenticate users?                | Configure an appropriate OIDC provider or an external authentication architecture.                 |
| Is Streamlit caching globally shared?         | It can be shared by default; use appropriate session scoping or permission-aware cache identities. |
| How do you handle long-running AI jobs?       | Submit them to durable background workers and retrieve progress through APIs.                      |
| How do you deploy Streamlit?                  | Use a Python hosting service, virtual machine or containerized cloud deployment.                   |
| What is AppTest?                              | Streamlit's framework for simulated application and widget testing.                                |
| Streamlit vs Dash?                            | Streamlit emphasizes rapid script-based development; Dash emphasizes component-driven callbacks.   |
| Streamlit vs FastAPI?                         | Streamlit provides interactive application interfaces; FastAPI provides programmable API services. |
| Can Streamlit and FastAPI be combined?        | Yes. Streamlit can act as the frontend of a FastAPI analytical backend.                            |

# **Part W: Scenario-Based Interview Questions**

## **Scenario 1: Your Streamlit application calls an LLM every time a filter changes**

**Suggested answer:**

I would investigate the script rerun mechanism. If the LLM call is located in unconditional code or a condition that remains true across reruns, changing unrelated widgets may trigger duplicate inference.

I would move inference behind a deliberate form submission or button click and persist the generated result in Session State.

This would reduce latency, token consumption and unnecessary provider expenditure.

## **Scenario 2: Your application loads a 2 GB dataset whenever a widget changes**

I would avoid repeatedly loading the entire dataset. Depending on the requirements, I would use database-side aggregation, Parquet projection, DuckDB queries or incremental processing.

I would cache appropriate analytical results and use fragments to isolate independent dashboard sections.

For private datasets, I would ensure cached results respect access restrictions.

## **Scenario 3: How would you build a Streamlit RAG application?**

I would create a document-upload interface, validate files and submit document-ingestion jobs.

The backend would extract and chunk text, generate embeddings and store them in an appropriate vector database.

The Streamlit chat interface would submit questions to the RAG service, stream the generated answer and display supporting citations.

Persistent storage would maintain document permissions, conversation history and job status.

## **Scenario 4: One user's analytical results appear in another user's session**

I would investigate global mutable resources, shared caches and insufficient authorization checks.

I would ensure that private information is stored in session-specific or durable tenant-isolated storage and that all cache identities include relevant permission context.

I would also verify authorization before querying or returning analytical data.

## **Scenario 5: Management wants real-time operational processing statistics**

I would expose an authorized backend endpoint returning current job statistics.

The Streamlit frontend could periodically refresh a status fragment. For higher-frequency or complex interactions, a custom frontend might be preferable.

The underlying processing jobs and authoritative status records would remain in separate durable infrastructure.

## **Scenario 6: How would you build a complete AI-powered MIS application in Streamlit?**

I would separate the system into data ingestion, validation, analytical calculations, visualization, AI orchestration and report generation.

Streamlit would provide file uploads, filters, KPI cards, interactive charts and conversational analysis.

The LLM would select approved tools, while Python or SQL would calculate business metrics. I would introduce caching, authorization, persistent storage and background workers as required.

## **Scenario 7: Would you choose Streamlit for an enterprise legal SaaS product?**

Streamlit would be useful for internal analytics, prototypes, model evaluation and administrative tools.

For a complex product requiring custom contract workflows, real-time collaborative editing, multi-tenant authorization and extensive UI customization, I would generally retain a dedicated frontend such as Next.js and backend services such as Django and FastAPI.

# **Part X: Relating Streamlit to Your Professional Experience**

| Your project               | Potential Streamlit application               |
| -------------------------- | --------------------------------------------- |
| Interact                   | Document upload and conversational analysis   |
| Claude batch processing    | Batch status monitoring dashboard             |
| Judicial ingestion         | Court-wise processing analytics               |
| Metadata normalization     | Data-quality investigation interface          |
| Judicial deduplication     | Duplicate and canonical document explorer     |
| OCR benchmarks             | Compare extraction accuracy and speed         |
| Nemotron analysis          | Model performance and cost dashboard          |
| JSON repair                | Inspect failed extraction outputs             |
| OpenSearch synchronization | Indexing status dashboard                     |
| LLM usage analytics        | RPM, TPM and inference cost monitoring        |
| Billing system             | Subscription and quota analytics              |
| Contract management        | Contract risk and lifecycle dashboards        |
| OfflineLM                  | Local model benchmark interface               |
| AI Business Analyst        | Complete conversational analytics application |

## **Interview-ready explanation**

> I understand how to develop interactive data and AI applications using Streamlit, including file ingestion, session management, caching, Plotly visualization and conversational interfaces.
>
> I can connect Streamlit applications to PostgreSQL and existing FastAPI services, integrate LLM streaming and expose approved analytical tools to AI agents.
>
> For longer-running AI workflows, I would use durable background processing rather than relying on the Streamlit session itself.
>
> I also understand how to optimize script reruns, prevent duplicate LLM requests, maintain tenant isolation and deploy containerized analytical applications.

Use this explanation to communicate your understanding while distinguishing actual Streamlit implementations from proposed projects.

# **Revision Cheat Sheet**

| Requirement            | Streamlit technique    |
| ---------------------- | ---------------------- |
| Start application      | `streamlit run app.py` |
| Configure page         | `st.set_page_config()` |
| KPI cards              | `st.metric()`          |
| Dropdown               | `st.selectbox()`       |
| Multiple selection     | `st.multiselect()`     |
| Numerical filter       | `st.slider()`          |
| Preserve state         | `st.session_state`     |
| Cache calculations     | `@st.cache_data`       |
| Cache models           | `@st.cache_resource`   |
| Sidebar                | `st.sidebar`           |
| Horizontal layout      | `st.columns()`         |
| Group sections         | `st.tabs()`            |
| Optional details       | `st.expander()`        |
| Batch input submission | `st.form()`            |
| Independent rerun      | `@st.fragment`         |
| Trigger rerun          | `st.rerun()`           |
| Stop execution         | `st.stop()`            |
| Upload documents       | `st.file_uploader()`   |
| Download reports       | `st.download_button()` |
| Interactive tables     | `st.dataframe()`       |
| Editable tables        | `st.data_editor()`     |
| Interactive charts     | `st.plotly_chart()`    |
| Chat input             | `st.chat_input()`      |
| Chat output            | `st.chat_message()`    |
| Streaming output       | `st.write_stream()`    |
| Processing updates     | `st.status()`          |
| Progress indicator     | `st.progress()`        |
| Database connection    | `st.connection()`      |
| Secrets management     | `st.secrets`           |
| Authentication         | `st.login()`           |
| Multipage navigation   | `st.navigation()`      |
| Application testing    | `AppTest`              |

Official reference: [Streamlit Documentation](https://docs.streamlit.io/?utm_source=chatgpt.com).

The datasets and visual demonstrations in this lesson are educational examples. The Python snippets have not been independently executed here. Some APIs require recent Streamlit versions, and the proposed production architecture requires additional security, integration and deployment testing.

# **Preparation Progress**

Overall interview preparation

# **87.5%**

42 of 48 topics completed

Phase 1: AI and Automation

**17/17**

Phase 2: Python Development

**17/17**

Phase 3: Dashboard and MIS

**8/14**

# **Next: Topic 43 — Interactive Dashboard Architecture and Development**

| Upcoming concept           | What you will learn                             |
| -------------------------- | ----------------------------------------------- |
| Dashboard architecture     | End-to-end dashboard system design              |
| Dashboard requirements     | Translate business objectives into features     |
| Executive dashboards       | High-level management reporting                 |
| Operational dashboards     | Real-time process monitoring                    |
| Analytical dashboards      | Interactive investigation                       |
| Dashboard UI/UX            | Layout, hierarchy and usability                 |
| KPI cards                  | Meaningful performance indicators               |
| Global filters             | Consistent filtering across components          |
| Cross-filtering            | Link interactions across charts                 |
| Drill-down                 | Navigate from summaries to details              |
| Drill-through              | Inspect underlying records                      |
| Dashboard state management | Maintain filters and selections                 |
| Dashboard APIs             | Design scalable analytical endpoints            |
| Dashboard caching          | Reduce repeated analytical queries              |
| Real-time updates          | Polling, SSE and WebSockets                     |
| Data aggregation           | Improve query and rendering performance         |
| Materialized views         | Precompute expensive analytical results         |
| RBAC                       | Role-specific dashboards                        |
| Multi-tenancy              | Organization-specific data isolation            |
| Responsive dashboards      | Desktop and mobile layouts                      |
| Dashboard testing          | Validate metrics and interactions               |
| AI-powered dashboards      | Conversational analytics and automated insights |
| Practical system design    | Build an enterprise-ready MIS dashboard         |

**Say Next to continue with Topic 43.**
