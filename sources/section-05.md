# Topic 5: Structured Output and Function Calling

This is one of the **most important practical topics for your AI Engineer interview** because it forms the foundation of AI agents, business process automation, database interaction, automated reporting and intelligent application development.

You should understand how to make an LLM communicate with software instead of simply generating text.

We will cover:

- Structured outputs and JSON Schema
- Pydantic validation
- Constrained decoding
- Function calling and tool calling
- Tool execution loops
- Parallel and sequential tool execution
- Dynamic tool selection
- Error handling and security
- Practical business automation implementations
- Interview questions and answers

# Part A: Structured Output

## 5.1 What is structured output?

By default, an LLM generates natural language. While humans can easily understand natural language, software applications require predictable, machine-readable information.

Suppose you ask an LLM:

```text
Extract the employee's name, department and salary.

Rahul works in the Finance department and earns
₹50,000 per month.
```

### Unstructured output

```text
The employee's name is Rahul. He works in the
Finance department and earns ₹50,000 per month.
```

Your Python application would need additional processing to extract these values.

### Structured output

```json
{
  "employee_name": "Rahul",
  "department": "Finance",
  "monthly_salary": 50000,
  "currency": "INR"
}
```

Now Python can directly access the required fields.

```python
import json

data = json.loads(llm_response)

print(data["employee_name"])
print(data["monthly_salary"])
```

Structured output converts an LLM from a text-generating assistant into a component that can participate in software workflows.

## 5.2 Where are structured outputs used?

| Business application | Structured information |
|---|---|
| Invoice processing | Invoice number, amount, GST, date |
| Customer support | Category, priority, assigned department |
| Contract analysis | Parties, obligations, dates, risks |
| Automated reporting | KPIs, observations, recommendations |
| Recruitment automation | Candidate skills, experience, qualifications |
| Email automation | Sender, intent, urgency, action required |
| Business dashboards | Metrics, trends, anomalies |
| AI agents | Tool names, arguments, execution status |
| Document classification | Document type, category, extracted metadata |
| Workflow automation | Next action, approval status, routing information |

---

## 5.3 Different approaches to structured output

There are several ways to generate structured information using an LLM.

### Approach 1: Prompt-based JSON generation

Simply instruct the LLM to return JSON.

```text
Extract invoice details.

Return only valid JSON containing:
- invoice_number
- invoice_date
- total_amount
- currency

Do not include explanations or Markdown.
```

Possible response:

```json
{
  "invoice_number": "INV-101",
  "invoice_date": "2026-12-01",
  "total_amount": 15000,
  "currency": "INR"
}
```

The problem is that the LLM might:

- Return invalid JSON.
- Include Markdown code fences.
- Omit required fields.
- Generate unexpected fields.
- Return incorrect data types.
- Add explanatory text.

Prompt instructions alone cannot guarantee schema compliance.

### Approach 2: JSON Mode

JSON Mode, where supported by the model provider, constrains the model to generate syntactically valid JSON under normal successful completion.

However, valid JSON does not necessarily mean correct structure.

Suppose your expected output is:

```json
{
  "employee_name": "Rahul",
  "salary": 50000
}
```

The LLM could return:

```json
{
  "name": "Rahul",
  "salary": "Fifty thousand"
}
```

This is valid JSON but does not match your application's expected structure.

### Approach 3: Schema-constrained structured output

Schema-constrained structured output restricts the generated response according to a defined schema.

For example:

```json
{
  "type": "object",
  "properties": {
    "employee_name": {
      "type": "string"
    },
    "salary": {
      "type": "number"
    }
  },
  "required": [
    "employee_name",
    "salary"
  ],
  "additionalProperties": false
}
```

A supporting model or runtime constrains generation according to the schema.

This is generally more reliable for production applications, although refusals, incomplete generations and unsupported schema features still require handling.

### Approach 4: Function or tool calling

You can define a function with structured arguments and allow the LLM to generate arguments for that function.

```text
extract_employee(
    employee_name="Rahul",
    salary=50000
)
```

This is particularly useful when the extracted information must trigger an action or be passed to an external system.

## Comparison

| Feature | Prompt-based JSON | JSON Mode | Structured Output | Function Calling |
|---|---|---|---|---|
| Valid JSON enforced | No | Generally yes | Generally yes | Depends on implementation |
| Schema enforcement | No | No | Yes, for supported schemas | Strict mode where supported |
| Predictable data types | No | No | Yes | With schema enforcement |
| External action support | No | No | Not inherently | Yes, through application execution |
| Best use | Prototypes | Flexible JSON | Data extraction | Tool-enabled applications |
| Production reliability | Lower | Medium | High for formatting | High with appropriate validation |

**Important interview point:** Structured output guarantees supported structural constraints, not factual correctness.

---

# Part B: JSON Schema

## 5.4 What is JSON Schema?

JSON Schema is a standard for describing and validating the structure of JSON data.

It defines:

- Available fields
- Required fields
- Data types
- Allowed values
- Numerical constraints
- Nested objects
- Arrays
- Whether additional properties are allowed

Think of JSON Schema as a contract between your application and the LLM.

## 5.5 JSON Schema example

Suppose you want the LLM to classify a customer complaint.

```json
{
  "type": "object",
  "properties": {
    "category": {
      "type": "string",
      "enum": [
        "payment",
        "technical",
        "delivery",
        "refund",
        "other"
      ]
    },
    "priority": {
      "type": "string",
      "enum": [
        "low",
        "medium",
        "high"
      ]
    },
    "requires_human_review": {
      "type": "boolean"
    },
    "summary": {
      "type": "string"
    }
  },
  "required": [
    "category",
    "priority",
    "requires_human_review",
    "summary"
  ],
  "additionalProperties": false
}
```

### Valid output

```json
{
  "category": "payment",
  "priority": "high",
  "requires_human_review": true,
  "summary": "Customer was charged twice."
}
```

### Invalid output

```json
{
  "category": "billing",
  "priority": "urgent",
  "requires_human_review": "yes"
}
```

The second response fails because the category and priority are not permitted values, the boolean has an incorrect type, and the summary is missing.

## 5.6 Important JSON Schema properties

| Property | Purpose |
|---|---|
| `type` | Defines the data type |
| `properties` | Defines object fields |
| `required` | Specifies mandatory fields |
| `enum` | Restricts allowed values |
| `minimum` | Defines minimum numerical value |
| `maximum` | Defines maximum numerical value |
| `minLength` | Minimum string length |
| `maxLength` | Maximum string length |
| `pattern` | Defines a regular expression constraint |
| `items` | Defines the schema of array elements |
| `minItems` | Minimum number of array elements |
| `additionalProperties` | Controls unexpected fields |
| `description` | Describes the meaning of a field |
| `anyOf` | Allows any matching schema |
| `oneOf` | Requires exactly one matching schema |
| `allOf` | Requires all specified schemas to match |

