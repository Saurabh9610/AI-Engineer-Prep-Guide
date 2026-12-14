# **Topic 33: Python Performance Optimization and Memory Management**

This topic is particularly important for your AI Engineer interview because your projects involve millions of judicial documents, large PDFs, OCR, concurrent LLM requests, PostgreSQL, Redis and local LLM inference.

An interviewer may ask you:

- How would you process a 20 GB file on a machine with 8 GB RAM?
- Why is your Python application consuming excessive memory?
- How would you optimize a slow AI pipeline?
- How would you reduce LLM latency and inference costs?
- How would you identify whether your bottleneck is CPU, GPU, memory, database or network?

In this topic, we will learn how to identify, measure and resolve these problems.

# **Part A: Performance Engineering Fundamentals**

## **33.1 What is performance optimization?**

Performance optimization means improving an application's execution speed, throughput, memory consumption or resource efficiency without compromising its required correctness.

| Metric            | Meaning                                              |
| ----------------- | ---------------------------------------------------- |
| Latency           | Time required to complete an operation               |
| Throughput        | Number of operations completed per unit of time      |
| CPU utilization   | Amount of CPU capacity being used                    |
| GPU utilization   | Amount of GPU processing capacity being used         |
| Memory footprint  | Amount of memory occupied                            |
| Network bandwidth | Data transferred per unit of time                    |
| Disk I/O          | Storage read and write activity                      |
| Scalability       | Ability to handle increasing workloads               |
| Cost efficiency   | Resources or money consumed per successful operation |

### **Latency vs throughput**

Suppose two AI processing systems have the following performance.

**System A**

Single worker

# **2 sec**

Latency per document

# **30 docs/min**

Throughput

**System B**

10 concurrent workers

# **5 sec**

Latency per document

# **120 docs/min**

Throughput

System A processes an individual document faster, but System B processes more documents overall under the assumed steady workload.

For interactive AI applications, latency is particularly important. For historical judicial data processing, throughput and cost per document may matter more.

## **33.2 The correct optimization process**

1

**Measure**

Establish baseline performance

2

**Profile**

Identify CPU, memory, network and database bottlenecks

3

**Optimize**

Improve the most expensive operations first

4

**Benchmark**

Compare results under equivalent conditions

5

**Validate**

Confirm correctness has not changed

6

**Monitor**

Detect performance regressions

**Never optimize based purely on assumptions. Measure first.**

# **Part B: Time and Space Complexity**

## **33.3 What is time complexity?**

Time complexity describes how an algorithm's computational work grows as the input size increases.

Big O notation commonly describes an asymptotic upper bound on that growth.

| Complexity | Name         | Example                                          |
| ---------- | ------------ | ------------------------------------------------ |
| O(1)       | Constant     | Access a list element by index                   |
| O(log n)   | Logarithmic  | Binary search                                    |
| O(n)       | Linear       | Scan a list                                      |
| O(n log n) | Linearithmic | Efficient comparison sorting                     |
| O(n²)      | Quadratic    | Compare every document with every other document |
| O(n³)      | Cubic        | Naive square matrix multiplication               |
| O(2ⁿ)      | Exponential  | Enumerate all subsets                            |
| O(n!)      | Factorial    | Enumerate all permutations                       |

### **How algorithms scale**

O(n²)

O(n log n)

O(n)

O(log n)

Illustrative operation counts. Actual execution time depends on implementation and hardware.

## **33.4 Example: Optimize document deduplication**

Suppose you have one million document identifiers.

### **Inefficient approach — O(n²)**

```
unique = []for document_id in document_ids:    if document_id not in unique:        unique.append(document_id)
```

Every membership check may scan the existing list.

### **Optimized approach — Expected O(n)**

```
seen = set()unique = []for document_id in document_ids:    if document_id not in seen:        seen.add(document_id)        unique.append(document_id)
```

Set membership is typically O(1) on average.

Alternatively:

```
unique = list(dict.fromkeys(document_ids))
```

For one million distinct identifiers, the inefficient implementation can perform approximately 500 billion membership comparisons.

The set-based implementation requires approximately one million membership checks and one million insertions, assuming ordinary hash-table behaviour.

This is why algorithm selection often produces much larger improvements than minor Python syntax changes.

## **33.5 What is space complexity?**

Space complexity describes how memory requirements grow with the input size.

```
def calculate_total(values):    total = 0    for value in values:        total += value    return total
```

Auxiliary space complexity: O(1), assuming fixed-size numerical representations.

Compare:

```
def calculate_squares(values):    return [        value ** 2        for value in values    ]
```

Auxiliary output space: O(n).

### **Time-space trade-off**

Sometimes using additional memory improves execution speed.

| Technique               | Additional memory           | Benefit                     |
| ----------------------- | --------------------------- | --------------------------- |
| Set-based deduplication | Hash table                  | Faster membership checks    |
| Database indexes        | Index storage               | Faster queries              |
| LRU cache               | Cached results              | Avoid repeated calculations |
| KV cache                | Attention key/value tensors | Faster LLM decoding         |
| Precomputed summaries   | Aggregated records          | Faster dashboard loading    |

Optimization does not always mean minimizing both time and memory simultaneously.

## **33.6 Python data structure complexity**

| Operation            | List           | Set          | Dictionary            |
| -------------------- | -------------- | ------------ | --------------------- |
| Membership lookup    | O(n)           | O(1) average | O(1) average for keys |
| Append               | O(1) amortized | —            | —                     |
| Insert at beginning  | O(n)           | —            | —                     |
| Add key or element   | —              | O(1) average | O(1) average          |
| Index access         | O(1)           | —            | Key-based lookup      |
| Remove first element | O(n)           | —            | —                     |

For queue-like operations, prefer `collections.deque`.

```
from collections import dequequeue = deque()queue.append("DOC101")queue.append("DOC102")document = queue.popleft()
```

`popleft()` is O(1), unlike removing the first element of an ordinary Python list.

# **Part C: Python Internal Working and Memory Management**

## **33.7 How does Python store objects?**

Consider:

```
a = [10, 20, 30]b = a
```

Python does not create two independent lists.

Both names reference the same list object.

Therefore:

```
b.append(40)print(a)
```

Output:

```
[10, 20, 30, 40]
```

Python variables are names referencing objects.

## **33.8 Stack vs heap memory**

| Stack and execution frames                    | Heap                                                    |
| --------------------------------------------- | ------------------------------------------------------- |
| Associated with function execution            | Contains dynamically allocated objects                  |
| Tracks execution context and local references | Stores objects such as lists and dictionaries           |
| Managed through execution lifecycle           | Managed through Python and underlying memory allocators |

The exact internal representation depends on the Python implementation and version.

In CPython, objects are generally allocated in heap-managed memory, while execution frames track the information required to execute functions.

## **33.9 Reference counting**

CPython uses reference counting as an important part of its memory-management mechanism.

```
import sysa = [1, 2, 3]b = aprint(sys.getrefcount(a))
```

The list has multiple references.

Note that `sys.getrefcount()` itself introduces a temporary reference, and exact values can vary.

When an ordinary object's reference count reaches zero, CPython can usually deallocate it immediately.

```
del a
```

This removes the name `a`, but does not necessarily delete the underlying list because `b` still references it.

## **33.10 What is garbage collection?**

Garbage collection automatically identifies and reclaims certain objects that are no longer reachable.

Reference counting alone cannot always handle circular references.

```
a = []b = []a.append(b)b.append(a)del adel b
```

The two lists still reference each other even after the external names are removed.

CPython's cyclic garbage collector helps detect and reclaim unreachable reference cycles.

```
import gccollected = gc.collect()print(collected)
```

Manually calling `gc.collect()` repeatedly is not a universal memory optimization technique. It can introduce unnecessary processing overhead.

## **33.11 Does deleting an object immediately reduce RAM usage?**

Not necessarily.

```
data = [0] * 10_000_000del data
```

Python may reclaim the object while the underlying memory allocator retains memory for future allocations.

Consequently, operating-system process memory measurements may not immediately decrease.

