# Topic 20: Decorators, Generators, Iterators and Context Managers

This topic is particularly important for your AI Engineer interview because these concepts are extensively used in Python automation, FastAPI streaming, asynchronous LLM calls, large-scale document processing and resource management.

You may already be using these concepts in your projects without necessarily knowing their complete internal working.

By the end of this topic, you should be able to explain:

- How Python executes `for` loops internally.
- How to process millions of records without exhausting RAM.
- How LLM responses are streamed using generators.
- How decorators implement logging, retries and execution-time monitoring.
- How context managers handle resource allocation and cleanup.
- How asynchronous generators work in FastAPI.

# Part A: Iterables and Iterators

## 20.1 What is iteration?

Iteration means accessing elements of a collection one at a time.

```python
numbers = [10, 20, 30]

for number in numbers:
    print(number)
```

Output:

```text
10
20
30
```

Although this looks straightforward, Python internally uses the **iterator protocol** to execute the loop.

---

## 20.2 What is an iterable?

An iterable is an object from which Python can obtain an iterator.

Examples include:

| Iterable | Example |
|---|---|
| List | `[1, 2, 3]` |
| Tuple | `(1, 2, 3)` |
| String | `"Python"` |
| Dictionary | `{"name": "Amit"}` |
| Set | `{1, 2, 3}` |
| Range | `range(100)` |
| File object | `open("data.txt")` |
| Generator | A generator returned by a generator function |

Most iterables implement `__iter__()`. Python also supports iteration through the older sequence protocol using indexed `__getitem__()` access.

---

## 20.3 What is an iterator?

An iterator is an object that returns elements one at a time and maintains its current iteration position.

```python
numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))
```

Output:

```text
10
20
30
```

Internally:

```text
List: [10, 20, 30]

First next()  → 10
Second next() → 20
Third next()  → 30
Fourth next() → StopIteration
```

The iterator remembers where it stopped.

---

## 20.4 Iterable vs iterator

| Iterable | Iterator |
|---|---|
| Can provide an iterator | Produces successive values |
| May support repeated iteration | Usually consumed once |
| Does not necessarily track iteration position | Maintains iteration state |
| Supports `iter()` | Supports `iter()` and `next()` |
| Example: List | Example: List iterator |

### Important interview question

**Are all iterators iterable?**

Yes. A compliant iterator implements `__iter__()` and returns itself.

**Are all iterables iterators?**

No.

```python
numbers = [1, 2, 3]

next(numbers)
```

Raises:

```text
TypeError: 'list' object is not an iterator
```

Correct implementation:

```python
next(iter(numbers))
```

Output:

```text
1
```

---

## 20.5 How does a Python `for` loop work internally?

Consider:

```python
for number in [10, 20, 30]:
    print(number)
```

Conceptually, Python performs the following operations:

```python
iterator = iter([10, 20, 30])

while True:

    try:
        number = next(iterator)

    except StopIteration:
        break

    print(number)
```

The internal execution flow is:

```text
Iterable
    ↓
iter()
    ↓
Iterator
    ↓
next()
    ↓
Process Value
    ↓
next()
    ↓
StopIteration
    ↓
Exit Loop
```

This is why Python can iterate over lists, files, generators, database cursors and many other objects through the same syntax.

---

## 20.6 What is `StopIteration`?

`StopIteration` is an exception indicating that an iterator has no more elements.

```python
iterator = iter([10, 20])

print(next(iterator))
print(next(iterator))
print(next(iterator))
```

Output:

```text
10
20
StopIteration
```

You can provide a default value to avoid the exception:

```python
iterator = iter([10])

print(next(iterator, None))
print(next(iterator, None))
```

Output:

```text
10
None
```

This is useful when retrieving the first available result from an iterator.

```python
first_document = next(documents_iterator, None)
```

---

## 20.7 Creating a custom iterator

A custom iterator implements:

```python
__iter__()
__next__()
```

### Example: Countdown iterator

```python
class Countdown:

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):

        if self.current <= 0:
            raise StopIteration

        value = self.current

        self.current -= 1

        return value
```

Usage:

```python
for number in Countdown(5):
    print(number)
```

Output:

```text
5
4
3
2
1
```

### Execution lifecycle

```text
Countdown(5)
     ↓
__iter__()
     ↓
__next__() → 5
__next__() → 4
__next__() → 3
__next__() → 2
__next__() → 1
__next__() → StopIteration
```

The class maintains its internal iteration state using `self.current`.

---

## 20.8 Iterator exhaustion

Predict the output:

```python
numbers = [1, 2, 3]

iterator = iter(numbers)

print(list(iterator))
print(list(iterator))
```

Output:

```text
[1, 2, 3]
[]
```

After the first conversion, the iterator has been exhausted.

Compare this with a list:

```python
numbers = [1, 2, 3]

print(list(numbers))
print(list(numbers))
```

Output:

```text
[1, 2, 3]
[1, 2, 3]
```

A list can produce a fresh iterator every time.

This distinction is particularly important when processing streaming API responses. You cannot generally consume the same response generator twice and expect it to reproduce the original data.

---

# Part B: Generators

## 20.9 What is a generator?

A generator is a special type of iterator that produces values lazily and automatically maintains its execution state between successive operations.

Generators are commonly created using the `yield` keyword.

```python
def generate_numbers():

    yield 10

    yield 20

    yield 30
```

Usage:

```python
generator = generate_numbers()

print(next(generator))
print(next(generator))
print(next(generator))
```

Output:

```text
10
20
30
```

Unlike an ordinary function, a generator function can suspend execution and resume from where it stopped.

---

## 20.10 `yield` vs `return`

### Ordinary function

```python
def get_numbers():
    return [1, 2, 3]
```

The function creates and returns the complete list.

### Generator function

```python
def get_numbers():

    yield 1
    yield 2
    yield 3
```

The function produces values individually when requested.

| `return` | `yield` |
|---|---|
| Terminates ordinary function execution | Suspends generator execution |
| Returns a result | Produces the next value |
| Local execution state is not normally resumed | Local execution state is preserved |
| Common in ordinary functions | Used in generator functions |
| Often returns complete collections | Supports incremental processing |

A generator can also contain `return`, which terminates its execution.

---

## 20.11 How does a generator work internally?

Consider:

```python
def demo():

    print("Starting")

    yield 1

    print("Continuing")

    yield 2

    print("Finishing")
```

Create the generator:

```python
generator = demo()
```

At this point, nothing is printed because the function body has not started executing.

Now:

```python
print(next(generator))
```

Output:

```text
Starting
1
```

Again:

```python
print(next(generator))
```

Output:

```text
Continuing
2
```

Finally:

```python
next(generator)
```

Output:

```text
Finishing
StopIteration
```

### Generator lifecycle

```text
Generator Created
        ↓
next()
        ↓
Execute Until yield
        ↓
Suspend Execution
        ↓
Preserve Local State
        ↓
next()
        ↓
Resume From Previous Position
        ↓
Execute Until Next yield
        ↓
Finish
```

The generator retains its local variables and execution position while suspended.

---

## 20.12 Why are generators memory-efficient?

Suppose you need to process 10 million numbers.

### List approach

```python
numbers = [
    number ** 2
    for number in range(10_000_000)
]
```

This creates and retains all 10 million results.

### Generator approach

```python
numbers = (
    number ** 2
    for number in range(10_000_000)
)
```

This produces each result only when requested.

```text
List:

[Value 1][Value 2][Value 3] ... [Value 10,000,000]

Generator:

Produce Value 1
     ↓
Consume
     ↓
Produce Value 2
     ↓
Consume
```

### Comparison

| Property | List | Generator |
|---|---|---|
| Evaluation | Eager | Lazy |
| Memory | O(n) for stored results | Often O(1) additional working memory |
| Random access | Supported | Not ordinarily supported |
| Reuse | Multiple iterations | Generally single consumption |
| Initialization | Materializes elements | Usually inexpensive |
| Best use | Repeated access | Large sequential workloads |

Generators do not automatically guarantee constant memory usage. A generator may still retain large internal objects, and consumers may accumulate all its results.

---

## 20.13 What is lazy evaluation?

Lazy evaluation means delaying computation until the result is actually needed.

```python
def generate_squares():

    for number in range(1000000):

        print("Calculating", number)

        yield number ** 2
```

```python
generator = generate_squares()

print(next(generator))
```

Output:

```text
Calculating 0
0
```

Only the first value is calculated.

The remaining 999,999 values have not yet been generated.

This is particularly useful when you may not need every element of a large dataset.

---

## 20.14 Generator expressions

List comprehension:

```python
squares = [
    x ** 2
    for x in range(5)
]
```

Generator expression:

```python
squares = (
    x ** 2
    for x in range(5)
)
```

Both can produce:

```text
0, 1, 4, 9, 16
```

However, the generator expression does not immediately materialize all values.

### Practical example

```python
total = sum(
    record["revenue"]
    for record in records
)
```

This avoids creating an unnecessary intermediate list of revenue values.

---

# Part C: Advanced Generator Concepts

## 20.15 Infinite generators

Generators can represent potentially unlimited sequences without storing all their values.

```python
def infinite_counter():

    number = 0

    while True:

        yield number

        number += 1
```

```python
counter = infinite_counter()

print(next(counter))
print(next(counter))
print(next(counter))
```

