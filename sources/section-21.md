# Topic 21: Multithreading, Multiprocessing, Concurrency and Asyncio

This is one of the most important Python topics for your AI Engineer interview. It is directly related to your professional experience with asynchronous Claude API calls, AWS Bedrock retrieval, judicial data scraping, Redis Streams, FastAPI and large-scale document processing.

An interviewer may ask you to design a system that processes millions of documents, handles thousands of simultaneous API requests or performs multiple operations without blocking the application.

To answer these questions effectively, you need to understand not just how to write asynchronous Python, but **why and when to use each concurrency mechanism**.

# Part A: Program, Process and Thread

## 21.1 What is a program?

A program is a collection of instructions stored on a computer.

For example:

```python
print("Hello World")
```

When saved as `main.py`, it is a program.

When you execute:

```bash
python main.py
```

The operating system starts a process to execute the program.

---

## 21.2 What is a process?

A process is a running instance of a program with its own virtual address space and operating-system-managed resources.

Suppose you execute:

```bash
python scraper.py
```

Three times in separate terminals.

```text
Operating System
    │
    ├── Process 1: scraper.py
    ├── Process 2: scraper.py
    └── Process 3: scraper.py
```

Each process generally has its own:

| Component | Purpose |
|---|---|
| PID | Process identification number |
| Address space | Memory accessible to the process |
| Heap | Dynamically allocated objects |
| Threads | Execution units |
| File descriptors | Access to files and connections |
| Execution state | Current program execution information |

### Inspect a Python process

```python
import os

print("Process ID:", os.getpid())

print("Parent Process ID:", os.getppid())
```

On Ubuntu, you can inspect running Python processes using:

```bash
ps aux | grep python
```

Or:

```bash
pgrep -af python
```

---

## 21.3 What is a thread?

A thread is an execution unit within a process.

A process can contain multiple threads that share its memory and resources.

```text
Python Process
│
├── Shared Heap Memory
├── Shared Objects
├── Shared File Descriptors
│
├── Thread 1
├── Thread 2
└── Thread 3
```

Each thread has its own execution stack and execution state, but threads within the same process can access shared Python objects.

### Layman's example

Imagine an office.

The office represents a process.

Employees working inside the office represent threads.

The employees share office resources, documents and equipment, but each employee performs their own activities.

---

## 21.4 Process vs thread

| Feature | Process | Thread |
|---|---|---|
| Memory | Separate virtual address space | Shares process memory |
| Creation overhead | Generally higher | Generally lower |
| Communication | IPC, queues, pipes or shared memory | Shared objects and queues |
| Isolation | Stronger | Lower |
| Failure impact | Often isolated to process | Can affect entire process |
| CPU parallelism in conventional CPython | Yes | Limited for pure Python bytecode |
| Suitable for | CPU-intensive work | I/O-intensive work |
| Synchronization | Required for shared resources | Required for shared mutable state |

---

# Part B: Concurrency vs Parallelism

## 21.5 What is concurrency?

Concurrency means managing multiple tasks whose execution overlaps in time.

The tasks do not necessarily execute at the exact same moment.

### Layman's example

Imagine one chef preparing three dishes.

```text
Start cooking rice
        ↓
While rice cooks, chop vegetables
        ↓
While vegetables cook, prepare gravy
        ↓
Check rice
```

The chef makes progress on multiple tasks by switching between them.

This is concurrency.

---

## 21.6 What is parallelism?

Parallelism means executing multiple operations simultaneously.

Imagine three chefs.

```text
Chef 1 → Cooking rice

Chef 2 → Chopping vegetables

Chef 3 → Preparing gravy
```

All three are working at the same time.

This is parallelism.

---

## 21.7 Concurrency vs parallelism

```text
Sequential Execution

Task A: ████████
Task B:         ████████
Task C:                 ████████


Concurrent Execution

Task A: ███    ███
Task B:    ██     ███
Task C:      ██      ███


Parallel Execution

Task A: ████████
Task B: ████████
Task C: ████████
```

| Concurrency | Parallelism |
|---|---|
| Multiple tasks make overlapping progress | Multiple operations execute simultaneously |
| Can work on a single CPU core | Usually requires multiple execution units |
| Often improves I/O utilization | Often improves computational throughput |
| Asyncio is a common example | Multiprocessing is a common example |

**Concurrency is about managing multiple tasks. Parallelism is about executing multiple tasks simultaneously.**

A system can support both.

---

## 21.8 What is synchronous execution?

Synchronous execution means the caller waits for an operation to complete before proceeding past that operation.

```python
import time


def task(name):

    print(f"Starting {name}")

    time.sleep(2)

    print(f"Completed {name}")


task("Task A")
task("Task B")
task("Task C")
```

Approximate execution time:

```text
6 seconds
```

Each task finishes before the next starts.

---

## 21.9 What is asynchronous execution?

Asynchronous execution allows a program to make progress on other work while an operation is waiting.

```python
import asyncio


async def task(name):

    print(f"Starting {name}")

    await asyncio.sleep(2)

    print(f"Completed {name}")


async def main():

    await asyncio.gather(

        task("Task A"),

        task("Task B"),

        task("Task C")
    )


asyncio.run(main())
```

Approximate execution time:

```text
2 seconds
```

The tasks overlap their waiting periods.

Asynchronous execution does not necessarily mean that three CPU-intensive calculations execute simultaneously.

---

# Part C: CPU-Bound and I/O-Bound Tasks

## 21.10 What is a CPU-bound task?

A CPU-bound task spends most of its time performing computations.

```python
def calculate():

    total = 0

    for number in range(10_000_000):

        total += number ** 2

    return total
```

The primary bottleneck is computational capacity.

Examples include pure-Python mathematical computations, CPU-intensive parsing, image transformations, compression and certain document-processing algorithms.

Native libraries may implement these operations differently and can sometimes execute in parallel without being restricted by the traditional Python GIL.

---

## 21.11 What is an I/O-bound task?

An I/O-bound task spends much of its time waiting for input or output operations.

```python
import requests

response = requests.get(
    "https://example.com",
    timeout=10
)
```

While waiting for the server response, the CPU may perform relatively little work.

### Examples from AI engineering

| Operation | Typical workload |
|---|---|
| Calling Claude API | Network I/O |
| AWS Bedrock retrieval | Network I/O |
| Downloading PDFs from S3 | Network I/O |
| Querying PostgreSQL | Database I/O from the application's perspective |
| Reading Redis Streams | Network I/O |
| Web scraping | Primarily network I/O, plus parsing |
| Local LLM inference | Computation and memory-bandwidth intensive |
| OCR | Often CPU/GPU intensive |
| Pure-Python metadata normalization | Often CPU intensive |

---

## 21.12 Which concurrency mechanism should you choose?

| Workload | Recommended starting approach |
|---|---|
| Thousands of asynchronous HTTP requests | Asyncio |
| Existing synchronous HTTP library | Thread pool |
| Pure-Python CPU-intensive processing | Process pool |
| Numerical processing | NumPy or optimized native libraries |
| GPU-based AI inference | Native inference runtime |
| Long-running durable business tasks | Background workers and task queues |
| Millions of independent documents | Distributed workers with bounded concurrency |
| Interactive LLM streaming | Asyncio and async generators |

There is no universal best concurrency mechanism. The appropriate choice depends on the bottleneck, libraries, resource constraints and reliability requirements.

---

# Part D: Global Interpreter Lock (GIL)

## 21.13 What is the GIL?

GIL stands for **Global Interpreter Lock**.

In conventional GIL-enabled CPython builds, it generally allows only one thread at a time to execute Python bytecode within an interpreter.

```text
Thread 1 ──┐
Thread 2 ──┼── GIL ── Python Bytecode Execution
Thread 3 ──┘
```

The GIL helps protect various interpreter internals.

### Does it mean Python cannot use multiple CPU cores?

No.

Python can use multiple CPU cores through:

- Multiprocessing.
- Native extensions that release the GIL.
- GPU computation.
- Compatible free-threaded CPython builds.

The limitation primarily concerns simultaneous pure-Python bytecode execution by threads in conventional GIL-enabled builds.

---

## 21.14 Why are threads useful despite the GIL?

Suppose three threads call external LLM APIs.

```text
Thread A → Send request → Waiting for Claude

Thread B → Send request → Waiting for Bedrock

Thread C → Send request → Waiting for database
```

During many blocking I/O operations, CPython releases the GIL, allowing other threads to execute.

Therefore, threading can significantly improve performance for I/O-bound applications.

For pure-Python CPU-bound tasks, multiple threads in conventional CPython may offer little speedup and can even introduce additional overhead.

---

## 21.15 Modern Python and free-threaded execution

Starting with CPython 3.13, an optional free-threaded build was introduced. Python 3.14 made free-threaded execution an officially supported option.

This allows compatible Python threads to execute Python code in parallel across CPU cores without relying on the traditional GIL.

However, conventional GIL-enabled builds remain available, and extension compatibility still matters.

For your interview, avoid saying:

> Python can never execute multiple threads in parallel.

Instead, explain that the behaviour depends on the Python implementation, build configuration and whether the operations release the GIL.

---

# Part E: Multithreading

## 21.16 What is multithreading?

Multithreading means executing multiple threads within a single process.

Python provides the built-in `threading` module for this purpose.

### Basic example

```python
import threading
import time


def download_document(name):

    print(f"Downloading {name}")

    time.sleep(2)

    print(f"Downloaded {name}")


thread1 = threading.Thread(
    target=download_document,
    args=("Document A",)
)

thread2 = threading.Thread(
    target=download_document,
    args=("Document B",)
)

thread1.start()
thread2.start()

thread1.join()
thread2.join()

print("All downloads completed")
```

Approximate execution time: two seconds, rather than four seconds.

The sleep simulates waiting for a document download.

---

## 21.17 `start()` vs `run()` vs `join()`

| Method | Purpose |
|---|---|
| `start()` | Starts execution in a new thread |
| `run()` | Executes the thread's target directly when called manually |
| `join()` | Waits for the thread to terminate |
| `is_alive()` | Checks whether the thread is active |

### Common interview mistake

```python
thread1.run()
thread2.run()
```

Calling `run()` directly does not create two independently executing threads.

To start threads, use:

```python
thread1.start()
thread2.start()
```

Also consider:

```python
thread1.start()
thread1.join()

thread2.start()
thread2.join()
```

This waits for the first thread before starting the second, unnecessarily making the operations sequential.

---

## 21.18 ThreadPoolExecutor

Manually creating a separate thread for every document is difficult to manage.

A thread pool maintains a bounded collection of worker threads that execute submitted tasks.

```text
100 Download Tasks
         ↓
     Task Queue
         ↓
 ┌───────┼───────┐
 ↓       ↓       ↓
Thread 1 Thread 2 Thread 3
```

### Python implementation

```python
from concurrent.futures import ThreadPoolExecutor

import time


def download_document(document_id):

    time.sleep(2)

    return f"{document_id} downloaded"


documents = [
    "DOC1",
    "DOC2",
    "DOC3",
    "DOC4",
    "DOC5"
]


with ThreadPoolExecutor(max_workers=3) as executor:

    results = executor.map(
        download_document,
        documents
    )

    for result in results:

        print(result)
```

With five tasks, three workers and two-second tasks, the ideal execution time is approximately four seconds.

The executor automatically manages thread creation, task assignment and shutdown.

---

## 21.19 What is a Future?

A Future represents the eventual result of a submitted operation.

