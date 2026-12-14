# Topic 22: NumPy and Numerical Computing

We are now moving towards the **data analysis and business intelligence portion of Python development**. This is particularly important because your target AI Engineer role involves data analysis, automated reporting, dashboard development and business performance monitoring.

NumPy is also fundamental to understanding how embeddings, vector similarity, neural networks and LLM computations work internally.

In this topic, we will cover NumPy from fundamentals to advanced interview concepts, with practical examples from AI engineering and business analytics.

# Part A: NumPy Fundamentals

## 22.1 What is NumPy?

NumPy stands for **Numerical Python**. It is a Python library designed for efficient numerical computing and multidimensional array operations.

It provides functionality for mathematical calculations, statistical analysis, linear algebra, matrix operations, random number generation and large-scale numerical data processing.

### Installation

```bash
pip install numpy
```

### Import

```python
import numpy as np
```

### Basic example

```python
import numpy as np

numbers = np.array([10, 20, 30, 40])

print(numbers)
print(numbers * 2)
```

Output:

```text
[10 20 30 40]
[20 40 60 80]
```

Every element is multiplied by two without writing an explicit Python loop.

---

## 22.2 Why do we need NumPy?

Consider two lists containing monthly revenue and expenses.

```python
revenue = [100000, 150000, 200000]

expenses = [70000, 90000, 120000]
```

### Traditional Python approach

```python
profit = []

for i in range(len(revenue)):

    profit.append(
        revenue[i] - expenses[i]
    )

print(profit)
```

Output:

```text
[30000, 60000, 80000]
```

### NumPy approach

```python
import numpy as np

revenue = np.array([100000, 150000, 200000])

expenses = np.array([70000, 90000, 120000])

profit = revenue - expenses

print(profit)
```

Output:

```text
[30000 60000 80000]
```

NumPy performs the operation efficiently across the entire array.

This is called **vectorization**.

---

## 22.3 Python list vs NumPy array

| Feature | Python list | NumPy array |
|---|---|---|
| Data type | Can contain mixed types | Normally homogeneous dtype |
| Memory storage | Array of object references in CPython | Usually compact numerical buffer |
| Numerical performance | Python-level operation overhead | Optimized native operations |
| Mathematical operations | Often require loops | Vectorized operations |
| Multidimensional support | Nested lists | Native multidimensional arrays |
| Broadcasting | Not directly supported | Supported |
| Flexibility | High | Optimized for structured numerical data |
| Typical usage | General programming | Scientific computing and analytics |

### Important difference

```python
numbers = [1, 2, 3]

print(numbers * 2)
```

Output:

```text
[1, 2, 3, 1, 2, 3]
```

With NumPy:

```python
numbers = np.array([1, 2, 3])

print(numbers * 2)
```

Output:

```text
[2 4 6]
```

Python repeats the list, while NumPy performs element-wise multiplication.

---

## 22.4 Why is NumPy faster than Python lists?

There are four major reasons.

| Reason | Explanation |
|---|---|
| Homogeneous data | Numerical elements generally share a fixed representation |
| Compact memory layout | Values can be stored directly in numerical buffers |
| Native implementation | Many operations execute in optimized C or other native code |
| Vectorization | Avoids repeated Python interpreter overhead for each element |

NumPy can also take advantage of SIMD instructions and optimized numerical libraries for supported operations.

### Python list memory representation

```text
List
 │
 ├── Reference → Python integer object 10
 ├── Reference → Python integer object 20
 └── Reference → Python integer object 30
```

### NumPy numerical array

```text
Numerical Buffer

[10][20][30]
```

NumPy does not need a separate ordinary Python integer object for every element in a standard integer array.

However, NumPy arrays with `dtype=object` behave differently and may lose many of these performance benefits.

---

## 22.5 What is SIMD?

SIMD stands for **Single Instruction, Multiple Data**.

It allows compatible processors to perform the same operation on multiple numerical values using a single vector instruction.

### Traditional execution

```text
10 + 5 = 15
20 + 5 = 25
30 + 5 = 35
40 + 5 = 45
```

### Conceptual SIMD execution

```text
[10, 20, 30, 40]
         +
[ 5,  5,  5,  5]
         ↓
[15, 25, 35, 45]
```

Optimized NumPy operations may use SIMD when supported by the hardware, dtype and implementation.

**Vectorization does not necessarily mean multithreading or GPU execution.**

---

# Part B: NumPy Arrays and Dimensions

## 22.6 What is an ndarray?

`ndarray` stands for **N-dimensional array**.

It is NumPy's primary data structure.

```python
arr = np.array([10, 20, 30])

print(type(arr))
```

Output:

```text
<class 'numpy.ndarray'>
```

An ndarray contains a numerical data buffer or a reference to one, along with metadata describing how to interpret it.

Important metadata includes shape, dtype, dimensions and strides.

---

## 22.7 Zero-dimensional, one-dimensional and multidimensional arrays

### Zero-dimensional array — Scalar

```python
arr = np.array(10)

print(arr.ndim)
print(arr.shape)
```

Output:

```text
0
()
```

### One-dimensional array — Vector

```python
arr = np.array([10, 20, 30])

print(arr.ndim)
print(arr.shape)
```

Output:

```text
1
(3,)
```

### Two-dimensional array — Matrix

```python
arr = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

print(arr.ndim)
print(arr.shape)
```

Output:

```text
2
(2, 3)
```

Two rows and three columns.

### Three-dimensional array

```python
arr = np.array([
    [
        [1, 2],
        [3, 4]
    ],
    [
        [5, 6],
        [7, 8]
    ]
])

print(arr.ndim)
print(arr.shape)
```

Output:

```text
3
(2, 2, 2)
```

You can think of this as two matrices stacked together.

---

## 22.8 Real-world examples of array dimensions

| Data | Possible shape | Meaning |
|---|---|---|
| Monthly revenue | `(12,)` | Revenue for 12 months |
| Regional monthly sales | `(5, 12)` | Five regions and 12 months |
| Document embeddings | `(1000, 768)` | 1,000 vectors with 768 dimensions |
| RGB image | `(1080, 1920, 3)` | Height, width and color channels |
| Image batch | `(32, 224, 224, 3)` | 32 RGB images |
| LLM hidden states | `(8, 512, 4096)` | Batch, sequence length and hidden dimensions |
| Attention weights | `(8, 32, 512, 512)` | Batch, attention heads and token relationships |

The exact dimension ordering depends on the application and framework.

---

## 22.9 Important NumPy array attributes

```python
arr = np.array(
    [
        [10, 20, 30],
        [40, 50, 60]
    ],
    dtype=np.int32
)

print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.dtype)
print(arr.itemsize)
print(arr.nbytes)
```

Output:

```text
2
(2, 3)
6
int32
4
24
```

| Attribute | Meaning |
|---|---|
| `ndim` | Number of dimensions |
| `shape` | Length of each dimension |
| `size` | Total number of elements |
| `dtype` | Data representation |
| `itemsize` | Bytes per element |
| `nbytes` | Logical bytes occupied by array elements |
| `strides` | Byte offsets for moving along dimensions |

Memory formula:

\[
Array\ Data\ Bytes = Number\ of\ Elements \times Itemsize
\]

The `nbytes` attribute does not include all Python object metadata or necessarily represent uniquely allocated memory when arrays share buffers.

---

# Part C: Creating NumPy Arrays

## 22.10 Different methods to create arrays

| Function | Purpose |
|---|---|
| `np.array()` | Create array from supplied values |
| `np.zeros()` | Initialize with zeros |
| `np.ones()` | Initialize with ones |
| `np.full()` | Initialize with a specified value |
| `np.empty()` | Allocate without ordinary numerical initialization |
| `np.arange()` | Generate regularly spaced values |
| `np.linspace()` | Generate a specified number of evenly spaced values |
| `np.eye()` | Create a matrix with ones on a selected diagonal |
| `np.identity()` | Create a square identity matrix |
| `np.asarray()` | Convert input to an array, avoiding copies where possible |

### Zeros

```python
np.zeros((2, 3), dtype=int)
```

Output:

```text
[[0 0 0]
 [0 0 0]]
```

### Ones

```python
np.ones((2, 3), dtype=int)
```

Output:

```text
[[1 1 1]
 [1 1 1]]
```

### Full

```python
np.full((2, 3), 100)
```

Output:

```text
[[100 100 100]
 [100 100 100]]
```

### Identity matrix

```python
np.eye(3, dtype=int)
```

Output:

```text
[[1 0 0]
 [0 1 0]
 [0 0 1]]
```

---

## 22.11 `arange()` vs `linspace()`

### `arange()`

```python
np.arange(0, 10, 2)
```

Output:

```text
[0 2 4 6 8]
```

Syntax:

```python
np.arange(start, stop, step)
```

The stop value is normally excluded.

### `linspace()`

```python
np.linspace(0, 10, 5)
```

Output:

```text
[ 0.   2.5  5.   7.5 10. ]
```

Syntax:

```python
np.linspace(start, stop, num)
```

| `arange()` | `linspace()` |
|---|---|
| Specify step size | Specify number of values |
| Normally excludes endpoint | Includes endpoint by default |
| Suitable for integer sequences | Suitable for evenly spaced numerical samples |
| Floating-point steps may introduce surprises | More convenient when exact sample count matters |

---

## 22.12 What is `np.empty()`?

```python
arr = np.empty((2, 3))
```

For ordinary numerical dtypes, NumPy allocates memory without initializing each element to a meaningful value.

The array may contain arbitrary existing numerical representations.

Do not assume it contains zeros or use its values before initializing them.

```python
arr.fill(0)
```

`np.empty()` can be useful when creating large arrays whose elements will immediately be overwritten.

---

# Part D: Data Types and Numerical Precision

## 22.13 What is dtype?

The dtype specifies how the array's elements are represented in memory.

