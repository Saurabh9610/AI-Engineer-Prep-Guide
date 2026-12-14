# Topic 30: PDF, CSV, JSON and Intelligent Document Processing

This is one of the most relevant topics for your AI Engineer interview because your existing legal technology work involves PDF judgments, scanned documents, OCR, rental agreements, bank statements, document chunking, AWS S3, Bedrock Knowledge Bases and structured LLM extraction.

In this topic, we will study everything from basic Python file handling to designing an **Intelligent Document Processing (IDP) pipeline**.

# Part A: Python File Handling

## 30.1 What is file handling?

File handling allows a Python application to read, write, modify and process information stored in files.

```text
Input File
    ↓
Read
    ↓
Parse
    ↓
Transform
    ↓
Validate
    ↓
Store / Analyze
```

Common business document formats include:

| Format | Typical use |
|---|---|
| TXT | Plain text and extracted document content |
| CSV | Transaction records |
| JSON | API responses and LLM outputs |
| JSONL | Large-scale record processing |
| XML | Enterprise data exchange |
| YAML | Configuration and agent skills |
| PDF | Legal judgments, contracts and invoices |
| DOCX | Editable Word documents |
| XLSX | Business reports and financial data |
| Parquet | Large analytical datasets |

## 30.2 Python file opening modes

```python
with open("document.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

| Mode | Meaning |
|---|---|
| `r` | Read existing file |
| `w` | Write, replacing existing content |
| `a` | Append content |
| `x` | Create a new file, failing if it exists |
| `rb` | Read binary content |
| `wb` | Write binary content |
| `r+` | Read and write existing file |
| `w+` | Read and write, truncating existing content |

Using `with` ensures the file is closed when execution leaves the context, including when an exception occurs.

## 30.3 Text files vs binary files

### Text files

Python decodes stored bytes into strings.

```python
with open("document.txt", "r", encoding="utf-8") as file:
    text = file.read()

print(type(text))
```

Output:

```text
<class 'str'>
```

### Binary files

Python returns raw bytes without text decoding.

```python
with open("judgment.pdf", "rb") as file:
    content = file.read()

print(type(content))
```

Output:

```text
<class 'bytes'>
```

PDFs, images, ZIP archives and Word documents should generally be opened in binary mode when handling their raw contents.

---

## 30.4 `read()` vs `readline()` vs `readlines()`

| Method | Behaviour |
|---|---|
| `read()` | Reads the complete remaining file or a specified amount |
| `readline()` | Reads the next line |
| `readlines()` | Returns remaining lines as a list |
| `for line in file` | Iterates through lines incrementally |

### Memory-efficient processing

Instead of:

```python
with open("large_file.txt") as file:
    lines = file.readlines()

for line in lines:
    process(line)
```

Use:

```python
with open("large_file.txt", encoding="utf-8") as file:
    for line in file:
        process(line)
```

The second approach avoids keeping every line in memory simultaneously, although individual lines can still be large.

This is particularly important when processing gigabytes of extracted judicial text.

## 30.5 `seek()` and `tell()`

`tell()` returns the current file position.

`seek()` changes the file position.

```python
with open("document.txt", "rb") as file:

    print(file.read(5))

    print(file.tell())

    file.seek(0)

    print(file.read(5))
```

For binary files, positions represent byte offsets. Text-mode positions have additional encoding-related restrictions.

These operations are useful for file format detection, incremental reading and selected random-access operations.

---

# Part B: Encoding and Unicode

## 30.6 What is character encoding?

Computers store bytes, not human-readable characters directly.

Character encoding defines how characters are represented using bytes.

```text
Human Text
    ↓ Encoding
Bytes
    ↓ Decoding
Human Text
```

| Encoding | Characteristics |
|---|---|
| ASCII | Basic 128-character set |
| UTF-8 | Variable-length Unicode encoding |
| UTF-16 | Unicode encoding using 16-bit code units |
| UTF-32 | Unicode encoding using 32-bit code units |
| Latin-1 | Single-byte character encoding |
| Windows-1252 | Common legacy Windows encoding |

UTF-8 is generally a suitable default for modern text-processing applications.

## 30.7 Unicode vs UTF-8

Unicode defines characters and their code points.

UTF-8 defines how those code points are represented as bytes.

```python
text = "न्यायालय"

encoded = text.encode("utf-8")

decoded = encoded.decode("utf-8")

print(decoded)
```

Output:

```text
न्यायालय
```

This is important for Indian judicial documents containing Hindi, Marathi, Tamil, Bengali and other languages.

## 30.8 UnicodeDecodeError

Suppose Python attempts to decode a legacy-encoded file as UTF-8.

```python
with open("legacy.txt", encoding="utf-8") as file:
    content = file.read()
```

It may raise:

```text
UnicodeDecodeError
```

Possible approaches include using known source encoding metadata, detecting byte-order marks and evaluating encoding-detection libraries.

Avoid automatically using:

```python
errors="ignore"
```

for legal or financial documents because it can silently discard important characters.

Using `errors="replace"` preserves an indication that decoding failed, but the affected text must still be treated as uncertain.

---

# Part C: CSV Processing

## 30.9 What is CSV?

CSV stands for **Comma-Separated Values**.

It is a plain-text format used to represent tabular information.

```csv
transaction_id,region,revenue,expenses
TX001,West,250000,150000
TX002,South,150000,90000
TX003,North,100000,60000
```

CSV files are widely used for exporting database records, transaction information, employee records and business metrics.

## 30.10 Reading CSV using Python's built-in module

```python
import csv

with open(
    "transactions.csv",
    encoding="utf-8",
    newline=""
) as file:

    reader = csv.DictReader(file)

    for row in reader:
        print(row)
```

Output:

```python
{
    "transaction_id": "TX001",
    "region": "West",
    "revenue": "250000",
    "expenses": "150000"
}
```

Notice that the numerical fields are returned as strings. You need to convert and validate them before calculating metrics.

### CSV module vs Pandas

| Python CSV module | Pandas |
|---|---|
| Built into Python | External library |
| Lightweight | Extensive analytical functionality |
| Suitable for sequential processing | Suitable for transformations and aggregations |
| Manual type conversion | Supports type inference and explicit dtypes |
| Low memory for incremental workloads | May require substantial memory |

## 30.11 Why not use `split(",")`?

Consider:

```csv
101,"Sharma, Rajesh",50000
```

Using:

```python
line.split(",")
```

incorrectly divides the name into separate fields.

A proper CSV parser understands quoted fields, delimiters, escaped characters and multiline values.

```python
import csv

row = next(csv.reader([
    '101,"Sharma, Rajesh",50000'
]))

print(row)
```

Output:

```python
['101', 'Sharma, Rajesh', '50000']
```

## 30.12 Process a 20 GB CSV with limited RAM

Use Pandas chunk-based reading.

```python
import pandas as pd

total_revenue = 0
total_expenses = 0

for chunk in pd.read_csv(
    "transactions.csv",
    usecols=["revenue", "expenses"],
    chunksize=100_000
):

    total_revenue += chunk["revenue"].sum()

    total_expenses += chunk["expenses"].sum()

print({
    "revenue": total_revenue,
    "expenses": total_expenses,
    "profit": total_revenue - total_expenses
})
```

```text
20 GB CSV
    ↓
100,000 Rows
    ↓
Calculate Partial Results
    ↓
Discard Processed Chunk
    ↓
Read Next Chunk
    ↓
Combine Results
```

### Important interview question

Can every calculation be performed independently on chunks?

No.

| Operation | Chunk-processing suitability |
|---|---|
| SUM | Easy to combine |
| COUNT | Easy to combine |
| MIN and MAX | Easy to combine |
| Mean | Combine total sum and total count |
| Median | Requires additional techniques |
| Exact global sorting | May require external sorting |
| Global deduplication | Requires persistent state or partitioning |
| Group-by | Requires merging intermediate aggregates |

For large financial datasets, use suitable exact numerical representations rather than assuming floating-point calculations are sufficiently precise.

---

# Part D: JSON and JSONL Processing

## 30.13 What is JSON?

JSON stands for **JavaScript Object Notation**.

It is a text-based format for representing structured information.

```json
{
  "document_id": "DOC101",
  "court": "Supreme Court",
  "judges": [
    "Justice A",
    "Justice B"
  ],
  "year": 2025,
  "is_scanned": false,
  "disposal_date": null
}
```

JSON is extensively used in API communication, LLM structured outputs, application configuration and database metadata.

### Python and JSON type mapping

| Python | JSON |
|---|---|
| `dict` | Object |
| `list` | Array |
| `str` | String |
| `int`, `float` | Number |
| `True` | `true` |
| `False` | `false` |
| `None` | `null` |

## 30.14 `json.load()` vs `json.loads()`

```python
import json

with open("metadata.json", encoding="utf-8") as file:
    data = json.load(file)
```

`json.load()` reads JSON from a file-like object.

```python
raw = '{"document_id": "DOC101"}'

data = json.loads(raw)
```

`json.loads()` parses a JSON string, bytes or bytearray.

Similarly:

```python
json.dump(data, file)
```

writes JSON to a file-like object.

```python
json.dumps(data)
```

returns a JSON-formatted string.

| Function | Purpose |
|---|---|
| `load()` | File to Python object |
| `loads()` | JSON string or bytes to Python object |
| `dump()` | Python object to JSON file |
| `dumps()` | Python object to JSON string |

---

## 30.15 Serialization and deserialization

Serialization converts application data into a representation suitable for storage or transfer.

Deserialization reconstructs application data from that representation.

```text
Python Object
      ↓ Serialization
JSON / MessagePack / Protobuf
      ↓ Deserialization
Python Object
```

Example:

```python
data = {
    "session_id": "SESSION101",
    "status": "completed"
}

serialized = json.dumps(data)

