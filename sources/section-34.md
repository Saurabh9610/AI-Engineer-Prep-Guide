# **Topic 34: Software Testing, Deployment and DevOps for AI Applications**

This is the final topic of **Phase 2: Python Development**.

An AI Engineer is not only responsible for writing prompts, integrating LLMs and developing Python applications. They should also understand how to test, deploy, monitor, maintain and continuously improve production applications.

This topic is particularly relevant to your Django, FastAPI, Next.js, PostgreSQL, Redis, AWS Bedrock, Claude and ECS architecture.

We will cover software testing, automated deployment, containerization, cloud infrastructure, DevOps, MLOps and LLMOps.

# **Part A: Software Testing Fundamentals**

## **34.1 What is software testing?**

Software testing is the process of verifying that an application behaves according to its requirements.

Consider your Interact feature. Testing should establish whether:

- Users can upload and analyze documents.
- Narrative and tabular modes work correctly.
- Citations correspond to the original documents.
- Token usage is calculated accurately.
- Cancellation works correctly.
- Failed requests are handled appropriately.
- Users cannot access another organization's documents.

Testing verifies functionality, reliability, security, performance and correctness.

## **34.2 Manual testing vs automated testing**

| Manual testing                        | Automated testing                          |
| ------------------------------------- | ------------------------------------------ |
| Human executes test cases             | Code executes test cases                   |
| Useful for exploratory testing        | Useful for repetitive verification         |
| Suitable for subjective UI evaluation | Suitable for regression testing            |
| Difficult to scale                    | Can execute thousands of tests             |
| Requires repeated human effort        | Can run automatically on every code change |

Both approaches are important.

For example, determining whether a marketing website's call-to-action button is visually appealing may require human evaluation. Verifying whether clicking that button opens the correct page can be automated.

## **34.3 Types of software testing**

| Testing type        | Purpose                                      |
| ------------------- | -------------------------------------------- |
| Unit testing        | Test individual functions or classes         |
| Integration testing | Verify communication between components      |
| End-to-end testing  | Verify complete user workflows               |
| Regression testing  | Ensure existing functionality still works    |
| Smoke testing       | Verify critical functionality after a change |
| Sanity testing      | Verify a specific change or fix              |
| Functional testing  | Verify business requirements                 |
| Performance testing | Measure speed and resource consumption       |
| Security testing    | Identify security weaknesses                 |
| Acceptance testing  | Verify business and user expectations        |
| Chaos testing       | Evaluate behaviour during failures           |
| LLM evaluation      | Measure AI response quality                  |

## **34.4 The testing pyramid**

A common testing strategy: many fast unit tests, fewer integration tests and a smaller set of expensive end-to-end tests.

For AI applications, add model evaluation datasets and quality checks alongside this conventional testing pyramid.

# **Part B: Unit Testing with Pytest**

## **34.5 What is unit testing?**

Unit testing verifies a small piece of application behaviour independently.

Suppose your MIS application contains the following function.

```
def calculate_profit(revenue, expenses):    return revenue - expenses
```

A unit test verifies that the function produces the expected result.

```
def test_calculate_profit():    assert calculate_profit(100000, 70000) == 30000
```

## **34.6 What is Pytest?**

Pytest is a Python testing framework supporting test discovery, assertions, fixtures, parameterized tests and plugins.

Installation:

```
pip install pytest
```

Example project:

```
project/
├── app/
│   ├── __init__.py
│   └── analytics.py
└── tests/
    └── test_analytics.py
```

Run tests:

```
python -m pytest
```

Common options:

| Command            | Purpose                         |
| ------------------ | ------------------------------- |
| `pytest -v`        | Verbose output                  |
| `pytest -q`        | Reduced output                  |
| `pytest -x`        | Stop after the first failure    |
| `pytest -k profit` | Run matching tests              |
| `pytest --lf`      | Run previously failed tests     |
| `pytest -s`        | Disable ordinary output capture |

## **34.7 Arrange, Act, Assert pattern**

A well-structured unit test commonly follows three stages.

```
def test_calculate_profit():    # Arrange    revenue = 100000    expenses = 70000    # Act    profit = calculate_profit(revenue, expenses)    # Assert    assert profit == 30000
```

| Stage   | Purpose                         |
| ------- | ------------------------------- |
| Arrange | Prepare inputs and dependencies |
| Act     | Execute the functionality       |
| Assert  | Verify the outcome              |

This is known as the **AAA pattern**.

## **34.8 Parameterized testing**

Suppose you want to test profit calculations across different business scenarios.

```
import pytest@pytest.mark.parametrize(    "revenue,expenses,expected",    [        (100000, 70000, 30000),        (50000, 70000, -20000),        (50000, 50000, 0),        (0, 10000, -10000),        (0, 0, 0),    ])def test_calculate_profit(    revenue,    expenses,    expected):    assert calculate_profit(        revenue,        expenses    ) == expected
```

Pytest executes five independent test cases.

This avoids writing a separate test function for every possible input.

## **34.9 Testing exceptions**

Suppose your document service rejects unsupported file formats.

```
def validate_file(filename):    if not filename.lower().endswith(".pdf"):        raise ValueError("Unsupported file format")
```

Test:

```
def test_invalid_file():    with pytest.raises(        ValueError,        match="Unsupported file format"    ):        validate_file("document.exe")
```

The test succeeds only if the expected exception is raised.

Remember to test failure scenarios, not only successful ones.

## **34.10 Testing edge cases**

| Functionality      | Important edge cases                         |
| ------------------ | -------------------------------------------- |
| Profit margin      | Zero revenue, negative profit                |
| Document upload    | Empty file, oversized file, corrupted file   |
| Date processing    | Invalid date, leap year, timezone boundaries |
| Token allocation   | Zero remaining tokens, concurrent deductions |
| LLM extraction     | Empty response, invalid JSON, missing fields |
| Document retrieval | No matching documents                        |
| Search             | Empty query, unusual characters              |
| Batch processing   | Empty batch, partial failure                 |
| User access        | Missing permissions, expired authentication  |

Edge-case testing is particularly important in financial and legal applications.

# **Part C: Fixtures, Mocking and Asynchronous Testing**

## **34.11 What is a fixture?**

A fixture provides reusable resources or initial data required by tests.

Suppose several tests require the same business dataset.

```
import pytest@pytest.fixturedef sales_data():    return [        {"revenue": 100000, "expenses": 70000},        {"revenue": 200000, "expenses": 120000},        {"revenue": 50000, "expenses": 60000}    ]
```

Use the fixture:

```
def test_total_revenue(sales_data):    total = sum(        row["revenue"]        for row in sales_data    )    assert total == 350000
```

```
def test_total_expenses(sales_data):    total = sum(        row["expenses"]        for row in sales_data    )    assert total == 250000
```

The fixture name is supplied as an argument to the test function, and Pytest resolves it automatically.

## **34.12 Fixture scopes**

| Scope      | Fixture lifetime         |
| ---------- | ------------------------ |
| `function` | Individual test function |
| `class`    | Test class               |
| `module`   | Python test module       |
| `package`  | Test package             |
| `session`  | Entire test session      |

Example:

```
@pytest.fixture(scope="session")def application_config():    return {        "environment": "testing",        "max_retries": 3    }
```

Use broader fixture scopes for expensive resources when sharing them does not compromise test isolation.

## **34.13 Fixture setup and teardown**

```
@pytest.fixturedef temporary_document(tmp_path):    path = tmp_path / "document.txt"    path.write_text(        "Sample rental agreement",        encoding="utf-8"    )    yield path    path.unlink(missing_ok=True)
```

Execution:

```
Create Test Resource
        ↓
Execute Test
        ↓
Clean Up Resource
```

This is useful for database connections, temporary PDFs, test directories and mock services.

## **34.14 What is mocking?**

Mocking replaces a real dependency with a controlled simulated dependency.

Suppose your application calls Claude for document analysis.

Without mocking:

```
Run Test
    ↓
Real Claude API
    ↓
Pay Inference Cost
    ↓
Wait for Response
    ↓
Potentially Different Output
```

With mocking:

```
Run Test
    ↓
Mock Claude Client
    ↓
Return Predetermined Response
    ↓
Verify Application Behaviour
```