```python
from concurrent.futures import ThreadPoolExecutor


def calculate(a, b):

    return a + b


with ThreadPoolExecutor(max_workers=2) as executor:

    future = executor.submit(
        calculate,
        10,
        20
    )

    result = future.result()

    print(result)
```

Output:

```text
30
```

The `submit()` method returns immediately after scheduling the operation, while `future.result()` waits for its result if necessary.

### Important Future methods

| Method | Purpose |
|---|---|
| `result()` | Retrieve the result |
| `done()` | Check whether execution finished |
| `cancel()` | Attempt to cancel pending execution |
| `cancelled()` | Check whether cancellation succeeded |
| `exception()` | Retrieve an execution exception |
| `add_done_callback()` | Register completion callback |

Calling `cancel()` generally cannot stop a thread that has already started executing its function.

---

## 21.20 `executor.map()` vs `submit()` vs `as_completed()`

### `executor.map()`

```python
with ThreadPoolExecutor(max_workers=5) as executor:

    for result in executor.map(
        process_document,
        documents
    ):

        print(result)
```

Results are yielded in input order.

### `submit()` with `as_completed()`

```python
from concurrent.futures import (
    ThreadPoolExecutor,
    as_completed
)


with ThreadPoolExecutor(max_workers=5) as executor:

    futures = {

        executor.submit(
            process_document,
            document
        ): document

        for document in documents
    }

    for future in as_completed(futures):

        document = futures[future]

        try:

            result = future.result()

            print(document, result)

        except Exception as exc:

            print(document, str(exc))
```

Results are handled as tasks finish.

### Comparison

| `map()` | `submit()` + `as_completed()` |
|---|---|
| Preserves input order | Handles completion order |
| Simpler interface | Greater task-level control |
| Suitable for uniform workloads | Suitable for variable-duration workloads |
| Exceptions arise during result iteration | Individual failures can be handled separately |

For millions of documents, do not submit all tasks into a single `futures` dictionary. Use bounded submissions or batches to avoid excessive memory consumption.

---

## 21.21 Practical example: Concurrent web scraping

Suppose you need to fetch 100 web pages.

Each request takes approximately two seconds.

| Approach | Idealized processing time |
|---|---:|
| Sequential | 200 seconds |
| Five concurrent workers | 40 seconds |
| Ten concurrent workers | 20 seconds |
| Twenty concurrent workers | 10 seconds |

Actual performance depends on network capacity, server response times, permitted request rates and parsing overhead.

```python
import requests

from concurrent.futures import (
    ThreadPoolExecutor,
    as_completed
)


def fetch_page(url):

    response = requests.get(
        url,
        timeout=(5, 30)
    )

    response.raise_for_status()

    return {

        "url": url,

        "status": response.status_code,

        "content": response.text
    }


def scrape_batch(urls):

    results = []

    with ThreadPoolExecutor(max_workers=5) as executor:

        futures = {

            executor.submit(
                fetch_page,
                url
            ): url

            for url in urls
        }

        for future in as_completed(futures):

            try:

                results.append(
                    future.result()
                )

            except requests.RequestException as exc:

                print(
                    futures[future],
                    str(exc)
                )

    return results
```

For production judicial scraping, also introduce authorized access, appropriate rate limits, persistent checkpoints, selective retries and incremental result storage.

---

## 21.22 What is a daemon thread?

A daemon thread is a thread that does not prevent the Python process from exiting when only daemon threads remain.

```python
thread = threading.Thread(

    target=monitor_system,

    daemon=True
)

thread.start()
```

Typical uses include noncritical monitoring or diagnostic activities.

### Important limitation

Daemon threads may be stopped abruptly during application shutdown.

Do not rely on daemon threads for critical financial transactions, database persistence or essential document-processing jobs.

Those require explicit lifecycle and shutdown management.

---

# Part F: Multiprocessing

## 21.23 What is multiprocessing?

Multiprocessing executes tasks using multiple independent processes.

Each process has its own Python interpreter state and memory space.

```text
Main Python Process
        │
        ├── Process 1 → CPU Core 1
        ├── Process 2 → CPU Core 2
        ├── Process 3 → CPU Core 3
        └── Process 4 → CPU Core 4
```

The operating system determines actual CPU scheduling.

Multiprocessing can achieve parallel execution of pure-Python CPU-intensive tasks even when each process uses a conventional GIL-enabled interpreter.

---

## 21.24 Basic multiprocessing example

```python
from multiprocessing import Process
import os


def task(number):

    print(
        f"Processing {number} "
        f"in process {os.getpid()}"
    )


if __name__ == "__main__":

    processes = []

    for number in range(4):

        process = Process(
            target=task,
            args=(number,)
        )

        processes.append(process)

        process.start()

    for process in processes:

        process.join()
```

Each task runs in a separate process.

The execution order is not guaranteed.

---

## 21.25 Why is `if __name__ == "__main__"` important?

Some multiprocessing start methods launch a fresh Python interpreter and import the main module.

Without the main guard, process-creation code may execute again when the module is imported.

This can cause recursive process creation or startup errors.

```python
if __name__ == "__main__":

    start_workers()
```

Always use the appropriate main guard for standalone multiprocessing programs.

This is particularly important for cross-platform Python applications.

---

## 21.26 ProcessPoolExecutor

`ProcessPoolExecutor` provides a convenient interface for managing a pool of worker processes.

```python
from concurrent.futures import ProcessPoolExecutor

import os


def expensive_calculation(number):

    total = 0

    for value in range(5_000_000):

        total += value * number

    return {

        "number": number,

        "result": total,

        "pid": os.getpid()
    }


if __name__ == "__main__":

    with ProcessPoolExecutor(max_workers=4) as executor:

        results = executor.map(

            expensive_calculation,

            [1, 2, 3, 4]
        )

        for result in results:

            print(result)
```

Each process can execute an independent computational workload.

---

## 21.27 Multiprocessing limitations

| Limitation | Explanation |
|---|---|
| Process creation overhead | Starting processes generally costs more than starting threads |
| Memory consumption | Processes maintain independent interpreter state |
| Serialization | Task arguments and results may need to be serialized |
| Communication overhead | Transferring information between processes takes time |
| Resource ownership | Database and network connections must be managed carefully |
| Shared-state complexity | Ordinary Python objects are not automatically shared |

### Pickling problem

`ProcessPoolExecutor` generally requires submitted callables and their arguments to be serializable using pickle.

For example, locally defined functions and lambda functions are commonly unsuitable for process-pool submission.

Prefer top-level functions:

```python
def square(number):

    return number ** 2
```

Avoid relying on:

```python
executor.submit(
    lambda x: x ** 2,
    5
)
```

Do not serialize untrusted pickle data.

---

## 21.28 Process start methods

Python multiprocessing supports different mechanisms for creating child processes, depending on the platform and Python version.

| Method | Meaning |
|---|---|
| `spawn` | Starts a fresh Python interpreter |
| `fork` | Creates a child from the existing process state |
| `forkserver` | Uses a dedicated server process to create workers |

You can explicitly select a supported context:

```python
import multiprocessing

context = multiprocessing.get_context(
    "spawn"
)

process = context.Process(
    target=task,
    args=(1,)
)
```

### Why does this matter?

Forking an application that already contains threads, database connections or GPU runtime state can introduce safety and resource-management problems.

For AI applications using native inference runtimes, select a process start method compatible with the underlying libraries instead of assuming that every operating system behaves identically.

---

## 21.29 Can multiprocessing use shared memory?

Yes, but ordinary Python variables are not automatically shared between processes.

Python provides mechanisms including:

| Mechanism | Purpose |
|---|---|
| `multiprocessing.Queue` | Send data between processes |
| `Pipe` | Communication between endpoints |
| `Value` | Shared scalar value |
| `Array` | Shared array |
| `Manager` | Proxy-based shared objects |
| `shared_memory` | Shared memory buffers |

### Example: Shared counter

```python
from multiprocessing import Process, Value


def increment(counter):

    for _ in range(10000):

        with counter.get_lock():

            counter.value += 1


if __name__ == "__main__":

    counter = Value("i", 0)

    processes = [

        Process(
            target=increment,
            args=(counter,)
        )

        for _ in range(4)
    ]

    for process in processes:

        process.start()

    for process in processes:

        process.join()

    print(counter.value)
```

Output:

```text
40000
```

Even shared-memory operations require synchronization when performing compound updates.

---

## 21.30 ThreadPoolExecutor vs ProcessPoolExecutor

| ThreadPoolExecutor | ProcessPoolExecutor |
|---|---|
| Multiple threads | Multiple processes |
| Shared process memory | Separate process memory |
| Generally lower overhead | Generally higher overhead |
| Suitable for blocking I/O | Suitable for pure-Python CPU work |
| Limited by conventional GIL for Python computation | Can achieve multicore Python execution |
| Ordinary objects accessible across threads | Arguments generally transferred through serialization |
| Useful for synchronous SDK calls | Useful for heavy independent computations |

### Practical application to your judicial pipeline

```text
Download PDF from S3
        ↓
Asyncio / Thread Pool
        ↓
Extract Text / OCR
        ↓
Process Pool or Native OCR Workers
        ↓
Call LLM API
        ↓
Asyncio / Batch Inference
        ↓
Save Results
        ↓
Async Database Operations
```

Different stages can use different execution mechanisms.

That is generally better than applying multiprocessing or threading indiscriminately to the entire pipeline.

---

# Part G: Synchronization and Race Conditions

## 21.31 What is a race condition?

A race condition occurs when a program's correctness depends on the unpredictable ordering of concurrent operations.

### Layman's example

A bank account contains ₹1,000.

Two users attempt to withdraw ₹800 simultaneously.

```text
Thread A reads balance: ₹1,000

Thread B reads balance: ₹1,000

Thread A verifies sufficient funds

Thread B verifies sufficient funds

Both operations proceed
```

Without appropriate synchronization, the account may process withdrawals that violate its balance rules.

---

## 21.32 What is a critical section?

A critical section is a portion of code that accesses shared resources and must be protected against unsafe concurrent execution.

```python
if balance >= amount:

    balance -= amount
```

The balance check and update form one logical operation.

Protecting only the subtraction is insufficient if the balance check occurs outside the protected section.

---

## 21.33 What is a Lock?

A lock allows only one thread at a time to enter a protected section.

```python
import threading


balance = 1000

lock = threading.Lock()


def withdraw(amount):

    global balance

    with lock:

        if balance >= amount:

            balance -= amount

            return True

        return False
```

Execution:

```text
Thread A acquires lock
        ↓
Checks balance
        ↓
Updates balance
        ↓
Releases lock
        ↓
Thread B acquires lock
        ↓
Checks updated balance
```

The context manager automatically releases the lock when the block exits.

### Important distinction

This protects shared state within the process. It does not protect a bank account represented by a database row across multiple backend servers.

Database transactions and appropriate locking mechanisms are needed for that scenario.

---

## 21.34 What is an RLock?

RLock stands for **Reentrant Lock**.

It allows the same thread to acquire the same lock multiple times, provided it releases it the corresponding number of times.

```python
import threading


lock = threading.RLock()


def outer():

    with lock:

        inner()


def inner():

    with lock:

        print("Operation completed")


outer()
```

Using an ordinary non-reentrant lock here could cause the thread to wait for a lock it already holds.

### Lock vs RLock

| Lock | RLock |
|---|---|
| Non-reentrant | Reentrant |
| Nested acquisition can block | Owning thread can acquire repeatedly |
| Simpler | Tracks ownership and acquisition count |
| Suitable for straightforward critical sections | Useful for legitimate nested locking |

---