deserialized = json.loads(serialized)
```

### Common serialization formats

| Format | Characteristics |
|---|---|
| JSON | Human-readable and widely supported |
| XML | Hierarchical markup |
| MessagePack | Compact binary serialization |
| Protocol Buffers | Schema-based binary serialization |
| Pickle | Python-specific object serialization |

**Never deserialize untrusted Pickle files.** Pickle deserialization can execute arbitrary code.

## 30.16 Handling datetime, Decimal and UUID

Not every Python object can be directly serialized into JSON.

```python
from datetime import datetime

data = {
    "created_at": datetime.now()
}

json.dumps(data)
```

This raises a `TypeError`.

A simple solution:

```python
serialized = json.dumps(
    data,
    default=str
)
```

However, converting every unsupported value to a string can hide data-type problems.

For structured APIs, Pydantic provides explicit model-based serialization.

```python
from datetime import datetime
from uuid import UUID
from pydantic import BaseModel


class ProcessingJob(BaseModel):
    job_id: UUID
    created_at: datetime
    status: str


payload = job.model_dump(mode="json")
```

Here, `job` represents an instance of `ProcessingJob`.

This is particularly relevant when storing your Interact session UUIDs, timestamps, responses and usage records.

---

## 30.17 What is JSONL?

JSONL stands for **JSON Lines**.

Each line contains a separate JSON value, usually an object.

### Ordinary JSON

```json
[
  {"document_id": "DOC101"},
  {"document_id": "DOC102"},
  {"document_id": "DOC103"}
]
```

### JSONL

```json
{"document_id":"DOC101"}
{"document_id":"DOC102"}
{"document_id":"DOC103"}
```

JSONL is particularly useful for batch inference, large-scale document extraction, event logs and incremental ingestion.

## 30.18 Process JSONL incrementally

```python
import json


def read_jsonl(path):

    with open(path, encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):

            if not line.strip():
                continue

            try:
                yield json.loads(line)

            except json.JSONDecodeError as exc:

                raise ValueError(
                    f"Invalid JSON at line {line_number}"
                ) from exc
```

Usage:

```python
for record in read_jsonl("judgments.jsonl"):
    process_record(record)
```

The generator avoids loading the complete dataset into memory.

## 30.19 JSON vs JSONL vs Parquet

| JSON | JSONL | Parquet |
|---|---|---|
| One structured JSON document | Independent JSON values per line | Column-oriented binary dataset |
| Human-readable | Human-readable | Requires compatible software |
| Useful for API payloads | Useful for incremental records | Useful for analytical queries |
| Large arrays may require streaming parsers | Easy line-based processing | Efficient column selection and compression |
| Suitable for nested metadata | Suitable for batch extraction outputs | Suitable for millions of analytical records |

For your judicial extraction pipeline, a reasonable combination would be JSON for individual document metadata, JSONL for batch processing and Parquet for consolidated analytical datasets.

---

## 30.20 Handling malformed LLM JSON

Suppose an LLM returns:

```text
{
  "court": "Supreme Court",
  "year": 2025,
}
```

The trailing comma makes the JSON invalid.

```python
try:
    result = json.loads(raw_output)

except json.JSONDecodeError as exc:
    print(f"Parsing failed: {exc}")
```

A production pipeline should distinguish different failure types.

| Failure type | Example |
|---|---|
| Syntax failure | Missing comma or invalid quotation |
| Schema failure | `year` contains an unexpected object |
| Semantic failure | Petitioner and respondent are reversed |
| Completeness failure | Required court identifier is missing |
| Grounding failure | Extracted date does not appear in the document |

Your proposed JSON repair workflow can follow:

```text
Raw LLM Output
      ↓
JSON Parsing
      │
      ├── Success → Schema Validation
      │
      └── Failure
              ↓
        Safe Structural Repair
              ↓
        Parse Again
              ↓
        Constrained AI Repair
        or Source Re-extraction
              ↓
        Schema + Evidence Validation
```

A JSON repair operation should not invent missing legal facts.

**Valid JSON, valid schema and factually correct information are three different things.**

---

# Part E: XML, YAML and Configuration Processing

## 30.21 What is XML?

XML stands for **Extensible Markup Language**.

It represents hierarchical structured information.

```xml
<judgment>
    <case_number>CA 123/2025</case_number>
    <court>Supreme Court</court>
    <year>2025</year>
</judgment>
```

Python provides XML parsing capabilities:

```python
import xml.etree.ElementTree as ET

root = ET.fromstring(xml_content)

case_number = root.findtext("case_number")

print(case_number)
```

XML is commonly encountered in enterprise integrations, SOAP services, government data exchange and document formats.

When processing untrusted XML, use appropriately hardened parsers, resource limits and protections against malicious entity expansion and external-resource access.

## 30.22 What is YAML?

YAML is a human-readable data serialization format commonly used for configuration.

```yaml
pipeline:
  name: judicial_extraction
  concurrency: 5
  retry_attempts: 3

model:
  provider: bedrock
  temperature: 0
```

Read using PyYAML:

```python
import yaml

with open("config.yaml", encoding="utf-8") as file:
    config = yaml.safe_load(file)

print(config["pipeline"]["concurrency"])
```

Use safe parsing methods for untrusted YAML and validate the resulting configuration.

YAML is also relevant to agent skill definitions, CI/CD workflows, Docker Compose and knowledge-format configurations.

---

# Part F: PDF Fundamentals

## 30.23 What is a PDF?

PDF stands for **Portable Document Format**.

It is designed to preserve the visual representation of a document across devices and compatible applications.

A PDF is not necessarily a collection of ordinary paragraphs.

It may contain positioned text, fonts, images, vector graphics, annotations, form fields and other objects.

```text
PDF Document
│
├── Document Catalog
├── Page Tree
├── Page Objects
│   ├── Text Content
│   ├── Images
│   ├── Fonts
│   └── Graphics
├── Metadata
├── Annotations
└── Cross-reference Information
```

This explains why extracting text from a PDF is more complicated than reading a TXT file.

## 30.24 Types of PDF documents

| PDF type | Description | Extraction approach |
|---|---|---|
| Text-based PDF | Contains machine-readable text | Direct extraction |
| Scanned PDF | Contains page images | OCR |
| Hybrid PDF | Contains both text and images | Page-level extraction and OCR |
| OCR-layer PDF | Scanned images with searchable text layer | Extract and assess existing text |
| Form-based PDF | Contains interactive form fields | Form extraction and text processing |
| Encrypted PDF | Protected through encryption | Authorized decryption |

Your document-processing pipeline should detect document characteristics rather than applying OCR to every uploaded PDF.

## 30.25 Why does extracted PDF text sometimes appear in the wrong order?

Imagine a legal judgment containing two columns:

```text
Column 1                 Column 2

Paragraph A              Paragraph C
Paragraph B              Paragraph D
```

The intended reading order might be:

```text
A → B → C → D
```

But a basic extractor might produce:

```text
A → C → B → D
```

This happens because PDFs often describe where text should appear on a page rather than explicitly defining the logical reading order.

Other complications include tables, headers, footnotes, rotated text, superscripts and multiple text blocks.

Layout-aware extraction is important for preserving meaning.

---

# Part G: Python PDF Processing Libraries

## 30.26 Important PDF libraries

| Library | Primary purpose |
|---|---|
| PyMuPDF | Text extraction, rendering and PDF manipulation |
| pdfplumber | Detailed text and table extraction |
| pypdf | PDF splitting, merging and manipulation |
| ReportLab | Programmatic PDF creation |
| Tesseract | Image-based text recognition |
| OCRmyPDF | Adding searchable OCR layers |
| Docling | Document conversion and structured extraction |
| Unstructured | Document partitioning and extraction |
| AWS Textract | Managed OCR and structured document analysis |

### Which library should you choose?

| Requirement | Suitable starting point |
|---|---|
| Extract text from a digital judgment | PyMuPDF |
| Extract tables from a bank statement | pdfplumber |
| Merge or split PDF documents | pypdf |
| Generate a PDF MIS report | ReportLab |
| Extract scanned document text locally | Tesseract |
| Preserve searchable scanned PDFs | OCRmyPDF |
| Recover complex document structure | Layout-aware parser |
| Extract invoice forms and tables in AWS | Textract |

There is no universally best PDF extraction library. Benchmark extraction quality, processing time, licensing, memory usage and layout preservation using representative documents.

---

## 30.27 Extract PDF text using PyMuPDF

Installation:

```bash
pip install pymupdf
```

```python
import pymupdf


def extract_pdf_text(path):

    with pymupdf.open(path) as document:

        for page_number, page in enumerate(
            document,
            start=1
        ):

            yield {
                "page": page_number,
                "text": page.get_text(
                    "text",
                    sort=True
                )
            }
```

Usage:

```python
for page in extract_pdf_text("judgment.pdf"):

    print(page["page"])

    print(page["text"])
```

### Why use a generator?

Suppose the document contains 800 pages.

Instead of retaining all 800 pages in a single Python list, you can process, store or analyze pages incrementally.

`sort=True` can improve ordinary reading order, but it does not guarantee correct interpretation of every complex layout.

---

## 30.28 Extract text blocks and coordinates

```python
import pymupdf

with pymupdf.open("judgment.pdf") as document:

    page = document[0]

    blocks = page.get_text("blocks")

    for block in blocks:

        x0, y0, x1, y1 = block[:4]

        text = block[4]

        print({
            "bounding_box": [x0, y0, x1, y1],
            "content": text
        })
```

A bounding box describes the spatial position of an element.

```text
Page
┌──────────────────────────────┐
│ Header                       │
│                              │
│  ┌────────────────────────┐  │
│  │ Text Block 1           │  │
│  └────────────────────────┘  │
│                              │
│  ┌────────────────────────┐  │
│  │ Text Block 2           │  │
│  └────────────────────────┘  │
│                              │
│ Footer                       │
└──────────────────────────────┘
```

Coordinates can support citation highlighting, table reconstruction, reading-order detection and document viewers that navigate directly to supporting evidence.

This would be useful for improving citation precision in your Interact feature.

## 30.29 Extract document metadata

```python
with pymupdf.open("judgment.pdf") as document:

    print(document.metadata)

    print(document.page_count)