Mocking enables faster, cheaper and more reproducible software tests.

## **34.15 Mock vs stub vs fake vs spy**

| Test double | Purpose                                                            |
| ----------- | ------------------------------------------------------------------ |
| Stub        | Returns predefined responses                                       |
| Mock        | Simulates behaviour and verifies interactions                      |
| Fake        | Working simplified implementation, such as an in-memory repository |
| Spy         | Records calls to a dependency                                      |
| Dummy       | Placeholder object that is not meaningfully used                   |

The terminology can overlap depending on the testing framework.

## **34.16 Mock, MagicMock and AsyncMock**

Python provides these through `unittest.mock`.

| Class       | Suitable use                            |
| ----------- | --------------------------------------- |
| `Mock`      | Simulate ordinary objects and functions |
| `MagicMock` | Mock objects requiring special methods  |
| `AsyncMock` | Mock asynchronous functions             |

### **Ordinary mock**

```
from unittest.mock import Mockprovider = Mock()provider.generate.return_value = (    "The agreement expires in December.")result = provider.generate("Analyze document")assert result == "The agreement expires in December."provider.generate.assert_called_once_with(    "Analyze document")
```

### **AsyncMock**

This is especially important for your `AsyncAnthropic` and FastAPI integrations.

```
from unittest.mock import AsyncMockimport pytest@pytest.mark.asyncioasync def test_llm_analysis():    provider = AsyncMock()    provider.generate.return_value = {        "answer": "Lease duration is 12 months"    }    result = await provider.generate(        "Extract lease duration"    )    assert result["answer"] == (        "Lease duration is 12 months"    )    provider.generate.assert_awaited_once()
```

Install asynchronous test support:

```
pip install pytest-asyncio
```

## **34.17 Mocking exceptions with&#x20;**`side_effect`

Suppose you want to test whether your retry mechanism handles temporary provider failures correctly.

```
from unittest.mock import AsyncMockprovider = AsyncMock()provider.generate.side_effect = [    TimeoutError("First attempt failed"),    TimeoutError("Second attempt failed"),    {"answer": "Success"}]
```

The first two calls fail, and the third succeeds.

You can use this to test retry policies without deliberately interrupting an actual LLM provider.

## **34.18 What is patching?**

Patching temporarily replaces an object or function during a test.

```
from unittest.mock import patchwith patch("app.analytics.fetch_revenue") as mock_fetch:    mock_fetch.return_value = 100000    result = generate_report()    assert result is not None
```

**Important interview concept:** Patch the dependency where it is looked up by the code under test, not necessarily where it was originally defined.

# **Part D: Testing APIs, Databases and Distributed Workflows**

## **34.19 Integration testing**

Integration testing verifies that multiple components work correctly together.

Examples include:

| Integration              | What to verify                                      |
| ------------------------ | --------------------------------------------------- |
| FastAPI and PostgreSQL   | Records are persisted correctly                     |
| Django and Redis         | Session events are published                        |
| Worker and S3            | Documents are downloaded successfully               |
| LLM adapter and provider | Requests and responses follow the expected contract |
| API and authentication   | Permissions are enforced                            |
| Queue and worker         | Jobs are received and acknowledged                  |

Unlike a pure unit test, an integration test may use actual infrastructure in an isolated testing environment.

## **34.20 Testing FastAPI endpoints**

Example application:

```
from fastapi import FastAPI, HTTPExceptionapp = FastAPI()@app.get("/profit")def get_profit(    revenue: float,    expenses: float):    if revenue < 0 or expenses < 0:        raise HTTPException(            status_code=400,            detail="Invalid financial values"        )    return {        "profit": revenue - expenses    }
```

Test using FastAPI's TestClient:

```
from fastapi.testclient import TestClientclient = TestClient(app)def test_profit_endpoint():    response = client.get(        "/profit?revenue=100000&expenses=70000"    )    assert response.status_code == 200    assert response.json() == {        "profit": 30000    }
```

Failure scenario:

```
def test_invalid_revenue():    response = client.get(        "/profit?revenue=-100&expenses=50"    )    assert response.status_code == 400
```

The floating-point values simplify this educational example. Real financial calculations should use an appropriate exact decimal representation.

## **34.21 Asynchronous API testing**

For asynchronous integration tests, HTTPX can send requests directly to an ASGI application.

```
import httpximport pytest@pytest.mark.asyncioasync def test_profit_api_async():    transport = httpx.ASGITransport(app=app)    async with httpx.AsyncClient(        transport=transport,        base_url="http://test"    ) as client:        response = await client.get(            "/profit",            params={                "revenue": 100000,                "expenses": 70000            }        )    assert response.status_code == 200    assert response.json()["profit"] == 30000
```

If your application depends on startup and shutdown lifecycle events, manage that lifespan explicitly in the test environment.

## **34.22 Testing database operations**

Database tests should generally use an isolated database.

```
Production Database
        ✕
Never run destructive automated tests here

Test Database
        ✓
Create test records
Execute test
Rollback or clean up
```

A Django example:

```
from django.test import TestCasefrom app.models import Documentclass DocumentTests(TestCase):    def test_document_creation(self):        document = Document.objects.create(            name="Rental Agreement"        )        self.assertEqual(            document.name,            "Rental Agreement"        )        self.assertTrue(            Document.objects.filter(                id=document.id            ).exists()        )
```

Use actual PostgreSQL integration tests when testing PostgreSQL-specific features such as JSONB, transactions, row locks or vector search.

SQLite may not reproduce the same database behaviour.

## **34.23 Testing distributed workers**

For your judicial processing architecture, important test scenarios include duplicate queue delivery, worker crashes, expired leases, provider timeouts and cancellation during active processing.

Example:

```
def test_duplicate_job_does_not_repeat_inference():    service.process("JOB101")    service.process("JOB101")    provider.generate.assert_called_once()
```

Here, `service` and `provider` represent test fixtures for the actual job-processing implementation.

This verifies idempotency: the same logical job should not unnecessarily repeat completed work.

## **34.24 Testing streaming responses**

Your Interact SSE implementation requires additional tests.

| Test case                 | Expected result                                |
| ------------------------- | ---------------------------------------------- |
| Successful stream         | All expected events are received               |
| Provider interruption     | Session is not falsely marked completed        |
| User cancellation         | Appropriate cancellation state is persisted    |
| Browser reconnect         | Available events resume from the last event ID |
| Duplicate event           | Frontend does not duplicate content            |
| Expired stream history    | Client recovers using persistent session state |
| Unauthorized subscription | Access is rejected                             |
| Final usage event         | Token consumption is recorded correctly        |

Streaming tests should verify event ordering and terminal states, not just HTTP status codes.

# **Part E: End-to-End Testing**

## **34.25 What is end-to-end testing?**

End-to-end testing verifies the complete application workflow from the user's perspective.

```
Browser
    ↓
Next.js Frontend
    ↓
Django Backend
    ↓
FastAPI AI Service
    ↓
Redis / PostgreSQL / Model Provider
    ↓
Response Displayed in Browser
```

For your contract management application, an end-to-end test could verify the complete lifecycle from contract creation through review, approval and execution.

## **34.26 Playwright**

Playwright supports browser automation for end-to-end testing.

A Python example:

```
from playwright.sync_api import sync_playwrightwith sync_playwright() as playwright:    browser = playwright.chromium.launch()    page = browser.new_page()    page.goto("http://localhost:3000/login")    page.get_by_label("Email").fill(        "test@example.com"    )    page.get_by_label("Password").fill(        "test-password"    )    page.get_by_role(        "button",        name="Sign in"    ).click()    page.get_by_role(        "heading",        name="Dashboard"    ).wait_for()    browser.close()
```

The URL, labels and credentials are illustrative test values.

### **Application to your QA bug list**

| Previously identified issue                | Automated test                                  |
| ------------------------------------------ | ----------------------------------------------- |
| Recents creates duplicate history          | Reopen session and verify history count         |
| Interact follow-up displays only citations | Verify answer and citation events               |
| OTP verification not enforced              | Verify save remains blocked before verification |
| Private space access issue                 | Verify unauthorized user cannot view the space  |
| Billing upgrade resets usage               | Verify consumed quota remains unchanged         |
| Contract role selection invalid            | Verify form validation                          |
| Stop and retry causes error                | Verify complete cancellation and retry workflow |