## 21.35 Mutex vs Semaphore

A mutex provides mutual exclusion, allowing one participant to access a protected resource at a time.

A semaphore maintains a counter representing available capacity.

### Example

An LLM service can handle five simultaneous operations.

```python
import threading

semaphore = threading.Semaphore(5)


def call_llm(document):

    with semaphore:

        return process_document(document)
```

If 20 threads attempt to execute the function, only five can hold the semaphore simultaneously.

### Comparison

| Mutex/Lock | Semaphore |
|---|---|
| Generally one operation at a time | Configurable number of operations |
| Protects critical sections | Controls resource capacity |
| Example: Update shared counter | Example: Maximum five API connections |

A semaphore controls concurrent execution. It does not automatically enforce requests-per-minute limits.

---

## 21.36 `Event`, `Condition` and `Barrier`

Python also provides higher-level synchronization primitives.

| Primitive | Purpose | Example |
|---|---|---|
| `Event` | Signal that something has happened | Request workers to stop |
| `Condition` | Wait until shared state satisfies a condition | Wait until a resource becomes available |
| `Barrier` | Wait for multiple participants to reach a synchronization point | Start the next processing phase together |

### Example: Graceful worker shutdown

```python
import threading

stop_event = threading.Event()


def worker():

    while not stop_event.wait(timeout=1):

        print("Processing task")


thread = threading.Thread(
    target=worker
)

thread.start()

# When shutdown is requested:
stop_event.set()

thread.join()
```

The event communicates a stop request to the worker.

This is cooperative cancellation: the worker must check the event and respond to it.

---

# Part H: Deadlocks, Livelocks and Starvation

## 21.37 What is a deadlock?

A deadlock occurs when tasks wait indefinitely for resources held by one another.

Suppose there are two locks.

```text
Thread A holds Lock 1
Thread A waits for Lock 2

Thread B holds Lock 2
Thread B waits for Lock 1
```

Neither can proceed.

### Problematic code

```python
def task_a():

    with lock1:

        with lock2:

            process_a()


def task_b():

    with lock2:

        with lock1:

            process_b()
```

If the threads acquire the first locks simultaneously, a deadlock can occur.

### Solution: Consistent lock ordering

```python
def task_a():

    with lock1:

        with lock2:

            process_a()


def task_b():

    with lock1:

        with lock2:

            process_b()
```

Both operations acquire locks in the same order.

---

## 21.38 Four necessary conditions for deadlock

These are commonly called the Coffman conditions.

| Condition | Meaning |
|---|---|
| Mutual exclusion | A resource cannot be shared by competing operations |
| Hold and wait | A task holds one resource while waiting for another |
| No preemption | Resources cannot simply be forcibly reclaimed |
| Circular wait | Tasks form a circular dependency chain |

Deadlock prevention strategies attempt to eliminate at least one of these conditions.

### Practical prevention techniques

Use consistent lock ordering, avoid unnecessary nested locks, keep critical sections short, introduce appropriate timeouts and avoid holding locks while waiting for slow external APIs.

---

## 21.39 Deadlock vs livelock vs starvation

| Problem | Meaning | Example |
|---|---|---|
| Deadlock | Tasks are blocked waiting for one another | Two threads each hold a required lock |
| Livelock | Tasks remain active but make no useful progress | Two workers continually release and reacquire resources |
| Starvation | A task repeatedly fails to obtain resources | Low-priority jobs never receive worker capacity |

For an AI platform, starvation can occur when long-running bulk extraction jobs continuously consume all available inference capacity, delaying interactive user requests.

Separate queues or fair scheduling can help protect interactive workloads.

---

## 21.40 What is context switching?

Context switching occurs when the operating system or runtime suspends one execution unit and allows another to execute.

```text
Thread A executing
        ↓
Preserve execution state
        ↓
Switch to Thread B
        ↓
Resume Thread B
```

Excessive context switching can introduce overhead.

This is one reason that creating 10,000 threads does not necessarily produce better performance than creating a carefully sized thread pool.

Asyncio tasks use cooperative scheduling, which generally has lower scheduling overhead than creating a separate operating-system thread for every network operation.

---

# Part I: Asyncio Fundamentals

## 21.41 What is asyncio?

`asyncio` is Python's standard-library framework for writing concurrent code using asynchronous programming.

It is particularly suitable for applications that perform many I/O operations.

### Typical use cases

| Application | Asyncio usage |
|---|---|
| FastAPI | Concurrent request handling |
| LLM applications | Parallel model API requests |
| Web scraping | Concurrent HTTP requests |
| RAG | Parallel retrieval operations |
| Redis | Asynchronous event consumption |
| PostgreSQL | Asynchronous database queries |
| AI agents | Concurrent tool execution |
| Streaming | Incremental response delivery |

Unlike multiprocessing, asyncio does not inherently create separate processes.

A conventional asyncio event loop can manage many concurrent tasks within one thread.

---

## 21.42 What is an event loop?

The event loop is the scheduling mechanism responsible for coordinating asynchronous tasks.

### Layman's example

Imagine a restaurant waiter serving multiple tables.

```text
Take order from Table A
          ↓
Kitchen prepares order
          ↓
Take order from Table B
          ↓
Serve Table C
          ↓
Return to Table A when food is ready
```

The waiter does not stand idle while every meal is prepared.

Similarly, an event loop allows other tasks to execute while one task waits for an asynchronous operation.

### Execution architecture

```text
                    Event Loop
                        │
        ┌───────────────┼───────────────┐
        ↓               ↓               ↓
    Coroutine A     Coroutine B     Coroutine C
    Waiting API     Running         Waiting DB
        │                               │
        └──────── Resume when ready ────┘
```

The event loop schedules runnable tasks, handles timers and processes notifications from asynchronous I/O operations.

---

## 21.43 What is a coroutine?

A coroutine is an execution object that can suspend and resume its execution.

An ordinary Python coroutine function is defined using `async def`.

```python
async def greet():

    return "Hello"
```

Calling it:

```python
result = greet()

print(result)
```

Produces a coroutine object rather than the final string.

To execute it:

```python
import asyncio

result = asyncio.run(greet())

print(result)
```

Output:

```text
Hello
```

### Important distinction

```python
async def fetch_data():
    ...
```

Defining an asynchronous function does not automatically make its contents concurrent.

You must use appropriate scheduling and non-blocking operations.

---

## 21.44 What is `await`?

`await` allows a coroutine to wait for an awaitable operation.

```python
import asyncio


async def fetch_data():

    await asyncio.sleep(2)

    return "Data received"
```

When execution reaches an incomplete asynchronous operation, the coroutine can suspend, allowing the event loop to execute other tasks.

```text
Coroutine starts
       ↓
await external operation
       ↓
Coroutine suspends if necessary
       ↓
Other tasks execute
       ↓
External operation completes
       ↓
Coroutine resumes
```

An `await` does not necessarily suspend execution if the awaited operation is already complete.

---

## 21.45 What is an awaitable?

An awaitable is an object that can be used with `await`.

The three commonly encountered types are:

| Awaitable type | Meaning |
|---|---|
| Coroutine | Execution object returned by a coroutine function |
| Task | Schedules and manages coroutine execution |
| Future | Represents a result that may become available later |

### Example

```python
async def calculate():

    return 100
```

```python
coroutine = calculate()
```

This creates a coroutine object.

```python
result = await coroutine
```

This waits for its result.

---

## 21.46 Coroutine vs Task vs Future

### Coroutine

```python
async def fetch():

    await asyncio.sleep(2)

    return "Completed"
```

```python
coroutine = fetch()
```

The coroutine has been created but has not automatically been scheduled for independent execution.

### Task

```python
task = asyncio.create_task(fetch())
```

The coroutine is scheduled on the running event loop.

```python
result = await task
```

### Future

```python
loop = asyncio.get_running_loop()

future = loop.create_future()

future.set_result("Completed")

print(await future)
```

A Future provides a low-level representation of a result.

| Coroutine | Task | Future |
|---|---|---|
| Represents suspendable execution | Schedules coroutine execution | Represents eventual completion |
| Created by calling `async def` | Created using `create_task()` | Often created by libraries/event loops |
| Can be awaited | Can be awaited | Can be awaited |
| Generally cannot be awaited twice after completion | Can be awaited again for its stored result | Can be awaited again |

---

# Part J: Running Multiple Async Tasks

## 21.47 Sequential async execution

A common misconception is that asynchronous functions automatically run concurrently.

```python
import asyncio


async def task(name):

    await asyncio.sleep(2)

    return name


async def main():

    result1 = await task("A")

    result2 = await task("B")

    result3 = await task("C")

    print(result1, result2, result3)


asyncio.run(main())
```

Approximate execution time:

```text
6 seconds
```

Although every function is asynchronous, each operation is awaited before the next operation begins.

---

## 21.48 Concurrent execution using `asyncio.create_task()`

```python
async def main():

    task1 = asyncio.create_task(
        task("A")
    )

    task2 = asyncio.create_task(
        task("B")
    )

    task3 = asyncio.create_task(
        task("C")
    )

    results = [

        await task1,

        await task2,

        await task3
    ]

    print(results)


asyncio.run(main())
```

Approximate execution time:

```text
2 seconds
```

All three tasks are scheduled before their results are awaited.

This allows their waiting periods to overlap.

---

## 21.49 `asyncio.gather()`

`gather()` provides a convenient way to execute multiple awaitables concurrently.

```python
async def main():

    results = await asyncio.gather(

        task("A"),

        task("B"),

        task("C")
    )

    print(results)


asyncio.run(main())
```

Output:

```text
['A', 'B', 'C']
```

Approximate time: two seconds.

### Does `gather()` preserve result order?

Yes.

Consider:

```python
async def work(name, delay):

    await asyncio.sleep(delay)

    print(f"{name} completed")

    return name
```

```python
async def main():

    results = await asyncio.gather(

        work("A", 3),

        work("B", 1),

        work("C", 2)
    )

    print(results)


asyncio.run(main())
```

Expected output:

```text
B completed
C completed
A completed
['A', 'B', 'C']
```

Completion order differs from returned result order.

This is useful when matching LLM responses with the corresponding documents and questions.

---

## 21.50 Exception handling in `gather()`

```python
async def successful_task():

    return "Success"


async def failed_task():

    raise ValueError("Invalid document")
```

### Default behaviour

```python
results = await asyncio.gather(

    successful_task(),

    failed_task()
)
```

The exception is propagated to the caller.

Other tasks are not automatically cancelled merely because one task raised an ordinary exception.

### Using `return_exceptions=True`

```python
results = await asyncio.gather(

    successful_task(),

    failed_task(),

    return_exceptions=True
)

print(results)
```

Output:

```text
['Success', ValueError('Invalid document')]
```

This can be useful for bulk document processing where one failure should not invalidate every successful result.

```python
for result in results:

    if isinstance(result, asyncio.CancelledError):

        raise result

    elif isinstance(result, Exception):

        handle_failure(result)

    else:

        save_result(result)
```

Cancellation should be handled explicitly rather than silently interpreted as a normal successful result.

---

## 21.51 `asyncio.as_completed()`

Sometimes you want to process results as soon as each operation finishes.

```python
async def main():

    tasks = [

        work("A", 3),

        work("B", 1),

        work("C", 2)
    ]

    for completed in asyncio.as_completed(tasks):

        result = await completed

        print("Received:", result)
```

Expected result order:

```text
Received: B
Received: C
Received: A
```

This is particularly useful for updating progress indicators and delivering individual completed results without waiting for an entire group.