```

Possible metadata includes title, author, creator, creation date, modification date and page count.

Embedded metadata should not automatically be treated as authoritative. It may be missing, inaccurate or modified.

---

## 30.30 Extract tables using pdfplumber

Installation:

```bash
pip install pdfplumber
```

```python
import pdfplumber

with pdfplumber.open("bank_statement.pdf") as pdf:

    for page_number, page in enumerate(
        pdf.pages,
        start=1
    ):

        tables = page.extract_tables()

        for table in tables:

            print("Page:", page_number)

            for row in table:
                print(row)
```

Suppose a bank statement contains:

| Date | Description | Debit | Credit | Balance |
|---|---|---:|---:|---:|
| 01-11-2026 | Opening balance | — | — | 50,000 |
| 02-11-2026 | Salary | — | 40,000 | 90,000 |
| 03-11-2026 | Rent | 15,000 | — | 75,000 |

The parser attempts to reconstruct the table as rows and columns.

PDF tables are often visually positioned text rather than actual spreadsheet objects. Extraction can therefore require source-specific settings.

## 30.31 Common table extraction problems

| Problem | Example |
|---|---|
| Multiline cells | Transaction description spans three lines |
| Merged cells | One header covers several columns |
| Missing borders | Columns are separated only by whitespace |
| Repeated headers | Every page repeats the table header |
| Cross-page rows | A transaction begins on one page and ends on another |
| Incorrect column alignment | Debit appears in the credit column |
| OCR errors | `1000` extracted as `1OOO` |
| Negative-value formatting | Parentheses represent deductions |

For your 800-page bank statement analysis use case, preserving transaction order and verifying balances is especially important.

A useful deterministic check is:

\[
Closing\ Balance = Opening\ Balance + Credits - Debits
\]

This assumes the statement uses the corresponding debit and credit conventions.

---

## 30.32 PDF merging and splitting using pypdf

Installation:

```bash
pip install pypdf
```

### Merge multiple PDFs

```python
from pypdf import PdfWriter

writer = PdfWriter()

writer.append("part1.pdf")
writer.append("part2.pdf")

with open("combined.pdf", "wb") as file:
    writer.write(file)
```

### Extract selected pages

```python
from pypdf import PdfReader, PdfWriter

reader = PdfReader("judgment.pdf")

writer = PdfWriter()

for page_number in range(min(5, len(reader.pages))):

    writer.add_page(
        reader.pages[page_number]
    )

with open("first_five_pages.pdf", "wb") as file:
    writer.write(file)
```

This is useful for document previews, report assembly, selective document analysis and creating evidence bundles.

---

# Part H: Optical Character Recognition (OCR)

## 30.33 What is OCR?

OCR stands for **Optical Character Recognition**.

It converts text appearing in images into machine-readable characters.

```text
Scanned Judgment
       ↓
Page Image
       ↓
Image Preprocessing
       ↓
Text Detection
       ↓
Character / Word Recognition
       ↓
Extracted Text
```

### Layman's example

A court scans a printed judgment and saves it as a PDF.

You can visually read:

```text
The appeal is dismissed.
```

But the PDF may contain only a picture of those words.

OCR converts the picture into actual text that Python, search engines and LLMs can process.

## 30.34 OCR vs direct text extraction vs vision LLM

| Direct text extraction | OCR | Vision LLM |
|---|---|---|
| Reads existing text objects | Recognizes characters in images | Interprets visual and textual information |
| Usually computationally cheaper | Requires image processing | Requires model inference |
| Suitable for digital PDFs | Suitable for scanned pages | Suitable for semantic visual tasks |
| Does not inherently understand meaning | Primarily recognizes text | Can interpret structure and meaning |
| Preserves available encoded characters | Can introduce recognition errors | Can hallucinate or omit content |

A strong document-processing system chooses the appropriate method for each page.

---

## 30.35 How does an OCR system work?

Traditional and modern OCR systems differ internally, but a simplified architecture is:

```text
Input Image
     ↓
Preprocessing
     ↓
Text Region Detection
     ↓
Line / Word Segmentation
     ↓
Feature Extraction
     ↓
Text Recognition
     ↓
Language-Aware Postprocessing
     ↓
Text + Coordinates + Confidence
```

Important model concepts include CNN-based feature extraction, recurrent sequence recognition, CTC decoding, transformer-based recognition and layout analysis.

## 30.36 OCR image preprocessing

| Technique | Purpose |
|---|---|
| Grayscale conversion | Reduce unnecessary color information |
| Binarization | Separate foreground text from background |
| Deskewing | Correct tilted scans |
| Rotation correction | Fix page orientation |
| Denoising | Reduce visual noise |
| Contrast enhancement | Improve text visibility |
| Perspective correction | Correct distorted photographed pages |
| Cropping | Remove irrelevant page regions |
| Resolution adjustment | Improve recognition of small text |

Not every preprocessing operation improves every document. Excessive denoising or thresholding can remove punctuation, decimal points and thin characters.

## 30.37 What is DPI?

DPI stands for **Dots Per Inch**.

For PDF rendering and OCR, it is commonly used to describe image resolution.

Higher resolution can improve recognition of small characters, but also increases processing cost.

For an A4 page, approximately:

| Resolution | Image dimensions | Pixel count |
|---|---|---:|
| 150 DPI | 1240 × 1754 | 2.18 million |
| 300 DPI | 2480 × 3508 | 8.70 million |
| 600 DPI | 4961 × 7016 | 34.81 million |

Doubling the resolution in each dimension creates approximately four times as many pixels.

For a large scanned document, rendering every page at extremely high resolution can significantly increase memory consumption and processing time.

---

## 30.38 Tesseract OCR

Tesseract is an open-source OCR engine supporting multiple languages.

Python applications commonly integrate it through `pytesseract`.

On Ubuntu:

```bash
sudo apt install tesseract-ocr

pip install pytesseract pillow pymupdf
```

Example:

```python
from PIL import Image
import pytesseract

image = Image.open("scanned_page.png")

text = pytesseract.image_to_string(
    image,
    lang="eng"
)

print(text)
```

### Multilingual OCR

For English and Hindi, install the relevant language data and use:

```python
text = pytesseract.image_to_string(
    image,
    lang="eng+hin"
)
```

Selecting appropriate languages is important for Indian court documents.

## 30.39 Convert PDF pages into images for OCR

```python
import pymupdf
import pytesseract

from PIL import Image
from io import BytesIO


def extract_scanned_pdf(path):

    with pymupdf.open(path) as document:

        for page_number, page in enumerate(
            document,
            start=1
        ):

            pixmap = page.get_pixmap(dpi=300)

            with Image.open(
                BytesIO(pixmap.tobytes("png"))
            ) as image:

                text = pytesseract.image_to_string(
                    image,
                    lang="eng"
                )

            yield {
                "page": page_number,
                "text": text,
                "method": "ocr"
            }
```

Processing page by page limits the number of rendered page images retained simultaneously.

For high-throughput production processing, you can benchmark alternative image conversion methods and control OCR process concurrency.

---

## 30.40 OCR confidence scores

OCR systems may return confidence estimates for recognized words or regions.

```python
data = pytesseract.image_to_data(
    image,
    output_type=pytesseract.Output.DICT
)

for word, confidence in zip(
    data["text"],
    data["conf"]
):

    if word.strip():

        print(word, confidence)
```

Illustrative output:

| Recognized text | Confidence |
|---|---:|
| Supreme | 98 |
| Court | 97 |
| 2025 | 91 |
| 123/2020 | 62 |

A low-confidence value may warrant additional validation.

However, OCR confidence is not necessarily a calibrated probability that the recognized information is correct.

For legal case numbers, monetary amounts and statutory references, combine confidence estimates with field-specific validation.

---

# Part I: OCR Evaluation Metrics

## 30.41 Character Error Rate (CER)

CER measures character-level recognition errors.

\[
CER = \frac{S+D+I}{N}
\]

Where:

| Symbol | Meaning |
|---|---|
| S | Character substitutions |
| D | Character deletions |
| I | Character insertions |
| N | Number of characters in reference text |

Example:

```text
Reference: COURT
OCR:       C0URT
```

There is one substitution across five reference characters.

\[
CER = \frac{1}{5}=20\%
\]

## 30.42 Word Error Rate (WER)

WER measures recognition errors at word level.

\[
WER = \frac{S+D+I}{N}
\]

Example:

```text
Reference: The appeal is dismissed

OCR:       The appeal was dismissed
```

One substitution across four reference words:

\[
WER = \frac{1}{4}=25\%
\]

Both metrics use edit-distance concepts covered in Topic 24.

## 30.43 Why CER and WER are not enough

Consider:

```text
Original: The tenant shall not terminate.

OCR:      The tenant shall terminate.
```

Only one word is missing, but the legal meaning has changed significantly.

For a document intelligence application, additional evaluation should include:

| Metric | Purpose |
|---|---|
| Field exact-match accuracy | Verify case numbers, dates and amounts |
| Table cell accuracy | Verify structured tables |
| Reading-order accuracy | Verify document sequence |
| Entity extraction F1 | Evaluate names and other extracted entities |
| Citation accuracy | Verify source evidence |
| Processing latency | Evaluate extraction speed |
| Cost per page | Evaluate processing efficiency |

This is particularly relevant to your OCR benchmarks comparing scanned documents with text-based documents.

---

# Part J: Intelligent OCR Routing

## 30.44 Why should you not OCR every PDF?

Suppose your pipeline receives one million judgments.

| Document category | Documents |
|---|---:|
| Text-based PDFs | 800,000 |
| Scanned PDFs | 150,000 |
| Hybrid PDFs | 50,000 |

Applying OCR to every page would introduce unnecessary computation for documents that already contain usable text.

A more efficient approach is:

```text
Incoming PDF
     ↓
Inspect Individual Pages
     │
     ├── Usable Text Layer
     │          ↓
     │    Direct Extraction
     │
     ├── Image-Only Page
     │          ↓
     │         OCR
     │
     └── Complex / Unreliable Page
                ↓
          Layout-Aware Extraction
                ↓
          Combine Page Results