Distinguish between:

| Concept             | Meaning                                                |
| ------------------- | ------------------------------------------------------ |
| Object deallocation | Python object no longer occupies active object storage |
| Allocator reuse     | Memory retained for subsequent allocations             |
| RSS reduction       | Memory released from the process's resident footprint  |
| Memory leak         | Memory remains unnecessarily retained over time        |

High RSS alone does not prove that an application has a memory leak.

# **Part D: Memory Leaks and Memory Optimization**

## **33.12 What is a memory leak?**

A memory leak occurs when memory remains unnecessarily occupied because resources or objects are not properly released.

In Python, a common problem is retaining references to objects that are no longer needed.

### **Example from an AI application**

```
response_history = []async def analyze_document(document):    result = await call_llm(document)    response_history.append(result)    return result
```

Every completed response remains in the global list.

If one response occupies approximately 100 KB and the application processes 100,000 responses:

\\[ 100000\times100\text{ KB}=10\text{ GB} \\]

This excludes additional Python object overhead.

## **33.13 Common causes of Python memory leaks**

| Cause                        | Example                                   |
| ---------------------------- | ----------------------------------------- |
| Unbounded global collections | Store every completed LLM response        |
| Unbounded caches             | Cache every document permanently          |
| Unclosed resources           | Files, connections and response objects   |
| Retained tasks               | Completed asyncio tasks remain registered |
| Accumulated results          | Store every batch response in memory      |
| Unbounded queues             | Producers overwhelm consumers             |
| Retained exception objects   | Tracebacks retain execution frames        |
| Native library allocations   | OCR or inference resources not released   |
| Event subscriptions          | Listeners remain registered after use     |

## **33.14 Memory leak example from your Interact architecture**

Consider your `RUNNING_INTERACT_TASKS` registry.

```
RUNNING_INTERACT_TASKS = {}async def interact(session_id):    cancel_event = asyncio.Event()    RUNNING_INTERACT_TASKS[session_id] = cancel_event    await process_session(session_id)
```

If the session finishes but its entry is never removed, the registry continuously grows.

### **Improved implementation**

```
import asyncioRUNNING_INTERACT_TASKS = {}async def interact(session_id):    cancel_event = asyncio.Event()    RUNNING_INTERACT_TASKS[session_id] = cancel_event    try:        await process_session(            session_id,            cancel_event        )    finally:        if RUNNING_INTERACT_TASKS.get(            session_id        ) is cancel_event:            RUNNING_INTERACT_TASKS.pop(                session_id,                None            )
```

The identity check helps avoid deleting a newer registry entry belonging to the same session ID.

For distributed workers, this registry must not be treated as shared or durable state.

## **33.15 Shallow copy vs deep copy**

```
import copyoriginal = {    "documents": ["DOC101", "DOC102"]}shallow = copy.copy(original)deep = copy.deepcopy(original)
```

| Operation    | Behaviour                                             |
| ------------ | ----------------------------------------------------- |
| Assignment   | References the same object                            |
| Shallow copy | Copies the outer object; nested objects may be shared |
| Deep copy    | Recursively copies supported nested objects           |

Unnecessary deep copies of large documents or DataFrames can consume substantial memory.

```
copied_document = copy.deepcopy(large_document)
```

Before copying, determine whether independent mutable state is actually required.

## **33.16&#x20;**`__slots__`**&#x20;for memory-efficient objects**

Ordinary Python class instances commonly maintain an instance dictionary.

For applications creating millions of small objects, `__slots__` can reduce per-instance memory overhead.

```
class Document:    __slots__ = (        "document_id",        "court",        "year"    )    def __init__(self, document_id, court, year):        self.document_id = document_id        self.court = court        self.year = year
```

Using dataclasses:

```
from dataclasses import dataclass@dataclass(slots=True)class Document:    document_id: str    court: str    year: int
```

This can be useful when representing large collections of judicial metadata records.

However, the savings depend on object structure, and slots restrict ordinary dynamic attribute creation.

# **Part E: Performance Profiling**

## **33.17 What is profiling?**

Profiling measures how an application spends its execution time and resources.

Suppose your judicial processing pipeline takes 100 seconds per representative batch.

### **Example pipeline performance breakdown**

Download

10s

PDF parsing

5s

OCR

40s

LLM inference

35s

Validation

7s

Database writes

3s

OCR and inference account for 75% of execution time in this illustrative sequential workload.

Optimizing database writes by 50% saves only 1.5 seconds.

Optimizing OCR by 50% saves 20 seconds.

Focus on the measured bottleneck.

## **33.18 Important Python profiling tools**

| Tool                  | Purpose                              |
| --------------------- | ------------------------------------ |
| `time.perf_counter()` | Measure elapsed time                 |
| `timeit`              | Benchmark small code snippets        |
| `cProfile`            | Function-level execution profiling   |
| `pstats`              | Analyze profiling results            |
| `tracemalloc`         | Track Python memory allocations      |
| `psutil`              | Monitor process and system resources |
| `line_profiler`       | Line-level execution profiling       |
| py-spy                | Sampling profiler                    |
| Scalene               | CPU and memory profiling             |
| Memray                | Memory allocation profiling          |
| SnakeViz              | Visualize profiling results          |

## **33.19 Measure execution time using&#x20;**`perf_counter()`

```
import timestart = time.perf_counter()result = sum(range(1_000_000))end = time.perf_counter()print(    f"Execution time: {end - start:.6f}s")
```

`perf_counter()` is suitable for measuring elapsed durations because it uses a high-resolution monotonic performance clock.

### **Reusable timing decorator**

```
import timefrom functools import wrapsdef measure_time(func):    @wraps(func)    def wrapper(*args, **kwargs):        start = time.perf_counter()        try:            return func(*args, **kwargs)        finally:            elapsed = time.perf_counter() - start            print(                f"{func.__name__}: {elapsed:.4f}s"            )    return wrapper
```

Usage:

```
@measure_timedef process_documents():    return sum(range(1_000_000))process_documents()
```

For asynchronous functions, the decorator must await the coroutine to measure its execution rather than merely measuring coroutine creation.

## **33.20 Benchmark small operations using&#x20;**`timeit`

```
import timeitlist_time = timeit.timeit(    "99999 in values",    setup="values = list(range(100000))",    number=1000)set_time = timeit.timeit(    "99999 in values",    setup="values = set(range(100000))",    number=1000)print("List:", list_time)print("Set:", set_time)
```

This compares repeated list and set membership operations.

The setup phase is excluded from the measured operations. If your application constructs a set for every lookup, its construction cost must also be considered.

## **33.21 What is cProfile?**

`cProfile` measures function calls and execution time.

```
python -m cProfile -s cumulative main.py
```

Alternatively:

```
import cProfileimport pstatsprofiler = cProfile.Profile()profiler.enable()process_documents()profiler.disable()stats = pstats.Stats(profiler)stats.sort_stats("cumulative")stats.print_stats(20)
```

### **Understanding cProfile output**

| Column                      | Meaning                                                     |
| --------------------------- | ----------------------------------------------------------- |
| `ncalls`                    | Number of function calls                                    |
| `tottime`                   | Time spent directly inside the function, excluding subcalls |
| `percall`                   | Time per call according to the corresponding time column    |
| `cumtime`                   | Time spent inside the function including subcalls           |
| `filename:lineno(function)` | Source location                                             |

Suppose a report shows:

| Function            | Calls | Total time | Cumulative time |
| ------------------- | ----- | ---------- | --------------- |
| `process_documents` | 1     | 0.1s       | 100s            |
| `run_ocr`           | 500   | 2s         | 40s             |
| `call_llm`          | 500   | 1s         | 35s             |
| `validate_result`   | 500   | 7s         | 7s              |

`process_documents()` has the highest cumulative time because it coordinates other operations.

You should investigate expensive child operations rather than automatically optimizing the parent function.

These timings are illustrative. Profiling itself also adds some overhead.

# **Part F: Memory Profiling**

## **33.22 What is tracemalloc?**

