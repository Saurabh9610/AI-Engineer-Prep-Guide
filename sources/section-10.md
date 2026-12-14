# Topic 10: MCP, Agent Tools and Skills

This is a **very high-priority topic for your AI Engineer interview**, especially because the job involves building AI agents, integrating business applications and automating routine processes.

Imagine you are building an AI assistant that needs to interact with PostgreSQL, Excel, Google Drive, Gmail, GitHub, ERP systems and internal company APIs.

Would you build a completely separate AI integration for every application?

This is the problem that MCP helps solve. Agent skills address a related problem: teaching agents how to perform specialized tasks consistently without repeatedly supplying lengthy instructions.

# Part A: Model Context Protocol (MCP)

## 10.1 What is MCP?

MCP stands for **Model Context Protocol**.

It is an open protocol that standardizes how AI applications connect to external tools, data sources and reusable prompts.

### Layman's explanation

Think about a USB-C port.

Previously, electronic devices required different cables and connectors. A common connection standard makes it easier for compatible devices to communicate.

Similarly, AI applications need a standardized way to connect to databases, file systems, APIs and other services.

MCP provides that common interface.

### Without MCP

```text
AI Application
      │
      ├── Custom PostgreSQL Integration
      ├── Custom Gmail Integration
      ├── Custom Google Drive Integration
      ├── Custom GitHub Integration
      ├── Custom Slack Integration
      └── Custom ERP Integration
```

Each integration may require different discovery, authentication and execution logic.

### With MCP

```text
AI Application
      ↓
MCP Clients
      │
      ├── PostgreSQL MCP Server
      ├── Gmail MCP Server
      ├── Google Drive MCP Server
      ├── GitHub MCP Server
      ├── Slack MCP Server
      └── ERP MCP Server
```

The application can communicate with compatible servers using standardized protocol mechanisms.

The underlying integrations still need to be implemented. MCP standardizes how they are exposed to AI applications rather than eliminating their implementation.

---

## 10.2 Why was MCP introduced?

Consider five AI applications and five business systems.

Without a common standard, each AI application might require its own integration with every business system.

\[
5 \times 5 = 25\text{ integrations}
\]

With a common protocol, each application implements protocol support, and each business system exposes its capabilities through a compatible server.

This is conceptually an **M × N integration problem**.

| Problem | How MCP helps |
|---|---|
| Different integration interfaces | Standardized communication |
| Hardcoded tool definitions | Dynamic tool discovery |
| Repeated integration development | Reusable MCP servers |
| Different data formats | Defined protocol messages |
| Limited interoperability | Compatible clients and servers |
| Complex tool management | Standard capability discovery |

MCP does not automatically solve business authorization, data quality, deployment or integration-specific complexity.

---

## 10.3 What MCP is NOT

This is important for interviews.

| Technology | Is MCP this technology? |
|---|---|
| Large Language Model | No |
| AI agent | No |
| Vector database | No |
| RAG framework | No |
| Agent orchestration framework | No |
| REST API replacement | No |
| Communication protocol | Yes |
| Standardized integration interface | Yes |

MCP can be used with AI agents, RAG applications, coding assistants and business automation workflows, but it is not any of those systems by itself.

---

# Part B: MCP Architecture

## 10.4 MCP Host, Client and Server

These are the three fundamental components of MCP architecture.

```text
                MCP Host
        (AI Desktop Application)
                     │
         ┌───────────┼───────────┐
         ↓           ↓           ↓
     MCP Client  MCP Client  MCP Client
         ↓           ↓           ↓
     MCP Server  MCP Server  MCP Server
         ↓           ↓           ↓
     PostgreSQL     Gmail      Filesystem
```

### 1. MCP Host

The host is the AI application that manages interactions between the model, user and connected MCP servers.

Examples include AI coding assistants, desktop AI applications and custom enterprise agents.

Host responsibilities include managing MCP clients, constructing model context, coordinating tool execution, enforcing security policies and obtaining user approval when necessary.

**OfflineLM could act as an MCP Host.**

### 2. MCP Client

The MCP Client is the protocol component within the host that communicates with an MCP server.

It handles capabilities, requests, responses, tool discovery and execution requests.

### 3. MCP Server

The MCP Server exposes tools, resources, prompts and other supported capabilities.

For example, a PostgreSQL MCP server might expose:

```text
list_tables()
describe_table()
get_monthly_sales()
get_expenses()
get_customer_metrics()
```

The MCP architecture separates application responsibilities from external capabilities through host-managed clients and servers. [GitHub](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/docs/2026-07-28/learn/architecture.mdx?utm_source=chatgpt.com)

### Interview comparison

| Component | Responsibility | Example |
|---|---|---|
| Host | Manages complete AI application | OfflineLM |
| Client | Communicates with MCP server | Python MCP Client |
| Server | Exposes capabilities | PostgreSQL MCP Server |
| External system | Performs underlying operation | PostgreSQL database |
| LLM | Guides tool selection and interpretation | Claude or local Llama model |

---

## 10.5 How does MCP work internally?

Suppose a user asks:

> What was our company's revenue in November?

```text
User
  ↓
AI Application / MCP Host
  ↓
LLM determines required tool
  ↓
MCP Client
  ↓
MCP Server
  ↓
PostgreSQL Query
  ↓
Verified Revenue Data
  ↓
MCP Server
  ↓
MCP Client
  ↓
LLM
  ↓
Final Answer
```

The LLM does not communicate directly with the database.

The host coordinates the interaction and the MCP server executes the underlying authorized operation.

---

# Part C: MCP Capabilities

## 10.6 Tools, Resources and Prompts

MCP servers can expose three principal categories of capabilities.

| Capability | Purpose | Example |
|---|---|---|
| Tools | Execute operations | Calculate profit |
| Resources | Provide accessible contextual information | Database schema |
| Prompts | Provide reusable interaction templates | Monthly report template |

These capabilities are defined independently in the protocol. [GitHub](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/docs/2026-07-28/learn/architecture.mdx?utm_source=chatgpt.com)

---

## 10.7 MCP Tools

Tools allow applications to execute operations exposed by an MCP server.

### Examples

```text
get_monthly_revenue()
search_documents()
calculate_profit()
generate_excel_report()
create_support_ticket()
send_email()
```

### Tool definition

```json
{
  "name": "get_monthly_revenue",
  "description": "Retrieve company revenue for a specified month.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "month": {
        "type": "string",
        "description": "Reporting month in YYYY-MM format"
      }
    },
    "required": ["month"]
  }
}
```

The AI application can discover this definition and make it available to its model.

### Tool result

```json
{
  "month": "2026-11",
  "revenue": 5000000,
  "currency": "INR"
}
```

Tools may perform read-only operations or operations with external side effects.

MCP itself does not make every operation safe. Your application must still enforce access restrictions and approvals.

---