Converting previously discovered bugs into automated regression tests prevents the same issues from silently returning.

# **Part F: Test Coverage, TDD and Code Quality**

## **34.27 What is test coverage?**

Test coverage measures which parts of your application are executed during automated tests.

```
pip install pytest-cov
```

Run:

```
pytest --cov=app --cov-report=term-missing
```

Common coverage types:

| Coverage type      | Measures                      |
| ------------------ | ----------------------------- |
| Statement coverage | Executed code statements      |
| Branch coverage    | Executed conditional branches |
| Function coverage  | Executed functions            |
| Line coverage      | Executed source-code lines    |

### **Does 100% coverage mean bug-free software?**

No.

Consider:

```
def calculate_profit(revenue, expenses):    return revenue + expenses
```

Incorrect test:

```
def test_profit():    assert calculate_profit(        100, 70    ) == 170
```

The function can have 100% line coverage while both the implementation and test contain incorrect business logic.

**Coverage measures execution, not correctness.**

## **34.28 What is TDD?**

TDD stands for **Test-Driven Development**.

Example requirement: calculate profit margin, returning `None` when revenue is zero.

First write the tests:

```
def test_profit_margin():    assert profit_margin(100000, 70000) == 0.30def test_zero_revenue():    assert profit_margin(0, 10000) is None
```

Then implement:

```
def profit_margin(revenue, expenses):    if revenue == 0:        return None    return (revenue - expenses) / revenue
```

Finally, improve the implementation without breaking the tests.

## **34.29 TDD vs BDD**

| TDD                                 | BDD                                       |
| ----------------------------------- | ----------------------------------------- |
| Test-Driven Development             | Behaviour-Driven Development              |
| Focuses on implementation behaviour | Focuses on business behaviour             |
| Commonly uses unit tests            | Commonly uses business-readable scenarios |
| Red, Green, Refactor                | Given, When, Then                         |

BDD example for billing:

```
Given an organization has 1000 available tokens
When a user consumes 700 tokens
Then the organization should have 300 available tokens
```

This makes requirements understandable to developers, QA engineers and product teams.

## **34.30 Linting vs formatting vs static type checking**

| Technique         | Purpose                                            | Example tools         |
| ----------------- | -------------------------------------------------- | --------------------- |
| Linting           | Detect potential programming and style issues      | Ruff, Pylint          |
| Formatting        | Standardize code appearance                        | Black, Ruff formatter |
| Type checking     | Detect incompatible type usage                     | MyPy, Pyright         |
| Security scanning | Detect selected insecure patterns and dependencies | Bandit, pip-audit     |
| Testing           | Verify runtime behaviour                           | Pytest                |

Example:

```
pip install ruff mypy pytest
```

```
ruff check .
ruff format --check .
mypy app/
pytest
```

### **Static type checking example**

```
def calculate_profit(    revenue: float,    expenses: float) -> float:    return revenue - expenses
```

Incorrect call:

```
calculate_profit("100000", 70000)
```

A suitable static type checker can identify the incompatible argument before runtime.

Python type hints themselves do not automatically enforce runtime types.

## **34.31 What are pre-commit hooks?**

Pre-commit hooks execute configured checks before a Git commit is accepted locally.

```
Developer Writes Code
        ↓
git commit
        ↓
Formatting Check
        ↓
Linting Check
        ↓
Optional Security Checks
        ↓
Commit
```

They help catch simple problems before changes enter the shared repository.

CI should still independently enforce important checks because local hooks can be bypassed.

# **Part G: Git and Version Control**

## **34.32 What is Git?**

Git is a distributed version-control system that tracks changes to source code.

| Term         | Meaning                                |
| ------------ | -------------------------------------- |
| Repository   | Project and its version history        |
| Commit       | Recorded snapshot of changes           |
| Branch       | Independent development history        |
| Merge        | Combine development histories          |
| Rebase       | Replay commits on another base         |
| Pull request | Proposed changes for review            |
| Tag          | Named reference to a particular commit |
| Stash        | Temporarily store working changes      |

## **34.33 Common Git workflow**

```
git checkout -b feature/document-processing

git add .

git commit -m "Add document extraction service"

git push origin feature/document-processing
```

A pull request then undergoes review and automated testing before merging.

## **34.34 Merge vs rebase**

#### **Merge**

Combines histories, potentially creating a merge commit.

#### **Rebase**

Replays changes onto a new base, creating new commit identities.

Avoid rebasing shared public branches without coordination because it rewrites commit history.

## **34.35 Git reset vs revert**

| Git reset                          | Git revert                             |
| ---------------------------------- | -------------------------------------- |
| Moves a branch reference           | Creates a new commit reversing changes |
| Can rewrite local history          | Preserves existing history             |
| Some modes discard working changes | Useful for reversing shared commits    |

For reverting a problematic commit on a shared branch:

```
git revert <commit-id>
```

Reverting application code is not necessarily sufficient to revert database migrations or external infrastructure changes.

# **Part H: DevOps and CI/CD**

## **34.36 What is DevOps?**

DevOps combines development and operations practices to improve software delivery, deployment reliability and operational collaboration.

```
Plan → Code → Build → Test → Release
  ↑                            ↓
Monitor ← Operate ← Deploy ← Deliver
```

DevOps involves automation, infrastructure management, monitoring, version control and continuous improvement.

## **34.37 What is CI/CD?**

CI/CD stands for Continuous Integration and Continuous Delivery or Continuous Deployment.

| Concept                | Meaning                                                         |
| ---------------------- | --------------------------------------------------------------- |
| Continuous Integration | Frequently integrate code changes and run automated checks      |
| Continuous Delivery    | Keep changes in a deployable state, often with release approval |
| Continuous Deployment  | Automatically release changes that pass required checks         |

### **CI/CD pipeline**

**Developer pushes code**

Git repository

**Code quality checks**

Linting, formatting and type checks

**Automated testing**

Unit, integration and regression tests

**AI evaluation**

Accuracy, groundedness, latency and cost

**Build artifact**

Versioned Docker image

**Deploy to staging**

Smoke tests and system validation

**Production release**

Approval or automatic promotion

**Monitor deployment**

Errors, latency, quality and rollback signals

## **34.38 GitHub Actions**

GitHub Actions automates engineering workflows triggered by repository events.

Example `.github/workflows/ci.yml`:

```
name: Python CI

on:
  push:
    branches: [main]
  pull_request:

permissions:
  contents: read

jobs:
  test:
    runs-on: ubuntu-latest

    steps:
      - uses: actions/checkout@v4

      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"

      - name: Install dependencies
        run: |
          pip install -r requirements.txt
          pip install pytest pytest-cov ruff

      - name: Lint
        run: ruff check .

      - name: Format check
        run: ruff format --check .

      - name: Run tests
        run: pytest --cov=app --cov-fail-under=80
```

This illustrative workflow uses established action versions rather than claiming to use the newest versions.

If a required test fails, the workflow reports failure. Branch-protection rules can then prevent merging until required checks pass.

### **Important CI/CD practices**

| Practice                          | Benefit                             |
| --------------------------------- | ----------------------------------- |
| Pin dependencies                  | Reproducible builds                 |
| Required pull-request checks      | Prevent broken changes from merging |
| Automated tests                   | Detect regressions                  |
| Dependency vulnerability scanning | Identify known security issues      |
| Versioned build artifacts         | Trace and reproduce releases        |
| Deployment approvals              | Control high-risk changes           |
| Automated rollback policies       | Limit release-related incidents     |

# **Part I: Docker and Containerization**

## **34.39 What is Docker?**

Docker is a platform for packaging applications and their dependencies into container images and running them as containers.

### **Layman's example**

Suppose your FastAPI application works on your Ubuntu machine but fails on another developer's Windows machine because of different Python versions and dependencies.

Docker packages the application with a consistent runtime environment.

```
Application Code
       +
Python Runtime
       +
Python Dependencies
       +
System Dependencies
       ↓
Docker Image
       ↓
Running Container
```

The application becomes more portable across compatible environments.

## **34.40 Virtual machine vs container**

**Virtual machines**

App 1

Libraries

Guest OS

App 2

Libraries