```

## 30.45 Automatically detect pages requiring OCR

A basic implementation:

```python
def requires_ocr(page):

    text = page.get_text("text").strip()

    alphanumeric_count = sum(
        char.isalnum()
        for char in text
    )

    return alphanumeric_count < 30
```

Use it during extraction:

```python
with pymupdf.open("document.pdf") as document:

    for page in document:

        if requires_ocr(page):

            print("OCR required")

        else:

            print("Direct extraction")
```

The threshold of 30 characters is illustrative.

### Limitations of character-count detection

A blank page may legitimately contain no text. A title page may contain very little text. Conversely, a scanned page may contain a long but corrupted OCR layer.

A production routing mechanism should consider multiple signals.

| Signal | Purpose |
|---|---|
| Extracted character count | Identify missing text |
| Image coverage | Identify image-heavy pages |
| Printable character ratio | Detect corrupted text |
| Language plausibility | Identify unreadable extraction |
| Replacement character frequency | Detect encoding problems |
| Text block distribution | Identify unusual layouts |
| Required field availability | Detect extraction failures |

## 30.46 OCR optimization example

Assume:

| Parameter | Value |
|---|---:|
| Total documents | 10 lakh |
| Average pages per document | 10 |
| Total pages | 1 crore |
| Pages requiring OCR | 20% |
| Illustrative OCR cost per page | ₹0.10 |

OCR for every page:

\[
1,00,00,000 \times ₹0.10 = ₹10,00,000
\]

Selective OCR:

\[
20,00,000 \times ₹0.10 = ₹2,00,000
\]

Potential savings:

\[
₹10,00,000-₹2,00,000=₹8,00,000
\]

That represents an illustrative **80% reduction in OCR expenditure**.

These are hypothetical costs, not actual OCR provider pricing.

---

# Part K: Cloud-Based Document Processing

## 30.47 What is AWS Textract?

AWS Textract is a managed document analysis service that can extract text and selected document structures from supported documents.

It is useful for business documents such as invoices, forms, receipts, scanned records and tables.

Conceptual architecture:

```text
Document Uploaded to S3
          ↓
AWS Textract
          ↓
Text / Tables / Form Fields
          ↓
Python Postprocessing
          ↓
Structured JSON
          ↓
Validation and Database
```

### OCR services vs document analysis services

| Basic OCR | Intelligent document analysis |
|---|---|
| Extracts recognized text | Extracts text and structured information |
| Primarily character and word recognition | Includes relationships and layout |
| Example: Recognize invoice text | Example: Identify invoice number and amount |
| Requires more postprocessing | Can provide structured extraction capabilities |

## 30.48 Synchronous vs asynchronous document processing

| Synchronous | Asynchronous |
|---|---|
| Caller waits for result | Caller receives job identifier |
| Suitable for supported smaller workloads | Suitable for longer-running document jobs |
| Immediate response structure | Results retrieved after completion |
| Simpler integration | Requires persistent job-state management |

An asynchronous architecture can resemble:

```text
Upload PDF to S3
        ↓
Submit Document Analysis Job
        ↓
Receive Job ID
        ↓
Persist Job State
        ↓
Receive Completion Notification
or Perform Status Polling
        ↓
Retrieve Results
        ↓
Normalize and Validate
```

This is architecturally similar to the Claude batch-processing lifecycle used in your Interact application.

## 30.49 Local OCR vs cloud OCR

| Local OCR | Cloud OCR |
|---|---|
| Runs on your infrastructure | Runs through an external service |
| Can support offline processing | Requires service connectivity |
| Infrastructure and maintenance costs | Usage-based and related service costs |
| Greater control over document handling | Managed execution infrastructure |
| Requires local scaling strategy | Managed capacity subject to service limits |
| Example: Tesseract | Example: AWS Textract |

For OfflineLM, local OCR would be particularly important because documents should remain usable without an internet connection.

For large-scale judicial ingestion, compare both approaches using a representative benchmark rather than assuming cloud or local OCR is always cheaper or more accurate.

---

# Part L: Layout-Aware Document Parsing

## 30.50 What is layout analysis?

Layout analysis identifies the structural and spatial organization of document content.

Instead of returning only plain text, a layout-aware parser attempts to identify:

```text
Document
│
├── Title
├── Section Heading
├── Paragraph
├── Table
├── Image
├── Caption
├── Footnote
├── Header
└── Footer
```

### Why is this important for LLMs?

Consider an agreement:

```text
5. Termination

5.1 Termination for Convenience

The lessor may terminate the agreement
after providing 30 days' notice.

5.2 Termination for Breach

Either party may terminate the agreement
following a material breach.
```

If extraction removes the headings and mixes the paragraphs, the LLM may associate the wrong conditions with a termination clause.

Preserving document structure improves the context available for retrieval and extraction.

## 30.51 What is Document AI?

Document AI refers to technologies that extract, understand, classify and interpret information from documents.

Common architectural approaches include:

| Approach | Description |
|---|---|
| OCR-based | Recognize text and apply extraction logic |
| Layout-aware models | Combine text and spatial information |
| OCR-free models | Generate structured representations directly from images |
| Vision-language models | Interpret document images and text |
| Hybrid pipelines | Combine parsers, OCR, rules and LLMs |

Examples of document-model families include LayoutLM, Donut and vision-language models.

These approaches have different accuracy, resource and deployment characteristics.

## 30.52 Document representations

A document can be represented at different levels.

| Representation | Suitable use |
|---|---|
| Plain text | Narrative analysis |
| Markdown | Preserve headings and simple tables |
| HTML | Preserve hierarchical document structure |
| JSON | Structured document elements |
| Bounding boxes | Evidence highlighting |
| Embeddings | Semantic retrieval |
| Knowledge graph | Relationships between extracted entities |

For legal RAG, Markdown or structured JSON may preserve more useful information than an unstructured text dump.

An illustrative structured document element:

```json
{
  "document_id": "DOC101",
  "page_number": 5,
  "element_type": "paragraph",
  "section": "Termination",
  "text": "Either party may terminate...",
  "bounding_box": [72, 150, 500, 210],
  "extraction_method": "direct_text"
}
```

Such a representation can support semantic search and precise citations.

---

# Part M: DOCX and Word Document Processing

## 30.53 What is a DOCX file?

DOCX is a modern Word document format based on a ZIP package containing XML and associated resources.

```text
contract.docx
│
├── word/document.xml
├── word/styles.xml
├── word/media/
├── word/numbering.xml
├── word/comments.xml (when present)
└── Relationships
```

Unlike a PDF, a Word document generally retains a more explicit editable structure.

This is important for your Contract Lifecycle Management system, where documents undergo review, redlining, editing and approval.

## 30.54 Extract Word paragraphs

Installation:

```bash
pip install python-docx
```

```python
from docx import Document

document = Document("contract.docx")

for paragraph in document.paragraphs:

    if paragraph.text.strip():

        print({
            "style": paragraph.style.name,
            "text": paragraph.text
        })
```

Possible output:

```python
{
    "style": "Heading 1",
    "text": "Termination"
}
```

```python
{
    "style": "Normal",
    "text": "Either party may terminate..."
}
```

The paragraph style can help identify sections and headings.

## 30.55 Extract Word tables

```python
from docx import Document

document = Document("contract.docx")

for table in document.tables:

    for row in table.rows:

        values = [
            cell.text
            for cell in row.cells
        ]

        print(values)
```

### Important limitation

Simple paragraph and table iteration does not necessarily preserve the interleaved order of every document element.

Advanced document processing may also need to handle headers, footers, tracked changes, comments, text boxes, nested tables and revision metadata.

This is particularly important for contracts containing counterparty redlines. Extracting only visible ordinary paragraphs may omit legally relevant changes.

---

# Part N: Document Classification and Extraction

## 30.56 What is document classification?

Document classification identifies the type of document being processed.

```text
Uploaded Document
       ↓
Document Classifier
       │
       ├── Invoice
       ├── Bank Statement
       ├── Rental Agreement
       ├── Court Judgment
       ├── Purchase Order
       └── Unknown Document
```

Different document types require different extraction schemas.

## 30.57 Rule-based vs ML vs LLM classification

| Rule-based | Traditional ML | LLM |
|---|---|---|
| Keywords and patterns | Learned classification features | Semantic interpretation |
| Fast and inexpensive | Requires representative training data | Can work with zero-shot or few-shot instructions |
| Predictable behaviour | Requires training and evaluation | Flexible but may misclassify |
| Suitable for fixed formats | Suitable for repeated document categories | Suitable for varied document types |

Basic rule-based example:

```python
def classify_document(text):

    text = text.casefold()

    if "invoice number" in text:
        return "invoice"

    if "opening balance" in text:
        return "bank_statement"

    if "lessor" in text and "lessee" in text:
        return "rental_agreement"

    return "unknown"
```

This demonstrates the concept, not a production-quality classifier.

A reliable classifier should allow an unknown category and route ambiguous documents for additional processing.

## 30.58 What is Intelligent Document Processing?

Intelligent Document Processing, commonly called **IDP**, combines multiple technologies to convert business documents into validated, usable information.

```text
Document Ingestion
        ↓
File Validation
        ↓
Document Classification
        ↓
Text Extraction / OCR
        ↓
Layout Analysis
        ↓
Entity and Field Extraction
        ↓
Schema Validation
        ↓
Business Rule Validation
        ↓
Human Review Where Required
        ↓
Structured Data Storage
        ↓
