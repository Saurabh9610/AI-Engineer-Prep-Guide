# Topic 31: Scheduling, Background Jobs and Distributed Task Processing

This is a **very high-priority topic for your AI Engineer interview**, especially considering your existing experience with Claude batch processing, Redis Streams, FastAPI, Django, scheduled judicial scraping, session cancellation and SQS/ECS worker architecture.

In production AI applications, many operations cannot be completed within an ordinary API request. Document processing, OCR, bulk LLM inference, report generation and data synchronization may take minutes or hours.

An AI Engineer must know how to execute these operations reliably without blocking the application.

# Part A: Background Processing Fundamentals

## 31.1 What is a background job?

A background job is an operation executed independently of the immediate user-facing request lifecycle.

### Layman's example

Imagine uploading 500 documents for AI analysis.

Without background processing:

```text
User Uploads Documents
         ↓
API Starts Processing
         ↓
OCR
         ↓
LLM Analysis
         ↓
User Waits Until Everything Finishes
         ↓
Response
```

Problems include request timeouts, interrupted connections, poor user experience and difficulty recovering failed operations.

With background processing:

```text
User Uploads Documents
         ↓
API Creates Processing Job
         ↓
Returns Job ID Immediately
         ↓
Background Workers Process Documents
         ↓
Database Stores Progress
         ↓
User Receives Completion Notification
```

The user can continue using the application while the processing infrastructure executes the job.

## 31.2 Common background job use cases

| Application | Background operation |
|---|---|
| Document intelligence | OCR and metadata extraction |
| RAG | Document chunking and embedding generation |
| AI agents | Long-running research workflows |
| Judicial scraping | Daily court data synchronization |
| Contract management | Expiry and renewal notifications |
| Billing | Payment reconciliation |
| MIS reporting | Monthly Excel and PDF generation |
| Email | Sending scheduled reports |
| Machine learning | Model training and evaluation |
| Search | OpenSearch index synchronization |
| LLM applications | Bulk inference and batch-status polling |

## 31.3 Synchronous vs asynchronous vs background vs distributed execution

These concepts are frequently confused.

| Execution type | Meaning |
|---|---|
| Synchronous | Caller waits for the operation to finish |
| Asynchronous | Execution can yield control while awaiting an operation |
| Concurrent | Multiple operations make progress during overlapping periods |
| Parallel | Multiple operations execute simultaneously |
| Background | Work executes independently of the immediate request lifecycle |
| Distributed | Work executes across multiple processes or machines |
| Scheduled | Work starts at a defined time or interval |
| Durable | Work survives specified process or infrastructure failures |

### Important distinction

An asynchronous function is not automatically a durable background job.

```python
async def analyze_document():

    result = await call_llm()

    return result
```

If the FastAPI endpoint awaits this function, the request remains dependent on its completion.

Likewise:

```python
asyncio.create_task(analyze_document())
```

creates an in-process asynchronous task, but that task can disappear if the application process crashes.

For reliable long-running processing, persistent job state and durable execution infrastructure are required.

---

# Part B: Task Queues and Worker Architecture

## 31.4 What is a task queue?

A task queue holds work that needs to be executed.

Suppose 100 users simultaneously upload documents.

Instead of immediately launching 100 expensive OCR operations, the application places processing requests into a queue.

```text
Incoming Requests
        ↓
     Task Queue
        │
   ┌────┼────┐
   ↓    ↓    ↓
Worker Worker Worker
   1      2      3
```

Workers retrieve and process available tasks according to their configured capacity.

## 31.5 Important components

| Component | Responsibility |
|---|---|
| Producer | Creates and submits tasks |
| Message broker | Manages message transport and delivery |
| Queue | Holds messages awaiting processing |
| Consumer | Receives messages |
| Worker | Executes the requested operation |
| Scheduler | Determines when tasks should be submitted |
| Result backend | Stores task results or execution status |
| Orchestrator | Coordinates dependencies between tasks |
| Dead Letter Queue | Holds jobs that cannot be processed under normal retry policies |

### Example from your judicial pipeline

```text
Court Scraper
    → Producer

SQS
    → Message Queue

ECS Containers
    → Workers

PostgreSQL
    → Persistent Job State

S3
    → Document and Result Storage

EventBridge / Cron
    → Scheduler

CloudWatch
    → Infrastructure Monitoring
```

## 31.6 What does a task message contain?

A task message should generally contain the information necessary to identify and execute the job.

```json
{
  "job_id": "JOB101",
  "task_type": "document_analysis",
  "document_id": "DOC501",
  "s3_key": "clean/DOC501.pdf",
  "schema_version": "v2",
  "attempt": 0
}
```

Avoid placing entire 500 MB PDFs or enormous extracted documents inside queue messages.

Store large content in S3 or another appropriate storage system and pass references through the queue.

## 31.7 Queue vs database

| Queue | Database |
|---|---|
| Delivers work or events | Stores authoritative information |
| Supports producer-consumer communication | Supports queries and relationships |
| Messages may expire | Records persist according to retention policies |
| Optimized for task delivery | Optimized for data management |
| Example: SQS | Example: PostgreSQL |

A queue should not automatically be treated as the authoritative source of job status.

A production application will frequently use both.

---

# Part C: Scheduling with Cron

## 31.8 What is Cron?

Cron is a time-based scheduling mechanism available on Unix-like operating systems.

It can automatically execute commands at specified times.

Common examples include daily scraping, database backups, report generation and cleanup jobs.

Open the current user's Crontab:

```bash
crontab -e
```

View existing schedules:

```bash
crontab -l
```

## 31.9 Cron expression syntax

A traditional five-field Cron expression consists of:

```text
* * * * *
│ │ │ │ │
│ │ │ │ └── Day of week
│ │ │ └──── Month
│ │ └────── Day of month
│ └──────── Hour
└────────── Minute
```

| Field | Range |
|---|---|
| Minute | 0–59 |
| Hour | 0–23 |
| Day of month | 1–31 |
| Month | 1–12 |
| Day of week | 0–7, with Sunday commonly 0 or 7 |

### Common Cron expressions

| Expression | Meaning |
|---|---|
| `* * * * *` | Every minute |
| `*/5 * * * *` | Every five minutes |
| `0 * * * *` | Every hour |
| `0 2 * * *` | Every day at 2 AM |
| `0 8 * * 1-5` | Weekdays at 8 AM |
| `0 0 * * 0` | Every Sunday at midnight |
| `0 8 1 * *` | First day of every month at 8 AM |
| `0 */6 * * *` | Every six hours |

These schedules follow the applicable Cron timezone configuration.

## 31.10 Schedule a Python scraper

```cron
0 2 * * * /opt/scraper/venv/bin/python /opt/scraper/main.py >> /var/log/scraper.log 2>&1
```

Explanation:

| Component | Purpose |
|---|---|
| `0 2 * * *` | Execute daily at 2 AM |
| `/opt/scraper/venv/bin/python` | Python virtual environment executable |
| `/opt/scraper/main.py` | Script to execute |
| `>>` | Append standard output |
| `2>&1` | Redirect standard error to the same destination |

Use absolute paths because Cron jobs may execute with a different working directory and environment from your interactive terminal.

## 31.11 Prevent overlapping Cron jobs

Suppose a scraper runs every five minutes, but each execution requires eight minutes.

```text
10:00 → Job A starts

10:05 → Job B starts

10:08 → Job A completes
```

Two jobs are now running simultaneously.

This may create duplicate downloads, duplicate LLM requests or database conflicts.

On a single Linux host, you can use `flock`:

```cron
*/5 * * * * flock -n /tmp/scraper.lock /opt/scraper/venv/bin/python /opt/scraper/main.py
```

If another cooperating process already holds the lock, the new invocation does not acquire it.

For multiple servers, a local file lock is insufficient. Use an appropriate distributed coordination mechanism.

## 31.12 Cron limitations

| Limitation | Explanation |
|---|---|
| Limited dependency management | Difficult to coordinate complex workflows |
| No built-in application job history | Requires separate persistent logging |
| Limited failure recovery | Retries must be implemented |
| Overlapping execution | Requires coordination |
| Missed execution | Ordinary Cron may not recover missed schedules |
| Distributed execution | Requires additional infrastructure |
| Monitoring | Requires external monitoring mechanisms |

Cron is perfectly reasonable for simple periodic scripts.

For complex, distributed AI processing, use scheduling together with task queues or an orchestration platform.

---

# Part D: APScheduler

## 31.13 What is APScheduler?

APScheduler stands for **Advanced Python Scheduler**.

It allows you to schedule Python functions within an application or a dedicated scheduling service.

Unlike Cron, which schedules operating-system commands, APScheduler works directly with Python functions.

### Types of scheduling triggers

| Trigger | Purpose |
|---|---|
| Date | Execute once at a specified time |
| Interval | Execute repeatedly after a defined interval |
| Cron | Execute according to calendar-based conditions |

For example:

```text
Date trigger:
Send a contract renewal reminder tomorrow.

Interval trigger:
Check Claude batch status every five minutes.

Cron trigger:
Generate monthly MIS reports on the first day.
```

## 31.14 APScheduler implementation

The following example uses the APScheduler 3.x API.

```bash
pip install "apscheduler>=3,<4"
```

```python
from apscheduler.schedulers.blocking import (
    BlockingScheduler
)

from datetime import datetime

scheduler = BlockingScheduler(
    timezone="Asia/Kolkata"
)


def check_batch_status():

    print(
        "Checking batch status:",
        datetime.now()
    )


scheduler.add_job(

    check_batch_status,

    trigger="interval",

    minutes=5,

    id="batch_status_checker",

    max_instances=1,

    coalesce=True
)

scheduler.start()
```

### Important parameters

| Parameter | Meaning |
|---|---|
| `id` | Unique scheduler job identifier |
| `max_instances` | Maximum simultaneous instances of that job within the scheduler |
| `coalesce` | Combine applicable missed executions into one execution |
| `misfire_grace_time` | Allowable delay for a missed scheduled execution |
| `replace_existing` | Replace an existing scheduled job with the same ID |

## 31.15 What is a misfire?

A misfire occurs when a scheduled execution cannot begin at its intended time.

Suppose a report is scheduled at 9 AM, but the scheduler is unavailable until 9:15 AM.

Depending on configuration, the scheduler may execute the missed job, skip it or consolidate multiple missed executions.

## 31.16 Important FastAPI scheduling mistake

Suppose you start APScheduler inside every FastAPI worker.

```text
FastAPI Worker 1 → Scheduler

FastAPI Worker 2 → Scheduler

FastAPI Worker 3 → Scheduler

FastAPI Worker 4 → Scheduler
```

The same scheduled operation could be submitted four times.