| dtype | Bytes per element | Typical usage |
|---|---:|---|
| `int8` | 1 | Small signed integers |
| `uint8` | 1 | Image pixel values |
| `int16` | 2 | Compact integer storage |
| `int32` | 4 | Integer calculations |
| `int64` | 8 | Larger integer values |
| `float16` | 2 | Reduced-precision numerical storage |
| `float32` | 4 | Embeddings and machine learning |
| `float64` | 8 | Higher-precision numerical computing |
| `bool` | 1 | Boolean masks |

### Specify a dtype explicitly

```python
arr = np.array(
    [10, 20, 30],
    dtype=np.float32
)

print(arr.dtype)
```

Output:

```text
float32
```

### Convert data types

```python
arr = np.array([1.5, 2.8, 3.9])

converted = arr.astype(np.int32)

print(converted)
```

Output:

```text
[1 2 3]
```

Conversion to integer truncates these finite values toward zero. It does not round them to the nearest integer.

---

## 22.14 NumPy memory estimation

Suppose your legal document retrieval system contains one million embedding vectors, each having 768 dimensions.

\[
Elements = 1,000,000 \times 768
\]

\[
=768,000,000
\]

| dtype | Raw vector storage |
|---|---:|
| Float64 | 6.144 GB |
| Float32 | 3.072 GB |
| Float16 | 1.536 GB |
| Int8 | 768 MB |

These figures use decimal storage units and exclude vector index metadata, document references and runtime overhead.

Using a smaller dtype can reduce memory significantly, but numerical precision and retrieval accuracy must be evaluated.

This is directly related to the embedding storage requirements of large-scale RAG systems.

---

## 22.15 Integer overflow

Unlike ordinary Python integers, NumPy integer types have fixed representable ranges.

For example:

```python
print(np.iinfo(np.int8))
```

The signed `int8` range is:

```text
-128 to 127
```

Consider:

```python
arr = np.array([127], dtype=np.int8)

print(arr + np.int8(1))
```

Output:

```text
[-128]
```

The numerical result overflows the representable range.

### Interview point

Python's built-in integers support arbitrary precision subject to available memory, whereas NumPy's fixed-width integer types may overflow.

Choose appropriate dtypes for transaction totals, document counts and financial aggregations.

---

## 22.16 Floating-point precision

```python
a = np.array([0.1 + 0.2])

b = np.array([0.3])

print(a == b)

print(np.isclose(a, b))
```

Output:

```text
[False]
[ True]
```

Floating-point values cannot exactly represent many decimal fractions.

Use:

```python
np.isclose(a, b)
```

For element-wise approximate comparison, or:

```python
np.allclose(a, b)
```

For approximate comparison of entire arrays.

Specify suitable absolute and relative tolerances for your business requirements.

For monetary calculations requiring exact decimal representation, consider integer minor units or `Decimal` rather than ordinary floating-point arithmetic.

---

# Part E: Indexing, Slicing and Filtering

## 22.17 Array indexing

### One-dimensional indexing

```python
arr = np.array([10, 20, 30, 40, 50])

print(arr[0])
print(arr[-1])
```

Output:

```text
10
50
```

### Two-dimensional indexing

```python
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(arr[1, 2])
```

Output:

```text
60
```

Syntax:

```python
arr[row_index, column_index]
```

### Select an entire row

```python
print(arr[1, :])
```

Output:

```text
[40 50 60]
```

### Select an entire column

```python
print(arr[:, 1])
```

Output:

```text
[20 50 80]
```

---

## 22.18 Array slicing

```python
arr = np.array([10, 20, 30, 40, 50])

print(arr[1:4])
print(arr[::2])
print(arr[::-1])
```

Output:

```text
[20 30 40]
[10 30 50]
[50 40 30 20 10]
```

### Two-dimensional slicing

```python
arr = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

print(arr[:2, 1:])
```

Output:

```text
[[20 30]
 [50 60]]
```

The expression selects the first two rows and columns starting from index one.

---

## 22.19 Boolean masking

Boolean masking allows you to select elements satisfying a condition.

```python
revenue = np.array([
    100000,
    250000,
    80000,
    300000
])

mask = revenue > 150000

print(mask)
```

Output:

```text
[False  True False  True]
```

Apply the mask:

```python
print(revenue[mask])
```

Output:

```text
[250000 300000]
```

Or directly:

```python
revenue[revenue > 150000]
```

### Practical business example

Identify loss-making months.

```python
profit = np.array([
    30000,
    -10000,
    50000,
    -5000
])

losses = profit[profit < 0]

print(losses)
```

Output:

```text
[-10000  -5000]
```

Boolean masking is heavily used in Pandas, machine learning preprocessing and business analytics.

---

## 22.20 Multiple conditions

```python
revenue = np.array([
    50000,
    100000,
    150000,
    200000,
    250000
])

result = revenue[
    (revenue >= 100000)
    & (revenue <= 200000)
]

print(result)
```

Output:

```text
[100000 150000 200000]
```

| Operator | Meaning |
|---|---|
| `&` | Element-wise AND |
| `\|` | Element-wise OR |
| `~` | Element-wise NOT |
| `^` | Element-wise XOR |

### Common mistake

```python
revenue > 100000 and revenue < 200000
```

For an array containing multiple elements, this generally raises a `ValueError` because the truth value of the array is ambiguous.

Use element-wise operators with appropriate parentheses instead.

---

## 22.21 Fancy indexing

Fancy indexing, also called advanced integer indexing, allows you to select elements using an array or list of indices.

```python
arr = np.array([10, 20, 30, 40, 50])

print(arr[[0, 2, 4]])
```

Output:

```text
[10 30 50]
```

### AI application

Suppose you have calculated similarity scores for five documents.

```python
scores = np.array([
    0.45,
    0.92,
    0.71,
    0.95,
    0.32
])

top_indices = np.argsort(scores)[-3:][::-1]

print(top_indices)
print(scores[top_indices])
```

Output:

```text
[3 1 2]
[0.95 0.92 0.71]
```

This retrieves the indices and scores of the three highest-ranked documents.

It demonstrates the basic principle behind similarity-based ranking in RAG applications.

---

# Part F: Vectorization and Broadcasting

## 22.22 What is vectorization?

Vectorization means expressing operations over entire arrays rather than executing explicit Python loops for each element.

### Non-vectorized approach

```python
numbers = [1, 2, 3, 4]

result = []

for number in numbers:
    result.append(number ** 2)
```

### Vectorized approach

```python
numbers = np.array([1, 2, 3, 4])

result = numbers ** 2
```

Output:

```text
[ 1  4  9 16]
```

### Business application

```python
revenue = np.array([100000, 150000, 200000])

expenses = np.array([70000, 90000, 120000])

profit = revenue - expenses

margin = profit / revenue * 100

print(profit)
print(margin)
```

Output:

```text
[30000 60000 80000]
[30. 40. 40.]
```

---

## 22.23 What are universal functions?

Universal functions, commonly called **ufuncs**, perform element-wise operations on arrays while supporting features such as broadcasting and dtype handling.

| Ufunc | Operation |
|---|---|
| `np.add()` | Addition |
| `np.subtract()` | Subtraction |
| `np.multiply()` | Multiplication |
| `np.divide()` | Division |
| `np.sqrt()` | Square root |
| `np.exp()` | Exponential |
| `np.log()` | Natural logarithm |
| `np.maximum()` | Element-wise maximum |
| `np.minimum()` | Element-wise minimum |
| `np.abs()` | Absolute value |

Example:

```python
arr = np.array([4, 9, 16, 25])

print(np.sqrt(arr))
```

Output:

```text
[2. 3. 4. 5.]
```

---

## 22.24 What is broadcasting?

Broadcasting allows NumPy to perform compatible operations between arrays of different shapes.

### Example 1: Scalar and array

```python
arr = np.array([10, 20, 30])

print(arr + 5)
```

Output:

```text
[15 25 35]
```

Conceptually:

```text
[10, 20, 30]
       +
[ 5,  5,  5]
       ↓
[15, 25, 35]
```

NumPy does not need to physically create a complete repeated array for the scalar.

---

## 22.25 Broadcasting a vector across a matrix

```python
a = np.array([
    [10, 20, 30],
    [40, 50, 60]
])

b = np.array([1, 2, 3])

print(a + b)
```

Output:

```text
[[11 22 33]
 [41 52 63]]
```

Shapes:

```text
A: (2, 3)
B:    (3,)
-----------
Result: (2, 3)
```

The vector is applied across both rows.

---

## 22.26 Broadcasting rules

NumPy compares dimensions starting from the rightmost dimension.

Two dimensions are compatible when they are equal or one of them has size one. Missing leading dimensions are treated as size one.

### Examples

| Shape A | Shape B | Result |
|---|---|---|
| `(3, 4)` | `(4,)` | `(3, 4)` |
| `(3, 4)` | `(3, 1)` | `(3, 4)` |
| `(3, 1)` | `(1, 4)` | `(3, 4)` |
| `(2, 3, 4)` | `(4,)` | `(2, 3, 4)` |
| `(2, 3)` | `(2,)` | Incompatible |
| `(4, 5)` | `(3, 5)` | Incompatible |

### Interview question

What happens here?

```python
a = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

b = np.array([10, 20])

print(a + b)
```

Result:

```text
ValueError
```

Shapes `(2, 3)` and `(2,)` are incompatible because the trailing dimensions are three and two.

### Correct implementation

```python
b = b.reshape(2, 1)

print(a + b)
```

Output:

```text
[[11 12 13]
 [24 25 26]]
```

---

## 22.27 Broadcasting in machine learning

Suppose you have a dataset containing three employees and two numerical features.

```python
features = np.array([
    [20, 30000],
    [30, 50000],
    [40, 70000]
])
```

Calculate column-wise means:

```python
means = features.mean(axis=0)

print(means)
```

Output:

```text
[3.e+01 5.e+04]
```

Subtract the mean:

```python
centered = features - means

print(centered)
```

Output:

```text
[[   -10. -20000.]
 [     0.      0.]
 [    10.  20000.]]
```

Broadcasting allows the same feature means to be subtracted from every observation.