## 10.8 MCP Resources

Resources expose information that an AI application can read and use as context.

Think of resources as accessible data rather than executable business actions.

### Examples

```text
company://policies/leave

company://reporting/business-metrics

database://schema/sales

file:///reports/november.pdf
```

A resource is typically identified using a URI.

### Example resource

```json
{
  "uri": "company://reporting/business-metrics",
  "name": "Business Metric Definitions",
  "mimeType": "application/json"
}
```

Resource content:

```json
{
  "profit": "revenue - expenses",
  "profit_margin": "profit / revenue * 100",
  "financial_year_start": "April"
}
```

The AI application can read this resource and provide relevant business definitions to the model.

### Static vs dynamic resources

| Resource type | Example |
|---|---|
| Static resource | Company reporting policy |
| Dynamic resource | Current inventory snapshot |
| Resource template | `sales://reports/{month}` |

A resource template allows clients to access information based on variable parameters.

---

## 10.9 MCP Prompts

MCP prompts expose reusable interaction templates.

Suppose your organization repeatedly generates monthly management reports.

Instead of defining the prompt separately in every application, an MCP server can expose a reusable prompt.

```text
You are a business analyst.

Analyze the supplied monthly business metrics.

Generate:
1. Executive summary
2. Revenue analysis
3. Profitability analysis
4. Business risks
5. Recommendations

Do not invent unsupported information.
```

The application retrieves the prompt when required.

### Example prompt arguments

```json
{
  "name": "monthly_report",
  "arguments": [
    {
      "name": "month",
      "required": true
    },
    {
      "name": "department",
      "required": true
    }
  ]
}
```

---

## 10.10 Tools vs Resources vs Prompts

This is a frequently discussed MCP interview question.

| Feature | Tools | Resources | Prompts |
|---|---|---|---|
| Main purpose | Execute operations | Provide information | Provide reusable instructions |
| Typical control | Model-guided | Application-managed | User-selected or application-selected |
| Can modify systems | Depending on tool | Generally read-oriented | No inherent modification |
| Input | Structured arguments | Resource URI | Prompt arguments |
| Example | Query sales records | Database schema | Sales analysis template |
| Another example | Generate Excel report | Company reporting policy | Executive summary template |

### Layman's analogy

Imagine an employee working in an office.

- **Tool:** A calculator used to calculate profit.
- **Resource:** A financial spreadsheet containing company figures.
- **Prompt:** A reporting template explaining how to prepare the management report.

The agent can combine all three.

---

# Part D: MCP Protocol Internals

## 10.11 What is JSON-RPC?

JSON-RPC is a lightweight remote procedure call protocol that represents requests and responses using JSON.

MCP uses JSON-RPC 2.0 messages for protocol communication.

### What is RPC?

RPC stands for **Remote Procedure Call**.

Normally, you call a Python function locally:

```python
get_sales(month="2026-11")
```

With RPC, you request execution of a method in another process or service.

```text
Application
     ↓
Remote Method Request
     ↓
Remote Service Executes Method
     ↓
Returns Result
```

---

## 10.12 JSON-RPC request structure

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/list",
  "params": {}
}
```

| Field | Meaning |
|---|---|
| `jsonrpc` | JSON-RPC version |
| `id` | Request identifier |
| `method` | Requested operation |
| `params` | Operation parameters |

The following protocol messages are simplified illustrations. Actual MCP requests must include metadata and other fields required by the negotiated or selected protocol version.

### Example response

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "result": {
    "tools": [
      {
        "name": "get_monthly_revenue",
        "description": "Retrieve monthly revenue"
      }
    ]
  }
}
```

The matching request ID allows the client to associate a response with its original request.

---

## 10.13 MCP Tool Execution Request

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "method": "tools/call",
  "params": {
    "name": "get_monthly_revenue",
    "arguments": {
      "month": "2026-11"
    }
  }
}
```

Illustrative response:

```json
{
  "jsonrpc": "2.0",
  "id": 2,
  "result": {
    "content": [
      {
        "type": "text",
        "text": "November revenue was INR 5000000."
      }
    ]
  }
}
```

MCP can also expose structured results and other supported content types.

---

## 10.14 Request vs Response vs Notification

| Message type | Purpose |
|---|---|
| Request | Ask a server or client to perform an operation |
| Response | Return the result or error |
| Notification | Send an event without requiring a JSON-RPC response |

Notifications can be useful when supported capabilities or resources change.

For example, a server may notify interested clients that its tool list has changed.

---

## 10.15 MCP communication methods

| Method | Purpose |
|---|---|
| `tools/list` | Discover available tools |
| `tools/call` | Execute a tool |
| `resources/list` | Discover resources |
| `resources/read` | Read a resource |
| `resources/templates/list` | Discover resource templates |
| `prompts/list` | Discover available prompts |
| `prompts/get` | Retrieve a prompt |
| `ping` | Check responsiveness |

These methods enable a client to interact with different compatible MCP servers using consistent interfaces.

---

# Part E: MCP Lifecycle and Protocol Versions

## 10.16 MCP connection and discovery lifecycle

A common lifecycle you will encounter in existing MCP implementations is:

```text
Connect Client to Server
           ↓
Initialize / Establish Protocol Compatibility
           ↓
Exchange Capabilities
           ↓
Discover Tools and Resources
           ↓
Execute Requested Operations
           ↓
Handle Results and Notifications
           ↓
Close Connection
```

### Important version-specific distinction

Older MCP specifications use an explicit initialization handshake and session-oriented communication.

The July 28, 2026 specification introduces a per-request metadata model and removes protocol-level sessions from Streamable HTTP. Therefore, initialization and session behavior depend on the MCP version your client and server implement. [GitHub](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/basic/index.mdx?utm_source=chatgpt.com)

For your interview, understand both the architectural purpose of capability discovery and the fact that protocol details evolve.

---

## 10.17 MCP tool discovery

Suppose your AI application connects to an MCP server without previously knowing its tools.

```text
Connect to MCP Server
          ↓
Request Tool List
          ↓
Receive Tool Definitions
          ↓
Filter Authorized Tools
          ↓
Convert to Model Tool Definitions
          ↓
LLM Selects Appropriate Tool
          ↓
Execute Through MCP Client
```

This is an important advantage over manually hardcoding every available function.

The application still needs to decide which discovered tools should be exposed to the model.

---

# Part F: MCP Transport Mechanisms

## 10.18 What is a transport?

A transport determines how protocol messages physically move between the MCP client and server.

MCP commonly supports:

| Transport | Typical use |
|---|---|
| stdio | Local process communication |
| Streamable HTTP | Network-accessible MCP services |
| HTTP+SSE | Legacy MCP implementations |

### Protocol vs Transport

| Protocol | Transport |
|---|---|
| Defines communication rules | Carries messages |
| JSON-RPC and MCP methods | stdio or HTTP |
| Specifies request structure | Determines message delivery |

---

## 10.19 stdio transport

stdio stands for **standard input and standard output**.

In this architecture, an application launches an MCP server as a local child process.

```text
AI Desktop Application
          ↓