For production, a safer starting architecture is:

```text
Dedicated Scheduler
        ↓
     Task Queue
        ↓
Multiple Application Workers
```

Even with a dedicated scheduler, downstream jobs should remain idempotent.

---

# Part E: FastAPI BackgroundTasks and asyncio Tasks

## 31.17 What is FastAPI BackgroundTasks?

FastAPI provides a mechanism to execute functions after the response has been sent.

```python
from fastapi import FastAPI, BackgroundTasks

app = FastAPI()


def write_audit_log(message):

    with open("audit.log", "a") as file:

        file.write(message + "\n")


@app.post("/submit")
async def submit(
    background_tasks: BackgroundTasks
):

    background_tasks.add_task(

        write_audit_log,

        "Request submitted"
    )

    return {
        "status": "accepted"
    }
```

Suitable use cases include lightweight, best-effort post-response operations.

## 31.18 Limitations of BackgroundTasks

`BackgroundTasks` executes within the application process. It does not automatically provide a durable task queue, persistent job recovery, distributed scheduling or retry management.

If the process crashes before the task completes, the operation may be lost.

### BackgroundTasks vs Celery

| BackgroundTasks | Celery |
|---|---|
| Runs within the API process | Executes through separate workers |
| Simple implementation | Requires broker and worker infrastructure |
| No built-in durable job recovery | Supports durable configurations |
| Suitable for lightweight operations | Suitable for substantial distributed workloads |
| Limited execution coordination | Supports task retries and workflow primitives |

For a 1,000-page PDF requiring OCR and LLM extraction, a durable worker system is generally a better choice.

## 31.19 What is `asyncio.create_task()`?

It schedules a coroutine to execute concurrently within the event loop.

```python
import asyncio


async def process():

    await asyncio.sleep(2)

    print("Processing completed")


async def main():

    task = asyncio.create_task(
        process()
    )

    print("Task created")

    await task


asyncio.run(main())
```

Output:

```text
Task created
Processing completed
```

### Important limitation

`asyncio.create_task()` does not automatically persist work.

A process restart, worker shutdown or deployment can interrupt the task.

Additionally, applications should retain references to independently running tasks and handle their exceptions and cleanup.

## 31.20 Choosing an execution mechanism

| Requirement | Suitable starting point |
|---|---|
| Concurrent LLM requests | asyncio |
| Lightweight post-response logging | BackgroundTasks |
| Daily Python script | Cron |
| Periodic Python function | APScheduler |
| Long-running document processing | Celery or SQS workers |
| Millions of independent processing jobs | Durable distributed queues |
| Complex scheduled ETL dependencies | Airflow |
| Managed AWS workflow | Step Functions |

---

# Part F: Celery

## 31.21 What is Celery?

Celery is a Python distributed task-processing framework.

It allows an application to submit tasks that are executed by separate worker processes.

```text
Django / FastAPI
        ↓
    Celery Task
        ↓
    Message Broker
        ↓
    Celery Worker
        ↓
    Task Execution
        ↓
    Result Backend / Database
```

Celery is useful for OCR, report generation, notification delivery, scheduled processing and computational workloads.

## 31.22 Celery components

| Component | Responsibility |
|---|---|
| Celery application | Task definitions and configuration |
| Broker | Delivers task messages |
| Worker | Executes task functions |
| Result backend | Stores configured task results and states |
| Celery Beat | Submits periodic tasks |
| Flower | Celery monitoring interface |

RabbitMQ and Redis are commonly used as Celery brokers. Redis can also serve as a result backend.

## 31.23 Basic Celery implementation

Installation:

```bash
pip install "celery[redis]"
```

Create `tasks.py`:

```python
from celery import Celery

app = Celery(

    "document_processing",

    broker="redis://localhost:6379/0",

    backend="redis://localhost:6379/1"
)


@app.task
def calculate_profit(revenue, expenses):

    return revenue - expenses
```

Start a worker:

```bash
celery -A tasks worker --loglevel=INFO
```

Submit the task from another Python process:

```python
from tasks import calculate_profit

result = calculate_profit.delay(
    100000,
    70000
)

print(result.id)
```

The task is submitted to the broker.

A worker executes the function and can store its result in the configured backend.

## 31.24 `.delay()` vs `.apply_async()`

```python
calculate_profit.delay(
    100000,
    70000
)
```

`.delay()` is a convenience method for submitting a task.

`.apply_async()` provides additional execution options.

```python
calculate_profit.apply_async(

    args=[100000, 70000],

    countdown=60,

    queue="reports"
)
```

This requests execution no earlier than the specified delay through the selected queue.

| `.delay()` | `.apply_async()` |
|---|---|
| Simpler syntax | More execution control |
| Pass task arguments | Configure task arguments and execution options |
| Ordinary task submission | Routing, scheduling and other options |

Execution timing is not necessarily exact because worker availability and queue conditions can introduce delays.

## 31.25 Celery task states

| State | Meaning |
|---|---|
| PENDING | State is unknown or task has not yet reported execution |
| STARTED | Execution started, when tracking is enabled |
| SUCCESS | Task completed successfully |
| FAILURE | Task failed |
| RETRY | Task is scheduled for retry |
| REVOKED | Task was revoked |

A particularly important distinction is that `PENDING` does not prove a task is currently waiting in the broker. It can also mean the result backend has no state for that task ID.

For business-critical workflows, maintain your own persistent job table.

## 31.26 Celery retries

```python
@app.task(

    bind=True,

    autoretry_for=(ConnectionError,),

    retry_backoff=True,

    retry_jitter=True,

    retry_kwargs={
        "max_retries": 3
    }
)
def process_document(self, document_id):

    return extract_document(document_id)
```

`extract_document()` represents the actual document-processing implementation.

This example automatically retries the specified exception type.

In production, define retryable exceptions carefully.

| Failure | Retry? |
|---|---|
| Temporary network error | Usually yes |
| Temporary provider outage | Usually yes |
| LLM rate limit | According to provider instructions |
| Invalid PDF format | Usually no |
| Missing permissions | No, until resolved |
| Invalid task payload | No |
| Temporary database connection failure | Usually yes |

## 31.27 Celery worker concurrency

```bash
celery -A tasks worker --loglevel=INFO --concurrency=4
```

This configures four execution slots under the selected worker-pool implementation.

Common pool approaches include:

| Pool | Typical use |
|---|---|
| Prefork | Process-based execution, commonly used for CPU-intensive tasks |
| Threads | Suitable blocking I/O workloads |
| Gevent/Eventlet | Cooperative I/O workloads with compatible libraries |
| Solo | Sequential execution and debugging |

For OCR and PDF processing, process-based workers may be appropriate.

For external LLM requests, dedicated asynchronous workers or another suitable I/O-oriented architecture can provide efficient concurrency.

Do not assume that declaring a Celery task as `async def` automatically makes ordinary Celery workers await it correctly.

---

# Part G: Celery Beat and Workflow Primitives

## 31.28 What is Celery Beat?

Celery Beat is a scheduler that periodically submits Celery tasks.

It does not itself execute the actual task workload.

```text
Celery Beat
     ↓
Submit Scheduled Task
     ↓
Redis / RabbitMQ
     ↓
Celery Worker
     ↓
Execute Function
```

### Example configuration

```python
from celery.schedules import crontab

app.conf.timezone = "Asia/Kolkata"

app.conf.beat_schedule = {

    "daily-judicial-sync": {

        "task": "tasks.sync_judgments",

        "schedule": crontab(
            hour=2,
            minute=0
        )
    },

    "monthly-mis-report": {

        "task": "tasks.generate_mis_report",

        "schedule": crontab(
            day_of_month=1,
            hour=8,
            minute=0
        )
    }
}
```

Start Beat:

```bash
celery -A tasks beat --loglevel=INFO
```

Start workers separately:

```bash
celery -A tasks worker --loglevel=INFO
```

Normally, only one active scheduler should manage a given periodic schedule unless an appropriate coordinated scheduling solution is used.

## 31.29 What is a Celery chain?

A chain executes tasks sequentially, passing a task's result to the next compatible task.

```text
Extract PDF
     ↓
Clean Text
     ↓
Analyze Text
     ↓
Save Result
```

```python
from celery import chain

workflow = chain(

    extract_pdf.s("DOC101"),

    clean_text.s(),

    analyze_text.s(),

    save_result.s()
)

workflow.apply_async()
```

The `.s()` syntax creates a task signature.

For large document results, pass storage references rather than returning enormous intermediate payloads between tasks.

## 31.30 What is a Celery group?

A group submits multiple tasks that can execute independently.

```python
from celery import group

job = group(

    analyze_document.s("DOC101"),

    analyze_document.s("DOC102"),

    analyze_document.s("DOC103")
)

job.apply_async()
```

```text
            Document Group
                   ↓
      ┌────────────┼────────────┐
      ↓            ↓            ↓
    DOC101       DOC102       DOC103
```

Actual simultaneous execution depends on available workers and configured concurrency.

This is similar to your Interact `each` mode, where individual documents can be analyzed separately.

## 31.31 What is a Celery chord?

A chord executes a group of tasks and then invokes a callback after the group completes successfully under normal chord execution.

```python
from celery import chord

workflow = chord(

    [
        analyze_document.s("DOC101"),

        analyze_document.s("DOC102"),

        analyze_document.s("DOC103")
    ]

)(combine_results.s())
```

```text
Analyze DOC101 ───┐
Analyze DOC102 ───┼── Combine Results
Analyze DOC103 ───┘
```

Chords require compatible result-backend support.

### Chain vs group vs chord

| Primitive | Execution behaviour | AI application |
|---|---|---|
| Chain | Sequential dependencies | OCR → extraction → validation |
| Group | Independent tasks | Analyze ten documents |
| Chord | Parallelizable tasks followed by aggregation | Analyze document chunks, then summarize |
| Signature | Reusable task invocation description | Define configurable workflows |

Celery also provides immutable signatures using `.si()` when a task should not receive the preceding task's result.

---

# Part H: Message Brokers — Redis, RabbitMQ, SQS and Kafka

## 31.32 What is a message broker?

A message broker enables communication between independent application components.

Suppose your Django application needs to trigger a document-processing operation in another service.

Instead of waiting for that service:

```text
Django
   ↓
Publish Processing Message
   ↓
Message Infrastructure
   ↓
Document Worker
   ↓
Process Document
```

The producer and consumer do not necessarily need to execute at the same time.

This is called **decoupling**.

## 31.33 Redis

Redis is an in-memory data platform supporting several data structures and communication mechanisms.