This is a fundamental operation in feature preprocessing, standardization and neural network computation.

---

# Part G: Axis 0 vs Axis 1

## 22.28 What does axis mean?

This is one of the most frequently asked NumPy interview questions.

Consider:

```python
sales = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
```

### `axis=0`

Reduce the first dimension, aggregating down the rows and producing one result per column.

```python
print(sales.sum(axis=0))
```

Output:

```text
[120 150 180]
```

Calculation:

```text
10 + 40 + 70 = 120
20 + 50 + 80 = 150
30 + 60 + 90 = 180
```

### `axis=1`

Reduce the second dimension, aggregating across columns and producing one result per row.

```python
print(sales.sum(axis=1))
```

Output:

```text
[ 60 150 240]
```

### No axis

```python
print(sales.sum())
```

Output:

```text
450
```

### Remember

| Axis | Dimension reduced | Result for a 2D matrix |
|---|---|---|
| `axis=0` | Rows | One result per column |
| `axis=1` | Columns | One result per row |
| `axis=None` | All dimensions | Single aggregated value |

---

## 22.29 Practical MIS example

Suppose a company has three regions and four months of revenue, expressed in lakhs.

```python
revenue = np.array([
    [10, 12, 15, 18],  # West
    [8,  9,  11, 13],  # South
    [5,  7,  8,  10]   # North
])
```

Total revenue per month:

```python
print(revenue.sum(axis=0))
```

Output:

```text
[23 28 34 41]
```

Total revenue per region:

```python
print(revenue.sum(axis=1))
```

Output:

```text
[55 41 30]
```

Company-wide total revenue:

```python
print(revenue.sum())
```

Output:

```text
126
```

You can use these aggregated values to create dashboard KPI cards and revenue charts.

---

## 22.30 What is `keepdims=True`?

Normally, aggregation removes the reduced dimension.

```python
arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

result = arr.sum(axis=1)

print(result.shape)
```

Output:

```text
(2,)
```

Using `keepdims=True`:

```python
result = arr.sum(
    axis=1,
    keepdims=True
)

print(result)
print(result.shape)
```

Output:

```text
[[ 6]
 [15]]

(2, 1)
```

This preserves a size-one dimension, making subsequent broadcasting convenient.

It is particularly useful for normalization, softmax and other machine learning operations.

---

# Part H: Reshaping and Manipulating Arrays

## 22.31 What is reshaping?

Reshaping changes the dimensions of an array without changing its logical number of elements.

```python
arr = np.arange(1, 7)

result = arr.reshape(2, 3)

print(result)
```

Output:

```text
[[1 2 3]
 [4 5 6]]
```

Six elements can be reshaped into:

```text
(6,)
(1, 6)
(2, 3)
(3, 2)
(6, 1)
```

They cannot be reshaped into `(4, 4)` because that requires 16 elements.

---

## 22.32 What does `-1` mean in reshape?

```python
arr = np.arange(12)

result = arr.reshape(3, -1)

print(result.shape)
```

Output:

```text
(3, 4)
```

NumPy automatically calculates the missing dimension.

Another example:

```python
arr.reshape(-1, 2)
```

Resulting shape:

```text
(6, 2)
```

Only one dimension may be inferred using `-1`.

---

## 22.33 Flatten vs ravel

```python
arr = np.array([
    [1, 2],
    [3, 4]
])
```

Using flatten:

```python
a = arr.flatten()
```

Using ravel:

```python
b = arr.ravel()
```

Both produce:

```text
[1 2 3 4]
```

| `flatten()` | `ravel()` |
|---|---|
| Always returns a copy | Returns a view where possible, otherwise a copy |
| Independent data buffer | May share underlying memory |
| Predictable isolation | Potentially more memory-efficient |

### Important interview question

Does modifying the result of `ravel()` always modify the original array?

No. It depends on whether the returned array shares memory with the original.

---

## 22.34 Transpose

Transpose exchanges dimensions according to a specified axis ordering.

For a two-dimensional matrix:

```python
arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(arr.T)
```

Output:

```text
[[1 4]
 [2 5]
 [3 6]]
```

Original shape:

```text
(2, 3)
```

Transposed shape:

```text
(3, 2)
```

### Tricky question

```python
arr = np.array([1, 2, 3])

print(arr.T.shape)
```

Output:

```text
(3,)
```

Transposing a one-dimensional array does not turn it into a column vector.

Use:

```python
arr.reshape(-1, 1)
```

To obtain shape `(3, 1)`.

---

## 22.35 `expand_dims()` and `squeeze()`

### Expand dimensions

```python
arr = np.array([1, 2, 3])

result = np.expand_dims(
    arr,
    axis=0
)

print(result.shape)
```

Output:

```text
(1, 3)
```

### Remove size-one dimensions

```python
arr = np.array([
    [1, 2, 3]
])

result = np.squeeze(arr)

print(result.shape)
```

Output:

```text
(3,)
```

These operations are particularly useful when preparing inputs for machine learning models.

For example, a model may expect:

```text
(batch_size, feature_count)
```

But a single observation may initially have shape:

```text
(feature_count,)
```

Adding a batch dimension resolves the mismatch.

---

## 22.36 Concatenation vs stacking

```python
a = np.array([1, 2, 3])

b = np.array([4, 5, 6])
```

### Concatenate

```python
print(np.concatenate([a, b]))
```

Output:

```text
[1 2 3 4 5 6]
```

### Stack

```python
print(np.stack([a, b]))
```

Output:

```text
[[1 2 3]
 [4 5 6]]
```

| Function | Purpose |
|---|---|
| `concatenate()` | Join along an existing axis |
| `stack()` | Join along a newly created axis |
| `vstack()` | Stack vertically |
| `hstack()` | Stack horizontally according to dimensionality |
| `split()` | Divide into equal sections or at specified indices |
| `array_split()` | Divide into potentially unequal sections |

### Performance warning

Repeatedly concatenating one array at a time inside a large loop can cause excessive allocations and copying.

Collect smaller arrays and concatenate once, or preallocate the final output when its size is known.

---

# Part I: Views, Copies and Memory Layout

## 22.37 What is a NumPy view?

A view is an array that shares underlying data with another array.

```python
a = np.array([10, 20, 30, 40])

b = a[1:3]

b[0] = 999

print(a)
```

Output:

```text
[ 10 999  30  40]
```

The original array changes because basic slicing normally creates a view.

```text
Original Array
[10][999][30][40]
      ↑    ↑
      └────┘
       View
```

---

## 22.38 What is a copy?

A copy has an independent data buffer.

```python
a = np.array([10, 20, 30])

b = a.copy()

b[0] = 999

print(a)
print(b)
```

Output:

```text
[10 20 30]
[999  20  30]
```

### Views vs copies

| Operation | Typical behaviour |
|---|---|
| `b = a` | Same array object |
| Basic slicing | View |
| `a.view()` | View |
| `a.copy()` | Copy |
| Fancy indexing | Copy |
| Boolean indexing | Copy |
| Transpose | View |
| Reshape | View where possible |
| Flatten | Copy |
| Ravel | View where possible |

### Check memory sharing

```python
print(np.shares_memory(a, b))
```

This can determine whether two arrays share memory.

---

## 22.39 Why is this important?

Suppose your AI system stores a normalized document embedding matrix.

```python
embeddings = np.array([
    [0.1, 0.2],
    [0.3, 0.4],
    [0.5, 0.6]
])

selected = embeddings[:2]

selected *= 10
```

The original embedding matrix is modified.

If you intended to experiment with selected embeddings without modifying the original index data, create an explicit copy.

```python
selected = embeddings[:2].copy()
```

Unintended mutations can cause difficult-to-diagnose data-processing bugs.

---

## 22.40 What is contiguous memory?

A contiguous array stores its elements in a regular, uninterrupted memory arrangement according to a particular ordering.

Consider:

```python
arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
```

### C-order — Row-major

```text
[1][2][3][4][5][6]
```

Rows are stored consecutively.

### Fortran-order — Column-major

```text
[1][4][2][5][3][6]
```

Columns are stored consecutively.

| C-order | Fortran-order |
|---|---|
| Row-major | Column-major |
| Common NumPy default | Common in certain numerical libraries |
| Last axis varies fastest | First axis varies fastest |

Memory access patterns affect cache locality and numerical performance.

---

## 22.41 What are strides?

Strides describe how many bytes NumPy must move in the underlying memory buffer to advance one position along an axis.

```python
arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
], dtype=np.int32)

print(arr.shape)
print(arr.strides)
```

Output:

```text
(2, 3)
(12, 4)
```

Each integer occupies four bytes.

Moving to the next row requires:

\[
3\times4=12\ bytes
\]

Moving to the next column requires four bytes.

### Transposed array

```python
print(arr.T.strides)
```

Output:

```text
(4, 12)
```

NumPy can often transpose an array simply by changing metadata describing how to interpret its buffer, without physically rearranging every element.

---

## 22.42 Check memory contiguity

```python
print(arr.flags["C_CONTIGUOUS"])

print(arr.flags["F_CONTIGUOUS"])
```

You can convert an array to a C-contiguous representation:

```python
contiguous = np.ascontiguousarray(arr)
```

It creates a copy when required.

Contiguous buffers can be particularly important when passing arrays to native machine learning libraries and vector-search implementations.

---

# Part J: Aggregation and Statistical Operations

## 22.43 Important statistical functions

```python
revenue = np.array([
    100000,
    120000,
    150000,
    180000,
    200000
])
```

| Function | Result |
|---|---:|
| `np.sum(revenue)` | 750,000 |
| `np.mean(revenue)` | 150,000 |
| `np.median(revenue)` | 150,000 |
| `np.min(revenue)` | 100,000 |
| `np.max(revenue)` | 200,000 |
| `np.argmin(revenue)` | 0 |
| `np.argmax(revenue)` | 4 |
| `np.ptp(revenue)` | 100,000 |
| `np.percentile(revenue, 50)` | 150,000 |