`tracemalloc` is a built-in Python module for tracing Python memory allocations.

```
import tracemalloctracemalloc.start()data = [    str(i)    for i in range(1_000_000)]current, peak = tracemalloc.get_traced_memory()print(    f"Current: {current / 1024**2:.2f} MiB")print(    f"Peak: {peak / 1024**2:.2f} MiB")tracemalloc.stop()
```

| Metric         | Meaning                                              |
| -------------- | ---------------------------------------------------- |
| Current memory | Currently traced allocations                         |
| Peak memory    | Highest traced allocation total since tracking began |

`tracemalloc` does not necessarily capture every allocation made by native libraries, GPU runtimes or external subprocesses.

## **33.23 Identify growing allocations**

```
import tracemalloctracemalloc.start()before = tracemalloc.take_snapshot()process_documents()after = tracemalloc.take_snapshot()differences = after.compare_to(    before,    "lineno")for stat in differences[:10]:    print(stat)
```

This shows which source locations increased their traced memory allocations.

For a suspected leak, take snapshots across multiple repeated processing cycles rather than relying on one isolated measurement.

## **33.24 What is psutil?**

`psutil` provides information about system and process resource usage.

```
pip install psutil
```

```
import osimport psutilprocess = psutil.Process(os.getpid())memory = process.memory_info()print(    "RSS:",    memory.rss / 1024**2,    "MiB")print(    "VMS:",    memory.vms / 1024**2,    "MiB")print(    "CPU:",    process.cpu_percent(interval=1))
```

### **RSS vs VMS vs USS**

| Metric | Meaning                                                |
| ------ | ------------------------------------------------------ |
| RSS    | Resident physical memory associated with the process   |
| VMS    | Virtual memory address-space usage                     |
| USS    | Memory unique to the process                           |
| PSS    | Shared memory proportionally allocated among processes |

VMS can be large without indicating equivalent physical RAM consumption.

For multiprocess OCR workers, RSS values can include shared memory, so simply adding their RSS values can overestimate unique memory consumption.

## **33.25 Useful Linux monitoring commands**

These are especially relevant to your Ubuntu and EC2 environments.

| Command               | Purpose                               |
| --------------------- | ------------------------------------- |
| `free -h`             | System memory and swap                |
| `top`                 | Live CPU and memory monitoring        |
| `htop`                | Interactive process monitoring        |
| `ps aux --sort=-%mem` | Processes sorted by memory usage      |
| `vmstat 1`            | CPU, memory, swap and system activity |
| `iostat -xz 1`        | Storage I/O statistics                |
| `du -sh folder/`      | Folder disk usage                     |
| `df -h`               | Filesystem capacity                   |
| `lsof`                | Open files and related resources      |
| `nvidia-smi`          | NVIDIA GPU memory and utilization     |

### **Diagnose the bottleneck**

| Observation                       | Possible explanation                            |
| --------------------------------- | ----------------------------------------------- |
| High CPU, low network usage       | CPU-intensive parsing or OCR                    |
| Low CPU, long external requests   | Network or provider bottleneck                  |
| High swap activity                | Memory pressure                                 |
| High disk latency                 | Storage I/O bottleneck                          |
| Growing connection pool wait time | Database capacity or session-management problem |
| High GPU memory, low GPU compute  | Model loading or memory-bandwidth limitation    |
| Increasing memory after every job | Retained objects or allocator behaviour         |

These observations are starting points for investigation, not definitive diagnoses.

# **Part G: Efficient Python Code**

## **33.26 Generators vs lists**

Suppose you need to process one million documents.

### **Memory-intensive approach**

```
documents = [    load_document(document_id)    for document_id in document_ids]for document in documents:    process(document)
```

All loaded documents are retained before processing begins.

### **Memory-efficient approach**

```
def load_documents(document_ids):    for document_id in document_ids:        yield load_document(document_id)for document in load_documents(document_ids):    process(document)
```

### **List vs generator memory behaviour**

Conceptual comparison assuming each generated document is processed and released before loading the next.

Generators do not guarantee constant total memory if downstream code accumulates results.

## **33.27 Efficient string concatenation**

Less efficient for many repeated concatenations:

```
result = ""for paragraph in paragraphs:    result += paragraph
```

Preferred for a collection of strings:

```
result = "\n".join(paragraphs)
```

For incremental output:

```
with open("extracted.txt", "w") as file:    for paragraph in paragraphs:        file.write(paragraph)        file.write("\n")
```

Repeated string concatenation can create intermediate allocations, although CPython optimizes some patterns.

For extremely large outputs, writing incrementally may be better than constructing one enormous string.

## **33.28 List comprehension vs ordinary loops**

```
result = []for number in range(1000):    result.append(number * 2)
```

Alternative:

```
result = [    number * 2    for number in range(1000)]
```

List comprehensions are often concise and efficient.

But choosing a better algorithm is generally more important than replacing every ordinary loop with a comprehension.

## **33.29 Batch processing**

Instead of loading one million records simultaneously, process controlled batches.

```
from itertools import islicedef batches(iterable, batch_size):    if batch_size <= 0:        raise ValueError(            "batch_size must be positive"        )    iterator = iter(iterable)    while batch := list(        islice(iterator, batch_size)    ):        yield batch
```

Usage:

```
for batch in batches(document_ids, 100):    process_batch(batch)
```

Batch processing balances memory usage against per-operation overhead.

This is directly relevant to your Interact tabular and narrative batch-processing mechanisms.

# **Part H: NumPy and Pandas Optimization**

## **33.30 What is vectorization?**

Vectorization performs operations over arrays using optimized implementations rather than explicit Python loops.

### **Ordinary Python**

```
profits = []for revenue, expense in zip(    revenues,    expenses):    profits.append(        revenue - expense    )
```

### **NumPy**

```
import numpy as nprevenues = np.array(revenues)expenses = np.array(expenses)profits = revenues - expenses
```

NumPy performs suitable numerical operations through optimized native implementations, reducing Python interpreter overhead.

### **Pandas example**

Less efficient:

```
df["profit"] = df.apply(    lambda row:        row["revenue"] - row["expenses"],    axis=1)
```

Better:

```
df["profit"] = (    df["revenue"]    - df["expenses"])
```

Both calculate the same metric, but the second uses vectorized column operations.

## **33.31 Does&#x20;**`np.vectorize()`**&#x20;improve performance?**

Not necessarily.

```
vectorized_function = np.vectorize(    python_function)
```

`np.vectorize()` primarily provides convenient array-oriented syntax. It generally still invokes the underlying Python function repeatedly.

True performance improvements commonly come from native NumPy operations, compiled numerical kernels or suitable JIT compilation.

## **33.32 Optimize Pandas data types**

Suppose a DataFrame contains millions of judicial records.

```
print(    df.memory_usage(        deep=True    ))
```

Inspect total memory:

```
memory_mb = (    df.memory_usage(        deep=True    ).sum()    / 1024**2)print(memory_mb)
```

### **Convert repetitive strings to categories**

```
df["court"] = df["court"].astype(    "category")df["status"] = df["status"].astype(    "category")
```

This is particularly useful when a column contains many repeated values.

For example, ten million records may contain only 25 distinct court categories.

Categorical encoding stores category identifiers instead of maintaining an ordinary string representation for every row.

### **Numerical downcasting**

```
df["year"] = pd.to_numeric(    df["year"],    downcast="integer")
```

Always verify that the selected data type can represent the required values and precision.

Do not downcast financial amounts or scientific values without considering precision requirements.

## **33.33 Data type memory comparison**

Suppose you have 100 million numerical values.

float64 / int64

**800 MB**

float32 / int32

**400 MB**

float16 / int16

**200 MB**

int8

**100 MB**

Raw contiguous array storage in decimal MB, excluding additional metadata and object overhead.

Selecting a suitable numerical representation can substantially reduce memory consumption.

This same principle applies to LLM weight quantization and embedding storage.

## **33.34 Process only required columns**

Less efficient:

```
df = pd.read_parquet(    "judgments.parquet")
```

