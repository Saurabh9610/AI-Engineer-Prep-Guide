# Topic 14: AI-Assisted Coding and Development

This topic directly addresses the following responsibilities in your AI Engineer job description:

- Leverage AI tools and LLMs to accelerate software development.
- Use AI-assisted coding to improve development productivity.
- Develop Python scripts, applications and automation utilities.
- Set up AI agents to automate routine development processes.

As a developer, you should know more than how to generate code using ChatGPT. You should understand how AI coding assistants work internally, how they understand repositories, how coding agents execute tasks and how to ensure generated code is secure, efficient and maintainable.

# Part A: AI-Assisted Software Development Fundamentals

## 14.1 What is AI-assisted coding?

AI-assisted coding is the use of artificial intelligence to support software development activities throughout the software development lifecycle.

It includes code generation, debugging, refactoring, testing, documentation, architecture design, performance optimization, code review and deployment configuration.

### Traditional development vs AI-assisted development

| Traditional development | AI-assisted development |
|---|---|
| Manually write boilerplate | Generate boilerplate using AI |
| Search documentation manually | AI retrieves and explains documentation |
| Investigate errors manually | AI assists with debugging |
| Manually write test cases | AI proposes test cases |
| Review code independently | AI assists with identifying problems |
| Manually document APIs | AI generates initial documentation |
| Developer designs architecture | AI helps evaluate architectural alternatives |

The developer remains responsible for correctness, security and architectural decisions.

---

## 14.2 Different levels of AI-assisted development

| Level | Capability | Example |
|---|---|---|
| 1 | Code completion | Complete a Python function |
| 2 | Code generation | Generate a FastAPI endpoint |
| 3 | Code understanding | Explain an existing repository |
| 4 | Code editing | Modify multiple functions |
| 5 | Tool-enabled coding | Read files, edit code and execute tests |
| 6 | Agentic development | Plan and execute a multi-file implementation |
| 7 | Development automation | Automate testing, reviewing and preparing pull requests |

This is an illustrative classification rather than an official industry standard.

### Example

Suppose you want to implement an authentication module.

A basic coding assistant generates a login function.

A coding agent can potentially:

```text
Inspect Existing Repository
          ↓
Identify Authentication Architecture
          ↓
Inspect Database Models
          ↓
Create Implementation Plan
          ↓
Modify Required Files
          ↓
Generate Test Cases
          ↓
Execute Tests
          ↓
Fix Detected Problems
          ↓
Present Code Changes for Review
```

The second approach involves agentic software development because the system can dynamically select actions based on intermediate results.

---

## 14.3 What is vibe coding?

Vibe coding generally refers to a development approach in which a person describes desired functionality in natural language and relies heavily on AI to generate and modify the implementation, often without examining every line of code.

### Example

```text
User:
Build a dashboard with sales analytics,
user authentication, Excel uploads and
AI-generated insights.

AI:
Generates application.

User:
Make the dashboard more modern.

AI:
Modifies application.
```

### Advantages and limitations

| Advantages | Limitations |
|---|---|
| Rapid prototyping | Hidden implementation problems |
| Lower initial development effort | Security vulnerabilities |
| Useful for exploring ideas | Difficult long-term maintenance |
| Accessible to non-developers | Architectural inconsistencies |
| Fast UI development | Potentially unnecessary dependencies |

### Interview perspective

For professional software development, I would use AI to accelerate implementation while maintaining ownership of architecture, code quality, security, testing and deployment.

**AI-assisted engineering is not the same as blindly accepting AI-generated code.**

---

# Part B: AI Coding Assistants and Coding Agents

## 14.4 What is an AI coding assistant?

An AI coding assistant helps developers write, understand, modify and debug code using language models.

An assistant typically receives some combination of:

```text
Current File
Selected Code
Cursor Position
User Instructions
Relevant Repository Files
Compiler Errors
Conversation History
         ↓
        LLM
         ↓
Code Suggestion / Explanation / Edit
```

The quality of the output depends heavily on the relevance and completeness of the supplied codebase context.

## 14.5 Popular AI coding tools

| Tool | Primary purpose | Suitable for |
|---|---|---|
| GitHub Copilot | IDE-assisted coding and coding agents | Everyday software development |
| Cursor | AI-powered code editor | Repository-level development |
| Claude Code | Agentic coding through terminal and other interfaces | Complex backend development |
| OpenAI Codex | Coding agent with local and cloud execution options | Implementation, debugging and code review |
| Windsurf | AI-powered development environment | Agent-assisted development |
| Cline | Tool-enabled coding assistant | File editing and terminal operations |
| Aider | Terminal-based AI pair programming | Git-based code modifications |
| Continue | Configurable AI coding assistant | Custom and local model integrations |
| ChatGPT | General-purpose AI development assistance | Architecture, debugging and implementation guidance |

You do not need to master every tool. Understanding the underlying architecture is more important than memorizing product features.

### GitHub Copilot