### Application to your Interact tabular mode

Suppose the user selects ten documents and asks eight questions.

```text
10 documents × 8 questions = 80 answer cells
```

Some cells may take two seconds to complete, while others may take ten seconds.

Using completion-based processing, your application could immediately deliver each completed cell to the frontend instead of waiting for all 80 cells.

Each result should carry its document and question identifiers so it can be placed in the correct table position.

---

## 21.52 `asyncio.wait()`

`asyncio.wait()` provides lower-level control over collections of tasks.

```python
async def main():

    tasks = {

        asyncio.create_task(
            work("A", 3)
        ),

        asyncio.create_task(
            work("B", 1)
        )
    }

    done, pending = await asyncio.wait(

        tasks,

        return_when=asyncio.FIRST_COMPLETED
    )

    for task in done:

        print(task.result())

    # Decide what to do with unfinished tasks.
    await asyncio.gather(*pending)
```

Supported completion conditions include:

| Option | Meaning |
|---|---|
| `FIRST_COMPLETED` | Return when any task completes |
| `FIRST_EXCEPTION` | Return when a task raises an exception, or all finish |
| `ALL_COMPLETED` | Return when all tasks finish |

A timeout in `asyncio.wait()` returns unfinished tasks in the `pending` set rather than automatically cancelling them.

---

## 21.53 What is `asyncio.TaskGroup`?

Introduced in Python 3.11, `TaskGroup` provides structured concurrency.

```python
import asyncio


async def main():

    async with asyncio.TaskGroup() as group:

        task1 = group.create_task(
            work("A", 2)
        )

        task2 = group.create_task(
            work("B", 1)
        )

    print(task1.result())

    print(task2.result())


asyncio.run(main())
```

When the context exits successfully, all group tasks have completed.

If a child task fails with an ordinary exception, the task group cancels its remaining sibling tasks, waits for cleanup and raises the relevant grouped exceptions.

### What is structured concurrency?

Structured concurrency ties concurrent tasks to an explicit execution scope.

```text
Parent Operation
       │
       ├── Child Task A
       ├── Child Task B
       └── Child Task C
       │
       ↓
All Child Tasks Completed or Cleaned Up
       ↓
Parent Operation Exits
```

This reduces the risk of untracked tasks continuing after the parent operation has failed.

---

## 21.54 Gather vs Wait vs TaskGroup vs As_completed

| Feature | `gather()` | `wait()` | `TaskGroup` | `as_completed()` |
|---|---|---|---|---|
| Main purpose | Collect concurrent results | Control completion conditions | Structured concurrency | Process results as they finish |
| Result order | Input order | Done/pending sets | Access individual tasks | Completion order |
| Failure behaviour | Configurable exception collection | Caller handles failures | Cancels siblings on ordinary failure | Caller handles failures |
| Best use | Independent concurrent operations | Custom scheduling | Related dependent operations | Streaming completed results |

### Practical selection

| Situation | Suitable mechanism |
|---|---|
| Extract independent fields from 10 documents | `gather()` with appropriate failure handling |
| Stream completed table cells | `as_completed()` |
| Wait for the first successful source | `wait()` with additional result validation |
| Execute several related operations that must succeed together | `TaskGroup` |
| Manage continuously arriving jobs | Worker queue |

Remember that `TaskGroup` cancellation does not roll back external actions that have already completed.

---

# Part K: Blocking vs Non-Blocking Code

## 21.55 The biggest mistake in asynchronous Python

Consider:

```python
import asyncio
import time


async def task():

    time.sleep(5)

    return "Completed"
```

Although the function is declared with `async def`, `time.sleep()` blocks the executing thread.

If this function runs directly on an event loop, it can block unrelated asynchronous tasks.

### Correct implementation

```python
async def task():

    await asyncio.sleep(5)

    return "Completed"
```

The asynchronous sleep suspends the current task instead of blocking the event loop.

---

## 21.56 Blocking HTTP requests inside async functions

### Incorrect approach

```python
import requests


async def fetch_data():

    response = requests.get(
        "https://example.com"
    )

    return response.text
```

`requests.get()` is synchronous.

Declaring the surrounding function asynchronous does not change that behaviour.

### Asynchronous approach

```python
import httpx


async def fetch_data():

    async with httpx.AsyncClient() as client:

        response = await client.get(
            "https://example.com"
        )

        response.raise_for_status()

        return response.text
```

For high-volume production use, create and reuse an appropriately configured client rather than establishing a new client for every request.

### Common blocking operations

| Blocking operation | Alternative |
|---|---|
| `time.sleep()` | `await asyncio.sleep()` |
| `requests.get()` | Async HTTP client or thread offloading |
| Synchronous database query | Async driver or appropriate thread offloading |
| CPU-heavy Python function | Process pool |
| Large synchronous file operation | Thread offloading or suitable file-processing architecture |
| Synchronous SDK operation | Async SDK or thread pool |

---

## 21.57 What is `asyncio.to_thread()`?

`asyncio.to_thread()` allows an ordinary blocking function to execute in a worker thread.

```python
import asyncio
import requests


def fetch_page(url):

    response = requests.get(
        url,
        timeout=30
    )

    response.raise_for_status()

    return response.text


async def main():

    result = await asyncio.to_thread(

        fetch_page,

        "https://example.com"
    )

    print(result)


asyncio.run(main())
```

This allows the event loop to remain responsive while the blocking operation executes elsewhere.

### Application to AWS Bedrock

If your application uses a synchronous `boto3` client inside an asynchronous FastAPI service:

```python
async def retrieve_documents(question):

    return await asyncio.to_thread(

        bedrock_client.retrieve,

        knowledgeBaseId=KB_ID,

        retrievalQuery={
            "text": question
        }
    )
```

This prevents the synchronous SDK call from directly blocking the event loop.

You should still configure appropriate network timeouts, concurrency limits, client lifecycle management and retries.

### Important limitation

Cancelling the coroutine waiting for `to_thread()` does not necessarily terminate the underlying blocking thread operation.

---

## 21.58 What is `run_in_executor()`?

This method allows an asyncio event loop to delegate work to an executor.

### Thread executor

```python
async def main():

    loop = asyncio.get_running_loop()

    result = await loop.run_in_executor(

        None,

        blocking_function
    )

    print(result)
```

`None` selects the event loop's default executor.

### Process executor

```python
import asyncio

from concurrent.futures import (
    ProcessPoolExecutor
)


def cpu_heavy_function(n):

    return sum(
        x * x
        for x in range(n)
    )


async def main():

    loop = asyncio.get_running_loop()

    with ProcessPoolExecutor(
        max_workers=4
    ) as executor:

        result = await loop.run_in_executor(

            executor,

            cpu_heavy_function,

            10_000_000
        )

        print(result)


if __name__ == "__main__":

    asyncio.run(main())
```

### Comparison

| `to_thread()` | `run_in_executor()` |
|---|---|
| Convenient thread offloading | More configurable executor integration |
| Supports passing keyword arguments directly | Keyword arguments typically require a wrapper or `partial()` |
| Propagates current context variables | Does not automatically provide the same context propagation |
| Intended for thread execution | Supports thread and process executors |

For long-running services, manage executor creation and shutdown through the application lifecycle rather than repeatedly creating process pools.

---

# Part L: Asyncio Synchronization

## 21.59 `asyncio.Lock`

Although asyncio commonly uses a single event-loop thread, race conditions can still occur when multiple coroutines access shared state across suspension points.

```python
import asyncio


counter = 0


async def increment():

    global counter

    value = counter

    await asyncio.sleep(0)

    counter = value + 1


async def main():

    await asyncio.gather(

        increment(),

        increment(),

        increment()
    )

    print(counter)


asyncio.run(main())
```

Possible output:

```text
1
```

Instead of the expected three.

All tasks may read the same initial value before updating it.

### Correct implementation

```python
counter = 0

lock = asyncio.Lock()


async def increment():

    global counter

    async with lock:

        value = counter

        await asyncio.sleep(0)

        counter = value + 1
```

The protected operation is now serialized.

### Threading Lock vs Asyncio Lock

| `threading.Lock` | `asyncio.Lock` |
|---|---|
| Synchronizes threads | Synchronizes asyncio tasks |
| Acquisition can block a thread | Waiting for acquisition suspends the task |
| Uses `with` | Uses `async with` |
| Suitable for shared threaded state | Suitable for shared event-loop state |

Asyncio synchronization primitives are not designed to synchronize arbitrary operating-system threads.

---

## 21.60 `asyncio.Semaphore`

A semaphore limits the number of concurrent asynchronous operations.

```python
import asyncio


async def process_document(
    document_id,
    semaphore
):

    async with semaphore:

        print(f"Processing {document_id}")

        await asyncio.sleep(2)

        return document_id


async def main():

    semaphore = asyncio.Semaphore(5)

    results = await asyncio.gather(

        *[

            process_document(
                document_id,
                semaphore
            )

            for document_id in range(20)
        ]
    )

    print(results)


asyncio.run(main())
```

Maximum concurrent operations: five.

Approximate completion time:

\[
\frac{20}{5}\times2=8\text{ seconds}
\]

### Important interview distinction

A semaphore does not limit how many tasks are created.

If you create one million tasks but use a semaphore of ten, you still have approximately one million scheduled task objects, most of which are waiting.

To solve that problem, use a bounded queue or bounded task submission.

---

## 21.61 Semaphore vs rate limiter vs queue

| Mechanism | Responsibility |
|---|---|
| Semaphore | Limit active operations |
| Rate limiter | Limit operations or tokens over time |
| Bounded queue | Limit waiting workload |
| Worker pool | Provide controlled processing capacity |

A production LLM application may require all four.

```text
Incoming Requests
        ↓
Bounded Queue
        ↓
Worker Pool
        ↓
RPM / TPM Rate Limiter
        ↓
Concurrency Control
        ↓
LLM Provider
```

For example, ten concurrent requests could still exceed a token-per-minute quota if every request contains a very large document.

---

# Part M: Task Cancellation and Timeouts

## 21.62 How do you cancel an asyncio task?

```python
import asyncio


async def long_operation():

    try:

        print("Operation started")

        await asyncio.sleep(30)

    finally:

        print("Cleaning up resources")


async def main():

    task = asyncio.create_task(
        long_operation()
    )

    await asyncio.sleep(2)

    task.cancel()

    try:

        await task

    except asyncio.CancelledError:

        print("Task cancelled")


asyncio.run(main())
```

Expected output:

```text
Operation started
Cleaning up resources
Task cancelled
```

Cancellation is cooperative. Python requests cancellation by injecting `CancelledError` into the task at an appropriate execution point.

A task executing blocking synchronous code may not respond immediately.

---

## 21.63 Why should you re-raise `CancelledError`?

```python
async def execute():

    try:

        await long_operation()

    except asyncio.CancelledError:

        print("Cancellation received")

        raise

    finally:

        release_resources()
```

Suppressing cancellation without a deliberate reason can interfere with timeouts, task groups and application shutdown.

In most application code, perform cleanup and then allow cancellation to propagate.

---

## 21.64 Implementing timeouts

### Using `asyncio.wait_for()`

```python
async def main():

    try:

        result = await asyncio.wait_for(

            long_operation(),

            timeout=5
        )

    except TimeoutError:

        print("Operation timed out")
```

If the timeout expires, `wait_for()` requests cancellation of the awaited task and waits for cancellation handling.

The actual duration can therefore exceed the configured timeout.

### Using `asyncio.timeout()`

```python
async def main():

    try:

        async with asyncio.timeout(5):

            await long_operation()

    except TimeoutError:

        print("Operation timed out")
```

