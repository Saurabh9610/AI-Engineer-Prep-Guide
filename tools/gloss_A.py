# -*- coding: utf-8 -*-
"""Build content/glossary/chNN.json and content/technologies/chNN.json for chapters 11-17 (agent A)."""
import re, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
info = json.load(open(os.path.join(ROOT, 'tools', '_conv_info_A.json'), encoding='utf-8'))

def clean(s):
    s = re.sub(r'`([^`]*)`', r'\1', s); s = re.sub(r'\*\*|\*', '', s)
    s = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', s); s = re.sub(r'\\\(|\\\)', '', s)
    return s.strip()

def sentences(p, maxlen=300):
    p = clean(p); parts = re.split(r'(?<=[.!?])\s+', p); out = ''
    for s in parts:
        if len(out) + len(s) > maxlen and out: break
        out = (out + ' ' + s).strip()
        if len(out) > 150: break
    return out

def cap(s):
    s = s.strip().rstrip('.')
    return (s[0].upper() + s[1:] + '.') if s else s

def initials_match(acr, exp):
    words = [w for w in re.split(r'[\s-]+', exp) if w and w.lower() not in ('of', 'and', 'to', 'the', 'a', 'per', 'for', 'in', 'on')]
    ini = ''.join(w[0].upper() for w in words)
    return ini == acr.upper() or ''.join(w[0].upper() for w in re.split(r'[\s-]+', exp) if w) == acr.upper()

def build(n):
    d = info[str(n)]; secs = d['sections_list']; st = d['sec_text']
    rev_sid = next((sid for sid, t in secs if t.lower().startswith('revision cheat')), secs[-1][0])
    res = []; seen = set()
    for term, one in d['revision']:
        term = term.strip(); one = one.strip()
        if len(term) < 2: continue
        aliases = []; cs = False; name = term
        m = re.match(r'^(.*?)\s*\(([^)]+)\)$', term)
        if m: name, ab = m.group(1).strip(), m.group(2).strip(); aliases = [ab] if len(ab) >= 3 else []
        if re.match(r'^[A-Z][A-Z0-9]{1,7}s?$', name) and not aliases:
            exp = re.sub(r'\s*\(.*$', '', one).strip()
            if initials_match(name.rstrip('s'), exp) and len(exp.split()) >= 2 and len(name) >= 3:
                aliases = [name]; name = exp
            else:
                cs = True
        if len(name) < 3 and not cs: continue
        if name.lower() in seen: continue
        seen.add(name.lower())
        keys = [name.lower()] + [a.lower() for a in aliases] + ([term.lower()] if term.lower() != name.lower() else [])
        ref = None; definition = None
        # prefer a section whose title mentions the term
        for sid, title in secs:
            tl = title.lower()
            if any(re.search(r'(?<![\w])' + re.escape(k) + r'(?![\w])', tl) for k in keys):
                ref = sid
                p = st.get(sid)
                if p and p.startswith('Do not'): p = None
                if p and re.match(r'^(what is|what are|what does|how does)', tl) or (p and tl.startswith(keys[0])):
                    if p and any(k in p.lower()[:160] for k in keys): definition = sentences(p)
                break
        if ref is None:
            for sid, title in secs:
                p = st.get(sid, '')
                if any(re.search(r'(?<![\w])' + re.escape(k) + r'(?![\w])', p.lower()) for k in keys): ref = sid; break
        if ref is None: ref = rev_sid
        if not definition:
            low = one.rstrip('.')
            if aliases and one.lower().replace('-', ' ') == name.lower().replace('-', ' '):
                definition = '%s, commonly abbreviated %s.' % (name, aliases[0])
            elif one.lower().startswith(name.lower()) or len(low.split()) > 8:
                definition = cap(one)
            else:
                definition = '%s: %s.' % (name, low)
        entry = {'term': name, 'aliases': aliases, 'def': definition, 'ref': ref, 'cs': cs}
        res.append(entry)
    return res