Analytics / Automation
```

### OCR vs IDP

| OCR | IDP |
|---|---|
| Extracts text from images | Extracts usable business information |
| Recognizes characters | Classifies and interprets documents |
| Outputs recognized text | Outputs validated structured records |
| One processing component | Complete document automation workflow |

### Practical invoice example

OCR returns:

```text
Invoice No: INV101
Total Amount: Rs. 50,000
Due Date: 31/12/2026
```

IDP produces:

```json
{
  "document_type": "invoice",
  "invoice_number": "INV101",
  "total_amount": 50000,
  "currency": "INR",
  "due_date": "2026-12-31",
  "validation_status": "passed"
}
```

An IDP system could then route the invoice to the appropriate department or approval workflow.

---

# Part O: Structured LLM Document Extraction

## 30.59 Define a schema for each document type

Different document categories have different required information.

| Rental agreement | Bank statement | Judicial judgment |
|---|---|---|
| Lessor | Account holder | Court |
| Lessee | Statement period | Case number |
| Premises address | Opening balance | Petitioner |
| Lease start date | Closing balance | Respondent |
| Lease end date | Transactions | Judges |
| Rent amount | Total credits | Judgment date |
| Lock-in period | Total debits | Decision |
| Termination conditions | Transaction references | Legal provisions |

A document classification stage can select the appropriate extraction schema.

### Pydantic invoice schema

```python
from datetime import date
from decimal import Decimal

from pydantic import BaseModel, Field


class InvoiceExtraction(BaseModel):

    invoice_number: str | None

    vendor_name: str | None

    invoice_date: date | None

    due_date: date | None

    subtotal: Decimal | None

    tax: Decimal | None

    total_amount: Decimal | None

    currency: str | None

    source_pages: list[int] = Field(
        default_factory=list
    )
```

This provides a predictable structure for LLM outputs.

Unknown information should remain null rather than being fabricated.

## 30.60 Evidence-backed extraction

Instead of requesting:

```json
{
  "rent": 50000
}
```

Request a value with supporting evidence:

```json
{
  "rent": {
    "value": 50000,
    "currency": "INR",
    "page": 7,
    "evidence": "Monthly rent shall be Rs. 50,000."
  }
}
```

This makes extracted information easier to verify.

For your Interact application, this approach aligns with document citations containing titles, source text and document references.

### Important distinction

An LLM-generated quotation is not automatically a verified citation.

The application should confirm that the evidence actually corresponds to the source document.

## 30.61 Business-rule validation

Suppose the LLM extracts:

```json
{
  "subtotal": 100000,
  "tax": 18000,
  "total_amount": 120000
}
```

The expected total under the simple invoice rules is:

\[
100000 + 18000 = 118000
\]

The extracted total does not match.

Python validation:

```python
from decimal import Decimal


def validate_invoice(invoice):

    if any(
        value is None
        for value in [
            invoice.subtotal,
            invoice.tax,
            invoice.total_amount
        ]
    ):
        return "requires_review"

    expected = (
        invoice.subtotal
        + invoice.tax
    )

    if abs(
        expected - invoice.total_amount
    ) > Decimal("0.01"):

        return "requires_review"

    return "passed"
```

Actual invoice rules may additionally account for discounts, shipping, adjustments and rounding.

The principle is that an LLM's structured output should undergo deterministic validation wherever possible.

---

# Part P: Chunking Large Documents

We covered chunking in the RAG topic. Here, we focus on its role within document processing.

## 30.62 Why is chunking necessary?

Suppose a judgment contains one million words.

You cannot assume that the entire document will fit within the selected model's context window.

Even when it fits, processing it in one request may be expensive or unsuitable for the extraction task.

```text
Large Document
      ↓
Extract Structured Content
      ↓
Divide into Appropriate Chunks
      ↓
Process Each Chunk
      ↓
Aggregate Results
      ↓
Validate Final Output
```

## 30.63 Important chunking strategies

| Strategy | Working | Suitable use |
|---|---|---|
| Character-based | Split by character count | Simple text processing |
| Token-based | Split according to model tokens | Control model input size |
| Sentence-based | Preserve sentences | Narrative text |
| Paragraph-based | Preserve paragraphs | General documents |
| Recursive | Split using multiple boundaries | Varied textual structures |
| Semantic | Split according to meaning | Semantic retrieval |
| Section-based | Preserve headings and sections | Contracts and judgments |
| Page-based | Preserve page boundaries | Source citations |
| Table-aware | Keep related rows and headers together | Financial statements |

## 30.64 Chunk overlap

Suppose a clause spans two chunks.

```text
Chunk 1:
The tenant may terminate the agreement
provided that...

Chunk 2:
...a written notice of 90 days is given.
```

Without overlap or structural awareness, an extraction system may miss the relationship.

Overlap duplicates selected boundary content:

```text
Chunk 1: Tokens 1–1000

Chunk 2: Tokens 901–1900

Chunk 3: Tokens 1801–2800
```

With:

```text
Chunk size: 1,000 tokens
Overlap:      100 tokens
Stride:       900 tokens
```

### Advantages and disadvantages

| Advantages | Disadvantages |
|---|---|
| Preserves boundary context | Increases processed tokens |
| Reduces information loss | Can produce duplicate extracted facts |
| Improves continuity | May increase embedding storage |
| Helps retrieval near boundaries | Requires result consolidation |

For financial tables, overlap can duplicate transactions. Stable row or transaction identities are needed when combining extracted results.

## 30.65 Chunk count calculation

For a document containing \(N\) tokens, chunk size \(C\), and overlap \(O\):

\[
Chunks = 1+
\left\lceil
\frac{\max(0,N-C)}{C-O}
\right\rceil
\]

Assuming the document is nonempty and \(0 \leq O<C\).

For 100,000 tokens, 1,000-token chunks and 100-token overlap:

\[
Chunks=1+\left\lceil\frac{99000}{900}\right\rceil
\]

\[
Chunks=111
\]

The approximate combined chunk-token count is:

\[
100000 + (110 \times 100)
=111000
\]

This represents an 11% increase in processed document tokens due to overlap, excluding repeated prompts and other context.

## 30.66 Map-reduce document analysis

Suppose a user asks:

> Summarize this 800-page judgment.

A map-reduce workflow can process the document incrementally.

```text
800-Page Document
         ↓
Split into 40 Chunks
         ↓
MAP
Analyze Each Chunk
         ↓
40 Intermediate Summaries
         ↓
REDUCE
Combine Summaries
         ↓
Final Document Summary
```

For extremely large documents, hierarchical reduction may be necessary.

```text
100 Chunk Summaries
         ↓
10 Section Summaries
         ↓
1 Final Summary
```

### Important limitation

Every summarization stage can discard information.

For exhaustive legal questions, you may need structured extraction from all relevant sections rather than relying exclusively on hierarchical summaries.

This is directly related to your narrative Interact chunking and batch-processing architecture.

---

## 30.67 RAG retrieval vs exhaustive document processing

| RAG retrieval | Exhaustive processing |
|---|---|
| Retrieves selected relevant chunks | Processes the complete required document scope |
| Lower inference cost | Higher processing requirements |
| Suitable for focused questions | Suitable for comprehensive extraction |
| May miss relevant information | Better potential coverage |
| Example: Find termination clause | Example: Extract every contractual obligation |

For a bank statement containing 800 pages, a question such as "What is the total credit amount?" should normally be answered through exhaustive structured transaction extraction and deterministic summation.

Retrieving the five most similar text chunks cannot guarantee the correct total.

---

# Part Q: AWS S3 and Large File Processing

## 30.68 What is object storage?

Object storage stores information as objects identified by keys, together with metadata.

```text
S3 Bucket
│
├── raw/judgments/DOC101.pdf
├── extracted/DOC101.jsonl
├── canonical/DOC101.pdf
└── analysis/DOC101.json
```

Unlike a traditional relational database, S3 is suitable for storing large binary documents and other file-like objects.

## 30.69 Stream a file from S3

Using the AWS SDK for Python:

```python
import boto3

s3 = boto3.client("s3")

response = s3.get_object(
    Bucket="example-bucket",
    Key="documents/DOC101.pdf"
)

body = response["Body"]

try:

    with open("DOC101.pdf", "wb") as file:

        for chunk in body.iter_chunks(
            chunk_size=1024 * 1024
        ):

            if chunk:
                file.write(chunk)

finally:

    body.close()
```

This downloads the object incrementally.

### Important architecture distinction

Streaming a download does not necessarily mean the PDF parser can process that PDF directly as a sequential stream.

PDF parsers often require random access to file structures. A temporary local file can provide that access without retaining the complete PDF in Python memory.

## 30.70 Presigned URLs

A presigned URL provides time-limited access to a specific S3 operation using authorized signing credentials.

```python
url = s3.generate_presigned_url(

    "get_object",

    Params={
        "Bucket": "example-bucket",
        "Key": "documents/DOC101.pdf"
    },

    ExpiresIn=300
)
```

This example requests a URL valid for up to five minutes, subject to the underlying credential validity and applicable policies.

Presigned URLs are useful for controlled document downloads and citation-linked sources.

They should be treated as sensitive bearer-style access links.

In your legal platform, the application should verify that a user is authorized to access a document before issuing its presigned URL.

## 30.71 Multipart uploads

Large object uploads can be divided into multiple parts.

```text
Large PDF
    ↓
Part 1
Part 2
Part 3
Part 4
    ↓
Upload Parts
    ↓
Complete Multipart Upload
    ↓
Final S3 Object
```

Advantages include retrying individual failed parts and supporting controlled parallel uploads.

Incomplete multipart uploads should be cleaned up through appropriate application or bucket lifecycle policies.

---

# Part R: Document Deduplication and Caching

## 30.72 File hashing

To avoid repeatedly processing identical documents:

```python
import hashlib


def hash_file(path):

    digest = hashlib.sha256()

    with open(path, "rb") as file:

        while chunk := file.read(1024 * 1024):

            digest.update(chunk)

    return digest.hexdigest()
```

If two files contain identical bytes, they produce the same SHA-256 digest.

However, the same judgment in two independently generated PDF files may have different binary hashes.

## 30.73 Different levels of document deduplication

| Method | Detects |
|---|---|
| Binary SHA-256 | Identical file contents |
| Normalized text hash | Identical normalized text |
| Metadata matching | Potential logical document duplicates |
| MinHash | Approximate text-set similarity |
| SimHash | Near-duplicate text candidates |
| Embedding similarity | Semantically similar content |
| Canonical document ID | Previously verified logical identity |

For your judicial pipeline, preprocessing deduplication before Nemotron analysis can substantially reduce redundant inference work.

Semantic similarity alone should not automatically establish that two legal documents are identical.

## 30.74 Cache extracted documents

Suppose a user asks ten questions about the same rental agreement.

An inefficient system:

```text
Question 1 → Extract PDF → LLM