The context manager is convenient when imposing a timeout on an entire asynchronous operation or group of operations.

---

## 21.65 What is `asyncio.shield()`?

`shield()` protects an awaitable from cancellation propagated through a particular awaiting operation.

```python
task = asyncio.create_task(
    important_operation()
)

try:

    await asyncio.shield(task)

except asyncio.CancelledError:

    print("Caller cancelled")
```

The outer caller can still receive cancellation, while the shielded task may continue.

### When is it useful?

Certain controlled cleanup or persistence operations may need protection from caller cancellation.

However, shielding does not make a task durable, protect it from process termination or automatically guarantee completion.

For critical business operations, use persistent job records, transactions and recoverable worker architecture.

---

## 21.66 Designing your Interact Stop button

A robust cancellation architecture could look like this:

```text
User Clicks Stop
        ↓
POST Cancellation API
        ↓
Validate User and Session
        ↓
Locate Execution Owner
        ↓
Signal Cancellation
        ↓
Cancel Async Task
        ↓
Close Upstream LLM Stream
        ↓
Persist Partial Response
        ↓
Update Session Status
        ↓
Release Resources
```

### In-memory cancellation registry

```python
RUNNING_TASKS = {}


async def execute_interact(session_id):

    task = asyncio.current_task()

    RUNNING_TASKS[session_id] = task

    try:

        return await process_interact(
            session_id
        )

    except asyncio.CancelledError:

        await record_stopped_session(
            session_id
        )

        raise

    finally:

        if RUNNING_TASKS.get(session_id) is task:

            RUNNING_TASKS.pop(
                session_id,
                None
            )
```

Cancellation function:

```python
def cancel_session(session_id):

    task = RUNNING_TASKS.get(
        session_id
    )

    if task is None:

        return False

    task.cancel()

    return True
```

### What happens with multiple FastAPI workers?

```text
Worker 1
RUNNING_TASKS = {session_A}

Worker 2
RUNNING_TASKS = {session_B}
```

If a cancellation request for `session_A` reaches Worker 2, its local dictionary cannot locate the task.

This is why a distributed application may require a shared cancellation signal, execution ownership tracking and appropriate worker coordination.

Redis can be used as part of that architecture.

Stopping the frontend stream alone does not guarantee that the upstream model operation has stopped.

---

# Part N: Producer-Consumer Architecture

## 21.67 What is the producer-consumer pattern?

The producer-consumer pattern separates the creation of work from its execution.

### Layman's example

A restaurant cashier receives customer orders.

Kitchen staff prepare the orders.

```text
Cashier
  ↓
Order Queue
  ↓
Kitchen Workers
```

The cashier is the producer.

The kitchen workers are consumers.

### AI engineering example

```text
Document Discovery
        ↓
Document Job Queue
        ↓
LLM Processing Workers
        ↓
Result Database
```

The producer discovers documents. Consumers process them.

The two operations can run independently at controlled speeds.

---

## 21.68 What is a thread-safe queue?

Python's `queue.Queue` provides a synchronized queue for communication between threads.

```python
from queue import Queue

from threading import Thread


queue = Queue(maxsize=10)


def worker():

    while True:

        item = queue.get()

        try:

            if item is None:

                return

            print("Processing:", item)

        finally:

            queue.task_done()
```

Start workers:

```python
workers = [

    Thread(target=worker)

    for _ in range(3)
]

for thread in workers:

    thread.start()
```

Submit work:

```python
for item in range(20):

    queue.put(item)
```

Wait for completion and stop workers:

```python
queue.join()

for _ in workers:

    queue.put(None)

for thread in workers:

    thread.join()
```

`None` acts as a sentinel value indicating that the worker should terminate.

---

## 21.69 What is `asyncio.Queue`?

`asyncio.Queue` supports communication between asynchronous tasks within an event loop.

```python
queue = asyncio.Queue(
    maxsize=100
)
```

Common methods:

| Method | Purpose |
|---|---|
| `await queue.put(item)` | Add an item, waiting if necessary |
| `await queue.get()` | Retrieve an item, waiting if necessary |
| `queue.task_done()` | Mark retrieved work as finished |
| `await queue.join()` | Wait for all queued work to be marked finished |
| `queue.qsize()` | Get current queue size |

The queue's unfinished-task counter is used by `join()`. It does not independently establish that an operation succeeded or that its result was durably saved.

---

## 21.70 What is backpressure?

Backpressure prevents producers from overwhelming consumers.

Suppose:

```text
Producer speed: 1,000 documents/sec

Consumer speed: 100 documents/sec
```

Without a capacity limit, the backlog grows by approximately 900 documents every second.

After one minute:

\[
900\times60=54,000
\]

Approximately 54,000 documents may be waiting in memory.

### Bounded queue solution

```python
queue = asyncio.Queue(
    maxsize=500
)
```

When the queue is full:

```python
await queue.put(document)
```

The producer suspends until capacity becomes available.

```text
Fast Producer
      ↓
Bounded Queue — FULL
      ↓
Producer Pauses
      ↓
Consumer Processes Item
      ↓
Queue Capacity Available
      ↓
Producer Resumes
```

Backpressure is fundamental to stable high-volume data processing.

---

# Part O: Practical Project — Concurrent Processing of One Million Documents

This is a particularly relevant exercise for your judicial data processing experience.

## 21.71 Problem statement

Design a Python application that processes one million document records without:

| Problem | Risk |
|---|---|
| Creating one million tasks simultaneously | Memory exhaustion |
| Overloading the LLM provider | Rate-limit failures |
| Losing successful results when one task fails | Unnecessary reprocessing |
| Blocking the event loop | Poor responsiveness |
| Ignoring cancellation | Resource wastage |
| Accumulating results indefinitely | Memory growth |

### Proposed architecture

```text
                   Document Source
                          ↓
                    Async Producer
                          ↓
                    Bounded Queue
                     (500 jobs)
                          ↓
       ┌──────────┬───────┼───────┬──────────┐
       ↓          ↓       ↓       ↓          ↓
    Worker 1   Worker 2  ...   Worker 9   Worker 10
       └──────────┴───────┼───────┴──────────┘
                          ↓
                     Rate Limiter
                          ↓
                     LLM Request
                          ↓
                    JSON Validation
                          ↓
                   Persist Each Result
```

---

## 21.72 Step 1: Define a document source

For demonstration, generate document IDs lazily.

```python
def generate_documents(total):

    for index in range(total):

        yield {

            "id": f"DOC_{index}",

            "text": f"Document content {index}"
        }
```

In production, this could be replaced by an S3 object listing, database cursor or incremental JSONL reader.

---

## 21.73 Step 2: Define the producer

```python
async def producer(
    queue,
    documents,
    worker_count
):

    for document in documents:

        await queue.put(document)

    for _ in range(worker_count):

        await queue.put(None)
```

The producer automatically waits when the bounded queue becomes full.

It also adds one termination sentinel per worker.

---

## 21.74 Step 3: Define the processing function

```python
import asyncio


async def analyze_document(document):

    # Simulated external API request.

    await asyncio.sleep(0.1)

    return {

        "document_id": document["id"],

        "status": "completed"
    }
```

The simulated delay represents an asynchronous LLM API request.

---

## 21.75 Step 4: Implement worker tasks

```python
async def worker(
    worker_id,
    queue
):

    while True:

        document = await queue.get()

        try:

            if document is None:

                return

            try:

                result = await analyze_document(
                    document
                )

                print(

                    f"Worker {worker_id}:",

                    result
                )

            except asyncio.CancelledError:

                raise

            except Exception as exc:

                print({

                    "document_id": document["id"],

                    "status": "failed",

                    "error": str(exc)
                })

        finally:

            queue.task_done()
```

For production, save results and failure records durably before acknowledging completed work.

---

## 21.76 Step 5: Assemble the pipeline

```python
async def main():

    worker_count = 10

    queue = asyncio.Queue(
        maxsize=500
    )

    documents = generate_documents(
        total=1000
    )

    async with asyncio.TaskGroup() as group:

        for worker_id in range(worker_count):

            group.create_task(

                worker(
                    worker_id,
                    queue
                )
            )

        group.create_task(

            producer(
                queue,
                documents,
                worker_count
            )
        )


if __name__ == "__main__":

    asyncio.run(main())
```

### Why is this efficient?

| Parameter | Configuration |
|---|---:|
| Potential input records | 1,000,000 |
| Active worker tasks | 10 |
| Maximum queued records | 500 |
| Producer tasks | 1 |
| Maximum active document operations | 10 |

Instead of creating one million asynchronous tasks, the application maintains ten long-lived worker tasks and a bounded queue.

Its memory consumption is primarily related to active and queued records, rather than the total dataset size.

However, this assumes the document source itself is lazy, individual document sizes are controlled and completed results are not retained indefinitely.

### Production improvements

The example uses an in-memory queue and simulated API calls. A real million-document system should add durable job storage, retries, token-aware rate limiting, database persistence, idempotency, failure classification and restart recovery.

For large PDFs, queue lightweight document identifiers instead of entire document contents whenever practical.

---

# Part P: Async Database Operations

## 21.77 What is an asynchronous database driver?

An asynchronous database driver allows a coroutine to wait for database responses without blocking the entire event loop.

### Example using asyncpg

```python
import asyncpg


async def get_document_count(pool):

    async with pool.acquire() as connection:

        count = await connection.fetchval(

            "SELECT COUNT(*) FROM documents"
        )

        return count
```

### Connection pooling

Instead of creating a new database connection for every request:

```text
Request
   ↓
Create Database Connection
   ↓
Execute Query
   ↓
Close Connection
```

A connection pool maintains reusable connections.

```text
Application
      ↓
Database Connection Pool
      │
      ├── Connection 1
      ├── Connection 2
      ├── Connection 3
      └── Connection 4
```

This reduces connection-establishment overhead and controls database concurrency.

---

## 21.78 SQLAlchemy AsyncSession

A simplified example:

```python
from sqlalchemy.ext.asyncio import (

    create_async_engine,

    async_sessionmaker
)


engine = create_async_engine(
    DATABASE_URL
)

AsyncSessionLocal = async_sessionmaker(
    engine,
    expire_on_commit=False
)
```

Database operation:

```python
from sqlalchemy import select


async def get_document(document_id):

    async with AsyncSessionLocal() as session:

        result = await session.execute(

            select(Document).where(

                Document.id == document_id
            )
        )

        return result.scalar_one_or_none()
```

### Can multiple concurrent tasks share the same AsyncSession?

Generally, no.

An `AsyncSession` is a stateful object representing a database transaction and related ORM state.

Avoid:

```python
await asyncio.gather(

    update_document_a(session),

    update_document_b(session)
)
```

Prefer separate sessions for independent concurrent operations.

```python
async def update_document(document_id):

    async with AsyncSessionLocal() as session:

        async with session.begin():

            await update_record(
                session,
                document_id
            )
```

Each task gets its own appropriately scoped session.

If operations must participate in one atomic transaction, coordinate them within that transaction instead of arbitrarily creating independent sessions.

---

## 21.79 What is the MissingGreenlet error?

This is particularly relevant because you encountered this error in your asynchronous SQLAlchemy implementation.

`MissingGreenlet` can occur when SQLAlchemy attempts asynchronous database I/O from a context where that I/O cannot properly be awaited.

A common cause is implicit ORM loading.

```python
document = await get_document(document_id)

print(document.related_records)
```

If `related_records` is an unloaded relationship, accessing it may attempt an implicit database query.