| Redis capability | Application |
|---|---|
| Strings | Cache values |
| Hashes | Store temporary structured state |
| Lists | Queue-like operations |
| Sets | Track unique identifiers |
| Sorted sets | Priority and time-based ordering |
| Pub/Sub | Live message broadcasting |
| Streams | Retained event processing |
| Expiration | Automatic temporary-key cleanup |

Your existing Redis infrastructure can support session events, caching, distributed coordination and selected task-processing workflows.

However, reliability depends on Redis persistence, replication, retention and application acknowledgement design.

## 31.34 RabbitMQ

RabbitMQ is a message broker commonly used for task distribution and message routing.

### Important RabbitMQ concepts

```text
Producer
    ↓
Exchange
    ↓ Routing Rules
Queue
    ↓
Consumer
```

| Component | Purpose |
|---|---|
| Exchange | Receives and routes messages |
| Queue | Stores messages for consumers |
| Binding | Defines a routing relationship |
| Routing key | Helps determine message destination |
| Acknowledgement | Confirms message handling |
| Publisher confirm | Confirms broker acceptance according to configuration |
| Prefetch | Limits outstanding unacknowledged deliveries |

### Exchange types

| Exchange | Behaviour |
|---|---|
| Direct | Route according to matching routing keys |
| Fanout | Broadcast to bound queues |
| Topic | Route according to routing-key patterns |
| Headers | Route using message headers |

For a system with different document-processing requirements:

```text
                   Exchange
                       │
       ┌───────────────┼───────────────┐
       ↓               ↓               ↓
   OCR Queue       LLM Queue       Email Queue
       ↓               ↓               ↓
   OCR Workers     AI Workers      Email Workers
```

## 31.35 AWS SQS

SQS stands for **Simple Queue Service**.

It is an AWS-managed message-queuing service.

```text
Scraper
    ↓
AWS SQS
    ↓
ECS Worker
    ↓
Process Document
    ↓
Store Result
    ↓
Delete Message
```

### Standard vs FIFO queues

| Standard queue | FIFO queue |
|---|---|
| At-least-once delivery | FIFO ordering and deduplication capabilities within their defined scope |
| Best-effort ordering | Ordering within message groups |
| Suitable for independent jobs | Suitable for order-sensitive workflows |
| Duplicate delivery possible | Consumers must still account for processing retries |

For independent judicial document analysis, a Standard queue may be sufficient.

For ordered state changes involving a particular contract or account, FIFO message groups could be evaluated.

FIFO queues do not eliminate the need for idempotent database updates.

## 31.36 What is Kafka?

Apache Kafka is a distributed event-streaming platform.

Unlike a traditional task queue that removes acknowledged work, Kafka retains events according to configured retention policies, allowing consumers to maintain their own reading positions.

```text
Producers
    ↓
Kafka Topic
    │
    ├── Partition 0
    ├── Partition 1
    └── Partition 2
          ↓
     Consumer Groups
```

### Important Kafka concepts

| Concept | Meaning |
|---|---|
| Topic | Named event collection |
| Partition | Ordered subdivision of a topic |
| Offset | Position within a partition |
| Producer | Publishes events |
| Consumer | Reads events |
| Consumer group | Coordinates consumption among members |
| Broker | Kafka server component |
| Retention | Controls how long events remain available |
| Consumer lag | Difference between available and consumed positions |

Kafka ordering is primarily guaranteed within individual partitions, not across the entire topic.

### Example: LLM usage analytics

```text
Ask / Interact / Draft
          ↓
Publish Usage Events
          ↓
       Kafka
          │
     ┌────┴──────────┐
     ↓               ↓
Billing Consumer   Analytics Consumer
     ↓               ↓
Usage Ledger       MIS Dashboard
```

Different consumer groups can independently process the same event stream.

## 31.37 Redis vs RabbitMQ vs SQS vs Kafka

| Feature | Redis Streams | RabbitMQ | AWS SQS | Kafka |
|---|---|---|---|---|
| Main purpose | Retained event processing | Message delivery and routing | Managed message queuing | Distributed event streaming |
| Infrastructure | Redis deployment | RabbitMQ deployment | AWS managed | Kafka deployment or managed service |
| Replay | Supported with retained entries | Not generally its ordinary queue model | Not generally its ordinary queue model | Core capability within retention |
| Consumer groups | Yes | Competing consumers | Competing consumers | Yes |
| Typical use | AI events and application workflows | Distributed tasks | AWS worker pipelines | High-volume event infrastructure |
| Operational complexity | Depends on deployment | Moderate | Lower broker-management burden | Can be substantial |

### Which should you choose for your projects?

| Project | Suitable starting point |
|---|---|
| Live LLM response events | Redis Streams |
| Django email and report jobs | Celery with Redis or RabbitMQ |
| Large-scale AWS judicial processing | SQS and ECS |
| Enterprise-wide event analytics | Kafka where justified |
| Small scheduled scraper | Cron plus persistent job state |

These are architectural recommendations, not universal rules.

---

# Part I: Redis Streams — Particularly Important for Your Interview

## 31.38 What is Redis Pub/Sub?

Pub/Sub stands for Publish/Subscribe.

```text
Publisher
    ↓
Redis Channel
    │
    ├── Subscriber A
    └── Subscriber B
```

Messages are broadcast to currently connected subscribers.

If a subscriber is disconnected when a message is published, ordinary Redis Pub/Sub does not retain that message for later replay.

## 31.39 What is Redis Streams?

Redis Streams provides a log-like data structure containing entries with identifiers and field-value pairs.

```text
Stream: interact:SESSION101

ID 1 → Session started

ID 2 → Text delta

ID 3 → Text delta

ID 4 → Citation

ID 5 → Usage information

ID 6 → Completed
```

Clients can read retained entries using stream IDs.

This is useful for restoring interrupted LLM responses after a browser refresh.

## 31.40 Redis Pub/Sub vs Redis Streams

| Redis Pub/Sub | Redis Streams |
|---|---|
| Live broadcasting | Retained event log |
| Disconnected subscribers miss messages | Retained messages can be replayed |
| No ordinary acknowledgement mechanism | Supports consumer-group acknowledgements |
| Simple notifications | Stateful event processing |
| Suitable for transient events | Suitable for replayable application events |

## 31.41 Important Redis Streams commands

| Command | Purpose |
|---|---|
| `XADD` | Append an entry |
| `XREAD` | Read stream entries |
| `XGROUP CREATE` | Create a consumer group |
| `XREADGROUP` | Read entries through a consumer group |
| `XACK` | Acknowledge processed entries |
| `XPENDING` | Inspect pending entries |
| `XCLAIM` | Transfer ownership of pending entries |
| `XAUTOCLAIM` | Claim eligible idle pending entries |
| `XRANGE` | Read entries within an ID range |
| `XTRIM` | Limit stream retention |
| `XLEN` | Count current stream entries |

## 31.42 Publish LLM streaming events

```python
import json

from redis.asyncio import Redis

redis = Redis(
    host="localhost",
    port=6379,
    decode_responses=True
)


async def publish_event(session_id, event):

    return await redis.xadd(

        f"interact:{session_id}",

        {
            "payload": json.dumps(event)
        }
    )
```

Usage:

```python
await publish_event(

    "SESSION101",

    {
        "type": "text_delta",
        "text": "The agreement expires..."
    }
)
```

A subsequent event:

```python
await publish_event(

    "SESSION101",

    {
        "type": "completed",
        "input_tokens": 15000,
        "output_tokens": 2000
    }
)
```

The Redis client should be appropriately managed and closed during the application's lifecycle.

## 31.43 Read Redis events and stream them through SSE

```python
async def read_session_events(
    session_id,
    last_id="0-0"
):

    stream = f"interact:{session_id}"

    while True:

        batches = await redis.xread(

            {stream: last_id},

            count=100,

            block=5000
        )

        if not batches:

            yield ": heartbeat\n\n"

            continue

        for _, messages in batches:

            for message_id, fields in messages:

                last_id = message_id

                payload = fields["payload"]

                yield (
                    f"id: {message_id}\n"
                    f"data: {payload}\n\n"
                )

                event = json.loads(payload)

                if event["type"] in {
                    "completed",
                    "failed",
                    "cancelled"
                }:

                    return
```

A FastAPI endpoint can return this generator through `StreamingResponse`.

### Advantages

The frontend can reconnect using its last received stream ID, retrieve remaining events and reconstruct the response.

For production, add session authorization, cancellation handling, event retention, persistent final responses and recovery when the requested event history has already been trimmed.

## 31.44 Consumer groups vs independent readers

This distinction is extremely important.

### Consumer groups

```text
Task Stream
     ↓
Consumer Group
     │
     ├── Worker A gets Job 1
     ├── Worker B gets Job 2
     └── Worker C gets Job 3
```

Workers cooperate to distribute tasks.

### Independent readers

```text
Session Event Stream
       │
       ├── Browser A reads all events
       └── Browser B reads all events
```

Both browsers can receive the entire event history.

For your Interact streaming responses, using one shared consumer group for all browser connections could incorrectly distribute events rather than allowing every authorized client to read the complete stream.

Use consumer groups for work distribution and independent stream readers when each subscriber requires the full retained event history.

## 31.45 What is the Pending Entries List?

When a message is delivered through a consumer group, it can remain pending until acknowledged.

```text
Message Delivered
       ↓
Worker Processes Message
       ↓
XACK
       ↓
Pending Entry Removed
```

If a worker crashes before acknowledgement, the entry remains pending.

Another consumer may reclaim it using appropriate claim operations.

**`XACK` does not delete the original stream entry.** It acknowledges that entry for the consumer group.

Stream retention must be managed separately.

---

# Part J: Delivery Guarantees and Idempotency

## 31.46 What is at-most-once delivery?

A message is delivered zero or one time.

```text
Message Received
       ↓
Message Removed
       ↓
Worker Crashes Before Processing
       ↓
Work Lost
```

It avoids duplicate delivery but can lose work.

This may be acceptable for some noncritical telemetry events.

## 31.47 What is at-least-once delivery?

Messages may be delivered multiple times until successful handling is acknowledged according to the system's delivery semantics.

```text
Worker Receives Job
        ↓
Worker Processes Job
        ↓
Worker Crashes Before ACK
        ↓
Message Delivered Again
```

The operation may execute more than once.

Therefore, consumers should tolerate duplicate delivery.

## 31.48 What is exactly-once processing?

Exactly-once terminology requires care.

Some systems provide exactly-once guarantees within specific transactional boundaries. However, guaranteeing that an arbitrary external LLM request, database write and notification all happen exactly once across independent systems is significantly more difficult.

A common production objective is:

**At-least-once delivery with idempotent processing, producing effectively-once business results.**