If you only need court names and judgment years:

```
df = pd.read_parquet(    "judgments.parquet",    columns=[        "court",        "year"    ])
```

Parquet's column-oriented representation allows compatible readers to avoid decoding unnecessary columns.

This is relevant to your work with the approximately 3 GB Allahabad High Court Parquet dataset.

## **33.35 Pandas vs Polars vs DuckDB vs Dask**

| Technology | Best suited for                                          |
| ---------- | -------------------------------------------------------- |
| Pandas     | General-purpose in-memory data analysis                  |
| NumPy      | Numerical array computation                              |
| Polars     | Optimized column-oriented DataFrame processing           |
| DuckDB     | Analytical SQL over files and structured datasets        |
| Dask       | Partitioned and potentially distributed Python workloads |
| PySpark    | Large-scale distributed data processing                  |
| PyArrow    | Columnar data representation and interchange             |

For a large Parquet file, DuckDB can execute analytical SQL directly without first constructing an entire Pandas DataFrame.

```
import duckdbresult = duckdb.sql("""    SELECT        court,        COUNT(*) AS document_count    FROM read_parquet('judgments.parquet')    GROUP BY court""").df()
```

Only the aggregated result is converted into a DataFrame.

The column names here are illustrative; use the actual dataset schema.

# **Part I: Caching and Memoization**

## **33.36 What is caching?**

Caching stores previously computed or retrieved information so it can be reused instead of repeating an expensive operation.

```
Incoming Request
       ↓
Check Cache
       │
       ├── Cache Hit → Return Stored Result
       │
       └── Cache Miss
                ↓
         Execute Operation
                ↓
         Store Result
                ↓
          Return Result
```

Examples in AI applications include cached document extraction, embeddings, retrieval results, LLM responses, configuration information and database query results.

## **33.37 What is memoization?**

Memoization is a form of caching that stores function results based on their input arguments.

```
from functools import lru_cache@lru_cache(maxsize=128)def fibonacci(n):    if n < 2:        return n    return (        fibonacci(n - 1)        + fibonacci(n - 2)    )
```

Without memoization, this recursive implementation repeatedly calculates the same Fibonacci values.

With sufficient cache capacity, the number of distinct calculations becomes linear for a single increasing Fibonacci computation.

## **33.38&#x20;**`lru_cache`**&#x20;vs&#x20;**`cache`

```
from functools import lru_cache@lru_cache(maxsize=1000)def normalize_court_name(name):    return name.strip().casefold()
```

`LRU` stands for **Least Recently Used**.

When the bounded cache becomes full, less recently used entries are evicted.

```
from functools import cache@cachedef calculate(value):    return expensive_operation(value)
```

`cache` is an unbounded memoization cache.

| `lru_cache`                                     | `cache`                                        |
| ----------------------------------------------- | ---------------------------------------------- |
| Can limit stored entries                        | Unbounded                                      |
| Evicts least recently used entries when bounded | No automatic size-based eviction               |
| Suitable for controlled caches                  | Suitable for finite or controlled input spaces |

Inspect cache statistics:

```
print(    normalize_court_name.cache_info())
```

Clear cache:

```
normalize_court_name.cache_clear()
```

Do not directly apply ordinary `lru_cache` to an asynchronous function expecting its awaited result to be cached correctly. It would cache coroutine objects rather than resolved results.

## **33.39 In-memory cache vs Redis cache**

| In-memory cache                   | Redis cache                           |
| --------------------------------- | ------------------------------------- |
| Stored within application process | Stored in external Redis service      |
| Very low access overhead          | Network and serialization overhead    |
| Separate cache per process        | Can be shared across instances        |
| Lost when process restarts        | Persistence depends on configuration  |
| Suitable for small local caches   | Suitable for distributed applications |

For your Django and FastAPI architecture, Redis can share cached document metadata and suitable processing results across services.

## **33.40 Cache eviction policies**

| Policy               | Meaning                                    |
| -------------------- | ------------------------------------------ |
| LRU                  | Evict least recently used entries          |
| LFU                  | Evict least frequently used entries        |
| FIFO                 | Evict according to insertion order         |
| TTL-based expiration | Expire entries after a configured lifetime |
| Random eviction      | Remove selected random entries             |

TTL stands for **Time to Live**.

It limits how long an entry remains eligible for reuse.

## **33.41 Cache-aside vs write-through vs write-behind**

| Strategy      | Working                                                                              |
| ------------- | ------------------------------------------------------------------------------------ |
| Cache-aside   | Application checks cache, loads missing data and populates cache                     |
| Read-through  | Caching layer loads missing data through an integrated mechanism                     |
| Write-through | Updates are propagated to authoritative storage as part of the cache write workflow  |
| Write-behind  | Updates are written to authoritative storage asynchronously                          |
| Write-around  | Writes go directly to authoritative storage without necessarily populating the cache |

Write-behind can improve write latency, but it introduces durability and consistency considerations.

## **33.42 What is cache invalidation?**

Cache invalidation ensures outdated results are no longer reused when the underlying data changes.

Suppose a user uploads an updated rental agreement.

The previous cached extraction may no longer match the current document.

A suitable extraction cache identity might include:

```
import hashlibimport jsondef build_cache_key(    tenant_id,    document_hash,    parser_version,    model_id,    prompt_version):    payload = {        "tenant_id": tenant_id,        "document_hash": document_hash,        "parser_version": parser_version,        "model_id": model_id,        "prompt_version": prompt_version    }    serialized = json.dumps(        payload,        sort_keys=True    )    digest = hashlib.sha256(        serialized.encode()    ).hexdigest()    return f"extraction:{digest}"
```

A real cache key should include every configuration dimension that materially affects its result.

Authorization must still be verified before returning cached content.

## **33.43 Cache stampede, penetration and avalanche**

These are common distributed caching interview questions.

| Problem           | Meaning                                                             | Possible solution                                           |
| ----------------- | ------------------------------------------------------------------- | ----------------------------------------------------------- |
| Cache stampede    | Many requests simultaneously recompute one expired result           | Single-flight coordination, locks or stale-while-revalidate |
| Cache penetration | Repeated requests for nonexistent information bypass useful caching | Short-lived negative caching and input validation           |
| Cache avalanche   | Many cache entries expire at approximately the same time            | Randomized expiration times and controlled refresh          |

### **Cache stampede example**

```
Cached document extraction expires
              ↓
100 users request the same document
              ↓
100 workers detect cache miss
              ↓
100 expensive LLM calls
```

With single-flight coordination:

```
100 requests
      ↓
One worker recalculates result
      ↓
Other requests wait or use permitted stale data
      ↓
Reuse newly cached result
```

For expensive LLM operations, cache stampedes can produce significant unnecessary expenditure.

## **33.44 Interactive cache efficiency calculator**

Suppose your application handles repeated document-analysis requests.

### **LLM caching impact simulator**

Logical requests

10,000

Cache hit rate

60%

Cost per LLM call

₹2.00

LLM response latency

5s

Cache lookup latency

20ms

6,000 cache hits

4,000 LLM calls

Without caching

# **₹20,000**

With caching

# **₹8,000**

Inference cost saved

# **₹12,000**

Average request latency

# **2.02s**

Illustrative model assuming valid cache hits, one cache lookup per request and one LLM call per miss. Excludes Redis infrastructure, writes, retries and other overhead.

# **Part J: Memory Mapping and Large File Processing**

## **33.45 What is memory mapping?**

Memory mapping associates file contents with a process's virtual address space.

The operating system loads relevant file pages as they are accessed, rather than requiring the application to eagerly read the entire file into an ordinary Python object.

```
Large File on Disk
        ↓
Virtual Memory Mapping
        ↓
Access Required Region
        ↓
Operating System Loads Relevant Pages
```

## **33.46 NumPy memory mapping**

```
import numpy as nparray = np.memmap(    "embeddings.dat",    dtype="float32",    mode="r",    shape=(1_000_000, 768))first_embedding = array[0]
```

This assumes the file contains raw float32 values in the specified shape.