Output:

```text
0
1
2
```

You should not convert an infinite generator into a list.

```python
list(infinite_counter())
```

This would continue allocating memory until interrupted or until the process runs out of memory.

### Safely consume a limited number of values

```python
from itertools import islice

result = list(
    islice(infinite_counter(), 5)
)

print(result)
```

Output:

```text
[0, 1, 2, 3, 4]
```

---

## 20.16 What is `yield from`?

`yield from` delegates iteration to another iterable or generator.

### Without `yield from`

```python
def generate():

    for number in [1, 2, 3]:
        yield number

    for number in [4, 5, 6]:
        yield number
```

### With `yield from`

```python
def generate():

    yield from [1, 2, 3]

    yield from [4, 5, 6]
```

```python
print(list(generate()))
```

Output:

```text
[1, 2, 3, 4, 5, 6]
```

### Practical application: Flatten nested data

```python
def flatten_batches(batches):

    for batch in batches:

        yield from batch
```

```python
batches = [
    ["DOC1", "DOC2"],
    ["DOC3", "DOC4"],
    ["DOC5"]
]

print(list(flatten_batches(batches)))
```

Output:

```text
['DOC1', 'DOC2', 'DOC3', 'DOC4', 'DOC5']
```

When delegating to another generator, `yield from` can also forward operations such as `send()`, `throw()` and `close()` and receive the subgenerator's return value.

---

## 20.17 What is `send()`?

Generators can receive values as well as produce them.

```python
def accumulator():

    total = 0

    while True:

        value = yield total

        total += value
```

Usage:

```python
generator = accumulator()

print(next(generator))

print(generator.send(10))

print(generator.send(20))

print(generator.send(5))
```

Output:

```text
0
10
30
35
```

### Internal working

```text
next()
  ↓
yield 0
  ↓
send(10)
  ↓
value = 10
total = 10
  ↓
yield 10
  ↓
send(20)
  ↓
value = 20
total = 30
  ↓
yield 30
```

The first call initializes the generator and advances it to the first `yield`.

You cannot send a non-`None` value to a generator that has not yet started.

---

## 20.18 What is `throw()`?

`throw()` injects an exception at the generator's suspended execution point.

```python
def generator_function():

    try:

        yield 1

    except ValueError:

        yield "Recovered"
```

```python
generator = generator_function()

print(next(generator))

print(
    generator.throw(
        ValueError("Invalid input")
    )
)
```

Output:

```text
1
Recovered
```

This is an advanced mechanism for interacting with generator execution.

For ordinary application error handling, straightforward exceptions and explicit control flow are often easier to maintain.

---

## 20.19 What is `close()`?

`close()` requests that a generator terminate by injecting `GeneratorExit` at its suspended execution point.

```python
def stream_data():

    try:

        yield "Chunk 1"

        yield "Chunk 2"

    finally:

        print("Cleaning up resources")
```

Usage:

```python
generator = stream_data()

print(next(generator))

generator.close()
```

Output:

```text
Chunk 1
Cleaning up resources
```

The `finally` block is useful for releasing resources associated with generator execution.

---

## 20.20 Can a generator return a value?

Yes. A synchronous generator can return a final value.

```python
def generate():

    yield 1

    yield 2

    return "Completed"
```

When the generator terminates, the return value is attached to `StopIteration`.

```python
generator = generate()

while True:

    try:

        print(next(generator))

    except StopIteration as exc:

        print(exc.value)

        break
```

Output:

```text
1
2
Completed
```

An ordinary `for` loop consumes yielded values and does not expose this final return value.

**Important:** Asynchronous generators do not support returning a nonempty value.

---

## 20.21 Iterator vs generator

| Iterator | Generator |
|---|---|
| Can be implemented using a class | Commonly implemented using `yield` |
| Explicitly maintains iteration state | Python preserves suspended execution state |
| Requires `__iter__()` and `__next__()` | Implements the iterator protocol automatically |
| Can provide custom iterator behaviour | Provides convenient lazy execution |
| Often more boilerplate | Usually more concise |

### Custom iterator

```python
class Squares:

    def __init__(self, limit):

        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):

        if self.current >= self.limit:
            raise StopIteration

        result = self.current ** 2

        self.current += 1

        return result
```

### Equivalent generator

```python
def squares(limit):

    for number in range(limit):

        yield number ** 2
```

The generator version is significantly simpler.

---

# Part D: Practical Generator Applications

## 20.22 Processing a large CSV file

Suppose you have a 20 GB transaction CSV file.

Loading the complete file into a Python list may exceed available RAM.

### Inefficient approach

```python
import csv

with open("transactions.csv") as file:

    records = list(
        csv.DictReader(file)
    )
```

### Memory-efficient approach

```python
import csv


def read_transactions(file_path):

    with open(
        file_path,
        encoding="utf-8",
        newline=""
    ) as file:

        reader = csv.DictReader(file)

        yield from reader
```

Usage:

```python
for transaction in read_transactions(
    "transactions.csv"
):

    process(transaction)
```

The application processes one transaction at a time rather than retaining the complete file.

Memory consumption depends on the current record size, buffering and what `process()` retains.

---

## 20.23 Build a memory-efficient batching generator

This is directly applicable to your judicial document ingestion and Claude batch-processing workflows.

```python
from itertools import islice


def batch_iterator(iterable, batch_size):

    if batch_size <= 0:

        raise ValueError(
            "Batch size must be positive"
        )

    iterator = iter(iterable)

    while True:

        batch = list(
            islice(iterator, batch_size)
        )

        if not batch:
            return

        yield batch
```

Usage:

```python
documents = (
    f"DOC_{i}"
    for i in range(10)
)

for batch in batch_iterator(
    documents,
    batch_size=3
):

    print(batch)
```

Output:

```text
['DOC_0', 'DOC_1', 'DOC_2']
['DOC_3', 'DOC_4', 'DOC_5']
['DOC_6', 'DOC_7', 'DOC_8']
['DOC_9']
```

Unlike a slicing-based batching function, this implementation can work with lazy iterables that do not support `len()` or indexing.

Python 3.12 also introduced `itertools.batched()` for convenient batching.

```python
from itertools import batched

for batch in batched(range(10), 3):
    print(batch)
```

Output:

```text
(0, 1, 2)
(3, 4, 5)
(6, 7, 8)
(9,)
```

---

## 20.24 Generator pipelines

Multiple generators can be connected to create a processing pipeline.

### Example: Business transaction processing

```python
def read_records(records):

    yield from records
```

```python
def filter_valid_records(records):

    for record in records:

        if record["status"] == "completed":

            yield record
```

```python
def calculate_profit(records):

    for record in records:

        yield {

            "id": record["id"],

            "profit": (
                record["revenue"]
                - record["expenses"]
            )
        }
```

Assemble the pipeline:

```python
pipeline = calculate_profit(

    filter_valid_records(

        read_records(records)

    )
)
```

```python
for result in pipeline:

    save_result(result)
```

### Architecture

```text
Data Source
     ↓
Generator: Read Records
     ↓
Generator: Validate Records
     ↓
Generator: Transform Records
     ↓
Consumer: Save Results
```

Each stage produces information on demand.

This forms the foundation of memory-efficient ETL and document-processing systems.

---

## 20.25 Generator memory benchmarking

```python
import tracemalloc


def measure_memory(operation):

    tracemalloc.start()

    result = operation()

    current, peak = (
        tracemalloc.get_traced_memory()
    )

    tracemalloc.stop()

    return {

        "result": result,

        "peak_mib": (
            peak / (1024 ** 2)
        )
    }
```

Compare list-based processing:

```python
list_result = measure_memory(

    lambda: sum(
        [x ** 2 for x in range(1000000)]
    )
)
```

With generator-based processing:

```python
generator_result = measure_memory(

    lambda: sum(
        x ** 2 for x in range(1000000)
    )
)
```

```python
print(list_result)

print(generator_result)
```

Both calculate the same mathematical result, but the generator version avoids storing one million intermediate integer objects.

This benchmark measures traced Python allocations, not all operating-system or native-library memory usage.

---

# Part E: The `itertools` Module

## 20.26 What is `itertools`?

`itertools` is a built-in Python module providing efficient iterator-based operations.

It is particularly useful when processing large datasets and constructing data pipelines.

| Function | Purpose |
|---|---|
| `count()` | Generate consecutive values indefinitely |
| `cycle()` | Repeatedly iterate over values |
| `repeat()` | Repeat an object |
| `chain()` | Combine multiple iterables |
| `islice()` | Lazily select a portion of an iterable |
| `batched()` | Group values into batches |
| `groupby()` | Group consecutive matching elements |
| `product()` | Cartesian product |
| `combinations()` | Select combinations |
| `permutations()` | Generate ordered arrangements |
| `accumulate()` | Generate cumulative results |
| `tee()` | Create independently advancing iterators |

---

## 20.27 `chain()`

Combine multiple iterables without constructing a merged list.

```python
from itertools import chain

documents1 = ["DOC1", "DOC2"]

documents2 = ["DOC3", "DOC4"]

for document in chain(
    documents1,
    documents2
):

    print(document)
```

Output:

```text
DOC1
DOC2
DOC3
DOC4
```

Useful when combining records from multiple data sources.

---