| Delivery model | Can lose messages? | Can duplicate delivery? |
|---|---|---|
| At-most-once | Yes | Normally no |
| At-least-once | Not under its stated reliability assumptions | Yes |
| Exactly-once | Depends on guarantee scope | Not within the guaranteed scope |

## 31.49 Why idempotency is important for LLM jobs

Suppose a worker executes a document extraction request.

```text
Claude Request Completed
          ↓
Result Stored in PostgreSQL
          ↓
Worker Crashes Before Acknowledgement
          ↓
Task Delivered Again
```

A naive worker calls Claude again, increasing cost.

A better worker checks the persistent processing identity.

```python
def process_job(job_id, repository):

    job = repository.get(job_id)

    if job.status == "completed":

        return job.result_reference

    result = analyze_document(job.document_id)

    repository.save_result(

        job_id=job_id,

        result=result
    )

    return result
```

This demonstrates completed-job reuse.

However, the check alone is not sufficient when two workers execute concurrently. You also need atomic job claiming or equivalent coordination.

## 31.50 Atomic job claiming

```sql
UPDATE processing_jobs

SET
    status = 'running',
    worker_id = :worker_id,
    started_at = CURRENT_TIMESTAMP

WHERE id = :job_id
AND status IN ('queued', 'retry_pending')

RETURNING id;
```

If no row is returned, the worker did not acquire the job.

This helps prevent two workers from simultaneously claiming the same logical task.

A complete solution also requires lease expiration or recovery for jobs whose workers crash after claiming them.

## 31.51 The unavoidable external API failure window

Consider:

```text
LLM Successfully Generates Result
             ↓
Worker Crashes Before Saving Result
             ↓
No Result Available in Database
```

A retry may require another provider call.

Even with database idempotency, you cannot always prevent duplicate external inference costs.

Possible mitigations include provider-supported idempotency, persistent provider batch IDs, reconciliation and durable intermediate-result storage.

This is a strong advanced interview point because it demonstrates the limitations of distributed transactions.

---

# Part K: Acknowledgements, Visibility Timeout and DLQ

## 31.52 What is an acknowledgement?

An acknowledgement tells the messaging system that a delivery has been handled according to the application protocol.

For important tasks, the normal sequence is:

```text
Receive Message
       ↓
Validate Job
       ↓
Execute Processing
       ↓
Persist Result Successfully
       ↓
Acknowledge Message
```

Acknowledging before durable persistence can result in lost work when the worker crashes.

Acknowledging afterward improves recovery but creates the possibility of duplicate delivery.

## 31.53 What is SQS visibility timeout?

When a worker receives an SQS message, the message becomes temporarily invisible to other consumers.

Suppose the visibility timeout is 60 seconds.

```text
Worker receives message at 10:00:00

Message temporarily hidden

Visibility timeout expires at 10:01:00
```

If processing has not completed, another worker may receive the message.

For a large OCR job requiring several minutes, an appropriate visibility timeout or periodic visibility extension is needed.

Visibility timeout is not a permanent exclusive lock.

## 31.54 What is a Dead Letter Queue?

A Dead Letter Queue, or DLQ, stores messages that cannot be processed successfully within the configured delivery or retry policy.

```text
Main Queue
     ↓
Worker
     ↓
Processing Failed
     ↓
Retry
     ↓
Failure Threshold Reached
     ↓
Dead Letter Queue
```

Example DLQ message:

```json
{
  "job_id": "JOB101",
  "document_id": "DOC501",
  "stage": "ocr",
  "error_code": "PDF_PARSING_FAILED",
  "attempts": 3
}
```

A DLQ allows failed tasks to be investigated without indefinitely consuming normal worker capacity.

Celery task failures and DLQ routing are not automatically identical. Explicit dead-letter or failed-job handling must be configured for the selected broker and execution architecture.

## 31.55 What is redrive?

Redrive means moving eligible failed messages back into the processing workflow after the underlying issue has been addressed.

```text
DLQ
 ↓
Investigate Failure
 ↓
Fix Parser / Configuration
 ↓
Redrive Eligible Messages
 ↓
Main Queue
```

This is particularly useful when an improved PDF parser or JSON extraction schema resolves previously failed judicial documents.

---

# Part L: Distributed Locks, Leases and Heartbeats

## 31.56 What is a distributed lock?

A distributed lock coordinates access to a shared resource across multiple processes or machines.

Suppose three application instances run the same scheduled report.

```text
Instance A → Generate November Report

Instance B → Generate November Report

Instance C → Generate November Report
```

Without coordination, the same report might be generated and emailed three times.

A distributed lock can help ensure that only one cooperating execution holds the applicable lock at a time.

## 31.57 Redis-based lock acquisition

```python
from uuid import uuid4

owner_token = str(uuid4())

acquired = await redis.set(

    "lock:monthly-report:2026-11",

    owner_token,

    nx=True,

    ex=300
)
```

| Option | Meaning |
|---|---|
| `NX` | Set the key only if it does not exist |
| `EX` | Set expiration in seconds |
| Owner token | Identifies the current lock owner |

If `acquired` is false, the lock was not obtained.

### Why use expiration?

Suppose a process acquires a lock and immediately crashes.

Without expiration or another recovery mechanism, the lock could remain indefinitely.

## 31.58 Safe lock release

This is unsafe:

```python
await redis.delete(lock_key)
```

The original lock may have expired, and another worker may now own a new lock under the same key.

Instead, release the lock only if its current owner token matches the original token.

```python
RELEASE_LOCK_SCRIPT = """
if redis.call("GET", KEYS[1]) == ARGV[1] then
    return redis.call("DEL", KEYS[1])
else
    return 0
end
"""

await redis.eval(

    RELEASE_LOCK_SCRIPT,

    1,

    lock_key,

    owner_token
)
```

This performs the comparison and deletion atomically within the Redis script.

### Important limitation

A Redis lock with an expiration is not an absolute guarantee against simultaneous execution.

If a worker pauses longer than the lease duration, another worker may acquire the lock while the old worker is still processing.

For consequential operations, combine appropriate coordination with database constraints, conditional writes or fencing tokens.

## 31.59 What is a lease?

A lease provides temporary ownership of a job or resource.

```json
{
  "job_id": "JOB101",
  "worker_id": "WORKER03",
  "lease_expires_at": "2026-12-12T10:05:00Z"
}
```

The worker must renew the lease when necessary.

If the worker fails, the lease expires and another worker may recover the job.

## 31.60 What is a heartbeat?

A heartbeat is a periodic signal indicating that a worker or job is still active.

```text
Worker Starts Job
       ↓
Heartbeat at 10:00:00
       ↓
Heartbeat at 10:00:30
       ↓
Heartbeat at 10:01:00
       ↓
No Further Heartbeats
       ↓
Worker May Be Unhealthy
```

A job table could contain:

```sql
last_heartbeat_at TIMESTAMPTZ
```

A monitoring or recovery process can identify jobs with stale leases or heartbeats.

A missing heartbeat is evidence of possible failure, not definitive proof that the original worker has stopped.

## 31.61 What is a fencing token?

A fencing token is a monotonically increasing ownership version.

```text
Worker A acquires lease → Token 41

Worker A becomes unresponsive

Worker B acquires lease → Token 42

Worker A resumes and attempts to write
```

The destination can reject writes from token 41 because token 42 represents newer ownership.

This protects against stale workers attempting to overwrite results produced by their successors.

---

# Part M: Backpressure, Prefetching and Worker Scaling

## 31.62 What is backpressure?

Backpressure is a mechanism for preventing producers from overwhelming downstream processing capacity.

Suppose your judicial scraper discovers 100 documents per second.

Your OCR workers can process only 20 documents per second.

```text
Incoming Rate:   100 documents/sec

Processing Rate:  20 documents/sec

Queue Growth:     80 documents/sec
```

After one hour:

\[
80 \times 3600 = 288000
\]

The queue grows by 288,000 documents, assuming steady rates and no other changes.

Increasing the number of scraping workers would make this problem worse.

### Backpressure techniques

| Technique | Purpose |
|---|---|
| Bounded queues | Limit outstanding work |
| Producer throttling | Reduce incoming task rate |
| Consumer concurrency limits | Protect processing resources |
| Queue prefetch limits | Avoid reserving excessive work |
| Rate limiting | Respect external provider quotas |
| Autoscaling | Increase capacity where appropriate |
| Admission control | Reject or defer excessive workloads |
| Priority separation | Protect interactive workloads |

## 31.63 Bounded asyncio queue

```python
import asyncio

queue = asyncio.Queue(maxsize=100)


async def producer():

    for number in range(1000):

        await queue.put(number)


async def worker():

    while True:

        item = await queue.get()

        try:

            await process(item)

        finally:

            queue.task_done()
```

When the queue reaches its maximum capacity, `queue.put()` waits until space becomes available.

This creates backpressure.

The example demonstrates the producer-consumer mechanism. A complete application needs worker startup, exception handling and graceful shutdown.

An asyncio queue is in-memory and does not provide distributed durability.

## 31.64 What is prefetching?

Prefetching allows a worker to reserve or retrieve work before it is ready to execute every message.

Suppose a worker has four execution slots but reserves 100 long-running jobs.

Other workers may remain idle while the reserved jobs wait.

For uneven, long-running tasks, limiting prefetch can improve work distribution.

A commonly considered Celery configuration is:

```python
app.conf.worker_prefetch_multiplier = 1
```

This must be interpreted together with acknowledgement behaviour, worker concurrency and broker configuration.

It is not a universal guarantee that each worker holds exactly one task.

## 31.65 Horizontal vs vertical scaling

| Vertical scaling | Horizontal scaling |
|---|---|
| Increase resources on existing server | Add servers or worker instances |
| More CPU, RAM or GPU | More ECS tasks or worker processes |
| Simpler initial architecture | Greater distributed coordination |
| Limited by machine capacity | Can distribute independent workloads |

For your judicial ingestion architecture:

```text
Initial Deployment:

SQS → 2 ECS Workers


Increased Workload:

SQS → 10 ECS Workers
```

This is horizontal scaling.

## 31.66 Worker throughput calculation

Suppose each worker processes one document in an average of five seconds.

One worker's ideal capacity:

\[
1/5=0.2\text{ documents/sec}
\]

For 20 workers:

\[
20 \times 0.2=4\text{ documents/sec}
\]

For one million documents:

\[
1000000/4=250000\text{ seconds}
\]

Approximately **69.44 hours** under ideal assumptions.

Actual processing time depends on task variability, retries, network overhead, model quotas and shared infrastructure.

## 31.67 Little's Law

Little's Law connects average work in the system, average arrival rate and average time in the system.

\[
L=\lambda W
\]

Where:

| Symbol | Meaning |
|---|---|
| L | Average number of jobs in the system |
| λ | Average arrival rate |
| W | Average time spent in the system |