GitHub Copilot provides coding assistance within development environments. Its agent capabilities can identify files that require modification, propose changes, run commands and iterate based on failures. [GitHub Docs](https://docs.github.com/en/copilot/how-tos/copilot-in-your-ide/use-copilot-agents/use-agent-mode?tool=vscode\&utm_source=chatgpt.com)

### Claude Code

Claude Code is an agentic coding tool that can inspect repositories, modify files, execute commands and support reusable development procedures through skills, hooks, subagents and MCP integrations. [Claude](https://code.claude.com/docs/en/overview?_rsc=1w3nc\&utm_source=chatgpt.com)

### OpenAI Codex

Codex is a coding-agent ecosystem that can perform software engineering tasks using repository context, tool execution and an iterative agent loop. It also supports repository-level guidance through `AGENTS.md`. [OpenAI](https://openai.com/index/unrolling-the-codex-agent-loop/?utm_source=chatgpt.com)

---

## 14.6 Coding assistant vs coding agent

| Coding assistant | Coding agent |
|---|---|
| Suggests code | Can implement complete tasks |
| Usually responds to individual requests | Can execute multi-step objectives |
| Developer selects relevant context | Can discover relevant files |
| Developer manually runs commands | Can execute authorized commands |
| Limited autonomous iteration | Can iterate based on execution results |
| Example: Complete a function | Example: Implement an API with tests |

### Coding agent architecture

```text
Developer Objective
        ↓
Repository Exploration
        ↓
Implementation Planning
        ↓
File Reading and Editing
        ↓
Execute Tests / Linter
        ↓
Observe Errors
        ↓
Modify Implementation
        ↓
Validate Results
        ↓
Present Changes
```

This follows the same agent-loop principles discussed in Topic 7.

---

# Part C: How AI Coding Tools Work Internally

## 14.7 What is Fill-in-the-Middle (FIM)?

Traditional autoregressive language models predict the next token using preceding context.

However, coding assistants frequently need to generate code in the middle of an existing file.

Consider:

```python
def calculate_profit(revenue, expenses):

    # Cursor is here

    return profit
```

The assistant should understand both the preceding and following code.

### FIM architecture

```text
Prefix:
def calculate_profit(revenue, expenses):

Suffix:
    return profit

Missing Middle:
    profit = revenue - expenses
```

Fill-in-the-Middle training enables compatible models to generate missing code using both surrounding regions.

### Next-token prediction vs FIM

| Next-token prediction | Fill-in-the-Middle |
|---|---|
| Uses preceding context | Uses preceding and following context |
| Generates continuation | Generates missing content |
| Suitable for general generation | Particularly useful for code completion |

Not every coding assistant relies exclusively on FIM. Modern systems can also use instruction-following models and explicit editing tools.

---

## 14.8 How does an AI understand an entire repository?

Suppose your project contains 10,000 files.

Providing the complete repository to the LLM for every request would be expensive and could exceed its context window.

Instead, coding systems use repository discovery and retrieval techniques.

```text
Repository
    ↓
Identify Relevant Files
    ↓
Search Symbols / Keywords / Semantics
    ↓
Retrieve Relevant Code
    ↓
Construct Model Context
    ↓
Generate or Modify Code
```

### Techniques used

| Technique | Purpose |
|---|---|
| Keyword search | Find exact identifiers |
| Regex search | Find code patterns |
| Semantic search | Find conceptually related code |
| AST parsing | Understand code structure |
| Dependency analysis | Identify related modules |
| Symbol indexing | Locate functions and classes |
| Git history | Understand previous modifications |
| Repository maps | Provide a compact repository overview |
| Language Server Protocol | Retrieve language-aware information |

Different coding products combine these techniques differently. Not every coding agent uses a vector database or embedding-based indexing.

---

## 14.9 What is codebase indexing?

Codebase indexing organizes repository information so relevant code can be located efficiently.

A possible embedding-based architecture is:

```text
Source Code
     ↓
Parse Files
     ↓
Extract Functions and Classes
     ↓
Chunk Code
     ↓
Generate Embeddings
     ↓
Store Searchable Index
     ↓
Retrieve Relevant Code for Queries
```

Suppose you ask:

> Find where user authentication tokens are validated.

Semantic search may retrieve authentication middleware even when the file does not contain those exact words.

Keyword or symbol search may then identify the exact validation function.

### Code indexing vs document indexing

| Document indexing | Code indexing |
|---|---|
| Paragraph-based chunking | Function and class-based chunking |
| Document metadata | File paths and symbols |
| Semantic relationships | Imports and dependencies |
| Retrieve evidence | Retrieve implementation context |
| Natural-language focus | Structural and semantic focus |

For code, preserving syntax and relationships between functions is particularly important.

---

## 14.10 What is an AST?

AST stands for **Abstract Syntax Tree**.

An AST represents source code as a structured tree describing its syntax.

Consider:

```python
def add(a, b):
    return a + b
```

Conceptual AST:

```text
FunctionDefinition: add
       │
       ├── Argument: a
       ├── Argument: b
       └── Return
             └── BinaryOperation
                   ├── a
                   ├── Add
                   └── b
```

### Python implementation

```python
import ast

code = """
def add(a, b):
    return a + b
"""

tree = ast.parse(code)

print(ast.dump(tree, indent=4))
```

### Why is AST useful for coding agents?

An AST can help applications identify functions, classes, imports, expressions and structural relationships.

It supports:

- Syntax-aware code chunking.
- Static code analysis.
- Dependency identification.
- Symbol extraction.
- Automated refactoring.
- Detection of selected undesirable operations.

An AST helps understand code structure, but it does not independently guarantee correctness or security.

---

## 14.11 Extract functions using AST

```python
import ast


def extract_functions(code):

    tree = ast.parse(code)

    functions = []

    for node in ast.walk(tree):

        if isinstance(
            node,
            (ast.FunctionDef, ast.AsyncFunctionDef)
        ):

            functions.append({

                "name": node.name,

                "start_line": node.lineno,

                "end_line": node.end_lineno,

                "code": ast.get_source_segment(
                    code,
                    node
                )
            })

    return functions
```

Usage:

```python
code = """
def calculate_revenue(sales):
    return sum(sales)


def calculate_profit(revenue, expenses):
    return revenue - expenses
"""

print(extract_functions(code))
```

This is a simple starting point for building a Python-aware repository index.

---

## 14.12 What is Tree-sitter?

Tree-sitter is a parsing system that can produce and incrementally update syntax trees for supported programming languages.

Unlike Python's built-in AST module, which is specific to Python, Tree-sitter supports multiple languages through language-specific grammars.

| Python AST | Tree-sitter |
|---|---|
| Python-specific | Supports multiple languages |
| Abstract syntax representation | Concrete syntax-oriented representation |
| Included in Python | External library |
| Suitable for Python analysis | Suitable for multilingual repositories |
| Generally parses complete input | Supports incremental parsing |

A coding assistant working with Python, JavaScript, TypeScript, Rust and other languages can use language-aware parsing to understand repository structure.

---

## 14.13 What is LSP?

LSP stands for **Language Server Protocol**.

It standardizes communication between development editors and language servers.

```text
VS Code / Code Editor
          ↓
         LSP
          ↓
    Language Server
          ↓
 Analyze Source Code
```

A language server may provide capabilities such as:

| Capability | Example |
|---|---|
| Go to definition | Find where a function is implemented |
| Find references | Identify callers of a function |
| Diagnostics | Detect syntax or type errors |
| Hover information | Display function documentation |
| Autocompletion | Suggest valid symbols |
| Rename | Rename symbols across files |

A coding agent can benefit from these capabilities instead of relying exclusively on text-based search.

---

## 14.14 Repository maps

A repository map is a compact representation of important files, symbols and structural relationships.

For example:

```text
backend/
├── main.py
│   └── create_app()
├── api/
│   └── reports.py
│       ├── generate_report()
│       └── get_report_status()
├── services/
│   ├── llm_service.py
│   │   └── call_llm()
│   └── report_service.py
│       └── build_report()
└── models/
    └── report.py
        └── ReportExecution
```

The agent can first inspect this compact representation and then retrieve the relevant source code.

This is another example of progressive disclosure and context engineering.

---

# Part D: Specification-Driven Development

## 14.15 What is specification-driven development?

Specification-driven development begins with a clear description of required behavior, technical constraints and acceptance criteria before implementation.

### Poor coding prompt

```text
Build a reporting application.
```

The model must make too many assumptions.

### Better specification

```text
Build a Python-based MIS reporting application.

Technology:
- FastAPI
- PostgreSQL
- Pandas
- Streamlit

Functional requirements:
- Upload CSV and Excel files.
- Validate required columns.
- Calculate revenue, expenses and profitability.
- Generate AI-powered insights.
- Export Excel and PDF reports.

Non-functional requirements:
- Tenant-level data isolation.
- Background processing for large reports.
- Structured error responses.
- Audit logging.

Acceptance criteria:
- Invalid files return HTTP 422.
- Duplicate transactions are detected.
- Financial calculations are deterministic.
- Report generation has automated tests.
```

The second prompt gives the coding agent a much clearer objective.

---

## 14.16 Recommended AI-assisted development lifecycle

```text
Business Requirements
         ↓
Technical Specification
         ↓
Architecture Design
         ↓
Implementation Plan
         ↓
Small Development Tasks
         ↓
AI-Assisted Implementation
         ↓
Automated Testing
         ↓
Code Review
         ↓
Security Validation
         ↓
Deployment
         ↓
Monitoring
```

### AI across the SDLC

SDLC stands for **Software Development Life Cycle**.

| SDLC stage | AI application |
|---|---|
| Requirements | Clarify requirements and identify gaps |
| Design | Compare architectural alternatives |
| Development | Generate and modify code |
| Testing | Generate test cases |
| Review | Identify defects and security concerns |
| Deployment | Assist with Docker and CI/CD configuration |
| Maintenance | Investigate bugs and refactor code |
| Documentation | Generate API and developer documentation |

The developer approves important design decisions throughout the process.

---

## 14.17 What are acceptance criteria?

Acceptance criteria define the conditions that must be satisfied before a feature is considered complete.

### Example: Report generation API

```text
Feature:
Generate monthly MIS reports.

Acceptance criteria:

1. Authenticated users can request reports.
2. Unauthorized users cannot access other tenants' reports.
3. Invalid reporting periods return HTTP 422.
4. Large reports execute asynchronously.
5. The endpoint returns a report execution ID.
6. Duplicate execution requests reuse the existing job.
7. Completed reports can be downloaded.
8. Failed executions record diagnostic information.
9. Automated tests cover success and failure cases.
```

Coding agents perform better when they have measurable completion conditions rather than vague instructions such as "make the application production-ready."

---

# Part E: Repository-Level AI Instructions

## 14.18 What is `AGENTS.md`?

`AGENTS.md` is a repository guidance file supported by coding agents such as Codex. It provides persistent project instructions, coding conventions and development procedures. [ChatGPT Learn](https://learn.chatgpt.com/docs/customization/overview?utm_source=chatgpt.com)

Instead of repeatedly telling the AI which frameworks you use and how your application is organized, you maintain repository-level instructions.

### Example structure

```text
my_project/
├── AGENTS.md
├── backend/
│   ├── AGENTS.md
│   └── app/
├── frontend/
│   ├── AGENTS.md
│   └── src/
├── tests/
└── README.md
```

Agents that support scoped instructions can apply different guidance to different repository directories.

---

## 14.19 Example `AGENTS.md` for your Python projects

```markdown
# Project Instructions

## Technology Stack

- Python
- Django
- FastAPI
- PostgreSQL
- Redis Streams
- Next.js

## Python Guidelines

- Use type annotations.
- Prefer readable and maintainable code.
- Avoid blocking I/O inside asynchronous functions.
- Use appropriate exception handling.
- Avoid unnecessary database queries.
- Use parameterized SQL.
- Never hardcode credentials.

## Database Guidelines

- Preserve tenant-level data isolation.
- Use transactions for related database operations.
- Avoid N+1 queries.
- Create migrations for schema changes.
- Do not modify production data during testing.

## LLM Integration

- Validate structured model outputs.
- Handle rate limits and transient failures.
- Track input and output token usage.
- Support cancellation for long-running tasks.
- Preserve source citations.
- Do not invent unsupported information.

## Testing

- Add tests for new functionality.
- Test success and failure scenarios.
- Run pytest before completing changes.
- Do not remove existing tests to hide failures.

## Completion Requirements

- Review the final Git diff.
- Document significant architectural changes.
- Report test results accurately.
- Identify unresolved limitations.
```

This would be particularly useful for maintaining consistent AI-assisted development across your FastAPI, Django and document-processing projects.

---

## 14.20 `AGENTS.md` vs `CLAUDE.md` vs Skills

| Component | Purpose |
|---|---|
| `AGENTS.md` | Persistent repository-level coding guidance |
| `CLAUDE.md` | Project guidance for Claude Code |
| `SKILL.md` | Reusable task-specific instructions |
| Hooks | Automatically execute configured actions |
| MCP | Connect coding agents with external capabilities |
| README | General project documentation |

Claude Code distinguishes persistent project guidance, reusable skills, lifecycle hooks and delegated subagents as separate customization mechanisms. [Claude](https://claude.com/resources/articles/steering-claude-code-skills-hooks-rules-subagents-and-more?38d7aa68_sort_date=desc\&fcdaa149_sort_date=desc\&utm_source=chatgpt.com)

### Example

```text
AGENTS.md:
Always use Python type annotations.

SKILL.md:
Follow this process when optimizing Python code.

Hook:
Automatically execute Ruff after editing Python files.

MCP:
Retrieve current API documentation.

Subagent:
Review database performance independently.
```

---

# Part F: AI-Assisted Debugging

## 14.21 What is debugging?

Debugging is the systematic process of identifying, understanding and correcting software defects.

### Debugging workflow

```text
Error Reported
      ↓
Reproduce Error
      ↓
Inspect Stack Trace
      ↓
Identify Root Cause
      ↓
Implement Minimal Fix
      ↓
Run Regression Tests
      ↓
Verify Resolution
```

AI can accelerate each stage, but the developer should verify the actual root cause.

---

## 14.22 Practical example: Blocking an asynchronous application

Consider this FastAPI code:

```python
import requests

from fastapi import FastAPI

app = FastAPI()


@app.get("/sales")
async def get_sales():

    response = requests.get(
        "https://api.example.com/sales"
    )

    return response.json()
```

### Problem

`requests.get()` performs blocking network I/O.

Although the route is declared using `async def`, the synchronous HTTP request can block the event loop.

### Improved implementation

```python
import httpx

from fastapi import FastAPI

app = FastAPI()


@app.get("/sales")
async def get_sales():

    async with httpx.AsyncClient(
        timeout=15
    ) as client:

        response = await client.get(
            "https://api.example.com/sales"
        )

        response.raise_for_status()

        return response.json()
```

For production applications, a reusable HTTP client managed through the application lifecycle can improve connection pooling.

### What should you ask the coding agent?

```text
Investigate whether this endpoint blocks the
FastAPI event loop.

Explain the root cause.

Implement the smallest reliable fix.

Preserve the existing response contract.

Add tests covering successful requests,
timeouts and external API failures.
```

This prompt focuses on diagnosis and validation rather than merely requesting a code rewrite.

---

## 14.23 Debugging prompts: What information should you provide?

| Information | Why it matters |
|---|---|
| Expected behavior | Defines correct functionality |
| Actual behavior | Identifies the discrepancy |
| Stack trace | Locates the failure |
| Relevant source code | Provides implementation context |
| Steps to reproduce | Enables verification |
| Dependency versions | Identifies compatibility issues |
| Runtime environment | Identifies OS or configuration differences |
| Recent code changes | Helps locate regressions |
| Constraints | Prevents unnecessary modifications |

### Avoid

```text
My code is not working. Fix it.
```

### Prefer

```text
The FastAPI streaming endpoint raises an error
when the client cancels a request.

Expected behavior:
- Stop the active LLM operation.
- Mark the session as stopped.
- Release allocated resources.
- Preserve completed response content.

Investigate cancellation handling and async
generator cleanup.

Do not modify unrelated endpoints.

Add regression tests for client cancellation.
```

This is similar to the type of asynchronous streaming and cancellation behavior you have worked with in your Interact application.

---

# Part G: AI-Assisted Refactoring

## 14.24 What is refactoring?

Refactoring improves the internal structure of code while preserving its intended external behavior.

### Before refactoring

```python
def process_report(data):

    revenue = 0
    expenses = 0

    for row in data:

        revenue += row["revenue"]
        expenses += row["expenses"]

    profit = revenue - expenses

    return {
        "revenue": revenue,
        "expenses": expenses,
        "profit": profit
    }
```

### After refactoring

```python
def calculate_totals(data):

    revenue = sum(
        row["revenue"]
        for row in data
    )

    expenses = sum(
        row["expenses"]
        for row in data
    )

    return revenue, expenses


def process_report(data):

    revenue, expenses = calculate_totals(
        data
    )

    return {
        "revenue": revenue,
        "expenses": expenses,
        "profit": revenue - expenses
    }
```

The second version separates calculation responsibilities, although the original implementation may be more efficient for a single-pass workload.

Refactoring should improve maintainability without introducing unnecessary performance regressions.

---

## 14.25 Refactoring vs optimization

| Refactoring | Optimization |
|---|---|
| Improves code structure | Improves resource efficiency |
| Focuses on maintainability | Focuses on execution time or memory |
| Preserves intended behavior | Preserves intended behavior |
| Example: Extract reusable function | Example: Replace quadratic algorithm |

An AI-generated refactor is not automatically a performance optimization.

---

## 14.26 Example: Algorithm optimization

Suppose you need to identify duplicate document IDs.

### Inefficient implementation

```python
def find_duplicates(ids):

    duplicates = set()

    for i in range(len(ids)):

        for j in range(i + 1, len(ids)):

            if ids[i] == ids[j]:

                duplicates.add(ids[i])

    return duplicates
```

Time complexity:

\[
O(n^2)
\]

### Optimized implementation

```python
def find_duplicates(ids):

    seen = set()

    duplicates = set()

    for item in ids:

        if item in seen:

            duplicates.add(item)

        else:

            seen.add(item)

    return duplicates
```

Expected average time complexity:

\[
O(n)
\]

Additional space complexity:

\[
O(n)
\]

For one million document IDs, reducing quadratic work to expected linear work can be far more valuable than minor syntax optimizations.

This example is particularly relevant to large-scale judicial document deduplication.

---

## 14.27 Benchmark AI-generated optimizations

Never claim that AI-generated code is faster without measuring it.

```python
from timeit import repeat

data = list(range(5000)) + [10, 20, 30]

times = repeat(

    lambda: find_duplicates(data),

    repeat=5,

    number=10
)

print(
    "Best average time:",
    min(times) / 10
)
```

### Memory profiling

```python
import tracemalloc

tracemalloc.start()

result = find_duplicates(data)

current, peak = (
    tracemalloc.get_traced_memory()
)

tracemalloc.stop()

print("Peak Python allocation:", peak)
```

`tracemalloc` measures traced Python memory allocations, not necessarily the complete native memory consumption of every external library.

### Common performance tools

| Tool | Purpose |
|---|---|
| `timeit` | Measure execution time |
| `cProfile` | Function-level CPU profiling |
| `tracemalloc` | Python allocation tracking |
| `py-spy` | Sampling-based Python profiling |
| `psutil` | Process and system resource monitoring |
| PostgreSQL `EXPLAIN ANALYZE` | Database query performance analysis |

---

# Part H: AI-Assisted Testing

## 14.28 Why is testing essential for AI-generated code?

An LLM can produce code that:

- Looks correct but fails on edge cases.
- Introduces security vulnerabilities.
- Changes an existing API contract.
- Mishandles asynchronous execution.
- Uses deprecated or nonexistent APIs.
- Incorrectly implements business rules.

Automated testing provides independent evidence of implementation correctness.

---

## 14.29 Different types of software testing

| Test type | Purpose | Example |
|---|---|---|
| Unit test | Test an individual function | Profit calculation |
| Integration test | Test components working together | API and PostgreSQL |
| End-to-end test | Test complete user workflow | Upload file and download report |
| Regression test | Prevent previously fixed bugs | Cancel and retry LLM processing |
| Performance test | Measure speed and resource usage | Process 100,000 documents |
| Security test | Identify vulnerabilities | Cross-tenant access |
| Contract test | Verify service interfaces | FastAPI response schema |
| Smoke test | Check essential application functionality | Application starts successfully |

---

## 14.30 Practical unit testing with Pytest

Application code:

```python
def calculate_profit_margin(
    revenue,
    expenses
):

    if revenue == 0:

        return None

    return (
        (revenue - expenses)
        / revenue
        * 100
    )
```

Test file:

```python
import pytest

from analytics import calculate_profit_margin


@pytest.mark.parametrize(

    "revenue,expenses,expected",

    [
        (1000, 700, 30),
        (1000, 1000, 0),
        (1000, 1200, -20),
        (0, 500, None)
    ]
)

def test_profit_margin(
    revenue,
    expenses,
    expected
):

    result = calculate_profit_margin(
        revenue,
        expenses
    )

    if expected is None:

        assert result is None

    else:

        assert result == pytest.approx(
            expected
        )
```

Run:

```bash
pytest -q
```

The test suite verifies profitable, break-even, loss-making and zero-revenue scenarios.

---

## 14.31 What is Test-Driven Development (TDD)?

TDD involves writing tests before implementing functionality.

```text
RED
Write a test that fails
       ↓
GREEN
Implement functionality to pass the test
       ↓
REFACTOR
Improve implementation while preserving behavior
       ↓
Repeat
```

### AI-assisted TDD

```text
Developer Defines Acceptance Criteria
             ↓
AI Generates Test Cases
             ↓
Developer Reviews Tests
             ↓
AI Implements Functionality
             ↓
Execute Tests
             ↓
Review and Refactor
```

This is generally more controlled than asking an AI agent to generate an entire application and adding tests afterward.

---

## 14.32 Mocking external APIs

Suppose your application calls an external LLM API.

You should not necessarily execute a real paid LLM request in every unit test.

### Mocking example

```python
from unittest.mock import Mock


def generate_summary(client, text):

    response = client.generate(text)

    return response["summary"]
```

Test:

```python
def test_generate_summary():

    client = Mock()

    client.generate.return_value = {

        "summary": "Revenue declined by 30%."
    }

    result = generate_summary(
        client,
        "Business data"
    )

    assert result == (
        "Revenue declined by 30%."
    )

    client.generate.assert_called_once_with(
        "Business data"
    )
```

This is useful for testing application logic independently of model latency, availability and cost.

### What should be mocked?

| Dependency | Testing approach |
|---|---|
| LLM API | Mock in unit tests |
| Email delivery | Mock or test provider |
| External ERP API | Mock or sandbox |
| S3 storage | Mock or test environment |
| Database | Test database for integration tests |
| Redis | Test instance or appropriate simulation |

Mocked tests should be supplemented with real integration tests where necessary.

---

## 14.33 AI-generated test limitations

A coding agent might generate tests that simply confirm its own incorrect assumptions.

For example, if the application incorrectly defines profit as revenue plus expenses, the AI might generate a test expecting that same incorrect result.

### Prevention

- Derive tests from business requirements independently.
- Include boundary and negative test cases.
- Review generated assertions.
- Maintain existing regression tests.
- Test against known reference datasets.
- Use integration and end-to-end tests.

**Passing tests only establishes that the tested conditions passed. It does not prove that the entire application is correct.**

---

# Part I: AI-Assisted Code Review

## 14.34 What is code review?

Code review examines source code modifications to identify defects, security risks, maintainability issues and deviations from requirements.

### AI code review workflow

```text
Git Diff
    ↓
Retrieve Relevant Context
    ↓
Analyze Modified Code
    ↓
Identify Potential Problems
    ↓
Generate Review Findings
    ↓
Developer Verifies Findings
    ↓
Implement Required Fixes
```

### Review categories

| Category | Questions |
|---|---|
| Correctness | Does the implementation satisfy requirements? |
| Security | Can unauthorized users access data? |
| Performance | Are there unnecessary queries or allocations? |
| Concurrency | Can race conditions occur? |
| Reliability | Are errors and retries handled? |
| Maintainability | Is the code understandable? |
| Testing | Are important scenarios covered? |
| Compatibility | Does the change break existing consumers? |

---

## 14.35 Practical example: N+1 query problem

Consider Django code:

```python
cases = Case.objects.all()

for case in cases:

    print(case.court.name)
```

If `court` is a foreign key and has not been fetched, accessing it can trigger an additional database query for each case.

For 1,000 cases, this can potentially produce approximately 1,001 queries.

### Optimized approach

```python
cases = Case.objects.select_related(
    "court"
)

for case in cases:

    print(case.court.name)
```

This retrieves related foreign-key information through a SQL join.

### Django ORM optimization comparison

| Method | Purpose |
|---|---|
| `select_related()` | Fetch foreign-key and one-to-one relationships |
| `prefetch_related()` | Fetch related collections using additional queries |
| `values()` | Retrieve selected fields as dictionaries |
| `values_list()` | Retrieve selected fields as tuples or flat values |
| `bulk_create()` | Insert multiple objects efficiently |
| `bulk_update()` | Update multiple objects efficiently |
| `iterator()` | Process query results without normal QuerySet caching |

An AI code reviewer can identify such issues, but you should verify query behavior through profiling.

---

## 14.36 Structured AI code review output

```json
{
  "findings": [
    {
      "file": "services/report_service.py",
      "severity": "high",
      "category": "performance",
      "issue": "Potential N+1 database queries.",
      "recommendation": "Fetch the related foreign key using select_related.",
      "verification": "Measure database query count before and after the modification."
    }
  ]
}
```

Structured output enables integration with pull requests, developer dashboards and issue management systems.

Severity should depend on the actual impact rather than solely on the model's assessment.

---

# Part J: AI Coding Hooks and Skills

## 14.37 What is a hook?

A hook is a configured action that executes when a particular event occurs.

For coding agents, possible events include starting a session, editing a file, executing a tool or completing a task.

Claude Code supports hooks for automating actions at defined lifecycle events. [Claude Help Center](https://support.claude.com/en/articles/14553413-claude-code-cheatsheet?trk=public_post_comment-text\&utm_source=chatgpt.com)

### Example

```text
AI Modifies Python File
          ↓
Post-edit Hook
          ↓
Run Ruff Formatter
          ↓
Run Ruff Linter
          ↓
Return Diagnostics
          ↓
AI Fixes Relevant Issues
```

### Hook vs skill

| Hook | Skill |
|---|---|
| Event-triggered execution | Task-specific guidance |
| Can be deterministic | Often model-interpreted |
| Runs when configured event occurs | Activated when relevant |
| Example: Run linter after edit | Example: Python optimization procedure |

Hooks can execute commands with significant permissions, so only trusted hooks should be installed.

---

## 14.38 What are Git hooks?

Git hooks are scripts executed during particular Git operations.

| Git hook | Purpose |
|---|---|
| `pre-commit` | Validate code before committing |
| `commit-msg` | Validate commit messages |
| `pre-push` | Run checks before pushing |
| `post-merge` | Perform configured actions after merging |

Example pre-commit workflow:

```text
Developer or AI Modifies Code
              ↓
git commit
              ↓
Pre-commit Hook
              ↓
Formatting + Linting + Security Checks
              ↓
Commit Accepted or Rejected
```

Git hooks and coding-agent hooks are separate mechanisms, although both can support development automation.

---

## 14.39 Automated code quality tools

| Tool | Purpose |
|---|---|
| Ruff | Python linting and formatting |
| Black | Python formatting |
| mypy | Static type checking |
| Pyright | Python type analysis |
| Pytest | Automated testing |
| Bandit | Python security-focused static analysis |
| pip-audit | Known dependency vulnerability checks |
| ESLint | JavaScript and TypeScript linting |
| Prettier | Code formatting |
| Semgrep | Pattern-based static analysis |

### Recommended validation commands for a Python backend

```bash
ruff check .

ruff format --check .

mypy app/

pytest -q

bandit -r app/

pip-audit
```

Each command addresses a different aspect of software quality. None independently guarantees production readiness.

---

# Part K: AI Coding Security

## 14.40 Common security risks in AI-generated code

| Risk | Example |
|---|---|
| Hardcoded credentials | API keys embedded in source files |
| SQL injection | User input inserted directly into SQL |
| Broken authorization | User accesses another organization's data |
| Command injection | Unvalidated input passed to shell commands |
| Path traversal | Accessing files outside permitted directories |
| Insecure deserialization | Loading untrusted serialized objects |
| Hallucinated packages | Model recommends nonexistent dependencies |
| Dependency vulnerabilities | Installing an insecure package |
| Data leakage | Confidential code sent to an external provider |
| Prompt injection | Malicious instructions embedded in repository content |
| Excessive permissions | Coding agent modifies unrelated system resources |

---

## 14.41 Example: SQL injection

### Vulnerable code

```python
query = (
    f"SELECT * FROM users "
    f"WHERE email = '{email}'"
)

cursor.execute(query)
```

The user's input becomes part of the SQL statement.

### Safer implementation

```python
cursor.execute(

    """
    SELECT *
    FROM users
    WHERE email = %s
    """,

    (email,)
)
```

This uses parameter binding, with the placeholder style appropriate for drivers such as Psycopg.

The developer should independently verify that AI-generated database operations follow secure query practices.

---

## 14.42 Dependency hallucination and supply-chain risks

An AI model may suggest a package that does not exist or misremember a legitimate package's name.

Installing packages without verification can introduce security risks.

### Recommended process

```text
AI Suggests Dependency
          ↓
Verify Official Documentation
          ↓
Verify Package Identity and Maintainer
          ↓
Check Compatibility
          ↓
Inspect Known Vulnerabilities
          ↓
Pin Appropriate Version
          ↓
Install and Test
```

This is especially important for newly introduced AI frameworks whose APIs can evolve rapidly.

---

## 14.43 Coding agent sandboxing

A coding agent may have access to:

```text
Filesystem
Terminal
Git Repository
Network
Database
Environment Variables
External APIs
```

Unrestricted access can be dangerous.

### Production controls

| Control | Purpose |
|---|---|
| Workspace restrictions | Limit accessible files |
| Command approval | Review sensitive shell operations |
| Network restrictions | Prevent unauthorized external communication |
| Separate test database | Protect production records |
| Secret isolation | Prevent credential exposure |
| Resource limits | Control CPU and memory usage |
| Git branches | Isolate code modifications |
| Human code review | Verify proposed changes |
| Audit logging | Track tool execution |

The coding agent should not be allowed to deploy to production simply because it believes its implementation is complete.

---

# Part L: AI-Assisted CI/CD

## 14.44 What is CI/CD?

CI/CD stands for **Continuous Integration and Continuous Delivery or Deployment**.

### Continuous Integration

Developers frequently integrate changes into a shared repository, and automated checks validate those changes.

### Continuous Delivery

The application is automatically prepared for release, with deployment potentially requiring approval.

### Continuous Deployment

Changes that pass the required checks are automatically deployed according to configured policies.

```text
Code Change
     ↓
Git Push
     ↓
Automated Tests
     ↓
Linting and Security Checks
     ↓
Build Application
     ↓
Review / Approval
     ↓
Deployment
```

---

## 14.45 Example GitHub Actions workflow

Create:

```text
.github/workflows/python-ci.yml
```

```yaml
name: Python CI

on:
  push:
  pull_request:

permissions:
  contents: read

jobs:
  test:

    runs-on: ubuntu-latest

    steps:

      - name: Checkout repository
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements.txt
          pip install pytest ruff

      - name: Lint code
        run: ruff check .

      - name: Run tests
        run: pytest -q
```

This is an illustrative workflow using explicit action versions, not a claim that these are the newest available versions.

### Where can AI help in CI/CD?

| Stage | AI application |
|---|---|
| Failed build | Explain errors |
| Failed tests | Identify likely causes |
| Code review | Generate review findings |
| Deployment failure | Investigate logs |
| Release documentation | Summarize changes |
| Incident management | Identify relevant code modifications |

AI can assist with diagnosis and recommendations while deterministic CI checks enforce quality requirements.

---

# Part M: Build a Custom AI Coding Agent

## 14.46 Coding agent architecture

You could implement a basic coding agent using the same tool-calling concepts we studied earlier.

```text
Developer Objective
         ↓
       LLM
         ↓
    Tool Selection
         ↓
 ┌───────┼────────────┐
 ↓       ↓            ↓
Read    Search       Edit
File    Code         File
 ↓       ↓            ↓
 └───────┼────────────┘
         ↓
    Execute Tests
         ↓
    Inspect Results
         ↓
    Continue or Complete
```

### Required tools

| Tool | Responsibility |
|---|---|
| `list_files()` | Discover repository structure |
| `read_file()` | Inspect source code |
| `search_code()` | Locate relevant implementation |
| `apply_patch()` | Modify source files |
| `run_tests()` | Execute approved tests |
| `run_linter()` | Check code quality |
| `get_git_diff()` | Inspect modifications |
| `get_documentation()` | Retrieve relevant technical references |

---

## 14.47 Implement a restricted file-reading tool

```python
from pathlib import Path


class Workspace:

    def __init__(self, root):

        self.root = Path(root).resolve()

    def resolve_path(self, relative_path):

        path = (
            self.root / relative_path
        ).resolve()

        if not path.is_relative_to(
            self.root
        ):

            raise PermissionError(
                "Access outside workspace denied"
            )

        return path

    def read_file(self, relative_path):

        path = self.resolve_path(
            relative_path
        )

        if not path.is_file():

            raise FileNotFoundError(
                relative_path
            )

        if path.stat().st_size > 1_000_000:

            raise ValueError(
                "File exceeds size limit"
            )

        return path.read_text(
            encoding="utf-8"
        )
```

Usage:

```python
workspace = Workspace("./my_project")

content = workspace.read_file(
    "app/main.py"
)

print(content)
```

This provides a basic workspace boundary.

Production implementations require additional controls for sensitive files, concurrent filesystem changes, binary content and other filesystem security concerns.

---

## 14.48 Implement a controlled test execution tool

```python
import subprocess


def run_tests(project_path):

    try:

        result = subprocess.run(

            [
                "python",
                "-m",
                "pytest",
                "-q"
            ],

            cwd=project_path,

            capture_output=True,

            text=True,

            timeout=60
        )

        return {

            "exit_code": result.returncode,

            "stdout": result.stdout[-10000:],

            "stderr": result.stderr[-10000:]
        }

    except subprocess.TimeoutExpired:

        return {
            "error": "Test execution timed out"
        }
```

This avoids accepting arbitrary shell commands from the model.

However, Python tests can themselves execute arbitrary code. Running tests from untrusted repositories requires an isolated environment without production credentials.

---

## 14.49 Coding agent execution loop

Conceptual pseudocode:

```python
def run_coding_agent(
    objective,
    max_iterations=10
):

    context = [
        {
            "role": "user",
            "content": objective
        }
    ]

    for iteration in range(
        max_iterations
    ):

        response = call_llm(

            messages=context,

            tools=available_tools
        )

        if response.is_complete:

            return {
                "status": "completed",
                "result": response.text
            }

        for tool_call in response.tool_calls:

            validate_permissions(tool_call)

            result = execute_tool(tool_call)

            context = append_tool_result(
                context,
                response,
                tool_call,
                result
            )

    return {

        "status": "iteration_limit_reached",

        "message": (
            "Review the incomplete implementation."
        )
    }
```

Here, `call_llm`, `execute_tool` and the message-handling functions represent application-specific implementations.

A production coding agent additionally needs provider-specific tool message handling, state persistence, execution budgets, sandboxing and explicit verification of its claimed completion status.

---

# Part N: Agentic Software Engineering Patterns

## 14.50 Planner–Developer–Reviewer architecture

Multiple agents can cooperate on software development.

```text
                  User Requirement
                         ↓
                  Planning Agent
                         ↓
               Implementation Plan
                         ↓
                  Developer Agent
                         ↓
                     Code Changes
                         ↓
                    Testing Agent
                         ↓
                    Test Results
                         ↓
                    Review Agent
                         ↓
                  Issues Identified?
                    /           \
                  Yes            No
                   ↓              ↓
             Developer Agent    Final Review
```

### Responsibilities

| Agent | Responsibility |
|---|---|
| Planner | Analyze requirements and dependencies |
| Developer | Implement code |
| Tester | Generate and execute tests |
| Reviewer | Identify defects and maintainability issues |
| Security reviewer | Examine security-sensitive changes |
| Documentation agent | Update relevant documentation |

A multi-agent architecture can provide specialization, but it also introduces additional cost and coordination complexity.

Start with one coding agent and deterministic testing tools before introducing specialized agents.

---

## 14.51 Git worktrees for parallel coding agents

Git worktrees allow multiple working directories to use the same underlying repository while checking out separate branches.

Suppose three coding agents are working on different features.

```text
Main Repository
      │
      ├── Worktree 1: Authentication
      ├── Worktree 2: Dashboard
      └── Worktree 3: Reporting
```

### Example

```bash
git worktree add ../project-reporting \
    -b feature/reporting
```

```bash
git worktree add ../project-dashboard \
    -b feature/dashboard
```

Each agent can work within its own directory and branch.

### Benefits

| Benefit | Explanation |
|---|---|
| Isolation | Reduces accidental file overwrites |
| Parallel development | Supports independent implementations |
| Reviewability | Each feature has a separate diff |
| Git integration | Changes remain version-controlled |

Worktrees do not eliminate merge conflicts or shared infrastructure problems. Agents must still coordinate schema changes and overlapping dependencies.

---

## 14.52 Plan mode vs implementation mode

A useful development pattern separates planning from editing.

### Plan mode

```text
Inspect repository.
Understand existing architecture.
Identify required changes.
Identify affected files.
Analyze risks.
Produce implementation plan.
```

### Implementation mode

```text
Apply approved changes.
Generate tests.
Execute validation commands.
Inspect the final diff.
Report unresolved issues.
```

This distinction is particularly useful for large repositories because making architectural decisions while immediately modifying code can introduce unnecessary changes.

---

# Part O: AI-Assisted Development for OfflineLM

Your OfflineLM project can provide a practical demonstration of responsible AI-assisted engineering.

## 14.53 Suggested development approach

```text
Phase 1: Define Requirements
          ↓
Phase 2: Design Application Architecture
          ↓
Phase 3: Implement Local Inference
          ↓
Phase 4: Model Management
          ↓
Phase 5: Conversation Memory
          ↓
Phase 6: Local RAG
          ↓
Phase 7: Hardware Monitoring
          ↓
Phase 8: MCP and Agent Skills
          ↓
Phase 9: Testing and Performance Benchmarking
          ↓
Phase 10: Desktop Packaging
```

### How AI can assist each phase

| Module | AI-assisted development application |
|---|---|
| Model management | Generate interfaces and download handling |
| Local inference | Assist with runtime integration |
| Memory management | Design SQLite schemas |
| Conversation history | Generate CRUD operations |
| Local RAG | Implement retrieval pipeline |
| Hardware monitoring | Develop RAM and VRAM estimation utilities |
| MCP | Create local capability adapters |
| Desktop frontend | Generate UI components |
| Testing | Generate regression and integration tests |
| Documentation | Explain architecture and setup |

### What should you personally understand?

If you showcase OfflineLM, be prepared to explain:

- How model weights are loaded.
- How quantization reduces memory consumption.
- How local inference works.
- How KV cache affects RAM and VRAM.
- How streaming generation works.
- How conversation context is constructed.
- How model execution is cancelled.
- How local documents are indexed and retrieved.
- How application state is persisted.

An interviewer may ask you to modify or debug the implementation, regardless of whether AI helped generate it.

---

# Part P: Measuring Developer Productivity

## 14.54 How do you measure AI-assisted development benefits?

Avoid using only lines of code generated.

More code does not necessarily mean more useful software.

| Metric | What it measures |
|---|---|
| Task completion time | Time required to implement functionality |
| Lead time | Time from a change being initiated to delivery |
| Defect rate | Frequency of implementation problems |
| Review time | Effort required to review code |
| Rework rate | Frequency of corrections |
| Test coverage | Proportion of code or behavior exercised |
| Deployment frequency | How often changes reach production |
| Change failure rate | Percentage of changes causing failures |
| Recovery time | Time required to restore service |
| Acceptance rate | Proportion of AI suggestions accepted |
| Cost per completed task | Combined engineering and AI usage cost |

---

## 14.55 Example productivity calculation

Suppose an API feature normally requires:

| Activity | Manual development | AI-assisted development |
|---|---:|---:|
| Requirements analysis | 30 min | 25 min |
| Implementation | 120 min | 45 min |
| Test development | 45 min | 20 min |
| Review and correction | 30 min | 45 min |
| Documentation | 15 min | 10 min |
| **Total** | **240 min** | **145 min** |

Time reduction:

\[
\frac{240-145}{240}\times100
\]

\[
=39.58\%
\]

AI-assisted development reduced total task time by approximately 39.58% in this hypothetical example.

Notice that review time increased. AI can reduce implementation effort while increasing the need for verification.

Use actual measured results if discussing productivity improvements during your interview.

---

## 14.56 What are DORA metrics?

DORA metrics are widely used indicators of software delivery performance.

Four classic DORA metrics are:

| Metric | Meaning |
|---|---|
| Deployment frequency | How frequently software is deployed |
| Change lead time | Time required to deliver a code change |
| Change failure rate | Proportion of deployments that cause failures |
| Recovery time | Time required to recover from failed changes or service disruptions |

These metrics help evaluate whether AI-assisted development improves actual software delivery rather than merely increasing code generation speed.

---

# Part Q: Important Interview Questions and Answers

## Q1. What is AI-assisted coding?

AI-assisted coding uses AI models to support software development through code generation, debugging, testing, refactoring, review and documentation.

## Q2. What is the difference between a coding assistant and a coding agent?

A coding assistant provides suggestions and explanations. A coding agent can additionally inspect repositories, select tools, modify files, execute tests and iteratively work toward a development objective.

## Q3. How do AI coding tools understand large repositories?

They retrieve relevant context using file exploration, keyword search, semantic search, symbol indexing, syntax parsing, dependency analysis and repository maps rather than necessarily supplying the entire repository to the model.

## Q4. What is Fill-in-the-Middle?

Fill-in-the-Middle enables a model to generate missing code using both preceding and following code context.

## Q5. What is an AST?

An Abstract Syntax Tree represents source code as a structured tree, allowing programs to analyze functions, expressions, classes and other language constructs.

## Q6. What is Tree-sitter?

Tree-sitter is an incremental parsing system that supports syntax analysis across multiple programming languages through language-specific grammars.

## Q7. What is LSP?

Language Server Protocol standardizes communication between editors and language servers for capabilities such as code completion, diagnostics, references and symbol navigation.

## Q8. What is `AGENTS.md`?

It is a repository guidance file used by compatible coding agents to obtain persistent project instructions, coding conventions and validation requirements.

## Q9. What is specification-driven development?

It is a development approach that defines requirements, technical constraints and acceptance criteria before implementing functionality.

## Q10. How do you ensure AI-generated code is correct?

I review the implementation against requirements, execute unit and integration tests, perform static analysis, verify edge cases and inspect the final code changes.

## Q11. How do you ensure AI-generated code is secure?

I use secure coding practices, dependency verification, least-privilege execution, static security analysis, authorization checks and human code review.

## Q12. Would you trust AI-generated code directly in production?

No. AI-generated code must pass the same engineering and deployment requirements as human-written code.

## Q13. What is TDD?

Test-Driven Development is an approach where developers write failing tests, implement functionality to satisfy them and subsequently refactor the implementation.

## Q14. How do you use AI for debugging?

I provide the expected behavior, actual behavior, stack trace, relevant source code and reproduction steps. I ask the AI to identify the root cause, implement a focused fix and add regression tests.

## Q15. What is the difference between refactoring and optimization?

Refactoring improves internal code structure and maintainability, while optimization improves execution time, memory consumption or other resource-related performance.

## Q16. How would you verify an AI-generated optimization?

I would compare functional outputs, analyze algorithmic complexity and benchmark both execution time and memory consumption using representative workloads.

## Q17. What is mocking?

Mocking replaces external dependencies with controlled test substitutes to verify application behavior independently of external services.

## Q18. What is a regression test?

A regression test verifies that previously working functionality remains correct or that a previously fixed defect does not reappear.

## Q19. What is the difference between a skill and a hook?

A skill provides reusable task-specific guidance. A hook executes configured actions when a particular event occurs.

## Q20. What is static analysis?

Static analysis examines source code without executing the application to identify potential syntax, type, quality or security problems.

## Q21. What is the difference between linting and formatting?

Linting identifies code quality and potential correctness problems. Formatting standardizes the visual structure and style of source code.

## Q22. How can AI be integrated into CI/CD?

AI can assist with interpreting test failures, reviewing code changes, investigating deployment errors and generating release documentation, while deterministic CI/CD checks enforce required quality standards.

## Q23. What is an AI coding agent sandbox?

It is an isolated execution environment that restricts file access, network access, credentials and computing resources available to the coding agent.

## Q24. How would you prevent hallucinated dependencies?

I would verify packages using official documentation, trusted package registries, compatibility checks and dependency security analysis before installing them.

## Q25. Can a coding agent replace software engineers?

Coding agents can automate portions of development, but engineering responsibilities such as requirements analysis, architecture, verification, security and production accountability still require appropriate human oversight.

## Q26. What is a Git worktree?

A Git worktree allows separate working directories associated with the same Git repository, supporting isolated development across different branches.

## Q27. How would you use multiple agents for software development?

I would separate planning, implementation, testing and review responsibilities where specialization is beneficial, coordinate changes through version control and maintain independent validation checks.

## Q28. How do you reduce AI coding costs?

I would retrieve relevant repository context, avoid unnecessary tool calls, use appropriate model sizes, maintain reusable project instructions and break large tasks into focused implementation stages.

## Q29. How do you measure developer productivity with AI?

I would measure task completion time, review effort, rework, defects, delivery lead time, deployment success and overall cost rather than relying solely on generated lines of code.

## Q30. What is the most important skill when using AI coding tools?

The ability to independently understand, verify and maintain the generated implementation. AI should improve engineering productivity without reducing engineering quality.

---

# Part R: Scenario-Based Interview Questions

## Scenario 1: Develop a Python automation application quickly

**Interviewer:**

> How would you leverage AI to develop a Python-based business reporting application within a short deadline?

**Suggested answer:**

I would first define the functional requirements, technical architecture and acceptance criteria.

I would use an AI coding agent to accelerate boilerplate generation, API implementation, data processing functions, report templates and test development.

I would divide the application into small modules, implement each independently and validate it using automated tests, static analysis and code review.

This approach allows me to accelerate development without sacrificing maintainability, correctness or security.

---

## Scenario 2: The AI generates code that works but is inefficient

I would inspect algorithmic complexity, database queries, blocking operations and memory consumption.

I would profile the original implementation, introduce targeted optimizations and benchmark the modified version using representative workloads.

I would also run regression tests to ensure that the optimization preserves functionality.

---

## Scenario 3: The coding agent modifies 50 unrelated files

I would inspect the Git diff, identify changes unrelated to the objective and selectively revert or revise them.

For future executions, I would provide explicit scope restrictions, repository instructions and a reviewed implementation plan.

Large changes should be decomposed into smaller, independently reviewable tasks.

---

## Scenario 4: AI-generated code passes all tests but fails in production

I would investigate gaps between development and production environments, including data volume, permissions, dependency versions, configuration, concurrency and external service behavior.

I would reproduce the failure using a representative test environment, add regression coverage and verify the corrected implementation.

Passing tests do not eliminate the need for production monitoring.

---

## Scenario 5: The company prohibits sharing confidential source code with cloud AI services

I would evaluate privately deployed or local coding models, approved enterprise AI services and restricted development environments.

The architecture could use local repository retrieval and local inference, with network restrictions preventing unauthorized data transfer.

This is one area where your OfflineLM project could demonstrate relevant technical understanding.

---

## Scenario 6: The AI coding assistant repeatedly introduces the same mistakes

I would add persistent repository guidance, reusable development skills and deterministic validation hooks.

For example, if it repeatedly generates blocking operations inside asynchronous Python functions, I would document the concurrency requirements and introduce appropriate review and testing checks.

---

## Scenario 7: Management asks whether AI has improved developer productivity

I would establish a baseline using comparable development tasks, then measure implementation time, review effort, defects, rework and delivery performance with AI assistance.

I would report measured improvements and limitations rather than assuming that faster code generation automatically means better productivity.

---

# Part S: How to Explain Your Experience in the Interview

Your existing technical experience gives you several opportunities to demonstrate responsible AI-assisted development.

| Your experience | Relevant AI-assisted engineering concept |
|---|---|
| Django and FastAPI | Backend architecture |
| Next.js | Full-stack development |
| Async LLM integration | Asynchronous programming |
| Redis Streams | Distributed processing |
| PostgreSQL | Database development |
| Document ingestion | Scalable data pipelines |
| Structured tool calling | Agent integration |
| Streaming and cancellation | Execution lifecycle management |
| Batch processing | Performance optimization |
| OfflineLM | Local AI-assisted engineering |
| Reusable Python optimization skills | Development procedure automation |
| Large document processing | Resource-aware software design |

### Suggested interview answer

> I use AI as a development accelerator rather than a replacement for software engineering.
>
> I can leverage AI tools to understand existing codebases, generate initial implementations, debug errors, refactor code and develop automated tests.
>
> For complex features, I prefer defining the architecture and acceptance criteria first, followed by modular implementation and independent validation.
>
> My existing experience with Python, Django, FastAPI, PostgreSQL, Redis and LLM integrations helps me critically evaluate generated code, particularly around asynchronous execution, database performance, scalability and reliability.
>
> I ensure that generated code meets the same standards as manually written code through testing, profiling, security checks and code review.

Only describe tools and practices you have actually used as professional experience. Proposed practices can be explained as your intended engineering approach.

---

# Revision Cheat Sheet

| Term | One-line explanation |
|---|---|
| AI-assisted coding | Using AI to accelerate software development |
| Coding agent | AI system that executes development objectives |
| Vibe coding | Heavily AI-driven development using natural language |
| FIM | Generate code between existing prefix and suffix |
| Codebase indexing | Organize code for efficient retrieval |
| AST | Abstract Syntax Tree |
| Tree-sitter | Incremental multilingual parsing system |
| LSP | Language Server Protocol |
| Repository map | Compact representation of repository structure |
| Specification-driven development | Define requirements before implementation |
| SDLC | Software Development Life Cycle |
| Acceptance criteria | Conditions required for feature completion |
| AGENTS.md | Persistent repository guidance |
| CLAUDE.md | Claude Code project instructions |
| Skill | Reusable development procedure |
| Hook | Event-triggered operation |
| Debugging | Identify and correct software defects |
| Refactoring | Improve internal code structure |
| Optimization | Improve resource efficiency |
| TDD | Test-Driven Development |
| Unit test | Test an individual component |
| Integration test | Test interacting components |
| Regression test | Prevent previously fixed defects |
| Mocking | Substitute external dependencies during testing |
| Static analysis | Analyze code without executing it |
| Linting | Identify code quality problems |
| CI/CD | Automated integration and delivery processes |
| Git worktree | Separate working directory for a repository |
| Sandbox | Restricted execution environment |
| Dependency hallucination | Model invents or misidentifies a dependency |
| DORA metrics | Software delivery performance indicators |

---

# What should you prioritize for this interview?

| Concept | Priority |
|---|---|
| AI-assisted development lifecycle | Very High |
| Coding assistants vs coding agents | Very High |
| Claude Code, Codex and Copilot | Very High |
| Prompting coding agents effectively | Very High |
| AI-assisted debugging | Very High |
| AI-assisted testing | Very High |
| Code review | Very High |
| Refactoring and optimization | Very High |
| Secure code generation | Very High |
| Repository context management | Very High |
| Specification-driven development | High |
| AGENTS.md and CLAUDE.md | High |
| Reusable coding skills | High |
| Hooks and automated validation | High |
| Pytest and mocking | Very High |
| CI/CD integration | High |
| AST and Tree-sitter | High |
| Git worktrees | Medium to High |
| LSP | Medium to High |
| Fill-in-the-Middle | Medium |
| Developer productivity measurement | High |

### Recommended practical preparation

| Exercise | Skill demonstrated |
|---|---|
| Implement a FastAPI feature using a coding agent | AI-assisted development |
| Create an `AGENTS.md` file | Repository context management |
| Generate and review Pytest cases | AI-assisted testing |
| Optimize a Python deduplication function | Performance engineering |
| Build a reusable Python optimization skill | Development automation |
| Configure Ruff and pre-commit | Automated quality checks |
| Configure GitHub Actions | CI/CD |
| Review AI-generated code for security issues | Responsible AI engineering |
| Build a restricted repository-reading agent | Agent architecture |

**The most important takeaway:**

```text
AI         → Accelerates implementation
Developer  → Owns architecture
Tests      → Verify functionality
Profiling  → Verifies performance
Security   → Protects systems and data
Review     → Ensures maintainability
CI/CD      → Enforces delivery standards
```

A strong AI Engineer should be able to develop software faster with AI while independently understanding and validating the resulting implementation.

---

# Preparation Progress: 14/48 Topics (29.17%)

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
| 11. AI Workflow Automation | ✅ |
| 12. AI-Powered Data Analysis | ✅ |
| 13. AI-Powered Automated Reporting | ✅ |
| 14. AI-Assisted Coding and Development | ✅ |
| 15. LLM Evaluation, Hallucinations and Guardrails | Up next |

# Next: Topic 15 — LLM Evaluation, Hallucinations and Guardrails

We will cover:

- Why LLMs hallucinate.
- Intrinsic and extrinsic hallucinations.
- Groundedness and faithfulness.
- LLM-as-a-Judge.
- BLEU, ROUGE, BERTScore and semantic evaluation.
- RAGAS, DeepEval and evaluation frameworks.
- Golden datasets.
- Offline and online evaluation.
- Prompt injection and jailbreak prevention.
- Input, output and tool guardrails.
- PII detection and data masking.
- AWS Bedrock Guardrails.
- Agent security and red teaming.
- LLM observability and regression testing.
- Building a practical LLM evaluation pipeline using Python.

This is a particularly important interview topic because it demonstrates that you can build **reliable, measurable and production-ready AI applications**, rather than just prototypes.