## 20.28 `groupby()`

```python
from itertools import groupby

records = [
    ("West", 1000),
    ("West", 2000),
    ("South", 3000)
]

for region, group in groupby(

    records,

    key=lambda record: record[0]
):

    total = sum(
        record[1]
        for record in group
    )

    print(region, total)
```

Output:

```text
West 3000
South 3000
```

### Important interview point

`itertools.groupby()` groups consecutive elements with the same key.

If the input is:

```python
["West", "South", "West"]
```

It creates three groups, not two.

This differs from ordinary SQL `GROUP BY` and Pandas `groupby()`.

Sort the records first if you need all matching keys grouped together, unless the source already guarantees the required ordering.

---

## 20.29 `accumulate()`

Generate cumulative totals.

```python
from itertools import accumulate

monthly_revenue = [
    100000,
    200000,
    150000
]

print(
    list(accumulate(monthly_revenue))
)
```

Output:

```text
[100000, 300000, 450000]
```

Useful for cumulative business reporting, running totals and year-to-date calculations.

---

## 20.30 Does `tee()` copy an iterator without memory overhead?

No.

```python
from itertools import tee

a, b = tee(
    iter([1, 2, 3])
)
```

The resulting iterators can advance independently.

However, if one iterator advances significantly ahead of the other, Python may need to buffer values until the slower iterator consumes them.

Therefore, `tee()` can consume substantial memory depending on the usage pattern.

For large LLM streams, do not assume that duplicating an iterator using `tee()` provides free duplication.

---

# Part F: Decorators

## 20.31 What is a decorator?

A decorator is a callable that receives a function or class and returns a replacement or modified version.

Decorators allow developers to add reusable behaviour without rewriting the original function.

### Layman's example

Suppose an employee performs the following activity:

```text
Generate Monthly Report
```

Management introduces additional requirements:

```text
Record Start Time
        ↓
Generate Monthly Report
        ↓
Record End Time
        ↓
Save Execution Logs
```

The original report generation logic remains the same. Additional behaviour surrounds it.

That is the basic idea behind a decorator.

---

## 20.32 Prerequisites for understanding decorators

Python decorators depend heavily on three concepts covered in Topic 18.

| Concept | Meaning |
|---|---|
| First-class functions | Functions can be assigned and passed around |
| Higher-order functions | Functions can accept or return other functions |
| Closures | Functions can retain access to enclosing variables |

### Function as an argument

```python
def greet():
    return "Hello"


def execute(function):

    return function()


print(execute(greet))
```

Output:

```text
Hello
```

### Function returning another function

```python
def outer():

    def inner():

        return "Inner function"

    return inner
```

```python
function = outer()

print(function())
```

Output:

```text
Inner function
```

Decorators combine these capabilities.

---

## 20.33 Your first decorator

```python
def log_execution(function):

    def wrapper():

        print("Execution started")

        result = function()

        print("Execution completed")

        return result

    return wrapper
```

Apply it manually:

```python
def generate_report():

    print("Generating report")


generate_report = log_execution(
    generate_report
)
```

Execute:

```python
generate_report()
```

Output:

```text
Execution started
Generating report
Execution completed
```

### Using decorator syntax

```python
@log_execution
def generate_report():

    print("Generating report")
```

The `@` syntax performs the decoration when the function definition executes.

Conceptually:

```python
generate_report = log_execution(
    generate_report
)
```

---

## 20.34 Decorators accepting arbitrary arguments

The previous wrapper only supports functions without arguments.

To support different function signatures:

```python
def log_execution(function):

    def wrapper(*args, **kwargs):

        print("Execution started")

        result = function(
            *args,
            **kwargs
        )

        print("Execution completed")

        return result

    return wrapper
```

Usage:

```python
@log_execution
def calculate_profit(revenue, expenses):

    return revenue - expenses
```

```python
print(
    calculate_profit(100000, 70000)
)
```

Output:

```text
Execution started
Execution completed
30000
```

This reusable wrapper can decorate many different functions.

---

## 20.35 What is `functools.wraps`?

Consider the following decorator.

```python
def decorator(function):

    def wrapper(*args, **kwargs):

        return function(
            *args,
            **kwargs
        )

    return wrapper
```

```python
@decorator
def calculate_revenue():

    """Calculate total revenue."""

    return 100000
```

```python
print(calculate_revenue.__name__)
print(calculate_revenue.__doc__)
```

Output:

```text
wrapper
None
```

The wrapper has replaced the original function's metadata.

### Correct implementation

```python
from functools import wraps


def decorator(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        return function(
            *args,
            **kwargs
        )

    return wrapper
```

Now the output is:

```text
calculate_revenue
Calculate total revenue.
```

`wraps()` preserves selected metadata and exposes the original wrapped function through `__wrapped__`.

This is important for debugging, documentation, introspection and framework integrations such as FastAPI.

---

# Part G: Practical Production Decorators

## 20.36 Execution-time decorator

```python
import time
from functools import wraps


def measure_time(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        started = time.perf_counter()

        try:

            return function(
                *args,
                **kwargs
            )

        finally:

            elapsed = (
                time.perf_counter()
                - started
            )

            print(
                f"{function.__name__}: "
                f"{elapsed:.4f} seconds"
            )

    return wrapper
```

Usage:

```python
@measure_time
def calculate_total():

    return sum(range(1_000_000))


calculate_total()
```

The decorator measures execution time without modifying the underlying calculation.

Using `finally` ensures timing information is recorded even when the function raises an exception.

### Applications in AI engineering

| Function | Metric to measure |
|---|---|
| `retrieve_documents()` | Retrieval latency |
| `call_llm()` | Model execution latency |
| `extract_pdf()` | Document extraction duration |
| `generate_embeddings()` | Embedding latency |
| `save_results()` | Database write duration |
| `generate_report()` | Report generation time |

---

## 20.37 Decorators with arguments

Suppose you want configurable logging levels.

```python
from functools import wraps


def log(level):

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            print(
                f"[{level}] "
                f"Executing {function.__name__}"
            )

            return function(
                *args,
                **kwargs
            )

        return wrapper

    return decorator
```

Usage:

```python
@log(level="INFO")
def generate_report():

    return "Report generated"
```

```python
print(generate_report())
```

Output:

```text
[INFO] Executing generate_report
Report generated
```

### Why are three nested functions required?

```text
log(level)
     ↓
Captures decorator configuration
     ↓
decorator(function)
     ↓
Receives original function
     ↓
wrapper(*args, **kwargs)
     ↓
Receives actual call arguments
```

The first two stages execute when applying the decorator. The wrapper executes whenever the decorated function is called.

---

## 20.38 Retry decorator

Retries are extremely useful when working with external APIs, web scraping, AWS services and LLM providers.

```python
import time
import random

from functools import wraps


def retry(
    attempts=3,
    delay=1,
    exceptions=(TimeoutError,)
):

    if attempts < 1 or delay < 0:
        raise ValueError("Invalid retry configuration")

    def decorator(function):

        @wraps(function)
        def wrapper(*args, **kwargs):

            for attempt in range(attempts):

                try:

                    return function(
                        *args,
                        **kwargs
                    )

                except exceptions:

                    if attempt == attempts - 1:
                        raise

                    backoff = delay * (2 ** attempt)

                    jitter = random.uniform(
                        0,
                        backoff * 0.2
                    )

                    time.sleep(
                        backoff + jitter
                    )

        return wrapper

    return decorator
```

Usage:

```python
@retry(
    attempts=3,
    delay=1,
    exceptions=(TimeoutError, ConnectionError)
)
def fetch_data():

    return call_external_api()
```

### Exponential backoff

Ignoring random jitter:

| Failed attempt | Waiting time |
|---|---:|
| First | 1 second |
| Second | 2 seconds |
| Third | No further retry if limit reached |

### Production considerations

Only retry transient errors. Respect provider-supplied retry instructions, configure maximum delays and execution deadlines, and avoid retrying non-idempotent operations unless duplicate side effects are controlled.

A failed network response does not necessarily mean the remote operation did not execute.

---

## 20.39 Multiple decorators and execution order

This is a very common interview question.

```python
from functools import wraps


def decorator_a(function):

    @wraps(function)
    def wrapper():

        print("A before")

        function()

        print("A after")

    return wrapper


def decorator_b(function):

    @wraps(function)
    def wrapper():

        print("B before")

        function()

        print("B after")

    return wrapper
```

```python
@decorator_a
@decorator_b
def execute():

    print("Original function")
```

```python
execute()
```

Output:

```text
A before
B before
Original function
B after
A after
```

### Why?

Python applies the decorators from the bottom upward.

```python
execute = decorator_a(
    decorator_b(execute)
)
```

During execution, the outer wrapper runs first.

```text
Decorator A Before
        ↓
Decorator B Before
        ↓
Original Function
        ↓
Decorator B After
        ↓
Decorator A After
```

### Practical importance

Consider:

```python
@measure_time
@retry(attempts=3)
def call_llm():
    ...
```

The timing decorator measures the complete logical operation, including retries and waiting periods.

Reverse the order:

```python
@retry(attempts=3)
@measure_time
def call_llm():
    ...
```

Now each individual attempt is measured separately.

Both implementations are valid, but they measure different things.

---

# Part H: Caching Decorators

## 20.40 What is memoization?