Not every LLM provider supports every JSON Schema keyword for constrained generation. Backend validation should enforce the complete business contract.

---

# Part C: Pydantic

## 5.7 What is Pydantic?

Pydantic is a Python library for data validation, serialization and schema generation using Python type annotations.

It is particularly useful for:

- FastAPI request and response validation.
- LLM structured outputs.
- Agent tool argument validation.
- Configuration management.
- Business data validation.
- API integrations.

Since you already work with FastAPI, you can reuse the same Pydantic concepts for developing AI-powered applications.

## 5.8 Basic Pydantic implementation

```python
from pydantic import BaseModel


class Employee(BaseModel):

    name: str
    department: str
    salary: float


employee = Employee(
    name="Rahul",
    department="Finance",
    salary=50000
)

print(employee.name)
print(employee.salary)
```

Output:

```text
Rahul
50000.0
```

### Validate an LLM response

```python
llm_response = """
{
    "name": "Rahul",
    "department": "Finance",
    "salary": 50000
}
"""

employee = Employee.model_validate_json(
    llm_response
)
```

If the response does not satisfy the model's validation requirements, Pydantic raises a validation error.

---

## 5.9 Strict validation

Pydantic can perform type coercion by default.

For example:

```python
employee = Employee(
    name="Rahul",
    department="Finance",
    salary="50000"
)
```

The numeric string may be converted into a float.

For applications where incorrect types should be rejected, enable strict validation.

```python
from pydantic import BaseModel, ConfigDict


class Employee(BaseModel):

    model_config = ConfigDict(
        strict=True,
        extra="forbid"
    )

    name: str
    department: str
    salary: float
```

| Configuration | Purpose |
|---|---|
| `strict=True` | Restricts automatic type coercion |
| `extra="forbid"` | Rejects unexpected fields |
| `extra="ignore"` | Ignores unexpected fields |
| `extra="allow"` | Allows additional fields |

---

## 5.10 Field constraints

You can define business-specific restrictions using `Field`.

```python
from pydantic import BaseModel, Field
from typing import Literal


class BusinessMetric(BaseModel):

    department: str = Field(
        min_length=1,
        max_length=100
    )

    revenue: float = Field(ge=0)

    target: float = Field(gt=0)

    performance: Literal[
        "low",
        "medium",
        "high"
    ]
```

Examples of constraints:

| Constraint | Meaning |
|---|---|
| `gt=0` | Greater than zero |
| `ge=0` | Greater than or equal to zero |
| `lt=100` | Less than 100 |
| `le=100` | Less than or equal to 100 |
| `min_length=1` | Cannot be empty |
| `Literal` | Only specified values are permitted |

---

## 5.11 Nested Pydantic models

Real-world business reports generally contain complex nested structures.

```python
from pydantic import BaseModel, Field
from typing import Literal


class Risk(BaseModel):

    description: str

    severity: Literal[
        "low",
        "medium",
        "high"
    ]

    recommendation: str


class DepartmentPerformance(BaseModel):

    department: str

    revenue: float

    target_achievement: float = Field(ge=0)


class ManagementReport(BaseModel):

    executive_summary: str

    departments: list[DepartmentPerformance]

    risks: list[Risk]

    recommendations: list[str]
```

Expected LLM output:

```json
{
  "executive_summary": "Sales performance is below target.",
  "departments": [
    {
      "department": "Sales",
      "revenue": 5000000,
      "target_achievement": 83.33
    }
  ],
  "risks": [
    {
      "description": "Revenue target was missed.",
      "severity": "high",
      "recommendation": "Investigate regional sales performance."
    }
  ],
  "recommendations": [
    "Review sales conversion metrics."
  ]
}
```

Such structured responses can directly populate dashboard components.

## 5.12 Optional vs required fields

This is particularly important for document extraction.

```python
class Invoice(BaseModel):

    invoice_number: str | None

    purchase_order_number: str | None = None

    total_amount: float
```

| Definition | Behavior |
|---|---|
| `invoice_number: str` | Required and cannot be null |
| `invoice_number: str \| None` | Required but can be null |
| `invoice_number: str \| None = None` | Can be omitted or null |

For document extraction, I would generally require the model to return every requested field, with `null` for information that is genuinely unavailable.

This makes downstream processing more predictable.

---

## 5.13 Generating JSON Schema automatically

You do not need to manually write the complete JSON Schema.

```python
import json

schema = ManagementReport.model_json_schema()

print(
    json.dumps(schema, indent=2)
)
```

Pydantic automatically generates a JSON Schema from the Python model.

The schema may need to be adapted to the subset supported by your selected LLM provider.

## Useful Pydantic methods

| Method | Purpose |
|---|---|
| `model_validate()` | Validate a Python object |
| `model_validate_json()` | Validate JSON text |
| `model_dump()` | Convert model to dictionary |
| `model_dump_json()` | Serialize model to JSON |
| `model_json_schema()` | Generate JSON Schema |
| `model_copy()` | Create a model copy |

---

## 5.14 Schema validation vs business validation

Suppose an LLM returns:

```json
{
  "revenue": 1000000,
  "expenses": 700000,
  "profit": 900000
}
```

All three fields contain valid numerical values.

However:

```text
Revenue - Expenses = 300000
```

The reported profit is incorrect.

Schema validation alone cannot identify this inconsistency unless additional validation rules are defined.

### Business validation using Pydantic

```python
from decimal import Decimal
from pydantic import BaseModel, model_validator


class FinancialReport(BaseModel):

    revenue: Decimal
    expenses: Decimal
    profit: Decimal

    @model_validator(mode="after")
    def validate_profit(self):

        expected_profit = (
            self.revenue - self.expenses
        )

        if self.profit != expected_profit:
            raise ValueError(
                "Profit does not match revenue minus expenses"
            )

        return self
```

### Validation layers

```text
LLM Response
      ↓
JSON Parsing
      ↓
Schema Validation
      ↓
Business Rule Validation
      ↓
Source Data Verification
      ↓
Authorization Checks
      ↓
Accept Output
```

For business-critical reporting, it is even better to calculate financial metrics in Python rather than asking the model to generate them in the first place.

---

# Part D: Constrained Decoding

## 5.15 What is constrained decoding?

In ordinary generation, an LLM selects tokens from its vocabulary according to probabilities and decoding settings.

Constrained decoding restricts which tokens the model is permitted to generate based on a predefined format, grammar or schema.

Suppose the allowed categories are:

```text
payment
technical
refund
delivery
```

Without constraints, the model may generate:

```text
billing
```

With an appropriate enumeration constraint, the generation system restricts the output to supported values.

### Internal mechanism

```text
Model Generates Token Probabilities
                  ↓
Grammar / Schema Constraint
                  ↓
Mask Invalid Candidate Tokens
                  ↓
Select Valid Token
                  ↓
Repeat
                  ↓
Schema-Compliant Output
```