Guest OS

Hypervisor

Hardware

**Containers**

App 1

Libraries

App 2

Libraries

Container runtime

Host OS / kernel

Hardware

| Virtual machine                             | Container                                 |
| ------------------------------------------- | ----------------------------------------- |
| Typically includes a guest operating system | Shares the applicable host kernel         |
| Generally heavier                           | Generally more lightweight                |
| Hardware virtualization                     | OS-level isolation                        |
| Usually slower startup                      | Usually faster startup                    |
| Can run separate operating systems          | Requires compatible kernel infrastructure |

Containers are not automatically equivalent to virtual machines in terms of security isolation.

## **34.41 Important Docker concepts**

| Concept       | Meaning                                                           |
| ------------- | ----------------------------------------------------------------- |
| Dockerfile    | Instructions for building an image                                |
| Image         | Packaged application filesystem and configuration                 |
| Container     | Running or stopped instance of an image                           |
| Registry      | Stores container images                                           |
| Volume        | Persistent storage managed outside the container's writable layer |
| Network       | Communication between containers                                  |
| Build context | Files available during image building                             |
| Layer         | Reusable filesystem changes in an image                           |

## **34.42 Create a Dockerfile for FastAPI**

```
FROM python:3.12-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .

RUN pip install --no-cache-dir \
    -r requirements.txt

RUN useradd --create-home appuser

COPY --chown=appuser:appuser . .

USER appuser

EXPOSE 8000

CMD ["uvicorn", "app.main:app", \
     "--host", "0.0.0.0", "--port", "8000"]
```

### **Understand every instruction**

| Instruction | Purpose                                 |
| ----------- | --------------------------------------- |
| `FROM`      | Select the base image                   |
| `WORKDIR`   | Set the working directory               |
| `ENV`       | Configure environment variables         |
| `COPY`      | Copy project files into the image       |
| `RUN`       | Execute commands during image building  |
| `USER`      | Select the user running the application |
| `EXPOSE`    | Document the intended network port      |
| `CMD`       | Define the default startup command      |

Build:

```
docker build -t ai-service:1.0 .
```

Run:

```
docker run --rm -p 8000:8000 ai-service:1.0
```

The application becomes accessible through the mapped host port.

## **34.43 Docker layer caching**

Notice the order:

```
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
```

Dependencies are installed before copying frequently changing application code.

If only your Python source changes, Docker may reuse the existing dependency-installation layer.

This makes subsequent image builds faster.

## **34.44 CMD vs ENTRYPOINT**

| CMD                                        | ENTRYPOINT                                              |
| ------------------------------------------ | ------------------------------------------------------- |
| Provides a default command or arguments    | Defines the main executable behaviour                   |
| More easily overridden at runtime          | Typically remains the primary executable                |
| Suitable for configurable startup commands | Suitable for containers acting as dedicated executables |

Example:

```
ENTRYPOINT ["python"]
CMD ["main.py"]
```

By default, the container executes:

```
python main.py
```

Runtime arguments can replace the default `CMD`.

## **34.45 What is&#x20;**`.dockerignore`**?**

It prevents unnecessary files from entering the Docker build context.

```
.git
.venv
__pycache__
.pytest_cache
.env
*.log
node_modules
models/
```

For OfflineLM-related services, excluding large local GGUF files may prevent unnecessarily enormous build contexts when models are distributed independently.

## **34.46 Docker image optimization**

| Technique                   | Benefit                                |
| --------------------------- | -------------------------------------- |
| Slim base images            | Reduce image size                      |
| Multi-stage builds          | Exclude unnecessary build dependencies |
| Layer caching               | Faster rebuilding                      |
| `.dockerignore`             | Reduce build context                   |
| Pin dependencies            | Improve reproducibility                |
| Non-root user               | Reduce privileges                      |
| Remove unnecessary packages | Reduce attack surface                  |
| Image scanning              | Identify known vulnerabilities         |

A small image is useful, but required libraries for OCR, PDF rendering and model execution must still be included.

# **Part J: Docker Compose**

## **34.47 What is Docker Compose?**

Docker Compose allows multiple related containers to be defined and managed together.

For your AI application:

```
Docker Compose
│
├── Django API
├── FastAPI AI Service
├── PostgreSQL
├── Redis
├── Background Worker
└── Scheduler
```

## **34.48 Docker Compose example**

```
services:

  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      DATABASE_URL: ${DATABASE_URL}
      REDIS_URL: redis://redis:6379/0
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_healthy

  postgres:
    image: postgres:17
    environment:
      POSTGRES_DB: ai_app
      POSTGRES_USER: appuser
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U appuser -d ai_app"]
      interval: 5s
      timeout: 3s
      retries: 10

  redis:
    image: redis:7
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 5s
      timeout: 3s
      retries: 10

volumes:
  pgdata:
```

Start:

```
docker compose up --build -d
```

Inspect logs:

```
docker compose logs -f api
```

Stop:

```
docker compose down
```

The database and Redis services do not need publicly exposed ports for the API container to communicate with them.

### **Important interview question**

Why does the API use `redis://redis:6379` rather than `localhost:6379`?

Inside the API container, `localhost` refers to the API container itself.

Docker Compose provides service-name-based network discovery, allowing the API to reach the Redis service using its name.

## **34.49 Containers are disposable; data is not**

A container can be replaced or removed.

Important information must survive appropriately configured container replacement.

| Data                       | Suitable persistence               |
| -------------------------- | ---------------------------------- |
| PostgreSQL records         | Database volume or managed RDS     |
| Uploaded PDFs              | S3                                 |
| AI-generated reports       | Object storage                     |
| Job states                 | PostgreSQL                         |
| Model files                | Persistent volume or model storage |
| Temporary processing files | Controlled temporary storage       |
| Logs                       | Centralized logging infrastructure |

Containerization alone does not guarantee durable storage, backups or disaster recovery.

# **Part K: Cloud Deployment — AWS EC2, ECS and Kubernetes**

## **34.50 Important AWS deployment services**

| AWS service     | Purpose                                           |
| --------------- | ------------------------------------------------- |
| EC2             | Virtual servers                                   |
| ECS             | Container orchestration                           |
| ECR             | Container image registry                          |
| Fargate         | Managed compute for supported container workloads |
| EKS             | Managed Kubernetes                                |
| RDS             | Managed relational databases                      |
| ElastiCache     | Managed caching infrastructure                    |
| S3              | Object storage                                    |
| SQS             | Message queues                                    |
| Lambda          | Event-driven function execution                   |
| ALB             | Application load balancing                        |
| CloudWatch      | Logs, metrics and alarms                          |
| Secrets Manager | Secure secret management                          |
| IAM             | Identity and access management                    |
| EventBridge     | Event routing and scheduled execution             |

## **34.51 EC2 vs ECS vs Fargate vs EKS**

| Technology | What it provides                 | Suitable example                                        |
| ---------- | -------------------------------- | ------------------------------------------------------- |
| EC2        | Virtual machine infrastructure   | Custom scraper server                                   |
| ECS        | AWS container orchestration      | FastAPI services and document workers                   |
| Fargate    | Managed container compute        | Containerized workers without managing servers directly |
| EKS        | Managed Kubernetes control plane | Kubernetes-based multi-service infrastructure           |

ECS can use different compute capacity options, including EC2 and Fargate. Fargate is therefore not simply an alternative container orchestrator to ECS.

For your existing AWS-oriented judicial processing architecture, ECS and SQS are reasonable starting points.

## **34.52 AWS ECR**

ECR stands for Elastic Container Registry.

```
Developer Code
      ↓
CI Pipeline
      ↓
Build Docker Image
      ↓
Push Versioned Image to ECR
      ↓
ECS Retrieves Image
      ↓
Deploy New Application Version
```

Use immutable image identifiers or uniquely versioned tags to make deployments traceable.

## **34.53 What is Kubernetes?**

Kubernetes manages containerized applications across a cluster of machines.

It handles workload scheduling, service discovery, replica management, rolling deployments and related infrastructure operations.

### **Important Kubernetes concepts**