### Possible solutions

Use explicit asynchronous queries, eager loading, appropriately configured relationships or supported awaitable attribute mechanisms.

Example:

```python
from sqlalchemy.orm import selectinload


statement = (

    select(Document)

    .options(

        selectinload(
            Document.related_records
        )
    )

    .where(
        Document.id == document_id
    )
)
```

The related data is loaded explicitly as part of the asynchronous query process.

Using `AsyncSessionLocal` is important, but merely creating an asynchronous session does not automatically eliminate all implicit-I/O problems.

---

# Part Q: Distributed Concurrency and Background Workers

## 21.80 Why isn't asyncio enough for every workload?

Suppose your FastAPI application starts processing 100,000 documents using asyncio.

Halfway through, the server crashes or is restarted.

If all job information exists only in memory, unfinished work may be lost.

Asyncio provides execution concurrency. It does not automatically provide durable task execution.

For long-running business processes, you generally need persistent job coordination.

---

## 21.81 In-memory queue vs distributed queue

| In-memory queue | Distributed queue |
|---|---|
| Exists within one process | Accessible across workers or services |
| Fast local operations | Network communication required |
| Lost when process terminates | Can support persistence and recovery |
| Suitable for local task coordination | Suitable for durable distributed workloads |
| Example: `asyncio.Queue` | Example: AWS SQS, RabbitMQ, Redis Streams |

Durability guarantees depend on the selected queue system and its configuration.

---

## 21.82 What is Celery?

Celery is a distributed task-processing framework commonly used in Python applications.

### Architecture

```text
Django / FastAPI
       ↓
Submit Task
       ↓
Message Broker
       ↓
Celery Worker
       ↓
Execute Operation
       ↓
Optional Result Backend
```

| Component | Responsibility |
|---|---|
| Producer | Submits jobs |
| Broker | Transports task messages |
| Worker | Executes jobs |
| Result backend | Optionally stores task results |
| Scheduler | Submits recurring tasks |

### Suitable use cases

Long-running reports, bulk document extraction, scheduled business processing, email delivery and recoverable background tasks.

Celery tasks are not automatically equivalent to ordinary asyncio coroutines. Worker pool selection and asynchronous integration require appropriate implementation decisions.

---

## 21.83 What are Redis Streams consumer groups?

Redis Streams can store event records and support coordinated consumption by multiple consumers.

```text
                 Redis Stream
                      ↓
                Consumer Group
                      │
        ┌─────────────┼─────────────┐
        ↓             ↓             ↓
    Consumer A    Consumer B    Consumer C
```

Within a group, consumers normally divide newly delivered messages among themselves.

Important operations include:

| Operation | Purpose |
|---|---|
| `XADD` | Add a stream record |
| `XREADGROUP` | Read records through a consumer group |
| `XACK` | Acknowledge a processed record |
| `XPENDING` | Inspect pending unacknowledged records |
| `XAUTOCLAIM` | Claim eligible idle pending records |

If a consumer crashes before acknowledging a message, another consumer can recover the pending work according to the application's recovery policy.

This makes Redis Streams useful for event-driven and recoverable processing architectures, provided persistence, acknowledgements and retention are properly configured.

---

## 21.84 What is idempotency?

Idempotency means executing the same logical operation multiple times without producing unintended duplicate effects.

### Example

Suppose a worker processes:

```json
{
  "job_id": "JOB101",
  "document_id": "DOC101"
}
```

The LLM analysis is saved successfully.

But the worker crashes before acknowledging the queue message.

The message is delivered again.

Without idempotency:

```text
Analysis record created
        ↓
Worker crashes
        ↓
Message redelivered
        ↓
Duplicate analysis record created
```

With idempotency:

```text
Message redelivered
        ↓
Check stable operation identity
        ↓
Existing completed result found
        ↓
Avoid duplicate persistence
        ↓
Acknowledge message
```

### PostgreSQL example

```sql
CREATE UNIQUE INDEX unique_document_analysis
ON document_analysis (
    document_id,
    analysis_version
);
```

Then:

```sql
INSERT INTO document_analysis (
    document_id,
    analysis_version,
    result
)
VALUES (
    'DOC101',
    'v1',
    'Analysis result'
)
ON CONFLICT (
    document_id,
    analysis_version
)
DO NOTHING;
```

This prevents duplicate result rows for the specified logical operation.

However, it does not necessarily prevent duplicate LLM API calls before persistence. Preventing unnecessary external costs also requires job-claim coordination, checkpoints or provider-supported idempotency where available.

---

## 21.85 At-most-once vs at-least-once vs exactly-once

| Delivery semantics | Meaning |
|---|---|
| At-most-once | A message may be lost but is not intentionally redelivered |
| At-least-once | A message may be delivered more than once |
| Exactly-once | Each logical effect is applied once within a defined guarantee scope |

Many distributed job systems rely on at-least-once processing and application-level idempotency.

True end-to-end exactly-once behaviour across databases, queues and external LLM providers is difficult to guarantee.

**Interview answer:** I would generally design document processing around recoverable message delivery, durable job state and idempotent persistence rather than assuming messages will never be duplicated.

---

# Part R: Concurrency Across Multiple Servers

## 21.86 Local vs distributed semaphore

Suppose your FastAPI application has:

```text
4 worker processes

Semaphore limit: 10 per worker
```

What is the maximum application-level concurrency?

\[
4\times10=40
\]

Not ten.

Each process has its own semaphore.

If there are three application servers, each running four worker processes:

\[
3\times4\times10=120
\]

This is particularly important when multiple services share one LLM provider quota.

### Solution architecture

```text
Server 1 ──┐
Server 2 ──┼── Shared Rate-Limit Coordinator
Server 3 ──┘              ↓
                      LLM API
```

A centralized token-budget mechanism or shared job scheduler can coordinate request submission across workers.

Redis-backed atomic operations are one possible implementation.

---

## 21.87 Database concurrency control

Suppose two workers attempt to claim the same pending document job.

A normal read followed by an update can create a race condition.

PostgreSQL supports row-level locking and conditional updates.

### Example: Claim a pending job

```sql
WITH next_job AS (
    SELECT id
    FROM document_jobs
    WHERE status = 'pending'
    ORDER BY created_at
    FOR UPDATE SKIP LOCKED
    LIMIT 1
)
UPDATE document_jobs
SET status = 'processing'
FROM next_job
WHERE document_jobs.id = next_job.id
RETURNING document_jobs.*;
```

This allows competing transactions to claim available jobs while skipping rows locked by other transactions.

The claim transaction should be committed promptly. Do not hold the row lock throughout a long LLM API operation.

### Production considerations

A durable processing system should record job ownership, claim time, lease expiry, retry count and completion status.

A crashed worker's abandoned jobs should become eligible for recovery.

---

## 21.88 What is optimistic locking?

Optimistic locking assumes conflicts are relatively uncommon and detects them when updating data.

Suppose a document has:

```json
{
  "id": 101,
  "version": 5,
  "status": "processing"
}
```

Update:

```sql
UPDATE document_jobs
SET
    status = 'completed',
    version = version + 1
WHERE
    id = 101
    AND version = 5;
```

If another operation has already changed the version, the update affects zero rows.

The application can detect the conflict and decide how to proceed.

### Optimistic vs pessimistic locking

| Optimistic locking | Pessimistic locking |
|---|---|
| Detect conflicts during update | Lock resources before conflicting updates |
| Often uses version numbers | Often uses database row locks |
| Useful when contention is relatively low | Useful when conflicts need to be prevented during a critical operation |
| May require retry or conflict handling | May cause waiting or deadlocks |

This is relevant to coordinating batch polling, session cancellation and workflow status transitions.

---

# Part S: FastAPI and Concurrency

## 21.89 `def` vs `async def` in FastAPI

FastAPI supports both synchronous and asynchronous endpoint functions.

### Synchronous endpoint

```python
@app.get("/documents")
def get_documents():

    return fetch_documents_sync()
```

FastAPI typically executes synchronous path operation functions in an external thread pool.

### Asynchronous endpoint

```python
@app.get("/documents")
async def get_documents():

    return await fetch_documents_async()
```

The asynchronous endpoint executes through the event loop.

### Common mistake

```python
@app.get("/documents")
async def get_documents():

    return fetch_documents_sync()
```

Calling an ordinary blocking helper directly from an asynchronous endpoint can block the event loop.

FastAPI does not automatically offload every synchronous helper called inside an async function.

Use a suitable async library or explicitly offload the blocking operation.

---

## 21.90 FastAPI BackgroundTasks vs Celery vs Asyncio

| Feature | FastAPI BackgroundTasks | Asyncio task | Celery |
|---|---|---|---|
| Execution scope | Application process | Event loop | Distributed worker processes |
| Typical purpose | Small post-response operations | Concurrent application operations | Durable background workflows |
| Automatic persistence | No | No | Broker/configuration dependent |
| Automatic retries | Custom | Custom | Supported mechanisms |
| Restart recovery | Not inherently | Not inherently | Configurable |
| Suitable for large document processing | Generally not ideal | Suitable within controlled execution | Often suitable for distributed execution |

### Practical examples

Use asynchronous tasks for parallel retrieval operations needed to complete an API request.

Use small post-response tasks for noncritical application work.

Use a durable queue and dedicated workers for business-critical workflows that must survive server restarts.

---

# Part T: Practical AI Application — Parallel RAG Retrieval

Suppose your Interact application needs to retrieve information from five documents.

Sequential retrieval takes approximately 800 milliseconds per document.

\[
5\times800=4000\text{ ms}
\]

Approximately four seconds before LLM generation begins.

## 21.91 Concurrent retrieval

```python
async def retrieve_single_document(
    question,
    document_id,
    semaphore
):

    async with semaphore:

        return await retrieve_from_kb(

            question,

            document_id
        )
```

```python
async def retrieve_all_documents(
    question,
    document_ids
):

    semaphore = asyncio.Semaphore(5)

    results = await asyncio.gather(

        *[

            retrieve_single_document(

                question,

                document_id,

                semaphore
            )

            for document_id in document_ids
        ],

        return_exceptions=True
    )

    return results
```

Idealized retrieval time:

```text
Approximately 800 milliseconds
```

Actual performance depends on provider capacity, network latency, document variability and rate limits.

### Handling partial retrieval failure

If four documents succeed and one fails, the system should not silently generate a comparison claiming that all five documents were analyzed.

Instead, selectively retry the failed retrieval or explicitly communicate the missing evidence.

Concurrency optimization must preserve answer completeness and accuracy.

---

# Part U: Measuring Concurrency Performance

## 21.92 Benchmark sequential vs threaded vs asynchronous execution

The following example simulates I/O waiting.

```python
import asyncio
import time

from concurrent.futures import ThreadPoolExecutor


def sync_task(number):

    time.sleep(1)

    return number


async def async_task(number):

    await asyncio.sleep(1)

    return number
```

### Sequential benchmark

```python
started = time.perf_counter()

for number in range(10):

    sync_task(number)

print(
    "Sequential:",
    time.perf_counter() - started
)
```

### Threaded benchmark

```python
started = time.perf_counter()

with ThreadPoolExecutor(
    max_workers=10
) as executor:

    list(
        executor.map(
            sync_task,
            range(10)
        )
    )

print(
    "Threading:",
    time.perf_counter() - started
)
```

### Asyncio benchmark

```python
async def benchmark_async():

    started = time.perf_counter()

    await asyncio.gather(

        *[

            async_task(number)

            for number in range(10)
        ]
    )

    print(

        "Asyncio:",

        time.perf_counter() - started
    )


asyncio.run(benchmark_async())
```