Question 2 → Extract PDF → LLM

Question 3 → Extract PDF → LLM
```

A better architecture:

```text
Upload PDF
     ↓
Extract and Validate Once
     ↓
Persist Extracted Representation
     ↓
Reuse for Authorized Questions
```

### Processing cache identity

```python
import hashlib
import json


def extraction_cache_key(
    content_hash,
    parser_version,
    ocr_config,
    schema_version
):

    payload = {
        "content_hash": content_hash,
        "parser_version": parser_version,
        "ocr_config": ocr_config,
        "schema_version": schema_version
    }

    return hashlib.sha256(
        json.dumps(
            payload,
            sort_keys=True
        ).encode()
    ).hexdigest()
```

When extraction configuration changes, the cache identity changes.

Cached content must still respect tenant isolation, document access rights and retention policies.

---

# Part S: PDF Report Generation

## 30.75 Generate a PDF using ReportLab

Installation:

```bash
pip install reportlab
```

```python
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

styles = getSampleStyleSheet()

document = SimpleDocTemplate(
    "business_report.pdf"
)

elements = [

    Paragraph(
        "Monthly Business Performance",
        styles["Title"]
    ),

    Spacer(1, 20),

    Table([
        ["Metric", "Value"],
        ["Revenue", "INR 35,00,000"],
        ["Expenses", "INR 31,00,000"],
        ["Profit", "INR 4,00,000"],
        ["Profit Margin", "11.43%"]
    ]),

    Spacer(1, 20),

    Paragraph(
        "Revenue declined by 30% compared "
        "with the previous month.",
        styles["BodyText"]
    )
]

document.build(elements)
```

This demonstrates basic programmatic report generation.

## 30.76 HTML-to-PDF vs programmatic PDF generation

| HTML-to-PDF | Programmatic PDF |
|---|---|
| Uses HTML and CSS templates | Uses document-generation APIs |
| Convenient for branded reports | Precise programmatic layout control |
| Familiar to frontend developers | Suitable for structured pages |
| Example: WeasyPrint | Example: ReportLab |

For your AI-powered reporting project, a suitable architecture could be:

```text
SQL / Pandas
     ↓
Verified Business KPIs
     ↓
LLM Executive Summary
     ↓
Jinja2 HTML Template
     ↓
PDF Generation
     ↓
Automated Delivery
```

---

# Part T: Practical Project — Intelligent Document Processing System

This is an excellent practical project for demonstrating Python, GenAI, document automation and data engineering together.

## 30.77 Problem statement

Build an application that accepts PDFs, Word documents, scanned images, CSV files and Excel workbooks.

The application should classify documents, extract information, validate the extracted data, preserve source evidence and support natural-language analysis.

### Proposed technology stack

| Component | Technology |
|---|---|
| Frontend | Next.js or Streamlit |
| Backend | FastAPI |
| PDF extraction | PyMuPDF |
| Table extraction | pdfplumber |
| Word extraction | python-docx |
| Excel processing | Pandas / OpenPyXL |
| Local OCR | Tesseract |
| Cloud OCR | AWS Textract |
| Semantic extraction | LLM |
| Structured validation | Pydantic |
| Document storage | S3 |
| Metadata storage | PostgreSQL |
| Vector retrieval | pgvector or FAISS |
| Job queue | Redis or SQS |
| Progress streaming | SSE |

## 30.78 Complete architecture

```text
                  USER UPLOAD
                       ↓
                  FastAPI API
                       ↓
            Authentication and Permissions
                       ↓
               File Validation
                       ↓
             Generate Document UUID
                       ↓
                 Content Hash
                       │
             ┌─────────┴─────────┐
             ↓                   ↓
      Existing Extraction     New Document
             ↓                   ↓
       Authorized Reuse       Raw Storage
                                 ↓
                          Processing Queue
                                 ↓
                      File Format Detection
                                 │
        ┌──────────┬─────────────┼───────────┐
        ↓          ↓             ↓           ↓
       PDF        DOCX         CSV/XLSX     Image
        ↓          ↓             ↓           ↓
    PyMuPDF    python-docx     Pandas       OCR
        │          │             │           │
        └──────────┴─────────────┴───────────┘
                                 ↓
                       Document Representation
                                 ↓
                       Document Classification
                                 ↓
                         Schema Selection
                                 ↓
                          LLM Extraction
                                 ↓
                          JSON Validation
                                 ↓
                        Business Validation
                                 ↓
                        Evidence Verification
                                 │
                     ┌───────────┴───────────┐
                     ↓                       ↓
                 Validated              Requires Review
                     ↓
                 PostgreSQL
                     ↓
           Search / Analytics / AI Reports
```

## 30.79 Step 1: Define a common document representation

```python
from pydantic import BaseModel


class DocumentPage(BaseModel):

    page_number: int | None

    text: str

    extraction_method: str


class ExtractedDocument(BaseModel):

    document_id: str

    filename: str

    file_type: str

    pages: list[DocumentPage]
```

This makes it easier for downstream services to consume outputs from different parsers.

For large documents, persist page elements incrementally instead of constructing one enormous `pages` list.

## 30.80 Step 2: Create a reusable PDF extraction service

```python
import pymupdf
import pytesseract

from PIL import Image
from io import BytesIO


class PDFExtractor:

    def extract(self, path):

        with pymupdf.open(path) as document:

            for number, page in enumerate(
                document,
                start=1
            ):

                text = page.get_text(
                    "text",
                    sort=True
                )

                method = "direct_text"

                if len(text.strip()) < 30:

                    pixmap = page.get_pixmap(
                        dpi=300
                    )

                    with Image.open(
                        BytesIO(
                            pixmap.tobytes("png")
                        )
                    ) as image:

                        text = (
                            pytesseract.image_to_string(
                                image
                            )
                        )

                    method = "ocr"

                yield DocumentPage(

                    page_number=number,

                    text=text,

                    extraction_method=method
                )
```

This combines direct extraction, selective OCR, generators and structured validation.

Its OCR-routing threshold is intentionally simple and should be replaced with a benchmarked quality assessment for production.

## 30.81 Step 3: Use the Strategy design pattern

Different file formats can implement a common extraction interface.

```python
from typing import Protocol, Iterator


class DocumentExtractor(Protocol):

    def extract(
        self,
        path: str
    ) -> Iterator[DocumentPage]:

        ...
```

Possible implementations:

```text
DocumentExtractor
│
├── PDFExtractor
├── WordExtractor
├── CSVExtractor
├── ExcelExtractor
└── ImageExtractor
```

The application can select the appropriate extractor without embedding all file-format processing logic inside the API endpoint.

This combines Topic 19's design patterns with Topic 20's generators.

## 30.82 Step 4: Persist extracted pages incrementally

```python
def process_document(
    document_id,
    extractor,
    path,
    repository
):

    for page in extractor.extract(path):

        repository.save_page(
            document_id=document_id,
            page_number=page.page_number,
            text=page.text,
            method=page.extraction_method
        )
```

This is preferable to always collecting an entire large document into memory.

The repository represents an actual persistence implementation, which would need transactions, retry handling and idempotent writes.

## 30.83 Step 5: Monitor document processing

A processing event could contain:

```json
{
  "document_id": "DOC101",
  "status": "processing",
  "stage": "ocr",
  "completed_pages": 80,
  "total_pages": 200,
  "progress": 40
}
```

A frontend can receive progress through SSE.

```text
Document Worker
       ↓
Persist Processing Progress
       ↓
Redis Stream
       ↓
SSE Endpoint
       ↓
Frontend Progress Bar
```

This is a natural extension of your existing streaming and batch-status mechanisms.

---

# Part U: Advanced Document Processing Concepts

## 30.84 How would you analyze an 800-page bank statement?

This is a very useful scenario-based interview question.

A reliable approach would be:

```text
Bank Statement PDF
        ↓
Identify Digital vs Scanned Pages
        ↓
Extract Transaction Tables
        ↓
Merge Cross-Page Transactions
        ↓
Remove Repeated Headers
        ↓
Normalize Dates and Amounts
        ↓
Validate Transaction Structure
        ↓
Reconcile Running Balances
        ↓
Persist Structured Transactions
        ↓
SQL / Pandas Aggregation
        ↓
LLM Financial Insights
```

You should calculate total credits, total debits, opening balance, closing balance, transaction frequencies, recurring payments and monthly expenditure deterministically.

The LLM can then identify meaningful patterns and explain results.

**Do not ask the LLM to manually add thousands of transaction amounts from raw PDF text.**

## 30.85 How would you process one million judicial documents?

For your judicial datahouse, a suitable proposed architecture is:

```text
Raw PDF / HTML / Metadata
           ↓
Assign Stable Source UUID
           ↓
Normalize Metadata
           ↓
Verify Duplicate Candidates
           ↓
Select Canonical Document
           ↓
Persist Clean S3 Document
           ↓
Classify Pages
           ↓
Selective OCR
           ↓
Structured Text Representation
           ↓
Nemotron Extraction
           ↓
JSON Repair Where Required
           ↓
Schema and Evidence Validation
           ↓
PostgreSQL / OpenSearch
```

Each document should have persistent processing state, source provenance and extraction version information.

This follows your existing architectural decision to deduplicate before expensive AI processing.

## 30.86 How would you process confidential documents completely offline?

For OfflineLM, you could design:

```text
Local File Upload
       ↓
Local File Parser
       ↓
Local OCR
       ↓
Local Chunking
       ↓
Local Embedding Model
       ↓
Local Vector Index
       ↓
Locally Running LLM
       ↓