### Simplified probability example

| Candidate | Original probability | Allowed? |
|---|---:|---|
| payment | 40% | Yes |
| billing | 30% | No |
| technical | 20% | Yes |
| other | 10% | No |

The invalid options are masked, and the valid probabilities are normalized before sampling.

This example treats categories as single choices for simplicity. Actual constrained decoding operates on tokens and grammar states.

### Advantages and limitations

| Advantages | Limitations |
|---|---|
| More predictable output structure | Does not guarantee factual accuracy |
| Fewer JSON parsing errors | Schema support varies |
| Reduced formatting-related retries | Complex grammars can add overhead |
| Easier application integration | Can still generate incorrect field values |

Constrained decoding is also relevant to local LLM applications like OfflineLM, where grammar-constrained generation can help convert locally generated text into reliable machine-readable outputs.

---

# Part E: Function Calling and Tool Calling

## 5.16 What is function calling?

Function calling is a mechanism that allows an LLM to request the execution of functions defined by your application.

A normal LLM cannot independently access your PostgreSQL database, send an email, generate an Excel report or execute your Python functions.

However, you can provide descriptions of available functions to the model. The model determines which function is required and generates the corresponding arguments.

Your application then executes the function and returns the result to the model.

### Without function calling

```text
User: What was our revenue yesterday?

LLM: I do not have access to your company's
     latest revenue information.
```

### With function calling

```text
User: What was our revenue yesterday?
                 ↓
LLM selects get_revenue()
                 ↓
Python executes database query
                 ↓
Database returns ₹5,00,000
                 ↓
Result is returned to LLM
                 ↓
LLM: Yesterday's revenue was ₹5 lakh.
```

### Most important concept

**The LLM does not directly execute your Python function.**

It generates a structured request describing which function should be executed and with what arguments. Your application controls execution for client-side tools. Some providers also offer server-side tools that execute on their own infrastructure. [Claude Platform](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview?q=tools\&utm_source=chatgpt.com)

---

## 5.17 Function calling vs Tool calling

These terms are often used interchangeably, but tool calling is a broader concept.

| Function calling | Tool calling |
|---|---|
| Invokes a defined software function | Invokes an available capability |
| Python function | Python function |
| Database query function | Database access |
| API wrapper | External API |
| Custom business logic | Web search |
| Report generation function | Code execution |
| Generally application-defined | Can be application-defined or provider-hosted |

Examples of tools available to an enterprise AI agent:

```text
AI Agent
    │
    ├── Search Documents
    ├── Query Database
    ├── Read Excel
    ├── Execute Python
    ├── Generate Report
    ├── Create Chart
    ├── Send Email
    ├── Call REST API
    └── Create Support Ticket
```

An AI agent becomes significantly more capable when it has access to appropriate tools.

---

## 5.18 Components of a tool definition

Every function exposed to an LLM typically contains the following information:

| Component | Purpose |
|---|---|
| Name | Identifies the function |
| Description | Explains when and why to use it |
| Input schema | Defines acceptable arguments |
| Required parameters | Defines mandatory arguments |
| Parameter descriptions | Explains the meaning of each argument |
| Execution handler | Implements the actual operation |
| Output contract | Defines what the application returns |

### Example tool definition

```json
{
  "name": "get_monthly_sales",
  "description": "Retrieve verified monthly sales metrics for a specified region.",
  "input_schema": {
    "type": "object",
    "properties": {
      "month": {
        "type": "string",
        "description": "Month in YYYY-MM format"
      },
      "region": {
        "type": "string",
        "enum": [
          "north",
          "south",
          "east",
          "west",
          "all"
        ]
      }
    },
    "required": [
      "month",
      "region"
    ],
    "additionalProperties": false
  }
}
```

The model receives this definition, not necessarily the underlying Python implementation.

Suppose the user asks:

> What were the November 2026 sales in the western region?

The model can generate:

```json
{
  "name": "get_monthly_sales",
  "arguments": {
    "month": "2026-11",
    "region": "west"
  }
}
```

The backend executes:

```python
get_monthly_sales(
    month="2026-11",
    region="west"
)
```

---

# Part F: Complete Function Calling Lifecycle

## 5.19 How does function calling work internally?

```text
┌──────────────────────────┐
│       User Request       │
└────────────┬─────────────┘
             ↓
┌──────────────────────────┐
│ LLM + Tool Definitions   │
└────────────┬─────────────┘
             ↓
     Is a tool required?
         /          \
       No            Yes
       ↓              ↓
 Final Answer    Generate Tool Call
                      ↓
               Validate Arguments
                      ↓
               Check Authorization
                      ↓
                 Execute Tool
                      ↓
                Tool Result
                      ↓
                Return to LLM
                      ↓
             Continue or Finish
```

### Detailed example

**Step 1: User request**

```text
Compare November sales with October sales.
```

**Step 2: LLM selects tools**

```json
[
  {
    "name": "get_monthly_sales",
    "arguments": {
      "month": "2026-10",
      "region": "all"
    }
  },
  {
    "name": "get_monthly_sales",
    "arguments": {
      "month": "2026-11",
      "region": "all"
    }
  }
]
```

**Step 3: Application executes the tools**

```python
october_sales = get_monthly_sales(
    "2026-10", "all"
)

november_sales = get_monthly_sales(
    "2026-11", "all"
)
```

**Step 4: Tool results**

```json
{
  "october_sales": 4000000,
  "november_sales": 5000000
}
```

**Step 5: Calculate growth using Python**

```python
growth = (
    (november_sales - october_sales)
    / october_sales
) * 100
```

**Step 6: LLM generates the final response**

```text
November sales increased by 25% compared
with October, rising from ₹40 lakh to ₹50 lakh.
```

This is how an LLM can interact with real-time business information without requiring that information to be part of its training data.

---

# Part G: Practical Function Calling Using Claude

Since you already have experience with Anthropic Claude and `AsyncAnthropic`, this implementation is particularly relevant to your interview.

## 5.20 Step 1: Define the actual Python function

```python
def get_monthly_sales(
    month: str,
    region: str
) -> dict:

    sales_data = {
        "2026-10": 4000000,
        "2026-11": 5000000
    }

    if region != "all":
        return {
            "error": "Regional data unavailable"
        }

    if month not in sales_data:
        return {
            "error": "Sales data unavailable"
        }

    return {
        "month": month,
        "region": region,
        "revenue": sales_data[month],
        "currency": "INR"
    }
```

In production, this function might query PostgreSQL, call an ERP API or retrieve an Excel report.

## Step 2: Define the tool arguments

```python
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class SalesArguments(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        strict=True
    )

    month: str = Field(
        pattern=r"^\d{4}-(0[1-9]|1[0-2])$"
    )

    region: Literal[
        "north",
        "south",
        "east",
        "west",
        "all"
    ]
```