Memoization stores the results of previous function calls and reuses them when the function receives equivalent arguments.

```text
Function Called
       ↓
Check Cache
       ↓
Cached Result Available?
     /       \
   Yes        No
    ↓          ↓
 Return      Calculate
 Result      Result
                ↓
             Cache Result
```

Memoization is most appropriate for functions whose outputs can be safely reused for the same inputs.

---

## 20.41 What is `lru_cache`?

LRU stands for **Least Recently Used**.

Python provides `functools.lru_cache` to cache function results and evict least-recently-used entries when the configured capacity is reached.

```python
from functools import lru_cache


@lru_cache(maxsize=128)
def fibonacci(n):

    if n <= 1:
        return n

    return (
        fibonacci(n - 1)
        + fibonacci(n - 2)
    )
```

```python
print(fibonacci(30))

print(fibonacci.cache_info())
```

Output:

```text
832040
```

The cache information also reports hits, misses, maximum size and current size.

### Without memoization

The naive recursive Fibonacci algorithm repeatedly calculates the same values and has exponential time complexity.

### With memoization

Each distinct Fibonacci value can be calculated once and reused, giving approximately O(n) time and O(n) additional space when the cache is large enough for the workload.

---

## 20.42 `cache` vs `lru_cache`

```python
from functools import cache


@cache
def square(number):

    return number ** 2
```

| `cache` | `lru_cache` |
|---|---|
| Unbounded cache | Can have bounded capacity |
| Never evicts entries automatically | Can evict least-recently-used entries |
| Suitable for limited argument spaces | Suitable when memory must be bounded |
| Equivalent to `lru_cache(maxsize=None)` | Configurable maximum size |

Useful cache methods:

```python
square.cache_info()

square.cache_clear()
```

---

## 20.43 What are the limitations of `lru_cache`?

### Arguments must be hashable

```python
from functools import lru_cache


@lru_cache
def process(data):

    return sum(data)
```

```python
process([1, 2, 3])
```

Raises:

```text
TypeError: unhashable type: 'list'
```

A tuple can be used if its elements are hashable:

```python
process((1, 2, 3))
```

Output:

```text
6
```

### Other limitations

| Limitation | Explanation |
|---|---|
| Process-local | Not automatically shared across servers or workers |
| No native TTL | Results do not expire based on age |
| Stale data | External information may change |
| Memory retention | Cached arguments and results remain referenced |
| Concurrent misses | A function may execute more than once before its result is cached |
| Async incompatibility | Directly caching an async function caches coroutine objects, not completed results |

### Important interview question

**Can you directly apply `lru_cache` to an asynchronous LLM function?**

You should generally avoid doing so.

```python
@lru_cache
async def call_llm(prompt):
    ...
```

The cache stores the coroutine object returned by the async function. Awaiting the same already-consumed coroutine again can raise a runtime error.

Use an async-aware caching implementation or cache completed results explicitly.

For distributed LLM applications, Redis is often a more appropriate response-cache infrastructure.

---

# Part I: Asynchronous Decorators

## 20.44 What is an asynchronous decorator?

An asynchronous decorator wraps a coroutine function while preserving its asynchronous execution behaviour.

### Incorrect implementation

```python
import time


def measure_time(function):

    def wrapper(*args, **kwargs):

        started = time.perf_counter()

        result = function(
            *args,
            **kwargs
        )

        print(
            time.perf_counter() - started
        )

        return result

    return wrapper
```

If `function` is asynchronous, this wrapper measures coroutine creation rather than the actual awaited execution.

### Correct implementation

```python
import time

from functools import wraps


def async_measure_time(function):

    @wraps(function)
    async def wrapper(*args, **kwargs):

        started = time.perf_counter()

        try:

            return await function(
                *args,
                **kwargs
            )

        finally:

            elapsed = (
                time.perf_counter()
                - started
            )

            print(
                f"{function.__name__}: "
                f"{elapsed:.3f} seconds"
            )

    return wrapper
```

Usage:

```python
import asyncio


@async_measure_time
async def call_llm():

    await asyncio.sleep(2)

    return "Generated response"


async def main():

    print(await call_llm())


asyncio.run(main())
```

Expected output:

```text
call_llm: 2.00... seconds
Generated response
```

The sleep simulates a model API request.

---

## 20.45 Asynchronous retry decorator

```python
import asyncio
import random

from functools import wraps


def async_retry(
    attempts=3,
    delay=1,
    exceptions=(TimeoutError,)
):

    if attempts < 1 or delay < 0:
        raise ValueError("Invalid retry configuration")

    def decorator(function):

        @wraps(function)
        async def wrapper(*args, **kwargs):

            for attempt in range(attempts):

                try:

                    return await function(
                        *args,
                        **kwargs
                    )

                except exceptions:

                    if attempt == attempts - 1:
                        raise

                    backoff = delay * (2 ** attempt)

                    jitter = random.uniform(
                        0,
                        backoff * 0.2
                    )

                    await asyncio.sleep(
                        backoff + jitter
                    )

        return wrapper

    return decorator
```

Usage:

```python
@async_retry(
    attempts=3,
    exceptions=(TimeoutError, ConnectionError)
)
async def retrieve_documents(question):

    return await call_retrieval_api(
        question
    )
```

### Why use `asyncio.sleep()` instead of `time.sleep()`?

| `time.sleep()` | `asyncio.sleep()` |
|---|---|
| Blocks the calling thread | Suspends the current coroutine |
| Can block the event loop | Allows other coroutines to execute |
| Suitable for synchronous code | Suitable for asynchronous workflows |

This is particularly relevant to your `safe_bedrock_retrieve()` implementation and other LLM integrations requiring retry and backoff mechanisms.

Production retry handlers should use the actual exception classes exposed by the relevant SDK.

---

## 20.46 Concurrency-limiting decorator

```python
import asyncio

from functools import wraps


def limit_concurrency(limit):

    if limit <= 0:
        raise ValueError("Limit must be positive")

    semaphore = asyncio.Semaphore(limit)

    def decorator(function):

        @wraps(function)
        async def wrapper(*args, **kwargs):

            async with semaphore:

                return await function(
                    *args,
                    **kwargs
                )

        return wrapper

    return decorator
```

Usage:

```python
@limit_concurrency(10)
async def analyze_document(document):

    return await call_llm(document)
```

This limits simultaneous calls passing through the shared semaphore.

It does not enforce requests-per-minute or tokens-per-minute limits, and it is not automatically shared between processes.

This implementation is intended for a single event-loop lifecycle.

---

## 20.47 Class-based decorators

Decorators can also be implemented using classes.

```python
from functools import update_wrapper


class CountCalls:

    def __init__(self, function):

        self.function = function

        self.count = 0

        update_wrapper(self, function)

    def __call__(self, *args, **kwargs):

        self.count += 1

        return self.function(
            *args,
            **kwargs
        )
```

Usage:

```python
@CountCalls
def generate_report():

    return "Report generated"


generate_report()
generate_report()
generate_report()

print(generate_report.count)
```

Output:

```text
3
```

Class-based decorators are useful when the wrapper needs to maintain persistent state.

This simple example is intended for standalone functions and is not thread-safe. Supporting ordinary bound instance methods requires additional descriptor handling.

---

# Part J: Asynchronous Iterators and Generators

This is one of the most important sections for your existing FastAPI and Claude streaming architecture.

## 20.48 Why do we need asynchronous generators?

Suppose an LLM API sends its response gradually.

```text
Second 1 → "The"

Second 2 → " agreement"

Second 3 → " expires"

Second 4 → " in December."
```

Your application should forward each available piece instead of waiting for the entire response.

However, waiting for network data should not block the entire event loop.

Asynchronous generators combine:

- Incremental value generation using `yield`.
- Non-blocking waiting using `await`.

---

## 20.49 Synchronous generator vs asynchronous generator

### Synchronous generator

```python
def generate():

    for number in range(3):

        yield number
```

Consume using:

```python
for number in generate():

    print(number)
```

### Asynchronous generator

```python
import asyncio


async def generate():

    for number in range(3):

        await asyncio.sleep(1)

        yield number
```

Consume using:

```python
async def main():

    async for number in generate():

        print(number)


asyncio.run(main())
```

Output:

```text
0
1
2
```

Each value becomes available approximately one second apart.

---

## 20.50 Asynchronous iterator protocol

| Synchronous | Asynchronous |
|---|---|
| `__iter__()` | `__aiter__()` |
| `__next__()` | `__anext__()` |
| `iter()` | `aiter()` |
| `next()` | `anext()` |
| `StopIteration` | `StopAsyncIteration` |
| `for` | `async for` |

### Custom asynchronous iterator

```python
import asyncio


class AsyncCounter:

    def __init__(self, limit):

        self.limit = limit

        self.current = 0

    def __aiter__(self):

        return self

    async def __anext__(self):

        if self.current >= self.limit:

            raise StopAsyncIteration

        await asyncio.sleep(1)

        value = self.current

        self.current += 1

        return value
```

Usage:

```python
async def main():

    async for value in AsyncCounter(3):

        print(value)


asyncio.run(main())
```

Output:

```text
0
1
2
```

---

## 20.51 How does `async for` work internally?

Conceptually:

```python
iterator = aiter(async_iterable)

while True:

    try:

        value = await anext(iterator)

    except StopAsyncIteration:

        break

    print(value)
```

Unlike ordinary iteration, the next value may not be immediately available.

While awaiting it, the event loop can schedule other eligible tasks.

This is why asynchronous iteration is suitable for streaming API responses, asynchronous database cursors and network event streams.

---

## 20.52 Coroutine vs asynchronous generator

This distinction is important.

### Coroutine function

```python
async def fetch_data():

    return "Complete result"
```

Usage:

```python
result = await fetch_data()
```

### Asynchronous generator function

```python
async def stream_data():

    yield "Chunk 1"

    yield "Chunk 2"
```

Usage:

```python
async for chunk in stream_data():

    print(chunk)
```

| Coroutine | Asynchronous generator |
|---|---|
| Returns a result through `await` | Produces values through asynchronous iteration |
| Typically uses `return` | Uses `yield` |
| Coroutine object is awaitable | Async generator object is asynchronously iterable |
| Suitable for one completed API response | Suitable for streaming responses |

### Common mistake

```python
result = await stream_data()
```

Raises a `TypeError` because the async generator itself is not an ordinary coroutine.

---

## 20.53 Can an asynchronous generator use `return`?

Yes, but only without a return value.

Valid:

```python
async def generate():

    yield "Chunk 1"

    return
```

Invalid:

```python
async def generate():

    yield "Chunk 1"

    return "Completed"
```

Raises:

```text
SyntaxError: 'return' with value in async generator
```

This is particularly relevant to an error you previously encountered while implementing asynchronous Interact streaming.

If you need to communicate completion metadata, yield a final structured event.

```python
async def generate():

    yield {
        "type": "text_delta",
        "text": "Analysis result"
    }

    yield {
        "type": "message_stop",
        "status": "completed"
    }
```

The consumer can distinguish content events from lifecycle events.

---

## 20.54 Closing asynchronous generators

Asynchronous generators provide `aclose()` for cleanup.

```python
async def stream():

    try:

        yield "First chunk"

        yield "Second chunk"

    finally:

        print("Closing stream")
```

```python
async def main():

    generator = stream()

    print(await anext(generator))

    await generator.aclose()
```

Expected output:

```text
First chunk
Closing stream
```

Other advanced methods include:

| Method | Purpose |
|---|---|
| `asend()` | Send a value into the async generator |
| `athrow()` | Inject an exception |
| `aclose()` | Close the generator asynchronously |

Unlike synchronous generators, asynchronous generators do not support `yield from`. Use `async for` and yield the received values explicitly.

---

# Part K: Streaming LLM Responses Using FastAPI

## 20.55 How does a streaming response work?

Consider the architecture of your Interact application.

```text
User Submits Question
          ↓
Django / FastAPI
          ↓
Claude Streaming API
          ↓
Asynchronous Generator
          ↓
Redis Streams / SSE
          ↓
Next.js Frontend
          ↓
Incremental Answer Display
```

Each component processes information incrementally rather than waiting for the complete LLM response.

---

## 20.56 Basic FastAPI streaming endpoint

```python
import asyncio

from fastapi import FastAPI
from fastapi.responses import StreamingResponse


app = FastAPI()


async def generate_response():

    words = [
        "Artificial ",
        "intelligence ",
        "automates ",
        "complex ",
        "tasks."
    ]

    for word in words:

        await asyncio.sleep(0.5)

        yield word


@app.get("/stream")
async def stream():

    return StreamingResponse(

        generate_response(),

        media_type="text/plain"
    )
```

Run:

```bash
uvicorn main:app --reload
```

Test:

```bash
curl -N http://127.0.0.1:8000/stream
```

The simulated response is delivered incrementally.

---

## 20.57 Server-Sent Events using generators

SSE is useful when you need to send structured events rather than plain text.

```python
import asyncio
import json

from fastapi import FastAPI
from fastapi.responses import StreamingResponse


app = FastAPI()


async def event_generator():

    chunks = [
        "The",
        " agreement",
        " is valid",
        " for 36 months."
    ]

    for chunk in chunks:

        event = {

            "type": "text_delta",

            "text": chunk
        }

        yield (
            f"data: {json.dumps(event)}\n\n"
        )

        await asyncio.sleep(0.5)

    completed = {

        "type": "message_stop",

        "status": "completed"
    }

    yield (
        f"data: {json.dumps(completed)}\n\n"
    )


@app.get("/events")
async def events():

    return StreamingResponse(

        event_generator(),

        media_type="text/event-stream"
    )
```

### Why are two newline characters required?

SSE events are separated by a blank line.

```text
data: {"type": "text_delta", "text": "The"}

data: {"type": "text_delta", "text": " agreement"}

data: {"type": "message_stop", "status": "completed"}
```

The frontend can parse each event independently.

For production streaming, proxy buffering, reconnection, authentication, heartbeat events and cancellation must also be considered.

---

## 20.58 Streaming with Anthropic Claude

A simplified asynchronous integration using the SDK's streaming context manager:

```python
import os
import json

from anthropic import AsyncAnthropic


client = AsyncAnthropic()


async def stream_claude(question):

    async with client.messages.stream(

        model=os.environ["ANTHROPIC_MODEL"],

        max_tokens=1000,

        messages=[
            {
                "role": "user",
                "content": question
            }
        ]

    ) as stream:

        async for text in stream.text_stream:

            event = {

                "type": "text_delta",

                "text": text
            }

            yield (
                f"data: {json.dumps(event)}\n\n"
            )

        message = await stream.get_final_message()

        event = {

            "type": "message_stop",

            "input_tokens": (
                message.usage.input_tokens
            ),

            "output_tokens": (
                message.usage.output_tokens
            )
        }

        yield (
            f"data: {json.dumps(event)}\n\n"
        )
```

This demonstrates how the three concepts work together.

| Concept | Responsibility |
|---|---|
| Coroutine | Wait for asynchronous operations |
| Async generator | Produce incremental response events |
| Async context manager | Manage streaming connection lifecycle |

The example omits tool calls, citations, cached-token accounting, authentication and application-specific error handling.

---

## 20.59 Handling client disconnection

Suppose the user closes the browser while a response is generating.

Without appropriate cancellation, the backend may continue performing expensive operations unnecessarily.

```python
import asyncio
import json


async def stream_response(
    request,
    source,
    session_id
):

    try:

        async for chunk in source:

            if await request.is_disconnected():

                return

            yield (
                f"data: {json.dumps(chunk)}\n\n"
            )

    except asyncio.CancelledError:

        # Record cancellation where appropriate.

        raise

    finally:

        await source.aclose()
```

This example assumes that `source` exposes `aclose()`.

### Important limitations

Checking disconnection between chunks does not guarantee immediate cancellation while waiting for a slow upstream operation.

A production implementation may need task cancellation, provider-specific stream closure, distributed cancellation events and reliable persistence of the session's terminal state.

For your Interact application, this relates to `RUNNING_INTERACT_TASKS`, cancellation events, session IDs and partial-response persistence.

---

# Part L: Context Managers

## 20.60 What is a context manager?

A context manager manages resources before, during and after a block of code.

The most familiar example is:

```python
with open("report.txt") as file:

    content = file.read()
```

The file is automatically closed when execution exits the context, even if an exception occurs inside the block.

### Without a context manager

```python
file = open("report.txt")

try:

    content = file.read()

finally:

    file.close()
```

The `with` statement provides a cleaner way to express this lifecycle.

---

## 20.61 Why are context managers important?

| Resource | Cleanup requirement |
|---|---|
| File | Close file descriptor |
| Database connection | Release or close connection |
| Database transaction | Commit or roll back |
| Thread lock | Release lock |
| HTTP client | Close connections |
| LLM response stream | Release streaming connection |
| Temporary directory | Delete temporary files |
| Local inference runtime | Release owned resources appropriately |

Improper resource management can cause connection leaks, locked resources, memory pressure and unstable applications.

---

## 20.62 Context manager protocol

A synchronous context manager typically implements:

```python
__enter__()
__exit__()
```

### Custom context manager

```python
class ResourceManager:

    def __enter__(self):

        print("Acquiring resource")

        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback
    ):

        print("Releasing resource")

        return False
```

Usage:

```python
with ResourceManager() as resource:

    print("Using resource")
```

Output:

```text
Acquiring resource
Using resource
Releasing resource
```

### Internal execution

```text
with ResourceManager()
           ↓
       __enter__()
           ↓
     Execute with block
           ↓
        __exit__()
           ↓
     Release resources
```

The value returned by `__enter__()` is assigned to the variable after `as`.

If `__enter__()` itself fails, `__exit__()` is not automatically called for that failed entry.

---

## 20.63 What are the arguments to `__exit__()`?

```python
def __exit__(
    self,
    exc_type,
    exc_value,
    traceback
):
    ...
```

| Argument | Meaning |
|---|---|
| `exc_type` | Exception class |
| `exc_value` | Exception instance |
| `traceback` | Exception traceback |

If the block completes normally, these values are `None`.

### Returning `True` vs `False`

| Return value | Behaviour |
|---|---|
| Truthy | Suppresses an exception from the context block |
| Falsy or `None` | Allows the exception to propagate |

Example:

```python
class SuppressValueError:

    def __enter__(self):

        return self

    def __exit__(
        self,
        exc_type,
        exc_value,
        traceback
    ):

        return exc_type is ValueError
```