| Concept                   | Meaning                                     |
| ------------------------- | ------------------------------------------- |
| Cluster                   | Managed collection of compute resources     |
| Node                      | Machine participating in the cluster        |
| Pod                       | Smallest deployable workload unit           |
| Deployment                | Manages desired application replicas        |
| Service                   | Stable network access to selected workloads |
| Ingress                   | Defines supported external HTTP routing     |
| ConfigMap                 | Non-secret configuration                    |
| Secret                    | Sensitive configuration resource            |
| PersistentVolume          | Persistent storage resource                 |
| Job                       | Run-to-completion workload                  |
| CronJob                   | Scheduled job creation                      |
| Horizontal Pod Autoscaler | Adjusts replicas using configured metrics   |

### **Docker vs Kubernetes**

Docker-related tools package and run containers. Kubernetes coordinates containerized workloads across infrastructure.

For a small AI application, Kubernetes may introduce unnecessary operational complexity. Use it when the scale, deployment requirements and organizational infrastructure justify it.

# **Part L: Production Application Architecture**

## **34.54 Deploying your AI application**

A proposed production deployment based on your existing stack could look like this:

Simplified proposed deployment. Authentication, network isolation, storage permissions, monitoring and persistent execution state apply across services.

A complete production deployment should additionally implement secure networking, database migrations, backups, service discovery, authorization, secret management, logging and deployment health checks.

## **34.55 Health checks**

Health checks determine whether an application is functioning or ready to receive requests.

```
from fastapi import FastAPIapp = FastAPI()@app.get("/health/live")def liveness():    return {"status": "alive"}
```

### **Liveness vs readiness vs startup checks**

| Check     | Question answered                             |
| --------- | --------------------------------------------- |
| Liveness  | Is the application process functioning?       |
| Readiness | Can the application currently accept traffic? |
| Startup   | Has initialization completed?                 |

For example, OfflineLM or a model-serving container may require considerable time to initialize its model before becoming ready.

Avoid calling an expensive LLM on every health check. This creates unnecessary costs and may make health checks themselves unreliable.

## **34.56 Load balancing**

A load balancer distributes incoming requests among available application instances.

```
                  Users
                    ↓
              Load Balancer
                    │
      ┌─────────────┼─────────────┐
      ↓             ↓             ↓
   API 1          API 2          API 3
      │             │             │
      └─────────────┼─────────────┘
                    ↓
          Shared Database / Redis
```

This is why application state should generally not depend exclusively on a particular worker's local memory.

For example, an Interact session started on API instance 1 may receive a cancellation request through API instance 3.

## **34.57 Stateless vs stateful applications**

| Stateless                                  | Stateful                                   |
| ------------------------------------------ | ------------------------------------------ |
| No required persistent local request state | Maintains relevant state across operations |
| Easier to replace individual API instances | Requires coordinated state management      |
| Common for scalable HTTP services          | Common for databases and storage systems   |

An AI application can have stateless API instances while keeping conversation history and processing state in PostgreSQL and Redis.

# **Part M: Deployment Strategies**

## **34.58 Rolling deployment**

A rolling deployment gradually replaces old application instances with new ones.

Before

v1

v1

v1

v1

Step 1

v2

v1

v1

v1

Step 2

v2

v2

v1

v1

Step 3

v2

v2

v2

v1

After

v2

v2

v2

v2

New instances gradually replace old instances. Availability depends on capacity, health checks and deployment configuration.

Advantages include controlled replacement and potentially uninterrupted service.

Both application versions may operate simultaneously, so API and database compatibility are important.

## **34.59 Blue-green deployment**

Blue-green deployment maintains two application environments.

Load balancer

**Blue**

Version 1

Previous environment

**Green**

Version 2

New environment

Validate the green environment and switch production traffic when it is ready. Retain blue for an eligible rollback.

Rollback may involve switching traffic back to the previous environment, provided database and external-state compatibility has been maintained.

## **34.60 Canary deployment**

A canary deployment initially sends a small portion of production traffic to the new application version.

### **Canary deployment simulator**

Assume 10,000 incoming requests are distributed according to configured traffic weights.

Traffic to new version

**10%**

Old version (v1)

# **9,000**

Expected requests

New version (v2)

# **1,000**

Expected requests

Monitor error rate, latency, resource consumption and AI response quality before increasing traffic.

## **34.61 Rolling vs blue-green vs canary**

| Rolling                        | Blue-green                                | Canary                                 |
| ------------------------------ | ----------------------------------------- | -------------------------------------- |
| Gradually replace instances    | Maintain separate environments            | Gradually increase new-version traffic |
| Efficient infrastructure usage | Potentially higher infrastructure cost    | Limits initial release exposure        |
| Requires compatible versions   | Traffic switching can simplify rollback   | Requires detailed monitoring           |
| Good for ordinary updates      | Good for controlled environment switching | Good for higher-risk changes           |

For LLM prompt changes, model upgrades and retrieval changes, canary releases can help detect quality regressions before exposing every user to the new behaviour.

# **Part N: Configuration, Security and Infrastructure**

## **34.62 Environment management**

A production application commonly maintains separate environments.

| Environment | Purpose                    |
| ----------- | -------------------------- |
| Development | Local feature development  |
| Testing     | Automated verification     |
| Staging     | Production-like validation |
| Production  | Real users and data        |

Each environment should have appropriately isolated credentials, databases, storage and configuration.

## **34.63 Environment variables and secrets**

Avoid hardcoding credentials:

```
API_KEY = "actual-secret-key"
```

Instead:

```
import osapi_key = os.environ["ANTHROPIC_API_KEY"]
```

For production AWS services, prefer appropriate IAM roles and managed secret services where applicable.

| Information               | Storage approach                                |
| ------------------------- | ----------------------------------------------- |
| Application configuration | Environment variables or configuration services |
| Database password         | Secret management service                       |
| AWS service permissions   | IAM roles                                       |
| Anthropic API key         | Secret management service                       |
| Feature flags             | Configuration or feature-flag service           |
| Prompt versions           | Version-controlled registry                     |

Never commit actual `.env` files containing credentials to Git.

## **34.64 Infrastructure as Code**

Infrastructure as Code, or IaC, defines infrastructure using version-controlled configuration.

Common tools include Terraform, AWS CloudFormation and AWS CDK.

```
Infrastructure Configuration
           ↓
Review Proposed Changes
           ↓
Automated Provisioning
           ↓
EC2 / ECS / RDS / SQS / S3
```

Instead of manually creating every AWS resource, the organization can reproduce infrastructure through controlled deployment workflows.

## **34.65 Database migration strategies**

Suppose your InteractContext model needs a new field.

An unsafe release might rename or remove an existing database column while old application instances still depend on it.

A safer approach is the expand-and-contract pattern:

```
Release 1: Add new column
        ↓
Release 2: Support old and new schema
        ↓
Backfill existing records
        ↓
Release 3: Switch application to new column
        ↓
Release 4: Remove obsolete column
```

This is particularly important for rolling and canary deployments.

## **34.66 Zero-downtime deployment**

Zero-downtime deployment attempts to release application changes without interrupting ordinary service availability.

It requires coordination between load balancing, health checks, compatible database migrations, graceful shutdown, worker draining and sufficient capacity.

Long-running AI jobs require special handling so that deployments do not silently abandon active document processing.

# **Part O: MLOps, LLMOps and AgentOps**

This is one of the most important sections for your AI Engineer interview.

## **34.67 What is MLOps?**

MLOps stands for Machine Learning Operations.

It applies software engineering and operational practices to the machine-learning lifecycle.

```
Collect Data
      ↓
Validate Dataset
      ↓
Train Model
      ↓
Evaluate Model
      ↓
Register Model
      ↓
Deploy Model
      ↓
Monitor Performance
      ↓
Retrain When Justified
```

Important MLOps concepts include dataset versioning, experiment tracking, reproducible training, model registries, model serving, drift detection and continuous evaluation.

## **34.68 What is LLMOps?**

LLMOps focuses on the lifecycle and operational management of LLM-powered applications.

Unlike traditional machine-learning applications, many LLM applications do not train their foundation models.

Instead, developers manage prompts, retrieval pipelines, tool definitions, model configurations, conversation context, embeddings and evaluation datasets.

```
Prompt + Model + Retrieval + Tools
                 ↓
            Evaluation
                 ↓
        Versioned Configuration
                 ↓
             Deployment
                 ↓
      Quality, Cost and Latency
                 ↓
         Continuous Improvement
```