Launch Python MCP Server
          ↓
stdin  ──→ MCP Server
stdout ←── MCP Server
```

### Typical command

```bash
python server.py
```

### Advantages

| Advantage | Explanation |
|---|---|
| Local execution | No external server required |
| Simple setup | Host launches the process |
| Suitable for desktop applications | Runs alongside the AI application |
| Offline support | Can communicate without internet |

### Limitations

Local processes require lifecycle management, filesystem restrictions and appropriate operating-system permissions.

For stdio servers, diagnostic logs should generally be written to stderr rather than contaminating protocol messages on stdout.

### OfflineLM use case

```text
OfflineLM Desktop
       │
       ├── Local LLM Runtime
       ├── Filesystem MCP Server
       ├── SQLite MCP Server
       ├── Local Document Search MCP Server
       └── Python Analytics MCP Server
```

This could allow your local LLM application to interact with local documents and business data without sending the information to a cloud model.

---

## 10.20 Streamable HTTP

Streamable HTTP enables network-based MCP communication through HTTP, with optional SSE-based streaming behavior.

```text
AI Application
       ↓
HTTP Request
       ↓
Remote MCP Server
       ↓
Execute Operation
       ↓
HTTP / Streaming Response
```

Example endpoint:

```text
https://company.example.com/mcp
```

### Use cases

- Enterprise MCP servers.
- Centralized business APIs.
- Cloud-based agents.
- Multiple clients connecting to the same service.
- Remote database integrations.
- Organization-wide AI platforms.

The current protocol specification defines Streamable HTTP requirements, including request metadata, HTTP communication and security considerations. [GitHub](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/docs/specification/2026-07-28/basic/transports/streamable-http.mdx?utm_source=chatgpt.com)

### stdio vs Streamable HTTP

| Feature | stdio | Streamable HTTP |
|---|---|---|
| Execution | Local child process | Network-accessible service |
| Communication | Standard input/output | HTTP |
| Internet required | No | Depends on server location |
| Authentication | OS and application mechanisms | HTTP authorization mechanisms |
| Multi-user deployment | Less convenient | Well suited |
| Desktop applications | Excellent use case | Supported |
| Enterprise integrations | Possible | Strong use case |

---

# Part G: Advanced MCP Capabilities

MCP is not limited to server-side tools.

Depending on protocol version and negotiated capabilities, clients may expose functionality that servers can request.

## 10.21 Sampling

Sampling allows a server to request model inference through the client or host.

### Example

Suppose an MCP server retrieves a large document and needs an LLM-generated summary.

```text
MCP Server
      ↓
Request Model Sampling
      ↓
MCP Client / Host
      ↓
Authorized LLM Request
      ↓
Return Generated Result
      ↓
MCP Server Continues Processing
```

This can allow servers to use a host-managed model rather than maintaining their own separate LLM integration.

The host should retain control over model use, permissions and user review where required.

---

## 10.22 Elicitation

Elicitation allows a server to request additional information from the client or user through supported mechanisms.

Example:

```text
User requests a management report
             ↓
MCP Server requires reporting department
             ↓
Server requests missing information
             ↓
Host obtains user input
             ↓
Server continues execution
```

This is useful for workflows requiring missing business parameters, configuration or controlled user interaction.

---

## 10.23 Roots

Roots describe filesystem locations or other supported boundaries that a client makes available to a server.

Example:

```text
Allowed project directory:

/home/user/business_reports/
```

A filesystem MCP server may use this information to determine which files are relevant to the current task.

However, roots should not be treated as a replacement for operating-system permissions or actual filesystem access controls.

### Advanced capability summary

| Capability | Purpose |
|---|---|
| Sampling | Request model inference through the host |
| Elicitation | Request additional information |
| Roots | Communicate relevant filesystem boundaries |
| Notifications | Communicate supported changes or events |
| Logging | Communicate diagnostic information |
| Streaming | Deliver incremental information |

Not all clients and servers support every capability.

---

# Part H: Build Your First MCP Server Using Python

## 10.24 Python MCP SDK

The official Python SDK provides abstractions for developing MCP servers and clients.

**Version note:** The examples below intentionally use the official Python SDK v1 interface because the `FastMCP` API appears in many existing projects and interview tutorials. The newer SDK v2 uses `MCPServer` as its principal server class. [MCP Python SDK](https://py.sdk.modelcontextprotocol.io/v1/?utm_source=chatgpt.com)

### Installation

```bash
python -m venv .venv

source .venv/bin/activate

pip install "mcp[cli]>=1,<2"
```

## Step 1: Create `server.py`

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Business Analytics")


@mcp.tool()
def calculate_profit(
    revenue: float,
    expenses: float
) -> float:
    """Calculate profit from revenue and expenses."""

    return revenue - expenses


@mcp.tool()
def calculate_profit_margin(
    revenue: float,
    expenses: float
) -> float:
    """Calculate profit margin as a percentage."""

    if revenue == 0:
        raise ValueError(
            "Revenue cannot be zero"
        )

    profit = revenue - expenses

    return round(
        profit / revenue * 100,
        2
    )


if __name__ == "__main__":

    mcp.run(transport="stdio")
```

### What happened?

The `@mcp.tool()` decorator registers your Python function as an MCP tool.

The SDK uses the function signature, annotations and documentation to expose its interface.

---

## 10.25 Add business resources

```python
import json


@mcp.resource("company://business-metrics")
def business_metrics() -> str:
    """Return approved business metric definitions."""

    return json.dumps({
        "profit": "revenue - expenses",

        "profit_margin": (
            "profit / revenue * 100"
        ),

        "financial_year_start": "April",

        "currency": "INR"
    })
```

The MCP server now exposes a resource containing business definitions.

---

## 10.26 Add reusable prompts

```python
@mcp.prompt()
def monthly_report(month: str) -> str:
    """Generate a monthly reporting prompt."""

    return f"""
    You are a senior business analyst.

    Generate a management report for {month}.

    Include:

    1. Revenue analysis
    2. Expense analysis
    3. Profitability
    4. Business risks
    5. Recommendations

    Use verified business information only.
    """
```

Your MCP server now exposes tools, a resource and a prompt.

```text
Business Analytics MCP Server
       │
       ├── calculate_profit
       ├── calculate_profit_margin
       ├── company://business-metrics
       └── monthly_report
```

---

## 10.27 Build an MCP Client

Create `client.py`.

