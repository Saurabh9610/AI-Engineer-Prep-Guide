# Topic 8: Single-Agent and Multi-Agent Systems

In the previous topic, we learned how an AI agent uses an LLM, tools, state and an execution loop to accomplish a task.

Now we will explore how multiple AI agents can collaborate, delegate responsibilities, communicate and solve complex business problems.

This topic is particularly useful for interview questions such as:

- How would you design an enterprise AI automation system?
- When would you use multiple agents instead of a single agent?
- How do agents communicate with each other?
- How would you coordinate agents responsible for finance, sales, HR and reporting?
- What is the difference between MCP and A2A?
- How would you prevent conflicting decisions between agents?

# Part A: Single-Agent Systems

## 8.1 What is a single-agent system?

A single-agent system contains one primary decision-making agent responsible for accomplishing an objective.

The agent may have access to multiple tools, databases, APIs and knowledge bases.

### Architecture

```text
               User Request
                     ↓
                 AI Agent
                     ↓
              Tool Selection
                     ↓
 ┌──────────┬────────┼──────────┬──────────┐
 ↓          ↓        ↓          ↓          ↓
Sales     Finance    HR       Search    Reporting
Tool       Tool     Tool       Tool       Tool
 └──────────┴────────┼──────────┴──────────┘
                     ↓
              Analyze Results
                     ↓
                Final Answer
```

### Business example

User asks:

> Generate a monthly business performance report covering sales, expenses and employee productivity.

A single agent can:

1. Retrieve sales data.
2. Retrieve financial expenses.
3. Retrieve employee productivity.
4. Calculate business metrics.
5. Generate management insights.
6. Prepare the final report.

One agent controls the complete execution.

## 8.2 Advantages and disadvantages

| Advantages | Disadvantages |
|---|---|
| Simple architecture | One agent handles many responsibilities |
| Easier debugging | Context can become overloaded |
| Lower coordination overhead | Tool selection becomes harder with many tools |
| Generally lower execution cost | Limited specialization |
| Easier state management | Complex tasks may require many iterations |
| Easier security enforcement | A single decision-making component can become a bottleneck |

### When should you use a single agent?

A single agent is usually the best starting point for internal document assistants, invoice processing, customer support, business analytics, report generation and workflows with manageable complexity.

Having 20 tools does not mean that you need 20 agents.

---

# Part B: Multi-Agent Systems

## 8.3 What is a multi-agent system?

A multi-agent system, or MAS, consists of multiple agents that interact, collaborate or coordinate to accomplish individual or shared objectives.

Each agent may have its own instructions, tools, responsibilities, model, context and execution permissions.

### Layman's example

Imagine a company's management team wants to understand overall business performance.

Instead of assigning the entire task to one employee, management assigns responsibilities to specialized departments.

| Employee | Responsibility |
|---|---|
| Sales analyst | Analyze revenue and sales performance |
| Financial analyst | Analyze expenses and profitability |
| HR analyst | Analyze employee productivity |
| Risk analyst | Identify business risks |
| Reporting specialist | Prepare management report |
| Manager | Coordinate and review everyone's work |

A multi-agent system follows a similar approach.

### Architecture

```text
                     User Objective
                            ↓
                     Supervisor Agent
                            ↓
      ┌───────────────┬─────┴─────┬───────────────┐
      ↓               ↓           ↓               ↓
 Sales Agent     Finance Agent  HR Agent      Risk Agent
      ↓               ↓           ↓               ↓
 Sales Tools     Finance Tools  HR Tools     Risk Tools
      └───────────────┴─────┬─────┴───────────────┘
                            ↓
                     Reporting Agent
                            ↓
                     Validation Agent
                            ↓
                      Final Report
```

Each agent specializes in a particular responsibility.

---

## 8.4 Does every agent require a different LLM?

No.

Multiple agents can use the same underlying model but have different instructions, contexts, tools and permissions.

For example:

```python
sales_agent = {
    "model": "same-llm",
    "role": "Sales Analyst",
    "tools": ["get_sales", "get_regional_sales"]
}

finance_agent = {
    "model": "same-llm",
    "role": "Financial Analyst",
    "tools": ["get_expenses", "calculate_profit"]
}

reporting_agent = {
    "model": "same-llm",
    "role": "Management Report Writer",
    "tools": ["generate_report"]
}
```

These agents can use identical model weights while behaving differently because of their instructions and available capabilities.

Alternatively, different agents can use different models.

| Agent | Suitable model characteristics |
|---|---|
| Router agent | Small, fast and economical |
| Data extraction agent | Reliable structured output |
| Research agent | Strong retrieval and tool usage |
| Financial analysis agent | Strong analytical capabilities |
| Reporting agent | High-quality writing |
| Validation agent | Strong evidence assessment |
| Privacy-sensitive agent | Local or privately deployed model |

This approach is sometimes referred to as **model routing** or a **heterogeneous multi-agent architecture** when different models are used.

---

## 8.5 Single-Agent vs Multi-Agent Systems

| Feature | Single Agent | Multi-Agent |
|---|---|---|
| Decision-making components | One primary agent | Multiple agents |
| Specialization | Limited to one agent's configuration | Individual specialized agents |
| Context management | Centralized | Can be isolated by responsibility |
| Coordination complexity | Low | Higher |
| Debugging | Easier | More complex |
| Cost | Generally lower | Potentially higher |
| Latency | Generally lower | Can be reduced through parallelism |
| Scalability | Suitable for manageable workloads | Suitable for decomposable complex workloads |
| Error isolation | More limited | Can isolate individual agent failures |
| Tool access | One agent's authorized tools | Can vary by agent |
| Best use | Focused applications | Complex collaborative tasks |

### Important interview question

**Are multi-agent systems always better than single-agent systems?**

No. Multiple agents introduce additional communication, orchestration, model calls, state management and failure modes.

I would start with a single-agent architecture and introduce specialized agents only when evaluation shows that task decomposition, context isolation, parallel execution or separate permissions provide measurable benefits.

---

# Part C: Multi-Agent Architecture Patterns

## 8.6 Sequential multi-agent architecture

Agents execute one after another.

```text
Research Agent
       ↓
Analysis Agent
       ↓
Report Writing Agent
       ↓
Validation Agent
       ↓
Final Output
```

### Business example: Contract analysis

| Agent | Responsibility |
|---|---|
| Extraction Agent | Extract parties, clauses and dates |
| Risk Analysis Agent | Identify contractual risks |
| Recommendation Agent | Suggest possible improvements |
| Validation Agent | Verify findings against source clauses |
| Reporting Agent | Generate the final risk report |

### Advantages

Sequential architectures provide clear execution order, predictable dependencies and easier debugging.

### Disadvantages

They can have higher cumulative latency, and errors from earlier stages may propagate through subsequent agents.

This pattern can also be implemented as an ordinary workflow. Multiple sequential LLM calls are not necessarily a genuinely autonomous multi-agent system.

---

## 8.7 Parallel multi-agent architecture

Independent agents execute concurrently.

```text
                       User Request
                             ↓
                       Orchestrator
                             ↓
       ┌─────────────┬───────┴───────┬─────────────┐
       ↓             ↓               ↓             ↓
 Sales Agent    Finance Agent     HR Agent    Support Agent
       ↓             ↓               ↓             ↓
       └─────────────┴───────┬───────┴─────────────┘
                             ↓
                      Consolidation
                             ↓
                       Final Report
```

### Example

Management requests a complete monthly MIS report.

| Agent | Execution time |
|---|---:|
| Sales agent | 5 seconds |
| Finance agent | 8 seconds |
| HR agent | 4 seconds |
| Support agent | 6 seconds |

Sequential execution would take approximately:

\[
5+8+4+6=23\text{ seconds}
\]

Ideal parallel execution would take approximately:

\[
\max(5,8,4,6)=8\text{ seconds}
\]

Actual execution also includes coordination, consolidation and infrastructure overhead.