The `argmin()` and `argmax()` functions return indices rather than values.

---

## 22.44 Mean vs median

Suppose five employees have these monthly salaries:

```python
salaries = np.array([
    30000,
    35000,
    40000,
    45000,
    500000
])

print(np.mean(salaries))
print(np.median(salaries))
```

Output:

```text
130000.0
40000.0
```

The unusually high salary significantly increases the mean.

The median better represents the middle employee's salary in this particular dataset.

### Interview answer

The mean uses every numerical value and is sensitive to extreme observations. The median represents the middle of the ordered dataset and is generally more resistant to outliers.

---

## 22.45 Variance and standard deviation

Variance and standard deviation measure the spread of numerical observations.

Consider:

```python
arr = np.array([10, 20, 30, 40, 50])
```

Mean:

\[
\mu=30
\]

Population variance:

\[
\sigma^2=\frac{\sum(x_i-\mu)^2}{N}
\]

\[
=\frac{400+100+0+100+400}{5}=200
\]

Population standard deviation:

\[
\sigma=\sqrt{200}\approx14.14
\]

Python:

```python
print(np.var(arr))
print(np.std(arr))
```

Output:

```text
200.0
14.142135623730951
```

---

## 22.46 Population vs sample standard deviation

NumPy uses `ddof=0` by default.

```python
np.std(arr, ddof=0)
```

Population standard deviation:

```text
14.1421
```

For the commonly used sample standard deviation:

```python
np.std(arr, ddof=1)
```

Output:

```text
15.8114
```

| Population variance | Sample variance |
|---|---|
| Divides by N | Divides by N−1 |
| `ddof=0` | `ddof=1` |
| Appropriate for describing the full population | Commonly used when estimating population variance from a sample |

This distinction is important because NumPy and Pandas have different default degrees-of-freedom settings for their standard deviation functions.

---

## 22.47 Percentiles and quartiles

```python
arr = np.array([
    10, 20, 30, 40, 50
])

print(np.percentile(arr, [25, 50, 75]))
```

Output:

```text
[20. 30. 40.]
```

| Measure | Meaning |
|---|---|
| Q1 | 25th percentile |
| Q2 | 50th percentile, or median |
| Q3 | 75th percentile |
| IQR | Interquartile range: Q3 − Q1 |

These are useful for analyzing response times, transaction values, employee productivity and operational performance.

---

## 22.48 Outlier detection using IQR

```python
values = np.array([
    10, 12, 13, 14,
    15, 16, 100
])

q1 = np.percentile(values, 25)

q3 = np.percentile(values, 75)

iqr = q3 - q1

lower = q1 - 1.5 * iqr

upper = q3 + 1.5 * iqr

outliers = values[
    (values < lower)
    | (values > upper)
]

print(outliers)
```

Output:

```text
[100]
```

This flags 100 as an unusual observation under the IQR rule.

An outlier is not necessarily invalid data. It may represent a genuine unusual transaction, a business opportunity or an operational incident.

Do not automatically delete every flagged observation.

---

# Part K: Handling Missing and Invalid Numerical Values

## 22.49 What is NaN?

NaN stands for **Not a Number**.

It is commonly used to represent missing or undefined values in floating-point arrays.

```python
arr = np.array([
    100,
    200,
    np.nan,
    400
])
```

Ordinary aggregation:

```python
print(np.mean(arr))
```

Output:

```text
nan
```

To ignore NaN values:

```python
print(np.nanmean(arr))
```

Output:

```text
233.33333333333334
```

### NaN-aware functions

| Ordinary function | NaN-aware function |
|---|---|
| `np.sum()` | `np.nansum()` |
| `np.mean()` | `np.nanmean()` |
| `np.median()` | `np.nanmedian()` |
| `np.std()` | `np.nanstd()` |
| `np.min()` | `np.nanmin()` |
| `np.max()` | `np.nanmax()` |

Ignoring missing data must be an intentional business decision, not merely a convenient way to eliminate NaN values.

---

## 22.50 How to detect NaN values

```python
arr = np.array([
    10,
    np.nan,
    30
])

print(np.isnan(arr))
```

Output:

```text
[False  True False]
```

Remove missing values:

```python
clean = arr[~np.isnan(arr)]

print(clean)
```

Output:

```text
[10. 30.]
```

Replace missing values with zero:

```python
np.nan_to_num(arr, nan=0)
```

Output:

```text
[10.  0. 30.]
```

### Important interview point

```python
np.nan == np.nan
```

Returns:

```text
False
```

Use `np.isnan()` to detect NaN rather than equality comparison.

---

## 22.51 Division by zero

Suppose you are calculating profit margins.

```python
revenue = np.array([
    100000,
    0,
    200000
])

profit = np.array([
    30000,
    0,
    80000
])
```

Direct division produces an undefined result for the zero-revenue month.

A safer implementation is:

```python
margin = np.full(
    revenue.shape,
    np.nan,
    dtype=float
)

np.divide(
    profit,
    revenue,
    out=margin,
    where=revenue != 0
)

margin *= 100

print(margin)
```

Output:

```text
[30. nan 40.]
```

This preserves the distinction between a zero profit margin and an undefined profit margin.

That distinction is important when generating financial dashboards and automated business reports.

---

## 22.52 `np.where()`

`np.where()` selects values according to a condition.

```python
profit = np.array([
    30000,
    -10000,
    50000,
    -5000
])

status = np.where(
    profit >= 0,
    "Non-negative",
    "Loss"
)

print(status)
```

Output:

```text
['Non-negative' 'Loss' 'Non-negative' 'Loss']
```

### Multiple conditions using `np.select()`

```python
scores = np.array([
    95, 80, 65, 40
])

conditions = [
    scores >= 90,
    scores >= 75,
    scores >= 50
]

choices = [
    "Excellent",
    "Good",
    "Average"
]

result = np.select(
    conditions,
    choices,
    default="Poor"
)

print(result)
```

Output:

```text
['Excellent' 'Good' 'Average' 'Poor']
```

This is useful for classifying performance levels, contractual risk scores or operational metrics.

---

# Part L: Linear Algebra and Matrix Operations

This section is particularly important for AI engineering because neural networks, transformers, embeddings and attention mechanisms depend heavily on linear algebra.

## 22.53 What is a vector?

A vector is an ordered collection of numerical values.

```python
vector = np.array([
    0.2,
    0.5,
    0.8
])
```

An embedding is an example of a numerical vector representing information in a learned feature space.

```text
Text → Embedding Model → Numerical Vector
```

## 22.54 What is a matrix?

A matrix is a two-dimensional arrangement of numerical values.

```python
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6]
])
```

A neural network layer's weights can often be represented as a matrix.

---

## 22.55 Element-wise multiplication vs matrix multiplication

Consider:

```python
a = np.array([
    [1, 2],
    [3, 4]
])

b = np.array([
    [5, 6],
    [7, 8]
])
```

### Element-wise multiplication

```python
print(a * b)
```

Output:

```text
[[ 5 12]
 [21 32]]
```

Each element is multiplied by its corresponding element.

### Matrix multiplication

```python
print(a @ b)
```

Output:

```text
[[19 22]
 [43 50]]
```

Calculation:

\[
1\times5+2\times7=19
\]

\[
1\times6+2\times8=22
\]

| Operation | Meaning |
|---|---|
| `a * b` | Element-wise multiplication |
| `np.multiply(a, b)` | Element-wise multiplication |
| `a @ b` | Matrix multiplication |
| `np.matmul(a, b)` | Matrix multiplication |

---

## 22.56 Matrix multiplication shape rules

For ordinary two-dimensional matrices:

```text
Matrix A: (m, n)

Matrix B: (n, p)

Result:   (m, p)
```

The inner dimensions must match.

### LLM example

Suppose a transformer receives:

```text
Input hidden states: (512, 4096)

Projection weights:  (4096, 1024)
```

Matrix multiplication produces:

```text
Output: (512, 1024)
```

This type of transformation is fundamental to neural network layers.

---

## 22.57 `np.dot()` vs `np.matmul()`

| `np.dot()` | `np.matmul()` |
|---|---|
| Dot product for 1D arrays | Dot product for two 1D arrays |
| Matrix product for two 2D arrays | Matrix product for two 2D arrays |
| Supports scalar multiplication | Does not accept scalar operands |
| Different contraction behaviour for higher dimensions | Supports broadcasted batches of matrices |

For modern matrix multiplication code, the `@` operator or `np.matmul()` often communicates the intended operation more clearly.

---

## 22.58 Dot product

```python
a = np.array([1, 2, 3])

b = np.array([4, 5, 6])

print(np.dot(a, b))
```

Calculation:

\[
1\times4+2\times5+3\times6=32
\]

Output:

```text
32
```

Dot products are widely used in embeddings, neural networks and transformer attention.

---

## 22.59 Vector norm

A vector norm measures the magnitude of a vector.

For the Euclidean or L2 norm:

\[
||x||_2=\sqrt{x_1^2+x_2^2+\cdots+x_n^2}
\]

Example:

```python
vector = np.array([3, 4])

print(np.linalg.norm(vector))
```

Output:

```text
5.0
```

Because:

\[
\sqrt{3^2+4^2}=5
\]

---

## 22.60 Other important linear algebra operations

| NumPy function | Purpose |
|---|---|
| `np.linalg.norm()` | Vector or matrix norm |
| `np.linalg.det()` | Matrix determinant |
| `np.linalg.inv()` | Matrix inverse |
| `np.linalg.solve()` | Solve linear equations |
| `np.linalg.eig()` | Eigenvalues and eigenvectors |
| `np.linalg.svd()` | Singular value decomposition |
| `np.linalg.matrix_rank()` | Matrix rank |
| `np.linalg.pinv()` | Moore–Penrose pseudoinverse |

### Solve a system of equations

Suppose:

\[
2x+y=5
\]

\[
x-y=1
\]

Python:

```python
a = np.array([
    [2, 1],
    [1, -1]
])

b = np.array([5, 1])

solution = np.linalg.solve(a, b)

print(solution)
```