## **34.69 DevOps vs MLOps vs LLMOps vs AgentOps**

| DevOps                | MLOps                             | LLMOps                                    | AgentOps                            |
| --------------------- | --------------------------------- | ----------------------------------------- | ----------------------------------- |
| Software lifecycle    | ML model lifecycle                | LLM application lifecycle                 | Agent execution lifecycle           |
| Code versioning       | Dataset and model versioning      | Prompt and model configuration versioning | Agent, tool and workflow versioning |
| Software testing      | Model performance evaluation      | Response and retrieval evaluation         | Tool and task-success evaluation    |
| Deployment monitoring | Model drift monitoring            | Quality, token and latency monitoring     | Execution and action monitoring     |
| CI/CD                 | Training and deployment pipelines | Evaluation-driven releases                | Workflow and tool safety gates      |

AgentOps additionally focuses on tool-call traces, memory behaviour, execution trajectories, loops, human approvals, termination conditions and side effects.

## **34.70 Common operational tools**

| Tool             | Typical purpose                         |
| ---------------- | --------------------------------------- |
| MLflow           | Experiment tracking and model lifecycle |
| DVC              | Data and experiment versioning          |
| Weights & Biases | Experiment tracking and evaluation      |
| Langfuse         | LLM observability and evaluation        |
| LangSmith        | LLM and agent tracing and evaluation    |
| RAGAS            | RAG evaluation                          |
| DeepEval         | LLM application evaluation              |
| Promptfoo        | Prompt and model evaluation             |
| OpenTelemetry    | General application telemetry           |
| Prometheus       | Metrics                                 |
| Grafana          | Monitoring dashboards                   |

These are representative tools, not a requirement to introduce every one into the same application.

# **Part P: Testing LLM Applications**

## **34.71 Traditional software testing vs LLM evaluation**

Traditional functions often have deterministic expected outputs.

```
assert calculate_profit(100, 70) == 30
```

LLMs can produce different valid responses.

Question:

```
What is the lease duration?
```

Possible answers:

```
The lease lasts 12 months.

The agreement has a one-year duration.

12 months.
```

An exact string comparison would incorrectly reject some semantically equivalent answers.

| Traditional testing            | LLM evaluation                                  |
| ------------------------------ | ----------------------------------------------- |
| Often deterministic assertions | May require semantic and statistical evaluation |
| Exact expected values          | Multiple acceptable answers                     |
| Code-path correctness          | Accuracy, grounding and relevance               |
| Generally reproducible inputs  | Outputs may vary across executions              |
| Function and integration tests | Golden datasets, rubrics and judge models       |

Use conventional testing for deterministic business logic and specialized evaluation for probabilistic AI behaviour.

## **34.72 What is a golden evaluation dataset?**

A golden dataset contains representative inputs with verified expected results or evaluation criteria.

For your rental agreement comparison feature:

```
{
  "test_id": "LEASE_001",
  "document_id": "DOC101",
  "question": "What is the lease duration?",
  "expected_answer": {
    "value": 12,
    "unit": "months"
  },
  "expected_evidence": {
    "page": 4
  }
}
```

Other test cases could cover missing information, contradictory clauses, scanned documents, multiple parties, prompt injection and unusually large documents.

## **34.73 AI evaluation metrics**

| Component             | Metric                                       |
| --------------------- | -------------------------------------------- |
| Structured extraction | Field-level exact-match accuracy             |
| Document retrieval    | Recall\@K and Precision\@K                   |
| Citations             | Evidence correctness and coverage            |
| Narrative answer      | Faithfulness and relevance                   |
| Structured response   | Schema-validation rate                       |
| Agent execution       | Task-success rate                            |
| Tool usage            | Correct-tool selection and argument accuracy |
| Security              | Prompt-injection resistance                  |
| Performance           | TTFT, P95 latency and throughput             |
| Efficiency            | Cost per successful task                     |

LLM-as-a-judge can help evaluate subjective answers, but its judgments should be calibrated against human-reviewed examples.

## **34.74 Prompt versioning**

Suppose you have a prompt:

```
INTERACT_TABULAR_V1
```

A developer modifies the instructions:

```
INTERACT_TABULAR_V2
```

The new prompt could improve JSON accuracy while accidentally reducing citation quality.

Version important configuration together.

```
experiment:
  name: rental-agreement-extraction

  prompt_version: v2

  model_id: configured-model

  schema_version: v1

  retrieval_config_version: v3

  dataset_version: lease-eval-v1
```

This makes evaluation results reproducible and easier to investigate.

## **34.75 Evaluation-driven deployment**

Suppose you are considering a new prompt or model configuration.

### **Illustrative AI release evaluation**

| Metric              | Current | Candidate |
| ------------------- | ------- | --------- |
| Extraction accuracy | 92%     | 96%       |
| Citation accuracy   | 94%     | 90%       |
| JSON validity       | 97%     | 99%       |
| P95 latency         | 8.2s    | 6.5s      |
| Cost per task       | ₹2.40   | ₹1.90     |

Release blocked

Citation quality requires investigation.

Hypothetical release policy requiring citation accuracy of at least 93%.

The candidate model improves accuracy, latency and cost but reduces citation accuracy below the required threshold.

For a legal application, that regression may be unacceptable despite the other improvements.

## **34.76 Interactive LLM release quality gate**

### **AI deployment readiness simulator**

Adjust candidate evaluation results to see whether an illustrative release policy passes.

Extraction accuracy

**96%**

Citation accuracy

**94%**

JSON validity

**99%**

P95 latency

**7.0s**

Cost per successful task

**₹1.90**

Extraction accuracy ≥ 95%

Citation accuracy ≥ 93%

JSON validity ≥ 98%

P95 latency ≤ 8 seconds

Cost per task ≤ ₹2.50

Release decision

Quality gates passed

These thresholds are educational examples. Actual release decisions also require sufficient evaluation samples, security tests and appropriate approvals.

## **34.77 Offline vs online evaluation**

| Offline evaluation              | Online evaluation                    |
| ------------------------------- | ------------------------------------ |
| Uses predefined test datasets   | Uses production observations         |
| Before deployment               | During or after deployment           |
| Controlled testing              | Real-world behaviour                 |
| Supports regression comparisons | Detects changing usage patterns      |
| Lower exposure to users         | Requires privacy and safety controls |

A reliable LLMOps strategy combines both.

## **34.78 What is drift?**

Drift describes relevant changes between previously evaluated conditions and current conditions.

| Drift type                      | Example                                                      |
| ------------------------------- | ------------------------------------------------------------ |
| Data drift                      | Users begin uploading more scanned documents                 |
| Concept drift                   | Relationships between inputs and expected predictions change |
| Retrieval drift                 | Changes to the knowledge base alter retrieved evidence       |
| Prompt or model behaviour drift | Responses change after configuration or provider updates     |
| Usage drift                     | Interactive usage shifts toward much longer documents        |

Monitoring enables engineers to identify when previously acceptable behaviour no longer meets requirements.

## **34.79 A/B testing vs shadow testing**

| A/B testing                                 | Shadow testing                                                    |
| ------------------------------------------- | ----------------------------------------------------------------- |
| Different versions serve selected users     | Candidate processes copies of eligible inputs                     |
| User receives the assigned version's output | Candidate output is not shown to the user                         |
| Measures comparative user outcomes          | Measures candidate behaviour without directly replacing responses |
| Requires careful experimentation            | Can increase processing costs                                     |

For a new legal extraction model, shadow testing could compare outputs against the existing model before introducing the candidate to users.

Confidential document handling and model-provider authorization must still be enforced.

# **Part Q: Practical Project — Production-Ready AI Reporting Application**

This project combines nearly everything we have studied throughout Phases 1 and 2.

It is particularly suitable as a second portfolio project alongside OfflineLM.

## **34.80 Project objective**

Build an AI-powered business analytics application capable of accepting Excel and CSV files, calculating business KPIs, answering natural-language questions, generating dashboards and delivering automated MIS reports.

### **Proposed technology stack**