```python
import asyncio
import sys

from mcp import (
    ClientSession,
    StdioServerParameters
)

from mcp.client.stdio import stdio_client


async def main():

    server_params = StdioServerParameters(

        command=sys.executable,

        args=["server.py"]
    )

    async with stdio_client(
        server_params
    ) as (read, write):

        async with ClientSession(
            read, write
        ) as session:

            await session.initialize()

            tools = await session.list_tools()

            for tool in tools.tools:

                print(
                    tool.name,
                    tool.description
                )

            result = await session.call_tool(

                "calculate_profit",

                arguments={
                    "revenue": 5000000,
                    "expenses": 3500000
                }
            )

            print(result)


if __name__ == "__main__":

    asyncio.run(main())
```

### Run the client

```bash
python client.py
```

Expected logical result:

```text
calculate_profit
calculate_profit_margin

Profit: 1500000
```

The SDK may display the result inside its protocol response object rather than as this exact text.

### Important distinction

This implementation does not require an LLM.

It directly demonstrates communication between an MCP client and server.

An AI application can subsequently connect the discovered tools to an LLM's function-calling mechanism.

The code examples are educational SDK v1 implementations and have not been executed against a live MCP server here.

---

# Part I: Integrate PostgreSQL with MCP

This is particularly relevant to your existing Python and PostgreSQL experience.

## 10.28 Example business database

```sql
CREATE TABLE sales (

    id BIGINT GENERATED ALWAYS AS IDENTITY
        PRIMARY KEY,

    sale_date DATE NOT NULL,

    region VARCHAR(50),

    revenue NUMERIC(15, 2) NOT NULL

);
```

Example records:

| Date | Region | Revenue |
|---|---|---:|
| 2026-11-01 | West | ₹50,000 |
| 2026-11-01 | South | ₹40,000 |
| 2026-11-02 | West | ₹60,000 |

---

## 10.29 Create a PostgreSQL MCP Server

Install dependencies:

```bash
pip install "mcp[cli]>=1,<2" "psycopg[binary]"
```

### Implementation

```python
import os

from datetime import date

import psycopg

from mcp.server.fastmcp import FastMCP


mcp = FastMCP("PostgreSQL Business Analytics")

DATABASE_URL = os.environ["DATABASE_URL"]


@mcp.tool()
def get_revenue(

    start_date: str,

    end_date: str

) -> dict:

    """
    Retrieve total revenue in INR for an inclusive
    start date and exclusive end date.
    """

    start = date.fromisoformat(start_date)

    end = date.fromisoformat(end_date)

    if start >= end:

        raise ValueError(
            "End date must be after start date"
        )

    query = """
        SELECT COALESCE(SUM(revenue), 0)
        FROM sales
        WHERE sale_date >= %s
          AND sale_date < %s
    """

    with psycopg.connect(
        DATABASE_URL
    ) as conn:

        with conn.cursor() as cursor:

            cursor.execute(
                query,
                (start, end)
            )

            total = cursor.fetchone()[0]

    return {
        "start_date": start_date,
        "end_date": end_date,
        "revenue": str(total),
        "currency": "INR"
    }


if __name__ == "__main__":

    mcp.run(transport="stdio")
```

### Why return revenue as a string?

PostgreSQL `NUMERIC` values are typically represented using Python `Decimal`.

Converting the value into a string preserves its decimal representation without introducing floating-point rounding errors during JSON serialization.

For financial calculations, use `Decimal` or an appropriate integer representation rather than floating-point numbers where exact precision matters.

### Production improvements

The example requires additional safeguards such as read-only database credentials, authenticated tenant scope, connection pooling, query timeouts, access auditing and maximum reporting-period limits.

---

## 10.30 Expose business tools instead of unrestricted SQL

Avoid exposing a tool like:

```python
@mcp.tool()
def execute_sql(query: str):
    ...
```

unless you have implemented comprehensive restrictions and a controlled query execution environment.

Prefer specialized tools:

```text
get_monthly_revenue()

get_regional_sales()

get_product_performance()

get_operating_expenses()

get_profit_margin()

get_employee_productivity()
```

These tools provide better business semantics, validation and access control.

---

# Part J: MCP and LLM Integration

## 10.31 How does an LLM use MCP tools?

An LLM typically uses its provider-specific function-calling mechanism.

MCP standardizes how your application discovers and executes the external capability.

```text
User Question
      ↓
MCP Client discovers available tools
      ↓
Host converts MCP schemas into model tool schemas
      ↓
LLM selects tool and generates arguments
      ↓
Host validates authorization and arguments
      ↓
MCP Client executes tools/call
      ↓
MCP Server executes underlying operation
      ↓
Result returned to model
      ↓
Final response
```

### Pseudocode

```python
async def run_mcp_agent(question):

    available_tools = await mcp_client.list_tools()

    model_tools = convert_to_model_tools(
        available_tools
    )

    response = await llm_call(
        question,
        tools=model_tools
    )

    if response.has_tool_call:

        tool_call = response.tool_call

        validate_tool_call(tool_call)

        result = await mcp_client.call_tool(
            tool_call.name,
            tool_call.arguments
        )

        return await llm_call(
            question,
            tool_result=result
        )

    return response.text
```

This is conceptual pseudocode, not a complete implementation.

---

## 10.32 MCP vs Function Calling

| Feature | Function Calling | MCP |
|---|---|---|
| Purpose | Model requests a function invocation | Standardize integration with external capabilities |
| Scope | Model interaction | Client-server communication |
| Tool definitions | Usually model-provider format | MCP tool schema |
| Discovery | Application-defined | Standardized protocol operations |
| Execution | Application or provider runtime | MCP server through client |
| Model independence | Provider-specific interface | Protocol intended for interoperability |

### Interview answer

> Function calling is how an LLM communicates its intention to execute a tool. MCP is how the AI application discovers and communicates with external tools through a standardized interface. They complement each other.

---

## 10.33 MCP vs REST API

| MCP | REST API |
|---|---|
| Designed for AI-oriented capability integration | General application integration |
| Standard tool discovery | Usually defined through API documentation |
| Supports tools, prompts and resources | Exposes endpoints and operations |
| Uses protocol-defined methods | Commonly uses HTTP methods and routes |
| Can wrap existing REST APIs | Provides underlying business capabilities |

### Example architecture

```text
AI Agent
    ↓
MCP Client
    ↓
MCP Server
    ↓
Existing Django REST API
    ↓
PostgreSQL
```

You do not need to rewrite your existing Django or FastAPI services to introduce MCP.

You can create an MCP adapter exposing selected capabilities from the existing application.

---

# Part K: MCP Security

## 10.34 Authentication vs Authorization

| Authentication | Authorization |
|---|---|
| Determines who is making the request | Determines what they are allowed to do |
| Example: Validate access token | Example: Restrict access to financial data |
| Establishes identity | Establishes permissions |

For enterprise MCP applications, both are necessary.

```text
MCP Client Request
        ↓
Authentication
        ↓
Resolve User and Organization
        ↓
Authorization
        ↓
Validate Tool Arguments
        ↓
Execute Permitted Operation
```