Output:

```text
[2. 1.]
```

For solving linear systems, generally prefer `np.linalg.solve(a, b)` over explicitly calculating the matrix inverse.

---

# Part M: NumPy for Embeddings and RAG

## 22.61 Cosine similarity

Cosine similarity measures the directional similarity between two nonzero vectors.

\[
Similarity(A,B)=
\frac{A\cdot B}{||A||_2||B||_2}
\]

### Interpretation

| Score | Mathematical meaning |
|---:|---|
| 1 | Same direction |
| 0 | Orthogonal directions |
| −1 | Opposite directions |

A high cosine similarity can indicate semantic similarity for suitable embedding models, but the score is not automatically a probability or confidence percentage.

---

## 22.62 Implement cosine similarity from scratch

```python
import numpy as np


def cosine_similarity(a, b):

    a = np.asarray(a, dtype=np.float32)
    b = np.asarray(b, dtype=np.float32)

    denominator = (
        np.linalg.norm(a)
        * np.linalg.norm(b)
    )

    if denominator == 0:
        raise ValueError(
            "Cosine similarity requires nonzero vectors"
        )

    return np.dot(a, b) / denominator
```

Usage:

```python
a = np.array([1, 2, 3])

b = np.array([2, 4, 6])

print(cosine_similarity(a, b))
```

Expected result:

```text
Approximately 1.0
```

Although the vector magnitudes differ, their directions are identical.

---

## 22.63 Build a simple vector search engine using NumPy

Suppose your document library contains four document embeddings.

```python
documents = [
    "Rental Agreement",
    "Employment Agreement",
    "Lease Termination Notice",
    "Software License"
]

embeddings = np.array([
    [0.8, 0.6, 0.1],
    [0.2, 0.1, 0.9],
    [0.9, 0.5, 0.1],
    [0.1, 0.3, 0.8]
], dtype=np.float32)
```

A user asks:

```text
How can I terminate my lease?
```

Assume the embedding model generates this illustrative vector:

```python
query = np.array([
    0.85,
    0.55,
    0.1
], dtype=np.float32)
```

Normalize document embeddings:

```python
norms = np.linalg.norm(
    embeddings,
    axis=1,
    keepdims=True
)

normalized_embeddings = embeddings / norms
```

Normalize the query:

```python
normalized_query = (
    query / np.linalg.norm(query)
)
```

Calculate all similarities:

```python
scores = (
    normalized_embeddings
    @ normalized_query
)
```

Retrieve the two highest-scoring documents:

```python
indices = np.argsort(scores)[-2:][::-1]

for index in indices:

    print(
        documents[index],
        round(float(scores[index]), 4)
    )
```

The highest-ranked results should be the lease termination notice and rental agreement.

### Architecture

```text
User Question
      ↓
Generate Query Embedding
      ↓
Normalize Query Vector
      ↓
Matrix Multiplication
      ↓
Similarity Scores
      ↓
Rank Documents
      ↓
Retrieve Top-K Results
      ↓
Supply Context to LLM
```

This is the mathematical foundation of a simple dense-vector retrieval system.

The embeddings above are manually constructed examples rather than outputs from an actual embedding model.

---

## 22.64 Euclidean distance vs cosine similarity vs dot product

| Metric | What it measures |
|---|---|
| Euclidean distance | Straight-line distance between vectors |
| Cosine similarity | Directional similarity |
| Dot product | Combined effect of magnitude and directional alignment |

Euclidean distance:

```python
distance = np.linalg.norm(a - b)
```

For unit-normalized vectors, dot product equals cosine similarity.

Their squared Euclidean distance is also related to cosine similarity:

\[
||a-b||^2=2-2(a\cdot b)
\]

Therefore, these metrics produce equivalent rankings for unit-normalized vectors under corresponding similarity and distance ordering.

This is important when configuring FAISS, OpenSearch and other vector-search infrastructure.

---

## 22.65 Why use FAISS instead of NumPy for millions of embeddings?

The example above calculates similarity against every stored vector.

For \(N\) documents with embedding dimension \(D\):

\[
Time\ Complexity=O(ND)
\]

This is called brute-force or exhaustive vector search.

| NumPy exhaustive search | Indexed vector search |
|---|---|
| Compares every stored vector | May search a smaller candidate space |
| Exact ranking under the selected metric | Can support exact or approximate search |
| Simple implementation | More complex indexing |
| Useful for smaller datasets and benchmarks | Better suited to many large-scale retrieval workloads |

FAISS supports both exact and approximate vector indexes.

For OfflineLM, a NumPy-based search implementation can be useful for understanding retrieval fundamentals and establishing an exact baseline. FAISS or another suitable vector-search engine can then improve scalability.

---

# Part N: Neural Network Operations Using NumPy

## 22.66 Implement a simple neural network layer

A fully connected layer performs:

\[
Y=XW+B
\]

Where \(X\) is the input, \(W\) represents weights and \(B\) represents biases.

```python
x = np.array([
    [1, 2, 3]
])

weights = np.array([
    [0.1, 0.2],
    [0.3, 0.4],
    [0.5, 0.6]
])

bias = np.array([
    0.1, 0.2
])

output = x @ weights + bias

print(output)
```

Output:

```text
[[2.3 3. ]]
```

The matrix multiplication calculates the weighted input. Broadcasting adds the bias.

---

## 22.67 Activation functions

Activation functions introduce nonlinear transformations.

### ReLU

\[
ReLU(x)=\max(0,x)
\]

```python
def relu(x):

    return np.maximum(0, x)


print(relu(np.array([-2, -1, 0, 1, 2])))
```

Output:

```text
[0 0 0 1 2]
```

### Sigmoid

\[
\sigma(x)=\frac{1}{1+e^{-x}}
\]

```python
def sigmoid(x):

    return 1 / (1 + np.exp(-x))
```

Sigmoid maps finite inputs into values mathematically between zero and one.

For extreme numerical values, use a numerically stable implementation.

---

## 22.68 Implement softmax

Softmax converts a collection of numerical scores into a normalized probability distribution along a chosen axis.

\[
Softmax(x_i)=\frac{e^{x_i}}{\sum_j e^{x_j}}
\]

### Numerically stable implementation

```python
def softmax(x, axis=-1):

    shifted = x - np.max(
        x,
        axis=axis,
        keepdims=True
    )

    exp_values = np.exp(shifted)

    return exp_values / np.sum(
        exp_values,
        axis=axis,
        keepdims=True
    )
```

Usage:

```python
logits = np.array([2.0, 1.0, 0.1])

print(softmax(logits))
```

Approximate output:

```text
[0.6590 0.2424 0.0986]
```

### Why subtract the maximum value?

Directly computing `np.exp()` on large positive logits can cause numerical overflow.

Subtracting the maximum preserves the mathematical softmax distribution while improving numerical stability.

This is fundamental to understanding transformer attention and LLM token probabilities.

---

## 22.69 Implement scaled dot-product attention

The attention formula discussed earlier in our AI preparation is:

\[
Attention(Q,K,V)=
Softmax\left(
\frac{QK^T}{\sqrt{d_k}}
\right)V
\]

A simplified NumPy implementation:

```python
def attention(q, k, v):

    dimension = q.shape[-1]

    scores = (
        q @ k.T
        / np.sqrt(dimension)
    )

    weights = softmax(
        scores,
        axis=-1
    )

    output = weights @ v

    return output, weights
```

Example:

```python
q = np.array([
    [1.0, 0.0],
    [0.0, 1.0]
])

k = np.array([
    [1.0, 0.0],
    [0.0, 1.0]
])

v = np.array([
    [10.0, 0.0],
    [0.0, 20.0]
])

output, weights = attention(q, k, v)

print(weights)

print(output)
```

Approximate attention weights:

```text
[[0.6698 0.3302]
 [0.3302 0.6698]]
```

Approximate output:

```text
[[ 6.6976  6.6048]
 [ 3.3024 13.3952]]
```

This is a small educational implementation of unmasked, single-head attention using two-dimensional matrices. Production transformers also incorporate batching, multiple attention heads, masking, positional information and optimized kernels.

---

# Part O: Random Number Generation

## 22.70 Generate random numbers

NumPy provides random number generators for simulations, statistical analysis, machine learning and testing.

```python
rng = np.random.default_rng(42)
```

### Random integers

```python
numbers = rng.integers(
    low=1,
    high=100,
    size=5
)
```

Generates five integers between 1 and 99.

### Uniform distribution

```python
values = rng.random(5)
```

Generates values from a uniform distribution over `[0, 1)`.

### Normal distribution

```python
values = rng.normal(
    loc=100,
    scale=15,
    size=1000
)
```

Generates 1,000 samples from a normal distribution with mean 100 and standard deviation 15.

---

## 22.71 What is a random seed?

A seed initializes a pseudorandom number generator's state.

```python
rng1 = np.random.default_rng(42)

rng2 = np.random.default_rng(42)

print(
    rng1.integers(0, 100, size=5)
)

print(
    rng2.integers(0, 100, size=5)
)
```

With the same generator implementation and equivalent calls, both sequences should match.

Random seeds are important for reproducible experiments, model evaluation, testing and benchmarking.

They do not guarantee identical results across every library version, hardware environment or machine learning runtime.

---

## 22.72 Generate a synthetic business dataset

Suppose you want to demonstrate an AI-powered reporting system without using confidential company records.

```python
rng = np.random.default_rng(42)

daily_revenue = rng.normal(
    loc=100000,
    scale=15000,
    size=30
)

daily_expenses = rng.normal(
    loc=70000,
    scale=10000,
    size=30
)

daily_profit = (
    daily_revenue
    - daily_expenses
)

print("Total revenue:", daily_revenue.sum())

print("Total profit:", daily_profit.sum())

print("Average daily profit:", daily_profit.mean())
```

This generates synthetic financial observations suitable for experimenting with reports, charts and anomaly detection.

Synthetic data should be clearly identified as synthetic rather than presented as actual business performance.