### Python implementation

```python
import asyncio


async def run_parallel_agents():

    sales, finance, hr = await asyncio.gather(
        run_sales_agent(),
        run_finance_agent(),
        run_hr_agent()
    )

    return {
        "sales": sales,
        "finance": finance,
        "hr": hr
    }
```

This assumes the agent execution functions are asynchronous.

### When should parallel agents be used?

When tasks are independent, can use separate contexts and do not need each other's intermediate results.

---

## 8.8 Supervisor architecture

The supervisor architecture uses a central agent to coordinate specialized worker agents.

```text
                    User Objective
                           ↓
                    Supervisor Agent
                           ↓
                  Determine Required Work
                           ↓
       ┌──────────┬────────┼────────┬──────────┐
       ↓          ↓        ↓        ↓          ↓
    Sales      Finance    HR       Risk     Research
    Agent       Agent    Agent     Agent      Agent
       └──────────┴────────┼────────┴──────────┘
                           ↓
                    Supervisor Agent
                           ↓
                  More Work Required?
                     /            \
                   Yes             No
                    ↓               ↓
                  Repeat       Final Answer
```

### Supervisor responsibilities

The supervisor interprets the objective, chooses relevant workers, delegates tasks, receives results, determines whether additional work is necessary and consolidates the final response.

### Example execution

User asks:

> Investigate why our company's profit declined despite increasing revenue.

| Step | Supervisor decision |
|---|---|
| 1 | Delegate revenue analysis to Sales Agent |
| 2 | Delegate expense analysis to Finance Agent |
| 3 | Identify increased supplier expenditure |
| 4 | Delegate supplier investigation to Procurement Agent |
| 5 | Request supporting evidence |
| 6 | Consolidate findings |
| 7 | Generate management report |

The supervisor does not need to understand every specialized business operation internally. It needs to know which worker is responsible for each capability.

---

## 8.9 Hierarchical multi-agent architecture

In a hierarchical architecture, supervisors can manage other supervisors or groups of agents.

```text
                     Chief Supervisor
                            ↓
           ┌────────────────┴────────────────┐
           ↓                                 ↓
   Financial Supervisor              Operations Supervisor
           ↓                                 ↓
     ┌─────┴─────┐                    ┌──────┴──────┐
     ↓           ↓                    ↓             ↓
 Revenue       Expense             Inventory      Workforce
 Agent         Agent                Agent          Agent
```

### Real-world application

A large enterprise AI platform may contain separate agents for Finance, Legal, Sales, HR, Procurement and Operations.

Each department has its own supervisor and specialized workers.

A top-level supervisor coordinates cross-department requests.

### Advantages and disadvantages

| Advantages | Disadvantages |
|---|---|
| Supports complex task decomposition | Greater coordination overhead |
| Clear departmental responsibilities | Additional model calls |
| Can isolate departmental context | Errors can propagate between levels |
| Supports separate permissions | Difficult debugging |
| Reusable specialized teams | More complex state management |

This architecture is generally appropriate only when the application has genuine organizational or technical complexity.

---

## 8.10 Decentralized or swarm architecture

In a decentralized architecture, agents can delegate responsibilities directly to other agents without requiring a central supervisor for every decision.

```text
              Sales Agent
               ↙       ↘
      Finance Agent ←→ Risk Agent
               ↘       ↙
             Reporting Agent
```

### Example: Customer support

```text
General Support Agent
          ↓
Identifies billing issue
          ↓
Transfers to Billing Agent
          ↓
Identifies payment failure
          ↓
Transfers to Payment Agent
          ↓
Completes resolution
```

### Benefits and risks

| Benefits | Risks |
|---|---|
| Flexible delegation | Circular handoffs |
| Less dependence on central supervisor | Difficult coordination |
| Specialized agents collaborate directly | Unclear ownership |
| Can respond dynamically | Potentially unpredictable execution |

Swarm is a broad architectural concept, not one universally defined agent implementation.

---

## 8.11 Debate and consensus architecture

Multiple agents independently analyze the same problem, compare their conclusions and produce a consolidated result.

```text
                     Business Problem
                            ↓
        ┌───────────────────┼───────────────────┐
        ↓                   ↓                   ↓
     Agent A             Agent B             Agent C
        ↓                   ↓                   ↓
   Conclusion A        Conclusion B        Conclusion C
        └───────────────────┼───────────────────┘
                            ↓
                    Judge / Evaluator
                            ↓
                      Final Conclusion
```

### Example

A company wants to evaluate whether a vendor contract contains significant risks.

| Agent | Focus |
|---|---|
| Financial Agent | Payment and financial obligations |
| Legal Agent | Liability and contractual obligations |
| Compliance Agent | Regulatory requirements |
| Judge Agent | Consolidates findings and identifies conflicts |

Agreement between multiple agents does not guarantee correctness. Agents using similar models and context can make correlated mistakes.

Final conclusions should be validated against authoritative evidence.

---

## 8.12 Architecture comparison

| Architecture | Suitable for |
|---|---|
| Sequential | Document processing and report pipelines |
| Parallel | Independent departmental analysis |
| Supervisor | Dynamic task delegation |
| Hierarchical | Large enterprise systems |
| Decentralized | Specialized support handoffs |
| Debate | Evaluating competing conclusions |
| Evaluator-Optimizer | Iterative quality improvement |
| Hybrid | Complex production business applications |

---

# Part D: Agent Delegation and Handoffs

## 8.13 What is agent delegation?

Delegation occurs when one agent assigns a specific task to another agent and receives its result.

Consider a supervisor agent responsible for business reporting.

```text
Supervisor Agent
       ↓
Delegate: Analyze November revenue
       ↓
Sales Agent
       ↓
Retrieve and analyze data
       ↓
Return findings
       ↓
Supervisor Agent continues execution
```

The supervisor retains control over the overall task.

### Example

```json
{
  "assigned_to": "sales_agent",
  "task": "Compare October and November revenue",
  "constraints": [
    "Use verified sales data",
    "Identify significant changes",
    "Do not invent explanations"
  ],
  "expected_output": {
    "revenue_growth": "number",
    "findings": ["string"]
  }
}
```

The sales agent returns:

```json
{
  "revenue_growth": -30,
  "findings": [
    "November revenue declined by 30% compared with October."
  ]
}
```

The supervisor can then decide whether additional investigation is necessary.

---

## 8.14 What is an agent handoff?

A handoff occurs when one agent transfers active responsibility or conversational control to another agent.

### Example: Customer support

```text
Customer
    ↓
General Support Agent
    ↓
Identifies payment-related complaint
    ↓
Handoff to Billing Agent
    ↓
Billing Agent interacts with customer
    ↓
Resolution
```

Unlike delegation, the original agent does not necessarily remain responsible for generating the final response.