Suppose a stable pipeline receives an average of 10 jobs per second, and jobs spend an average of 20 seconds in the system.

\[
L=10\times20=200
\]

Approximately 200 jobs are present in the system on average.

This includes waiting and processing time, depending on how the system boundary is defined.

Little's Law is useful for understanding queueing behaviour and estimating resource requirements.

---

# Part N: LLM Rate Limits and Distributed Processing

## 31.68 Concurrency limits vs provider rate limits

Suppose your system launches 100 Claude requests concurrently.

Even if your infrastructure can support the requests, the model provider may enforce request and token quotas.

| Limit | Meaning |
|---|---|
| RPM | Requests per minute |
| TPM | Tokens per minute |
| Input TPM | Input-token throughput limit |
| Output TPM | Output-token throughput limit |
| Concurrency limit | Maximum simultaneous operations |
| Budget limit | Maximum permitted expenditure |

Exact quota definitions differ across providers and model configurations.

## 31.69 Token-aware task scheduling

Suppose a provider allows a hypothetical input-token throughput of 100,000 tokens per minute.

Each document requires an average of 20,000 input tokens.

\[
100000/20000=5
\]

The token budget permits approximately five such requests per minute, even if 50 workers are available.

Therefore, simply increasing worker concurrency may not increase processing throughput.

A suitable architecture is:

```text
Document Jobs
      ↓
Estimate Input Tokens
      ↓
Distributed Rate Limiter
      ↓
Check Available Request / Token Budget
      ↓
LLM Worker
      ↓
Record Actual Usage
```

These quota values are illustrative, not actual Anthropic or Bedrock limits.

## 31.70 Local vs distributed rate limiter

A local semaphore:

```python
semaphore = asyncio.Semaphore(5)
```

limits concurrency inside the relevant process.

If you deploy ten separate processes, each with its own semaphore:

\[
10\times5=50
\]

potential concurrent operations may be permitted across the deployment.

A provider-wide rate limit requires shared coordination.

Redis-backed token buckets, centralized admission services or other distributed quota mechanisms may be suitable.

---

# Part O: Task Prioritization and Workload Isolation

## 31.71 Why should AI workloads have different queues?

Consider your existing AI application.

| Workload | Expected behaviour |
|---|---|
| Interactive Ask request | Low user-facing latency |
| Interact streaming | Responsive generation |
| Large document batch | High throughput |
| Historical judicial analysis | Cost-efficient background execution |
| MIS generation | Complete before scheduled reporting deadline |
| Email notifications | Reliable delivery |

If all tasks share a single queue, a million historical document jobs could delay a user's interactive analysis.

## 31.72 Separate workload queues

```text
                    AI PLATFORM
                         │
        ┌────────────────┼────────────────┐
        ↓                ↓                ↓
 Interactive Queue    Batch Queue     OCR Queue
        ↓                ↓                ↓
 Dedicated Workers   Batch Workers    CPU Workers
```

Celery task routing example:

```python
app.conf.task_routes = {

    "tasks.analyze_interactive": {
        "queue": "interactive"
    },

    "tasks.analyze_batch": {
        "queue": "batch"
    },

    "tasks.run_ocr": {
        "queue": "ocr"
    }
}
```

Start dedicated workers:

```bash
celery -A tasks worker -Q interactive --concurrency=8
```

```bash
celery -A tasks worker -Q batch --concurrency=4
```

```bash
celery -A tasks worker -Q ocr --concurrency=4
```

These are illustrative configurations. Actual concurrency should be benchmarked against CPU, RAM, database capacity and provider quotas.

## 31.73 What is starvation?

Starvation occurs when certain tasks continuously wait because other tasks receive preferential execution.

For example, if interactive tasks always have absolute priority, historical batch jobs might never execute during heavy demand.

Possible solutions include reserved worker capacity, weighted scheduling, separate quotas and age-based priority adjustments.

---

# Part P: Job Cancellation

This section is particularly relevant to your Interact session cancellation functionality.

## 31.74 What does cancelling a job actually mean?

A user clicking Stop does not automatically guarantee that every underlying operation has stopped.

Different components may still be active.

```text
Frontend
   ↓
Backend Streaming Generator
   ↓
LLM Provider Request
   ↓
Background Worker
   ↓
Database Persistence
```

Cancellation must be coordinated across the applicable stages.

## 31.75 Cancellation states

| State | Meaning |
|---|---|
| `queued` | Job is waiting for execution |
| `running` | Processing is active |
| `cancel_requested` | User has requested cancellation |
| `cancelled` | Execution has stopped according to the job policy |
| `completed` | Job completed |
| `failed` | Job failed |

Separating `cancel_requested` from `cancelled` prevents the UI from claiming that processing stopped before the worker has actually handled the request.

## 31.76 Cooperative cancellation using asyncio

```python
import asyncio


async def process_documents(
    documents,
    cancel_event
):

    for document in documents:

        if cancel_event.is_set():

            return "cancelled"

        await analyze_document(document)

    return "completed"
```

A cancellation event is checked between operations.

```python
cancel_event = asyncio.Event()

cancel_event.set()
```

This is cooperative cancellation.

If `analyze_document()` is currently waiting for a provider response, the check does not necessarily interrupt that operation immediately.

## 31.77 Cancelling an asyncio task

```python
task.cancel()
```

The task receives a cancellation request, normally expressed through `asyncio.CancelledError` when it reaches an appropriate execution point.

```python
async def process():

    try:

        await call_llm()

    except asyncio.CancelledError:

        await record_cancellation()

        raise

    finally:

        await release_resources()
```

Do not unintentionally suppress cancellation.

Also, cancelling a local request does not guarantee that a remote provider stops inference or stops charging for work already performed.

## 31.78 Problem with in-memory cancellation registries

Your existing implementation uses a structure conceptually similar to:

```python
RUNNING_INTERACT_TASKS = {}
```

```python
RUNNING_INTERACT_TASKS[session_id] = cancel_event
```

This can work within a single application process.

However:

```text
Worker A
    └── Running Session 101

Worker B
    └── Receives Stop Request
```

Worker B cannot directly access Worker A's ordinary Python dictionary.

The cancellation request may therefore fail to reach the active task.

### Distributed cancellation architecture

```text
User Clicks Stop
       ↓
Cancellation API
       ↓
Validate Session Ownership
       ↓
Persist cancel_requested State
       ↓
Publish Cancellation Event
       ↓
Active Worker Receives / Checks Request
       ↓
Stop Local Execution
       ↓
Request Provider Cancellation if Supported
       ↓
Persist Final Status
       ↓
Notify Frontend
```

Redis can provide a fast cancellation signal, while PostgreSQL retains authoritative cancellation state.

The worker should also check the durable state periodically so that a missed notification does not permanently prevent cancellation.

## 31.79 Celery revoke vs termination

Celery supports revoking tasks through its control mechanisms.

Conceptually:

```python
app.control.revoke(task_id)
```

Revoking a queued task can prevent its normal execution when the worker observes the revocation.

Forcefully terminating an already executing worker operation is different and can interrupt unrelated cleanup or leave partial effects.

For ordinary user-driven cancellation, prefer cooperative cancellation and persistent state management.

## 31.80 What happens if completion and cancellation occur simultaneously?

```text
Worker finishes processing
          │
          ├── User clicks Cancel
          │
          └── Worker tries to mark Completed
```

This is a race condition.

Define an explicit state-transition policy.

For example:

```sql
UPDATE processing_jobs

SET
    status = 'completed',
    completed_at = CURRENT_TIMESTAMP

WHERE id = :job_id
AND status = 'running'
AND cancel_requested = FALSE;
```

If no row is updated, the worker must inspect the current job state and apply the appropriate completion or cancellation policy.

Avoid deleting the only job record when cancellation occurs if you need auditability, usage reconciliation or protection against stale workers.

---

# Part Q: Durable Job Processing Using PostgreSQL

## 31.81 Design a processing job table

A production AI processing system should maintain explicit execution state.

```sql
CREATE TABLE processing_jobs (

    id UUID PRIMARY KEY,

    organization_id UUID NOT NULL,

    document_id UUID NOT NULL,

    task_type TEXT NOT NULL,

    status TEXT NOT NULL,

    priority INTEGER DEFAULT 0,

    attempt_count INTEGER NOT NULL DEFAULT 0,

    max_attempts INTEGER NOT NULL DEFAULT 3,

    worker_id TEXT,

    lease_expires_at TIMESTAMPTZ,

    last_heartbeat_at TIMESTAMPTZ,

    cancel_requested BOOLEAN DEFAULT FALSE,

    progress NUMERIC(5, 2) DEFAULT 0,

    result_reference TEXT,

    error_message TEXT,

    created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,

    started_at TIMESTAMPTZ,

    completed_at TIMESTAMPTZ

);
```

### Why maintain these fields?

| Field | Purpose |
|---|---|
| `status` | Current execution state |
| `priority` | Scheduling preference |
| `attempt_count` | Track execution attempts |
| `worker_id` | Identify active worker |
| `lease_expires_at` | Recover abandoned jobs |
| `last_heartbeat_at` | Monitor processing activity |
| `cancel_requested` | Support cooperative cancellation |
| `progress` | Update frontend progress |
| `result_reference` | Locate persisted output |
| `error_message` | Investigate failures |

## 31.82 Can PostgreSQL act as a task queue?

Yes. PostgreSQL can support database-backed task queues for suitable workloads.

An important technique is:

```sql
SELECT FOR UPDATE SKIP LOCKED
```

Suppose three workers attempt to retrieve available jobs.

```text
Worker A locks Job 101

Worker B skips Job 101 and locks Job 102

Worker C skips both and locks Job 103
```

This allows workers to claim different jobs without waiting for every previously locked row.

## 31.83 Atomic job retrieval

```sql
WITH selected_job AS (

    SELECT id

    FROM processing_jobs

    WHERE status = 'queued'

    ORDER BY
        priority DESC,
        created_at ASC,
        id ASC

    FOR UPDATE SKIP LOCKED

    LIMIT 1

)

UPDATE processing_jobs AS job

SET

    status = 'running',

    worker_id = :worker_id,

    started_at = CURRENT_TIMESTAMP,

    last_heartbeat_at = CURRENT_TIMESTAMP,

    attempt_count = attempt_count + 1,

    lease_expires_at =
        CURRENT_TIMESTAMP + INTERVAL '5 minutes'

FROM selected_job

WHERE job.id = selected_job.id

RETURNING job.*;
```

The worker claims a job inside a short database transaction.

After committing the claim, it can execute the long-running document-processing operation outside that transaction.

### Why not hold the transaction open during OCR or LLM execution?