The complete array does not need to be eagerly copied into a conventional in-memory NumPy allocation.

### **Advantages and limitations**

| Advantages                          | Limitations                                     |
| ----------------------------------- | ----------------------------------------------- |
| Access large datasets incrementally | Access speed depends on storage and page cache  |
| Avoid eagerly copying entire files  | Random access can generate heavy page faults    |
| Useful for large embeddings         | Does not eliminate physical memory requirements |
| Can benefit shared file-backed data | Write and concurrency semantics require care    |

## **33.47 How mmap relates to OfflineLM**

Local inference runtimes can use memory mapping to access model weights stored in compatible files such as GGUF.

```
GGUF Model File
      ↓
Memory-Mapped Weight Representation
      ↓
CPU Access / GPU Offloading
      ↓
LLM Inference
```

Memory mapping can improve model-loading behaviour and reduce unnecessary copies.

However, it does not mean a model requiring substantial active memory can run efficiently on arbitrarily small RAM.

If model access causes constant paging, inference performance may deteriorate significantly.

## **33.48 Memory estimation for LLM weights**

The theoretical raw weight size is approximately:

\\[ Memory=\frac{Parameters\times BitsPerWeight}{8} \\]

### **LLM weight memory estimator**

Model parameters

3B

7B

8B

14B

32B

70B

Weight precision

FP32

FP16

8-bit

4-bit

Theoretical raw weight storage

# **4.00 GB**

3.73 GiB

Actual inference memory is higher or different because of quantization metadata, mixed precision, KV cache, runtime buffers and hardware-specific allocations.

This is particularly important when implementing automatic model compatibility checks in OfflineLM.

# **Part K: Python GIL, Parallelism and Native Compilation**

## **33.49 What is the GIL?**

GIL stands for **Global Interpreter Lock**.

In conventional GIL-enabled CPython, it generally allows only one thread at a time to execute Python bytecode within an interpreter.

This limits the effectiveness of multithreading for pure-Python CPU-bound operations.

Native libraries can release the GIL during suitable operations, and free-threaded CPython builds have different execution characteristics.

## **33.50 Choosing the correct execution mechanism**

| Workload                              | Recommended starting point                          |
| ------------------------------------- | --------------------------------------------------- |
| Multiple Claude API requests          | asyncio                                             |
| Blocking S3 downloads                 | Thread pool                                         |
| Pure-Python CPU-intensive operations  | Process pool                                        |
| OCR processing                        | Dedicated processes or workers                      |
| Numerical calculations                | NumPy or compiled operations                        |
| Local embedding inference             | GPU batching or optimized CPU inference             |
| Millions of distributed document jobs | SQS/ECS or equivalent                               |
| Database queries                      | Connection pooling and appropriate asynchronous I/O |

### **Important principle**

Parallelism is not automatically faster.

It introduces scheduling, serialization, interprocess communication and coordination overhead.

## **33.51 What is Numba?**

Numba is a JIT compilation tool for suitable numerical Python functions.

JIT stands for **Just-In-Time compilation**.

```
from numba import njit@njitdef calculate_total(values):    total = 0.0    for value in values:        total += value    return total
```

For supported numerical workloads, Numba can compile operations into efficient machine code.

The first execution can include compilation overhead, so benchmarking should distinguish cold execution from warmed execution.

## **33.52 What is Cython?**

Cython allows Python-like code to be compiled into native extension modules, with optional static type declarations.

Example:

```
cpdef double calculate_total(double[:] values):

    cdef double total = 0

    cdef Py_ssize_t i

    for i in range(values.shape[0]):

        total += values[i]

    return total
```

### **Numba vs Cython vs NumPy**

| Numba                                           | Cython                                   | NumPy                                |
| ----------------------------------------------- | ---------------------------------------- | ------------------------------------ |
| JIT compilation                                 | Build-time compilation commonly used     | Preimplemented numerical operations  |
| Suitable for numerical functions                | Suitable for custom optimized extensions | Suitable for array operations        |
| Relatively easy to introduce for supported code | Requires compilation workflow            | Easy to use for supported operations |
| First-call compilation overhead                 | Build and distribution overhead          | No application-specific JIT required |

For most business analytics workloads, start with NumPy and vectorized Pandas operations before introducing custom compiled code.

## **33.53 Amdahl's Law**

Amdahl's Law describes the theoretical speedup possible when only part of a program can be parallelized.

\\[ Speedup=\frac{1}{(1-P)+\frac{P}{N}} \\]

Where \\(P\\) is the parallelizable fraction and \\(N\\) is the number of parallel execution units.

### **Parallel processing speedup simulator**

Parallelizable workload

**80%**

Number of workers

**8**

Theoretical speedup

# **3.33×**

Maximum possible speedup

# **5.00×**

Ideal calculation for a fixed workload, excluding communication and scheduling overhead.

Even with unlimited workers, the sequential portion of an application limits its maximum speedup.

# **Part L: Database and API Performance Optimization**

## **33.54 Database optimization techniques**

| Problem                                | Solution                                   |
| -------------------------------------- | ------------------------------------------ |
| N+1 queries                            | `select_related()` or `prefetch_related()` |
| Millions of unnecessary rows retrieved | Filtering and pagination                   |
| Slow equality and range searches       | Appropriate indexes                        |
| Repeated database connection creation  | Connection pooling                         |
| Frequent individual inserts            | Bulk insertion                             |
| Expensive dashboard aggregations       | Summary tables or materialized views       |
| Slow queries                           | Inspect `EXPLAIN ANALYZE`                  |
| Long-running transactions              | Reduce transaction scope                   |

### **Bulk insertion example**

Instead of:

```
for record in records:    Document.objects.create(        **record    )
```

Use:

```
documents = [    Document(**record)    for record in records]Document.objects.bulk_create(    documents,    batch_size=1000)
```

For extremely large inputs, construct objects batch by batch instead of first constructing an enormous list.

Bulk ORM operations may not execute individual model `save()` hooks or signals in the same manner as ordinary saves.

## **33.55 API latency optimization**

Suppose your Interact request has the following sequential stages:

| Operation             | Duration     |
| --------------------- | ------------ |
| Authentication        | 50 ms        |
| Database lookup       | 200 ms       |
| S3 document retrieval | 500 ms       |
| Bedrock retrieval     | 800 ms       |
| LLM generation        | 5,000 ms     |
| Response persistence  | 100 ms       |
| **Total**             | **6,650 ms** |

The LLM accounts for approximately 75.2% of total execution time.

Optimizing authentication from 50 ms to 25 ms has little effect compared with improving model inference or avoiding unnecessary model calls.

## **33.56 Sequential vs concurrent retrieval**

Sequential:

```
results = []for document_id in document_ids:    result = await retrieve(document_id)    results.append(result)
```

Concurrent with bounded active operations:

```
import asynciosemaphore = asyncio.Semaphore(5)async def bounded_retrieve(document_id):    async with semaphore:        return await retrieve(document_id)results = await asyncio.gather(    *[        bounded_retrieve(document_id)        for document_id in document_ids    ])
```

For five independent retrieval requests taking 800 ms each:

| Execution method  | Ideal duration |
| ----------------- | -------------- |
| Sequential        | 4 seconds      |
| Concurrent        | 0.8 seconds    |
| Potential speedup | 5×             |

This excludes network overhead, resource contention and provider limits.

For millions of documents, use a bounded producer-consumer architecture rather than creating every coroutine simultaneously.

# **Part M: LLM Performance Optimization**

## **33.57 Important LLM performance metrics**

| Metric                   | Meaning                                                                  |
| ------------------------ | ------------------------------------------------------------------------ |
| TTFT                     | Time to first token                                                      |
| TPOT                     | Time per output token                                                    |
| TPS                      | Tokens generated per second                                              |
| RPM                      | Requests per minute                                                      |
| TPM                      | Tokens per minute                                                        |
| Input tokens             | Tokens processed as model context                                        |
| Output tokens            | Tokens generated                                                         |
| P95 latency              | Duration at or below which approximately 95% of measured requests finish |
| Cost per request         | Inference expenditure per request                                        |
| Cost per successful task | Total expenditure divided by successful tasks                            |
| Cache hit rate           | Proportion of eligible requests served from cache                        |