Handoffs are commonly used in conversational applications where different specialists take responsibility for different stages of an interaction. [GitHub](https://github.com/langchain-ai/langgraphjs/blob/main/docs/docs/agents/multi-agent.md?utm_source=chatgpt.com)

## 8.15 Delegation vs Handoff

| Delegation | Handoff |
|---|---|
| Assigns a subtask | Transfers active responsibility |
| Parent agent generally retains control | Receiving agent takes control |
| Worker returns its result | Receiving agent may respond directly |
| Suitable for supervisor architectures | Suitable for conversational routing |
| Example: Analyze financial data | Example: Transfer customer to billing |

### Layman's analogy

**Delegation:** A manager asks an employee to prepare a spreadsheet and return it for review.

**Handoff:** A receptionist transfers your call to the billing department, which continues handling your issue.

---

## 8.16 Agents as tools

An agent can expose another agent as a callable tool.

```text
Supervisor Agent
       │
       ├── ask_sales_agent()
       ├── ask_finance_agent()
       ├── ask_hr_agent()
       └── ask_risk_agent()
```

From the supervisor's perspective, each specialized agent behaves like a tool.

Internally, each specialized agent can have its own LLM, tools and execution loop.

```text
Supervisor
    ↓
ask_finance_agent()
    ↓
Finance Agent
    ├── get_expenses()
    ├── get_revenue()
    └── calculate_profit()
    ↓
Return consolidated findings
    ↓
Supervisor
```

This pattern is useful for context isolation and modular development. LangChain's documented subagent architecture uses this general approach. [langchain-ai.github.io](https://langchain-ai.github.io/langgraph/tutorials/multi_agent/hierarchical_agent_teams/?utm_source=chatgpt.com)

### Ordinary tool vs Agent as a tool

| Ordinary tool | Agent as a tool |
|---|---|
| Performs a specific operation | Solves a broader delegated objective |
| Generally deterministic | Can make model-guided decisions |
| Example: Calculate profit | Example: Investigate declining profitability |
| Usually one execution | May involve multiple internal calls |
| Predictable cost | Potentially variable cost |

---

# Part E: Inter-Agent Communication

## 8.17 How do AI agents communicate?

AI agents can communicate through function calls, structured messages, shared state, databases, message queues, REST APIs, event streams or standardized protocols such as A2A.

### Natural-language communication

```text
Supervisor:
Analyze the company's November financial performance.

Finance Agent:
Profit declined by 80%, primarily reflecting the
combination of lower revenue and higher expenses.
```

Natural language is flexible but can be difficult to validate and process automatically.

### Structured communication

```json
{
  "sender": "finance_agent",
  "recipient": "supervisor_agent",
  "task_id": "task_101",
  "status": "completed",
  "result": {
    "profit_growth_pct": -80,
    "revenue_growth_pct": -30,
    "expense_growth_pct": 3.33
  }
}
```

Structured communication is generally preferable for business-critical information.

---

## 8.18 Designing an agent message schema

```python
from typing import Literal
from pydantic import BaseModel, Field
from uuid import uuid4


class AgentMessage(BaseModel):

    message_id: str = Field(
        default_factory=lambda: str(uuid4())
    )

    task_id: str

    sender: str

    recipient: str

    message_type: Literal[
        "task",
        "result",
        "error",
        "status",
        "approval"
    ]

    payload: dict
```

Example:

```python
message = AgentMessage(
    task_id="report_101",
    sender="supervisor",
    recipient="finance_agent",
    message_type="task",
    payload={
        "objective": "Calculate November profit"
    }
)

print(message.model_dump_json())
```

### Why use structured messages?

| Benefit | Description |
|---|---|
| Validation | Reject malformed messages |
| Traceability | Identify sender and recipient |
| Debugging | Track task execution |
| Reliability | Associate results with the correct task |
| Persistence | Store execution messages |
| Security | Apply communication policies |

For production systems, define more specific payload schemas rather than accepting unrestricted dictionaries for every message type.

---

## 8.19 Shared state vs isolated state

### Shared state

All participating agents can access a common execution state.

```text
Sales Agent ───────┐
                   │
Finance Agent ─────┼── Shared State
                   │
Reporting Agent ───┘
```

Example:

```python
shared_state = {
    "revenue": 5000000,
    "expenses": 3500000,
    "profit": 1500000,
    "sales_analysis": None,
    "financial_analysis": None,
    "report": None
}
```

### Isolated state

Each agent maintains its own context and execution state.

```text
Sales Agent
    ↓
Sales Context

Finance Agent
    ↓
Finance Context

Reporting Agent
    ↓
Reporting Context
```

Only relevant results are transferred between agents.

### Comparison

| Shared state | Isolated state |
|---|---|
| Easier collaboration | Better context isolation |
| Less message duplication | Better separation of responsibilities |
| Potential concurrent update conflicts | Requires explicit communication |
| Easier access to intermediate data | Can reduce unnecessary context |
| Greater data exposure if uncontrolled | Supports fine-grained permissions |

Production systems often use a combination: isolated working contexts and a shared, validated task state.

---

## 8.20 What is the blackboard architecture?

The blackboard pattern uses a shared workspace where different specialized components contribute information.

```text
Sales Agent ───────────→ Blackboard
Finance Agent ─────────→ Blackboard
HR Agent ──────────────→ Blackboard
Risk Agent ────────────→ Blackboard
                             ↓
                      Reporting Agent
```

Example shared workspace:

```json
{
  "sales_findings": {
    "revenue_growth": -30
  },
  "finance_findings": {
    "profit_growth": -80
  },
  "risk_findings": {
    "risk_level": "high"
  },
  "completed_agents": [
    "sales",
    "finance",
    "risk"
  ]
}
```

The reporting agent reads the consolidated workspace and prepares the final report.

A practical implementation could use PostgreSQL for durable state and Redis for temporary coordination.

---

# Part F: Agent-to-Agent Protocol (A2A)

## 8.21 What is A2A?

A2A stands for **Agent2Agent Protocol**.

It is an open protocol designed to enable independently developed AI agents to discover, communicate and collaborate with each other.

Suppose a company has:

| Agent | Implementation |
|---|---|
| Finance Agent | LangGraph |
| HR Agent | CrewAI |
| Legal Agent | Custom Python |
| Procurement Agent | Separate vendor platform |

Without a shared communication protocol, developers may need to build custom integrations between these systems.

A2A provides standardized mechanisms for agent discovery, task delegation, message exchange and result delivery. [GitHub](https://github.com/a2aproject/A2A/blob/main/docs/topics/a2a-and-mcp.md?utm_source=chatgpt.com)

### Layman's analogy

REST APIs allow independently developed applications to communicate.

A2A addresses communication between independently developed agents, including delegation of potentially long-running tasks.

---

## 8.22 A2A architecture

```text
                   Business Agent
                          ↓
                    Discover Agent
                          ↓
                     Agent Card
                          ↓
                     Submit Task
                          ↓
                    Remote Agent
                          ↓
              Remote Agent Uses Tools
                          ↓
                   Task Execution
                          ↓
                 Result / Artifact
                          ↓
                    Business Agent
```

The calling agent does not need to know the remote agent's internal prompts, tools, model or implementation framework.

---

## 8.23 Important A2A concepts

| Component | Meaning |
|---|---|
| Agent Card | Metadata describing an agent and its capabilities |
| Agent Skill | A capability advertised by an agent |
| Client agent | Agent or application requesting work |
| Remote agent | Agent receiving the request |
| Task | Unit of delegated work |
| Message | Communication between participants |
| Part | Individual content component within a message or artifact |
| Artifact | Output generated during task execution |
| Task state | Current execution status |
| Streaming | Incremental delivery of updates or results |
| Push notification | Mechanism for delivering asynchronous updates |

### Agent Card

An Agent Card describes an agent's identity, available capabilities, communication interfaces and authentication requirements.

Conceptually, it may contain information like this:

```json
{
  "name": "Financial Analysis Agent",
  "description": "Analyzes company revenue and expenses",
  "skills": [
    {
      "id": "profitability_analysis",
      "name": "Profitability Analysis",
      "description": "Analyzes financial performance"
    }
  ]
}
```

This is a simplified illustration, not a complete protocol-compliant Agent Card.

### Example delegated task

```json
{
  "task": "Analyze November profitability",
  "parameters": {
    "month": "2026-11",
    "currency": "INR"
  }
}
```

### Example result

```json
{
  "status": "completed",
  "artifact": {
    "revenue": 5000000,
    "expenses": 3500000,
    "profit": 1500000
  }
}
```

The exact wire format depends on the A2A specification version and protocol binding.

---

## 8.24 MCP vs A2A

This is a **high-priority interview question**.

### MCP — Model Context Protocol

MCP standardizes how AI applications connect to external tools, resources and prompts.

```text
AI Application
       ↓
MCP Server
       ├── Database Tools
       ├── Files
       ├── APIs
       └── Business Operations
```

### A2A — Agent2Agent Protocol

A2A standardizes higher-level collaboration and task-oriented communication between independent agents.

```text
Supervisor Agent
       ↓
A2A
       ↓
Financial Analysis Agent
       ↓
Its own internal tools and execution process
```

### Comparison

| Feature | MCP | A2A |
|---|---|---|
| Full form | Model Context Protocol | Agent2Agent Protocol |
| Main purpose | Access external capabilities | Collaborate with independent agents |
| Typical interaction | AI application to tool or resource | Agent to agent |
| Primary abstraction | Tools, resources and prompts | Messages, tasks and artifacts |
| Discovery | Server capabilities | Agent capabilities and skills |
| Example | Retrieve sales records | Delegate sales investigation |
| Internal implementation | Exposed capability contract | Remote agent can remain opaque |

The distinction is primarily architectural. A remote agent can also be exposed as an MCP tool, and MCP supports task-oriented mechanisms through extensions. The protocols can complement each other rather than compete. [GitHub](https://github.com/a2aproject/A2A/blob/main/docs/topics/a2a-and-mcp.md?utm_source=chatgpt.com)

---

## 8.25 Can MCP and A2A work together?

Yes.

Consider the following enterprise architecture:

```text
                    User
                      ↓
               Supervisor Agent
                      ↓
                     A2A
           ┌──────────┴──────────┐
           ↓                     ↓
     Finance Agent          Legal Agent
           ↓                     ↓
          MCP                   MCP
           ↓                     ↓
      ERP / Database       Document Search
           └──────────┬──────────┘
                      ↓
               Consolidated Report
```

The supervisor delegates tasks to independent agents using A2A.

Those agents access their underlying tools and data sources using MCP.

### Interview answer

> MCP primarily standardizes access to tools and context, whereas A2A standardizes collaboration between independent agents. I can use A2A to delegate a financial investigation to a finance agent, while that finance agent uses MCP to access company databases and business APIs.

We will cover MCP in much more detail in Topic 10.

---

# Part G: Build a Multi-Agent System Using Python

## 8.26 Business problem

Build a multi-agent reporting system that analyzes sales, finance and employee productivity and generates a consolidated monthly MIS report.

### Business data

```python
BUSINESS_DATA = {

    "sales": {
        "october": 5000000,
        "november": 3500000
    },

    "finance": {
        "october_expenses": 3000000,
        "november_expenses": 3100000
    },

    "hr": {
        "employees": 100,
        "tasks_completed": 850,
        "tasks_target": 1000
    }
}
```

---

## 8.27 Implement specialized workers

### Sales worker

```python
def sales_worker():

    october = BUSINESS_DATA["sales"]["october"]

    november = BUSINESS_DATA["sales"]["november"]

    growth = (
        (november - october)
        / october
    ) * 100

    return {
        "department": "sales",
        "revenue": november,
        "revenue_growth_pct": round(growth, 2)
    }
```

### Finance worker

```python
def finance_worker():

    revenue = BUSINESS_DATA["sales"]["november"]

    expenses = BUSINESS_DATA["finance"][
        "november_expenses"
    ]

    profit = revenue - expenses

    return {
        "department": "finance",
        "revenue": revenue,
        "expenses": expenses,
        "profit": profit,
        "profit_margin_pct": round(
            profit / revenue * 100, 2
        )
    }
```

### HR worker

```python
def hr_worker():

    hr = BUSINESS_DATA["hr"]

    productivity = (
        hr["tasks_completed"]
        / hr["tasks_target"]
    ) * 100

    return {
        "department": "hr",
        "employees": hr["employees"],
        "productivity_pct": productivity
    }
```

---

## 8.28 Execute workers concurrently

```python
import asyncio


async def supervisor():

    sales, finance, hr = await asyncio.gather(

        asyncio.to_thread(sales_worker),

        asyncio.to_thread(finance_worker),

        asyncio.to_thread(hr_worker)
    )

    return {
        "sales": sales,
        "finance": finance,
        "hr": hr
    }


results = asyncio.run(supervisor())

print(results)
```

Expected output:

```json
{
  "sales": {
    "department": "sales",
    "revenue": 3500000,
    "revenue_growth_pct": -30.0
  },
  "finance": {
    "department": "finance",
    "revenue": 3500000,
    "expenses": 3100000,
    "profit": 400000,
    "profit_margin_pct": 11.43
  },
  "hr": {
    "department": "hr",
    "employees": 100,
    "productivity_pct": 85.0
  }
}
```

These small calculations do not actually benefit from thread-based concurrency. The example demonstrates the orchestration pattern, which becomes useful when workers perform blocking network or database operations.

### Is this a multi-agent system?

Strictly speaking, this is currently a **multi-worker deterministic workflow**.

The workers do not independently make model-guided decisions.

To make it agentic, we can add LLM-powered workers that dynamically select tools and a supervisor that decides which workers to invoke.

This distinction is important during interviews.

---

# Part H: Build a Multi-Agent System Using LangChain and LangGraph

## 8.29 Supervisor with specialized subagents

We will create three agents:

| Agent | Responsibility |
|---|---|
| Sales Agent | Investigate revenue and sales trends |
| Finance Agent | Investigate expenses and profitability |
| Supervisor Agent | Delegate work and consolidate findings |

### Installation

```bash
pip install langchain langgraph langchain-anthropic
```

## Step 1: Configure the model

```python
import os

from langchain_anthropic import ChatAnthropic

model = ChatAnthropic(
    model=os.environ["ANTHROPIC_MODEL"]
)
```

## Step 2: Define sales tools

```python
from langchain.tools import tool


@tool
def get_sales_metrics() -> dict:
    """Return verified monthly revenue metrics in INR."""

    return {
        "october_revenue": 5000000,
        "november_revenue": 3500000,
        "growth_pct": -30.0
    }
```

## Step 3: Define finance tools

```python
@tool
def get_finance_metrics() -> dict:
    """Return verified financial performance metrics."""

    return {
        "october_expenses": 3000000,
        "november_expenses": 3100000,
        "october_profit": 2000000,
        "november_profit": 400000,
        "profit_growth_pct": -80.0,
        "november_profit_margin_pct": 11.43
    }
```

## Step 4: Create specialized agents

```python
from langchain.agents import create_agent


sales_agent = create_agent(
    model=model,

    tools=[get_sales_metrics],

    system_prompt="""
    You are a sales analysis specialist.

    Investigate revenue trends using verified
    sales data.

    Return concise findings supported by data.

    Do not invent missing information.
    """
)


finance_agent = create_agent(
    model=model,

    tools=[get_finance_metrics],

    system_prompt="""
    You are a financial analysis specialist.

    Analyze expenses, profit and profitability.

    Use verified financial data.

    Distinguish facts from hypotheses.
    """
)
```

## Step 5: Expose agents as tools

```python
@tool
def ask_sales_agent(question: str) -> str:
    """Delegate a revenue or sales investigation."""

    result = sales_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ]
        },
        config={"recursion_limit": 12}
    )

    return result["messages"][-1].text
```

```python
@tool
def ask_finance_agent(question: str) -> str:
    """Delegate a financial performance investigation."""

    result = finance_agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ]
        },
        config={"recursion_limit": 12}
    )

    return result["messages"][-1].text
```

## Step 6: Create the supervisor

```python
supervisor_agent = create_agent(

    model=model,

    tools=[
        ask_sales_agent,
        ask_finance_agent
    ],

    system_prompt="""
    You are a business performance supervisor.

    Your responsibility is to coordinate
    specialized business agents.

    Available specialists:

    - Sales Agent: revenue and sales trends.
    - Finance Agent: expenses and profitability.

    Delegate tasks to appropriate specialists.

    Consolidate their findings into a clear report.

    Do not invent information.

    Highlight missing evidence and avoid
    unsupported causal conclusions.
    """
)
```

## Step 7: Execute the multi-agent system

```python
result = supervisor_agent.invoke(

    {
        "messages": [
            {
                "role": "user",
                "content": (
                    "Investigate the decline in "
                    "November profitability."
                )
            }
        ]
    },

    config={
        "recursion_limit": 20
    }
)

print(result["messages"][-1].text)
```

### Expected execution

```text
Supervisor Agent
       ↓
ask_sales_agent()
       ↓
Sales Agent calls get_sales_metrics()
       ↓
Returns revenue findings
       ↓
Supervisor Agent
       ↓
ask_finance_agent()
       ↓
Finance Agent calls get_finance_metrics()
       ↓
Returns profitability findings
       ↓
Supervisor consolidates results
```

### Expected final report

| Metric | October | November | Change |
|---|---:|---:|---:|
| Revenue | ₹50 lakh | ₹35 lakh | -30% |
| Expenses | ₹30 lakh | ₹31 lakh | +3.33% |
| Profit | ₹20 lakh | ₹4 lakh | -80% |

**Conclusion:** November profitability declined significantly because revenue fell by ₹15 lakh while expenses increased by ₹1 lakh. Further product-level, regional and operational information is required to investigate the underlying causes.

This example follows the subagents-as-tools pattern without requiring a separate supervisor-specific package. [langchain-ai.github.io](https://langchain-ai.github.io/langgraph/tutorials/multi_agent/hierarchical_agent_teams/?utm_source=chatgpt.com)

The code is illustrative and has not been executed against a live LLM API here. Production implementation should also return structured specialist results, enforce permissions independently and apply execution budgets across the entire agent hierarchy.

---

# Part I: CrewAI

## 8.30 What is CrewAI?

CrewAI is a Python framework for building workflows involving specialized AI agents with defined roles, goals, tasks and coordination processes.

Its core abstractions include agents, tasks, crews and flows. [GitHub](https://github.com/crewAIInc/crewAI?utm_source=chatgpt.com)

### Core concepts

| Component | Meaning |
|---|---|
| Agent | Specialized AI worker |
| Role | Agent's responsibility |
| Goal | Objective assigned to the agent |
| Backstory | Instructions describing its expertise |
| Task | Specific work to perform |
| Crew | Collection of collaborating agents |
| Process | Defines task coordination |
| Flow | Controls structured application execution |
| Tools | External capabilities available to agents |

### Crew vs Flow

| Crew | Flow |
|---|---|
| Coordinates collaborating agents | Coordinates overall application execution |
| Focuses on delegated tasks | Focuses on events, state and execution logic |
| Can involve dynamic decisions | Can combine deterministic and agentic stages |
| Example: Research and writing team | Example: Daily MIS reporting pipeline |

---

## 8.31 Example CrewAI implementation

```bash
pip install crewai
```

```python
import os

from crewai import (
    Agent,
    Task,
    Crew,
    Process
)


model = os.environ["CREWAI_MODEL"]
```

### Create agents

```python
sales_analyst = Agent(

    role="Sales Analyst",

    goal="Identify significant sales trends",

    backstory=(
        "You specialize in business revenue analysis."
    ),

    llm=model
)


report_writer = Agent(

    role="Management Report Writer",

    goal="Generate evidence-based management reports",

    backstory=(
        "You convert verified analytical findings "
        "into clear executive summaries."
    ),

    llm=model
)
```

### Create tasks

```python
analysis_task = Task(

    description=(
        "Analyze the following verified data: "
        "October revenue was ₹50 lakh. "
        "November revenue was ₹35 lakh. "
        "Revenue growth was -30%."
    ),

    expected_output=(
        "Concise findings about sales performance."
    ),

    agent=sales_analyst
)


report_task = Task(

    description=(
        "Generate a management report using "
        "the sales analysis."
    ),

    expected_output=(
        "Executive summary, findings and "
        "recommended investigation areas."
    ),

    agent=report_writer,

    context=[analysis_task]
)
```

### Create and execute crew

```python
crew = Crew(

    agents=[
        sales_analyst,
        report_writer
    ],

    tasks=[
        analysis_task,
        report_task
    ],

    process=Process.sequential,

    verbose=True
)


result = crew.kickoff()

print(result)
```

This demonstrates role-based agent coordination.

Because the tasks and execution order are predefined, it is primarily a sequential multi-agent workflow rather than dynamic autonomous delegation.

---

# Part J: AutoGen and Other Multi-Agent Frameworks

## 8.32 What is AutoGen?

AutoGen is an agent framework associated with Microsoft that popularized conversational multi-agent collaboration.

Its architectural concepts include assistant agents, agent messaging, team coordination, termination conditions and human participation.

### Conceptual example

```text
Business Analyst Agent
           ↓
Suggests an analytical approach
           ↓
Python Execution Agent
           ↓
Calculates business metrics
           ↓
Reviewer Agent
           ↓
Validates results
           ↓
Reporting Agent
```

For interview preparation, understand these concepts rather than memorizing version-specific APIs.

Microsoft Agent Framework is another relevant framework to investigate when evaluating Microsoft's agent development ecosystem.

## 8.33 Framework comparison

| Framework | Best suited for |
|---|---|
| LangChain | Tool-enabled LLM applications and agents |
| LangGraph | Explicit stateful workflows and orchestration |
| CrewAI | Role-based collaborative agent teams |
| AutoGen | Conversational multi-agent architectures |
| OpenAI Agents SDK | Agent execution, delegation and handoffs |
| PydanticAI | Typed Python agent applications |
| Microsoft Agent Framework | Agent and workflow applications |
| AWS Strands Agents | Model-driven agent development |
| n8n | Visual business automation and integrations |

### What should you learn for this job?

Given your existing Python and backend experience, I would prioritize:

| Framework | Priority |
|---|---|
| Raw Python agent implementation | Very High |
| LangChain | Very High |
| LangGraph | Very High |
| MCP | Very High |
| n8n | High |
| CrewAI | High |
| OpenAI Agents SDK | High |
| A2A | High |
| AutoGen concepts | Medium |

You do not need to become proficient in every framework. Understanding the architecture makes it easier to learn alternative implementations.

---

# Part K: Multi-Agent Coordination Challenges

## 8.34 Race conditions

A race condition occurs when multiple processes or agents access or modify shared information concurrently, and the final result depends on their execution order.

Suppose two agents update the same counter.

```python
state = {
    "completed_tasks": 0
}
```

Both agents read:

```text
completed_tasks = 0
```

Both increment it and write:

```text
completed_tasks = 1
```

The expected result was 2, but one update was lost.

### Solution using an asynchronous lock

```python
import asyncio

lock = asyncio.Lock()

state = {
    "completed_tasks": 0
}


async def update_completed_tasks():

    async with lock:

        state["completed_tasks"] += 1
```

This protects shared state within the relevant asynchronous process.

For distributed agents running on different servers, use database transactions, atomic operations, appropriate distributed coordination or version-controlled updates.

---

## 8.35 Deadlocks

A deadlock occurs when components wait indefinitely for resources held by one another.

```text
Agent A holds Resource 1
        ↓
Waiting for Resource 2

Agent B holds Resource 2
        ↓
Waiting for Resource 1
```

Neither can proceed.

### Prevention strategies

| Strategy | Purpose |
|---|---|
| Consistent lock ordering | Avoid circular resource acquisition |
| Lock timeouts | Avoid indefinite waiting |
| Short transactions | Reduce resource contention |
| Central orchestration | Coordinate dependencies |
| Avoid unnecessary locks | Simplify concurrency |

Agents can also experience logical coordination failures where each waits for the other to complete a task, even without database locks.

---

## 8.36 Circular delegation

Consider this execution:

```text
Supervisor
    ↓
Sales Agent
    ↓
Finance Agent
    ↓
Sales Agent
    ↓
Finance Agent
    ↓
...
```

The agents repeatedly delegate the task without completing it.

### Prevention

```python
MAX_DELEGATION_DEPTH = 3

MAX_AGENT_HANDOFFS = 5

MAX_TOTAL_TOOL_CALLS = 20
```

Maintain a delegation history and detect repeated paths.

The execution budget should apply globally across parent agents and subagents, not only individually to each agent.

Otherwise, every subagent may independently consume its own maximum budget, producing unexpectedly large workloads.

---

## 8.37 Conflicting agent outputs

Suppose two agents return different values.

```json
{
  "sales_agent": {
    "november_revenue": 5000000
  },
  "finance_agent": {
    "november_revenue": 4800000
  }
}
```

The supervisor should not randomly choose one value or average them.

### Possible reasons

| Reason | Example |
|---|---|
| Different data sources | CRM vs accounting system |
| Different definitions | Gross sales vs recognized revenue |
| Different date ranges | Calendar month vs financial period |
| Different update times | One source is outdated |
| Data quality issue | Duplicate transactions |
| Different filters | Cancelled orders included in one source |

### Resolution architecture

```text
Conflicting Results
        ↓
Identify Source and Metric Definitions
        ↓
Compare Reporting Periods
        ↓
Retrieve Authoritative Data
        ↓
Reconcile Differences
        ↓
Return Verified Result
        ↓
Human Review if Unresolved
```

This is especially important for MIS reporting, where business departments may use different definitions for the same metric.

---

## 8.38 Error propagation

One agent's incorrect result may influence downstream agents.

```text
Extraction Agent
    ↓ Incorrect value
Analysis Agent
    ↓ Incorrect calculation
Reporting Agent
    ↓ Incorrect business report
Management
```

### Solution

Introduce validation between stages.

```text
Extraction Agent
       ↓
Schema and Source Validation
       ↓
Analysis Agent
       ↓
Numerical Validation
       ↓
Reporting Agent
       ↓
Groundedness Validation
       ↓
Final Report
```

Do not wait until the final report to detect every possible error.

---

## 8.39 The game-of-telephone problem

Suppose a detailed legal finding passes through multiple agents.

```text
Research Agent
       ↓
Supervisor
       ↓
Analysis Agent
       ↓
Reporting Agent
       ↓
Final Answer
```

Every agent summarizes or paraphrases the previous result.

Important details can gradually disappear or change.

### Example

Original evidence:

```text
Termination requires 90 days' notice,
except during the initial lock-in period.
```

Intermediate summary:

```text
Termination requires 90 days' notice.
```

Final report:

```text
The agreement can always be terminated
with 90 days' notice.
```

The exception was lost.

### Prevention

Preserve original source references, transfer structured findings, retain critical qualifiers, allow the final validator to inspect primary evidence and avoid unnecessary summarization between agents.

---

## 8.40 Context explosion

Suppose a supervisor has ten agents and forwards the complete conversation history and every tool result to each agent.

This can create substantial token consumption and expose irrelevant or sensitive data.

### Better architecture

```text
Supervisor Context
        ↓
Select Relevant Task Information
        ↓
Send Minimal Authorized Context
        ↓
Specialized Agent
        ↓
Return Structured Findings
```

A sales agent may need the reporting period and sales objective, but not employee salary records or unrelated legal documents.

This is known as **context isolation**.

---

# Part L: Distributed Multi-Agent Systems

## 8.41 In-process vs distributed agents

| In-process agents | Distributed agents |
|---|---|
| Run within one application process | Run as separate services |
| Direct function calls | Network or queue communication |
| Simpler deployment | More complex infrastructure |
| Lower communication latency | Additional network overhead |
| Shared resources | Independent resource scaling |
| Suitable for smaller applications | Suitable for large enterprise platforms |

### In-process architecture

```text
FastAPI Application
      │
      ├── Supervisor Agent
      ├── Sales Agent
      └── Finance Agent
```

### Distributed architecture

```text
               API Gateway
                    ↓
             Supervisor Service
                    ↓
              Message Broker
                    ↓
      ┌─────────────┼─────────────┐
      ↓             ↓             ↓
 Sales Service  Finance Service  HR Service
      ↓             ↓             ↓
 Sales DB       Finance DB       HR DB
```

Distributed deployment is useful when agents have different scaling requirements, security boundaries or organizational ownership.

---

## 8.42 Message queues for agent communication

Message queues decouple task producers from task consumers.

```text
Supervisor Agent
       ↓
Publish Task
       ↓
Message Queue
       ↓
Specialized Worker Agent
       ↓
Process Task
       ↓
Store Result
       ↓
Publish Completion Event
```

### Common technologies

| Technology | Typical use |
|---|---|
| Redis Streams | Event streams and consumer groups |
| RabbitMQ | Message-based task distribution |
| AWS SQS | Managed message queue |
| Apache Kafka | Distributed event streaming |
| Celery | Python background task execution |

### Example agent task message

```json
{
  "task_id": "task_101",
  "parent_task_id": "monthly_report_001",
  "agent_type": "finance",
  "objective": "Analyze November profitability",
  "reporting_period": "2026-11",
  "priority": "normal",
  "attempt": 1
}
```

---

## 8.43 Redis Streams for multi-agent coordination

This architecture is particularly relevant to your existing backend experience.

```text
Django / FastAPI
       ↓
Agent Session Created
       ↓
Redis Stream: agent_tasks
       ↓
Consumer Group
       ↓
Agent Workers
       ↓
Execute Business Tasks
       ↓
PostgreSQL: Persist Results
       ↓
Redis Stream: agent_events
       ↓
SSE / WebSocket
       ↓
Frontend Progress Updates
```

### Redis Streams concepts

| Concept | Purpose |
|---|---|
| Stream | Append-only sequence of messages |
| Consumer group | Distribute work among consumers |
| Consumer | Worker processing messages |
| Message ID | Identifies an individual event |
| Pending entries | Delivered but not acknowledged messages |
| Acknowledgement | Marks processing completion |
| Message claiming | Recover pending work from unavailable consumers |

The system should acknowledge a task only after its required durable result has been recorded.

Redis Streams consumer groups do not inherently guarantee exactly-once processing, so task handlers should support idempotency.

Your existing Redis-based LLM streaming architecture provides a useful foundation for explaining how a distributed agent platform could be implemented. 

---

# Part M: Multi-Agent Security

## 8.44 Principle of least privilege

Each agent should receive only the tools and data required for its assigned responsibility.

| Agent | Allowed access |
|---|---|
| Sales Agent | Sales transactions and CRM metrics |
| Finance Agent | Financial records and expenses |
| HR Agent | Authorized workforce metrics |
| Legal Agent | Authorized contracts and policies |
| Reporting Agent | Validated consolidated findings |
| Notification Agent | Approved report delivery |

The Reporting Agent does not necessarily need unrestricted database access.

The Sales Agent does not need permission to modify employee records.

---

## 8.45 Agent identity and authentication

In distributed architectures, agents should have verifiable identities.

```text
Supervisor Agent
       ↓
Authenticated Service Request
       ↓
Finance Agent API
       ↓
Authorization Check
       ↓
Execute Permitted Task
```

Possible security mechanisms include service accounts, OAuth, scoped API tokens, mutual TLS and workload identities.

### Important distinction

Authenticating the calling agent does not automatically authorize it to access every user or organization's information.

The receiving service must also validate the delegated user's identity, tenant and permitted scope.

---

## 8.46 Trust boundaries

Suppose an external vendor provides a procurement agent.

Your internal supervisor delegates a supplier investigation.

```text
Internal Supervisor
         ↓
External Procurement Agent
         ↓
External Tools
```

The external agent should receive only the minimum information necessary to complete the task.

### Potential risks

| Risk | Protection |
|---|---|
| Confidential data exposure | Data minimization |
| Malicious remote agent | Trusted agent registration |
| Misleading capability descriptions | Verify advertised capabilities |
| Unapproved data sharing | Authorization policies |
| Malicious returned content | Treat external outputs as untrusted |
| Unauthorized delegation | Scoped permissions |
| Duplicate task execution | Idempotency |
| Excessive resource usage | Task budgets and rate limits |

Agents should not gain broader permissions simply because another agent requested an operation.

---

# Part N: Evaluating Multi-Agent Systems

## 8.47 How do you evaluate a multi-agent system?

In addition to individual agent performance, evaluate the complete system.

| Metric | Meaning |
|---|---|
| Overall task success | Percentage of complete objectives achieved |
| Individual agent accuracy | Correctness of specialist results |
| Delegation accuracy | Whether tasks went to appropriate agents |
| Handoff success | Whether responsibility transferred correctly |
| Communication efficiency | Volume and relevance of exchanged messages |
| Coordination overhead | Additional execution cost from collaboration |
| Conflict resolution rate | Ability to reconcile conflicting outputs |
| Error recovery rate | Ability to recover from worker failures |
| End-to-end latency | Complete task duration |
| Total token consumption | Tokens across all participating agents |
| Total cost | Combined execution expense |
| Safety violations | Unauthorized or prohibited actions |

---

## 8.48 Single-agent vs multi-agent evaluation

Suppose you evaluate three implementations.

These are hypothetical benchmark results.

| Metric | Single agent | Supervisor + 2 agents | Supervisor + 5 agents |
|---|---:|---:|---:|
| Task success | 85% | 94% | 95% |
| Average latency | 8 sec | 15 sec | 28 sec |
| Average token usage | 4,000 | 9,000 | 22,000 |
| Cost per task | ₹3 | ₹7 | ₹18 |
| Coordination failures | 0% | 2% | 5% |

If the business requires 93% task accuracy, the supervisor with two agents may offer the most appropriate trade-off.

**More agents do not automatically mean more intelligence.**

Evaluate whether additional agents actually improve the business outcome.

---

# Part O: Practical Project — Enterprise Multi-Agent MIS System

## 8.49 Project architecture

This would be an advanced version of the business automation project discussed in Topic 7.

```text
                 Business Dashboard
                         ↓
                   FastAPI Backend
                         ↓
                   Supervisor Agent
                         ↓
      ┌──────────┬───────┼────────┬──────────┐
      ↓          ↓       ↓        ↓          ↓
    Sales     Finance    HR    Operations   Risk
    Agent      Agent    Agent     Agent     Agent
      ↓          ↓       ↓        ↓          ↓
    CRM        ERP      HRMS    Inventory  Policies
      └──────────┴───────┼────────┴──────────┘
                         ↓
                  Consolidation Layer
                         ↓
                  Validation Service
                         ↓
                   Reporting Agent
                         ↓
                  Excel / PDF Report
                         ↓
                    Human Approval
                         ↓
                   Notification Service
```

## 8.50 Responsibilities of each agent

| Agent | Responsibilities |
|---|---|
| Supervisor Agent | Interpret requests and delegate tasks |
| Sales Agent | Revenue, sales targets, regional performance |
| Finance Agent | Expenses, profit, margins and cash flow |
| HR Agent | Attendance, workforce and productivity metrics |
| Operations Agent | Inventory, operational efficiency and delays |
| Risk Agent | Detect significant performance issues |
| Reporting Agent | Generate management summaries |
| Validation Agent | Review findings against evidence |
| Notification Agent | Deliver approved reports |

In this architecture, deterministic calculations and authorization checks should remain ordinary services rather than being delegated to LLMs unnecessarily.

---

## 8.51 Example execution scenario

Management asks:

> Why has our company's profitability declined despite having stable employee productivity?

### Step 1: Supervisor delegates relevant tasks

```text
Finance Agent
Sales Agent
HR Agent
```

### Step 2: Agents return findings

| Agent | Finding |
|---|---|
| Sales | Revenue declined by 30% |
| Finance | Operating expenses increased by 3.33% |
| HR | Productivity remained stable |

### Step 3: Supervisor requests deeper investigation

The supervisor requests regional sales, product performance and inventory availability from relevant tools or specialists.

### Step 4: Operations agent returns additional findings

```json
{
  "inventory_shortages": 12,
  "affected_category": "electronics",
  "average_stockout_days": 8
}
```

### Step 5: Reporting agent generates findings

The report establishes that revenue declined, expenses increased, and employee productivity remained stable. It also identifies inventory shortages as a possible contributor to the sales decline.

The system should not claim that inventory shortages definitively caused the revenue decline without sufficient evidence.

### Step 6: Validation and approval

Python verifies all financial values. The validation service checks source evidence, and management can review the completed report before distribution.

---

# Part P: Interview Questions and Answers

## Q1. What is a multi-agent system?

A multi-agent system consists of multiple agents that interact, collaborate or coordinate to accomplish shared or individual objectives. Each agent can have specialized instructions, tools and responsibilities.

## Q2. What is the difference between a single-agent and multi-agent system?

A single-agent system uses one primary decision-making component. A multi-agent system distributes responsibilities among multiple agents, allowing specialization and collaboration at the cost of increased coordination complexity.

## Q3. When should you use multiple agents?

I would consider multiple agents when tasks require distinct expertise, independent permissions, context isolation, parallel execution or dynamic delegation.

I would avoid multiple agents when a single agent or deterministic workflow can meet the requirements reliably.

## Q4. What is a supervisor agent?

A supervisor agent coordinates specialized agents, delegates work, evaluates returned results, determines whether additional work is necessary and consolidates final outcomes.

## Q5. What is the difference between agent delegation and handoff?

Delegation assigns a subtask while the original agent generally retains control. A handoff transfers active responsibility to another agent, which may continue interacting directly with the user.

## Q6. What does agents-as-tools mean?

It means exposing a specialized agent through a callable interface so that another agent can delegate a broader objective to it as if invoking a tool.

## Q7. Can multiple agents use the same LLM?

Yes. Agents can use the same model while having different instructions, tools, execution contexts and permissions.

## Q8. What is the A2A protocol?

A2A is an open protocol that enables independently developed agents to discover one another, exchange messages, delegate tasks and return results.

## Q9. What is the difference between A2A and MCP?

MCP primarily standardizes access to external capabilities and context. A2A primarily standardizes task-oriented collaboration between independent agents.

They can be used together within the same system.

## Q10. How do agents share information?

Agents can communicate using structured messages, shared state, databases, message queues, APIs or protocols such as A2A.

## Q11. What happens if two agents produce conflicting results?

I would compare their data sources, business definitions, reporting periods and filters. I would retrieve the authoritative information and reconcile the difference rather than arbitrarily selecting one result.

## Q12. How do you prevent circular delegation?

I would implement maximum delegation depth, global execution budgets, repeated-handoff detection, task ownership rules and explicit termination conditions.

## Q13. How would you execute multiple agents in parallel?

Independent agents can execute concurrently using Python asyncio, asynchronous framework interfaces or distributed background workers. Their results can be consolidated after all required tasks complete.

## Q14. How do you handle failure of one agent?

I would persist task state, implement bounded retries, distinguish mandatory and optional subtasks, introduce authorized fallback paths and return partial results with explicit warnings when necessary.

## Q15. What is context isolation?

Context isolation means supplying each agent only the information necessary for its assigned objective, reducing unnecessary token consumption and limiting information exposure.

## Q16. What is a hierarchical agent architecture?

A hierarchical architecture organizes multiple levels of supervisors and specialized agents, allowing complex tasks to be decomposed across groups or business domains.

## Q17. Is a multi-agent system always more accurate?

No. Agents can propagate errors, produce conflicting results or make correlated mistakes. Additional agents should be introduced only when evaluation demonstrates improved outcomes.

## Q18. What is CrewAI?

CrewAI is a Python framework for coordinating specialized agents and tasks through crews and structured application flows.

## Q19. What is the difference between CrewAI and LangGraph?

CrewAI emphasizes role-based agent collaboration. LangGraph emphasizes explicit stateful workflow orchestration and fine-grained execution control.

Both can support multi-agent systems.

## Q20. How would you secure a distributed multi-agent system?

I would use authenticated agent identities, least-privilege tool permissions, tenant isolation, validated messages, trusted agent registration, human approval, audit logging and scoped execution policies.

## Q21. How would you reduce the cost of a multi-agent architecture?

I would minimize unnecessary delegation, use smaller models for simple tasks, avoid forwarding complete conversation histories, parallelize independent operations, cache verified results and use deterministic workers where appropriate.

## Q22. How do you evaluate multi-agent systems?

I would evaluate individual agent accuracy, delegation correctness, communication efficiency, overall task success, latency, token consumption, cost, conflict resolution and security compliance.

## Q23. How would you build a multi-agent system without any framework?

I would implement each agent as a Python service containing an LLM integration, tool registry and execution loop. A supervisor would delegate tasks through structured function calls or messages, while persistent state and execution limits would be managed by the application.

## Q24. What is the difference between a worker and an agent?

A worker executes assigned operations according to its implementation. An agent can make model-guided decisions about how to achieve an objective.

An agent can run inside a background worker, but a background worker does not necessarily use AI.

## Q25. How would you design a multi-agent MIS reporting system?

I would create specialized sales, finance and operations agents with authorized business tools, coordinated through a supervisor. Python and SQL would calculate verified KPIs, while agents investigate anomalies and generate insights.

A reporting component would consolidate the findings, validate numerical accuracy and generate Excel or PDF reports for the management dashboard.

---

# Part Q: Scenario-Based Interview Questions

## Scenario 1: Your company has 500 internal tools

Would you create 500 agents?

**No.** I would group tools into business domains, implement dynamic tool routing and begin with a smaller number of specialized agents. I would introduce additional agents only when separate context, permissions or responsibilities justify them.

## Scenario 2: Finance and sales agents disagree about revenue

I would investigate differences in source systems, reporting periods and metric definitions. For example, sales may report gross bookings while finance reports recognized revenue.

The system should maintain clearly defined business metrics and authoritative sources.

## Scenario 3: Your multi-agent system consumes too many tokens

I would inspect execution traces, eliminate unnecessary delegation, isolate agent contexts, transfer compact structured results and route simpler requests through deterministic workflows or a single agent.

## Scenario 4: An HR agent accesses confidential financial information

This indicates an authorization or architecture failure. I would enforce permissions at the tool and data-access layer instead of relying on the agent's role prompt.

## Scenario 5: A worker agent fails halfway through a report

I would persist completed subtasks, retry the failed operation when appropriate, use authorized alternative sources if available and mark missing sections explicitly rather than inventing results.

## Scenario 6: You need to process 100,000 invoices

I would use a distributed deterministic extraction pipeline with queues, parallel workers, schema validation and batch processing.

Specialized agents would handle exceptions and investigations rather than allowing every invoice to trigger a complex multi-agent conversation.

---

# Part R: How to relate this to your professional experience

Your existing Interact module already contains several concepts that can support a future multi-agent architecture.

| Existing implementation | Multi-agent application |
|---|---|
| Individual document analysis | Independent document analysis workers |
| Overall document analysis | Consolidation agent |
| Tabular tool calling | Structured agent communication |
| Bedrock retrieval | Specialized knowledge retrieval tools |
| Asynchronous LLM calls | Parallel specialist execution |
| Batch processing | Large-scale worker execution |
| Redis Streams | Inter-agent event communication |
| PostgreSQL | Persistent task state |
| Session IDs | Agent execution identifiers |
| Cancellation APIs | Agent execution control |
| Citation extraction | Evidence preservation |

### Suggested interview answer

> In my existing document analysis project, I have implemented asynchronous LLM processing, structured tool calling, retrieval, batch execution and session management.
>
> These components can be extended into a multi-agent architecture where specialized agents handle document extraction, legal risk analysis, citation validation and final reporting.
>
> I would use a supervisor to coordinate these agents, structured outputs for communication, PostgreSQL for persistent execution state and Redis Streams for asynchronous task coordination and progress updates.
>
> However, I would introduce multiple agents only where dynamic delegation and specialization provide measurable benefits over the existing deterministic workflow.

This connects your actual experience to multi-agent concepts without incorrectly presenting your existing document-processing pipeline as an autonomous multi-agent system. 

---

# Revision Cheat Sheet

| Term | One-line explanation |
|---|---|
| Single-agent system | One primary decision-making agent |
| Multi-agent system | Multiple collaborating agents |
| Supervisor | Agent coordinating specialized workers |
| Worker | Component executing an assigned task |
| Delegation | Assign a subtask and receive its result |
| Handoff | Transfer active responsibility |
| Agents as tools | Expose specialized agents as callable capabilities |
| Sequential architecture | Execute agents in a defined sequence |
| Parallel architecture | Execute independent agents concurrently |
| Hierarchical architecture | Multiple levels of supervisors |
| Swarm architecture | Decentralized agent collaboration |
| Debate architecture | Compare independent agent conclusions |
| Shared state | Common execution information |
| Isolated state | Separate agent-specific execution context |
| Blackboard | Shared workspace for specialist contributions |
| A2A | Agent-to-agent communication protocol |
| MCP | Protocol for accessing tools and context |
| Agent Card | Metadata describing an agent's capabilities |
| Artifact | Output produced during task execution |
| CrewAI | Role-based agent orchestration framework |
| LangGraph | Stateful graph-based orchestration |
| Race condition | Concurrent operations causing inconsistent results |
| Deadlock | Components indefinitely waiting on each other |
| Circular delegation | Agents repeatedly transferring the same task |
| Context isolation | Restricting context to relevant information |
| Error propagation | One component's error affecting subsequent components |
| Coordination overhead | Extra resources required for collaboration |
| Distributed agent | Agent operating as an independent service |
| Idempotency | Preventing unintended duplicate operations |

---

# What should you prioritize for this interview?

| Concept | Priority |
|---|---|
| Single-agent vs multi-agent | Very High |
| Supervisor architecture | Very High |
| Agents as tools | Very High |
| Agent delegation | Very High |
| Agent handoffs | Very High |
| Parallel agent execution | Very High |
| LangGraph multi-agent systems | Very High |
| MCP vs A2A | Very High |
| Structured communication | High |
| Shared state | High |
| Context isolation | High |
| CrewAI | High |
| Multi-agent security | High |
| Distributed execution | High |
| Agent evaluation | High |
| Hierarchical architecture | Medium to High |
| Swarm architecture | Medium |
| Debate architecture | Medium |
| Blackboard architecture | Medium |

**The most important takeaway:** Start with the simplest architecture that reliably solves the business problem. Introduce multiple agents when specialization, context isolation, dynamic delegation or independent execution genuinely improves the system.

---

**Preparation progress: 8/48 topics (16.67%)**

| Topic | Status |
|---|---|
| 1. AI, ML, Deep Learning and Generative AI | ✅ Completed |
| 2. LLM Fundamentals and Internal Working | ✅ Completed |
| 3. Tokens, Embeddings, Transformers and Attention | ✅ Completed |
| 4. Prompt Engineering | ✅ Completed |
| 5. Structured Output and Function Calling | ✅ Completed |
| 6. Retrieval-Augmented Generation | ✅ Completed |
| 7. AI Agents and Agentic AI | ✅ Completed |
| 8. Single-Agent and Multi-Agent Systems | ✅ Completed |
| 9. Agent Memory and Context Management | Up next |

# Next: Topic 9 — Agent Memory and Context Management

We will cover short-term and long-term memory, episodic memory, semantic memory, procedural memory, conversation history, sliding-window memory, summarization memory, vector-based memory, Redis, PostgreSQL, memory retrieval, Mem0, Zep, knowledge graph memory, context compression, context engineering, memory consolidation, memory management for local LLMs and practical implementations for OfflineLM and business automation agents.