## Step 3: Create the tool definition

```python
tools = [
    {
        "name": "get_monthly_sales",

        "description": (
            "Retrieve verified monthly sales "
            "data for a given month and region."
        ),

        "input_schema": (
            SalesArguments.model_json_schema()
        )
    }
]
```

## Step 4: Send the tool definition to Claude

```python
import os
from anthropic import Anthropic

client = Anthropic()

MODEL_ID = os.environ["ANTHROPIC_MODEL"]

messages = [
    {
        "role": "user",
        "content": (
            "What was the total revenue "
            "in November 2026?"
        )
    }
]

response = client.messages.create(
    model=MODEL_ID,
    max_tokens=1024,
    tools=tools,
    messages=messages
)
```

## Step 5: Inspect the response

Claude can return different content blocks.

```python
for block in response.content:

    print(block.type)

    if block.type == "tool_use":

        print(block.name)
        print(block.input)
        print(block.id)
```

Illustrative response:

```json
{
  "type": "tool_use",
  "id": "toolu_12345",
  "name": "get_monthly_sales",
  "input": {
    "month": "2026-11",
    "region": "all"
  }
}
```

The response contains:

| Field | Meaning |
|---|---|
| `type` | Identifies the content block |
| `id` | Unique identifier for this tool call |
| `name` | Function selected by the LLM |
| `input` | Arguments generated by the LLM |

For Claude client tools, the application processes the `tool_use` content and returns a corresponding `tool_result` using the tool call's ID. [Claude Platform](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview?utm_source=chatgpt.com)

---

## 5.21 Complete tool execution loop

The following example implements a bounded tool loop without using an agent framework.

```python
import json
import os

from anthropic import Anthropic
from pydantic import ValidationError


client = Anthropic()

MODEL_ID = os.environ["ANTHROPIC_MODEL"]

MAX_ITERATIONS = 5


def execute_tool(name: str, arguments: dict):

    if name != "get_monthly_sales":
        raise ValueError("Unknown tool")

    validated = SalesArguments.model_validate(
        arguments
    )

    return get_monthly_sales(
        **validated.model_dump()
    )


def run_assistant(question: str) -> str:

    messages = [
        {
            "role": "user",
            "content": question
        }
    ]

    for _ in range(MAX_ITERATIONS):

        response = client.messages.create(
            model=MODEL_ID,
            max_tokens=2048,
            system=(
                "You are a business analytics assistant. "
                "Use verified tool results. "
                "Do not invent missing business data."
            ),
            tools=tools,
            messages=messages
        )

        if response.stop_reason == "end_turn":

            return "".join(
                block.text
                for block in response.content
                if block.type == "text"
            )

        if response.stop_reason != "tool_use":
            raise RuntimeError(
                f"Unexpected stop: {response.stop_reason}"
            )

        messages.append({
            "role": "assistant",
            "content": response.content
        })

        tool_results = []

        for block in response.content:

            if block.type != "tool_use":
                continue

            is_error = False

            try:

                result = execute_tool(
                    block.name,
                    block.input
                )

                is_error = "error" in result

            except (ValidationError, ValueError):

                result = {
                    "error": "Invalid tool or arguments"
                }

                is_error = True

            tool_results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": json.dumps(result),
                "is_error": is_error
            })

        if not tool_results:
            raise RuntimeError("Missing tool call")

        messages.append({
            "role": "user",
            "content": tool_results
        })

    raise RuntimeError(
        "Maximum tool iterations exceeded"
    )
```

Usage:

```python
answer = run_assistant(
    "What was the total revenue in November 2026?"
)

print(answer)
```

Expected answer:

```text
The total revenue in November 2026 was ₹50 lakh.
```

### Why is this implementation important?

You have implemented a basic model-driven tool execution system containing:

- Tool definitions.
- Dynamic tool selection.
- Argument generation.
- Input validation.
- Function execution.
- Tool result handling.
- Conversation state.
- Iteration limits.
- Final response generation.

This is also the foundation of a simple AI agent.

The example uses simulated sales data and has not been executed against a live Claude API. Production deployment would additionally require authentication, authorization, observability, network timeouts and more comprehensive exception handling.

---

# Part H: Tool Selection and Execution Strategies

## 5.22 What is `tool_choice`?

Tool choice determines how the model is allowed or required to select tools.

| Tool choice | Behavior |
|---|---|
| Auto | Model decides whether to use a tool |
| Required/Any | Model must use a tool |
| Specific tool | Model must select a particular tool |
| None | Model cannot use tools |

The exact names and supported options depend on the model provider and configuration.

### Automatic tool selection

User:

```text
What is our November revenue?
```

The model may select `get_monthly_sales`.

User:

```text
What is revenue?
```

The model may answer directly without calling a tool.

### Forced tool selection

Suppose your task is extracting contract information into a predefined schema.

You may require the model to invoke:

```text
emit_contract_details
```

This is useful when you want machine-readable output rather than a conversational answer.

---

## 5.23 Dynamic tool selection

Suppose an AI business assistant has the following tools:

| Tool | Purpose |
|---|---|
| `get_sales_data` | Retrieve sales metrics |
| `get_expense_data` | Retrieve expenses |
| `get_inventory` | Retrieve inventory levels |
| `get_employee_metrics` | Retrieve productivity information |
| `calculate_profit` | Calculate profitability |
| `generate_excel_report` | Generate an Excel report |
| `send_email` | Deliver an approved report |

The LLM chooses the required tools based on the user's objective.

### Request 1

```text
How much revenue did we generate last month?
```

Selected tool:

```text
get_sales_data
```

### Request 2

```text
Calculate last month's profit.
```

Selected tools:

```text
get_sales_data
get_expense_data
calculate_profit
```

### Request 3

```text
Generate a monthly performance report.
```

Selected tools:

```text
get_sales_data
get_expense_data
get_employee_metrics
generate_excel_report
```

You do not necessarily need to manually define an `if-else` condition for every possible natural-language request.

However, predictable business workflows should still use deterministic orchestration wherever appropriate.

---

## 5.24 Sequential tool calling

Sequential calling is required when one function depends on the result of another.

### Example

User:

> Find the department with the lowest productivity and retrieve its employee performance report.

```text
get_department_metrics()
            ↓
identify_lowest_department()
            ↓
get_employee_performance(department_id)
            ↓
generate_report()
```

The employee performance tool cannot be executed until the department has been identified.

### Python example

```python
department_metrics = await get_department_metrics()

lowest_department = min(
    department_metrics,
    key=lambda x: x["productivity"]
)

employee_metrics = await get_employee_performance(
    lowest_department["department_id"]
)

report = await generate_report(
    employee_metrics
)
```

---

## 5.25 Parallel tool calling