```python
with SuppressValueError():

    raise ValueError("Invalid value")

print("Execution continues")
```

Output:

```text
Execution continues
```

Do not suppress important failures indiscriminately in production systems.

---

## 20.64 Context managers using `contextlib`

You do not always need to create a class.

Python provides the `contextmanager` decorator.

```python
from contextlib import contextmanager


@contextmanager
def managed_resource():

    print("Acquiring resource")

    try:

        yield "Resource available"

    finally:

        print("Releasing resource")
```

Usage:

```python
with managed_resource() as resource:

    print(resource)
```

Output:

```text
Acquiring resource
Resource available
Releasing resource
```

### How does it work?

The code before `yield` runs when entering the context.

The yielded value becomes the context variable.

The code after `yield`, including the `finally` block, handles context exit.

A generator-based context manager must yield exactly once per context entry.

---

## 20.65 Execution-time context manager

Previously, we measured function execution using a decorator.

Sometimes you want to measure only a particular block of code.

```python
import time

from contextlib import contextmanager


@contextmanager
def timer(label):

    started = time.perf_counter()

    try:

        yield

    finally:

        elapsed = (
            time.perf_counter()
            - started
        )

        print(
            f"{label}: "
            f"{elapsed:.4f} seconds"
        )
```

Usage:

```python
with timer("Document retrieval"):

    documents = retrieve_documents()
```

```python
with timer("LLM generation"):

    response = generate_answer(documents)
```

### Decorator vs context manager

| Decorator | Context manager |
|---|---|
| Wraps an entire function or callable | Wraps a particular code block |
| Useful for cross-cutting behaviour | Useful for resource lifecycles |
| Example: Retry every function call | Example: Manage a database transaction |
| Applied using `@` | Applied using `with` |

---

# Part M: Asynchronous Context Managers

## 20.66 What is an asynchronous context manager?

An asynchronous context manager supports asynchronous resource acquisition and cleanup.

```python
async with resource:

    await perform_operation()
```

It implements:

```python
__aenter__()
__aexit__()
```

### Example

```python
import asyncio


class AsyncResource:

    async def __aenter__(self):

        await asyncio.sleep(0.5)

        print("Resource acquired")

        return self

    async def __aexit__(
        self,
        exc_type,
        exc_value,
        traceback
    ):

        await asyncio.sleep(0.5)

        print("Resource released")
```

Usage:

```python
async def main():

    async with AsyncResource():

        print("Processing")


asyncio.run(main())
```

Output:

```text
Resource acquired
Processing
Resource released
```

---

## 20.67 `asynccontextmanager`

```python
from contextlib import asynccontextmanager


@asynccontextmanager
async def managed_connection():

    connection = await create_connection()

    try:

        yield connection

    finally:

        await connection.close()
```

Usage:

```python
async with managed_connection() as connection:

    result = await connection.fetch_data()
```

The actual connection methods depend on the database or service library.

This pattern is particularly useful when connection initialization or cleanup requires asynchronous I/O.

---

## 20.68 FastAPI lifespan management

Instead of creating a new LLM client for every request, you can manage a reusable client through the application's lifespan.

```python
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from anthropic import AsyncAnthropic


@asynccontextmanager
async def lifespan(app):

    client = AsyncAnthropic()

    app.state.llm_client = client

    try:

        yield

    finally:

        await client.close()


app = FastAPI(
    lifespan=lifespan
)
```

Access the client:

```python
@app.get("/health")
async def health(request: Request):

    client = request.app.state.llm_client

    return {

        "client_initialized": (
            client is not None
        )
    }
```

### Lifecycle

```text
FastAPI Worker Starts
          ↓
Initialize Shared Client
          ↓
Accept Requests
          ↓
Reuse Client and Connections
          ↓
Application Shutdown
          ↓
Close Client
```

Benefits include connection reuse, explicit resource ownership and predictable shutdown cleanup.

Each worker process generally has its own application lifespan and client instance.

---

## 20.69 Useful `contextlib` utilities

| Utility | Purpose |
|---|---|
| `contextmanager` | Create a synchronous context manager from a generator |
| `asynccontextmanager` | Create an asynchronous context manager |
| `closing` | Call an object's `close()` when exiting |
| `aclosing` | Call an object's `aclose()` asynchronously |
| `suppress` | Suppress explicitly selected exceptions |
| `nullcontext` | Provide an optional no-operation context |
| `ExitStack` | Manage a dynamic collection of contexts |
| `AsyncExitStack` | Manage synchronous and asynchronous contexts |

### Example: Safely stop consuming an async generator

```python
from contextlib import aclosing


async with aclosing(stream_data()) as stream:

    async for chunk in stream:

        print(chunk)

        if should_stop(chunk):

            break
```

The context manager ensures that the generator is explicitly closed when leaving the block.

---

# Part N: Important Python Decorators You Already Use

## 20.70 Built-in and standard-library decorators

| Decorator | Purpose |
|---|---|
| `@property` | Attribute-style method access |
| `@classmethod` | Bind method to class |
| `@staticmethod` | Method without automatic instance or class binding |
| `@abstractmethod` | Define required abstract methods |
| `@dataclass` | Generate data-oriented class methods |
| `@lru_cache` | Cache function results |
| `@cache` | Unbounded memoization |
| `@wraps` | Preserve wrapped-function metadata |
| `@contextmanager` | Create generator-based context manager |
| `@asynccontextmanager` | Create asynchronous context manager |
| `@singledispatch` | Dispatch according to argument type |
| `@total_ordering` | Generate selected comparison methods |
| `@cached_property` | Cache a computed instance attribute |

---

## 20.71 Framework-specific decorators

| Decorator | Framework or application |
|---|---|
| `@app.get()` | Register FastAPI GET endpoint |
| `@app.post()` | Register FastAPI POST endpoint |
| `@login_required` | Django authentication requirement |
| `@transaction.atomic` | Django database transaction |
| `@pytest.mark.parametrize` | Parameterized tests |
| `@shared_task` | Celery background task registration |
| `@tool` | Register tools in compatible AI agent frameworks |

Not all decorators simply wrap execution. Some register functions, modify classes or attach framework-specific metadata.

---

## 20.72 How does `@app.get()` work conceptually?

```python
@app.get("/reports")
def get_reports():

    return {"reports": []}
```

Conceptually:

```python
def get_reports():

    return {"reports": []}


get_reports = app.get(
    "/reports"
)(get_reports)
```

FastAPI's decorator registers the function as the handler for the corresponding route.

A simplified implementation of a route registry could look like this:

```python
routes = {}


def route(path):

    def decorator(function):

        routes[path] = function

        return function

    return decorator
```

Usage:

```python
@route("/reports")
def get_reports():

    return ["Report 1", "Report 2"]
```

```python
print(
    routes["/reports"]()
)
```

Output:

```text
['Report 1', 'Report 2']
```

The decorator registers the function without necessarily changing its behaviour.

This same principle can be used to create a tool registry for AI agents.

---

# Part O: Practical Project — Memory-Efficient Document Processing Framework

This exercise combines the major concepts from today's lesson and is relevant to your judicial document-processing pipeline.

## 20.73 Problem statement

Suppose you need to process one million document metadata records.

The system must read records incrementally, validate data, process bounded batches, track execution time, retry temporary failures and safely release resources.

### Architecture

```text
JSONL File
     ↓
Generator: Read Metadata
     ↓
Generator: Validate Records
     ↓
Generator: Create Batches
     ↓
Async Processing Service
     ↓
Concurrency Control
     ↓
LLM / Extraction API
     ↓
Persist Results
```

---

## 20.74 Step 1: Read JSONL incrementally

```python
import json


def read_jsonl(file_path):

    with open(
        file_path,
        encoding="utf-8"
    ) as file:

        for line in file:

            if line.strip():

                yield json.loads(line)
```

JSONL stores separate JSON objects on individual lines.

```json
{"id": "DOC1", "text": "First document"}
{"id": "DOC2", "text": "Second document"}
{"id": "DOC3", "text": "Third document"}
```

Unlike a giant JSON array, JSONL can conveniently be processed one line at a time.

---

## 20.75 Step 2: Validate records lazily

```python
def validate_records(records):

    for record in records:

        if not isinstance(record, dict):
            continue

        if not record.get("id"):
            continue

        if not record.get("text"):
            continue

        yield record
```

In a production pipeline, rejected records should be recorded with failure reasons rather than silently discarded.

---

## 20.76 Step 3: Process bounded batches asynchronously

Using our previously defined decorators:

```python
@limit_concurrency(10)
@async_retry(
    attempts=3,
    exceptions=(TimeoutError, ConnectionError)
)
@async_measure_time
async def process_document(document):

    await asyncio.sleep(0.1)

    return {

        "document_id": document["id"],

        "status": "completed"
    }
```

This example simulates an LLM request.

The decorator ordering means:

| Decorator | Behaviour |
|---|---|
| Concurrency limiter | Holds a slot for the logical operation |
| Retry decorator | Retries supported transient failures |
| Timing decorator | Measures each individual attempt |

The semaphore remains occupied during retry backoff. In some architectures, releasing concurrency capacity between attempts may be preferable.

---