Because it can retain database connections, locks and transaction snapshots for unnecessarily long periods.

## 31.84 PostgreSQL queue vs external message broker

| PostgreSQL queue | External message broker |
|---|---|
| Fewer infrastructure components | Dedicated message-processing infrastructure |
| Can coordinate job creation and business data transactionally | Requires coordination with database writes |
| Easy querying of job state | Specialized delivery mechanisms |
| Polling can create database load | Often more suitable for high-throughput messaging |
| Useful for moderate workloads | Useful for large distributed systems |

PostgreSQL-based queues are not inherently inferior. The appropriate choice depends on throughput, latency, operational complexity and reliability requirements.

## 31.85 Recover abandoned jobs

A recovery process might identify jobs whose leases have expired.

```sql
SELECT id

FROM processing_jobs

WHERE status = 'running'

AND lease_expires_at < CURRENT_TIMESTAMP;
```

Eligible jobs can be reclaimed or returned to a retryable state through atomic state transitions.

However, recovery must account for the possibility that an old worker resumes execution later.

Use ownership checks or fencing mechanisms to reject stale result writes.

---

# Part R: Transactional Outbox and Distributed Consistency

## 31.86 The dual-write problem

Suppose your API performs two independent operations:

```python
save_job_to_database()

publish_message_to_sqs()
```

Possible failure:

```text
Database Job Created Successfully
            ↓
SQS Publication Failed
            ↓
Job Exists But Is Never Processed
```

Reversing the order creates another problem:

```text
SQS Message Published
            ↓
Database Insert Failed
            ↓
Worker Receives Job Without Database Record
```

This is called the **dual-write problem**.

## 31.87 Transactional outbox pattern

```text
Database Transaction
         │
         ├── Create Processing Job
         ├── Create Outbox Event
         └── Commit
                  ↓
            Outbox Publisher
                  ↓
                 SQS
                  ↓
                Worker
```

Both the job record and outgoing event are persisted within the same database transaction.

A publisher independently retrieves unpublished events and submits them to the queue.

### Outbox table

```sql
CREATE TABLE outbox_events (

    event_id UUID PRIMARY KEY,

    event_type TEXT NOT NULL,

    payload JSONB NOT NULL,

    created_at TIMESTAMPTZ
        DEFAULT CURRENT_TIMESTAMP,

    published_at TIMESTAMPTZ

);
```

If queue publication fails, the event remains available for another publication attempt.

Because publication itself may be retried, downstream consumers must still be idempotent.

---

# Part S: Monitoring and Observability

## 31.88 What should you monitor in a distributed task system?

| Metric | Meaning |
|---|---|
| Queue depth | Number of waiting jobs |
| Queue age | Time the oldest jobs have been waiting |
| Arrival rate | Incoming jobs per second |
| Completion rate | Completed jobs per second |
| Worker utilization | Proportion of execution capacity in use |
| Active workers | Number of available workers |
| Retry rate | Frequency of retried tasks |
| Failure rate | Proportion of failed jobs |
| DLQ size | Messages requiring investigation |
| Job duration | Execution time |
| End-to-end latency | Time from submission to completion |
| P95/P99 latency | Slow-job performance |
| Cancellation rate | Frequency of cancelled operations |
| Token consumption | LLM usage |
| Cost per successful job | Processing efficiency |
| Data freshness | How current processed information is |

## 31.89 Queue waiting time vs processing time

Suppose:

| Event | Time |
|---|---|
| Job submitted | 10:00 AM |
| Worker starts | 10:05 AM |
| Processing completes | 10:07 AM |

Then:

| Metric | Value |
|---|---:|
| Queue waiting time | 5 minutes |
| Processing time | 2 minutes |
| End-to-end latency | 7 minutes |

This distinction helps identify whether performance problems are caused by insufficient worker capacity or slow individual operations.

## 31.90 What is distributed tracing?

Distributed tracing follows an operation across multiple application components.

```text
Frontend Request
       ↓
Django API
       ↓
FastAPI Service
       ↓
Redis / SQS
       ↓
Document Worker
       ↓
AWS Bedrock
       ↓
PostgreSQL
```

Each component can propagate appropriate trace context.

A processing log might contain:

```json
{
  "trace_id": "TRACE101",
  "job_id": "JOB501",
  "session_id": "SESSION201",
  "document_id": "DOC901",
  "stage": "llm_extraction",
  "worker_id": "WORKER03",
  "duration_ms": 5200,
  "status": "completed"
}
```

This helps investigate failures involving several independent services.

### Common monitoring technologies

| Tool | Purpose |
|---|---|
| Flower | Celery monitoring |
| Prometheus | Metrics collection |
| Grafana | Monitoring dashboards |
| OpenTelemetry | Instrumentation and telemetry |
| Jaeger | Distributed tracing |
| Sentry | Application error monitoring |
| CloudWatch | AWS logs, metrics and alarms |
| PostgreSQL job tables | Business execution history |

## 31.91 Example operational dashboard

Suppose your document-processing system reports:

| Metric | Value |
|---|---:|
| Jobs submitted | 10,000 |
| Completed | 8,500 |
| Failed | 300 |
| Running | 200 |
| Queued | 1,000 |
| Average processing time | 12 seconds |
| Total processing expenditure | ₹4,250 |

Completion percentage:

\[
8500/10000\times100=85\%
\]

Success rate among completed and failed jobs:

\[
8500/(8500+300)\times100=96.59\%
\]

Cost per successful job:

\[
4250/8500=₹0.50
\]

Notice that completion percentage and terminal-job success rate are different metrics.

A good MIS dashboard should define each denominator clearly.

---

# Part T: Practical Project — Distributed AI Document Processing Engine

## 31.92 Problem statement

Build a backend service capable of processing thousands of legal and business documents asynchronously.

The system should accept documents, execute OCR, extract structured information using LLMs, validate responses, store results, provide real-time progress and support cancellation and failure recovery.

### Technology stack

| Component | Technology |
|---|---|
| API | FastAPI |
| Application backend | Django |
| Database | PostgreSQL |
| Document storage | AWS S3 |
| Task queue | SQS or Celery broker |
| Workers | ECS or dedicated containers |
| Streaming events | Redis Streams |
| OCR | Tesseract / Textract |
| AI provider | Claude / AWS Bedrock |
| Validation | Pydantic |
| Scheduling | EventBridge / Celery Beat |
| Monitoring | CloudWatch / Grafana |

## 31.93 Complete system architecture

```text
                   NEXT.JS FRONTEND
                          ↓
                       DJANGO
                          ↓
                  FASTAPI AI SERVICE
                          ↓
              Validate User and Documents
                          ↓
                 Create Processing Job
                          │
                 PostgreSQL + Outbox
                          ↓
                       SQS Queue
                          │
         ┌────────────────┼────────────────┐
         ↓                ↓                ↓
      Worker 1         Worker 2         Worker 3
         │                │                │
         └────────────────┼────────────────┘
                          ↓
                    Read Document
                          ↓
                 Direct Text / OCR
                          ↓
                       Chunking
                          ↓
               Distributed Rate Limiter
                          ↓
                   Claude / Bedrock
                          ↓
               Structured JSON Validation
                          ↓
                   Persist Final Result
                          │
              ┌───────────┴───────────┐
              ↓                       ↓
         PostgreSQL              Redis Streams
              ↓                       ↓
        History APIs              SSE Endpoint
              │                       │
              └───────────┬───────────┘
                          ↓
                       FRONTEND
```

Failure handling:

```text
Processing Error
       ↓
Classify Error
       │
       ├── Temporary → Retry Queue
       │
       ├── Permanent → Failed / Quarantine
       │
       └── Retry Limit → DLQ
```

Cancellation:

```text
Stop Button
     ↓
Cancellation API
     ↓
Persist Cancel Request
     ↓
Worker Observes Cancellation
     ↓
Stop Processing and Clean Up
     ↓
Persist Final Status
```

## 31.94 API endpoint design

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/jobs` | Create processing job |
| GET | `/jobs/{id}` | Retrieve execution state |
| GET | `/jobs/{id}/events` | Stream progress |
| POST | `/jobs/{id}/cancel` | Request cancellation |
| POST | `/jobs/{id}/retry` | Retry an eligible failed job |
| GET | `/jobs/{id}/result` | Retrieve completed result |
| GET | `/jobs` | Retrieve authorized job history |

### Job submission response

```json
{
  "job_id": "JOB101",
  "status": "queued",
  "status_url": "/jobs/JOB101",
  "events_url": "/jobs/JOB101/events"
}
```

HTTP status:

```http
202 Accepted
```

## 31.95 Define a processing job model

```python
from enum import Enum
from uuid import UUID

from pydantic import BaseModel, Field


class JobStatus(str, Enum):

    QUEUED = "queued"

    RUNNING = "running"

    RETRY_PENDING = "retry_pending"

    CANCEL_REQUESTED = "cancel_requested"

    CANCELLED = "cancelled"

    COMPLETED = "completed"

    FAILED = "failed"


class DocumentProcessingRequest(BaseModel):

    document_id: UUID

    question: str = Field(
        min_length=1,
        max_length=10000
    )

    batch_processing: bool = False


class JobResponse(BaseModel):

    job_id: UUID

    status: JobStatus

    progress: float = Field(
        default=0,
        ge=0,
        le=100
    )
```

## 31.96 Implement a conceptual worker

```python
async def process_document_job(
    job_id,
    repository,
    storage,
    extractor,
    llm,
    events
):

    job = await repository.claim_job(job_id)

    if job is None:

        return

    try:

        await events.publish(
            job_id,
            {
                "stage": "extracting",
                "progress": 10
            }
        )

        document = await storage.get_document(
            job.document_id
        )

        extracted = await extractor.extract(document)

        await repository.check_cancellation(job_id)

        await events.publish(
            job_id,
            {
                "stage": "analyzing",
                "progress": 40
            }
        )

        result = await llm.analyze(
            extracted,
            job.question
        )

        await repository.check_cancellation(job_id)

        validated = validate_result(result)

        await repository.complete_job(

            job_id=job_id,

            ownership_token=job.ownership_token,

            result=validated
        )

        await events.publish(
            job_id,
            {
                "stage": "completed",
                "progress": 100
            }
        )

    except JobCancelled:

        await repository.mark_cancelled(
            job_id,
            job.ownership_token
        )

    except RetryableError as exc:

        await repository.schedule_retry(
            job_id,
            job.ownership_token,
            str(exc)
        )

    except Exception as exc:

        await repository.mark_failed(
            job_id,
            job.ownership_token,
            str(exc)
        )