Parallel calling allows multiple independent tools to execute concurrently.

User:

> Analyze sales, expenses and employee productivity for November.

These operations do not necessarily depend on one another.

```text
                    User Request
                         ↓
        ┌────────────────┼────────────────┐
        ↓                ↓                ↓
   Sales Tool       Expense Tool    Employee Tool
        ↓                ↓                ↓
        └────────────────┼────────────────┘
                         ↓
                   Consolidate
                         ↓
                   Final Report
```

### Sequential execution

| Tool | Execution time |
|---|---:|
| Sales | 3 seconds |
| Expenses | 4 seconds |
| Employee metrics | 2 seconds |
| Total | 9 seconds |

### Parallel execution

Ideal execution time is approximately:

\[
\max(3,4,2)=4\text{ seconds}
\]

Actual latency will include orchestration and other overhead.

### Python implementation

```python
import asyncio


async def fetch_business_metrics():

    sales, expenses, productivity = (
        await asyncio.gather(
            get_sales_data(),
            get_expense_data(),
            get_employee_metrics()
        )
    )

    return {
        "sales": sales,
        "expenses": expenses,
        "productivity": productivity
    }
```

This assumes all three functions are asynchronous.

### Parallel vs sequential execution

| Sequential | Parallel |
|---|---|
| Tools execute one after another | Independent tools execute concurrently |
| Suitable for dependent operations | Suitable for independent operations |
| Higher cumulative latency | Potentially lower latency |
| Easier dependency management | Requires concurrency control |
| Example: Find customer, then get invoices | Example: Retrieve sales and expenses |

---

## 5.26 Controlling concurrent tool executions

Suppose an LLM requests 100 independent document analysis operations.

Executing all of them simultaneously could overload your application, database or external APIs.

Use a semaphore to limit concurrency.

```python
import asyncio

semaphore = asyncio.Semaphore(5)


async def execute_with_limit(tool, arguments):

    async with semaphore:

        return await tool(**arguments)
```

```python
results = await asyncio.gather(
    *[
        execute_with_limit(tool, arguments)
        for arguments in argument_list
    ]
)
```

This limits active executions through this semaphore to five at a time.

For very large workloads, consider a bounded worker queue rather than creating all tasks in memory simultaneously.

This is particularly relevant to your existing asynchronous LLM services and document processing workloads.

---

# Part I: Advanced Tool Calling Concepts

## 5.27 What is a tool registry?

A tool registry maintains a mapping between available tool names and their actual implementations.

Instead of writing:

```python
if tool_name == "get_sales":
    get_sales()

elif tool_name == "get_expenses":
    get_expenses()

elif tool_name == "generate_report":
    generate_report()
```

Use a registry:

```python
TOOL_REGISTRY = {
    "get_sales": get_sales,
    "get_expenses": get_expenses,
    "generate_report": generate_report
}
```

Then:

```python
def execute_tool(
    tool_name: str,
    arguments: dict
):

    tool = TOOL_REGISTRY.get(tool_name)

    if tool is None:
        raise ValueError("Tool not allowed")

    return tool(**arguments)
```

In production, associate every registered function with its input schema, required permissions, timeout, execution policy and output validation.

### Advantages

| Advantage | Description |
|---|---|
| Extensibility | Easily register new tools |
| Maintainability | Avoid large conditional blocks |
| Security | Maintain an explicit allowlist |
| Observability | Centralize execution logging |
| Validation | Standardize argument checks |
| Scalability | Support many business functions |

Never dynamically execute arbitrary function names generated by an LLM using `eval()`.

---

## 5.28 What is tool routing?

Tool routing determines which tools should be made available for a particular request.

Suppose your enterprise AI application has 200 tools.

Providing all 200 definitions to every model request can:

- Increase input token consumption.
- Make tool selection more difficult.
- Increase the possibility of irrelevant tool calls.
- Expose unnecessary capabilities.
- Increase latency.

A tool router selects a smaller, relevant subset.

```text
User Query
     ↓
Intent Classification
     ↓
Tool Router
     ↓
Select Relevant Tool Group
     ↓
LLM
     ↓
Tool Execution
```

### Example

| User intent | Selected tool group |
|---|---|
| Financial analysis | Revenue, expenses, profit |
| HR analytics | Attendance, employee metrics |
| Inventory management | Stock, warehouse, purchase orders |
| Customer support | Tickets, refunds, subscriptions |
| Document analysis | Search, extraction, summarization |

Tool routing can be implemented using rules, embedding similarity, classification models or an LLM.

Authorization must be enforced independently of routing.

---

## 5.29 What is tool discovery?

Tool discovery allows an AI application to identify relevant available tools dynamically rather than hardcoding every tool into every request.

For example, an AI assistant connects to different business systems:

```text
ERP System       → 40 tools
CRM System       → 30 tools
HRMS System      → 25 tools
Database System  → 15 tools
Reporting System → 20 tools
```

A discovery mechanism identifies which capabilities are available and relevant.

This concept becomes especially important when working with **MCP (Model Context Protocol)**, which we will cover in Topic 10.

### Tool registry vs Tool routing vs Tool discovery

| Concept | Responsibility |
|---|---|
| Tool registry | Stores known tool definitions and implementations |
| Tool discovery | Identifies available tools |
| Tool routing | Selects relevant tools |
| Tool execution | Runs the selected operation |
| Tool validation | Verifies arguments and results |

---

## 5.30 What is a tool execution loop?

A tool execution loop allows an LLM to repeatedly call tools until the requested task is completed.

```text
User Objective
      ↓
LLM Decision
      ↓
Execute Tool
      ↓
Observe Result
      ↓
LLM Decision
      ↓
Execute Another Tool
      ↓
Observe Result
      ↓
Task Complete?
   /       \
 No         Yes
 ↓           ↓
Repeat   Final Output
```

### Example

User:

> Investigate why sales declined in November.

The execution might proceed as follows:

| Iteration | Tool selected | Result |
|---|---|---|
| 1 | `get_monthly_sales` | Sales declined by 20% |
| 2 | `get_regional_sales` | Western region declined significantly |
| 3 | `get_product_sales` | Electronics category declined |
| 4 | `get_inventory_data` | Several products were unavailable |
| 5 | `generate_findings` | Inventory shortages may have contributed |

The LLM dynamically determines which information to investigate next.

The final conclusion should distinguish observed correlations from verified causes.

This is the transition from ordinary function calling to agentic systems.

---

## 5.31 Streaming function calls

In streaming LLM APIs, a tool call and its arguments may arrive incrementally.

For example:

```text
Chunk 1: {"month":
Chunk 2: "2026-11",
Chunk 3: "region":
Chunk 4: "all"}
```

You must not execute the tool as soon as the first chunk arrives.

The correct execution flow is:

```text
Receive Tool Call Start
          ↓
Accumulate Argument Deltas
          ↓
Receive Tool Call Completion
          ↓
Parse Complete JSON
          ↓
Validate Arguments
          ↓
Execute Tool
          ↓
Return Tool Result
```

OpenAI and Anthropic expose provider-specific events or content blocks for handling streamed tool calls. [OpenAI Developers](https://developers.openai.com/api/docs/guides/function-calling?site_locale=en\&utm_source=chatgpt.com)

### Why is this important?

In your Interact implementation, you use asynchronous LLM streaming and tool-generated tabular answers.

You can explain that structured content must be accumulated and validated before treating it as a complete result, while independently streaming user-visible progress where appropriate.

---

# Part J: Error Handling and Reliability

## 5.32 Common tool execution errors

| Error | Example | Solution |
|---|---|---|
| Invalid arguments | Incorrect date format | Pydantic validation |
| Unknown tool | Model selects undefined function | Tool registry |
| Timeout | Database does not respond | Execution timeout |
| Rate limiting | External API returns HTTP 429 | Backoff and retries |
| Network error | External service unavailable | Bounded retries |
| Permission error | User requests restricted data | Backend authorization |
| Empty result | No sales data for requested period | Explicit missing-data response |
| Duplicate execution | Same email sent twice | Idempotency |
| Infinite loop | Repeated unsuccessful calls | Iteration limits |
| Invalid output | Tool returns malformed data | Output schema validation |

---

## 5.33 Timeouts

Never allow a tool to execute indefinitely.

```python
import asyncio


async def execute_tool(tool, arguments):

    try:

        return await asyncio.wait_for(
            tool(**arguments),
            timeout=10
        )

    except asyncio.TimeoutError:

        return {
            "success": False,
            "error": "Tool execution timed out"
        }
```

A timeout limits how long the application waits. For external operations, it does not necessarily guarantee that the remote operation has been cancelled.

---

## 5.34 Retry mechanism

Transient failures can occur because of network issues, API rate limits or temporary service unavailability.

```python
import asyncio
import random


async def execute_with_retry(
    tool,
    arguments,
    retries=3
):

    for attempt in range(retries):

        try:

            return await tool(**arguments)

        except (ConnectionError, TimeoutError):

            if attempt == retries - 1:
                raise

            delay = (
                2 ** attempt
                + random.uniform(0, 0.5)
            )

            await asyncio.sleep(delay)
```

This implements exponential backoff with jitter.

### When should you retry?

| Error | Retry? |
|---|---|
| Temporary network failure | Yes |
| Rate limit | Yes, respecting retry guidance |
| Temporary server failure | Usually yes |
| Invalid arguments | Not without correcting them |
| Unauthorized access | No |
| Invalid credentials | No |
| Business rule violation | No |
| Non-idempotent operation with uncertain outcome | Reconcile first |

Retries should be applied only when the operation and failure type make retrying safe.

---

## 5.35 What is idempotency?

Idempotency means that executing the same logical operation multiple times does not create unintended additional effects.

### Business example

An AI agent calls:

```python
send_invoice_email(invoice_id=101)
```

The email is successfully sent, but the application encounters a timeout before recording the response.

The agent retries.

Without idempotency:

```text
Email 1 → Sent
Email 2 → Sent again
```

With an appropriate idempotency mechanism:

```text
First request → Email sent
Duplicate request → Existing result returned
```

### Idempotency key

```python
idempotency_key = (
    "invoice-101-reminder-2026-12"
)
```

A production implementation should atomically register the operation using a database uniqueness constraint or supported external idempotency mechanism.

For operations such as email delivery, payment processing and ticket creation, you must also consider failures occurring between the external action and local database updates.

Idempotency is critical for autonomous business workflows.

---

## 5.36 What is a circuit breaker?

A circuit breaker temporarily prevents requests to an unhealthy external service.

Suppose the sales API is unavailable.

Without a circuit breaker:

```text
Request 1 → Failed
Request 2 → Failed
Request 3 → Failed
Request 4 → Failed
Request 5 → Failed
```

With a circuit breaker:

```text
Repeated Failures
        ↓
Circuit Opens
        ↓
Temporarily Reject New Calls
        ↓
Wait for Recovery Period
        ↓
Test Service
        ↓
Resume Normal Calls
```

| State | Meaning |
|---|---|
| Closed | Calls execute normally |
| Open | Calls are temporarily blocked |
| Half-open | Limited calls test service recovery |

This prevents cascading failures, reduces unnecessary workloads and improves service resilience.

---

# Part K: Tool Calling Security

## 5.37 Read-only tools vs Write tools

Not every tool should receive the same level of access.

| Read-only tool | Write tool |
|---|---|
| Retrieve sales data | Modify sales records |
| Read employee information | Update employee details |
| Search documents | Delete documents |
| Read invoices | Process payments |
| Retrieve customer tickets | Close customer tickets |
| Generate report preview | Send report externally |

Write operations generally require stronger authorization, validation and approval controls.

## 5.38 Human-in-the-loop (HITL)

Human-in-the-loop introduces human approval at critical decision points.

### Example

User:

> Generate the monthly financial report and send it to all directors.

```text
Retrieve Business Data
          ↓
Calculate Metrics
          ↓
Generate Report
          ↓
Validate Report
          ↓
Show Report Preview
          ↓
Request Human Approval
       /       \
   Reject      Approve
      ↓           ↓
    Revise      Send Email
```

The AI can prepare the complete report automatically while retaining human control over sensitive external actions.

### Which actions may require approval?

| Action | Approval consideration |
|---|---|
| Calculate business KPIs | Normally unnecessary |
| Retrieve authorized information | Normally unnecessary |
| Generate report preview | Normally unnecessary |
| Send confidential email | Recommended |
| Modify production records | Strongly recommended |
| Process refunds | Required according to policy and risk |
| Approve payments | Required according to policy |
| Delete business documents | Strongly recommended |

---

## 5.39 Preventing unauthorized tool execution

Suppose your application supports:

```python
get_employee_salary(employee_id)
```

The LLM generates:

```json
{
  "employee_id": 100
}
```

The backend must check whether the authenticated user is permitted to access that employee's salary.

```python
def execute_salary_tool(
    user,
    employee_id
):

    if not user.has_permission(
        "view_employee_salary"
    ):
        raise PermissionError("Access denied")

    if not can_access_employee(
        user,
        employee_id
    ):
        raise PermissionError("Access denied")

    return get_employee_salary(employee_id)
```

Notice that `user` is supplied by the authenticated backend context, not by the LLM.

An LLM must never be trusted to determine the identity or permission level of the requesting user.

### Important security principles

| Principle | Purpose |
|---|---|
| Least privilege | Give tools only necessary permissions |
| RBAC | Enforce role-based access |
| Tenant isolation | Prevent cross-organization data access |
| Input validation | Reject invalid arguments |
| Output filtering | Prevent unauthorized disclosure |
| Audit logging | Record tool execution |
| Human approval | Control high-risk operations |
| Sandboxing | Isolate code execution |
| Secret management | Keep API credentials outside model context |
| Execution limits | Prevent runaway workloads |

---

# Part L: Practical Business Project

## 5.40 Build an AI-powered business analytics assistant

This project would be an excellent practical demonstration for the job description because it combines AI automation, Python, database interaction, reporting and dashboard development.

### User capabilities

| User request | Required tools |
|---|---|
| What is our monthly revenue? | `get_revenue` |
| Which region performed best? | `get_regional_sales` |
| Why are sales declining? | Multiple analytics tools |
| Generate a profitability report | `get_revenue`, `get_expenses`, `generate_report` |
| Compare department productivity | `get_department_metrics` |
| Create an Excel MIS report | `generate_excel` |
| Show monthly revenue trends | `get_historical_sales`, `create_chart` |
| Send the report to management | `send_email` with approval |

### Suggested architecture

```text
             Streamlit / React Dashboard
                         ↓
                  FastAPI Backend
                         ↓
                Business AI Assistant
                         ↓
                    Tool Router
                         ↓
                 Tool Registry
                         ↓
 ┌──────────┬──────────┬──────────┬──────────┐
 │ Sales    │ Finance  │ HR       │ Reporting│
 │ Tools    │ Tools    │ Tools    │ Tools    │
 └──────────┴──────────┴──────────┴──────────┘
                         ↓
       PostgreSQL / Excel / APIs / CSV
                         ↓
                Verified Business Data
                         ↓
            LLM-Generated Business Insights
                         ↓
            Dashboard / PDF / Excel Report
```

### Suggested project structure

```text
business_ai/
│
├── app/
│   ├── api/
│   │   ├── chat.py
│   │   ├── reports.py
│   │   └── dashboard.py
│   │
│   ├── agents/
│   │   ├── business_agent.py
│   │   └── tool_executor.py
│   │
│   ├── tools/
│   │   ├── registry.py
│   │   ├── sales.py
│   │   ├── finance.py
│   │   ├── productivity.py
│   │   ├── reporting.py
│   │   └── email.py
│   │
│   ├── schemas/
│   │   ├── tool_arguments.py
│   │   └── reports.py
│   │
│   ├── services/
│   │   ├── llm_service.py
│   │   ├── analytics_service.py
│   │   └── validation_service.py
│   │
│   ├── prompts/
│   ├── database/
│   └── main.py
│
├── dashboard/
├── tests/
├── requirements.txt
└── docker-compose.yml
```

---

# Part M: Relating Function Calling to Your Existing Experience

You already have a practical example of function calling in your Interact module.

Your tabular document analysis implementation uses a tool similar to:

```python
emit_answers(
    authoritative_answer,
    minimised_answer
)
```

Instead of asking Claude to generate arbitrary text, you define a tool that represents the expected answer structure.

A simplified tool definition would look like this:

```json
{
  "name": "emit_answers",
  "description": "Return structured answers extracted from a document.",
  "input_schema": {
    "type": "object",
    "properties": {
      "authoritative_answer": {
        "type": "string"
      },
      "minimised_answer": {
        "type": "string"
      }
    },
    "required": [
      "authoritative_answer",
      "minimised_answer"
    ]
  }
}
```

### How to explain this in your interview

> In my document interaction project, I implemented LLM tool calling to generate structured answers from legal documents. Rather than relying on arbitrary text generation, I defined a tool schema containing the expected answer fields.
>
> The model generates structured tool inputs that the backend processes and converts into a predictable response format for the frontend. This supports tabular document comparison and makes the output easier to integrate into the application.
>
> I have also worked with asynchronous streaming, batch processing and retrieval-based document analysis. The same concepts can be extended to AI agents that interact with databases, APIs and automated reporting systems.

This is a stronger interview answer than merely saying you understand function calling theoretically.

Be careful to distinguish your existing structured-answer tool from an autonomous agent. Using a tool to emit an answer does not necessarily mean the application independently plans and executes multiple actions. 

---

# Part N: Important Interview Questions and Answers

## Q1. What is function calling in LLMs?

Function calling allows an LLM to generate structured requests for predefined functions. The application validates the arguments, executes the function and returns its result to the model.

## Q2. Does the LLM execute Python functions directly?

No. For client-side function calling, the model generates the function name and arguments. The application executes the actual function.

## Q3. What is the difference between structured output and function calling?

| Structured output | Function calling |
|---|---|
| Returns structured information | Requests execution of an operation |
| Suitable for information extraction | Suitable for external interactions |
| Can directly populate a dashboard | Can retrieve dashboard data |
| Does not inherently trigger actions | Can trigger authorized application actions |

Function calling can also be used as a mechanism for structured extraction.

## Q4. What is the difference between JSON Mode and Structured Outputs?

JSON Mode primarily ensures syntactically valid JSON under supported conditions. Structured Outputs enforce a defined schema, including required fields and supported data constraints.

## Q5. Why is Pydantic useful in AI applications?

Pydantic validates LLM outputs and tool arguments, enforces data types and business constraints, supports serialization and automatically generates JSON schemas.

## Q6. Does schema validation prevent hallucinations?

No. It ensures that the response has an acceptable structure. The actual values can still be incorrect and require source verification or business validation.

## Q7. How does an LLM determine which tool to use?

The model evaluates the user's request, available tool descriptions, argument schemas and current context to determine which permitted tool is relevant.

## Q8. What happens when a tool fails?

The application handles the exception, returns a structured error result and applies an appropriate retry policy. The model may then select an alternative action or inform the user that the required information is unavailable.

## Q9. How do you prevent an AI agent from running indefinitely?

I would implement maximum iteration limits, execution timeouts, token budgets, cost budgets, repeated-call detection and explicit completion conditions.

## Q10. What is parallel tool calling?

Parallel tool calling executes multiple independent operations concurrently. It reduces total execution latency when tools do not depend on one another.

## Q11. What is idempotency and why is it important?

Idempotency prevents repeated execution of the same logical request from producing duplicate unintended effects. It is especially important for emails, payments, database writes and other side-effect-producing operations.

## Q12. How would you secure an LLM that can access a company database?

I would use read-only credentials where appropriate, backend authorization, tenant isolation, predefined tools, parameterized queries, query restrictions, execution limits and audit logging.

The model would never receive unrestricted database access solely because it requested it.

## Q13. What is tool routing?

Tool routing selects a relevant subset of available tools based on user intent, task requirements and authorized capabilities.

## Q14. What is the difference between a tool and an agent?

A tool performs a specific operation, such as retrieving sales data.

An agent uses a model and orchestration logic to determine which tools to execute, process their results and work toward a broader objective.

## Q15. What is human-in-the-loop?

Human-in-the-loop is an architectural mechanism that introduces human review or approval at critical workflow stages, particularly before sensitive or irreversible actions.

## Q16. How would you expose 500 internal APIs to an AI agent?

I would organize APIs into business domains, register standardized tool definitions, implement dynamic tool discovery and routing, enforce access permissions and expose only the subset relevant to the current task.

## Q17. What is the difference between function calling and MCP?

Function calling is the mechanism through which a model requests a tool invocation.

MCP is a standardized protocol for connecting AI applications to external tools, resources and related capabilities.

An AI application can discover tools through MCP and subsequently use model function calling to request their execution.

## Q18. Can you build AI agents without LangChain or LangGraph?

Yes. A basic agent requires a model, tool definitions, an execution loop, state management and completion conditions. These can be implemented directly in Python.

Frameworks simplify orchestration but are not mandatory.

## Q19. How would you evaluate a tool-calling application?

| Metric | Meaning |
|---|---|
| Tool selection accuracy | Whether the correct tool was chosen |
| Argument accuracy | Whether correct parameters were generated |
| Schema compliance | Whether arguments satisfy the schema |
| Execution success rate | Percentage of successful executions |
| Task completion rate | Whether the objective was achieved |
| Unnecessary tool calls | Excess or irrelevant executions |
| Average iterations | Number of steps required |
| End-to-end latency | Total task completion time |
| Cost per task | Combined model and execution costs |
| Unauthorized action rate | Frequency of prohibited execution attempts |

## Q20. How would you build an automated MIS reporting agent?

I would integrate business data sources through Python tools, calculate KPIs using Pandas or SQL, provide verified metrics to the LLM, generate structured management insights and create Excel or PDF reports.

I would implement scheduling, validation, access control, monitoring and human approval where required.

For predictable daily reports, I would prefer a deterministic workflow. For exploratory analysis and investigation, I would introduce dynamic agent capabilities.

---

# Part O: Scenario-Based Interview Questions

## Scenario 1: The LLM calls the wrong tool.

**Solution:** Improve tool descriptions, remove overlapping responsibilities, add relevant examples, introduce tool routing and evaluate tool selection accuracy using representative requests.

## Scenario 2: The LLM generates invalid arguments.

**Solution:** Use provider-supported strict schemas, Pydantic validation and a limited correction loop. Never execute invalid arguments.

## Scenario 3: The agent sends the same report multiple times.

**Solution:** Implement idempotency keys, execution records, atomic operation registration and appropriate handling of uncertain external execution outcomes.

## Scenario 4: The agent repeatedly calls a failing API.

**Solution:** Implement bounded retries, exponential backoff, circuit breakers, execution budgets and repeated-call detection.

## Scenario 5: A user asks an agent to delete all database records.

**Solution:** Prevent unauthorized operations using least-privilege credentials, backend authorization and tool allowlists. Sensitive destructive operations should require appropriate approval.

## Scenario 6: Tool definitions are consuming too many tokens.

**Solution:** Implement dynamic tool routing, relevant tool discovery, concise descriptions and caching where supported.

## Scenario 7: Your AI-powered dashboard takes 30 seconds to respond.

**Solution:** Profile the complete execution pipeline, parallelize independent calls, optimize database queries, cache verified results, reduce unnecessary model calls and stream appropriate progress information.

## Scenario 8: The LLM generates a valid financial report containing incorrect numbers.

**Solution:** Calculate metrics deterministically, verify generated claims against source data and apply business validation before publication. Schema validation alone is insufficient.

---

# Revision Cheat Sheet

| Term | One-line explanation |
|---|---|
| Structured output | Machine-readable model response |
| JSON Mode | Generation constrained to JSON syntax |
| JSON Schema | Defines acceptable JSON structure |
| Pydantic | Python data validation library |
| Strict validation | Restricts automatic type conversion |
| Constrained decoding | Restricts generation to permitted tokens |
| Function calling | Model-generated request to execute a function |
| Tool calling | Model request to use an external capability |
| Tool definition | Description of an available capability |
| Tool arguments | Parameters generated for execution |
| Tool result | Data returned after execution |
| Tool choice | Controls whether and which tools can be selected |
| Tool registry | Mapping of tool names to implementations |
| Tool routing | Selection of relevant tools |
| Tool discovery | Identification of available capabilities |
| Tool execution loop | Repeated model-driven tool execution |
| Parallel execution | Concurrent execution of independent operations |
| Sequential execution | Execution according to dependencies |
| Semaphore | Limits concurrent executions |
| Timeout | Limits how long an operation is awaited |
| Exponential backoff | Increasing delay between retries |
| Idempotency | Prevents unintended duplicate effects |
| Circuit breaker | Temporarily blocks calls to unhealthy services |
| Human-in-the-loop | Human oversight of critical operations |
| MCP | Standard protocol connecting AI apps to external capabilities |
| RBAC | Role-based access control |
| Audit logging | Records operations for monitoring and accountability |

# What should you prioritize for this interview?

| Concept | Priority |
|---|---|
| Function calling fundamentals | Very High |
| Structured outputs | Very High |
| JSON Schema | Very High |
| Pydantic | Very High |
| Tool execution lifecycle | Very High |
| Building tool-enabled AI applications | Very High |
| Dynamic tool selection | Very High |
| Sequential and parallel calling | Very High |
| Human-in-the-loop | Very High |
| Tool security | Very High |
| Retry and error handling | Very High |
| Tool execution loops | Very High |
| Tool registry | High |
| Tool routing | High |
| Idempotency | High |
| Tool discovery | High |
| Streaming tool calls | High |
| Constrained decoding internals | Medium |
| Circuit breakers | Medium |

**The most important takeaway:** An LLM becomes significantly more useful for business automation when it can interact with real systems through controlled, validated and authorized tools.

---

**Preparation progress: 5/48 topics (10.42%)**

Completed:

- ✅ Topic 1: AI, ML, Deep Learning and Generative AI
- ✅ Topic 2: LLM Fundamentals and Internal Working
- ✅ Topic 3: Tokens, Embeddings, Transformers and Attention
- ✅ Topic 4: Prompt Engineering
- ✅ Topic 5: Structured Output and Function Calling

**Next: Topic 6 — Retrieval-Augmented Generation (RAG)**

We will cover:

- Traditional RAG architecture
- Document ingestion pipelines
- Chunking strategies
- Vector databases and indexing
- Hybrid search and reranking
- Query rewriting and decomposition
- Advanced RAG
- Agentic RAG
- GraphRAG
- Hierarchical RAG
- Self-RAG and Corrective RAG
- Retrieval and generation evaluation
- RAG optimization for millions of documents
- AWS Bedrock Knowledge Bases
- Production-level Python implementations
- Scenario-based interview questions

This will be particularly relevant to your existing legal document analysis experience and OfflineLM project.