## **33.58 LLM prefill vs decode**

### **LLM inference lifecycle**

**Prefill**

Process input context

**Decode**

Generate output tokens

Actual TTFT also includes request processing, queueing and network overhead.

Prefill processes the input prompt and creates the state necessary for generation.

Decode generates subsequent output tokens autoregressively.

Long input context primarily increases prefill work and KV-cache requirements. Long output generation increases decode work.

## **33.59 KV-cache optimization**

Without a KV cache, a decoder would repeatedly recompute attention key and value representations for previous tokens.

The KV cache stores those representations so they can be reused.

Approximate KV-cache memory for one sequence:

\\[ 2\times L\times H\_{KV}\times D\times T\times B \\]

| Symbol | Meaning                |
| ------ | ---------------------- |
| 2      | Key and value tensors  |
| L      | Transformer layers     |
| H      | Number of KV heads     |
| D      | Head dimension         |
| T      | Cached sequence length |
| B      | Bytes per element      |

Suppose a model has:

| Parameter          | Value         |
| ------------------ | ------------- |
| Transformer layers | 32            |
| KV heads           | 8             |
| Head dimension     | 128           |
| Context length     | 8,192         |
| Precision          | FP16, 2 bytes |

Its theoretical KV-cache requirement is:

\\[ 2\times32\times8\times128\times8192\times2 \\]

Approximately **1 GiB per sequence**, excluding implementation overhead.

At 32,768 cached tokens, it becomes approximately 4 GiB under the same assumptions.

This explains why supporting longer context windows in OfflineLM affects RAM and VRAM requirements even if the model weights remain unchanged.

## **33.60 Important LLM inference optimization techniques**

| Technique                | How it improves performance                                   |
| ------------------------ | ------------------------------------------------------------- |
| Quantization             | Reduces model weight storage and potentially memory bandwidth |
| KV cache                 | Avoids repeated attention-state computation                   |
| KV-cache quantization    | Reduces attention-state memory                                |
| FlashAttention           | Reduces attention-related memory traffic                      |
| PagedAttention           | Improves KV-cache allocation efficiency                       |
| Continuous batching      | Dynamically combines active inference requests                |
| Speculative decoding     | Uses proposed tokens verified by a target model               |
| GQA and MQA              | Reduce the number of KV heads relative to ordinary MHA        |
| Tensor parallelism       | Distributes model computations across devices                 |
| Pipeline parallelism     | Distributes model stages                                      |
| Prefix caching           | Reuses compatible previously processed prompt prefixes        |
| Prompt compression       | Reduces input context                                         |
| Model routing            | Uses appropriately sized models for different tasks           |
| Provider batch inference | Processes bulk inference through provider batch services      |
| GPU offloading           | Moves supported computations to GPU resources                 |

Some of these optimizations are implemented by model-serving runtimes rather than directly by your application.

For cloud-hosted Claude and Bedrock integrations, your control is primarily at the request, context, routing, caching and workload-coordination levels.

For OfflineLM, you can have considerably more control over runtime configuration and hardware utilization.

## **33.61 Optimize RAG pipelines**

| Problem                                 | Optimization                                        |
| --------------------------------------- | --------------------------------------------------- |
| Entire document sent for every question | Retrieve relevant evidence                          |
| Too many retrieved chunks               | Tune retrieval depth and reranking                  |
| Duplicate chunks                        | Deduplicate retrieved content                       |
| Repeated document embeddings            | Cache embeddings by document and model version      |
| Large embedding indexes                 | Evaluate approximate nearest-neighbour indexing     |
| Excessive conversation history          | Context selection and summarization                 |
| Slow independent searches               | Controlled concurrent retrieval                     |
| Unnecessary LLM calls                   | Deterministic extraction or approved cached results |
| Repeated static prompt prefixes         | Provider-supported prompt caching                   |

Retrieval optimization must be evaluated for answer quality.

Reducing the number of retrieved chunks may improve latency while reducing the probability of finding important evidence.

For exhaustive tasks, such as extracting every transaction from an 800-page bank statement, ordinary top-K retrieval may be inappropriate.

# **Part N: Load Testing and Benchmarking**

## **33.62 What is load testing?**

Load testing evaluates application performance under representative concurrent demand.

| Test type           | Purpose                                             |
| ------------------- | --------------------------------------------------- |
| Load testing        | Measure behaviour under expected demand             |
| Stress testing      | Identify behaviour beyond normal capacity           |
| Spike testing       | Evaluate sudden demand increases                    |
| Soak testing        | Detect problems during sustained workloads          |
| Scalability testing | Measure behaviour as resources and demand increase  |
| Benchmarking        | Compare implementations under controlled conditions |

Common tools include Locust, k6 and JMeter.

## **33.63 Load testing using Locust**

```
pip install locust
```

Create `locustfile.py`:

```
from locust import (    HttpUser,    task,    between)class APIUser(HttpUser):    wait_time = between(1, 3)    @task    def get_kpis(self):        self.client.get(            "/api/kpis?month=2026-11"        )
```

Run:

```
locust --host=http://localhost:8000
```

This simulates users accessing an analytical endpoint in an environment you are authorized to test.

For expensive LLM endpoints, use mocked providers initially and perform separately budgeted integration load tests.

## **33.64 Why average latency is not enough**

Suppose 100 requests are measured.

### **Illustrative API latency distribution**

0153045600–1s1–2s2–3s3–5s5–10s10–20s

80% of requests finish within approximately two seconds, but a small proportion take considerably longer.

Averages can hide slow requests.

Use:

| Metric  | Meaning                  |
| ------- | ------------------------ |
| P50     | Median request latency   |
| P90     | 90th percentile          |
| P95     | 95th percentile          |
| P99     | 99th percentile          |
| Maximum | Slowest observed request |

For production AI services, monitor both time to first token and total completion latency.

## **33.65 Cold start vs warm start**

| Cold start                               | Warm start                             |
| ---------------------------------------- | -------------------------------------- |
| Model or application not yet initialized | Required resources already initialized |
| May include model loading                | Model may already be resident          |
| Empty or partially populated caches      | Relevant caches may be populated       |
| Connection establishment required        | Existing connections may be reused     |

For OfflineLM, separately benchmark model loading time and token-generation performance.

For FastAPI, separately measure initial application startup, first-request latency and steady-state performance.

# **Part O: Practical Project — Optimize a Million-Document AI Pipeline**

## **33.66 Problem statement**

Suppose you need to process one million judicial documents using OCR and Nemotron or another suitable LLM.

An inefficient architecture might download all documents, OCR every page, retain results in memory, call the LLM for duplicate documents and insert results individually.

### **Optimized architecture**

**Raw judicial documents**

PDF, HTML and metadata

**Normalize metadata**

Court, bench, judges and parties

**Deduplicate before AI**

Select canonical documents and retain source mapping

**Clean S3 storage**

Persist canonical documents

**Selective extraction**

Direct parsing or OCR depending on page quality

**Bounded processing queues**

Control worker memory and concurrency

**Token-aware LLM inference**

Batching, routing, caching and quota management

**JSON and evidence validation**

Repair structure or selectively reprocess failures

**Bulk persistence**

PostgreSQL and OpenSearch synchronization

This follows your existing design decision to normalize and deduplicate judicial documents before expensive AI analysis.

## **33.67 Estimate memory based on worker concurrency**

Suppose each active document-processing worker requires an average of 150 MB of incremental memory.

### **Worker memory capacity simulator**

Total system RAM

**16 GiB**

Reserved system and application RAM

**4 GiB**

Incremental memory per worker

**150 MiB**

Active workers

**20**

Estimated memory required

# **6.93 GiB**

Theoretical worker capacity

# **81**

Estimated remaining memory: 9.07 GiBThis simplified model excludes memory spikes, shared allocations, GPU memory and other dynamic resource requirements. Keep additional safety headroom in production.