### Expected approximate results

| Approach | Execution time |
|---|---:|
| Sequential | 10 seconds |
| Threading | 1 second |
| Asyncio | 1 second |

These are idealized expectations for simulated waiting operations, not measured production benchmarks.

For CPU-intensive pure-Python workloads, the results would differ.

---

## 21.93 How many workers should you use?

There is no universal answer.

### CPU-bound work

A reasonable starting point is to consider the number of available CPU cores.

```python
import os

print(os.cpu_count())
```

But actual optimal worker counts depend on physical cores, logical cores, CPU quotas, memory bandwidth and whether underlying libraries already use their own threads.

### I/O-bound work

Worker counts depend more heavily on external capacity.

| Factor | Impact |
|---|---|
| Provider RPM and TPM | Maximum permitted workload |
| Average request latency | Required in-flight concurrency |
| Available memory | Number of tasks that fit safely |
| Connection pool size | Concurrent database/HTTP capacity |
| CPU parsing cost | Local computational bottleneck |
| External server capacity | Sustainable request frequency |

### Example using Little's Law

Suppose your target throughput is 20 requests per second and the average request duration is two seconds.

\[
Concurrency \approx Throughput \times Latency
\]

\[
=20\times2=40
\]

Approximately 40 requests need to be active on average to sustain that throughput, assuming a stable system.

You would then verify whether provider quotas and application resources can support that concurrency.

---

## 21.94 Amdahl's Law

Amdahl's Law explains why increasing parallelism eventually produces diminishing returns.

Suppose 80% of an application's execution can be parallelized, while 20% must remain sequential.

\[
Speedup=\frac{1}{(1-P)+P/N}
\]

Where:

- \(P\) is the parallelizable proportion.
- \(N\) is the number of processing units.

With four workers:

\[
Speedup=\frac{1}{0.2+0.8/4}=2.5
\]

With infinitely many workers, the theoretical maximum speedup is:

\[
\frac{1}{0.2}=5
\]

Even unlimited processing capacity cannot eliminate the sequential portion of the workload.

This explains why increasing worker count alone does not solve every performance problem.

---

# Part V: Concurrency Architecture for Judicial Data Processing

Considering your existing judicial data ingestion plans, a suitable architecture could combine multiple concurrency mechanisms.

```text
                    PUBLIC DATA SOURCES
                             ↓
                Scheduled Discovery / Scraping
                             ↓
                  Async HTTP / Thread Pool
                             ↓
                         Raw S3
                             ↓
                 Metadata Normalization
                             ↓
                 CPU Workers Where Needed
                             ↓
                       Deduplication
                             ↓
                       Clean S3
                             ↓
                     Durable Job Queue
                             ↓
             ┌───────────────┼───────────────┐
             ↓               ↓               ↓
         OCR Workers    HTML Extraction    PDF Extraction
             └───────────────┼───────────────┘
                             ↓
                     Extracted Text
                             ↓
                  Token-Aware Job Routing
                             ↓
              Async LLM / Batch Processing
                             ↓
                       JSON Validation
                             ↓
                  Retry Failed Records Only
                             ↓
                   PostgreSQL / Clean S3
                             ↓
                       OpenSearch
                             ↓
                    Monitoring Dashboard
```

### Technology selection by stage

| Pipeline stage | Suggested concurrency mechanism |
|---|---|
| Data scraping | Asyncio or thread pool |
| S3 downloads | Async SDK or thread pool |
| Metadata normalization | Process pool if profiling confirms CPU bottleneck |
| Deduplication | Hashing, database constraints and partitioned processing |
| OCR | Dedicated CPU/GPU workers |
| LLM calls | Asyncio with rate and concurrency limits |
| Bulk LLM extraction | Provider batch inference |
| Database writes | Connection pooling and bounded bulk operations |
| Search indexing | Bounded bulk requests |
| Progress notification | Redis Streams and SSE |
| Task recovery | Durable queue and persistent job state |

This is a proposed execution architecture based on your project requirements, not a claim that every mechanism is already implemented in your application.

---

# Part W: Tricky Python Output-Based Interview Questions

## Question 1: Does async automatically provide concurrency?

```python
async def task():

    await asyncio.sleep(2)


async def main():

    await task()

    await task()

    await task()
```

**Answer:** Approximately six seconds.

The operations are awaited sequentially.

---

## Question 2: What happens with `gather()`?

```python
async def main():

    await asyncio.gather(

        task(),

        task(),

        task()
    )
```

**Answer:** Approximately two seconds, assuming each task only performs the specified asynchronous sleep.

---

## Question 3: What happens when using `time.sleep()`?

```python
async def task():

    time.sleep(2)


async def main():

    await asyncio.gather(

        task(),

        task(),

        task()
    )
```

**Answer:** Approximately six seconds.

The synchronous sleep blocks the event-loop thread.

---

## Question 4: Does a process share global variables?

```python
from multiprocessing import Process

counter = 0


def increment():

    global counter

    counter += 1


if __name__ == "__main__":

    process = Process(
        target=increment
    )

    process.start()
    process.join()

    print(counter)
```

**Output:**

```text
0
```

The child modifies its own process-local state, not the parent's ordinary global variable.

---

## Question 5: Can a coroutine be awaited twice?

```python
async def calculate():

    return 10


async def main():

    coroutine = calculate()

    print(await coroutine)

    print(await coroutine)
```

**Output:**

```text
10
RuntimeError: cannot reuse already awaited coroutine
```

A completed coroutine object cannot be reused like a stored result.

A completed `Task` can be awaited again to retrieve its outcome.

---

## Question 6: Does a semaphore of five guarantee only five tasks exist?

```python
semaphore = asyncio.Semaphore(5)

tasks = [

    asyncio.create_task(
        process_document(i, semaphore)
    )

    for i in range(1000000)
]
```

**Answer:** No.

One million task objects are created. The semaphore only limits how many tasks can hold its permit simultaneously.

---

## Question 7: Does the GIL prevent race conditions?

**Answer:** No.

The GIL protects aspects of interpreter execution. It does not guarantee that a multi-step application operation is atomic.

Use appropriate locks, atomic operations or database transactions.

---

## Question 8: Will cancelling `to_thread()` stop the underlying function?

**Answer:** Not necessarily.

The awaiting coroutine can be cancelled while the underlying synchronous thread operation continues executing.

---

## Question 9: What happens when you call an async function without awaiting it?

```python
async def execute():

    print("Executed")


execute()
```

**Answer:** The function body does not execute merely because the coroutine object was created.

If it is discarded without being awaited or scheduled, Python may emit a warning that the coroutine was never awaited.

---

## Question 10: Does `asyncio.gather()` return results in completion order?

**Answer:** No.

It returns results in the order of the supplied awaitables.

Use `asyncio.as_completed()` when completion order is required.

---

# Part X: Important Interview Questions and Answers

| Question | Interview-ready answer |
|---|---|
| **1. What is a process?** | A running program instance with its own virtual address space and resources. |
| **2. What is a thread?** | An execution unit within a process that shares process resources. |
| **3. What is concurrency?** | Managing multiple tasks whose execution overlaps in time. |
| **4. What is parallelism?** | Executing multiple operations simultaneously. |
| **5. What is an I/O-bound task?** | A task spending much of its time waiting for input or output operations. |
| **6. What is a CPU-bound task?** | A task primarily limited by computational capacity. |
| **7. What is the GIL?** | A lock that generally limits simultaneous Python-bytecode execution within conventional CPython interpreters. |
| **8. Why use multithreading for I/O?** | Threads can make progress while other threads wait for blocking operations. |
| **9. Why use multiprocessing for CPU work?** | Independent processes can execute pure-Python computations across multiple CPU cores. |
| **10. What is ThreadPoolExecutor?** | A managed pool of threads for executing submitted callables. |
| **11. What is ProcessPoolExecutor?** | A managed pool of processes for executing independent workloads. |
| **12. What is a Future?** | An object representing the eventual outcome of an operation. |
| **13. What is a race condition?** | Incorrect or unpredictable behaviour caused by concurrent execution ordering. |
| **14. What is a critical section?** | Code accessing shared resources that requires appropriate synchronization. |
| **15. What is a lock?** | A mechanism restricting concurrent access to protected resources. |
| **16. What is RLock?** | A reentrant lock that its owning thread can acquire repeatedly. |
| **17. What is a semaphore?** | A synchronization mechanism limiting simultaneous resource access. |
| **18. What is deadlock?** | Tasks becoming indefinitely blocked while waiting for one another's resources. |
| **19. What is livelock?** | Tasks remain active but fail to make useful progress. |
| **20. What is starvation?** | A task repeatedly fails to obtain sufficient execution resources. |
| **21. What is context switching?** | Suspending one execution unit and resuming another. |
| **22. What is asyncio?** | Python's standard framework for asynchronous concurrent programming. |
| **23. What is an event loop?** | A scheduler coordinating asynchronous tasks, timers and I/O events. |
| **24. What is a coroutine?** | An execution object capable of suspending and resuming. |
| **25. What is await?** | Syntax for waiting on an awaitable operation without necessarily blocking the event loop. |
| **26. What is create_task()?** | A function that schedules a coroutine on the running event loop. |
| **27. What is gather()?** | A mechanism for awaiting multiple operations concurrently and collecting their results. |
| **28. What is TaskGroup?** | A structured concurrency mechanism managing related asynchronous tasks. |
| **29. What is as_completed()?** | A mechanism for processing asynchronous results in completion order. |
| **30. What is to_thread()?** | An asyncio utility for executing blocking synchronous functions in a thread. |
| **31. What is backpressure?** | Controlling producers so that consumers are not overwhelmed. |
| **32. What is a bounded queue?** | A queue with a limited capacity for waiting work. |
| **33. What is connection pooling?** | Reusing a controlled collection of database or network connections. |
| **34. What is idempotency?** | Repeating a logical operation without unintended duplicate effects. |
| **35. What is structured concurrency?** | Managing concurrent tasks within explicit parent execution scopes. |
| **36. What is task cancellation?** | Requesting that an active task terminate and perform appropriate cleanup. |
| **37. Can asyncio execute CPU-heavy work in parallel automatically?** | No. CPU-heavy operations generally require appropriate native execution or separate processes. |
| **38. Is an asyncio queue durable?** | No. Its contents are ordinarily held in process memory. |
| **39. Can an AsyncSession be shared across concurrent tasks?** | Generally no. Independent concurrent operations should use appropriately scoped sessions. |
| **40. Does a semaphore enforce API RPM?** | No. It limits simultaneous operations, not operation frequency. |
| **41. What is a distributed task queue?** | Infrastructure coordinating job delivery and execution across independent workers. |
| **42. What is optimistic locking?** | Detecting concurrent update conflicts, often using version numbers. |
| **43. What is pessimistic locking?** | Locking resources before allowing conflicting operations. |
| **44. What is Little's Law?** | Average items in a stable system equal average arrival or completion rate multiplied by average time spent in the system. |
| **45. What is Amdahl's Law?** | A model describing how sequential work limits achievable parallel speedup. |

---

# Part Y: Scenario-Based Interview Questions

## Scenario 1: Process one million PDFs using an LLM

**Interviewer:**

> How would you design a Python system to process one million PDFs without exhausting memory?

**Suggested answer:**

I would separate document discovery, extraction, OCR, LLM execution and persistence into independent pipeline stages.

I would use lazy iteration and bounded queues instead of creating one task for every document simultaneously.