---

# Part P: Correlation, Normalization and Standardization

## 22.73 What is correlation?

Correlation measures the strength and direction of an association between variables.

```python
marketing_spend = np.array([
    10, 20, 30, 40, 50
])

revenue = np.array([
    100, 200, 300, 400, 500
])

correlation = np.corrcoef(
    marketing_spend,
    revenue
)

print(correlation)
```

Output:

```text
[[1. 1.]
 [1. 1.]]
```

Pearson correlation ranges from −1 to 1.

| Correlation | Meaning |
|---:|---|
| +1 | Perfect positive linear relationship |
| 0 | No linear correlation |
| −1 | Perfect negative linear relationship |

A correlation near zero does not necessarily mean there is no relationship; nonlinear relationships may still exist.

Most importantly, **correlation does not prove causation**.

An AI-generated business report should not automatically claim that marketing expenditure caused higher revenue simply because the two variables are correlated.

---

## 22.74 What is normalization?

Min-max normalization rescales numerical values to a specified interval, commonly zero to one.

\[
x'=\frac{x-x_{min}}{x_{max}-x_{min}}
\]

```python
arr = np.array([
    10, 20, 30, 40, 50
])

normalized = (
    (arr - arr.min())
    / (arr.max() - arr.min())
)

print(normalized)
```

Output:

```text
[0.   0.25 0.5  0.75 1.  ]
```

A constant-valued feature requires special handling because its maximum and minimum are equal.

---

## 22.75 What is standardization?

Standardization transforms numerical values using their mean and standard deviation.

\[
z=\frac{x-\mu}{\sigma}
\]

```python
arr = np.array([
    10, 20, 30, 40, 50
])

standardized = (
    (arr - arr.mean())
    / arr.std()
)

print(standardized)
```

Approximate output:

```text
[-1.4142 -0.7071 0. 0.7071 1.4142]
```

The transformed dataset has approximately zero mean and unit population standard deviation.

### Normalization vs standardization

| Normalization | Standardization |
|---|---|
| Often rescales to 0–1 | Centers around zero |
| Uses minimum and maximum | Uses mean and standard deviation |
| Sensitive to extreme min/max values | Can also be sensitive to outliers |
| Produces a bounded range for the fitted data | Does not impose a fixed range |
| Common for scale-sensitive applications | Common in ML preprocessing |

For machine learning, calculate transformation parameters using training data and reuse those parameters for validation, test and future data. Calculating them from the complete dataset can cause data leakage.

---

# Part Q: NumPy Performance Optimization

## 22.76 Benchmark Python lists vs NumPy

```python
import time
import numpy as np

n = 1_000_000

python_list = list(range(n))

numpy_array = np.arange(
    n,
    dtype=np.int64
)

started = time.perf_counter()

python_result = [
    x * x
    for x in python_list
]

python_time = (
    time.perf_counter() - started
)

started = time.perf_counter()

numpy_result = numpy_array ** 2

numpy_time = (
    time.perf_counter() - started
)

print("Python time:", python_time)

print("NumPy time:", numpy_time)

print(
    "Speedup:",
    python_time / numpy_time
)
```

NumPy will generally perform this numerical workload more efficiently.

Actual speedup depends on hardware, array size, dtype, implementation and memory bandwidth. Use repeated benchmark runs for reliable comparisons.

---

## 22.77 Does `np.vectorize()` make Python functions faster?

This is a tricky interview question.

```python
def square(x):

    return x ** 2


vectorized = np.vectorize(square)

result = vectorized(
    np.array([1, 2, 3, 4])
)
```

Output:

```text
[ 1  4  9 16]
```

Despite its name, `np.vectorize()` is primarily a convenience mechanism for applying a Python function to array elements.

It does not generally convert the function into an optimized native numerical kernel.

### Better approach

```python
arr ** 2
```

This directly uses NumPy's numerical implementation.

| Native NumPy operation | `np.vectorize()` |
|---|---|
| Optimized native array operations | Applies an underlying callable repeatedly |
| Generally faster for suitable numerical operations | Primarily improves interface convenience |
| Avoids many Python-level operations | Can retain substantial Python overhead |

---

## 22.78 In-place operations

Consider:

```python
arr = np.array([
    10, 20, 30
])

arr = arr * 2
```

This normally creates a new result array.

An in-place alternative:

```python
arr *= 2
```

This modifies the existing array.

In-place operations can reduce temporary allocations, but they also modify shared data and may be constrained by dtype compatibility.

---

## 22.79 Use the `out` parameter

Many NumPy functions allow you to supply an existing output array.

```python
a = np.array([1, 2, 3])

b = np.array([4, 5, 6])

result = np.empty_like(a)

np.add(a, b, out=result)

print(result)
```

Output:

```text
[5 7 9]
```

This can be useful when repeatedly performing calculations using a reusable buffer.

---

## 22.80 `argsort()` vs `argpartition()`

Suppose you have similarity scores for one million documents but need only the top ten.

Sorting every score may perform unnecessary work.

```python
indices = np.argsort(scores)[-10:]
```

An alternative:

```python
k = 10

indices = np.argpartition(
    scores,
    -k
)[-k:]
```

The selected indices are not guaranteed to be internally sorted.

Sort only the selected candidates:

```python
indices = indices[
    np.argsort(scores[indices])[::-1]
]
```

| `argsort()` | `argpartition()` |
|---|---|
| Produces complete sorted indices | Partitions around specified positions |
| Useful for complete rankings | Useful for Top-K selection |
| More sorting work | Can avoid sorting the complete array |

This optimization is useful in retrieval systems, recommendations and ranking dashboards.

---

## 22.81 Memory-mapped NumPy arrays

Suppose you have an embedding matrix larger than your available RAM.

NumPy provides `memmap` for file-backed array access.

```python
embeddings = np.memmap(

    "embeddings.dat",

    dtype=np.float32,

    mode="r",

    shape=(1_000_000, 768)
)
```

Access only the required section:

```python
batch = embeddings[:1000]
```

Memory mapping allows the operating system to load relevant file-backed pages as needed.

It does not eliminate memory requirements, and extensive random access may cause significant disk I/O.

This can be useful for large-scale numerical datasets and local embedding storage.

---

## 22.82 NumPy performance optimization cheat sheet

| Technique | Purpose |
|---|---|
| Vectorization | Reduce Python-level loops |
| Suitable dtype | Reduce memory and bandwidth consumption |
| Broadcasting | Avoid unnecessary repeated input arrays |
| Views | Avoid unnecessary copying |
| Preallocation | Avoid repeated memory allocations |
| In-place operations | Reduce temporary arrays |
| `out` parameter | Reuse output buffers |
| Contiguous arrays | Improve suitable memory-access patterns |
| `argpartition()` | Efficient candidate selection |
| Memory mapping | Access large file-backed numerical datasets |
| Optimized BLAS | Accelerate supported linear algebra operations |
| Chunked operations | Control peak memory consumption |

Broadcasting can still produce very large output arrays. Always consider the resulting shape before executing an operation.

---

# Part R: Practical Project — Business Performance Analysis Using NumPy

This exercise is directly relevant to your target role's responsibilities for business analytics, automated reporting and MIS dashboards.

## 22.83 Problem statement

A company wants to analyze monthly revenue, expenses, targets and profitability.

| Month | Revenue | Expenses | Revenue target |
|---|---:|---:|---:|
| August | ₹40 lakh | ₹25 lakh | ₹45 lakh |
| September | ₹45 lakh | ₹28 lakh | ₹48 lakh |
| October | ₹50 lakh | ₹30 lakh | ₹52 lakh |
| November | ₹35 lakh | ₹31 lakh | ₹55 lakh |

The company wants to understand its overall financial performance, revenue growth, profitability, target achievement and underperforming months.

---

## 22.84 Step 1: Create the dataset

```python
import numpy as np

months = np.array([
    "August",
    "September",
    "October",
    "November"
])

revenue = np.array([
    4000000,
    4500000,
    5000000,
    3500000
], dtype=np.int64)

expenses = np.array([
    2500000,
    2800000,
    3000000,
    3100000
], dtype=np.int64)

targets = np.array([
    4500000,
    4800000,
    5200000,
    5500000
], dtype=np.int64)
```

Integer values are used for the original monetary amounts.

---

## 22.85 Step 2: Calculate monthly profit

```python
profit = revenue - expenses

print(profit)
```

Output:

```text
[1500000 1700000 2000000  400000]
```

| Month | Profit |
|---|---:|
| August | ₹15 lakh |
| September | ₹17 lakh |
| October | ₹20 lakh |
| November | ₹4 lakh |

---

## 22.86 Step 3: Calculate profit margins

```python
profit_margin = (
    profit / revenue
) * 100

print(
    np.round(profit_margin, 2)
)
```

Output:

```text
[37.5  37.78 40.   11.43]
```

November experienced a significant decline in profitability.

---

## 22.87 Step 4: Calculate month-over-month revenue growth

```python
growth = (
    np.diff(revenue)
    / revenue[:-1]
) * 100

print(np.round(growth, 2))
```

Output:

```text
[ 12.5   11.11 -30.  ]
```

`np.diff()` calculates the difference between consecutive elements.

| Month | Revenue growth |
|---|---:|
| September | +12.50% |
| October | +11.11% |
| November | −30.00% |

---

## 22.88 Step 5: Calculate target achievement

```python
achievement = (
    revenue / targets
) * 100

print(
    np.round(achievement, 2)
)
```

Output:

```text
[88.89 93.75 96.15 63.64]
```

| Month | Target achievement |
|---|---:|
| August | 88.89% |
| September | 93.75% |
| October | 96.15% |
| November | 63.64% |

---

## 22.89 Step 6: Identify best and worst-performing months

```python
best_index = np.argmax(profit)

worst_index = np.argmin(profit)

print(
    "Best month:",
    months[best_index]
)

print(
    "Worst month:",
    months[worst_index]
)
```

Output:

```text
Best month: October
Worst month: November
```