A theoretical worker capacity is not a recommended concurrency value. CPU cores, I/O throughput, OCR subprocesses and provider quotas may impose much lower limits.

## **33.68 Estimate deduplication savings**

Assume the following hypothetical workload.

| Parameter             | Value   |
| --------------------- | ------- |
| Total documents       | 10 lakh |
| Duplicate proportion  | 20%     |
| Unique documents      | 8 lakh  |
| Average input tokens  | 5,000   |
| Average output tokens | 500     |

Without deduplication:

\\[ 10,00,000\times5500 =5.5\text{ billion tokens} \\]

After deduplication:

\\[ 8,00,000\times5500 =4.4\text{ billion tokens} \\]

Potential token savings:

\\[ 5.5-4.4=1.1\text{ billion tokens} \\]

### **Effect of preprocessing deduplication**

Before optimization

**5.5B tokens**

After optimization

**4.4B tokens**

Redundant documents avoided

# **2 lakh**

Document-token reduction

# **20%**

Actual monetary savings depend on input and output pricing, batch discounts, cache behaviour and the actual duplicate distribution.

## **33.69 Estimate overall pipeline improvements**

Suppose benchmarking produces these hypothetical per-document processing durations.

| Stage              | Before  | After     |
| ------------------ | ------- | --------- |
| Download           | 2s      | 1s        |
| Extraction and OCR | 10s     | 3s        |
| LLM inference      | 12s     | 7s        |
| Validation         | 2s      | 1s        |
| Persistence        | 4s      | 0.5s      |
| **Total**          | **30s** | **12.5s** |

Before (seconds)

After (seconds)

0481216DownloadOCRLLMValidationStorage

The overall sequential per-document speedup is:

\\[ 30/12.5=2.4\times \\]

Execution time reduction:

\\[ \frac{30-12.5}{30}\times100 =58.33\\% \\]

A 58.33% reduction in execution time does not automatically mean the same reduction in infrastructure cost. Measure worker utilization, external inference expenditure and actual processing capacity separately.

# **Part P: Practical Coding Interview Questions**

## **Question 1: Find duplicates efficiently**

```
def find_duplicates(values):    seen = set()    duplicates = set()    for value in values:        if value in seen:            duplicates.add(value)        else:            seen.add(value)    return duplicates
```

Expected time complexity: O(n).

Auxiliary space complexity: O(n) in the worst case.

## **Question 2: Read a 20 GB file without loading it entirely**

```
def read_chunks(path, chunk_size=1024**2):    with open(path, "rb") as file:        while chunk := file.read(chunk_size):            yield chunk
```

This is appropriate for binary streaming operations such as hashing or copying.

Text and CSV parsing require appropriate boundary-aware decoding and record parsing.

## **Question 3: Implement a memory-bounded cache**

```
from functools import lru_cache@lru_cache(maxsize=1000)def get_court_metadata(court_id):    return fetch_court_metadata(court_id)
```

The cache limits the number of entries, not their total byte size.

For highly variable document sizes, byte-aware cache limits may be needed.

## **Question 4: Calculate a large dataset's average incrementally**

```
def calculate_average(values):    total = 0    count = 0    for value in values:        total += value        count += 1    return total / count if count else None
```

This avoids storing an additional list of all values.

## **Question 5: Process data in batches**

```
from itertools import batchedfor batch in batched(document_ids, 100):    process_batch(batch)
```

`itertools.batched()` is available in Python 3.12 and later, making it suitable for your Python 3.12/3.13 environments.

## **Question 6: Monitor memory before and after an operation**

```
import psutilprocess = psutil.Process()before = process.memory_info().rssprocess_documents()after = process.memory_info().rssprint(    "RSS difference:",    (after - before) / 1024**2,    "MiB")
```

This measures the difference between two RSS snapshots, not necessarily peak memory usage or an actual memory leak.

# **Part Q: Important Interview Questions and Answers**

| Interview question                         | Interview-ready answer                                                                                          |
| ------------------------------------------ | --------------------------------------------------------------------------------------------------------------- |
| What is time complexity?                   | How an algorithm's computational work grows with input size.                                                    |
| What is space complexity?                  | How an algorithm's memory requirements grow with input size.                                                    |
| Why is set lookup faster than list lookup? | Sets use hash-based membership lookup, usually O(1) on average.                                                 |
| What is reference counting?                | Tracking references to objects to support object lifetime management.                                           |
| What is garbage collection?                | Automatic reclamation of eligible unreachable objects.                                                          |
| What is a circular reference?              | Objects indirectly or directly referencing each other in a cycle.                                               |
| What is a memory leak?                     | Unnecessary memory retention that is not properly released.                                                     |
| Does `del` immediately free physical RAM?  | Not necessarily; it removes a reference, and the allocator may retain memory.                                   |
| What is `__slots__`?                       | A mechanism restricting instance attributes that can reduce per-instance memory overhead.                       |
| What is profiling?                         | Measuring application resource usage and execution behaviour.                                                   |
| What is cProfile?                          | Python's function-level deterministic profiler.                                                                 |
| What is timeit?                            | A tool for benchmarking small code operations.                                                                  |
| What is tracemalloc?                       | A module for tracing Python memory allocations.                                                                 |
| What is RSS?                               | Resident physical memory associated with a process.                                                             |
| What is psutil?                            | A library for monitoring process and system resources.                                                          |
| Why use generators?                        | To produce values lazily and avoid unnecessary full collections.                                                |
| What is vectorization?                     | Performing operations on collections using optimized implementations.                                           |
| What is memoization?                       | Caching function results based on inputs.                                                                       |
| What is LRU?                               | Least Recently Used cache eviction.                                                                             |
| What is TTL?                               | Time to Live for a cached entry.                                                                                |
| What is cache invalidation?                | Preventing reuse of outdated cached information.                                                                |
| What is cache stampede?                    | Multiple requests simultaneously recomputing an expired result.                                                 |
| What is memory mapping?                    | Mapping file contents into virtual memory for suitable access.                                                  |
| What is Numba?                             | A JIT compiler for supported Python numerical workloads.                                                        |
| What is Cython?                            | A technology for compiling Python-like code into native extensions.                                             |
| What is the GIL?                           | A mechanism limiting simultaneous Python bytecode execution in conventional CPython interpreters.               |
| What is Amdahl's Law?                      | A theoretical model describing speedup limits from parallelization.                                             |
| What is TTFT?                              | Time to first token.                                                                                            |
| What is KV cache?                          | Stored attention key/value representations reused during LLM generation.                                        |
| What is quantization?                      | Representing model values using reduced numerical precision.                                                    |
| What is continuous batching?               | Dynamically scheduling multiple active inference requests together.                                             |
| What is load testing?                      | Evaluating performance under representative workload demand.                                                    |
| What is soak testing?                      | Testing sustained workloads to identify long-term problems.                                                     |
| What is P95 latency?                       | The 95th percentile of measured request durations.                                                              |
| How do you optimize an AI pipeline?        | Profile, remove redundant work, optimize data access, use bounded concurrency and improve inference efficiency. |

# **Part R: Scenario-Based Interview Questions**

## **Scenario 1: Your Python application consumes 12 GB RAM on a 16 GB server**

**Suggested answer:**

I would first inspect process-level RSS, peak memory usage, swap activity and memory allocation trends.

I would use `tracemalloc` or a suitable memory profiler to identify retained objects and investigate unbounded collections, caches, large DataFrames, concurrent tasks and native allocations.

Depending on the findings, I would introduce generators, bounded queues, batch processing, appropriate data types and resource cleanup.

I would also verify whether the observed memory is actively retained by objects or being held by the allocator for reuse.

## **Scenario 2: You need to process a 3 GB Parquet dataset**

I would avoid loading the entire dataset if the task requires only specific columns or aggregated information.

I would consider Parquet column projection, predicate filtering and analytical engines such as DuckDB or Polars.

For repeated analytical workloads, I would evaluate partitioning, appropriate storage formats and incremental processing.