Answer with Document Citations
```

| Component | Possible implementation |
|---|---|
| PDF parsing | PyMuPDF |
| OCR | Tesseract |
| Word parsing | python-docx |
| Excel processing | Pandas / OpenPyXL |
| Embeddings | Local sentence-transformer model |
| Vector search | FAISS |
| Metadata | SQLite |
| LLM runtime | llama.cpp |
| Model format | GGUF |
| Desktop interface | Tauri |

An application claiming offline operation should also ensure that document parsing, telemetry, embeddings and other relevant services do not silently send document content to external systems.

---

# Part V: Document Processing Security

## 30.87 Important security risks

Document ingestion systems process untrusted files and text.

| Risk | Protection |
|---|---|
| Fake file extension | Inspect signatures and actual file structure |
| Malicious PDF | Isolate document parsing |
| ZIP bomb | Enforce decompression and resource limits |
| Path traversal | Generate controlled storage paths |
| Malicious XML | Use hardened parsers |
| Prompt injection | Treat document content as untrusted data |
| Confidential data leakage | Enforce access policies |
| Spreadsheet formula injection | Write untrusted values explicitly as text |
| Untrusted macros | Do not execute macros |
| Excessive processing | Limit pages, execution time and resources |
| Unauthorized citations | Validate document permissions |
| Untrusted Pickle data | Avoid unsafe deserialization |

## 30.88 MIME type vs file extension vs magic bytes

Suppose a user uploads:

```text
agreement.pdf
```

The file name alone does not establish that it is actually a PDF.

| Detection mechanism | Example |
|---|---|
| Extension | `.pdf` |
| Declared MIME type | `application/pdf` |
| File signature | `%PDF-` |
| Structural parsing | Confirm recognizable PDF structure |

No single detection method guarantees that a file is safe.

File validation should combine these signals with resource limits and appropriate parser isolation.

---

# Part W: Production Performance Optimization

## 30.89 CPU-bound vs I/O-bound document operations

| Operation | Typical workload |
|---|---|
| Download PDF from S3 | I/O-bound |
| Upload extracted JSON | I/O-bound |
| PostgreSQL query | I/O-bound from application perspective |
| External LLM API call | I/O-bound from application perspective |
| OCR | Often CPU/GPU-intensive |
| PDF image rendering | Often CPU-intensive |
| Local embedding inference | CPU/GPU-intensive |
| Local LLM inference | CPU/GPU-intensive |
| Large-scale compression | Often CPU-intensive |

### Suitable execution mechanisms

| Workload | Starting point |
|---|---|
| Concurrent network requests | asyncio |
| Blocking I/O libraries | Thread pool |
| Independent CPU-intensive operations | Process pool or dedicated workers |
| GPU inference | Bounded GPU workers and batching |
| Long-running processing | Durable background jobs |

Do not run heavy OCR directly inside an asynchronous FastAPI endpoint's event-loop thread.

## 30.90 Pipeline bottleneck calculation

Suppose your processing infrastructure supports:

| Stage | Capacity |
|---|---:|
| Download | 100 pages/sec |
| Direct PDF extraction | 200 pages/sec |
| OCR | 10 pages/sec |
| LLM extraction | 30 pages/sec |
| Persistence | 150 pages/sec |

If every page requires OCR, OCR limits throughput to approximately ten pages per second.

However, suppose only 20% of pages require OCR.

Then the OCR capacity corresponds to an overall input rate of:

\[
10/0.20=50\text{ pages/sec}
\]

Under these simplified assumptions, LLM extraction at 30 pages/sec becomes the next bottleneck.

Selective OCR therefore changes both the processing cost and the pipeline's scalability characteristics.

## 30.91 Important document processing metrics

| Metric | Meaning |
|---|---|
| Documents processed per hour | Throughput |
| Pages processed per second | Page-level performance |
| OCR routing rate | Proportion requiring OCR |
| OCR CER | Character recognition error |
| OCR WER | Word recognition error |
| Field extraction accuracy | Structured output correctness |
| Table extraction accuracy | Row and cell correctness |
| JSON parsing failure rate | Malformed LLM outputs |
| Schema validation failure rate | Invalid structured output |
| Evidence verification rate | Grounded extracted information |
| Duplicate detection rate | Redundant documents identified |
| Cost per page | Processing expenditure |
| Cost per successful document | End-to-end processing efficiency |
| P95 processing latency | Slow-document performance |
| Peak memory usage | Resource efficiency |

These could form the foundation of a document intelligence monitoring dashboard.

---

# Part X: Practical Coding Interview Questions

## Question 1: Count the pages in a PDF

```python
import pymupdf

with pymupdf.open("document.pdf") as document:
    print(document.page_count)
```

## Question 2: Extract text from a specific PDF page

```python
with pymupdf.open("document.pdf") as document:

    page = document[4]

    print(page.get_text())
```

PDF page indexing here is zero-based, so index 4 represents the fifth page.

## Question 3: Extract all PDF files from a directory

```python
from pathlib import Path

pdf_files = Path("documents").rglob("*.pdf")

for path in pdf_files:
    print(path)
```

`rglob()` recursively searches subdirectories.

## Question 4: Detect exact duplicate documents

```python
seen = {}

for path in Path("documents").rglob("*.pdf"):

    digest = hash_file(path)

    if digest in seen:

        print({
            "duplicate": str(path),
            "original": str(seen[digest])
        })

    else:

        seen[digest] = path
```

For millions of files, persist hash identities in a database rather than relying exclusively on an in-memory dictionary.

## Question 5: Convert JSONL to CSV incrementally

```python
import csv
import json

fields = [
    "document_id",
    "court",
    "case_number"
]

with open(
    "input.jsonl",
    encoding="utf-8"
) as source:

    with open(
        "output.csv",
        "w",
        encoding="utf-8",
        newline=""
    ) as destination:

        writer = csv.DictWriter(
            destination,
            fieldnames=fields
        )

        writer.writeheader()

        for line in source:

            if not line.strip():
                continue

            record = json.loads(line)

            writer.writerow({
                field: record.get(field)
                for field in fields
            })
```

## Question 6: Extract monetary amounts using regex

```python
import re

text = """
Monthly rent is Rs. 50,000.
Security deposit is INR 2,00,000.
"""

amounts = re.findall(
    r"(?:Rs\.?|INR|₹)\s*([\d,]+(?:\.\d+)?)",
    text
)

print(amounts)
```

Output:

```python
['50,000', '2,00,000']
```

Regex identifies candidate values. It does not establish whether a particular amount represents rent, deposit, tax or another financial concept.

## Question 7: Flatten nested JSON

```python
def flatten_json(data, prefix=""):

    result = {}

    for key, value in data.items():

        full_key = (
            f"{prefix}.{key}"
            if prefix else key
        )

        if isinstance(value, dict):

            result.update(
                flatten_json(
                    value,
                    full_key
                )
            )

        else:

            result[full_key] = value

    return result
