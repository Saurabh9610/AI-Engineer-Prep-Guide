# Topic 7: AI Agents and Agentic AI

This is arguably the **most important topic for your AI Engineer interview**, particularly because the job description explicitly mentions:

> Set AI agents to automate routine processes.

You should be able to explain what agents are, how they work internally, how to build them from scratch, when to use agent frameworks and how to deploy reliable agents for business automation.

We will cover agent architecture, planning, execution, reasoning patterns, orchestration, state management, frameworks, security, evaluation and practical Python implementations.

# Part A: AI Agent Fundamentals

## 7.1 What is an AI agent?

An AI agent is a software system that uses an AI model to make decisions, interact with its environment through tools and perform actions toward a defined objective.

A traditional LLM generates a response. An agent can use that response to determine what action to perform next.

### Layman's example

Imagine you employ a business analyst and give them the following instruction:

> Every morning, check yesterday's sales, identify significant performance issues, prepare a report and notify management.

The analyst would:

1. Understand the objective.
2. Collect information from relevant systems.
3. Analyze the information.
4. Identify problems.
5. Prepare a report.
6. Verify the report.
7. Deliver it to management.

An AI agent can automate much of this process using an LLM, Python functions, databases, APIs and an execution controller.

### Basic agent architecture

```text
                 User Objective
                       ↓
                 AI Agent / LLM
                       ↓
               Determine Next Action
                       ↓
                  Select Tool
                       ↓
                  Execute Tool
                       ↓
                 Observe Result
                       ↓
              Is Objective Completed?
                  /            \
                No              Yes
                ↓                ↓
          Continue Loop      Final Result
```

An agent does not need to be completely autonomous. Its autonomy can be restricted according to business requirements.

---

## 7.2 Chatbot vs AI Assistant vs AI Agent

Consider three applications built for a company's finance department.

| Feature | Chatbot | AI Assistant | AI Agent |
|---|---|---|---|
| Answers questions | Yes | Yes | Yes |
| Understands context | Limited to advanced | Yes | Yes |
| Retrieves information | Sometimes | Yes | Yes |
| Executes tools | Sometimes | Yes | Yes |
| Determines next actions | Limited | Sometimes | Yes |
| Handles multi-step objectives | Limited | Sometimes | Yes |
| Can operate on a schedule | With external automation | With external automation | With external automation |
| Autonomy | Low | Low to medium | Configurable |

These categories overlap and do not have universally enforced definitions.

### Chatbot

User:

```text
What is a profit margin?
```

Chatbot explains the definition.

### AI Assistant

User:

```text
What was our company's profit margin in November?
```

Assistant retrieves company financial information and answers.

### AI Agent

User:

```text
Investigate why our profit margin declined in November,
generate a report and prepare an email for management.
```

The agent determines which data sources to access, retrieves information, calculates relevant metrics, investigates possible contributors, generates a report and prepares the email.

---

## 7.3 Generative AI vs Agentic AI

| Generative AI | Agentic AI |
|---|---|
| Primarily generates content | Works toward a defined objective |
| Often single-request processing | Can involve multiple iterations |
| Generates text, code or images | Selects and executes actions |
| May not access external systems | Can interact through authorized tools |
| Responds to instructions | Can adapt its execution path |
| Limited external state management | May maintain state and memory |
| Example: Write a sales report | Example: Collect data, analyze it and prepare a sales report |

### Important distinction

Calling an LLM API does not automatically make your application agentic.

Similarly, connecting an LLM to one function does not necessarily create an autonomous agent.

The key characteristic is **model-guided decision-making about how to accomplish an objective**, within application-defined boundaries.

---

## 7.4 What is an agentic workflow?

An agentic workflow is a business or software process that incorporates model-guided decisions, tool execution or adaptive behavior.

Consider a customer support automation system.

```text
Customer Email
       ↓
Classify Complaint
       ↓
Identify Required Information
       ↓
Retrieve Customer Details
       ↓
Determine Appropriate Resolution
       ↓
Check Business Policy
       ↓
Generate Response
       ↓
Human Approval if Required
       ↓
Send Response
```

Some stages can be deterministic Python functions, while others use LLM decisions.

This hybrid architecture is often more reliable than allowing an LLM to control every step.

---

# Part B: Core Components of an AI Agent

## 7.5 What are the components of an agent?

An agent can contain the following components:

| Component | Responsibility |
|---|---|
| LLM | Understands objectives and guides decisions |
| Goal | Defines what must be accomplished |
| Planning | Determines possible execution steps |
| Tools | Interact with external systems |
| Memory | Stores and retrieves relevant information |
| State | Tracks current execution progress |
| Executor | Executes selected tools |
| Environment | External systems in which the agent operates |
| Observations | Results received after actions |
| Guardrails | Restrict unauthorized or unsafe behavior |
| Evaluator | Assesses output quality or task completion |
| Orchestrator | Coordinates the complete execution |

### Complete architecture

```text
                    User Objective
                          ↓
                  Agent Orchestrator
                          ↓
        ┌─────────────────┼─────────────────┐
        ↓                 ↓                 ↓
      Memory             LLM              State
        │                 │                 │
        └─────────────────┼─────────────────┘
                          ↓
                   Planning / Decision
                          ↓
                     Tool Router
                          ↓
                   Tool Executor
                          ↓
       ┌──────────┬───────┼────────┬──────────┐
       ↓          ↓       ↓        ↓          ↓
   Database      APIs   Files    Search     Python
       └──────────┴───────┼────────┴──────────┘
                          ↓
                    Observations
                          ↓
                 Evaluation / Validation
                          ↓
                Continue or Complete
```

---

## 7.6 LLM: The decision-making component

The LLM can help the agent:

- Interpret natural-language instructions.
- Determine which information is required.
- Select appropriate tools.
- Generate tool arguments.
- Interpret tool results.
- Identify missing information.
- Choose subsequent actions.
- Communicate the final result.

However, application code should remain responsible for authorization, business rules, calculations and execution restrictions.

Think of the LLM as a decision-support component, not an unrestricted system administrator.

---

## 7.7 Tools: How agents interact with external systems

A tool is a specific capability exposed to an agent.

For a business analytics agent, possible tools include:

| Tool | Purpose |
|---|---|
| `get_sales_data()` | Retrieve sales information |
| `get_expenses()` | Retrieve financial expenses |
| `get_employee_metrics()` | Retrieve productivity data |
| `query_database()` | Retrieve authorized database information |
| `read_excel()` | Process business spreadsheets |
| `calculate_profit()` | Calculate verified profitability |
| `detect_anomalies()` | Identify unusual business patterns |
| `generate_report()` | Create PDF or Excel reports |
| `create_chart()` | Generate visualizations |
| `send_email()` | Deliver authorized reports |
| `create_ticket()` | Create operational support tasks |

A well-designed tool should perform a clearly defined operation, accept validated arguments and return a predictable result.

### Tool granularity

Suppose you are creating database tools.

**Overly broad tool:**

```python
execute_any_sql(query)
```

**More controlled tools:**

```python
get_monthly_revenue(month, region)

get_product_sales(month, category)

get_inventory_status(product_id)
```

The second approach provides clearer business boundaries and makes security easier to enforce.

---

## 7.8 What is an agent's environment?

The environment consists of systems and information that the agent can observe or interact with.

```text
Agent Environment
       │
       ├── PostgreSQL
       ├── Excel Files
       ├── ERP System
       ├── CRM
       ├── Email
       ├── Internal APIs
       ├── Knowledge Base
       └── Reporting Dashboard
```

When an agent executes an action, the environment may return new information or change its state.

For example, creating a support ticket changes the ticket management system.

Retrieving a sales report only reads existing information.

This distinction matters when designing permissions and retry policies.

---

# Part C: Agent State and Memory

## 7.9 What is agent state?

Agent state represents the current execution status of a task.

Consider an agent preparing a monthly MIS report.

```json
{
  "task_id": "task_101",
  "objective": "Generate November MIS report",
  "status": "in_progress",
  "current_step": "analyze_expenses",
  "completed_steps": [
    "retrieve_sales",
    "calculate_revenue"
  ],
  "pending_steps": [
    "analyze_expenses",
    "generate_report",
    "request_approval"
  ],
  "intermediate_results": {
    "revenue": 5000000
  },
  "iteration_count": 3
}
```

The state tells the application what has already happened and what remains to be done.

### Why is state management important?

| Requirement | How state helps |
|---|---|
| Resume interrupted tasks | Continue from the latest checkpoint |
| Prevent duplicate operations | Track completed actions |
| Human approval | Pause at a specific execution stage |
| Debugging | Inspect intermediate results |
| Monitoring | Determine task progress |
| Long-running workflows | Persist execution information |
| Error recovery | Retry from a known state |

Without explicit state management, an agent may need to restart an entire task after a failure.

---

## 7.10 What is agent memory?

Agent memory allows an application to retain and retrieve information beyond the model's immediate request.

For example:

```text
User: Our company uses a financial year from April to March.

Agent: Stores this business preference.

Later:

User: Generate the current financial year's sales report.

Agent: Uses the previously stored financial year definition.
```

The model itself does not necessarily update its weights. The application stores the information externally and supplies it when relevant.