## 20.77 Step 4: Execute the complete pipeline

```python
async def process_dataset(file_path):

    records = read_jsonl(file_path)

    try:

        validated = validate_records(
            records
        )

        batches = batch_iterator(
            validated,
            batch_size=100
        )

        for batch in batches:

            results = await asyncio.gather(

                *[
                    process_document(document)

                    for document in batch
                ],

                return_exceptions=True
            )

            for document, result in zip(
                batch,
                results,
                strict=True
            ):

                if isinstance(
                    result,
                    Exception
                ):

                    print({
                        "document_id": document["id"],
                        "status": "failed"
                    })

                elif isinstance(
                    result,
                    asyncio.CancelledError
                ):

                    raise result

                else:

                    print(result)

    finally:

        records.close()
```

Execute:

```python
asyncio.run(

    process_dataset(
        "documents.jsonl"
    )
)
```

### Why is this architecture efficient?

Suppose one million documents must be processed.

| Parameter | Configuration |
|---|---:|
| Total documents | 1,000,000 |
| Batch size | 100 |
| Maximum concurrent operations | 10 |
| Approximate batches | 10,000 |

Instead of creating one million asynchronous tasks simultaneously, the application handles one bounded batch at a time.

The source records are read lazily, and intermediate results are not retained indefinitely.

### Production improvements

A real implementation would introduce persistent checkpoints, dead-letter handling, idempotency, asynchronous storage operations, distributed rate limiting, bounded queues and durable result persistence.

---

# Part P: Tricky Output-Based Interview Questions

## Question 1: When does generator execution begin?

```python
def demo():

    print("Started")

    yield 10


generator = demo()

print("Created")

print(next(generator))
```

**Output:**

```text
Created
Started
10
```

The generator body begins executing when the generator is advanced.

---

## Question 2: Generator exhaustion

```python
generator = (
    x for x in range(3)
)

print(sum(generator))

print(sum(generator))
```

**Output:**

```text
3
0
```

The first `sum()` exhausts the generator.

---

## Question 3: `return` inside a generator

```python
def generate():

    yield 1

    return 2

    yield 3


print(list(generate()))
```

**Output:**

```text
[1]
```

The return value terminates the generator. It is not yielded as an element.

---

## Question 4: Is `range()` a generator?

```python
numbers = range(5)

print(type(numbers))

print(list(numbers))
print(list(numbers))
```

**Output:**

```text
<class 'range'>
[0, 1, 2, 3, 4]
[0, 1, 2, 3, 4]
```

`range` is a memory-efficient immutable sequence, not a generator.

It supports indexing and repeated iteration.

---

## Question 5: Generator expressions and changing variables

```python
factor = 2

generator = (
    x * factor
    for x in range(3)
)

factor = 10

print(list(generator))
```

**Output:**

```text
[0, 10, 20]
```

The multiplication is evaluated when the generator produces each value.

---

## Question 6: Multiple independent iterators

```python
numbers = [1, 2, 3]

a = iter(numbers)

b = iter(numbers)

print(next(a))
print(next(a))
print(next(b))
```

**Output:**

```text
1
2
1
```

Both iterators maintain independent positions.

---

## Question 7: `iter()` on an existing iterator

```python
a = iter([1, 2, 3])

b = iter(a)

print(a is b)

print(next(a))

print(next(b))
```

**Output:**

```text
True
1
2
```

An iterator's `__iter__()` method returns itself.

---

## Question 8: Decorator execution time

```python
def decorator(function):

    print("Decorating")

    def wrapper():

        print("Executing")

        function()

    return wrapper


@decorator
def hello():

    print("Hello")


print("Ready")

hello()
hello()
```

**Output:**

```text
Decorating
Ready
Executing
Hello
Executing
Hello
```

The decorator is applied once when the function is defined. The wrapper executes on each call.

---

## Question 9: Missing return in a decorator

```python
def decorator(function):

    def wrapper(*args, **kwargs):

        function(*args, **kwargs)

    return wrapper


@decorator
def add(a, b):

    return a + b


print(add(10, 20))
```

**Output:**

```text
None
```

The wrapper does not return the original function's result.

Correct implementation:

```python
return function(*args, **kwargs)
```

---

## Question 10: Context manager with exception

```python
from contextlib import contextmanager


@contextmanager
def resource():

    print("Start")

    try:

        yield

    finally:

        print("End")


try:

    with resource():

        raise ValueError("Invalid")

except ValueError:

    print("Handled")
```

**Output:**

```text
Start
End
Handled
```

Resource cleanup occurs before the exception is handled by the outer block.

---

## Question 11: Generator cleanup after early termination

```python
def generate():

    try:

        yield 1

        yield 2

    finally:

        print("Cleanup")


generator = generate()

print(next(generator))

generator.close()
```

**Output:**

```text
1
Cleanup
```

Explicitly closing the suspended generator triggers its cleanup logic.

---

## Question 12: Timing generator creation

```python
@measure_time
def generate():

    for i in range(1000000):

        yield i
```

**Question:** Does this decorator measure the time required to generate all one million values?

**Answer:** No. An ordinary timing decorator measures the creation of the generator object, not necessarily its later consumption.

A generator-aware wrapper would need to surround iteration itself.

```python
def measure_generator(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        started = time.perf_counter()

        try:

            yield from function(
                *args,
                **kwargs
            )

        finally:

            print(
                time.perf_counter()
                - started
            )

    return wrapper
```

The measured duration includes time spent suspended while the consumer processes generated values.

This distinction matters when measuring LLM streaming latency.

---

# Part Q: Important Interview Questions and Answers

| Question | Interview-ready answer |
|---|---|
| **1. What is an iterable?** | An object from which an iterator can be obtained. |
| **2. What is an iterator?** | An object that produces successive values and maintains iteration state. |
| **3. What is the iterator protocol?** | The behaviour defined by `__iter__()` and `__next__()` for ordinary iterators. |
| **4. How does a for loop work?** | Python obtains an iterator and repeatedly requests the next value until `StopIteration`. |
| **5. What is StopIteration?** | An exception indicating iterator exhaustion. |
| **6. What is a generator?** | An iterator that preserves suspended execution state and produces values lazily. |
| **7. What is the difference between yield and return?** | `yield` suspends generator execution; `return` terminates execution. |
| **8. Are all generators iterators?** | Yes, synchronous generators implement the iterator protocol. |
| **9. Are all iterators generators?** | No. Iterators can be implemented using classes and other mechanisms. |
| **10. Why are generators memory-efficient?** | They can produce values on demand instead of materializing the complete collection. |
| **11. Can generators be reused?** | An exhausted generator cannot restart automatically. A new generator must be created. |
| **12. What is lazy evaluation?** | Delaying computation until the result is needed. |
| **13. What is yield from?** | Delegating iteration to another iterable or generator. |
| **14. What is send()?** | A method for sending a value into a suspended generator. |
| **15. What is throw()?** | A method for injecting an exception into a generator. |
| **16. What is close()?** | A method that requests generator termination and enables cleanup. |
| **17. What is a decorator?** | A callable that receives a function or class and returns a replacement or modified object. |
| **18. What is a higher-order function?** | A function accepting or returning other functions. |
| **19. What is functools.wraps?** | A utility that preserves selected metadata of a wrapped function. |
| **20. What is the execution order of multiple decorators?** | Applied bottom-up, with the outer wrapper normally executing first. |
| **21. What is memoization?** | Reusing previously calculated function results. |
| **22. What is lru_cache?** | A function-result cache with configurable least-recently-used eviction. |
| **23. Does lru_cache work directly with async functions?** | It is generally unsuitable because it caches coroutine objects rather than awaited results. |
| **24. What is an asynchronous generator?** | A generator that produces values through asynchronous iteration and can await operations. |
| **25. What is async for?** | Syntax for consuming an asynchronous iterable. |
| **26. Can async generators return values?** | They can terminate using bare `return`, but cannot return a nonempty value. |
| **27. What is an asynchronous decorator?** | A decorator that wraps coroutine execution while preserving asynchronous behaviour. |
| **28. What is a context manager?** | A mechanism for managing setup and cleanup around a code block. |
| **29. What are `__enter__` and `__exit__`?** | Methods controlling synchronous context entry and exit. |
| **30. What are `__aenter__` and `__aexit__`?** | Methods controlling asynchronous context entry and exit. |
| **31. What is contextlib?** | A standard-library module providing context-management utilities. |
| **32. What is asynccontextmanager?** | A decorator for constructing an asynchronous context manager using an async generator. |
| **33. What is the difference between await and async for?** | `await` waits for an awaitable result; `async for` consumes successive asynchronous values. |
| **34. Can generators run in parallel automatically?** | No. Lazy execution is separate from concurrency and parallelism. |
| **35. How would you implement LLM streaming?** | Use an async generator to consume upstream model events and forward incremental responses through SSE or another streaming transport. |

---

# Part R: Scenario-Based Interview Questions

## Scenario 1: Process a 50 GB dataset using a machine with 16 GB RAM

**Suggested answer:**

I would avoid loading the complete dataset into memory.

I would use streaming file readers, generators, incremental transformations and bounded batches. Depending on the data format, I could also use chunked Pandas processing or an analytical engine such as DuckDB.

Results would be persisted incrementally rather than accumulated in a large Python list.

---