| Layer              | Technology                              |
| ------------------ | --------------------------------------- |
| Frontend           | Next.js or Streamlit                    |
| Backend            | FastAPI                                 |
| Data analysis      | Pandas, NumPy                           |
| Analytical queries | PostgreSQL or DuckDB                    |
| AI orchestration   | Tool-calling LLM or agent workflow      |
| Validation         | Pydantic                                |
| Excel exports      | XlsxWriter                              |
| PDF exports        | ReportLab or HTML-to-PDF                |
| Background jobs    | Celery or SQS                           |
| Cache              | Redis                                   |
| Unit testing       | Pytest                                  |
| API testing        | HTTPX                                   |
| Browser testing    | Playwright                              |
| AI evaluation      | Golden dataset and evaluation framework |
| Containerization   | Docker                                  |
| CI/CD              | GitHub Actions                          |
| Cloud deployment   | AWS ECS                                 |
| Monitoring         | CloudWatch or OpenTelemetry             |

## **34.81 Project folder structure**

```
ai-business-analyst/
│
├── app/
│   ├── main.py
│   ├── config.py
│   │
│   ├── api/
│   │   ├── uploads.py
│   │   ├── analytics.py
│   │   └── reports.py
│   │
│   ├── services/
│   │   ├── data_cleaning.py
│   │   ├── kpi_calculator.py
│   │   ├── llm_service.py
│   │   └── report_generator.py
│   │
│   ├── agents/
│   │   ├── analyst.py
│   │   ├── tools.py
│   │   └── prompts.py
│   │
│   ├── repositories/
│   ├── schemas/
│   └── workers/
│
├── tests/
│   ├── unit/
│   ├── integration/
│   ├── e2e/
│   └── fixtures/
│
├── evaluations/
│   ├── golden_dataset.jsonl
│   ├── evaluate.py
│   └── thresholds.yaml
│
├── infrastructure/
├── .github/workflows/
├── Dockerfile
├── compose.yaml
├── requirements.txt
├── .env.example
└── README.md
```

## **34.82 Test the deterministic analytics layer**

```
from decimal import Decimaldef calculate_metrics(revenue, expenses, target):    profit = revenue - expenses    return {        "revenue": revenue,        "expenses": expenses,        "profit": profit,        "profit_margin": (            profit / revenue            if revenue != 0 else None        ),        "target_achievement": (            revenue / target            if target != 0 else None        )    }
```

Test:

```
def test_business_metrics():    result = calculate_metrics(        Decimal("3500000"),        Decimal("3100000"),        Decimal("5500000")    )    assert result["profit"] == Decimal("400000")    assert result["profit_margin"].quantize(        Decimal("0.0001")    ) == Decimal("0.1143")    assert result["target_achievement"].quantize(        Decimal("0.0001")    ) == Decimal("0.6364")
```

These tests verify the financial calculations independently of the LLM.

## **34.83 Test the AI interpretation layer**

```
from unittest.mock import AsyncMockimport pytestasync def generate_insights(provider, metrics):    return await provider.analyze(metrics)@pytest.mark.asyncioasync def test_ai_insight_service():    provider = AsyncMock()    provider.analyze.return_value = {        "summary": "Profitability has declined."    }    metrics = {        "revenue": 3500000,        "profit": 400000,        "profit_margin": 0.1143    }    result = await generate_insights(        provider,        metrics    )    assert "summary" in result    provider.analyze.assert_awaited_once_with(        metrics    )
```

This verifies application integration behaviour.

A separate live-model evaluation should verify whether the generated summary is factually correct and supported by the supplied metrics.

## **34.84 Complete test strategy**

| Component            | Test                                      |
| -------------------- | ----------------------------------------- |
| Excel upload         | Validate schema and file limits           |
| CSV processing       | Verify quoted fields and missing values   |
| Data cleaning        | Verify normalization and deduplication    |
| KPI calculator       | Compare against verified expected values  |
| Database             | Verify persistence and authorization      |
| AI agent             | Verify approved tool selection            |
| LLM integration      | Mock failures, retries and timeouts       |
| AI-generated insight | Evaluate factual grounding                |
| Excel export         | Reopen workbook and verify stored results |
| PDF report           | Verify required content and rendering     |
| Background jobs      | Verify idempotency and recovery           |
| Frontend             | Verify upload-to-dashboard workflow       |
| Performance          | Benchmark representative workloads        |
| Deployment           | Verify health endpoints and smoke tests   |

## **34.85 Production release workflow**

```
Develop Feature
      ↓
Write Unit Tests
      ↓
Create Pull Request
      ↓
Run CI Checks
      ↓
Run Integration Tests
      ↓
Run AI Evaluation Dataset
      ↓
Compare Quality and Cost Thresholds
      ↓
Build Docker Image
      ↓
Push Image to ECR
      ↓
Deploy to Staging
      ↓
Run Smoke Tests
      ↓
Canary Production Release
      ↓
Monitor and Promote or Roll Back
```

This would demonstrate much more engineering depth than simply creating an LLM chatbot.

# **Part R: Important Interview Questions and Answers**

| Interview question                        | Interview-ready answer                                                              |
| ----------------------------------------- | ----------------------------------------------------------------------------------- |
| What is unit testing?                     | Testing individual application behaviours independently.                            |
| What is integration testing?              | Verifying communication between components.                                         |
| What is end-to-end testing?               | Testing the complete user workflow.                                                 |
| What is regression testing?               | Ensuring existing functionality remains correct after changes.                      |
| What is Pytest?                           | A Python automated testing framework.                                               |
| What is a fixture?                        | A reusable resource or setup mechanism for tests.                                   |
| What is mocking?                          | Replacing a dependency with controlled simulated behaviour.                         |
| Mock vs AsyncMock?                        | Mock simulates ordinary interactions; AsyncMock supports awaitable interactions.    |
| What is test coverage?                    | Measurement of code exercised by tests.                                             |
| Does 100% coverage guarantee correctness? | No. Tests can contain incorrect assertions or miss important requirements.          |
| What is TDD?                              | Writing tests before implementation using Red, Green, Refactor.                     |
| What is BDD?                              | Describing and verifying application behaviour through business-readable scenarios. |
| What is linting?                          | Static analysis for selected code-quality and programming issues.                   |
| What is static type checking?             | Identifying type-related problems before runtime.                                   |
| What is DevOps?                           | Practices combining development and operations to improve software delivery.        |
| What is CI?                               | Continuous Integration with automated verification.                                 |
| What is CD?                               | Continuous Delivery or Continuous Deployment.                                       |
| What is GitHub Actions?                   | A repository-integrated workflow automation platform.                               |
| What is Docker?                           | A platform for building and running containerized applications.                     |
| Image vs container?                       | A packaged image versus an instance created from that image.                        |
| What is Docker Compose?                   | A tool for defining and managing multi-container applications.                      |
| What is a Docker volume?                  | A mechanism for persisting data independently of a container's writable layer.      |
| What is Kubernetes?                       | A container orchestration platform.                                                 |
| What is a Pod?                            | Kubernetes' smallest deployable workload unit.                                      |
| What is ECS?                              | AWS-managed container orchestration.                                                |
| What is Fargate?                          | Managed compute capacity for supported container workloads.                         |
| What is ECR?                              | AWS container image registry.                                                       |
| What is a health check?                   | A check determining application health or readiness.                                |
| Liveness vs readiness?                    | Whether a process is functioning versus whether it should receive traffic.          |
| What is rolling deployment?               | Incrementally replacing application instances.                                      |
| What is blue-green deployment?            | Maintaining separate release environments and switching traffic.                    |
| What is canary deployment?                | Initially routing limited production traffic to a new release.                      |
| What is IaC?                              | Managing infrastructure using version-controlled configuration.                     |
| What is MLOps?                            | Operational management of the ML lifecycle.                                         |
| What is LLMOps?                           | Operational management of LLM-powered applications.                                 |
| What is AgentOps?                         | Monitoring, evaluating and managing AI-agent execution.                             |
| What is a golden dataset?                 | Representative evaluation inputs with verified expected results or criteria.        |
| What is prompt versioning?                | Tracking and reproducing prompt configurations across changes.                      |
| What is shadow testing?                   | Evaluating a candidate without showing its outputs to ordinary users.               |
| What is drift?                            | Relevant changes in data, behaviour or operating conditions over time.              |

# **Part S: Scenario-Based Interview Questions**