---

## 22.90 Step 7: Flag underperforming months

Suppose management defines a month as underperforming when target achievement falls below 80% or profit margin falls below 20%.

```python
mask = (
    (achievement < 80)
    | (profit_margin < 20)
)

print(months[mask])
```

Output:

```text
['November']
```

This is rule-based performance monitoring rather than AI-based prediction.

An LLM can explain these findings, but the threshold evaluation should remain deterministic.

---

## 22.91 Step 8: Calculate overall business KPIs

```python
total_revenue = revenue.sum()

total_expenses = expenses.sum()

total_profit = profit.sum()

overall_margin = (
    total_profit / total_revenue
) * 100

overall_achievement = (
    total_revenue / targets.sum()
) * 100
```

Results:

| KPI | Value |
|---|---:|
| Total revenue | ₹170 lakh |
| Total expenses | ₹114 lakh |
| Total profit | ₹56 lakh |
| Overall profit margin | 32.94% |
| Total revenue target | ₹200 lakh |
| Overall target achievement | 85.00% |

### Important interview question

Should you calculate overall profit margin using:

```python
profit_margin.mean()
```

Not necessarily.

The correct company-wide margin is:

```python
profit.sum() / revenue.sum() * 100
```

The simple average of individual monthly margins gives each month equal weight regardless of its revenue.

The aggregate calculation properly weights the months by their revenue.

---

## 22.92 Step 9: Prepare structured data for an LLM

```python
metrics = {

    "total_revenue": int(total_revenue),

    "total_expenses": int(total_expenses),

    "total_profit": int(total_profit),

    "overall_profit_margin": round(
        float(overall_margin),
        2
    ),

    "target_achievement": round(
        float(overall_achievement),
        2
    ),

    "best_month": str(
        months[best_index]
    ),

    "worst_month": str(
        months[worst_index]
    ),

    "latest_revenue_growth": round(
        float(growth[-1]),
        2
    ),

    "underperforming_months": (
        months[mask].tolist()
    )
}
```

Result:

```json
{
  "total_revenue": 17000000,
  "total_expenses": 11400000,
  "total_profit": 5600000,
  "overall_profit_margin": 32.94,
  "target_achievement": 85.0,
  "best_month": "October",
  "worst_month": "November",
  "latest_revenue_growth": -30.0,
  "underperforming_months": [
    "November"
  ]
}
```

---

## 22.93 Step 10: Generate AI business insights

Supply these verified metrics to an LLM with instructions to explain the business performance without inventing additional facts.

Example generated insight:

> The company achieved ₹170 lakh in total revenue and ₹56 lakh in profit, with an overall profit margin of 32.94%.
>
> October was the most profitable month. November requires investigation because revenue declined by 30% compared with October and monthly profit fell to ₹4 lakh.
>
> Further analysis of regional sales, customer demand and expense categories is recommended to identify the underlying causes.

The recommended architecture is:

```text
Business Data
      ↓
NumPy / Pandas / SQL
      ↓
Deterministic Calculations
      ↓
Verified KPI Values
      ↓
LLM Interpretation
      ↓
Automated MIS Report
      ↓
Dashboard
```

**Use Python to calculate the numbers and AI to interpret and communicate the findings.**

---

# Part S: Tricky NumPy Output-Based Interview Questions

## Question 1: List vs array multiplication

```python
print([1, 2, 3] * 2)

print(np.array([1, 2, 3]) * 2)
```

Output:

```text
[1, 2, 3, 1, 2, 3]
[2 4 6]
```

Lists repeat; arrays perform element-wise multiplication.

---

## Question 2: Slicing and memory sharing

```python
a = np.array([1, 2, 3, 4])

b = a[:2]

b[0] = 100

print(a)
```

Output:

```text
[100   2   3   4]
```

Basic slicing creates a view.

---

## Question 3: Fancy indexing

```python
a = np.array([1, 2, 3, 4])

b = a[[0, 1]]

b[0] = 100

print(a)
```

Output:

```text
[1 2 3 4]
```

Advanced integer indexing produces a copy.

---

## Question 4: Broadcasting

```python
a = np.ones((3, 1))

b = np.ones((1, 4))

print((a + b).shape)
```

Output:

```text
(3, 4)
```

Both size-one dimensions can broadcast.

---

## Question 5: Axis

```python
arr = np.array([
    [1, 2],
    [3, 4]
])

print(arr.sum(axis=0))

print(arr.sum(axis=1))
```

Output:

```text
[4 6]
[3 7]
```

---

## Question 6: Reshape

```python
arr = np.arange(24)

print(arr.reshape(2, 3, -1).shape)
```

Output:

```text
(2, 3, 4)
```

Because:

\[
2\times3\times4=24
\]

---

## Question 7: NaN comparison

```python
print(np.nan == np.nan)
```

Output:

```text
False
```

---

## Question 8: Boolean array indexing

```python
a = np.array([
    10, 20, 30, 40
])

print(a[a % 20 == 0])
```

Output:

```text
[20 40]
```

---

## Question 9: Array truth value

```python
arr = np.array([1, 2, 3])

if arr:
    print("True")
```

Output:

```text
ValueError
```

An array containing multiple elements does not have an unambiguous scalar truth value.

Depending on your intention, use:

```python
arr.any()
```

Or:

```python
arr.all()
```

Or:

```python
arr.size > 0
```

---

## Question 10: In-place type conversion

```python
arr = np.array(
    [1, 2, 3],
    dtype=np.int32
)

arr += 0.5
```

Result:

```text
A NumPy casting error
```

The floating-point result cannot ordinarily be written back to the integer array using the default in-place casting rules.

Use:

```python
arr = arr.astype(float)

arr += 0.5
```

---

## Question 11: Matrix multiplication

```python
a = np.ones((2, 3))

b = np.ones((3, 4))

print(a @ b)
```

Output:

```text
[[3. 3. 3. 3.]
 [3. 3. 3. 3.]]
```

Resulting shape:

```text
(2, 4)
```

---

## Question 12: One-dimensional transpose

```python
a = np.array([1, 2, 3])

print(a.T.shape)
```

Output:

```text
(3,)
```

A one-dimensional array has no second axis to exchange with the first.

---

# Part T: Practical Coding Interview Questions

## 22.94 Reverse a NumPy array

```python
arr = np.array([1, 2, 3, 4])

result = arr[::-1]
```

Output:

```text
[4 3 2 1]
```

---

## 22.95 Find unique values and frequencies

```python
arr = np.array([
    1, 2, 2, 3, 3, 3
])

values, counts = np.unique(
    arr,
    return_counts=True
)

print(values)

print(counts)
```

Output:

```text
[1 2 3]
[1 2 3]
```

Useful for categorical frequency analysis and duplicate detection.

---

## 22.96 Find common elements between arrays

```python
a = np.array([1, 2, 3, 4])

b = np.array([3, 4, 5, 6])

print(np.intersect1d(a, b))
```

Output:

```text
[3 4]
```

---

## 22.97 Replace negative values with zero

```python
arr = np.array([
    -5, 10, -3, 20
])

result = np.maximum(arr, 0)

print(result)
```

Output:

```text
[ 0 10  0 20]
```

---

## 22.98 Normalize every row of an embedding matrix

```python
def normalize_embeddings(embeddings):

    embeddings = np.asarray(
        embeddings,
        dtype=np.float32
    )

    norms = np.linalg.norm(
        embeddings,
        axis=1,
        keepdims=True
    )

    result = np.zeros_like(
        embeddings
    )

    np.divide(
        embeddings,
        norms,
        out=result,
        where=norms != 0
    )

    return result
```

This preserves zero vectors as zeros while normalizing nonzero vectors.

A retrieval system should explicitly decide whether to reject or exclude zero embeddings because cosine similarity with a zero vector is undefined.

---

## 22.99 Calculate a moving average

```python
revenue = np.array([
    10, 20, 30, 40, 50
])

window = 3

moving_average = np.convolve(

    revenue,

    np.ones(window) / window,

    mode="valid"
)

print(moving_average)
```

Output:

```text
[20. 30. 40.]
```

A moving average helps smooth short-term fluctuations in business data.

---

# Part U: Important Interview Questions and Answers