---

## 10.35 Common MCP security risks

| Risk | Example | Protection |
|---|---|---|
| Malicious MCP server | Exposes misleading tool descriptions | Trusted server registration |
| Prompt injection | Tool result contains hostile instructions | Treat tool results as untrusted data |
| Excessive permissions | Filesystem server can access unrelated directories | Least privilege |
| Credential leakage | Secrets passed into model context | Secret management |
| Unauthorized database access | User retrieves another organization's records | Tenant isolation |
| Dangerous operations | Delete records or send confidential emails | Approval policies |
| Tool name collision | Multiple servers expose the same tool name | Namespacing |
| Excessive execution | Tool repeatedly performs expensive operations | Rate limits and budgets |
| Insecure remote service | Unauthenticated MCP endpoint | Secure transport and authorization |

### Example tool namespacing

```text
finance.get_revenue

sales.get_revenue

operations.get_revenue
```

These are illustrative host-level names that distinguish tools from separate servers.

### Important security principle

**Discovering a tool does not authorize executing it.**

The backend must independently determine whether the current user can perform the requested operation.

---

# Part L: Agent Skills

## 10.36 What is an Agent Skill?

An agent skill is a reusable package of specialized instructions, procedures and supporting resources that helps an AI agent perform a particular category of tasks.

Think of a skill as a standard operating procedure for an AI agent.

### Layman's example

Suppose you hire an employee.

You can provide:

| Component | Employee equivalent |
|---|---|
| LLM | Employee's general knowledge |
| Tool | Calculator or Excel application |
| Skill | Instructions for preparing a financial report |
| Memory | Previous reporting experiences |
| MCP | Standardized access to company systems |
| Agent | Employee performing the task |

A skill teaches the agent **how to use its available capabilities effectively for a particular objective**.

---

## 10.37 Why do we need skills?

Suppose an AI assistant supports:

- Invoice processing.
- Contract review.
- Excel report generation.
- Python code optimization.
- Data analysis.
- Customer support.
- MIS reporting.

An inefficient approach places instructions for all these tasks inside one massive system prompt.

```text
System Prompt
    ├── Invoice processing instructions
    ├── Contract review instructions
    ├── Python coding instructions
    ├── Excel reporting instructions
    ├── Customer support instructions
    └── MIS reporting instructions
```

Even when the user requests only a sales report, the model receives every instruction.

A skill-based architecture separates these procedures.

```text
Agent
  ↓
Skill Discovery
  ↓
Identify Relevant Skill
  ↓
Load Skill Instructions
  ↓
Load Supporting Resources if Required
  ↓
Execute Task
```

This improves modularity, maintainability and context efficiency.

---

# Part M: Agent Skills Directory Structure

## 10.38 What is `SKILL.md`?

The Agent Skills specification defines a portable directory-based format for packaging specialized agent instructions.

A skill directory contains a `SKILL.md` file and can include supporting scripts, references and assets.

```text
monthly-mis-report/
│
├── SKILL.md
│
├── scripts/
│   ├── calculate_metrics.py
│   └── generate_excel.py
│
├── references/
│   ├── metric-definitions.md
│   └── reporting-policy.md
│
└── assets/
    └── report-template.xlsx
```