## Scenario 2: Implement retry logic for every external LLM call

I would implement a reusable asynchronous retry decorator supporting bounded retries, exponential backoff, jitter and provider-specific transient exceptions.

I would also respect rate-limit instructions and ensure that retries do not create duplicate side effects.

This keeps retry behaviour separate from the business logic of individual model integrations.

---

## Scenario 3: Measure how long different stages of an AI application take

I would use timing decorators for complete function executions and context managers for individual processing stages.

For streaming inference, I would separately measure time to first token, generation duration and end-to-end stream completion instead of measuring only generator creation.

---

## Scenario 4: The user clicks Stop while an LLM response is streaming

I would propagate cancellation to the active execution task, close the upstream stream, persist the partial response where appropriate, update the session status and release resources.

I would use asynchronous context managers and `try/finally` blocks to support reliable cleanup.

---

## Scenario 5: Your FastAPI application stops responding during retries

I would investigate whether synchronous operations such as `time.sleep()` or blocking HTTP calls are running inside the event loop.

For asynchronous retry waiting, I would use `await asyncio.sleep()` and ensure external clients provide non-blocking I/O or are safely offloaded.

---

## Scenario 6: Your cache keeps consuming more memory

I would investigate whether an unbounded caching decorator is retaining too many arguments and results.

I would introduce bounded cache sizes, expiration policies and appropriate cache invalidation. For distributed applications, I would consider an external cache such as Redis.

---

## Scenario 7: Your decorator breaks FastAPI parameter validation

I would inspect whether the wrapper has replaced the endpoint's function signature or metadata.

I would use `functools.wraps`, preserve the original callable's introspection information and ensure the decorator maintains the endpoint's synchronous or asynchronous execution contract.

---

## Scenario 8: The application needs to process millions of documents through an LLM

I would construct a generator-based document ingestion pipeline, validate and deduplicate records incrementally, and create bounded processing batches.

Asynchronous workers would execute LLM requests subject to concurrency and rate limits.

Failed operations would be selectively retried, and successful outputs would be persisted without keeping the entire dataset in memory.

---

# Part S: Relating This Topic to Your Existing Projects

You have several practical examples that can help you demonstrate these concepts during your interview.

| Your existing work | Relevant Python concept |
|---|---|
| FastAPI `StreamingResponse` | Generators and asynchronous generators |
| Claude streaming | Async iteration |
| `streaming_response_anthrophic()` | Incremental asynchronous generation |
| `safe_bedrock_retrieve()` | Retry and backoff mechanisms |
| Interact cancellation | Generator cleanup and task cancellation |
| `RUNNING_INTERACT_TASKS` | Resource lifecycle management |
| Redis Streams | Incremental event processing |
| Judicial document ingestion | Lazy iteration |
| Processing large Parquet datasets | Bounded data processing |
| Claude Message Batches | Batch generators |
| LLM usage tracking | Timing and logging decorators |
| Django database transactions | Context managers |
| FastAPI lifecycle | Asynchronous context managers |
| OfflineLM model management | Resource ownership and cleanup |
| Automated MIS reports | Generator-based ETL pipelines |

### How to explain your experience during the interview

> I have worked with asynchronous Python and generator-based streaming in LLM-powered applications using FastAPI and Anthropic Claude.
>
> Instead of waiting for the complete model response, asynchronous generators allow the application to forward incremental response events to the frontend.
>
> For large document-processing workloads, I understand how generators and bounded batches can reduce memory consumption by avoiding unnecessary materialization of records.
>
> I would also use reusable decorators for logging, retries, timing and monitoring, while context managers help ensure that API connections, database sessions and streaming resources are properly released.
>
> These concepts are important for developing scalable and reliable AI applications.

Present the reusable decorators and other proposed improvements as architectural approaches unless you have already implemented them.

---

# Revision Cheat Sheet

| Concept | Remember it as |
|---|---|
| Iterable | Object that can provide an iterator |
| Iterator | Object producing successive values |
| `iter()` | Obtain an iterator |
| `next()` | Obtain the next value |
| `StopIteration` | Iteration completed |
| Generator | Lazy iterator with suspended execution state |
| `yield` | Produce a value and suspend |
| `return` | Terminate execution |
| Lazy evaluation | Calculate only when needed |
| `yield from` | Delegate iteration |
| `send()` | Send a value into generator |
| `throw()` | Inject exception into generator |
| `close()` | Terminate generator |
| `itertools` | Efficient iterator operations |
| Decorator | Wrap, transform or register callable |
| Wrapper | Function surrounding original behaviour |
| `functools.wraps` | Preserve function metadata |
| Memoization | Cache previous function results |
| LRU | Least Recently Used |
| `lru_cache` | Configurable function-result cache |
| Async generator | Asynchronously iterable generator |
| `async for` | Consume asynchronous values |
| `anext()` | Obtain next asynchronous value |
| `aclose()` | Close async generator |
| Context manager | Setup and cleanup around code block |
| `with` | Synchronous context management |
| `async with` | Asynchronous context management |
| `__enter__` | Enter synchronous context |
| `__exit__` | Exit synchronous context |
| `__aenter__` | Enter asynchronous context |
| `__aexit__` | Exit asynchronous context |
| SSE | Server-Sent Events |
| Backoff | Increase waiting time between retries |
| Jitter | Randomize retry timing |

---

# What should you prioritize for this interview?

| Concept | Priority |
|---|---|
| Iterable vs iterator | Very High |
| Iterator protocol | Very High |
| Generators and yield | Very High |
| Lazy evaluation | Very High |
| Generator memory optimization | Very High |
| Generator expressions | Very High |
| Memory-efficient batching | Very High |
| Function decorators | Very High |
| Decorators with arguments | Very High |
| Multiple decorator execution order | Very High |
| functools.wraps | Very High |
| Retry decorators | Very High |
| Async decorators | Very High |
| Asynchronous generators | Very High |
| FastAPI streaming | Very High |
| Context managers | Very High |
| Async context managers | Very High |
| Resource cleanup | Very High |
| lru_cache | High |
| itertools | High |
| yield from | High |
| Class-based decorators | High |
| send(), throw(), close() | Medium to High |

### Recommended practical exercises

| Exercise | Skill demonstrated |
|---|---|
| Implement a custom iterator | Iterator protocol |
| Generate an infinite Fibonacci sequence | Lazy execution |
| Read a large JSONL file incrementally | Memory optimization |
| Implement a generic batching generator | Large-scale processing |
| Build an execution-time decorator | Performance monitoring |
| Build an asynchronous retry decorator | API reliability |
| Implement a caching decorator | Performance optimization |
| Stream an LLM response through FastAPI | AI backend development |
| Implement cancellation and cleanup | Resource management |
| Create a FastAPI lifespan context | Client lifecycle management |
| Build a generator-based ETL pipeline | Business automation |
| Implement an AI tool registration decorator | Agent development |

The implementations in this lesson are educational examples and have not been independently executed here. Simulated API operations and placeholder functions should be replaced with your actual service implementations before production use.

---

## The most important takeaway

These Python concepts solve different but complementary engineering problems.

```text
ITERATORS
    Access values one at a time

GENERATORS
    Produce values lazily

DECORATORS
    Add reusable behaviour

ASYNC GENERATORS
    Stream asynchronously available information

CONTEXT MANAGERS
    Manage resource lifecycles

ASYNC CONTEXT MANAGERS
    Manage asynchronous resource lifecycles
```

Together, they form an important foundation for memory-efficient data pipelines, reliable AI agents, asynchronous APIs and production LLM applications.

---

# Preparation Progress: 20/48 Topics (41.67%)

| Phase | Completed | Progress |
|---|---:|---:|
| Phase 1: AI and Automation | 17/17 | ✅ 100% |
| Phase 2: Python Development | 3/17 | 17.65% |
| Phase 3: Dashboard and MIS Development | 0/14 | 0% |
| **Overall** | **20/48** | **41.67%** |

`████████░░░░░░░░░░░░` **41.67%**

---

# Next: Topic 21 — Multithreading, Multiprocessing, Concurrency and Asyncio

This will be one of the most important Python topics for your interview, particularly considering your experience with large-scale scraping, asynchronous LLM calls and distributed document processing.

We will cover:

- Program vs process vs thread.
- Concurrency vs parallelism.
- CPU-bound vs I/O-bound tasks.
- Global Interpreter Lock (GIL).
- Multithreading and thread pools.
- Multiprocessing and process pools.
- Context switching.
- Race conditions and critical sections.
- Locks, RLocks, semaphores and mutexes.
- Deadlocks, livelocks and starvation.
- Thread-safe queues.
- Futures and executors.
- Asyncio and event loops.
- Coroutines, tasks and awaitables.
- `asyncio.gather()` vs `asyncio.wait()` vs `TaskGroup`.
- Task cancellation and timeouts.
- Producer-consumer architecture.
- Bounded queues and backpressure.
- `asyncio.to_thread()`.
- Async database operations.
- Distributed workers and concurrency control.
- Choosing between threading, multiprocessing and asyncio.
- Processing millions of judicial documents concurrently.
- Designing high-throughput LLM applications.
- Practical coding exercises and scenario-based interview questions.

This topic will help you explain **why you chose asynchronous execution, how you scale Python applications and how you prevent concurrency-related production failures.**