## **Scenario 3: Your LLM API takes eight seconds per request**

I would measure retrieval latency, time to first token, output generation time and network overhead separately.

Possible optimizations include parallel retrieval, prompt reduction, model routing, supported prompt caching and limiting unnecessary output generation.

I would evaluate whether these changes preserve answer quality rather than selecting the fastest configuration blindly.

## **Scenario 4: Your application becomes slower after adding more workers**

I would investigate resource contention, CPU saturation, memory pressure, database connection limits, provider quotas and scheduling overhead.

Increasing workers beyond the system's effective capacity can reduce throughput.

I would benchmark multiple concurrency levels and select the configuration that provides sustainable throughput.

## **Scenario 5: Your OCR pipeline is the bottleneck**

I would first introduce selective OCR to avoid processing pages with usable text layers.

I would benchmark rendering resolution, OCR engine configuration, preprocessing quality and worker concurrency.

I would also persist validated extracted text to prevent repeated OCR.

## **Scenario 6: Your local 8B model runs out of memory**

I would calculate the approximate weight requirements and KV-cache memory.

I would inspect model precision, context length, runtime buffers, GPU offloading and other processes consuming system memory.

I could reduce context length, select an appropriate quantized model or adjust supported runtime memory settings while considering quality and performance trade-offs.

## **Scenario 7: A dashboard takes 20 seconds to load**

I would inspect query plans and API execution traces.

I would investigate unnecessary database reads, repeated aggregations, N+1 queries and oversized responses.

Where appropriate, I would introduce indexed queries, materialized views, pagination and permission-aware caching.

## **Scenario 8: Your memory usage increases after every Interact session**

I would examine retained task references, streaming buffers, response objects, database sessions and caches.

I would ensure cleanup occurs after completion, failure and cancellation.

Repeated memory snapshots and sustained-load testing would help distinguish a genuine leak from allocator reuse or temporary memory growth.

## **Scenario 9: Your manager wants to reduce LLM processing costs by 50%**

I would establish cost per successful document and measure the contribution of input tokens, output tokens, retries and redundant inference.

I would evaluate preprocessing deduplication, selective extraction, model routing, context optimization, caching and provider batch processing.

Any proposed cost reduction would be validated against extraction accuracy and completion rates.

## **Scenario 10: How would you demonstrate that your optimization actually works?**

I would measure the baseline using a representative dataset and controlled environment.

After applying the optimization, I would repeat the same workload and compare latency, throughput, peak memory, error rates and cost.

I would also verify that the resulting data and application behaviour remain correct.

# **Part S: Relating This Topic to Your Professional Experience**

| Your project or feature            | Performance engineering concept                  |
| ---------------------------------- | ------------------------------------------------ |
| Million-document judicial pipeline | Large-scale throughput optimization              |
| Allahabad Parquet dataset          | Column projection and memory-efficient analytics |
| Judicial deduplication             | Eliminate redundant inference                    |
| Court master data                  | Hash-based lookup and normalization              |
| OCR benchmarks                     | CPU and extraction-quality optimization          |
| Nemotron processing                | Bulk inference optimization                      |
| JSON repair workflow               | Avoid unnecessary full regeneration              |
| Interact narrative chunking        | Context and memory management                    |
| Tabular batch processing           | Amortize request overhead                        |
| Claude asynchronous integration    | I/O concurrency                                  |
| Bedrock retrieval                  | Parallel retrieval and caching                   |
| `RUNNING_INTERACT_TASKS`           | Resource lifecycle management                    |
| Redis Streams                      | Bounded event retention                          |
| PostgreSQL usage dashboard         | Aggregation and index optimization               |
| FastAPI                            | Async I/O and connection pooling                 |
| OfflineLM                          | Quantization, mmap, KV cache and local inference |
| SQS/ECS architecture               | Horizontal scaling and backpressure              |

## **Interview-ready explanation**

> In my current role, I work with AI-powered document analysis and large-scale judicial data-processing workflows.
>
> I understand how to optimize these systems through asynchronous I/O, batch processing, selective retrieval, deduplication, controlled concurrency and efficient memory management.
>
> My approach to optimization is measurement-driven. I would identify the bottleneck using profiling, resource monitoring and distributed traces before selecting an appropriate solution.
>
> For LLM applications, I also consider token consumption, context-window management, caching, inference latency and provider quotas.
>
> For local AI applications, I consider model quantization, KV-cache memory, GPU offloading and hardware compatibility.

Use examples from your actual implementation to support this answer, and distinguish completed optimizations from proposed architectural improvements.

# **Revision Cheat Sheet**

| Problem                        | Technique                                   |
| ------------------------------ | ------------------------------------------- |
| Slow membership lookup         | Set or dictionary                           |
| Quadratic processing           | Improve algorithm complexity                |
| Large file loading             | Streaming and generators                    |
| Excessive Python objects       | Efficient representations and slots         |
| Memory leaks                   | Reference cleanup and profiling             |
| Slow numerical operations      | NumPy vectorization                         |
| Large DataFrames               | Column selection and appropriate data types |
| Repeated calculations          | Memoization                                 |
| Distributed cache requirements | Redis                                       |
| Simultaneous cache misses      | Single-flight coordination                  |
| Large model loading            | Memory mapping                              |
| CPU-intensive Python           | Multiprocessing or compiled operations      |
| Network-intensive tasks        | asyncio                                     |
| Slow database queries          | Indexes and query optimization              |
| Excessive database connections | Connection pooling                          |
| Duplicate documents            | Hashing and deduplication                   |
| Excessive OCR                  | Selective OCR                               |
| High inference costs           | Context optimization, caching and routing   |
| Long LLM context               | KV-cache and context management             |
| Unknown bottleneck             | Profiling                                   |
| Long-term memory growth        | Soak testing                                |
| Slow production requests       | P95/P99 monitoring                          |

The examples, charts, processing figures and simulations in this lesson are illustrative rather than measured results from your infrastructure. The code examples have not been independently executed here.

# **Preparation Progress**

Overall interview preparation

# **68.75%**

33 of 48 topics completed

Phase 1: AI and Automation

**17/17**

Phase 2: Python Development

**16/17**

Phase 3: Dashboard and MIS

**0/14**

# **Next: Topic 34 — Software Testing, Deployment and DevOps for AI Applications**

This will be the final topic of Phase 2: Python Development.

| Upcoming concept           | What you will learn                          |
| -------------------------- | -------------------------------------------- |
| Unit testing               | Test individual functions                    |
| Integration testing        | Test component communication                 |
| End-to-end testing         | Validate complete workflows                  |
| Pytest                     | Python testing framework                     |
| Fixtures                   | Reusable testing resources                   |
| Mocking                    | Simulate external dependencies               |
| MagicMock and AsyncMock    | Mock synchronous and asynchronous operations |
| Test coverage              | Measure tested code                          |
| TDD                        | Test-driven development                      |
| Linting                    | Identify code quality issues                 |
| Ruff and Black             | Code quality and formatting                  |
| MyPy                       | Static type checking                         |
| Git                        | Version control                              |
| CI/CD                      | Automated testing and deployment             |
| GitHub Actions             | Automated engineering workflows              |
| Docker                     | Containerization                             |
| Docker Compose             | Multi-container applications                 |
| Kubernetes                 | Container orchestration                      |
| AWS ECS and EC2            | Cloud deployment                             |
| Environment variables      | Application configuration                    |
| Secrets management         | Secure credentials                           |
| Blue-green deployment      | Controlled application releases              |
| Canary deployment          | Gradual release                              |
| Rolling updates            | Incremental application replacement          |
| MLOps                      | Machine learning lifecycle management        |
| LLMOps                     | LLM application lifecycle management         |
| Prompt versioning          | Track and evaluate prompt changes            |
| Model evaluation pipelines | Automated AI quality checks                  |
| Practical project          | Deploy a production-ready AI application     |

**Say Next to continue with Topic 34.** After that, we will begin Phase 3: Dashboard and MIS Development, which directly addresses the remaining responsibilities in your target job description.