```

Input:

```python
{
    "court": {
        "name": "Supreme Court",
        "id": "SC001"
    }
}
```

Output:

```python
{
    "court.name": "Supreme Court",
    "court.id": "SC001"
}
```

This implementation flattens nested dictionaries while retaining lists as values.

---

# Part Y: Important Interview Questions and Answers

| Interview question | Interview-ready answer |
|---|---|
| **1. What is file handling?** | Reading, writing and managing files programmatically. |
| **2. Text vs binary files?** | Text mode decodes bytes into characters; binary mode returns raw bytes. |
| **3. What is UTF-8?** | A variable-length Unicode character encoding. |
| **4. Unicode vs UTF-8?** | Unicode defines characters; UTF-8 defines their byte representation. |
| **5. Why use the with statement?** | To manage resources and ensure appropriate cleanup. |
| **6. What is CSV?** | A delimited plain-text tabular data format. |
| **7. How do you process large CSV files?** | Use incremental iteration or bounded Pandas chunks. |
| **8. What is JSON?** | A text-based structured data representation. |
| **9. JSON load vs loads?** | Parse a file-like object versus a JSON string or bytes. |
| **10. What is serialization?** | Convert application data into a transferable or storable representation. |
| **11. What is JSONL?** | A format containing independent JSON values on separate lines. |
| **12. Why use JSONL for batch processing?** | It supports incremental record reading and writing. |
| **13. What is XML?** | A hierarchical markup format. |
| **14. What is YAML?** | A human-readable data serialization format often used for configuration. |
| **15. What is PyMuPDF?** | A library for PDF extraction, rendering and manipulation. |
| **16. What is pdfplumber?** | A library for detailed PDF text and table extraction. |
| **17. What is pypdf?** | A library for PDF manipulation, including splitting and merging. |
| **18. Digital vs scanned PDF?** | Digital PDFs contain usable text objects; scanned PDFs may contain only page images. |
| **19. What is OCR?** | Recognition of text appearing in images. |
| **20. What is Tesseract?** | An open-source OCR engine. |
| **21. What is deskewing?** | Correcting tilted document images. |
| **22. What is DPI?** | A measure of image or rendering resolution. |
| **23. What is CER?** | Character-level recognition error rate based on edit distance. |
| **24. What is WER?** | Word-level recognition error rate. |
| **25. What is layout analysis?** | Identification of structural and spatial document elements. |
| **26. What is a bounding box?** | Coordinates describing the location of a document element. |
| **27. What is AWS Textract?** | A managed service for text and structured document extraction. |
| **28. What is document classification?** | Determining the document's category. |
| **29. What is IDP?** | End-to-end automation that converts documents into validated usable information. |
| **30. OCR vs IDP?** | OCR recognizes text; IDP includes classification, extraction, validation and downstream processing. |
| **31. What is chunking?** | Dividing content into smaller processing units. |
| **32. Why use chunk overlap?** | To preserve information crossing chunk boundaries. |
| **33. What is map-reduce document analysis?** | Process separate chunks and combine intermediate results. |
| **34. What is document deduplication?** | Identify and resolve redundant document representations. |
| **35. What is a presigned URL?** | A signed, time-limited URL authorizing an applicable storage operation. |
| **36. What is multipart uploading?** | Uploading a large object in multiple parts. |
| **37. How do you extract tables from PDFs?** | Use layout-aware extraction, table parsing and OCR where required. |
| **38. How do you validate LLM extraction?** | Apply parsing, schema, business-rule and evidence validation. |
| **39. How do you process confidential documents?** | Enforce authorization, appropriate infrastructure, encryption and controlled model access. |
| **40. How do you optimize document processing?** | Selective OCR, deduplication, bounded concurrency, caching and appropriate model routing. |

---

# Part Z: Scenario-Based Interview Questions

## Scenario 1: Your PDF extractor returns empty text

**Suggested answer:**

I would first determine whether the PDF contains a usable text layer or consists primarily of scanned images. For image-only pages, I would render them at an appropriate resolution and apply OCR. I would assess the extracted text quality and preserve page-level metadata for traceability.

## Scenario 2: Your OCR pipeline takes too much time

I would first avoid unnecessary OCR by distinguishing digital pages from scanned pages.

I would benchmark image resolution, preprocessing configurations, OCR engines and worker concurrency. I would also cache previously extracted content and monitor memory usage to identify the actual bottleneck.

## Scenario 3: Your LLM reverses appellant and respondent

I would improve the extraction schema and supply explicit role definitions.

I would preserve source headings and contextual text, request supporting evidence for each party role and validate extracted roles against authoritative metadata where available.

For ambiguous cases, I would flag uncertainty rather than force a potentially incorrect answer.

## Scenario 4: A 500 MB PDF causes your FastAPI service to crash

I would introduce infrastructure-level upload limits, stream the file into controlled storage and avoid loading its complete content into memory.

Heavy parsing and OCR would run through dedicated background workers with execution limits.

I would process pages incrementally and persist intermediate outputs to support recovery.

## Scenario 5: How would you ensure accurate invoice extraction?

I would classify the document and select the appropriate structured schema.

After text and layout extraction, I would use an LLM or document model to extract required fields.

I would then validate data types, invoice totals, dates, currency, vendor identifiers and supporting evidence.

Uncertain or inconsistent records would enter a review workflow.

## Scenario 6: Users repeatedly analyze the same document

I would compute a stable content identity and cache the validated extracted representation.

Subsequent authorized requests could reuse the extraction and relevant embeddings.

The cache would account for parser versions, OCR configuration and relevant schema versions to support invalidation when processing changes.

## Scenario 7: How would you extract information from a contract with hundreds of pages?

I would preserve section headings, paragraph boundaries and page metadata during extraction.

For focused questions, I would use appropriate retrieval techniques.

For exhaustive obligations or clause extraction, I would process the complete required document scope using section-aware chunking and structured aggregation.

Every important finding would include verifiable evidence.

## Scenario 8: How would you prevent hallucinations in document analysis?

I would ground extraction in source content and use explicit structured output schemas.

I would request null for unavailable information, preserve citations and validate critical fields against the original text.

Where deterministic business rules exist, I would implement them in Python rather than relying on the model's judgement alone.

---

# How to Relate This Topic to Your Professional Experience

Your existing projects provide relevant examples for nearly every major concept in this lesson.

| Your project or feature | Document-processing concept |
|---|---|
| Interact narrative mode | Large-document analysis |
| Interact tabular mode | Structured field extraction |
| Rental agreement comparisons | Schema-based extraction |
| 800-page bank statement analysis | Exhaustive document processing |
| Scanned document benchmarks | OCR evaluation |
| Text document benchmarks | Direct text extraction |
| AWS S3 extracted documents | Persistent document representations |
| `ExtractedDoc` | Structured document abstraction |
| Piece-meal processing | Large-document routing |
| Overlapping tokens | Chunk boundary preservation |
| Claude narrative batches | Parallel document analysis |
| Bedrock Knowledge Base | Retrieval-augmented generation |
| Citation extraction | Evidence-backed answers |
| S3 presigned links | Controlled source access |
| Judicial metadata | Structured document extraction |
| Nemotron analysis | Large-scale semantic extraction |
| JSON error repair | Structured output recovery |
| Canonical document mapping | Document deduplication |
| Contract management | DOCX and PDF lifecycle processing |
| OnlyOffice integration | Editable document workflows |
| OfflineLM | Local document intelligence |

### Interview-ready explanation

> I have experience working with AI-powered document analysis in legal technology applications involving PDFs, structured metadata and large unstructured documents.
>
> My work includes document retrieval, narrative and tabular analysis, chunking, batch processing, structured LLM responses and citation extraction.
>
> For large-scale document intelligence, I understand how to combine direct text extraction, selective OCR, layout preservation, document classification and structured AI extraction.
>
> I would validate extracted information using Pydantic schemas, deterministic business rules and source evidence before storing it in downstream systems.
>
> I also consider deduplication, caching, bounded concurrency, asynchronous execution and processing-state persistence to improve reliability and reduce unnecessary inference costs.

When presenting this experience, distinguish functionality you have implemented from proposed IDP enhancements.

---

# Revision Cheat Sheet

| Concept | Remember it as |
|---|---|
| File handling | Read and write information |
| UTF-8 | Unicode character encoding |
| CSV | Delimited tabular data |
| JSON | Structured data representation |
| JSONL | One JSON value per line |
| Serialization | Convert objects into storable representations |
| XML | Hierarchical markup |
| YAML | Human-readable configuration |
| PyMuPDF | PDF extraction and rendering |
| pdfplumber | PDF table extraction |
| pypdf | PDF manipulation |
| ReportLab | Generate PDF reports |
| python-docx | Word document processing |
| OCR | Image to text |
| Tesseract | Local OCR engine |
| Textract | Managed document analysis |
| DPI | Image resolution |
| Deskewing | Correct tilted scans |
| CER | Character recognition error |
| WER | Word recognition error |
| Bounding box | Element coordinates |
| Layout analysis | Preserve document structure |
| IDP | Intelligent Document Processing |
| Chunking | Divide large content |
| Overlap | Preserve chunk boundaries |
| Map-reduce | Process and combine chunks |
| SHA-256 | Binary content fingerprint |
| Presigned URL | Temporary authorized object access |
| Evidence validation | Verify extracted facts against sources |

---

# What Should You Prioritize for This Interview?

| Concept | Priority |
|---|---|
| Python file handling | Very High |
| CSV and JSON processing | Very High |
| JSONL processing | Very High |
| PDF text extraction | Very High |
| PyMuPDF | Very High |
| Scanned vs digital PDFs | Very High |
| OCR fundamentals | Very High |
| Selective OCR | Very High |
| PDF table extraction | Very High |
| Intelligent Document Processing | Very High |
| Structured LLM extraction | Very High |
| Schema and evidence validation | Very High |
| Document chunking | Very High |
| Large-document processing | Very High |
| S3 integration | Very High |
| Document-processing optimization | Very High |
| Document deduplication and caching | Very High |
| Document classification | High |
| AWS Textract | High |
| DOCX processing | High |
| OCR evaluation metrics | High |
| Layout-aware document models | High |
| PDF report generation | High |
| XML and YAML | High |
| Document security | High |
| Advanced OCR model architectures | Medium |

The code examples are educational and have not been independently executed here. Thresholds, performance figures and costs are illustrative. Library-specific compatibility, parser licensing and deployment requirements should be verified before production implementation.

---

# The Most Important Takeaway

```text
FILE PARSERS
    → Extract existing structured information

OCR
    → Recognize text from scanned images

LAYOUT ANALYSIS
    → Preserve document structure

CLASSIFICATION
    → Determine document type

CHUNKING
    → Prepare large documents for processing

LLM
    → Extract and interpret semantic information

PYDANTIC
    → Validate structured outputs

PYTHON / SQL
    → Calculate and verify numerical information

EVIDENCE VALIDATION
    → Ground results in original documents

S3 / POSTGRESQL
    → Persist documents and extracted information

CACHING / DEDUPLICATION
    → Reduce redundant processing

QUEUES / WORKERS
    → Enable scalable document automation
```

**A strong AI Engineer should know how to transform unstructured documents into reliable, searchable, structured and actionable information—not simply upload a PDF to an LLM.**

---

# Preparation Progress: 30/48 Topics (62.5%)

| Phase | Completed | Progress |
|---|---:|---:|
| Phase 1: AI and Automation | 17/17 | ✅ 100% |
| Phase 2: Python Development | 13/17 | 76.47% |
| Phase 3: Dashboard and MIS Development | 0/14 | 0% |
| **Overall** | **30/48** | **62.5%** |

`█████████████░░░░░░░` **62.5%**

---

# Next: Topic 31 — Scheduling, Background Jobs and Distributed Task Processing

| Upcoming concept | What you will learn |
|---|---|
| Background jobs | Execute work outside the request lifecycle |
| Cron | Linux-based task scheduling |
| APScheduler | Python-based scheduling |
| Celery | Distributed task execution |
| Celery Beat | Periodic task scheduling |
| Redis | Caching and message infrastructure |
| Redis Streams | Persistent event processing |
| RabbitMQ | Message broker architecture |
| AWS SQS | Managed task queues |
| Kafka | Distributed event streaming |
| Producers and consumers | Asynchronous communication |
| Worker pools | Concurrent task execution |
| Task queues | Distribute computational workloads |
| Task chaining | Sequential workflow execution |
| Groups and chords | Parallel execution and aggregation |
| Dead Letter Queue | Failed job management |
| Delivery guarantees | At-most-once and at-least-once |
| Exactly-once effects | Idempotent processing |
| Distributed locks | Coordinate multiple workers |
| Heartbeats | Detect worker health |
| Backpressure | Control excessive incoming workloads |
| Job cancellation | Stop long-running processing |
| Task prioritization | Manage interactive and batch workloads |
| FastAPI BackgroundTasks | Lightweight post-response execution |
| Durable job processing | Recover after server crashes |
| Practical project | Distributed AI document processing engine |

This will be especially relevant to your Claude batch processing, Redis Streams, scheduled judicial scraping, session cancellation and SQS/ECS worker architecture.

Say **Next** to continue with Topic 31.