## **Scenario 1: How do you test an application that calls an LLM?**

**Suggested answer:**

I would separate deterministic application logic from probabilistic model behaviour. I would use mocks to test API integration, retries, timeouts, structured parsing and error handling. For actual model quality, I would maintain a representative golden dataset and evaluate extraction accuracy, groundedness, citations, latency and cost.

## **Scenario 2: Your new prompt improves accuracy but increases hallucinations**

I would evaluate the change against multiple quality metrics rather than relying on overall accuracy. If the hallucination or grounding metrics violate the release requirements, I would block deployment, investigate failing examples and improve the prompt before reevaluation.

## **Scenario 3: Your application works locally but fails in production**

I would investigate dependency versions, environment configuration, network permissions, infrastructure limits and startup logs. Containerized builds and production-like staging environments would help reduce environmental differences.

## **Scenario 4: How would you deploy a FastAPI application on AWS?**

I would containerize the application, configure automated CI checks, build a versioned image and publish it to ECR. I would deploy the image through ECS, configure appropriate networking, load balancing, health checks, secrets and logging, and use managed services for persistent data where appropriate.

## **Scenario 5: Production deployment interrupts active document-processing jobs**

I would separate durable processing jobs from the API lifecycle. Workers would stop accepting new tasks during shutdown, complete or checkpoint active operations where possible, and allow unfinished jobs to be recovered through queue acknowledgement and lease mechanisms.

## **Scenario 6: Your new release introduces billing errors**

I would halt or roll back the affected release where safe, investigate transaction and usage records, and reconcile any incorrect allocations. I would create regression tests covering subscription upgrades, concurrent quota consumption and preservation of previously consumed tokens.

Application rollback alone may not correct already-persisted billing effects.

## **Scenario 7: How would you test multi-tenant document security?**

I would create test users belonging to different organizations and verify that unauthorized access is rejected at the API, database, document retrieval, caching and S3 URL-generation boundaries.

I would test direct object-ID access rather than relying only on whether unauthorized information is hidden in the frontend.

## **Scenario 8: How would you deploy a new LLM model safely?**

I would version the model configuration, evaluate it against an existing benchmark, verify quality, security, cost and latency requirements, and introduce the candidate through shadow testing or a controlled canary release.

Production monitoring would determine whether to promote or roll back the configuration.

## **Scenario 9: Why not call the real LLM API during every unit test?**

Real model calls introduce cost, latency, external dependencies and output variability. Mocked unit tests are faster and more reliable for application behaviour. Separate integration tests and live-model evaluations are still needed to verify real provider compatibility and response quality.

## **Scenario 10: What makes an AI application production-ready?**

A production-ready AI application requires validated inputs, secure authorization, reliable model integration, deterministic business calculations, durable job handling, bounded retries, cancellation, monitoring, evaluation datasets, automated testing, reproducible deployment and recovery mechanisms.

A working demonstration alone is insufficient.

# **Part T: Relating This Topic to Your Professional Experience**

| Your project or feature         | Relevant engineering concept               |
| ------------------------------- | ------------------------------------------ |
| Django and FastAPI              | API and integration testing                |
| Next.js                         | Browser-based end-to-end testing           |
| Claude asynchronous integration | AsyncMock and provider testing             |
| Bedrock retrieval               | Retrieval evaluation                       |
| Interact tabular mode           | Structured extraction regression tests     |
| Interact narrative mode         | Groundedness evaluation                    |
| Citation extraction             | Evidence verification tests                |
| Batch audit logs                | Job lifecycle integration tests            |
| Session cancellation            | Concurrency and failure testing            |
| Judicial extraction             | Golden metadata datasets                   |
| Nemotron JSON repair            | Malformed-output regression testing        |
| OCR benchmarking                | Quality and performance evaluation         |
| Billing and quotas              | Transaction and concurrency testing        |
| Private spaces                  | Multi-tenant security testing              |
| Redis Streams                   | Event delivery and recovery testing        |
| SQS and ECS                     | Distributed infrastructure deployment      |
| AWS RDS                         | Database integration                       |
| OfflineLM                       | Cross-platform and local inference testing |
| LLM usage dashboard             | Production observability                   |
| Contract lifecycle management   | End-to-end workflow testing                |

## **Interview-ready explanation**

> I have experience working with AI-powered applications involving Django, FastAPI, PostgreSQL, Redis, AWS services and external LLM providers.
>
> I understand how to test deterministic business logic separately from probabilistic AI responses using unit tests, integration tests, mocks and specialized evaluation datasets.
>
> For production deployment, I understand containerization, CI/CD, cloud infrastructure, secure configuration management and monitoring.
>
> I also consider LLM-specific operational requirements such as prompt versioning, retrieval quality, citation accuracy, inference costs, model latency and safe model upgrades.
>
> My approach is to ensure that an AI application is not only functional but also reliable, measurable, secure and maintainable.

When explaining your experience, distinguish tools and deployment practices you have implemented from those you understand or intend to introduce.

# **Revision Cheat Sheet**

| Requirement                  | Technology or technique     |
| ---------------------------- | --------------------------- |
| Test Python functions        | Pytest                      |
| Reuse test resources         | Fixtures                    |
| Test multiple inputs         | Parameterization            |
| Simulate external APIs       | Mock                        |
| Simulate asynchronous APIs   | AsyncMock                   |
| Test HTTP endpoints          | TestClient / HTTPX          |
| Test browser workflows       | Playwright                  |
| Measure tested code          | pytest-cov                  |
| Detect code issues           | Ruff                        |
| Format code                  | Black / Ruff formatter      |
| Check types                  | MyPy / Pyright              |
| Track changes                | Git                         |
| Automate checks              | GitHub Actions              |
| Package application          | Docker                      |
| Manage local services        | Docker Compose              |
| Store container images       | ECR                         |
| Deploy containers            | ECS / Kubernetes            |
| Manage infrastructure        | Terraform / CloudFormation  |
| Manage credentials           | Secrets Manager             |
| Release gradually            | Canary deployment           |
| Switch environments          | Blue-green deployment       |
| Monitor infrastructure       | CloudWatch                  |
| Trace applications           | OpenTelemetry               |
| Evaluate LLM quality         | Golden datasets and rubrics |
| Track AI configurations      | Prompt and model versioning |
| Monitor AI applications      | LLMOps                      |
| Monitor autonomous workflows | AgentOps                    |

The code snippets in this lesson are educational and have not been independently executed here. Docker images, dependency versions, GitHub Actions versions and deployment configurations are representative choices, not verified latest releases or production-tested configurations.

# **Phase 2 Completed — Python Development**

Overall interview preparation

# **70.83%**

34 of 48 topics completed



Phase 1: AI and Automation

**17/17**



Phase 2: Python Development

**17/17**



Phase 3: Dashboard and MIS

**0/14**

You have now completed the AI, GenAI, LLM, agent engineering and Python development portions of the preparation roadmap.

# **Phase 3: Dashboard and MIS Development**

The remaining 14 topics directly address the business analytics and reporting responsibilities of your target AI Engineer role.

| Topic | Subject                                  |
| ----- | ---------------------------------------- |
| 35    | MIS Fundamentals                         |
| 36    | Business Intelligence and Data Analytics |
| 37    | Business KPIs and Performance Metrics    |
| 38    | Exploratory Data Analysis (EDA)          |
| 39    | Statistics for Business Analytics        |
| 40    | Matplotlib and Seaborn                   |
| 41    | Plotly and Interactive Visualization     |
| 42    | Streamlit Dashboard Development          |
| 43    | Interactive Business Dashboards          |
| 44    | Automated Excel and PDF MIS Reporting    |
| 45    | Natural Language to SQL                  |
| 46    | AI-Generated Business Insights           |
| 47    | Forecasting and Anomaly Detection        |
| 48    | End-to-End AI-Powered MIS Project        |

# **Next: Topic 35 — MIS Fundamentals**

We will cover what MIS actually means in an organization, why companies need it, how different departments use it, operational versus strategic reporting, ERP and CRM integrations, management reporting hierarchies, business decision-making, report automation and the role of AI in MIS.

We will approach these concepts from a developer's perspective, assuming no previous formal background in business management.

**Say Next to begin Phase 3.**