I/O-intensive operations would use asyncio or thread pools, while CPU-intensive operations could use process pools or optimized native libraries.

LLM requests would be controlled using concurrency limits, token-aware rate limiting and batch inference where appropriate.

I would also maintain durable job states, selective retries, idempotent result persistence and monitoring for processing throughput, failure rates and costs.

---

## Scenario 2: Your FastAPI application becomes unresponsive

I would investigate whether blocking operations are executing inside the event loop.

Potential causes include synchronous HTTP requests, `time.sleep()`, synchronous database operations or CPU-intensive document processing inside async endpoints.

I would replace blocking operations with asynchronous alternatives or offload them appropriately to thread or process executors.

I would also inspect connection-pool exhaustion, queue depth and event-loop latency.

---

## Scenario 3: Multiple users are calling Claude simultaneously

I would introduce shared model client lifecycle management, bounded execution concurrency and provider-specific RPM and TPM controls.

For a multi-worker deployment, rate limiting must be coordinated across processes rather than relying exclusively on local semaphores.

I would additionally implement timeouts, bounded retries, usage tracking and fair allocation of capacity between interactive and batch workloads.

---

## Scenario 4: Your scraper is slow despite using 50 workers

I would identify the actual bottleneck before increasing concurrency.

Possible causes include remote server response times, permitted request-rate constraints, connection-pool limits, CPU-intensive parsing, database write contention or excessive retries.

I would benchmark different worker counts and choose the configuration that maximizes successful processing throughput while respecting source restrictions.

---

## Scenario 5: A worker crashes after completing an LLM request

I would maintain persistent job state and use a durable queue supporting recovery of unfinished work.

If the task is redelivered, the application should check whether the logical processing result has already been persisted.

I would use stable job identifiers, uniqueness constraints and idempotent database operations to prevent duplicate records.

---

## Scenario 6: Two workers process the same document

I would investigate job-claim coordination and queue acknowledgement behaviour.

I would introduce atomic job claiming, stable document identifiers and uniqueness constraints for each document-analysis version.

For abandoned jobs, I would use a claim-expiry or recovery mechanism rather than allowing permanent processing locks.

---

## Scenario 7: An LLM request times out

I would distinguish application timeout, network timeout and provider-side processing state.

I would cancel the local awaitable where appropriate, close associated connections, classify the failure and retry only if permitted by the operation's retry policy.

I would avoid assuming that a timeout necessarily means the provider did not execute the request.

---

## Scenario 8: Your application supports both real-time and bulk AI processing

I would separate interactive workloads from long-running background workloads.

```text
Interactive Requests
        ↓
Low-Latency Queue
        ↓
Async Inference


Bulk Processing Requests
        ↓
Durable Batch Queue
        ↓
Background Workers / Batch API
```

This prevents large batch workloads from unnecessarily increasing interactive response latency.

Both execution paths would participate in shared provider quota coordination.

---

## Scenario 9: Your local AI application freezes while generating text

For OfflineLM, I would avoid running CPU/GPU inference directly on the user-interface thread.

I would use a dedicated runtime worker or inference sidecar, stream generated tokens back to the UI and provide controlled cancellation.

Model loading and unloading would be synchronized to prevent conflicts with active inference.

---

## Scenario 10: The interviewer asks which is better — multithreading, multiprocessing or asyncio

**Suggested answer:**

> There is no universally better approach. Asyncio is particularly useful for high-concurrency I/O operations when asynchronous libraries are available. Multithreading is useful for integrating blocking I/O libraries. Multiprocessing is appropriate for CPU-intensive pure-Python workloads that benefit from multicore execution.
>
> In a production AI application, I would often combine these approaches based on the bottlenecks of individual pipeline stages, while enforcing appropriate resource limits and reliable task management.

---

# Part Z: How to Explain Your Professional Experience

Your existing projects provide several strong opportunities to demonstrate practical concurrency knowledge.

| Your existing work | Relevant concurrency concept |
|---|---|
| `AsyncAnthropic` | Asynchronous network I/O |
| AWS Bedrock retrieval | Async SDK integration or thread offloading |
| FastAPI `StreamingResponse` | Async generators |
| Claude Message Batches | Asynchronous bulk execution |
| Interact narrative chunking | Bounded concurrent processing |
| Interact tabular cells | Independent asynchronous workloads |
| `RUNNING_INTERACT_TASKS` | Task lifecycle and cancellation |
| Redis Streams | Distributed event processing |
| SSE batch updates | Asynchronous progress delivery |
| Async SQLAlchemy | Non-blocking database access |
| `MissingGreenlet` troubleshooting | Async ORM execution boundaries |
| District court scraping | I/O concurrency |
| Judicial document ingestion | Producer-consumer architecture |
| OCR pipelines | CPU/GPU worker management |
| SQS-based case tracking | Distributed job execution |
| OfflineLM | Native inference and process isolation |

### Interview-ready explanation

> In my current role, I have worked with asynchronous Python to build LLM-powered applications using FastAPI, Anthropic Claude, AWS Bedrock, Redis and PostgreSQL.
>
> My experience includes asynchronous model streaming, concurrent document processing, batch execution, session management and cancellation handling.
>
> I understand the importance of distinguishing CPU-bound and I/O-bound workloads. For network-intensive operations such as LLM requests and document retrieval, asynchronous execution is appropriate, while computationally intensive processing may require native libraries or multiprocessing.
>
> For large-scale processing, I would use bounded producer-consumer pipelines, durable job queues, controlled concurrency and token-aware rate limiting.
>
> I also understand that concurrency introduces challenges such as race conditions, shared-state management, task cancellation and resource contention, which must be addressed through synchronization, database transactions and reliable execution-state management.

Distinguish between mechanisms you have already implemented and architecture improvements you are proposing.

---

# Revision Cheat Sheet

| Concept | Remember it as |
|---|---|
| Program | Stored instructions |
| Process | Running program instance |
| Thread | Execution unit inside a process |
| Concurrency | Multiple tasks making overlapping progress |
| Parallelism | Simultaneous execution |
| CPU-bound | Limited by computation |
| I/O-bound | Limited primarily by waiting |
| GIL | Conventional CPython interpreter execution lock |
| Thread pool | Reusable collection of worker threads |
| Process pool | Reusable collection of worker processes |
| Future | Eventual operation result |
| Race condition | Unsafe execution-order dependency |
| Critical section | Shared operation requiring protection |
| Lock | Exclusive resource access |
| RLock | Reentrant lock |
| Semaphore | Controlled concurrent capacity |
| Event | Signal between execution units |
| Condition | Wait for a shared-state condition |
| Barrier | Synchronization point |
| Deadlock | Tasks indefinitely waiting on resources |
| Livelock | Activity without useful progress |
| Starvation | Persistent lack of resources |
| Context switching | Switch between execution units |
| Asyncio | Asynchronous concurrency framework |
| Event loop | Asynchronous task scheduler |
| Coroutine | Suspendable execution |
| Task | Scheduled coroutine |
| `await` | Wait for an awaitable |
| `gather()` | Concurrent execution with ordered results |
| `as_completed()` | Results in completion order |
| `wait()` | Control completion conditions |
| `TaskGroup` | Structured concurrency |
| `to_thread()` | Offload synchronous function to thread |
| `run_in_executor()` | Delegate execution to an executor |
| Cancellation | Request controlled termination |
| Timeout | Bound waiting duration |
| Backpressure | Prevent workload overload |
| Producer | Creates jobs |
| Consumer | Executes jobs |
| Bounded queue | Limits waiting workload |
| Connection pool | Reuses external connections |
| Idempotency | Safe repeated logical execution |
| Distributed queue | Coordinates work across servers |
| Optimistic locking | Detect update conflicts |
| Pessimistic locking | Prevent conflicting resource access |
| Little's Law | Concurrency relates to throughput and duration |
| Amdahl's Law | Sequential work limits parallel speedup |

---

# What should you prioritize for this interview?

| Concept | Priority |
|---|---|
| Concurrency vs parallelism | Very High |
| CPU-bound vs I/O-bound | Very High |
| GIL | Very High |
| Threading vs multiprocessing vs asyncio | Very High |
| Event loop internal working | Very High |
| Coroutines, tasks and futures | Very High |
| `asyncio.gather()` | Very High |
| `asyncio.TaskGroup` | Very High |
| `asyncio.as_completed()` | Very High |
| Blocking vs non-blocking operations | Very High |
| `asyncio.to_thread()` | Very High |
| Semaphores and rate limiting | Very High |
| Race conditions | Very High |
| Task cancellation | Very High |
| Producer-consumer architecture | Very High |
| Bounded queues and backpressure | Very High |
| Concurrent LLM processing | Very High |
| FastAPI concurrency | Very High |
| Async SQLAlchemy | Very High |
| Distributed workers | Very High |
| ThreadPoolExecutor | High |
| ProcessPoolExecutor | High |
| Deadlocks | High |
| Connection pooling | High |
| Idempotency | High |
| Redis Streams consumer groups | High |
| Multiprocessing shared memory | Medium to High |
| Optimistic and pessimistic locking | High |
| Little's Law | Medium |
| Amdahl's Law | Medium |

The code examples are educational and have not been independently executed here. Performance estimates are illustrative, and external integrations require actual SDK configuration and production safeguards.

---

## The most important takeaway

Memorize this decision-making framework:

```text
Is the operation I/O-bound?
        │
        ├── Async library available?
        │       ├── Yes → Asyncio
        │       └── No  → Thread Pool
        │
        └── CPU-intensive?
                ├── Pure Python → Process Pool
                └── Native numerical work → Optimized Runtime


Does the task need restart recovery?
        │
        └── Yes → Durable Queue + Workers


Are there too many pending tasks?
        │
        └── Yes → Bounded Queue + Backpressure


Are external APIs being overloaded?
        │
        └── Yes → Rate Limiter + Semaphore


Is shared state being modified?
        │
        └── Yes → Synchronization / Transactions
```

**A strong AI Engineer should know not only how to execute multiple tasks concurrently, but also how to control, monitor, cancel, recover and safely scale those tasks.**

---

# Preparation Progress: 21/48 Topics (43.75%)

| Phase | Completed | Progress |
|---|---:|---:|
| Phase 1: AI and Automation | 17/17 | ✅ 100% |
| Phase 2: Python Development | 4/17 | 23.53% |
| Phase 3: Dashboard and MIS Development | 0/14 | 0% |
| **Overall** | **21/48** | **43.75%** |

`█████████░░░░░░░░░░░` **43.75%**

---

# Next: Topic 22 — NumPy and Numerical Computing

We will now move towards Python data analysis, which is particularly important for the dashboard, automation and MIS reporting responsibilities of your target job role.

The next topic covers:

- NumPy fundamentals and internal working.
- Python lists vs NumPy arrays.
- Why NumPy is faster than ordinary Python loops.
- Arrays, dimensions, shape, size and dtype.
- Memory layout, strides and contiguous arrays.
- Indexing, slicing and Boolean masking.
- Broadcasting and vectorization.
- Views vs copies.
- Reshaping, flattening and transposing.
- Axis 0 vs Axis 1.
- Aggregation and statistical operations.
- Matrix multiplication and dot products.
- Linear algebra fundamentals.
- Random number generation.
- Handling NaN and missing numerical values.
- Numerical precision.
- Cosine similarity and embedding calculations.
- NumPy performance optimization.
- Business data analysis using NumPy.
- Practical coding exercises and interview questions.

This will establish the numerical computing foundation required for **Pandas, machine learning, business analytics and automated MIS reporting**.