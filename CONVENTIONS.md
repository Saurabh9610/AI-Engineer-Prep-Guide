# Handbook authoring conventions

How chapter content is written, so every chapter renders the same way.
`node build.mjs` assembles everything into `AI-Engineer-Interview-Handbook.html`.

## Project layout

| Path | Purpose |
|---|---|
| `sources/section-NN.md` | The user's raw section, saved verbatim (the "next topic" footer is kept here only). Never edited. |
| `content/book.json` | Book structure: parts, chapters (Topic N = Chapter N), ledes, planned subtopics for pending chapters. |
| `content/front.html`, `content/back.html` | Front and back matter. |
| `content/chapters/chNN*.html` | Chapter **body only**. Files whose names start with `chNN` are concatenated in name order (e.g. `ch03-a.html`, `ch03-b.html`). Build adds the `<section>` wrapper and chapter header from `book.json`. |
| `content/glossary/*.json` | Glossary entries, one file per chapter (merged and de-duplicated by term). |
| `content/technologies/*.json` | Technology index entries, one file per chapter (merged). |
| `app/` | Template, CSS and JS of the reader. |

## Editorial rules

- Keep every concept, explanation, example, table, formula, code snippet and Q&A. Fix spelling and grammar; don't summarize.
- Remove chatbot talk: "Let's move…", "Say next", "Preparation progress", "Completed: ✅…", "Next topic…" (next topic goes into `book.json` as `planned`).
- Personal references stay useful but neutral: "your OfflineLM project" → an Interview Tip callout titled `Connect to your experience`. "Job description" → "the target role".
- "Topic N" → "Chapter N", as a cross-reference link.
- Any substantive correction or addition goes in `<aside class="callout note" data-title="Editor's note">`. Never invent facts or metrics.
- Normalize heading levels: numbered sections are always `h2`, even if the source used `#`.

## Markup reference

**Section** (direct child of the chapter, never wrapped):
```html
<h2 id="s3-21"><span class="sec-num">3.21</span> What is attention?</h2>
```
`h3` for subsections, `h4` below that. `h3`/`h4` need no ids.

**Part divider inside a chapter** (optional):
```html
<div class="ch-part" id="c3-pa"><span class="ch-part-label">Part A</span> Tokenization</div>
```

**Table** — `class="num"` on numeric columns (th and td) to right-align:
```html
<div class="tbl"><table><thead><tr><th>Model</th><th class="num">Params</th></tr></thead>
<tbody><tr><td>7B</td><td class="num">7 billion</td></tr></tbody></table></div>
```

**Code** — HTML-escape `& < >`; never change the code itself:
```html
<pre class="code" data-lang="python" data-file="chunking.py"><code>...</code></pre>
```
`data-lang`: `python`, `bash`, `json`, `sql`, `yaml`, `js`, `ts`, `env`, `http`, `text` (plain text, ASCII diagrams, training samples), `output` (program output), `error`, `pseudo`.
Terminal commands: `data-lang="bash" data-kind="terminal"`. `data-file` is optional.

**Linear flow diagram** (replaces ASCII arrow chains; keep every label, in order):
```html
<figure class="fig">
  <ol class="flow">            <!-- add class "h" for a short horizontal chain -->
    <li>User Input</li>
    <li>Tokenization</li>
    <li class="group"><span class="group-title">Transformer layers</span>
      <ul class="chips"><li>Self-Attention</li><li>Feed-Forward Network</li></ul></li>
    <li>Final Response</li>
  </ol>
  <figcaption>Complete internal flow of an LLM</figcaption>
</figure>
```
Figure numbers are added automatically, so never write "Figure 3.2". Branching or box-art diagrams (MoE router, MQA heads, residual loop) can stay as `<pre class="code" data-lang="text">` inside a `<figure class="fig">`, or become a hand-made inline SVG if you are confident it is accurate.

**Math** — raw LaTeX, converted to MathML at build time. Avoid a bare `<` (use `\lt`):
```html
<tex>d_k</tex>                                   <!-- inline -->
<tex-block>\text{Attention}(Q,K,V)=\operatorname{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V</tex-block>
```

**Callouts** — `<aside class="callout TYPE">…</aside>`, with optional `data-title="…"` to override the label:
`key` (Key Concept) · `simple` (Simple Explanation) · `hood` (Under the Hood) · `tip` (Interview Tip; use data-title "Interview Trap" for traps) · `pro` (Pro Tip) · `mistake` (Common Mistake) · `warn` (Warning) · `example` (Real-World Example) · `prod` (Production Insight) · `revision` (Quick Revision) · `remember` (Remember) · `note` (Editor's note). Use them selectively.

**Interview Q&A** — put `<div class="qa-toolbar"></div>` once at the top of each Q&A section:
```html
<details class="qa" id="q2-5" data-level="Intermediate">
  <summary><span class="q-num">Q5</span><span class="q-text">Can we get deterministic output with temperature 0?</span></summary>
  <div class="ans"><p>…</p></div>
</details>
```
`data-level`: Beginner · Intermediate · Advanced · Scenario-based · Coding · System design · Debugging · Production · Experience.
Scenario questions use ids like `q3-s1` and `<span class="q-num">S1</span>`.
First-person sample answers: `<blockquote class="sample">…</blockquote>`.

**Comparison cards**:
```html
<div class="compare"><div class="card bad"><h4>Without AI</h4>…</div><div class="card good"><h4>With AI</h4>…</div></div>
```

**Cross-reference** — a link to a chapter that isn't written yet automatically renders as "pending":
```html
<a class="xref" href="#ch7">Chapter 7</a>   <a class="xref" href="#s2-6">Section 2.6</a>
```

**Practice questions**: `<ol class="practice"><li data-ref="s1-6">What is…?</li></ol>`; `data-ref` is the section to review.

**Revision blocks** — add `revision-block` to a cheat-sheet table wrapper or Quick Revision callout. The back-matter revision view collects these.

## Glossary / technology JSON

`content/glossary/chNN.json`:
```json
[{"term": "KV cache", "aliases": ["Key-Value Cache"], "def": "One or two sentences.", "ref": "s2-6", "cs": false}]
```
`cs: true` means a case-sensitive match (acronyms like `LLM`, `RAG`). Only use aliases of 3+ characters. The first mention in each chapter is auto-linked.

`content/technologies/chNN.json`:
```json
[{"name": "FAISS", "desc": "Vector similarity search library (Meta).", "cat": "Vector search"}]
```