```

This is a service-level architectural example. The repository, storage, extractor, LLM client, custom exceptions and event publisher require actual implementations.

A complete system should also manage lease renewal, provider deadlines, queue acknowledgements, reliable terminal-event publication and safe error classification.

---

# Part U: Applying Distributed Processing to Your Interact Application

## 31.97 Existing Interact execution modes

Your Interact implementation has two major answer styles and two document-analysis modes.

| Configuration | Behaviour |
|---|---|
| Narrative | Detailed natural-language analysis |
| Tabular | Structured question-answer matrix |
| Each | Analyze documents individually |
| Overall | Analyze documents collectively |

These modes can map to different distributed execution strategies.

## 31.98 Tabular Each mode

Suppose you have five rental agreements and eight questions.

\[
5\times8=40
\]

There are 40 logical document-question cells.

```text
Parent Session
      │
      ├── DOC1-Q1
      ├── DOC1-Q2
      ├── DOC1-Q3
      ├── ...
      └── DOC5-Q8
```

Each logical cell can have a stable identifier, similar to your existing row-key convention.

```text
1-1
1-2
1-3
...
5-8
```

A worker can process multiple cells per request where batching is appropriate.

You do not necessarily need 40 separate LLM calls.

### Advantages

Independent cell identity supports selective retries, progress calculation, deduplication of results and reconstruction of the final table.

## 31.99 Narrative batch mode

For large documents:

```text
Parent Session
       ↓
Read Extracted Documents
       ↓
Generate Chunks
       ↓
Create Child Processing Jobs
       │
       ├── Chunk 1
       ├── Chunk 2
       ├── Chunk 3
       └── Chunk N
       ↓
Collect Validated Results
       ↓
Final Aggregation
```

This resembles a distributed map-reduce workflow or Celery group-and-callback architecture.

## 31.100 Parent and child job structure

| Job ID | Parent ID | Task type | Status |
|---|---|---|---|
| SESSION101 | NULL | Overall analysis | Running |
| JOB001 | SESSION101 | Document extraction | Completed |
| JOB002 | SESSION101 | Chunk analysis | Completed |
| JOB003 | SESSION101 | Chunk analysis | Running |
| JOB004 | SESSION101 | Chunk analysis | Queued |
| JOB005 | SESSION101 | Final aggregation | Waiting |

This supports:

- Independent execution tracking.
- Selective retry of failed child jobs.
- Parent-level cancellation propagation.
- Final result aggregation.
- More accurate processing progress.

Progress should be weighted appropriately when child jobs have substantially different processing costs.

## 31.101 Claude provider batches vs application task queues

This is an important distinction for your interview.

| Claude batch processing | Application task queue |
|---|---|
| Provider executes submitted inference requests | Your infrastructure coordinates application jobs |
| Provider manages inference batch lifecycle | Your workers manage application processing |
| Returns provider batch identifiers | Returns internal job identifiers |
| Useful for bulk model inference | Useful for OCR, scraping, validation, persistence and inference |
| Provider-defined cancellation semantics | Application-defined cancellation semantics |

They complement each other.

```text
Application Processing Job
           ↓
Prepare LLM Requests
           ↓
Submit Claude Provider Batch
           ↓
Persist Provider Batch ID
           ↓
Scheduled Status Checker
           ↓
Retrieve Completed Results
           ↓
Validate and Persist
```

Rather than holding a worker execution slot for the entire provider batch duration, the application can persist the provider batch ID and schedule subsequent status checks.

This connects directly to your `batch_audit_log`, batch-status polling and SSE notification implementation.

---

# Part V: Advanced Interview Concepts

## 31.102 Queue-based load leveling

Queue-based load leveling absorbs temporary demand spikes.

Suppose an application normally receives 100 document uploads per hour.

Suddenly, a customer uploads 10,000 documents.

Without a queue, processing infrastructure may become overloaded.

With a queue:

```text
Demand Spike
     ↓
Durable Queue
     ↓
Controlled Worker Processing
```

The queue buffers demand while workers process documents at a sustainable rate.

## 31.103 Work stealing

Work stealing is a scheduling technique in which idle workers take eligible work from other worker queues.

Its objective is to improve utilization when workloads are unevenly distributed.

It must be designed carefully when jobs require specific GPUs, geographic regions, tenant isolation or ordering guarantees.

## 31.104 Graceful worker shutdown

Suppose an ECS deployment needs to replace a running worker.

A graceful shutdown generally follows:

```text
Receive Shutdown Signal
          ↓
Stop Accepting New Jobs
          ↓
Finish or Safely Interrupt Active Work
          ↓
Persist Progress
          ↓
Acknowledge Completed Jobs
          ↓
Release Resources
          ↓