### Types of agent memory

| Memory type | Purpose | Example |
|---|---|---|
| Short-term memory | Current conversation or task context | User's current question |
| Long-term memory | Information retained across sessions | Business preferences |
| Episodic memory | Previous tasks and experiences | Previous report generation outcome |
| Semantic memory | Facts and conceptual knowledge | Company policy definitions |
| Procedural memory | Instructions for performing tasks | Monthly MIS reporting procedure |
| Working memory | Intermediate execution information | Retrieved sales metrics |

These classifications are conceptual; implementations vary.

### State vs Memory

| Agent state | Agent memory |
|---|---|
| Represents current execution | Retains relevant information |
| Often task-specific | Can span multiple tasks |
| Tracks completed steps | Stores facts, experiences or preferences |
| Used for orchestration | Used for context and adaptation |
| Example: Report awaiting approval | Example: Company uses INR |

We will explore memory architecture, Redis, vector-based memory, persistent storage and context management in Topic 9.

---

# Part D: Agents vs Deterministic Workflows

## 7.11 What is a deterministic workflow?

A deterministic workflow follows execution steps defined by the developer.

Suppose every morning at 9 AM, a company wants to generate a daily sales report.

```text
Scheduled Trigger
       ↓
Retrieve Yesterday's Sales
       ↓
Clean Data
       ↓
Calculate Revenue
       ↓
Generate Report
       ↓
Send Approved Email
```

The developer already knows every required operation.

There is no particular reason to ask an LLM to decide whether to retrieve sales before generating the report.

---

## 7.12 What is an autonomous agentic workflow?

Suppose management asks:

> Investigate the reasons for unexpected changes in business performance.

The exact execution path cannot be completely determined beforehand.

The agent may discover:

```text
Revenue declined
       ↓
Investigate Regional Performance
       ↓
Western Region Declined
       ↓
Investigate Product Categories
       ↓
Electronics Sales Declined
       ↓
Investigate Inventory Availability
       ↓
Several Products Were Out of Stock
       ↓
Generate Findings and Investigation Recommendations
```

Another execution might investigate marketing, pricing, customer churn or operational expenses instead.

The agent's execution path changes according to the available evidence.

### Comparison

| Feature | Deterministic workflow | AI agent |
|---|---|---|
| Execution steps | Predefined | Model-guided |
| Predictability | High | Variable |
| Flexibility | Limited | High |
| Cost estimation | Easier | More difficult |
| Testing | Easier | More complex |
| Error handling | Predefined | May require dynamic recovery |
| Suitable for routine jobs | Excellent | Sometimes unnecessary |
| Suitable for investigation | Limited | Excellent use case |
| Human approval | Can be implemented | Can be implemented |

### Interview question: Should every automation use an AI agent?

**No.**

A good AI engineer chooses the simplest reliable architecture.

If the task is predictable, use normal Python automation, scheduled jobs or deterministic workflows.

If the task involves unstructured inputs, uncertain requirements, dynamic decisions or multi-step investigations, an agentic approach may be appropriate.

---

## 7.13 Hybrid architecture: The best practical approach

Many enterprise applications combine deterministic workflows with agentic components.

```text
Daily Scheduled Trigger
          ↓
Deterministic ETL Pipeline
          ↓
Python KPI Calculation
          ↓
Rule-Based Anomaly Detection
          ↓
Are Significant Anomalies Present?
       /                     \
      No                     Yes
      ↓                       ↓
Standard Report       AI Investigation Agent
      ↓                       ↓
      └───────────┬───────────┘
                  ↓
          Report Validation
                  ↓
          Approval if Required
                  ↓
            Publish Report
```

Here, the agent is used only where its flexibility adds value.

This is an excellent architecture to explain during your interview because it demonstrates practical engineering judgment.

---

# Part E: Agent Design Patterns

Agent design patterns describe how an AI system organizes decision-making, tool execution, planning and evaluation.

Common patterns include routing, parallel processing, dynamic delegation and iterative evaluation. Anthropic's engineering guidance recommends starting with simpler architectures and introducing additional autonomy only when the task requires it. [Anthropic](https://www.anthropic.com/research/building-effective-agents?utm_source=chatgpt.com)

## 7.14 ReAct Agent — Reasoning and Acting

ReAct is a foundational agent design pattern that combines model-guided reasoning with actions and observations.

```text
Objective
    ↓
Determine Next Action
    ↓
Execute Tool
    ↓
Observe Result
    ↓
Determine Next Action
    ↓
Repeat Until Complete
```

### Example: Business performance investigation

User:

> Find out why our November revenue declined.

| Iteration | Action | Observation |
|---|---|---|
| 1 | Retrieve monthly revenue | Revenue declined by 20% |
| 2 | Retrieve regional sales | Western region declined by 35% |
| 3 | Retrieve product-level sales | Electronics contributed most of the decline |
| 4 | Retrieve inventory records | Several electronics products were unavailable |
| 5 | Generate findings | Inventory shortages are a potential contributing factor |

The agent does not need to know every execution step in advance.

### ReAct agent advantages

| Advantage | Limitation |
|---|---|
| Dynamic tool selection | Multiple LLM calls |
| Adapts to new information | Potentially higher latency |
| Useful for exploratory tasks | Can enter repetitive loops |
| Flexible decision-making | Requires execution guardrails |

The application should log tool decisions, observations and concise decision summaries rather than depend on access to the model's private reasoning.

---

## 7.15 Plan-and-Execute Agent

A Plan-and-Execute agent separates planning from execution.

First, a planner creates a structured execution plan. Then an executor performs the required steps.

```text
User Objective
      ↓
Planner
      ↓
Generate Execution Plan
      ↓
Executor
      ↓
Execute Step 1
      ↓
Execute Step 2
      ↓
Execute Step 3
      ↓
Evaluate Results
      ↓
Replan if Necessary
      ↓
Final Output
```

### Example

User:

> Generate a comprehensive monthly company performance report.

Planner generates:

```json
{
  "objective": "Generate monthly MIS report",
  "steps": [
    {
      "id": 1,
      "task": "Retrieve sales data"
    },
    {
      "id": 2,
      "task": "Retrieve operating expenses"
    },
    {
      "id": 3,
      "task": "Retrieve employee productivity"
    },
    {
      "id": 4,
      "task": "Calculate business KPIs"
    },
    {
      "id": 5,
      "task": "Generate management insights"
    },
    {
      "id": 6,
      "task": "Create report"
    }
  ]
}
```

The executor performs the approved operations.

### What if a step fails?

Suppose the employee productivity API is unavailable.

The agent can replan:

```json
{
  "revised_steps": [
    "Retrieve previous verified productivity report",
    "Mark current productivity data as unavailable",
    "Continue financial analysis",
    "Include data availability warning"
  ]
}
```

### ReAct vs Plan-and-Execute

| Feature | ReAct | Plan-and-Execute |
|---|---|---|
| Planning | Incremental | Initial explicit plan |
| Execution | One decision at a time | Follows planned steps |
| Adaptability | High | High with replanning |
| Visibility | Individual actions | Complete proposed plan |
| Suitable for | Dynamic investigation | Complex multi-step tasks |
| Approval | Individual action approval | Can approve a proposed plan |

---

## 7.16 Reflection Agent

A reflection agent evaluates and improves its own output through an additional feedback stage.

```text
Generate Output
       ↓
Evaluate Output
       ↓
Identify Problems
       ↓
Revise Output
       ↓
Check Acceptance Criteria
       ↓
Return Final Result
```

### Example: Contract extraction

Initial output:

```json
{
  "termination_notice": "60 days"
}
```

The evaluator checks the source document:

```text
Either party must provide 90 days' written notice
before terminating the agreement.
```

Evaluator output:

```json
{
  "status": "failed",
  "reason": "Extracted notice period contradicts the source.",
  "expected_value": "90 days"
}
```

Revised output:

```json
{
  "termination_notice": "90 days"
}
```

### When should you use reflection?

Reflection is useful for report generation, code generation, document extraction and other tasks where measurable acceptance criteria exist.

You should impose a maximum number of refinement attempts. Otherwise, the agent may continue revising without meaningful improvement.

---

## 7.17 Evaluator-Optimizer Pattern

This pattern separates generation and evaluation responsibilities.

```text
Generator
    ↓
Generated Report
    ↓
Evaluator
    ↓
Meets Criteria?
   /        \
 No          Yes
 ↓            ↓
Feedback    Accept
 ↓
Generator
```

### Business reporting example

The generator creates a management report.

The evaluator checks:

| Criterion | Validation method |
|---|---|
| Financial figures | Python comparison |
| Required sections | Schema validation |
| Unsupported explanations | Evidence review |
| Writing clarity | LLM evaluation |
| Confidential information | Access policy checks |
| Business recommendations | Human or policy-based review |

The generator revises failed sections.