The core instructions reside in `SKILL.md`. Additional files can be accessed when the task requires them. [GitHub](https://github.com/agentskills/agentskills/blob/main/docs/client-implementation/adding-skills-support.mdx?utm_source=chatgpt.com)

---

## 10.39 Example `SKILL.md`

The following would be a useful skill for your business automation project.

```markdown
---
name: monthly-mis-report
description: Generate verified monthly business
  performance reports from sales, finance and
  operational data. Use when the user requests
  MIS reports, management reports or KPI analysis.
---

# Monthly MIS Reporting

## Objective

Generate an accurate business performance report
using authorized company data.

## Required Inputs

- Reporting period
- Sales data
- Expense data
- Business targets

## Workflow

1. Identify the reporting period.
2. Retrieve authorized business data.
3. Validate required fields.
4. Calculate KPIs using Python or SQL.
5. Compare current and previous periods.
6. Identify significant performance deviations.
7. Generate management insights.
8. Validate every numerical claim.
9. Prepare the requested report format.

## Rules

- Never invent business information.
- Never use an LLM as the sole calculation engine.
- Clearly identify unavailable information.
- Distinguish facts from hypotheses.
- Obtain approval before external distribution.

## Supporting Resources

- See references/metric-definitions.md
  for approved KPI formulas.

- Use scripts/calculate_metrics.py
  for deterministic calculations.

- Use assets/report-template.xlsx
  for Excel report generation.
```

### What does this skill provide?

| Section | Purpose |
|---|---|
| YAML frontmatter | Skill metadata |
| Description | When the skill should be activated |
| Objective | Required outcome |
| Inputs | Required information |
| Workflow | Execution procedure |
| Rules | Business constraints |
| References | Additional domain knowledge |
| Scripts | Executable deterministic logic |
| Assets | Templates and supporting files |

---

# Part N: Progressive Disclosure

## 10.40 What is progressive disclosure?

Progressive disclosure means loading skill information only when it becomes relevant to the current task.

Instead of providing every skill's complete instructions at startup, the agent first receives lightweight metadata.

### Three stages

```text
Stage 1: Discovery
    Load skill name and description

Stage 2: Activation
    Load complete SKILL.md instructions

Stage 3: Execution
    Load specific scripts, references and assets
    only when required
```

This staged loading is a central design principle of the Agent Skills format. [Agent Skills](https://agentskills.me/specification?utm_source=chatgpt.com)

---

## 10.41 Example of progressive disclosure

Suppose an AI application has 100 skills.

Each complete skill contains approximately 2,000 tokens.

Loading every skill:

\[
100 \times 2000=200,000\text{ tokens}
\]

Instead, suppose each skill description averages 50 tokens.

Initial discovery:

\[
100 \times 50=5,000\text{ tokens}
\]

Activate one relevant skill:

\[
5,000+2,000=7,000\text{ tokens}
\]

Under these hypothetical assumptions, progressive disclosure reduces skill-related context consumption from 200,000 to 7,000 tokens before loading any additional references.

This is particularly valuable for local LLMs with limited context and hardware resources.

---

## 10.42 Progressive disclosure vs RAG

| Progressive disclosure | RAG |
|---|---|
| Dynamically loads task-specific instructions | Dynamically retrieves relevant knowledge |
| Selects relevant skills | Selects relevant information |
| Focuses on procedures | Focuses on evidence |
| Example: How to prepare a report | Example: November sales data |

Both can operate together.

```text
User: Generate November MIS report
                ↓
Load MIS Reporting Skill
                ↓
Retrieve Relevant Business Information
                ↓
Execute Calculation Tools
                ↓
Generate Validated Report
```

---

# Part O: Practical Agent Skills Implementation

## 10.43 Build a skill discovery system using Python

Install:

```bash
pip install pyyaml
```

### Project structure

```text
agent_app/
│
├── skills/
│   ├── monthly-mis-report/
│   │   └── SKILL.md
│   ├── invoice-extraction/
│   │   └── SKILL.md
│   └── python-optimization/
│       └── SKILL.md
│
└── skill_manager.py
```

### Load skill metadata

```python
from pathlib import Path

import yaml


class SkillManager:

    def __init__(self, skills_dir):

        self.skills_dir = Path(
            skills_dir
        ).resolve()

        self.skills = {}

    def discover_skills(self):

        for path in self.skills_dir.glob(
            "*/SKILL.md"
        ):

            content = path.read_text(
                encoding="utf-8"
            )

            if not content.startswith("---\n"):
                continue

            parts = content.split(
                "---",
                maxsplit=2
            )

            if len(parts) != 3:
                continue

            metadata = yaml.safe_load(
                parts[1]
            )

            if not isinstance(metadata, dict):
                continue

            name = metadata.get("name")

            description = metadata.get(
                "description"
            )

            if not name or not description:
                continue

            if name != path.parent.name:
                continue

            self.skills[name] = {
                "description": description,
                "path": path.resolve()
            }

        return self.list_skills()

    def list_skills(self):

        return [
            {
                "name": name,
                "description": skill[
                    "description"
                ]
            }

            for name, skill
            in self.skills.items()
        ]

    def load_skill(self, name):

        if name not in self.skills:

            raise ValueError(
                "Unknown skill"
            )

        path = self.skills[name]["path"]

        if not path.is_relative_to(
            self.skills_dir
        ):

            raise PermissionError(
                "Invalid skill path"
            )

        return path.read_text(
            encoding="utf-8"
        )
```

### Discover skills

```python
manager = SkillManager("skills")

available_skills = manager.discover_skills()

print(available_skills)
```

Expected output:

```json
[
  {
    "name": "monthly-mis-report",
    "description": "Generate verified management reports."
  },
  {
    "name": "invoice-extraction",
    "description": "Extract structured invoice information."
  },
  {
    "name": "python-optimization",
    "description": "Improve Python performance."
  }
]
```

### Load a particular skill

```python
instructions = manager.load_skill(
    "monthly-mis-report"
)

print(instructions)
```

This demonstrates a basic metadata-first skill loader.

Production implementations should additionally validate skill metadata against the relevant specification, control file access and restrict executable scripts.

---

## 10.44 Dynamic skill selection

The model can select an appropriate skill using structured output.

```python
from pydantic import BaseModel


class SkillSelection(BaseModel):

    selected_skills: list[str]
```

Example prompt:

```text
Select the skills relevant to the user's objective.

Available skills:

- monthly-mis-report:
  Generate business management reports.

- invoice-extraction:
  Extract structured invoice information.

- python-optimization:
  Improve Python performance.

User request:

Generate November's sales and profitability report.

Return the relevant skill names.
```

Expected response:

```json
{
  "selected_skills": [
    "monthly-mis-report"
  ]
}
```

The backend validates the selected names and loads their instructions.

### Skill activation flow

```text
User Request
      ↓
Skill Catalog
      ↓
Skill Selection
      ↓
Validate Selected Skills
      ↓
Load SKILL.md
      ↓
Select Required Tools
      ↓
Execute Task
```

---

# Part P: Skills vs Tools vs MCP vs Agents

## 10.45 Complete comparison

This is one of the most important distinctions to understand.

| Concept | Responsibility | Example |
|---|---|---|
| LLM | Understands and generates information | Claude |
| Agent | Determines how to achieve an objective | Business analyst agent |
| Tool | Performs a specific operation | Calculate profit |
| Skill | Provides task-specific procedures | Monthly reporting instructions |
| MCP | Standardizes access to external capabilities | PostgreSQL MCP server |
| A2A | Enables collaboration between independent agents | Delegate financial investigation |
| RAG | Retrieves relevant knowledge | Retrieve company policies |
| Memory | Retains reusable information | Preferred report format |
| Workflow | Coordinates execution stages | Daily report generation |
| Harness | Provides runtime infrastructure | Agent executor and state manager |

### Business reporting example

User asks:

> Generate a monthly financial report.

```text
Agent
  ↓
Activates Monthly Reporting Skill
  ↓
Uses MCP to discover database tools
  ↓
Retrieves data using get_revenue()
  ↓
Calculates KPIs using Python tools
  ↓
Uses RAG to retrieve reporting policies
  ↓
Uses memory to identify preferred format
  ↓
Generates Excel report
  ↓
Requests approval if required
```

Every component has a distinct responsibility.

---

## 10.46 Skill vs System Prompt

| Skill | System Prompt |
|---|---|
| Task-specific instructions | General application behavior |
| Loaded when relevant | Commonly supplied throughout execution |
| Can include scripts and resources | Primarily instructions |
| Modular and reusable | Application-level configuration |
| Example: Invoice extraction | Example: Protect confidential information |

Skills should not override application-level security requirements.

---

## 10.47 Skill vs Tool

Suppose you want to optimize Python code.

### Tool

```python
run_python_benchmark()
```

This executes a particular operation.

### Skill

```text
Python Optimization Skill:

1. Analyze time complexity.
2. Analyze space complexity.
3. Identify expensive operations.
4. Improve algorithm selection.
5. Remove unnecessary allocations.
6. Benchmark the implementation.
7. Verify correctness.
8. Explain performance trade-offs.
```

The skill provides the procedure. The tool provides an executable capability.

This directly relates to the reusable Python optimization skill you previously considered developing. 

---

# Part Q: Build a Python Optimization Skill

## 10.48 Example skill

```markdown
---
name: python-optimization
description: Analyze and optimize Python code for
  execution time, memory consumption, scalability
  and maintainability while preserving correctness.
---

# Python Performance Optimization

## Objective

Produce efficient and maintainable Python code.

## Required Workflow

1. Understand functional requirements.
2. Identify current time and space complexity.
3. Identify CPU, memory and I/O bottlenecks.
4. Select an appropriate optimization strategy.
5. Preserve existing behavior.
6. Implement optimized code.
7. Compare outputs against the original.
8. Benchmark both implementations.
9. Explain trade-offs.

## Optimization Priorities

- Improve algorithmic complexity before
  micro-optimizations.

- Use generators for large sequential workloads
  when appropriate.

- Use asynchronous I/O for network-bound tasks.

- Use multiprocessing for suitable CPU-bound tasks.

- Avoid unnecessary database queries.

- Use bulk operations when supported.

- Avoid excessive memory allocation.

## Validation

- Test normal inputs.
- Test edge cases.
- Verify equivalent results.
- Measure execution time.
- Measure memory consumption.

## Constraints

- Do not sacrifice correctness for speed.
- Do not introduce unnecessary dependencies.
- Do not claim performance improvements
  without supporting measurements.
```

This skill could be reused by an AI coding assistant whenever a developer requests Python performance improvements.

---

# Part R: MCP and Skills for OfflineLM

## 10.49 How to implement MCP in your OfflineLM project

Your desktop application could evolve beyond a local chatbot into a local AI agent platform.

### Suggested architecture

```text
                    OfflineLM Desktop
                            ↓
                       Agent Runtime
                            ↓
                  Local LLM Inference
                            ↓
                     Context Manager
                            ↓
              ┌─────────────┴─────────────┐
              ↓                           ↓
         Skill Manager                MCP Manager
              ↓                           ↓
     Local Skill Directories       MCP Client Registry
              ↓                           ↓
       Relevant Instructions      Connected MCP Servers
                                          │
                          ┌───────────────┼───────────────┐
                          ↓               ↓               ↓
                      Filesystem        SQLite         Python Tools
```

### Features you could implement

| Feature | Description |
|---|---|
| MCP server registry | Add and configure MCP servers |
| Local MCP servers | Run local processes using stdio |
| Remote MCP servers | Connect through supported HTTP transport |
| Tool discovery | Automatically discover server capabilities |
| Tool permissions | Allow or restrict individual operations |
| Skill management | Install and manage local skills |
| Skill discovery | Read skill metadata |
| Dynamic activation | Load relevant instructions |
| Agent mode | Execute multi-step tasks using tools |
| Approval interface | Approve sensitive actions |
| Execution logs | Inspect tools used by the agent |
| Context budgeting | Manage tool and skill token consumption |
| Offline mode | Restrict execution to local capabilities |
| Hardware monitoring | Manage local inference requirements |

### Example MCP server configuration

```json
{
  "mcpServers": {
    "business-analytics": {
      "command": "python",
      "args": [
        "/local/path/business_server.py"
      ]
    }
  }
}
```

This is an illustrative application configuration format, not a mandatory MCP protocol configuration format.

### Why this improves your project

A normal local AI application demonstrates:

```text
Download Model → Load Model → Chat
```

An agent-enabled OfflineLM application could demonstrate:

```text
Local Model
    ↓
Memory
    ↓
RAG
    ↓
Skills
    ↓
MCP
    ↓
Local Tool Execution
    ↓
Business Automation
```

This would be a strong architecture for showcasing your understanding of local LLMs, AI agents, context management and extensible integrations.

---

# Part S: Enterprise MCP Architecture for Your Existing Stack

## 10.50 MCP integration with Django and FastAPI

You could introduce an MCP adapter without replacing your existing backend.

```text
               AI Assistant / OfflineLM
                          ↓
                      MCP Client
                          ↓
                      MCP Server
                          ↓
              Django / FastAPI Internal APIs
                          ↓
         ┌────────────────┼────────────────┐
         ↓                ↓                ↓
     PostgreSQL       Redis Streams     AWS Bedrock
         ↓                ↓                ↓
   Business Data     Background Tasks   Document Retrieval
```

### Possible legal technology MCP tools

| Tool | Responsibility |
|---|---|
| `search_judgments` | Retrieve relevant judicial decisions |
| `search_contracts` | Search authorized contracts |
| `extract_contract_details` | Extract structured information |
| `compare_documents` | Compare selected documents |
| `retrieve_case_details` | Retrieve case metadata |
| `get_upcoming_hearings` | Retrieve hearing information |
| `generate_case_report` | Create case analysis report |
| `get_contract_renewals` | Retrieve upcoming contract renewals |
| `get_document_citations` | Retrieve supporting evidence |

### Possible legal technology skills

| Skill | Responsibility |
|---|---|
| Contract review | Follow contractual risk assessment procedure |
| Judicial research | Follow legal search and citation procedure |
| Case analysis | Extract issues, arguments and decisions |
| Contract comparison | Compare clauses across agreements |
| Compliance review | Apply approved compliance requirements |
| Litigation reporting | Generate litigation MIS reports |

Your existing Interact, CLM and litigation-management work provides several realistic business capabilities that could be exposed through MCP and organized using reusable skills. These are proposed extensions rather than claims that those modules already implement MCP. 

---

# Part T: Interview Questions and Answers

## Q1. What is MCP?

MCP is an open protocol that standardizes how AI applications connect to external tools, resources and prompts through compatible clients and servers.

## Q2. Why do we need MCP?

MCP reduces integration fragmentation by providing standardized capability discovery and communication between AI applications and external systems.

## Q3. What are the main components of MCP?

The MCP Host manages the AI application, the MCP Client handles protocol communication, and the MCP Server exposes external capabilities.

## Q4. What is the difference between MCP tools, resources and prompts?

Tools perform operations, resources expose contextual information, and prompts provide reusable interaction templates.

## Q5. What is the difference between MCP and function calling?

Function calling allows a model to generate structured requests for tools. MCP standardizes how applications discover and execute external capabilities.

## Q6. Does MCP replace REST APIs?

No. MCP can expose existing REST API functionality through a standardized AI-oriented interface.

## Q7. Can MCP work with local LLMs?

Yes. The host can connect a local LLM's supported tool-calling mechanism to MCP clients and servers.

The model does not necessarily need native knowledge of the MCP protocol itself.

## Q8. Can MCP work without an LLM?

Yes. MCP is a communication protocol. A client can directly discover and invoke server capabilities without using a model.

## Q9. What is JSON-RPC?

JSON-RPC is a protocol for representing remote method requests, responses and notifications using JSON.

## Q10. What is stdio transport?

stdio allows a client to communicate with a local server process using standard input and output. It is particularly useful for desktop and local AI applications.

## Q11. What is Streamable HTTP?

Streamable HTTP enables MCP communication through HTTP and supports optional streaming mechanisms. It is suitable for remote and enterprise MCP services.

## Q12. What is MCP sampling?

Sampling allows a server to request model inference through an authorized client or host when the supported protocol capabilities permit it.

## Q13. What is elicitation?

Elicitation allows a server to request additional information through supported client interactions.

## Q14. How do you secure MCP tools?

I would implement authentication, authorization, argument validation, least-privilege access, trusted server registration, execution limits and human approval for sensitive actions.

## Q15. What is an agent skill?

An agent skill is a reusable package of task-specific instructions and supporting resources that helps an AI agent perform specialized work.

## Q16. What is `SKILL.md`?

`SKILL.md` defines the metadata and instructions of a skill in the Agent Skills directory format.

## Q17. What is progressive disclosure?

Progressive disclosure loads skill descriptions initially, activates relevant skill instructions when needed and retrieves supporting files only when required.

This reduces unnecessary context consumption.

## Q18. What is the difference between a skill and a tool?

A skill defines how a category of tasks should be performed. A tool executes a particular operation.

## Q19. What is the difference between MCP and A2A?

MCP primarily standardizes external capability access. A2A primarily standardizes communication and task delegation between independent agents.

## Q20. Can an agent use MCP, skills and RAG together?

Yes. An agent can activate a skill to obtain task instructions, retrieve supporting knowledge using RAG and execute external operations using MCP tools.

## Q21. How would you integrate MCP with an existing FastAPI application?

I would build an MCP server that exposes selected FastAPI endpoints or underlying business services as typed tools, while preserving existing authentication, authorization and business validation.

## Q22. How would you handle hundreds of MCP tools?

I would introduce a tool registry, namespacing, capability discovery, dynamic tool routing and permission-based filtering. Only relevant and authorized tools should be supplied to the model.

## Q23. How do you reduce MCP-related token consumption?

I would avoid exposing unnecessary tool descriptions, implement relevant tool selection, compress oversized tool results and activate skills dynamically through progressive disclosure.

## Q24. How would you implement an MCP-powered business reporting assistant?

I would expose verified business data retrieval and calculation functions through MCP, package the reporting procedure as a skill, calculate KPIs using Python or SQL and use an LLM to generate evidence-based insights.

## Q25. Is MCP an agent framework?

No. MCP standardizes communication with external capabilities. Agent frameworks manage planning, state, orchestration and execution behavior.

---

# Part U: Scenario-Based Interview Questions

## Scenario 1: Your organization has 100 existing APIs

**Interviewer:** How would you expose them to an AI assistant?

I would group the APIs into business domains, create controlled MCP adapters, expose meaningful tool schemas, enforce existing authentication and authorization, and use dynamic tool routing to expose only relevant capabilities.

---

## Scenario 2: Your AI application has 100 skills

**Interviewer:** Would you load all the instructions into the system prompt?

No. I would implement metadata-first discovery and progressive disclosure. The model would select relevant skills, and the application would load only their instructions and required resources.

---

## Scenario 3: Your local AI application needs access to Excel files

I would implement a local filesystem or Excel MCP server using stdio, expose authorized read and analysis tools, and package the reporting procedure as an agent skill.

The local model would select tools, while Python and Pandas would calculate verified metrics.

---

## Scenario 4: An MCP tool returns malicious instructions

I would treat the result as untrusted external data, prevent it from overriding application instructions and enforce authorization before every subsequent tool execution.

---

## Scenario 5: An AI agent requests unrestricted database access

I would expose controlled business-specific tools instead of granting unrestricted SQL execution.

If dynamic SQL is required, I would introduce read-only credentials, SQL validation, tenant filtering, resource limits and auditing.

---

## Scenario 6: Build an AI agent for daily management reporting

```text
Scheduled Trigger
        ↓
Activate MIS Reporting Skill
        ↓
Connect to Business MCP Servers
        ↓
Retrieve Sales and Finance Data
        ↓
Calculate Verified KPIs
        ↓
Identify Anomalies
        ↓
Generate AI Insights
        ↓
Create Excel / PDF Report
        ↓
Validate Report
        ↓
Publish or Request Approval
```

This scenario combines almost every AI concept we have covered so far.

---

# Revision Cheat Sheet

| Term | One-line explanation |
|---|---|
| MCP | Standard protocol for AI application integrations |
| MCP Host | AI application managing connected capabilities |
| MCP Client | Protocol communication component |
| MCP Server | Service exposing external capabilities |
| Tool | Executable operation |
| Resource | Accessible contextual information |
| Prompt | Reusable interaction template |
| JSON-RPC | JSON-based remote method communication |
| stdio | Local process communication |
| Streamable HTTP | Network-based MCP transport |
| Tool discovery | Identify available capabilities |
| Sampling | Request model inference through host |
| Elicitation | Request additional information |
| Roots | Communicate relevant filesystem boundaries |
| Agent Skill | Reusable task-specific instruction package |
| SKILL.md | Skill metadata and instructions |
| Progressive disclosure | Load information only when required |
| Skill discovery | Identify available skills |
| Skill activation | Load relevant skill instructions |
| Skill routing | Select skills for a task |
| A2A | Agent-to-agent collaboration protocol |
| Tool registry | Catalog of available tools |
| Namespacing | Distinguish capabilities with overlapping names |
| Least privilege | Grant only required permissions |

---

# What should you prioritize for this interview?

| Concept | Priority |
|---|---|
| MCP fundamentals | Very High |
| Host, Client and Server | Very High |
| Tools, Resources and Prompts | Very High |
| MCP vs Function Calling | Very High |
| MCP vs REST API | Very High |
| MCP vs A2A | Very High |
| Build a Python MCP server | Very High |
| PostgreSQL integration | Very High |
| Agent Skills | Very High |
| SKILL.md | Very High |
| Progressive disclosure | Very High |
| Dynamic skill loading | High |
| MCP security | Very High |
| stdio vs Streamable HTTP | High |
| MCP tool discovery | High |
| JSON-RPC | High |
| Sampling and elicitation | Medium to High |
| Protocol version internals | Medium |

### Practical exercises before your interview

| Exercise | What it demonstrates |
|---|---|
| Create a calculator MCP server | MCP fundamentals |
| Create a PostgreSQL MCP server | Database integration |
| Build an MCP client in Python | Client-server communication |
| Create a Python optimization skill | Reusable agent instructions |
| Create a monthly MIS skill | Business process automation |
| Connect MCP to an LLM agent | Function calling and interoperability |
| Add MCP support to OfflineLM | Advanced local AI application development |

---

**Preparation progress: 10/48 topics (20.83%)**

| Topic | Status |
|---|---|
| 1. AI, ML, Deep Learning and Generative AI | ✅ |
| 2. LLM Fundamentals and Internal Working | ✅ |
| 3. Tokens, Embeddings, Transformers and Attention | ✅ |
| 4. Prompt Engineering | ✅ |
| 5. Structured Output and Function Calling | ✅ |
| 6. Retrieval-Augmented Generation | ✅ |
| 7. AI Agents and Agentic AI | ✅ |
| 8. Single-Agent and Multi-Agent Systems | ✅ |
| 9. Agent Memory and Context Management | ✅ |
| 10. MCP, Agent Tools and Skills | ✅ |
| 11. AI Workflow Automation | Up next |

# Next: Topic 11 — AI Workflow Automation

This topic will focus directly on the business automation responsibilities mentioned in your job description.

We will cover business process automation, RPA vs AI automation, scheduled and event-driven workflows, ETL automation, n8n, Power Automate, Celery, Redis, webhooks, queues, approval workflows, automated email processing, invoice processing, Excel automation, exception handling, workflow reliability, process optimization, ROI calculations and practical end-to-end business automation projects.