TECH = [
 # name, regex (case-sensitive), desc, category
 ('Celery', r'\bCelery\b', 'Distributed task queue for Python used to run background and scheduled jobs.', 'Task queue'),
 ('Celery Beat', r'Celery Beat', 'Celery scheduler that dispatches periodic tasks.', 'Task queue'),
 ('Redis', r'\bRedis\b', 'In-memory data store used as a cache, message broker and stream store.', 'Data store'),
 ('RabbitMQ', r'RabbitMQ', 'Open-source message broker implementing AMQP.', 'Message broker'),
 ('Redis Streams', r'Redis Streams', 'Append-only log data structure in Redis for event processing.', 'Message broker'),
 ('AWS SQS', r'\bSQS\b', 'Amazon Simple Queue Service, a managed message queue.', 'Message broker'),
 ('Apache Kafka', r'\bKafka\b', 'Distributed event streaming platform.', 'Message broker'),
 ('APScheduler', r'APScheduler', 'Python library for in-process job scheduling.', 'Python library'),
 ('cron', r'\bcron\b', 'Time-based job scheduler on Unix-like systems.', 'Scheduler'),
 ('Apache Airflow', r'Airflow', 'Workflow orchestration platform that defines pipelines as DAGs.', 'Orchestration'),
 ('Prefect', r'\bPrefect\b', 'Python workflow orchestration platform.', 'Orchestration'),
 ('Dagster', r'\bDagster\b', 'Data orchestration platform built around data assets.', 'Orchestration'),
 ('Temporal', r'\bTemporal\b', 'Durable workflow execution platform.', 'Orchestration'),
 ('LangGraph', r'LangGraph', 'Framework for building stateful, graph-based LLM agent workflows.', 'Agent framework'),
 ('n8n', r'\bn8n\b', 'Visual workflow automation platform.', 'Automation platform'),
 ('Microsoft Power Automate', r'Power Automate', 'Microsoft low-code platform for automating workflows.', 'Automation platform'),
 ('Zapier', r'\bZapier\b', 'No-code workflow automation service.', 'Automation platform'),
 ('UiPath', r'UiPath', 'Robotic process automation platform.', 'Automation platform'),
 ('Selenium', r'\bSelenium\b', 'Browser automation framework.', 'Automation'),
 ('Playwright', r'\bPlaywright\b', 'Browser automation and testing framework.', 'Automation'),
 ('PyAutoGUI', r'PyAutoGUI', 'Python library for programmatic mouse and keyboard control.', 'Python library'),
 ('FastAPI', r'\bFastAPI\b', 'Python web framework for building APIs.', 'Web framework'),
 ('Django', r'\bDjango\b', 'Python web framework.', 'Web framework'),
 ('Flask', r'\bFlask\b', 'Lightweight Python web framework.', 'Web framework'),
 ('Pydantic', r'\bPydantic\b|BaseModel', 'Python data validation library based on type hints.', 'Python library'),
 ('PostgreSQL', r'PostgreSQL', 'Open-source relational database.', 'Database'),
 ('SQLite', r'SQLite|sqlite', 'Embedded file-based SQL database.', 'Database'),
 ('SQLAlchemy', r'SQLAlchemy', 'Python SQL toolkit and ORM.', 'Python library'),
 ('Pandas', r'\bPandas\b|\bpandas\b', 'Python library for tabular data manipulation and analysis.', 'Python library'),
 ('NumPy', r'NumPy|numpy', 'Python library for numerical array computing.', 'Python library'),
 ('SciPy', r'SciPy|scipy', 'Python library for scientific computing and statistics.', 'Python library'),
 ('scikit-learn', r'scikit-learn|sklearn', 'Python machine-learning library.', 'Python library'),
 ('statsmodels', r'statsmodels', 'Python library for statistical modelling and time-series analysis.', 'Python library'),
 ('Prophet', r'\bProphet\b', 'Time-series forecasting library.', 'Python library'),
 ('Matplotlib', r'Matplotlib|matplotlib', 'Python plotting library.', 'Python library'),
 ('Plotly', r'\bPlotly\b|plotly', 'Interactive charting library.', 'Python library'),
 ('Seaborn', r'Seaborn|seaborn', 'Statistical visualization library built on Matplotlib.', 'Python library'),
 ('Streamlit', r'Streamlit', 'Python framework for data apps.', 'Python library'),
 ('DuckDB', r'DuckDB', 'Embedded analytical SQL database.', 'Database'),
 ('openpyxl', r'openpyxl', 'Python library for reading and writing Excel .xlsx files.', 'Python library'),
 ('XlsxWriter', r'XlsxWriter|xlsxwriter', 'Python library for writing Excel .xlsx files.', 'Python library'),
 ('xlwings', r'xlwings', 'Python library for automating an installed Excel application.', 'Python library'),
 ('Jinja2', r'Jinja', 'Python templating engine.', 'Python library'),
 ('WeasyPrint', r'WeasyPrint', 'Library that renders HTML and CSS to PDF.', 'Python library'),
 ('ReportLab', r'ReportLab|reportlab', 'Python library for generating PDF documents.', 'Python library'),
 ('Playwright PDF', r'Playwright.*PDF', '', ''),
 ('Chromium', r'Chromium', 'Open-source browser engine used for headless rendering.', 'Browser'),
 ('Uvicorn', r'uvicorn|Uvicorn', 'ASGI server for Python web applications.', 'Server'),
 ('Docker', r'\bDocker\b', 'Container platform for packaging and running applications.', 'Infrastructure'),
 ('Kubernetes', r'Kubernetes', 'Container orchestration platform.', 'Infrastructure'),
 ('GitHub Actions', r'GitHub Actions', 'CI/CD and automation service built into GitHub.', 'CI/CD'),
 ('GitHub Copilot', r'GitHub Copilot|\bCopilot\b', 'AI coding assistant from GitHub.', 'AI coding tool'),
 ('Cursor', r'\bCursor\b', 'AI-first code editor.', 'AI coding tool'),
 ('Claude Code', r'Claude Code', 'Anthropic agentic coding tool.', 'AI coding tool'),
 ('Codex', r'\bCodex\b', 'OpenAI coding agent.', 'AI coding tool'),
 ('Tree-sitter', r'Tree-sitter', 'Incremental parsing library that builds syntax trees.', 'Developer tooling'),
 ('Language Server Protocol', r'Language Server', 'Protocol between code editors and language analysis servers.', 'Protocol'),
 ('Ruff', r'\bRuff\b|\bruff\b', 'Fast Python linter and formatter.', 'Developer tooling'),
 ('pytest', r'pytest', 'Python testing framework.', 'Testing'),
 ('Bandit', r'\bBandit\b|\bbandit\b', 'Static security analyzer for Python code.', 'Security'),
 ('mypy', r'\bmypy\b', 'Static type checker for Python.', 'Developer tooling'),
 ('Git', r'\bgit\b|\bGit\b', 'Distributed version control system.', 'Developer tooling'),
 ('AGENTS.md', r'AGENTS\.md', 'Repository guidance file read by coding agents.', 'Convention'),
 ('CLAUDE.md', r'CLAUDE\.md', 'Repository instruction file read by Claude Code.', 'Convention'),
 ('RAGAS', r'\bRAGAS\b|\bRagas\b', 'Evaluation framework for RAG pipelines.', 'Evaluation'),
 ('DeepEval', r'DeepEval', 'Python framework for unit-testing LLM applications.', 'Evaluation'),
 ('BERTScore', r'BERTScore', 'Embedding-based text similarity metric.', 'Evaluation'),
 ('ROUGE', r'\bROUGE\b', 'Overlap-based metric for evaluating summaries.', 'Evaluation'),
 ('BLEU', r'\bBLEU\b', 'N-gram precision metric used for machine translation.', 'Evaluation'),
 ('Sentence Transformers', r'SentenceTransformer|sentence-transformers|Sentence Transformers', 'Library for computing text embeddings.', 'Python library'),
 ('Amazon Bedrock', r'Bedrock', 'AWS managed service for foundation models.', 'Cloud AI service'),
 ('Amazon Bedrock Guardrails', r'Bedrock Guardrails', 'AWS configurable safeguards for generative AI applications.', 'Guardrails'),
 ('Microsoft Presidio', r'Presidio', 'Open-source PII detection and anonymization framework.', 'Security'),
 ('Guardrails AI', r'Guardrails AI', 'Python framework for validating LLM inputs and outputs.', 'Guardrails'),
 ('NeMo Guardrails', r'NeMo Guardrails', 'NVIDIA toolkit for adding programmable guardrails to LLM applications.', 'Guardrails'),
 ('LangSmith', r'LangSmith', 'Tracing and evaluation platform for LLM applications.', 'Observability'),
 ('Langfuse', r'Langfuse', 'Open-source LLM observability platform.', 'Observability'),
 ('OpenTelemetry', r'OpenTelemetry', 'Vendor-neutral observability framework for traces, metrics and logs.', 'Observability'),
 ('Prometheus', r'Prometheus', 'Metrics collection and alerting system.', 'Observability'),
 ('Grafana', r'Grafana', 'Dashboarding and visualization platform.', 'Observability'),
 ('Anthropic Claude', r'\bClaude\b', 'Family of large language models from Anthropic.', 'LLM'),
 ('OpenAI', r'OpenAI', 'AI company providing GPT models and APIs.', 'LLM provider'),
 ('Anthropic API', r'AsyncAnthropic|Anthropic API|anthropic\b', 'Anthropic API and Python SDK for Claude models.', 'LLM API'),
 ('vLLM', r'\bvLLM\b', 'High-throughput LLM inference and serving engine using PagedAttention.', 'Inference engine'),
 ('TensorRT-LLM', r'TensorRT-LLM', 'NVIDIA library for optimized LLM inference.', 'Inference engine'),
 ('Hugging Face TGI', r'\bTGI\b|Text Generation Inference', 'Hugging Face server for serving text-generation models.', 'Inference engine'),
 ('FlashAttention', r'FlashAttention', 'IO-aware exact attention algorithm that reduces GPU memory traffic.', 'Optimization'),
 ('llama.cpp', r'llama\.cpp', 'C/C++ runtime for efficient local LLM inference.', 'Inference engine'),
 ('Ollama', r'\bOllama\b', 'Tool that simplifies downloading and running local LLMs.', 'Inference engine'),
 ('LM Studio', r'LM Studio', 'Desktop application for running local LLMs.', 'Inference engine'),
 ('GPT4All', r'GPT4All', 'Desktop ecosystem for running local language models.', 'Inference engine'),
 ('llama-cpp-python', r'llama-cpp-python|llama_cpp', 'Python bindings for llama.cpp.', 'Python library'),
 ('GGUF', r'\bGGUF\b', 'Model file format containing tensors and metadata, used by llama.cpp.', 'Model format'),
 ('GGML', r'\bGGML\b', 'Tensor library underlying llama.cpp; predecessor of the GGUF format.', 'Model format'),
 ('Safetensors', r'Safetensors|safetensors', 'Safe and fast tensor serialization format.', 'Model format'),
 ('ONNX', r'\bONNX\b', 'Open format for representing machine-learning models.', 'Model format'),
 ('Hugging Face', r'Hugging Face', 'Hub and libraries for sharing and running machine-learning models.', 'Platform'),
 ('Transformers', r'Hugging Face Transformers|transformers library', 'Hugging Face library for pretrained transformer models.', 'Python library'),
 ('bitsandbytes', r'bitsandbytes', 'Library providing low-precision operations and quantization for PyTorch.', 'Python library'),
 ('GPTQ', r'\bGPTQ\b', 'Post-training quantization method using approximate second-order information.', 'Quantization'),
 ('AWQ', r'\bAWQ\b', 'Activation-aware weight quantization method.', 'Quantization'),
 ('QLoRA', r'QLoRA', 'Fine-tuning with LoRA adapters on a quantized base model.', 'Quantization'),
 ('CUDA', r'\bCUDA\b', 'NVIDIA parallel computing platform and programming model.', 'GPU'),
 ('Metal', r'\bMetal\b', 'Apple graphics and compute API for GPU acceleration.', 'GPU'),
 ('Vulkan', r'\bVulkan\b', 'Cross-platform graphics and compute API.', 'GPU'),
 ('ROCm', r'ROCm', 'AMD GPU computing platform.', 'GPU'),
 ('PyTorch', r'PyTorch|\btorch\b', 'Deep-learning framework.', 'ML framework'),
 ('Tauri', r'\bTauri\b', 'Framework for building desktop applications with a Rust backend and web frontend.', 'Desktop framework'),
 ('Electron', r'\bElectron\b', 'Framework for building desktop applications with web technologies.', 'Desktop framework'),
 ('Rust', r'\bRust\b', 'Systems programming language.', 'Language'),
 ('FAISS', r'\bFAISS\b|faiss', 'Vector similarity search library from Meta.', 'Vector search'),
 ('Chroma', r'\bChroma\b|chromadb', 'Open-source embedding database.', 'Vector search'),
 ('sqlite-vec', r'sqlite-vec', 'SQLite extension for vector search.', 'Vector search'),
 ('pgvector', r'pgvector', 'PostgreSQL extension for vector similarity search.', 'Vector search'),
 ('OpenSearch', r'OpenSearch', 'Open-source search and analytics engine.', 'Search'),
 ('PyMuPDF', r'PyMuPDF|fitz', 'Python library for reading PDF documents.', 'Python library'),
 ('Tesseract', r'Tesseract', 'Open-source OCR engine.', 'OCR'),
 ('Server-Sent Events', r'\bSSE\b|Server-Sent Events', 'HTTP mechanism for streaming server-to-client events.', 'Protocol'),
 ('WebSocket', r'WebSocket', 'Full-duplex communication protocol over a single TCP connection.', 'Protocol'),
 ('JSON-RPC', r'JSON-RPC', 'JSON remote procedure call protocol.', 'Protocol'),
 ('Model Context Protocol', r'\bMCP\b', 'Open protocol for connecting AI applications to tools, resources and prompts.', 'Protocol'),
 ('Debezium', r'Debezium', 'Open-source change data capture platform.', 'Data integration'),
 ('dbt', r'\bdbt\b', 'Tool for transforming data inside a warehouse with SQL.', 'Data integration'),
 ('Microsoft Excel', r'\bExcel\b', 'Spreadsheet application widely used for business reporting.', 'Business tool'),
 ('Power BI', r'Power BI', 'Microsoft business intelligence and dashboard platform.', 'BI tool'),
 ('Tableau', r'Tableau', 'Business intelligence and data visualization platform.', 'BI tool'),
 ('Slack', r'\bSlack\b', 'Team messaging platform with webhook and API integrations.', 'Business tool'),
 ('SharePoint', r'SharePoint', 'Microsoft document management and collaboration platform.', 'Business tool'),
 ('SendGrid', r'SendGrid', 'Email delivery service.', 'Business tool'),
 ('Stripe', r'\bStripe\b', 'Payment platform that sends webhook events.', 'Business tool'),
 ('Tenacity', r'tenacity', 'Python retry library.', 'Python library'),
 ('httpx', r'\bhttpx\b', 'Python HTTP client with async support.', 'Python library'),
 ('asyncio', r'asyncio', 'Python standard-library framework for asynchronous I/O.', 'Python library'),
 ('Locust', r'Locust|locust', 'Python load-testing tool.', 'Testing'),
 ('Isolation Forest', r'Isolation Forest|IsolationForest', 'Tree-based unsupervised algorithm for anomaly detection.', 'Algorithm'),
 ('ARIMA', r'\bARIMA\b', 'Classical statistical time-series forecasting model.', 'Algorithm'),
]
TECH = [t for t in TECH if t[2]]

def tech_for(n):
    text = open(os.path.join(ROOT, 'sources', 'section-%02d.md' % n), encoding='utf-8').read()
    out = []
    for name, rx, desc, cat in TECH:
        if re.search(rx, text): out.append({'name': name, 'desc': desc, 'cat': cat})
    return out

if __name__ == '__main__':
    for n in range(11, 18):
        g = build(n)
        json.dump(g, open(os.path.join(ROOT, 'content', 'glossary', 'ch%02d.json' % n), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        t = tech_for(n)
        json.dump(t, open(os.path.join(ROOT, 'content', 'technologies', 'ch%02d.json' % n), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(n, len(g), len(t))