| Question | Interview-ready answer |
|---|---|
| **1. What is NumPy?** | A Python library for efficient numerical computing and multidimensional arrays. |
| **2. What is ndarray?** | NumPy's primary N-dimensional array data structure. |
| **3. Why is NumPy faster than Python lists?** | Compact numerical storage, optimized native operations and reduced Python interpreter overhead. |
| **4. What is vectorization?** | Expressing operations over arrays rather than using explicit element-by-element Python loops. |
| **5. What is broadcasting?** | Performing operations between arrays with compatible but different shapes. |
| **6. What are broadcasting rules?** | Compare trailing dimensions; they must be equal or one must have size one. |
| **7. What is dtype?** | The representation used to store and interpret array elements. |
| **8. What is shape?** | The lengths of an array's dimensions. |
| **9. What is ndim?** | The number of array dimensions. |
| **10. What is size?** | The total number of array elements. |
| **11. What is itemsize?** | The number of bytes per array element. |
| **12. What are strides?** | Byte offsets required to advance one position along each axis. |
| **13. What is contiguous memory?** | An uninterrupted regular array layout under a specified memory ordering. |
| **14. What is a view?** | An array that shares underlying memory with another array. |
| **15. What is a copy?** | An array with an independent data buffer. |
| **16. Does slicing create a copy?** | Basic NumPy slicing normally creates a view. |
| **17. Does fancy indexing create a copy?** | Yes, advanced integer indexing returns a copy when retrieving values. |
| **18. What is Boolean masking?** | Selecting array elements using Boolean conditions. |
| **19. What is a ufunc?** | A universal function supporting element-wise array operations and broadcasting. |
| **20. What is the difference between flatten and ravel?** | Flatten always copies; ravel returns a view when possible. |
| **21. What is reshape?** | Changing array dimensions without changing its total element count. |
| **22. What does −1 mean in reshape?** | Automatically infer that dimension's length. |
| **23. What does axis=0 mean?** | Reduce the first dimension. For a 2D matrix, aggregate down rows. |
| **24. What does axis=1 mean?** | Reduce the second dimension. For a 2D matrix, aggregate across columns. |
| **25. What is keepdims?** | Preserve reduced dimensions with size one. |
| **26. What is NaN?** | A special floating-point representation commonly used for undefined or missing numerical values. |
| **27. How do you handle NaN?** | Detect with `isnan()` and apply suitable missing-data policies or NaN-aware functions. |
| **28. What is the difference between dot and element-wise multiplication?** | Dot products contract dimensions; element-wise multiplication multiplies corresponding values. |
| **29. What is cosine similarity?** | The normalized dot product measuring directional similarity between nonzero vectors. |
| **30. What is normalization?** | Rescaling values or vectors according to a defined numerical rule. |
| **31. What is standardization?** | Transforming values using the mean and standard deviation. |
| **32. What is a random seed?** | A value used to initialize a pseudorandom generator's state. |
| **33. Does np.vectorize improve performance automatically?** | No. It is primarily a convenience wrapper. |
| **34. What is integer overflow?** | A numerical result exceeding a fixed-width integer representation's range. |
| **35. What is np.where?** | An array operation for condition-based value selection. |
| **36. What is np.memmap?** | A mechanism for accessing numerical arrays backed by files. |
| **37. What is SIMD?** | Single Instruction, Multiple Data, a processor-level parallel operation mechanism. |
| **38. Does NumPy release the GIL?** | Many native numerical operations release it, but not all operations do. |
| **39. Does NumPy use GPUs automatically?** | Ordinary NumPy arrays and operations primarily execute on CPUs. |
| **40. How do you optimize NumPy applications?** | Use vectorization, suitable dtypes, preallocation, memory-aware layouts and avoid unnecessary copies. |

---

# Part V: Scenario-Based Interview Questions

## Scenario 1: Process 100 million numerical records with limited RAM

**Suggested answer:**

I would estimate the dataset size based on its dtype and number of elements. I would select an appropriate numerical representation, avoid unnecessary copies and process records in bounded chunks.

If the dataset exceeds available memory, I would consider memory mapping or an out-of-core analytical engine.

I would also persist intermediate results rather than accumulating all transformed arrays in memory.

---

## Scenario 2: Your business reporting system calculates inaccurate profit margins

I would first verify the metric definition, denominator and treatment of missing or zero revenue.

I would distinguish a simple average of individual margins from the correctly revenue-weighted aggregate margin.

I would also examine dtype precision, overflow and rounding policies, and use deterministic tests to validate the calculations before supplying metrics to the LLM.

---

## Scenario 3: You need to search one million document embeddings

I would use NumPy to understand and validate the similarity calculation and establish an exact-search baseline.

For scalable retrieval, I would evaluate FAISS, OpenSearch or another appropriate indexed vector-search system.

I would select the embedding dtype based on memory and accuracy requirements, normalize vectors where necessary and evaluate retrieval quality against representative queries.

---

## Scenario 4: NumPy is consuming unexpectedly large amounts of memory

I would inspect the array shapes, dtypes and temporary allocations.

Potential causes include unnecessary copies, repeated concatenation, accidental broadcasting into large multidimensional arrays and retaining intermediate results.

I would introduce appropriate views, preallocation, smaller dtypes and bounded processing where suitable.

---

## Scenario 5: Your neural network generates NaN values

I would check invalid inputs, division by zero, excessive numerical ranges, unstable exponential operations and unsuitable precision.

I would use numerical stability techniques such as subtracting the maximum before softmax, validating inputs and handling zero denominators explicitly.

---

## Scenario 6: Why not use NumPy for all AI computations instead of PyTorch?

NumPy provides efficient numerical computation and is excellent for preprocessing, mathematical experimentation and understanding model operations.

PyTorch additionally provides automatic differentiation, GPU execution, neural network abstractions, optimized training and inference integrations.

I would use each tool according to its purpose rather than implementing an entire deep learning framework from scratch using NumPy.

---

# Part W: Relating NumPy to Your Existing Projects

| Your project or feature | Relevant NumPy concept |
|---|---|
| RAG document retrieval | Cosine similarity and vector operations |
| Document embedding storage | dtype and memory estimation |
| Judicial document analytics | Aggregations and statistical operations |
| LLM usage dashboard | Mean, percentiles and trends |
| API latency monitoring | P50, P95 and P99 calculations |
| OfflineLM | Numerical precision and quantization |
| Local document search | Matrix multiplication and similarity ranking |
| Contract risk analytics | Boolean masking and categorical thresholds |
| Token consumption analysis | Aggregations and moving averages |
| Automated MIS reporting | Deterministic KPI calculations |
| AI model evaluation | Numerical metrics and statistical comparisons |
| Metadata processing | Filtering and batch transformations |

### How to explain NumPy during your interview

> I understand NumPy as the foundation of numerical computing in Python. Its vectorized operations, broadcasting and compact numerical arrays make it particularly useful for large-scale data analysis and machine learning.
>
> In AI applications, NumPy can be used for embedding normalization, cosine similarity, numerical transformations and performance evaluation.
>
> For business analytics, I would use NumPy, Pandas or SQL to calculate verified metrics such as revenue, profitability, growth and operational performance. I would then use an LLM to generate business insights based on those verified values rather than relying on the model for exact arithmetic.
>
> I also consider memory efficiency, dtype selection, numerical stability and appropriate processing strategies when working with large datasets.

---

# Revision Cheat Sheet

| Concept | Remember it as |
|---|---|
| ndarray | N-dimensional array |
| Shape | Length of each dimension |
| dtype | Numerical representation |
| ndim | Number of dimensions |
| itemsize | Bytes per element |
| nbytes | Logical element-storage size |
| Vectorization | Array-based numerical operations |
| Broadcasting | Compatible operations between different shapes |
| Axis 0 | Reduce first dimension |
| Axis 1 | Reduce second dimension |
| View | Shared data buffer |
| Copy | Independent data buffer |
| Strides | Byte offsets along dimensions |
| C-order | Row-major ordering |
| Fortran-order | Column-major ordering |
| Reshape | Change dimensions |
| Flatten | One-dimensional copy |
| Ravel | One-dimensional view where possible |
| Transpose | Reorder axes |
| Boolean masking | Condition-based filtering |
| Ufunc | Universal array function |
| NaN | Not a Number |
| Dot product | Sum of corresponding products for vectors |
| Matrix multiplication | Contract matching matrix dimensions |
| Norm | Vector magnitude |
| Cosine similarity | Directional similarity |
| Mean | Arithmetic average |
| Median | Middle ordered value |
| Variance | Mean squared deviation for the population |
| Standard deviation | Square root of variance |
| Percentile | Position in a numerical distribution |
| IQR | Q3 minus Q1 |
| Normalization | Rescale numerical values |
| Standardization | Center and scale using mean and deviation |
| SIMD | Single Instruction, Multiple Data |
| BLAS | Basic Linear Algebra Subprograms |
| Memmap | File-backed numerical array |
| Softmax | Normalize logits into probabilities |

---

# What should you prioritize for this interview?

| Concept | Priority |
|---|---|
| Python lists vs NumPy arrays | Very High |
| Why NumPy is faster | Very High |
| Shape, dtype and dimensions | Very High |
| Indexing and slicing | Very High |
| Boolean masking | Very High |
| Vectorization | Very High |
| Broadcasting | Very High |
| Axis 0 vs Axis 1 | Very High |
| Views vs copies | Very High |
| Reshaping and transposing | Very High |
| Statistical functions | Very High |
| NaN handling | Very High |
| Matrix multiplication | Very High |
| Cosine similarity | Very High |
| Embedding normalization | Very High |
| Business KPI calculations | Very High |
| NumPy memory optimization | Very High |
| Numerical precision | High |
| Correlation | High |
| Standardization | High |
| Softmax | High |
| Strides and memory layout | High |
| Random number generation | High |
| SIMD and BLAS | Medium to High |
| Eigenvalues and eigenvectors | Medium |
| Singular value decomposition | Medium |

The code examples are educational and have not been independently executed here. Performance comparisons, synthetic datasets and illustrative embeddings should not be presented as measured production results.

---

# Preparation Progress: 22/48 Topics (45.83%)

| Phase | Completed | Progress |
|---|---:|---:|
| Phase 1: AI and Automation | 17/17 | ✅ 100% |
| Phase 2: Python Development | 5/17 | 29.41% |
| Phase 3: Dashboard and MIS Development | 0/14 | 0% |
| **Overall** | **22/48** | **45.83%** |

`█████████░░░░░░░░░░░` **45.83%**

---

# Next: Topic 23 — Pandas and Data Analysis

Pandas is one of the **highest-priority topics for your target job role**, particularly for the Python development, automated reporting and MIS dashboard responsibilities.

We will cover:

- Pandas fundamentals and internal working.
- Series vs DataFrame.
- Reading CSV, Excel, JSON, SQL and Parquet.
- `loc` vs `iloc` vs `at` vs `iat`.
- Data selection and filtering.
- Missing values and duplicate records.
- Data type conversions.
- `apply()` vs `map()` vs vectorization.
- GroupBy and aggregation.
- `transform()` vs `agg()` vs `apply()`.
- Merge, join and concatenate.
- SQL joins vs Pandas merges.
- Pivot tables and crosstab.
- Melt, stack and unstack.
- Date and time processing.
- Time-series analysis and resampling.
- Rolling windows and cumulative calculations.
- MultiIndex.
- Memory optimization.
- Chunk-based processing.
- Pandas vs Polars vs DuckDB.
- Processing large business datasets.
- Automated revenue and expense analysis.
- Preparing datasets for interactive dashboards.
- Practical coding and scenario-based interview questions.

NumPy provides the numerical foundation. **Pandas will help you turn raw business data into meaningful, report-ready information.**