This pattern is useful when output quality can be assessed against clear criteria and improved through feedback. [Claude](https://claude.com/resources/articles/common-workflow-patterns-for-ai-agents-and-when-to-use-them?subjects=societal-impact\&utm_source=chatgpt.com)

---

## 7.18 Routing Pattern

Routing identifies the appropriate processing component based on the user's request.

Imagine a business automation platform with four specialized capabilities.

```text
                  User Request
                        ↓
                     Router
                        ↓
       ┌────────┬───────┴───────┬────────┐
       ↓        ↓               ↓        ↓
    Finance    HR             Sales    Support
```

### Examples

| User request | Route |
|---|---|
| Calculate monthly profit | Finance |
| Analyze employee attendance | HR |
| Compare regional sales | Sales |
| Identify unresolved customer issues | Support |

A router can be implemented using predefined rules, a classifier, embedding similarity or an LLM.

### Routing using structured output

```python
from typing import Literal
from pydantic import BaseModel


class RoutingDecision(BaseModel):

    department: Literal[
        "finance",
        "hr",
        "sales",
        "support",
        "general"
    ]
```

The model returns:

```json
{
  "department": "finance"
}
```

The backend dispatches the request to the appropriate processing function.

---

## 7.19 Orchestrator-Worker Pattern

An orchestrator dynamically divides a complex task into subtasks and delegates them to specialized workers.

```text
                 Orchestrator
                       ↓
             Determine Subtasks
                       ↓
       ┌───────────────┼───────────────┐
       ↓               ↓               ↓
 Finance Worker    Sales Worker     HR Worker
       ↓               ↓               ↓
       └───────────────┼───────────────┘
                       ↓
              Consolidate Results
                       ↓
                 Final Report
```

Unlike a fixed parallel workflow, the orchestrator can determine at runtime which workers are necessary.

For example, a profitability investigation might require Finance and Sales workers but not the HR worker.

A worker does not necessarily need to be another LLM. It could be a deterministic Python service.

We will explore supervisor agents, delegation and multi-agent coordination in Topic 8.

---

## 7.20 Agent design pattern comparison

| Pattern | Main purpose | Business example |
|---|---|---|
| ReAct | Dynamic actions and observations | Investigate declining sales |
| Plan-and-Execute | Create and execute a structured plan | Comprehensive company report |
| Reflection | Review and improve output | Contract extraction |
| Evaluator-Optimizer | Iteratively improve against criteria | Financial report validation |
| Routing | Select appropriate processing component | Department-specific assistant |
| Parallelization | Execute independent tasks concurrently | Analyze multiple departments |
| Orchestrator-Worker | Dynamically delegate subtasks | Enterprise-wide risk analysis |
| Human-in-the-loop | Introduce controlled human decisions | Approve a financial report |

---

# Part F: Agent Planning and Decision-Making

## 7.21 What is agent planning?

Agent planning determines which actions are required to achieve an objective.

A plan can include:

- Tasks.
- Dependencies.
- Required tools.
- Expected outputs.
- Completion criteria.
- Approval requirements.
- Alternative actions.

### Example structured plan

```json
{
  "goal": "Generate November performance report",
  "tasks": [
    {
      "id": "T1",
      "tool": "get_sales_data",
      "depends_on": []
    },
    {
      "id": "T2",
      "tool": "get_expenses",
      "depends_on": []
    },
    {
      "id": "T3",
      "tool": "calculate_profit",
      "depends_on": ["T1", "T2"]
    },
    {
      "id": "T4",
      "tool": "generate_report",
      "depends_on": ["T3"]
    }
  ]
}
```

The backend can inspect the plan before executing it.

---

## 7.22 What is a DAG?

DAG stands for **Directed Acyclic Graph**.

It represents tasks and dependencies without circular execution paths.

```text
Retrieve Sales ──────┐
                     ├── Calculate Profit
Retrieve Expenses ───┘          ↓
                           Generate Report
                                  ↓
                              Approval
```

Sales retrieval and expenses retrieval can execute concurrently.

Profit calculation depends on both.

### Where DAGs are useful

| Application | Example |
|---|---|
| ETL pipelines | Extract, transform and load data |
| Reporting | Retrieve metrics, calculate and generate reports |
| Machine learning | Preprocess, train and evaluate |
| Agent planning | Schedule dependent subtasks |
| Document processing | Extract, OCR, index and analyze |

An agent execution graph is not necessarily a DAG because agent workflows can include loops, retries and repeated evaluation.

---

## 7.23 What is replanning?

Replanning means modifying the execution plan when new information or failures make the original plan unsuitable.

Suppose an agent plans to retrieve financial data from an ERP system.

The ERP system is unavailable.

The agent may choose an authorized alternative:

```text
Original Plan
      ↓
ERP API Unavailable
      ↓
Check Alternative Data Sources
      ↓
Retrieve Latest Verified Finance Report
      ↓
Identify Missing Current Information
      ↓
Revise Analysis
```

Replanning must remain within the agent's authorization boundaries.

A failed API request should not allow the agent to bypass permissions or search unauthorized systems.

---

# Part G: Agent Frameworks

## 7.24 Why do we need agent frameworks?

In Topic 5, we implemented function calling manually.

A production agent may additionally require:

- Tool execution loops.
- Conversation state.
- Persistence.
- Conditional routing.
- Checkpointing.
- Parallel execution.
- Human approval.
- Monitoring.
- Subagent coordination.
- Error recovery.

Agent frameworks provide abstractions for these responsibilities.

However, frameworks are not mandatory.

---

## 7.25 Popular agent frameworks and automation tools

| Framework / Tool | Main purpose |
|---|---|
| LangChain | Building LLM applications and tool-enabled agents |
| LangGraph | Stateful graph-based agent orchestration |
| OpenAI Agents SDK | Agent execution, tools, delegation and tracing |
| PydanticAI | Typed Python agent development |
| CrewAI | Role-based multi-agent workflows |
| AutoGen | Multi-agent interaction and orchestration |
| Microsoft Agent Framework | Agent and workflow development |
| Semantic Kernel | Integration of AI capabilities with application services |
| AWS Strands Agents | Model-driven agent development |
| LlamaIndex | Data-centric LLM applications and agents |
| n8n | Visual workflow and AI automation |
| Make | Visual business process automation |
| Zapier | Integration and business automation |
| Temporal | Durable workflow execution |
| Apache Airflow | Scheduled data pipeline orchestration |

These technologies belong to different categories. For example, Temporal is primarily a durable workflow engine, not an LLM agent framework.

You should understand their purpose instead of attempting to learn every framework before the interview.

---

# Part H: LangChain

## 7.26 What is LangChain?

LangChain is a framework for developing applications powered by language models.

It provides abstractions for combining models, tools, retrieval systems and agent logic.

### Without LangChain

You manually manage:

```text
Model API
    ↓
Tool Schemas
    ↓
Tool Calls
    ↓
Execute Functions
    ↓
Maintain Messages
    ↓
Repeat Execution
```

### With LangChain

Many common integration and execution tasks are handled through framework abstractions.

### Conceptual architecture

```text
LangChain Application
       │
       ├── Chat Models
       ├── Prompt Templates
       ├── Tools
       ├── Retrievers
       ├── Structured Outputs
       └── Agents
```

---

## 7.27 Build a simple LangChain agent

Install dependencies:

```bash
pip install langchain langchain-anthropic
```

Define business tools:

```python
from langchain.tools import tool


@tool
def get_revenue(month: str) -> int:
    """Retrieve revenue in INR for a YYYY-MM month."""

    revenue = {
        "2026-10": 4000000,
        "2026-11": 5000000
    }

    if month not in revenue:
        raise ValueError("Revenue data unavailable")

    return revenue[month]


@tool
def get_expenses(month: str) -> int:
    """Retrieve expenses in INR for a YYYY-MM month."""

    expenses = {
        "2026-10": 3000000,
        "2026-11": 3500000
    }

    if month not in expenses:
        raise ValueError("Expense data unavailable")

    return expenses[month]


@tool
def calculate_profit(
    revenue: int,
    expenses: int
) -> int:
    """Calculate profit from revenue and expenses."""

    return revenue - expenses
```

Create the agent:

```python
import os

from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic


model = ChatAnthropic(
    model=os.environ["ANTHROPIC_MODEL"]
)

agent = create_agent(
    model=model,

    tools=[
        get_revenue,
        get_expenses,
        calculate_profit
    ],

    system_prompt=(
        "You are a business analytics assistant. "
        "Use tools to retrieve verified financial data. "
        "Perform calculations using available tools. "
        "Do not invent missing values."
    )
)
```

Execute:

```python
result = agent.invoke({
    "messages": [
        {
            "role": "user",
            "content": (
                "What was the company's profit "
                "in November 2026?"
            )
        }
    ]
})

print(result["messages"][-1].content)
```

Expected execution:

```text
User Request
      ↓
get_revenue("2026-11")
      ↓
5000000
      ↓
get_expenses("2026-11")
      ↓
3500000
      ↓
calculate_profit(5000000, 3500000)
      ↓
1500000
      ↓
Final Answer: ₹15 lakh
```

This is an illustrative example using simulated business data. The examples in this lesson have not been executed against a live LLM API.

---

# Part I: LangGraph

## 7.28 What is LangGraph?

LangGraph is an orchestration framework for building stateful, long-running and controllable agent workflows.

It represents workflows using nodes, edges and shared state.

Its capabilities include execution persistence, streaming, durable execution and human intervention. [langchain-ai.github.io](https://langchain-ai.github.io/langgraph/?utm_source=chatgpt.com)

### Why use LangGraph?

Suppose an agent must perform:

```text
Retrieve Data
      ↓
Analyze Data
      ↓
Generate Report
      ↓
Validate Report
      ↓
Validation Passed?
    /         \
   No         Yes
   ↓           ↓
 Revise      Approval
   ↓           ↓
Validate    Publish
```

Implementing branching, loops, persistence and resumability manually becomes increasingly complex.

LangGraph provides a graph-based approach.

---

## 7.29 LangGraph core concepts

| Concept | Meaning |
|---|---|
| State | Shared information across workflow steps |
| Node | Function performing an operation |
| Edge | Connection between nodes |
| Conditional edge | Chooses the next node based on state |
| START | Workflow entry point |
| END | Workflow completion |
| Checkpointer | Persists workflow execution state |
| Thread ID | Identifies a persistent execution thread |
| Interrupt | Pauses execution for external input |
| Reducer | Determines how state updates are combined |
| Subgraph | Reusable nested workflow |

---

## 7.30 Implement a simple LangGraph workflow

Install:

```bash
pip install langgraph
```

### Step 1: Define state

```python
from typing import TypedDict


class ReportState(TypedDict, total=False):

    month: str

    revenue: int

    expenses: int

    profit: int

    profit_margin: float

    risk_level: str

    report: str
```

### Step 2: Define nodes

```python
def retrieve_data(
    state: ReportState
) -> dict:

    return {
        "revenue": 5000000,
        "expenses": 3500000
    }
```

```python
def calculate_metrics(
    state: ReportState
) -> dict:

    revenue = state["revenue"]

    expenses = state["expenses"]

    profit = revenue - expenses

    margin = (
        profit / revenue * 100
        if revenue else 0
    )

    return {
        "profit": profit,
        "profit_margin": margin
    }
```

```python
def assess_risk(
    state: ReportState
) -> dict:

    margin = state["profit_margin"]

    if margin < 10:
        risk = "high"

    elif margin < 20:
        risk = "medium"

    else:
        risk = "low"

    return {
        "risk_level": risk
    }
```

The thresholds are illustrative business rules.

### Step 3: Define report generation

```python
def generate_report(
    state: ReportState
) -> dict:

    report = (
        f"Month: {state['month']}\n"
        f"Revenue: {state['revenue']}\n"
        f"Expenses: {state['expenses']}\n"
        f"Profit: {state['profit']}\n"
        f"Profit Margin: "
        f"{state['profit_margin']:.2f}%\n"
        f"Risk: {state['risk_level']}"
    )

    return {
        "report": report
    }
```

### Step 4: Construct the graph

```python
from langgraph.graph import (
    StateGraph,
    START,
    END
)


builder = StateGraph(ReportState)

builder.add_node(
    "retrieve_data",
    retrieve_data
)

builder.add_node(
    "calculate_metrics",
    calculate_metrics
)

builder.add_node(
    "assess_risk",
    assess_risk
)

builder.add_node(
    "generate_report",
    generate_report
)

builder.add_edge(
    START,
    "retrieve_data"
)

builder.add_edge(
    "retrieve_data",
    "calculate_metrics"
)

builder.add_edge(
    "calculate_metrics",
    "assess_risk"
)

builder.add_edge(
    "assess_risk",
    "generate_report"
)

builder.add_edge(
    "generate_report",
    END
)

graph = builder.compile()
```

### Step 5: Execute

```python
result = graph.invoke({
    "month": "2026-11"
})

print(result["report"])
```

Expected output:

```text
Month: 2026-11
Revenue: 5000000
Expenses: 3500000
Profit: 1500000
Profit Margin: 30.00%
Risk: low
```

### Is this an autonomous agent?

No. This example is a deterministic graph-based workflow.

It becomes more agentic when an LLM dynamically determines the next node, required tool or investigation path.

**Using LangGraph does not automatically mean that you have built an AI agent.**

---

## 7.31 Conditional routing in LangGraph

Suppose high-risk business performance requires a detailed investigation.

```text
Calculate Metrics
        ↓
Assess Risk
        ↓
   Risk Level?
   /         \
 High      Low/Medium
  ↓            ↓
Investigate   Standard Report
  ↓            ↓
  └──────┬─────┘
         ↓
    Final Report
```

Define a routing function:

```python
def route_after_risk(
    state: ReportState
):

    if state["risk_level"] == "high":
        return "investigate"

    return "generate_report"
```

Define the investigation node:

```python
def investigate(state: ReportState):

    return {
        "risk_level": "high"
    }
```

During graph construction:

```python
builder.add_node(
    "investigate",
    investigate
)

builder.add_conditional_edges(
    "assess_risk",
    route_after_risk,
    {
        "investigate": "investigate",
        "generate_report": "generate_report"
    }
)

builder.add_edge(
    "investigate",
    "generate_report"
)
```

In this variant, replace the original unconditional edge from `assess_risk` to `generate_report` with the conditional routing.

The investigation node could subsequently invoke an LLM-powered agent with access to authorized business tools.

---

## 7.32 Checkpointing and persistence

Imagine an agent has completed six out of ten operations.

The server crashes.

Without checkpointing:

```text
Restart → Execute all ten operations again
```

With checkpointing:

```text
Restart → Restore saved state → Resume remaining work
```

### Example state checkpoint

```json
{
  "thread_id": "report_2026_11",
  "current_node": "generate_report",
  "completed_nodes": [
    "retrieve_sales",
    "retrieve_expenses",
    "calculate_metrics"
  ],
  "state": {
    "revenue": 5000000,
    "expenses": 3500000,
    "profit": 1500000
  }
}
```

### In-memory checkpointer

```python
from langgraph.checkpoint.memory import InMemorySaver

checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)
```

```python
config = {
    "configurable": {
        "thread_id": "report-101"
    }
}

result = graph.invoke(
    {"month": "2026-11"},
    config=config
)
```

An in-memory checkpointer is suitable for development but will not survive a process restart.

For production, use an appropriate persistent checkpointer.

---

## 7.33 Human-in-the-loop using interrupts

Suppose an agent generates a report that must be approved before external delivery.

```text
Generate Report
      ↓
Pause Execution
      ↓
Display Preview
      ↓
Human Decision
      ↓
Resume Workflow
```

LangGraph interrupts can persist the execution state and allow a workflow to resume after external input is supplied. [GitHub](https://github.com/langchain-ai/docs/blob/main/src/oss/langgraph/interrupts.mdx?utm_source=chatgpt.com)

Conceptual implementation:

```python
from langgraph.types import interrupt


def request_approval(state: ReportState):

    approved = interrupt({
        "message": "Approve the report?",
        "report": state["report"]
    })

    return {
        "approved": approved
    }
```

Resume execution:

```python
from langgraph.types import Command

graph.invoke(
    Command(resume=True),
    config=config
)
```

The state schema would also need an `approved` field, and the graph must include an approval node with conditional routing.

A production application must independently verify that the approving user is authorized.

Also, design interrupted nodes so that replaying them does not duplicate external actions.

---

## 7.34 LangChain vs LangGraph

| LangChain | LangGraph |
|---|---|
| Higher-level LLM application abstractions | Lower-level workflow orchestration |
| Convenient model and tool integrations | Explicit execution graphs |
| Quick agent development | Greater control over execution |
| Suitable for standard agents | Suitable for complex stateful workflows |
| Simplifies common use cases | Supports custom branching and loops |
| Can use LangGraph internally | Can be used independently |

They are complementary technologies rather than mutually exclusive alternatives.

### Which should you learn first?

For your interview:

1. Understand raw Python function calling.
2. Understand the agent execution loop.
3. Build a simple LangChain agent.
4. Build a stateful LangGraph workflow.
5. Add persistence, validation and human approval.

This sequence ensures that you understand the underlying architecture rather than only framework syntax.

---

# Part J: OpenAI Agents SDK

## 7.35 What is the OpenAI Agents SDK?

The OpenAI Agents SDK is a framework for building tool-enabled agents and coordinating agent execution.

Its core capabilities include agent instructions, tools, handoffs, guardrails and execution tracing. [OpenAI GitHub](https://openai.github.io/openai-agents-python/?utm_source=chatgpt.com)

### Basic implementation

```bash
pip install openai-agents
```

```python
import os

from agents import (
    Agent,
    Runner,
    function_tool
)


@function_tool
def get_monthly_revenue(
    month: str
) -> int:
    """Retrieve monthly revenue in INR."""

    data = {
        "2026-10": 4000000,
        "2026-11": 5000000
    }

    if month not in data:
        raise ValueError("Data unavailable")

    return data[month]


agent = Agent(
    name="Business Analytics Agent",

    model=os.environ["OPENAI_MODEL"],

    instructions=(
        "Answer business questions using "
        "verified data from available tools."
    ),

    tools=[
        get_monthly_revenue
    ]
)


result = Runner.run_sync(
    agent,
    "What was November 2026 revenue?",
    max_turns=5
)

print(result.final_output)
```

Expected answer:

```text
November 2026 revenue was ₹50 lakh.
```

### LangGraph vs OpenAI Agents SDK

| LangGraph | OpenAI Agents SDK |
|---|---|
| Explicit graph-oriented architecture | Agent-oriented architecture |
| Fine-grained workflow control | Convenient agent execution |
| Custom state transitions | Built-in agent loop |
| Suitable for complex workflow graphs | Suitable for tool-enabled and delegated agents |
| Persistence through checkpointing | Agent sessions and runtime mechanisms |
| Graph-based routing | Agent handoffs and delegation |

The choice depends on your application's execution requirements.

---

# Part K: Business Automation Platforms

## 7.36 What is n8n?

n8n is a visual workflow automation platform that allows developers to connect different applications, APIs, databases and AI models.

Instead of implementing every integration manually, you can configure interconnected workflow nodes.

### Example: Daily AI-generated sales report

```text
Schedule Trigger
      ↓
PostgreSQL Node
      ↓
Data Transformation Node
      ↓
AI Analysis Node
      ↓
Report Formatting Node
      ↓
Email Node
```

### Example: Invoice processing

```text
New Email Trigger
       ↓
Download Attachment
       ↓
Extract Invoice Text
       ↓
LLM Structured Extraction
       ↓
Validate Invoice
       ↓
Duplicate Check
       ↓
Approval
       ↓
ERP Integration
```

### What is a webhook?

A webhook allows an external system to notify your application when an event occurs.

Example:

```text
Customer submits support ticket
            ↓
CRM sends HTTP request
            ↓
Webhook triggers workflow
            ↓
AI agent classifies ticket
            ↓
Assign appropriate department
```

Unlike periodic polling, webhook-based workflows respond to incoming events.

---

## 7.37 n8n vs Python vs LangGraph

| Feature | n8n | Python | LangGraph |
|---|---|---|---|
| Development style | Visual workflows | Custom code | Graph-based code |
| Integration speed | High | Depends on implementation | Medium to high |
| Custom business logic | Supported | Excellent | Excellent |
| Agent orchestration | Supported | Manual implementation | Strong |
| Testing flexibility | Platform-dependent | Excellent | Excellent |
| Infrastructure control | Deployment-dependent | High | High |
| Suitable for | Business integrations | Custom applications | Stateful agent workflows |

### Interview answer

> For simple business integrations, I would consider a visual automation platform such as n8n to accelerate development. For custom data processing, complex validation and scalable backend services, I would use Python. For stateful agent workflows with dynamic routing, persistence and approval requirements, I would consider LangGraph or a similar framework.

---

# Part L: Scheduling and Autonomous Agent Execution

## 7.38 Can an AI agent run automatically?

Yes, but the LLM itself does not automatically wake up every morning.

You need an external execution mechanism.

```text
Scheduler / Event / Webhook
            ↓
       Trigger Agent
            ↓
       Execute Workflow
            ↓
        Store Results
            ↓
       Notify Stakeholders
```

### Different trigger mechanisms

| Trigger | Example |
|---|---|
| Scheduled | Generate report every morning |
| Event-driven | Process newly uploaded invoice |
| Webhook | Respond to a CRM event |
| Threshold-based | Investigate when revenue drops below target |
| User-triggered | Analyze a selected business report |
| Queue-based | Process pending document extraction tasks |

### Technologies

| Technology | Purpose |
|---|---|
| Cron | Operating system scheduling |
| APScheduler | Python job scheduling |
| Celery Beat | Schedule distributed background tasks |
| AWS EventBridge Scheduler | Managed cloud scheduling |
| SQS | Queue-based execution |
| Redis Streams | Event and task processing |
| Airflow | Scheduled data pipeline orchestration |
| Temporal | Durable workflow execution |

---

## 7.39 Scheduled agent using APScheduler

An illustrative APScheduler 3.x implementation:

```bash
pip install "apscheduler>=3.10,<4"
```

```python
from apscheduler.schedulers.blocking import (
    BlockingScheduler
)


scheduler = BlockingScheduler(
    timezone="Asia/Kolkata"
)


def generate_daily_report():

    result = run_business_agent(
        "Generate yesterday's sales report."
    )

    print(result)


scheduler.add_job(
    generate_daily_report,
    trigger="cron",
    hour=9,
    minute=0,
    max_instances=1,
    coalesce=True
)


scheduler.start()
```

Here, `run_business_agent` represents your agent implementation.

This executes the job daily at 9 AM IST while the scheduler process is running.

For production, you would also need persistent job records, distributed execution control, failure monitoring and protection against duplicate report generation.

---

## 7.40 Event-driven agent architecture

Suppose an organization uploads thousands of invoices.

Instead of processing them synchronously during the upload request:

```text
Invoice Uploaded
       ↓
Store in S3
       ↓
Publish Queue Message
       ↓
Background Worker
       ↓
Extract Invoice
       ↓
Validate Data
       ↓
Agent Handles Exceptions
       ↓
Store Result
       ↓
Notify User
```

This provides asynchronous processing and scalability.

### Queue vs agent

| Queue | Agent |
|---|---|
| Manages pending work | Makes model-guided decisions |
| Handles message delivery | Selects appropriate actions |
| Supports distributed workers | Interacts with tools |
| Does not require AI | Uses an AI model |

An agent framework does not replace a reliable background processing system.

You may need both.

---

# Part M: Agent Production Architecture

## 7.41 Designing a scalable enterprise agent platform

```text
                    React / Streamlit UI
                             ↓
                        FastAPI API
                             ↓
                     Authentication / RBAC
                             ↓
                       Agent Manager
                             ↓
                   Task Queue / Scheduler
                             ↓
                       Agent Worker
                             ↓
               LLM + Planning + Tool Router
                             ↓
         ┌───────────────────┼──────────────────┐
         ↓                   ↓                  ↓
     SQL Tools          Document Tools       API Tools
         ↓                   ↓                  ↓
    PostgreSQL           Knowledge Base      ERP / CRM
         └───────────────────┼──────────────────┘
                             ↓
                     Execution Results
                             ↓
                     Validation Service
                             ↓
                    Human Approval if Needed
                             ↓
                        Report Storage
                             ↓
                   Dashboard / Notification
```

### Supporting infrastructure

| Component | Responsibility |
|---|---|
| PostgreSQL | Persistent execution state |
| Redis | Cache and temporary execution information |
| Redis Streams / SQS | Task distribution |
| S3 | Input documents and generated reports |
| FastAPI | API endpoints |
| WebSockets / SSE | Real-time execution updates |
| LangGraph | Agent and workflow orchestration |
| Pandas | Deterministic data analysis |
| Plotly | Interactive visualization |
| Docker | Deployment consistency |

Your existing Django, FastAPI, Redis Streams, PostgreSQL and LLM streaming experience is highly transferable to this architecture. 

---

## 7.42 Agent execution status

Long-running agents should expose clear execution states.

```python
from enum import Enum


class AgentStatus(str, Enum):

    PENDING = "pending"

    RUNNING = "running"

    WAITING_APPROVAL = "waiting_approval"

    COMPLETED = "completed"

    FAILED = "failed"

    CANCELLED = "cancelled"

    TIMED_OUT = "timed_out"
```

### State transition

```text
PENDING
   ↓
RUNNING ──────────────→ FAILED
   ↓                    CANCELLED
WAITING_APPROVAL        TIMED_OUT
   ↓
RUNNING
   ↓
COMPLETED
```

### Example execution record

```json
{
  "session_id": "agent_session_101",
  "status": "running",
  "objective": "Generate monthly MIS report",
  "current_step": "calculate_metrics",
  "tools_executed": 4,
  "input_tokens": 2500,
  "output_tokens": 800,
  "created_at": "2026-12-11T09:00:00+05:30"
}
```

This enables monitoring, history, cancellation and recovery.

---

## 7.43 Streaming agent progress

For long-running tasks, the frontend should not simply display a loading spinner.

An agent can provide structured execution updates.

```json
{
  "event": "tool_started",
  "tool": "retrieve_sales_data",
  "message": "Retrieving November sales data."
}
```

```json
{
  "event": "tool_completed",
  "tool": "retrieve_sales_data",
  "message": "Sales data retrieved successfully."
}
```

```json
{
  "event": "step_completed",
  "message": "Business KPIs calculated."
}
```

```json
{
  "event": "approval_required",
  "message": "Management report is ready for review."
}
```

### Possible event types

| Event | Purpose |
|---|---|
| `agent_started` | Execution began |
| `planning_completed` | Plan generated |
| `tool_started` | Tool invocation began |
| `tool_completed` | Tool invocation succeeded |
| `tool_failed` | Tool execution failed |
| `step_completed` | Workflow stage completed |
| `approval_required` | Human input required |
| `report_generated` | Artifact created |
| `agent_completed` | Objective completed |
| `agent_failed` | Execution terminated with failure |

You can stream these through SSE or WebSockets.

This is similar to the streaming and session-status concepts you already use in your Interact application.

---

# Part N: Agent Guardrails and Security

## 7.44 What are guardrails?

Guardrails are controls that restrict an agent's behavior to acceptable operations.

They help prevent unauthorized actions, invalid outputs, excessive resource consumption and unsafe business decisions.

### Types of guardrails

| Guardrail | Purpose |
|---|---|
| Input validation | Validate user requests |
| Output validation | Validate generated content |
| Tool authorization | Restrict available actions |
| Argument validation | Validate tool parameters |
| Data filtering | Prevent unauthorized disclosure |
| Cost limits | Prevent excessive spending |
| Iteration limits | Prevent infinite execution |
| Timeouts | Limit execution duration |
| Approval policies | Require human review |
| Network restrictions | Control external destinations |
| Sandbox | Isolate code execution |

Guardrails should be enforced at the relevant execution boundary, especially before sensitive tool calls. Agent-level input and output checks alone are not sufficient for every intermediate operation. [OpenAI GitHub](https://openai.github.io/openai-agents-python/guardrails/?utm_source=chatgpt.com)

---

## 7.45 Preventing runaway agents

A runaway agent repeatedly performs operations without making meaningful progress.

Example:

```text
Search Document
      ↓
No Result
      ↓
Search Again
      ↓
No Result
      ↓
Search Again
```

### Recommended execution limits

```python
MAX_ITERATIONS = 10

MAX_TOOL_CALLS = 20

MAX_EXECUTION_SECONDS = 120

MAX_TOTAL_TOKENS = 20000
```

These are illustrative configuration values, not universal defaults.

### Repeated-call detection

```python
import json


executed_calls = set()


def is_repeated_call(
    tool_name,
    arguments
):

    signature = (
        tool_name,
        json.dumps(
            arguments,
            sort_keys=True
        )
    )

    if signature in executed_calls:
        return True

    executed_calls.add(signature)

    return False
```

In production, repeated calls may occasionally be legitimate, especially when external information changes. Use this mechanism as part of a broader loop-detection policy.

---

## 7.46 Agent security risks

| Risk | Example | Protection |
|---|---|---|
| Prompt injection | Malicious invoice instructs agent to disclose data | Treat documents as untrusted |
| Excessive agency | Agent modifies records unnecessarily | Restrict write permissions |
| Data leakage | Agent sends confidential report externally | Destination validation |
| Tool poisoning | Misleading or malicious tool description | Trusted tool registration |
| Unauthorized access | Agent retrieves another tenant's records | Tenant isolation |
| Infinite loops | Agent repeatedly calls failing tool | Execution limits |
| Duplicate actions | Agent sends email twice | Idempotency |
| Incorrect decisions | Agent approves invalid invoice | Human approval |
| Cost explosion | Agent executes hundreds of LLM calls | Cost budgets |
| Code execution risk | Agent executes arbitrary generated code | Sandboxing |

---

## 7.47 Levels of autonomy

A useful way to design agent permissions is to define autonomy levels.

The following is an illustrative business policy rather than a universal industry standard.

| Level | Autonomy | Example |
|---|---|---|
| Level 0 | Informational only | Explain business metrics |
| Level 1 | Retrieve information | Read sales database |
| Level 2 | Prepare actions | Draft report or email |
| Level 3 | Execute with approval | Send approved report |
| Level 4 | Execute predefined low-risk actions independently | Categorize support tickets |
| Level 5 | Broad autonomous execution | Generally requires extensive governance |

For most enterprise applications, autonomy should be assigned per operation rather than giving an entire agent unrestricted privileges.

An agent might independently retrieve sales figures but require approval before sending them outside the organization.

---

# Part O: Agent Observability and Evaluation

## 7.48 What is agent observability?

Agent observability means understanding what happened during an agent execution.

A traditional LLM application might contain one API request.

An agent may contain:

```text
1 Planning Call
5 Tool Executions
3 Model Calls
1 Evaluation Call
2 Retry Attempts
1 Final Response
```

Without proper monitoring, debugging failures becomes difficult.

### What should be logged?

| Information | Purpose |
|---|---|
| Execution ID | Identify the agent run |
| User or tenant ID | Authorized execution scope |
| Selected tools | Understand execution decisions |
| Validated arguments | Debug tool execution |
| Tool results | Inspect observations |
| Model configuration | Compare performance |
| Token consumption | Monitor cost |
| Execution duration | Identify latency |
| Error details | Diagnose failures |
| Approval records | Audit sensitive actions |
| Final outcome | Measure task completion |

Sensitive arguments, credentials and confidential document content should be redacted or omitted from logs where appropriate.

---

## 7.49 What is tracing?

Tracing records the relationship between individual operations within an agent execution.

```text
Trace: monthly_report_101
│
├── Span: Understand Objective
│
├── Span: Retrieve Sales
│   └── PostgreSQL Query
│
├── Span: Retrieve Expenses
│   └── ERP API
│
├── Span: Calculate Metrics
│
├── Span: Generate Report
│   └── LLM Request
│
└── Span: Validate Report
```

### Common observability tools

| Tool | Purpose |
|---|---|
| LangSmith | LLM and agent tracing and evaluation |
| Langfuse | LLM observability and evaluation |
| OpenTelemetry | Distributed application tracing |
| Phoenix | AI observability and evaluation |
| Prometheus | Metrics collection |
| Grafana | Monitoring dashboards |
| OpenAI Agents SDK tracing | Agent execution traces |

---

## 7.50 How do you evaluate an AI agent?

Evaluating an agent requires more than checking whether its final answer sounds correct.

You must evaluate the execution trajectory and final outcome.

| Metric | Meaning |
|---|---|
| Task success rate | Percentage of objectives completed correctly |
| Tool selection accuracy | Whether appropriate tools were selected |
| Argument accuracy | Whether generated tool parameters were correct |
| Tool execution success rate | Percentage of successful tool operations |
| Plan quality | Whether the plan is feasible and complete |
| Average tool calls | Number of operations per task |
| Unnecessary calls | Operations that did not contribute |
| Recovery rate | Ability to recover from permitted failures |
| Average execution time | End-to-end latency |
| Cost per task | Total execution cost |
| Human intervention rate | Percentage requiring human review |
| Safety violation rate | Frequency of policy violations |
| Groundedness | Whether conclusions are supported by evidence |

### Example evaluation

The following is a hypothetical comparison.

| Configuration | Task success | Average cost | Average latency |
|---|---:|---:|---:|
| Single ReAct agent | 80% | ₹2 | 8 sec |
| Plan-and-Execute | 88% | ₹4 | 14 sec |
| Agent with validation | 94% | ₹5 | 18 sec |
| Multi-agent system | 95% | ₹12 | 32 sec |

The most complex architecture is not necessarily the best.

If the business requires at least 93% task success, the agent with validation may provide a better cost-performance balance than the multi-agent system.

---

# Part P: Build an AI Business Automation Agent from Scratch

## 7.51 Project: Autonomous Business Performance Analyst

This would be an excellent second interview project alongside OfflineLM.

OfflineLM demonstrates LLM deployment, local inference, model management and privacy-focused application development.

The Business Performance Analyst would demonstrate Python automation, agents, data processing, dashboards and MIS reporting—all directly relevant to this job description. 

## Project objective

Build an AI-powered business analytics application that can:

| Feature | Description |
|---|---|
| Data ingestion | Upload CSV and Excel files |
| Database integration | Connect to PostgreSQL |
| Data cleaning | Handle missing and invalid values |
| KPI calculation | Calculate revenue, profit and growth |
| Natural-language analytics | Ask questions about business data |
| Anomaly detection | Identify unusual changes |
| AI investigation | Dynamically investigate detected anomalies |
| Interactive dashboards | Visualize business performance |
| Report generation | Generate management reports |
| Scheduling | Generate recurring reports |
| Notifications | Prepare or send approved alerts |
| Execution history | Track agent actions |
| Human approval | Review sensitive external actions |

---

## 7.52 Sample business dataset

```python
import pandas as pd


df = pd.DataFrame({
    "month": [
        "2026-08",
        "2026-09",
        "2026-10",
        "2026-11"
    ],

    "revenue": [
        4000000,
        4500000,
        5000000,
        3500000
    ],

    "expenses": [
        2500000,
        2800000,
        3000000,
        3100000
    ],

    "target": [
        4500000,
        4800000,
        5200000,
        5500000
    ]
})
```

### Business metrics

```python
df["profit"] = (
    df["revenue"] - df["expenses"]
)

df["profit_margin"] = (
    df["profit"] / df["revenue"] * 100
).round(2)

df["revenue_growth"] = (
    df["revenue"].pct_change() * 100
).round(2)

df["target_achievement"] = (
    df["revenue"] / df["target"] * 100
).round(2)
```

| Month | Revenue | Profit | Margin | Target achieved |
|---|---:|---:|---:|---:|
| August | ₹40 lakh | ₹15 lakh | 37.50% | 88.89% |
| September | ₹45 lakh | ₹17 lakh | 37.78% | 93.75% |
| October | ₹50 lakh | ₹20 lakh | 40.00% | 96.15% |
| November | ₹35 lakh | ₹4 lakh | 11.43% | 63.64% |

---

## 7.53 Define analytics tools

```python
from langchain.tools import tool


@tool
def get_monthly_metrics(
    month: str
) -> dict:
    """Retrieve verified metrics for a YYYY-MM month."""

    rows = df[df["month"] == month]

    if rows.empty:

        return {
            "error": "Month not available"
        }

    # Pandas converts unavailable numerical values to null.
    import json

    return json.loads(
        rows.to_json(orient="records")
    )[0]
```

```python
@tool
def compare_months(
    previous_month: str,
    current_month: str
) -> dict:
    """Compare revenue and profit between two months."""

    previous = df[
        df["month"] == previous_month
    ]

    current = df[
        df["month"] == current_month
    ]

    if previous.empty or current.empty:

        return {
            "error": "Required month unavailable"
        }

    p = previous.iloc[0]

    c = current.iloc[0]

    revenue_growth = (
        (c["revenue"] - p["revenue"])
        / p["revenue"] * 100
        if p["revenue"] else None
    )

    profit_growth = (
        (c["profit"] - p["profit"])
        / p["profit"] * 100
        if p["profit"] > 0 else None
    )

    return {
        "previous_month": previous_month,

        "current_month": current_month,

        "revenue_growth_pct": (
            float(revenue_growth)
            if revenue_growth is not None
            else None
        ),

        "profit_growth_pct": (
            float(profit_growth)
            if profit_growth is not None
            else None
        )
    }
```

---

## 7.54 Add anomaly detection

```python
@tool
def detect_anomalies(
    month: str
) -> dict:
    """Identify performance issues using business thresholds."""

    rows = df[df["month"] == month]

    if rows.empty:
        return {
            "error": "Month not available"
        }

    row = rows.iloc[0]

    findings = []

    if row["revenue_growth"] < -10:

        findings.append({
            "metric": "revenue_growth",
            "value": float(
                row["revenue_growth"]
            ),
            "severity": "high",
            "reason": "Revenue declined by more than 10%."
        })

    if row["profit_margin"] < 15:

        findings.append({
            "metric": "profit_margin",
            "value": float(
                row["profit_margin"]
            ),
            "severity": "high",
            "reason": "Profit margin is below 15%."
        })

    if row["target_achievement"] < 80:

        findings.append({
            "metric": "target_achievement",
            "value": float(
                row["target_achievement"]
            ),
            "severity": "high",
            "reason": "Target achievement is below 80%."
        })

    return {
        "month": month,
        "findings": findings
    }
```

This is rule-based anomaly detection. Later, we can implement statistical methods and machine learning-based anomaly detection.

---

## 7.55 Define agent instructions

```python
SYSTEM_PROMPT = """
You are an enterprise Business Performance Analyst.

Your objective is to investigate business performance
using verified company data.

Instructions:

1. Determine which information is required.
2. Use available tools to retrieve verified metrics.
3. Compare business periods when relevant.
4. Identify anomalies using the anomaly detection tool.
5. Explain significant changes.
6. Recommend actionable investigation areas.

Rules:

- Never invent business data.
- Never perform critical calculations yourself when
  deterministic calculation tools are available.
- Distinguish observations from possible explanations.
- Do not claim causation without supporting information.
- If required information is missing, explicitly state it.
- Do not perform unauthorized external actions.

Final report must contain:

- Executive summary
- Key performance metrics
- Significant findings
- Business risks
- Recommended next steps
- Missing information
"""
```

---

## 7.56 Create the agent

```python
import os

from langchain.agents import create_agent
from langchain_anthropic import ChatAnthropic


model = ChatAnthropic(
    model=os.environ["ANTHROPIC_MODEL"]
)


agent = create_agent(
    model=model,

    tools=[
        get_monthly_metrics,
        compare_months,
        detect_anomalies
    ],

    system_prompt=SYSTEM_PROMPT
)
```

Execute:

```python
result = agent.invoke(
    {
        "messages": [
            {
                "role": "user",
                "content": (
                    "Investigate November business "
                    "performance and compare it "
                    "with October 2026."
                )
            }
        ]
    },
    config={
        "recursion_limit": 20
    }
)

print(result["messages"][-1].content)
```

### Expected agent behavior

```text
Agent Started
      ↓
Retrieve November Metrics
      ↓
Compare October and November
      ↓
Detect November Anomalies
      ↓
Evaluate Available Information
      ↓
Generate Management Report
```

### Expected report

**Executive Summary**

November experienced a significant decline in revenue and profitability. Revenue decreased from ₹50 lakh to ₹35 lakh, while profit decreased from ₹20 lakh to ₹4 lakh.

| Metric | October | November | Change |
|---|---:|---:|---:|
| Revenue | ₹50 lakh | ₹35 lakh | -30% |
| Expenses | ₹30 lakh | ₹31 lakh | +3.33% |
| Profit | ₹20 lakh | ₹4 lakh | -80% |
| Profit margin | 40% | 11.43% | -28.57 percentage points |
| Target achievement | 96.15% | 63.64% | -32.51 percentage points |

**Identified risks:** Revenue decline, declining profitability and significant underachievement of business targets.

**Recommendations:** Investigate regional sales performance, product-level revenue, customer acquisition, inventory availability and operating expense categories.

**Missing information:** The supplied dataset does not establish why revenue declined. Additional business data is required to determine the underlying causes.

This is the kind of demonstration that connects AI agents with actual management decision-making.

---

# Part Q: Agent Architecture Interview Questions

## Q1. What is an AI agent?

An AI agent is a software system that uses an AI model to make decisions, interact with external systems through tools and perform actions toward a defined objective.

## Q2. What are the main components of an AI agent?

An agent typically consists of an LLM, tools, an execution controller, task state, instructions, memory where required, validation mechanisms and completion conditions.

## Q3. What is the difference between an LLM and an AI agent?

An LLM generates predictions or responses. An agent combines the model with an execution mechanism and external capabilities to perform tasks and adapt its actions based on observations.

## Q4. What is the difference between an AI agent and agentic AI?

An AI agent is an individual software component capable of model-guided actions. Agentic AI is the broader approach of building systems that exhibit goal-directed, adaptive and potentially autonomous behavior.

## Q5. What is a ReAct agent?

A ReAct agent combines model-guided decisions with tool execution and observations in an iterative loop until the objective is completed or an execution limit is reached.

## Q6. What is a Plan-and-Execute agent?

It separates task planning from execution. The planner creates a structured sequence of tasks, and the executor performs those tasks, potentially replanning when required.

## Q7. What is the difference between workflow automation and AI agents?

Workflow automation follows predefined execution paths. AI agents dynamically determine actions based on the objective, context and intermediate results.

## Q8. When should you avoid using an AI agent?

When the task is predictable, follows stable business rules or can be reliably implemented with deterministic Python or SQL logic. An agent would introduce unnecessary cost and uncertainty.

## Q9. What is agent state?

Agent state represents the current execution context, including intermediate results, completed tasks, pending tasks, execution status and other information required to resume or coordinate execution.

## Q10. What is agent memory?

Agent memory stores and retrieves information across execution steps or sessions, allowing the application to use relevant historical context without modifying the model weights.

## Q11. What is LangGraph?

LangGraph is a graph-based orchestration framework for building stateful AI agents and workflows with conditional execution, persistence, streaming and human intervention.

## Q12. What is the difference between LangChain and LangGraph?

LangChain provides higher-level abstractions for model integrations, tools and agents. LangGraph provides explicit graph-based control over stateful execution, branching, loops and persistence.

## Q13. Can we build agents without frameworks?

Yes. An agent can be implemented using Python, an LLM API, structured tool definitions, an execution loop, state management and validation.

## Q14. How do you prevent infinite agent loops?

I would enforce iteration limits, execution timeouts, tool-call budgets, repeated-action detection, cost limits and explicit completion criteria.

## Q15. What is checkpointing?

Checkpointing persists execution state so that a workflow can resume from a known execution boundary after interruption or failure.

## Q16. What is human-in-the-loop?

Human-in-the-loop introduces authorized human review or approval at important execution stages, particularly before sensitive or irreversible operations.

## Q17. How would you deploy an agent that generates daily reports?

I would use a scheduler to trigger a background job, retrieve business data using Python or SQL, calculate verified KPIs, generate AI-powered insights, validate the report and deliver it according to the organization's approval policy.

## Q18. How do you reduce agent execution costs?

I would use deterministic workflows for predictable tasks, route simpler requests to smaller models, restrict unnecessary tools, cache verified results, parallelize independent operations and limit execution iterations.

## Q19. How do you secure an AI agent?

I would enforce backend authentication and authorization, least-privilege access, schema validation, tool restrictions, tenant isolation, execution budgets, audit logging and approval for sensitive actions.

## Q20. How do you evaluate an AI agent?

I would measure task completion, tool selection accuracy, argument accuracy, execution reliability, cost, latency, groundedness, recovery behavior and compliance with business policies.

## Q21. Can an AI agent execute tasks when no user is interacting with it?

Yes, when an external scheduler, queue or event-driven system triggers its execution. The model itself does not independently remain active between requests.

## Q22. What is an agent harness?

An agent harness is the surrounding runtime infrastructure that enables a model to operate as an agent.

It manages responsibilities such as tool execution, context, state, permissions, persistence, errors and execution limits.

```text
Agent Harness
      │
      ├── LLM
      ├── Tool Executor
      ├── Context Manager
      ├── State Manager
      ├── Approval Manager
      └── Execution Controller
```

## Q23. What is the difference between an agent, a tool, a skill and MCP?

| Concept | Responsibility |
|---|---|
| Agent | Decides what actions to perform |
| Tool | Performs a specific operation |
| Skill | Provides reusable task-specific instructions or capabilities |
| MCP | Standardizes connections between AI applications and external capabilities |
| Workflow | Coordinates execution steps |
| Harness | Provides the runtime infrastructure |

We will study MCP and skills separately in Topic 10.

## Q24. Is RAG an AI agent?

Not necessarily. Traditional RAG retrieves documents and generates answers through a predetermined pipeline. Agentic RAG allows a model to dynamically choose retrieval actions and determine whether more evidence is required.

## Q25. How do you ensure agent-generated business reports are accurate?

I would calculate KPIs using Python or SQL, retrieve information from authorized sources, validate outputs against schemas and source data, distinguish hypotheses from facts and require human review for critical business decisions.

---

# Part R: Scenario-Based Interview Questions

## Scenario 1: Automate daily management reporting

**Interviewer:**

> Employees spend two hours every morning collecting data from Excel and generating reports. How would you automate this?

**Answer:**

I would first standardize the input data formats and develop a Python ETL pipeline for extracting and validating the data. I would use Pandas or SQL to calculate business KPIs and an LLM to generate management insights.

The workflow would be scheduled to run every morning, generate an Excel or PDF report, update the dashboard and deliver the approved report.

I would use an agent only for exceptions or investigations that require dynamic decision-making.

---

## Scenario 2: Automate invoice processing

```text
Email / Invoice Upload
          ↓
Document Extraction
          ↓
LLM Structured Extraction
          ↓
Schema Validation
          ↓
Purchase Order Verification
          ↓
Duplicate Invoice Check
          ↓
Approval
          ↓
ERP Update
```

Use deterministic validation for invoice totals, tax values, vendor identity and duplicate detection.

The AI agent can handle ambiguous documents, missing fields and exception investigation.

---

## Scenario 3: Automate customer support

```text
Customer Email
      ↓
Classify Intent
      ↓
Retrieve Customer Information
      ↓
Retrieve Relevant Policy
      ↓
Determine Permitted Resolution
      ↓
Draft Response
      ↓
Approval if Required
      ↓
Send Response
```

The agent should not independently issue unauthorized refunds, modify subscriptions or disclose confidential customer information.

---

## Scenario 4: Build an agent that investigates operational anomalies

```text
Scheduled Data Collection
          ↓
Calculate Operational KPIs
          ↓
Detect Anomaly
          ↓
Investigation Agent
          ↓
Retrieve Related Metrics
          ↓
Identify Potential Contributors
          ↓
Validate Evidence
          ↓
Create Incident Report
```

The investigation agent can choose additional tools depending on which metric triggered the anomaly.

---

## Scenario 5: The agent works in development but fails in production

I would investigate differences in data quality, tool availability, network latency, permissions, model configuration and user request complexity.

I would inspect execution traces, reproduce the failure, add regression tests, improve validation and introduce monitoring and fallback strategies.

---

## Scenario 6: The agent takes five minutes to answer a simple question

I would check whether the agent is performing unnecessary planning, retrieving excessive context, making repeated tool calls or using a model that is too large for the task.

Simple factual questions should be routed to a shorter execution path.

---

## Scenario 7: The agent must process 100,000 documents overnight

I would not implement the entire workload as one large autonomous agent execution.

Instead, I would use a distributed processing pipeline:

```text
Document Queue
      ↓
Distributed Workers
      ↓
OCR / Extraction
      ↓
LLM Batch Processing
      ↓
Schema Validation
      ↓
Database Storage
      ↓
Failed Records Queue
```

An agent can be used to investigate exceptional failures, while standard document processing remains deterministic.

---

# Part S: How to Explain Your Experience in the Interview

You already have experience with several components required for production agent systems:

| Your existing experience | Agent-related concept |
|---|---|
| Anthropic tool calling | Agent tool execution |
| AWS Bedrock retrieval | Knowledge retrieval |
| FastAPI | Agent backend |
| Django | Authentication and application services |
| Redis Streams | Asynchronous event processing |
| PostgreSQL | Persistent execution state |
| Session management | Agent task tracking |
| Streaming responses | Agent progress updates |
| Batch processing | Large-scale automation |
| Cancellation APIs | Agent execution control |
| Document chunking | Context management |
| Citation extraction | Evidence traceability |

### Suggested interview answer

> My current experience includes developing LLM-powered applications using Python, FastAPI, Django, Anthropic Claude and AWS Bedrock.
>
> I have implemented structured tool calling, document retrieval, asynchronous processing, streaming responses, batch execution and persistent session management.
>
> These components are directly applicable to agentic systems. To build a business automation agent, I would extend this architecture with a model-driven execution loop, authorized business tools, state management, conditional routing, validation and approval mechanisms.
>
> I would also differentiate between predictable automation and tasks that genuinely require dynamic agent decision-making. My objective would be to build reliable automation rather than introduce unnecessary autonomy.

This accurately connects your existing technical experience with the requirements of the role without claiming that you have already built a fully autonomous agent platform. 

---

# Revision Cheat Sheet

| Term | One-line explanation |
|---|---|
| AI Agent | Goal-directed model-powered software system |
| Agentic AI | AI systems exhibiting adaptive, goal-directed behavior |
| Agent Loop | Repeated decision, action and observation |
| ReAct | Combining reasoning-oriented decisions with actions |
| Plan-and-Execute | Generate a plan and execute its tasks |
| Reflection | Evaluate and improve generated output |
| Evaluator-Optimizer | Iteratively generate and evaluate results |
| Routing | Select the appropriate processing component |
| Orchestrator | Coordinates execution across components |
| Worker | Executes a delegated task |
| State | Current execution information |
| Memory | Retained and retrievable context |
| Environment | External systems accessible to the agent |
| Observation | Information returned after an action |
| Agent Harness | Runtime infrastructure surrounding an agent |
| DAG | Directed graph without cycles |
| Replanning | Modify a plan based on new information |
| LangChain | Framework for LLM application development |
| LangGraph | Stateful graph-based orchestration |
| Node | Workflow execution step |
| Edge | Connection between workflow steps |
| Conditional Edge | Dynamic next-step selection |
| Checkpoint | Persisted execution state |
| Interrupt | Pause execution for external input |
| HITL | Human-in-the-loop |
| Webhook | Event-triggered HTTP notification |
| Scheduler | Executes tasks at configured times |
| Guardrails | Controls restricting agent behavior |
| Observability | Understanding system execution |
| Tracing | Recording related execution operations |
| Idempotency | Preventing unintended duplicate effects |
| Task Success Rate | Percentage of objectives completed correctly |
| Agentic RAG | Model-guided retrieval and investigation |
| Excessive Agency | Granting more autonomy or permissions than needed |

---

# What should you prioritize for this interview?

| Concept | Priority |
|---|---|
| AI agent fundamentals | Very High |
| Agent architecture | Very High |
| ReAct agents | Very High |
| Agent execution loops | Very High |
| Agents vs deterministic workflows | Very High |
| Business process automation | Very High |
| Building agents using Python | Very High |
| LangChain | Very High |
| LangGraph | Very High |
| Tool integration | Very High |
| Agent state management | Very High |
| Scheduling and event-driven execution | Very High |
| Human-in-the-loop | Very High |
| Agent security | Very High |
| AI-powered business analytics | Very High |
| n8n | High |
| Plan-and-Execute | High |
| Reflection agents | High |
| Agent evaluation | High |
| Agent observability | High |
| OpenAI Agents SDK | High |
| Durable execution | High |
| Complex multi-agent architectures | High |

### Recommended practical preparation

Build these five implementations before your interview:

| Exercise | What it demonstrates |
|---|---|
| Python agent with three business tools | Function calling and agent loops |
| LangChain business analytics agent | Framework-based agent development |
| LangGraph reporting workflow | State and conditional routing |
| Scheduled daily report generator | Business automation |
| Streamlit AI analytics dashboard | AI, Python and MIS integration |

These exercises collectively address all three categories of responsibilities in the job description.

---

**Preparation progress: 7/48 topics (14.58%)**

| Topic | Status |
|---|---|
| 1. AI, ML, Deep Learning and Generative AI | ✅ Completed |
| 2. LLM Fundamentals and Internal Working | ✅ Completed |
| 3. Tokens, Embeddings, Transformers and Attention | ✅ Completed |
| 4. Prompt Engineering | ✅ Completed |
| 5. Structured Output and Function Calling | ✅ Completed |
| 6. Retrieval-Augmented Generation | ✅ Completed |
| 7. AI Agents and Agentic AI | ✅ Completed |
| 8. Single-Agent and Multi-Agent Systems | Up next |

# Next: Topic 8 — Single-Agent and Multi-Agent Systems

We will cover single-agent architectures, supervisor agents, hierarchical agents, swarm architectures, agent delegation, agent handoffs, agents as tools, shared state, inter-agent communication, A2A protocol, CrewAI, AutoGen, LangGraph multi-agent systems, parallel agents, coordination failures and practical enterprise multi-agent implementations.