Exit
```

Unfinished jobs should remain recoverable according to the queue and job-state policy.

This is especially important for OCR and long-running LLM workloads.

## 31.105 Task timeouts

Different timeout mechanisms protect different resources.

| Timeout | Purpose |
|---|---|
| Network timeout | Limit network waiting |
| Task execution deadline | Limit total task duration |
| Visibility timeout | Control temporary queue-message invisibility |
| Lease timeout | Limit ownership duration |
| Database statement timeout | Limit query execution |
| Graceful shutdown timeout | Limit shutdown waiting |

These mechanisms should be coordinated, not configured independently without considering their interactions.

## 31.106 Batch size vs worker concurrency

Suppose you need to process 1,000 documents.

| Configuration | Description |
|---|---|
| Batch size 1 | Each task handles one document |
| Batch size 10 | Each task handles ten documents |
| Batch size 100 | Each task handles 100 documents |
| Concurrency 5 | Up to five execution slots |

Larger batches can reduce queue, network and scheduling overhead.

However, they can also increase memory consumption, task duration and retry costs.

For AI workloads, batch size should account for input tokens and document sizes, not merely the number of documents.

---

# Part W: Important Interview Questions and Answers

| Interview question | Interview-ready answer |
|---|---|
| **1. What is a background job?** | Work executed independently of the immediate request lifecycle. |
| **2. Async vs background processing?** | Async execution allows cooperative waiting; background processing separates work from the immediate request. |
| **3. What is a task queue?** | A mechanism for holding and delivering work to consumers. |
| **4. What is a producer?** | A component that submits messages or tasks. |
| **5. What is a consumer?** | A component that receives and processes messages. |
| **6. What is a message broker?** | Infrastructure that facilitates message delivery between components. |
| **7. What is a worker?** | A process or execution component responsible for performing tasks. |
| **8. What is Cron?** | A time-based operating-system scheduling mechanism. |
| **9. What is APScheduler?** | A Python scheduling library for time-based function execution. |
| **10. What is Celery?** | A distributed Python task-processing framework. |
| **11. What is Celery Beat?** | A scheduler that submits periodic Celery tasks. |
| **12. What is a Celery chain?** | Sequential task execution with compatible result passing. |
| **13. What is a Celery group?** | A collection of independently executable tasks. |
| **14. What is a Celery chord?** | Group execution followed by a callback. |
| **15. What is a result backend?** | Infrastructure storing configured task results and execution states. |
| **16. What is Redis Pub/Sub?** | Live message broadcasting to connected subscribers. |
| **17. What is Redis Streams?** | A retained stream of entries supporting reading and consumer-group processing. |
| **18. Pub/Sub vs Streams?** | Transient broadcasting versus retained and potentially replayable events. |
| **19. What is a Redis consumer group?** | A mechanism for coordinating message processing among consumers. |
| **20. What is XACK?** | Acknowledgement of a stream entry for a consumer group. |
| **21. What is RabbitMQ?** | A message broker supporting queues and flexible routing. |
| **22. What is AWS SQS?** | An AWS-managed message-queuing service. |
| **23. What is Kafka?** | A distributed event-streaming platform. |
| **24. What is a Kafka partition?** | An ordered subdivision of a topic. |
| **25. What is a Kafka offset?** | A position within a partition. |
| **26. What is at-least-once delivery?** | Delivery semantics that permit repeated message delivery to improve reliability. |
| **27. What is idempotency?** | Repeated logical operations do not produce unintended duplicate effects. |
| **28. What is visibility timeout?** | The interval during which an SQS message is temporarily hidden after retrieval. |
| **29. What is a DLQ?** | A queue for messages that cannot be processed under the normal delivery policy. |
| **30. What is redrive?** | Returning eligible failed messages to processing. |
| **31. What is a distributed lock?** | A coordination mechanism for shared resources across processes or machines. |
| **32. What is a lease?** | Temporary ownership of a job or resource. |
| **33. What is a heartbeat?** | A periodic signal indicating continued execution or worker activity. |
| **34. What is a fencing token?** | An ownership version used to reject stale operations. |
| **35. What is backpressure?** | Controlling incoming work to protect downstream processing capacity. |
| **36. What is prefetching?** | Reserving work before its immediate execution. |
| **37. What is horizontal scaling?** | Increasing capacity by adding instances or workers. |
| **38. What is cooperative cancellation?** | Tasks observe cancellation requests and stop at appropriate execution points. |
| **39. What is SKIP LOCKED?** | A PostgreSQL mechanism allowing transactions to skip rows locked by competing operations. |
| **40. What is a transactional outbox?** | Atomically persist business changes and outgoing messages for reliable publication. |
| **41. What is queue lag?** | A measure of outstanding consumption or processing delay. |
| **42. What is Little's Law?** | The relationship \(L=\lambda W\) between average work, arrival rate and time. |
| **43. What is task starvation?** | Work waits indefinitely or excessively due to scheduling preferences. |
| **44. What is graceful shutdown?** | Safely stop accepting and executing work while preserving recovery and cleanup. |
| **45. Why use separate worker queues?** | To isolate workloads, allocate resources and protect important latency requirements. |

---

# Part X: Scenario-Based Interview Questions

## Scenario 1: You need to process one million judicial documents

**Interviewer:** How would you design the system?

**Suggested answer:**

I would divide the workflow into source discovery, document downloading, normalization, deduplication, OCR, LLM extraction and persistence.

Independent processing jobs would be submitted to durable queues and executed by scalable worker services.

I would maintain persistent job states, checkpoints, idempotent processing identities, bounded concurrency and retry policies.

Model requests would be controlled using distributed request and token-rate limits.

Failed jobs would be classified and routed to appropriate retry, quarantine or dead-letter workflows.

---

## Scenario 2: Your worker crashes after processing 70% of its assigned documents

I would persist progress and intermediate results at appropriate processing boundaries.

Unacknowledged tasks would remain recoverable according to the messaging system's delivery semantics.

A lease-based recovery mechanism would identify abandoned jobs, and idempotent execution would prevent unnecessary reprocessing of completed documents.

---

## Scenario 3: The same LLM job executes twice

I would introduce a stable processing identity based on document content, model configuration, prompt version and extraction schema.

Workers would atomically claim jobs and check for completed results before executing new inference.

Database uniqueness constraints and ownership checks would protect persistence from concurrent duplicates.

I would also account for external provider operations that cannot be made fully idempotent.

---

## Scenario 4: Your scheduled report is generated four times

I would investigate whether the scheduler is running independently inside multiple application workers.

I would move scheduling into a dedicated or coordinated scheduler service.

Report generation and delivery would additionally use a unique reporting-period identity to prevent repeated business effects.

---

## Scenario 5: A user stops Interact analysis, but token consumption continues

I would distinguish frontend disconnection, backend cancellation and provider-side cancellation.

The API would persist a cancellation request and communicate it to the active worker.

The worker would stop scheduling additional model requests, cancel supported active operations, release resources and persist final usage information.

Some already-started remote inference may still incur charges depending on the provider's execution semantics.

---

## Scenario 6: Your Redis Stream consumer crashes before acknowledging a message

I would inspect the consumer group's pending entries.

Eligible stale messages could be reclaimed using appropriate Redis Streams commands.

The replacement worker would process the message idempotently and acknowledge it after durable completion.

---

## Scenario 7: Users complain that interactive AI requests are waiting behind batch jobs

I would isolate interactive and batch workloads using separate queues, worker pools and resource budgets.

Interactive workloads would receive capacity appropriate to their latency requirements.

Batch processing would use independently controlled concurrency and provider quotas.

This would prevent historical processing from consuming all available application resources.

---

## Scenario 8: Your queue grows continuously even after adding workers

I would measure arrival rate, completion rate and stage-specific processing capacity.

I would investigate external model quotas, database bottlenecks, memory pressure, network throughput and retry overhead.

Adding workers cannot resolve a bottleneck caused by an unchanged downstream provider quota.

I would introduce appropriate backpressure and optimize the constrained stage.

---

## Scenario 9: Your PostgreSQL job is created but the SQS message is missing

I would identify this as a dual-write consistency problem.

I would introduce a transactional outbox or another reliable publication mechanism so the job record and outgoing event are persisted together.

A publisher would recover and retry unpublished events, while consumers would handle duplicate messages idempotently.

---

## Scenario 10: How would you automate monthly MIS reporting?

I would use a dedicated scheduler to submit a reporting job for a specific completed reporting period.

Workers would retrieve source data, validate completeness and calculate business KPIs using SQL or Pandas.

An LLM could generate insights from the verified metrics.

The system would generate Excel and PDF reports, store them securely, deliver them to authorized recipients and record execution and delivery status.

---

# Part Y: Relating This Topic to Your Professional Experience

Your existing projects provide strong examples for distributed processing interview questions.

| Your project or feature | Relevant concept |
|---|---|
| Claude asynchronous batches | Provider-side batch processing |
| Narrative piece-meal processing | Map-reduce execution |
| Tabular Each mode | Independent logical child tasks |
| `settings.tabular_batch_size` | Batch-size management |
| `NARATIVE_BATCH_SIZE` | Workload grouping |
| `batch_audit_log` | Persistent execution state |
| Five-minute batch-status polling | Scheduled synchronization |
| `RUNNING_INTERACT_TASKS` | In-process task management |
| Cancellation endpoint | Cooperative cancellation |
| `stopped_reason` | Execution termination classification |
| Redis Streams | Event-driven processing |
| Django Channels | Real-time notifications |
| SSE batch-status updates | Server-to-client progress delivery |
| SQS case-tracking architecture | Durable message delivery |
| ECS workers | Distributed task execution |
| EC2 judicial scrapers | Persistent worker infrastructure |
| Scraping cron jobs | Periodic scheduling |
| S3 document storage | Reference-based job payloads |
| Nemotron analysis pipeline | Large-scale AI inference |
| JSON repair workflow | Failure classification and recovery |
| Judicial deduplication | Idempotency and cost optimization |
| LLM usage dashboard | Operational observability |
| CLM expiry notifications | Scheduled business automation |
| OfflineLM | Local task and model lifecycle management |

## How to explain your experience in the interview

> I have worked with asynchronous AI processing workflows involving Django, FastAPI, Redis Streams, PostgreSQL, Anthropic Claude and AWS Bedrock.
>
> My experience includes managing long-running document analysis sessions, provider-side batch processing, batch-status polling, streaming responses and cancellation mechanisms.
>
> For large-scale document processing, I understand how to design distributed worker architectures using durable queues, persistent job states, controlled concurrency, retries and idempotent processing.
>
> I also understand the importance of workload isolation, provider rate limits, failure recovery and real-time execution monitoring.
>
> For reliable production workflows, I would use durable job coordination rather than relying exclusively on in-memory asynchronous tasks.

Keep the distinction between your completed implementations and proposed architectural enhancements clear during the interview.

---

# Revision Cheat Sheet

| Concept | Remember it as |
|---|---|
| Background job | Execute outside immediate request lifecycle |
| Scheduler | Decide when work begins |
| Queue | Hold and deliver work |
| Producer | Submit work |
| Consumer | Receive work |
| Worker | Execute work |
| Broker | Transport messages |
| Cron | Time-based Linux scheduling |
| APScheduler | Python function scheduling |
| Celery | Distributed Python task execution |
| Celery Beat | Periodic task submission |
| Chain | Sequential tasks |
| Group | Independent tasks |
| Chord | Group followed by aggregation |
| Redis Pub/Sub | Live broadcasting |
| Redis Streams | Retained event log |
| XACK | Acknowledge stream delivery |
| XPENDING | Inspect outstanding deliveries |
| RabbitMQ | Message routing and delivery |
| SQS | Managed AWS queue |
| Kafka | Distributed event streaming |
| Offset | Stream partition position |
| Idempotency | Prevent duplicate business effects |
| DLQ | Failed-message isolation |
| Redrive | Reprocess eligible failed messages |
| Lease | Temporary job ownership |
| Heartbeat | Execution activity signal |
| Fencing token | Reject stale worker operations |
| Backpressure | Control incoming workload |
| Prefetch | Reserve work in advance |
| Starvation | Insufficient scheduling opportunity |
| Outbox | Reliable event publication |
| Cancellation | Coordinated execution termination |
| Consumer lag | Outstanding consumption |
| Graceful shutdown | Recoverable worker termination |

---

# What Should You Prioritize for This Interview?

| Concept | Priority |
|---|---|
| Background jobs vs asyncio | Very High |
| Producer-consumer architecture | Very High |
| Celery fundamentals | Very High |
| Celery Beat | Very High |
| Cron and APScheduler | Very High |
| Redis Streams | Very High |
| Redis Pub/Sub vs Streams | Very High |
| AWS SQS and ECS | Very High |
| Message acknowledgements | Very High |
| Delivery guarantees | Very High |
| Idempotency | Very High |
| Retries and DLQ | Very High |
| Distributed cancellation | Very High |
| LLM rate limiting | Very High |
| Worker concurrency | Very High |
| Backpressure | Very High |
| Durable job-state management | Very High |
| Workload isolation | Very High |
| Distributed locks | High |
| Heartbeats and leases | High |
| Celery chains, groups and chords | High |
| Kafka fundamentals | High |
| RabbitMQ fundamentals | High |
| Transactional outbox | High |
| Graceful shutdown | High |
| PostgreSQL SKIP LOCKED | High |
| Fencing tokens | Medium to High |
| Little's Law | Medium to High |
| Advanced Kafka configuration | Medium |

The code examples are educational and have not been executed here. APScheduler examples intentionally use the 3.x API, and the worker architectures, processing rates and infrastructure configurations are illustrative rather than measured production results.

---

# The Most Important Takeaway

```text
CRON / APSCHEDULER / CELERY BEAT
    → Decide when work should start

CELERY / SQS / RABBITMQ
    → Distribute processing jobs

REDIS STREAMS / KAFKA
    → Deliver and retain events

WORKERS
    → Execute computational operations

ASYNCIO
    → Manage concurrent I/O

POSTGRESQL
    → Persist authoritative job states

S3
    → Store documents and processing results

RATE LIMITERS
    → Protect model-provider capacity

IDEMPOTENCY
    → Prevent duplicate business effects

LEASES / HEARTBEATS
    → Recover abandoned jobs

RETRIES / DLQ
    → Handle execution failures

BACKPRESSURE
    → Prevent infrastructure overload

SSE / WEBSOCKETS
    → Communicate progress to users

MONITORING
    → Measure reliability, performance and cost
```

**A strong AI Engineer should be able to design systems that execute thousands or millions of AI operations reliably, recover from failures and scale independently of the user-facing application.**

---

# Preparation Progress: 31/48 Topics (64.58%)

| Phase | Completed | Progress |
|---|---:|---:|
| Phase 1: AI and Automation | 17/17 | ✅ 100% |
| Phase 2: Python Development | 14/17 | 82.35% |
| Phase 3: Dashboard and MIS Development | 0/14 | 0% |
| **Overall** | **31/48** | **64.58%** |

`█████████████░░░░░░░` **64.58%**

---

# Next: Topic 32 — Exception Handling, Logging, Retries and Fault Tolerance

| Upcoming concept | What you will learn |
|---|---|
| Python exceptions | Runtime error handling |
| Exception hierarchy | Built-in exception classes |
| `try`, `except`, `else`, `finally` | Structured error handling |
| Custom exceptions | Application-specific error types |
| Exception chaining | Preserve original failure context |
| Exception propagation | Errors across application layers |
| Fail-fast vs fail-safe | Failure-handling strategies |
| EAFP vs LBYL | Python programming approaches |
| Python logging | Application diagnostics |
| Log levels | DEBUG, INFO, WARNING, ERROR and CRITICAL |
| Structured logging | Machine-readable logs |
| Log rotation | Manage log storage |
| Correlation IDs | Track requests across services |
| Distributed tracing | Trace execution across microservices |
| OpenTelemetry | Application instrumentation |
| Retry mechanisms | Recover transient failures |
| Tenacity | Python retry automation |
| Exponential backoff | Control retry intervals |
| Jitter | Avoid synchronized retries |
| Circuit breaker | Protect against unhealthy dependencies |
| Bulkhead pattern | Isolate failures |
| Timeout management | Bound execution duration |
| Fallback strategies | Alternative execution paths |
| Graceful degradation | Maintain partial functionality |
| Fault tolerance | Continue operating during failures |
| Chaos engineering | Test system resilience |
| LLM error handling | Model-specific failure management |
| JSON repair | Recover structured output failures |
| Practical project | Fault-tolerant LLM integration framework |

This will help you explain how to build **production-grade AI applications that remain reliable even when LLM providers, databases, APIs, scrapers and distributed workers fail.**

Say **Next** to continue with Topic 32.