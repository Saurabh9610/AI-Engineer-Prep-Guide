#!/usr/bin/env python3
"""Convert sources/section-NN.md (Topic N = Chapter N) into chapter HTML fragments,
glossary candidates and meta (lede/next_planned). Usage: python tools/md2ch_B.py 18 19 ..."""
import re, sys, json, html, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CH = None          # current chapter number
SEC = 0            # sequential section counter
OLD2NEW = {}

PERSONAL = re.compile(
    r"your large-scale|Interact\b|OfflineLM|Nemotron|safe_bedrock|RUNNING_INTERACT|job description|your existing|your actual (?:repository|pipeline|implementations?|projects?|application)|"
    r"your current|your professional|your legal|your judicial|your Django|your document-processing|"
    r"your document deduplication|your (?:\w+ )?experience|you (?:previously|encountered|have worked|have several)|"
    r"your (?:\w+ )?(?:ingestion|pipeline|projects?)\b.*(?:judicial|Interact|existing)|"
    r"Soundex matching|your planned|judicial datahouse|"
    r"your preference|your Python data analysis interview|your AI Engineer interview|your interview|"
    r"you may have noticed|your Redis|your legal technology|your document interaction|"
    r"your FastAPI and Claude|your asynchronous SQLAlchemy|your common provider|your source-preference|your master-data|"
    r"judicial (?:datasets|data|metadata|documents|pipeline|ingestion)[^.]*you have|your document library|"
    r"your (?:AI|document) (?:system|application)s?\b[^.]*(?:Interact|existing)", re.I)

NEUTRAL = [
    (r"\byour AI Engineer interview\b", "an AI Engineer interview"),
    (r"\byour Python data analysis interview\b", "a Python data analysis interview"),
    (r"\bfor your interview\b", "for the interview"),
    (r"\byour interview\b", "the interview"),
    (r"\bduring your interview\b", "during the interview"),
    (r"\byour target (?:AI Engineer |job )?role\b", "the target role"),
    (r"\bthe job description\b", "the target role"),
    (r"\byour job description\b", "the target role"),
    (r"\bthis topic\b", "this chapter"),
    (r"\bThis topic\b", "This chapter"),
    (r"\btoday's lesson\b", "this chapter"),
    (r"\bthis lesson\b", "this chapter"),
    (r"\bThis lesson\b", "This chapter"),
]

def neut(s):
    for a, b in NEUTRAL:
        s = re.sub(a, b, s)
    return s

LEAD = re.compile(r"^(Suppose|Consider|Considering|Previously|If your|For your|In your)\b|:$")
def lead_neutral(s):
    s = re.sub(r"\byour (Interact|OfflineLM) (application|system)", r"an LLM chat application", s)
    s = re.sub(r"\bthe architecture of your Interact application", "the architecture of an LLM chat application", s)
    s = re.sub(r"\byour ([aeiouAEIOU])", r"an \1", s)
    s = re.sub(r"\byour ", "a ", s)
    s = re.sub(r"\bConsidering a existing", "Considering existing", s)
    s = re.sub(r"\ba existing", "an existing", s)
    return s

def head_neutral(s):
    s = re.sub(r"(?i)(connection|application|important|practical application) (to|for) your Interact application", "Connection to an LLM chat application", s)
    s = re.sub(r"(?i)^(application|important|connection|practical application)( to| for) your ", r"\1\2 ", s)
    s = re.sub(r"\byour (Interact|OfflineLM) (application|system)", "an LLM chat application", s)
    s = re.sub(r"\byour ([aeiouAEIOU])", r"an \1", s)
    s = re.sub(r"\byour ", "", s)
    return s

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def tex_fix(t):
    t = t.strip()
    t = re.sub(r"(?<=\d),(?=\d{3})", "{,}", t)
    t = t.replace("<=", r"\le ").replace(">=", r"\ge ")
    t = t.replace("<", r"\lt ")
    t = t.replace("&", "&amp;")
    return t

def inline(s, neutral=True):
    if neutral:
        for a, b in NEUTRAL:
            s = re.sub(a, b, s)
    stash = []
    def keep(h):
        stash.append(h); return "\x00%d\x00" % (len(stash) - 1)
    s = re.sub(r"(`+)(.+?)\1", lambda m: keep("<code>%s</code>" % esc(m.group(2))), s)
    s = re.sub(r"\\\((.+?)\\\)", lambda m: keep("<tex>%s</tex>" % tex_fix(m.group(1))), s)
    s = esc(s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\*\w])\*(?![\s\*])(.+?)(?<![\s\*])\*(?![\*\w])", r"<em>\1</em>", s)
    s = re.sub(r"\bTopics (\d+) and (\d+)\b", r'<a class="xref" href="#ch\1">Chapter \1</a> and <a class="xref" href="#ch\2">Chapter \2</a>', s)
    s = re.sub(r"\bTopic (\d+)\b", r'<a class="xref" href="#ch\1">Chapter \1</a>', s)
    s = re.sub(r"\x00(\d+)\x00", lambda m: stash[int(m.group(1))], s)
    return s

def plain(s):
    return re.sub(r"<[^>]+>", "", html.unescape(inline(s, False)))

LANG = {"python": "python", "py": "python", "text": "text", "txt": "text", "": "text", "json": "json",
        "bash": "bash", "sh": "bash", "shell": "bash", "sql": "sql", "yaml": "yaml", "yml": "yaml",
        "javascript": "js", "js": "js", "typescript": "ts", "ts": "ts", "java": "text", "http": "http"}
ART = re.compile(r"[│├└┌┐┘┬┴┼─↓▼↑]")

def flow_items(code):
    lines = [l.rstrip() for l in code.split("\n")]
    ne = [l.strip() for l in lines if l.strip()]
    if len(ne) >= 3 and all(re.fullmatch(r"[↓▼|]+", l) for l in ne[1::2]) and len(ne) % 2 == 1 \
            and not any(re.fullmatch(r"[↓▼|]+", l) for l in ne[0::2]) and all(len(l) < 70 for l in ne):
        return ne[0::2], False
    if len(ne) == 1 and "→" in ne[0] and len(ne[0].split("→")) >= 3 and "(" not in ne[0] and len(ne[0]) < 140:
        return [x.strip() for x in ne[0].split("→")], True
    return None, False

def code_block(lang, code, prev=""):
    lang = LANG.get(lang.lower(), "text")
    if lang == "text":
        items, horiz = flow_items(code)
        if items:
            cls = "flow h" if horiz else "flow"
            lis = "".join("<li>%s</li>" % esc(i) for i in items)
            return '<figure class="fig">\n<ol class="%s">%s</ol>\n</figure>' % (cls, lis)
        if ART.search(code):
            return '<figure class="fig">\n<pre class="code" data-lang="text"><code>%s</code></pre>\n</figure>' % esc(code)
        if re.match(r"\s*(\*\*)?(Output|Result|Answer|Expected output|Printed output|Output \(.*?\))\s*:?(\*\*)?:?\s*$", prev, re.I):
            lang = "output"
        elif re.search(r"Traceback|Error:|Exception", code) and re.match(r"(Traceback|\w+Error)", code.strip()):
            lang = "error"
    extra = ""
    if lang == "bash" and not code.lstrip().startswith("#!"):
        extra = ' data-kind="terminal"'
    return '<pre class="code" data-lang="%s"%s><code>%s</code></pre>' % (lang, extra, esc(code))

# ---------------- block rendering -----------------
FENCE = re.compile(r"^\s*```(.*)$")
LI = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")
TBLSEP = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")

def split_row(l):
    l = l.strip()
    if l.startswith("|"): l = l[1:]
    if l.endswith("|") and not l.endswith("\\|"): l = l[:-1]
    cells = re.split(r"(?<!\\)\|", l)
    return [c.strip().replace("\\|", "|") for c in cells]

NUMRE = re.compile(r"^[~≈<>]?\s*[\$₹]?[\d][\d,._]*\s*(%|x|×|ms|s|GB|MB|KB|B|bytes|µs|ns)?$")

def render_table(rows, aligns, revision=False, prio=False):
    head, body = rows[0], rows[1:]
    ncol = len(head)
    num = []
    for i in range(ncol):
        a = aligns[i] if i < len(aligns) else ""
        isnum = a in ("right", "center") and a == "right"
        cells = [r[i] for r in body if i < len(r)]
        if not isnum and cells and all(NUMRE.match(plain(c)) for c in cells):
            isnum = True
        num.append(isnum)
    cls = "tbl revision-block" if revision else "tbl"
    out = ['<div class="%s"><table><thead><tr>%s</tr></thead><tbody>' % (cls, "".join(
        '<th%s>%s</th>' % (' class="num"' if num[i] else "", inline(h)) for i, h in enumerate(head)))]
    for r in body:
        r = (r + [""] * ncol)[:ncol]
        tds = []
        for i, c in enumerate(r):
            p = plain(c).strip()
            if prio and i == ncol - 1 and p:
                tds.append('<td><span class="prio" data-p="%s">%s</span></td>' % (esc(p), esc(p)))
            elif p in ("Yes", "No") and ncol > 1 and i > 0:
                tds.append('<td class="%s">%s</td>' % ("ok" if p == "Yes" else "no", p))
            elif p in ("✅", "❌") and i > 0:
                tds.append('<td class="%s">%s</td>' % ("ok" if p == "✅" else "no", "Yes" if p == "✅" else "No"))
            else:
                tds.append('<td%s>%s</td>' % (' class="num"' if num[i] else "", inline(c)))
        out.append("<tr>%s</tr>" % "".join(tds))
    out.append("</tbody></table></div>")
    return "\n".join(out)

def parse_list(lines, i):
    """returns (html, next_i)"""
    def build(i, indent):
        m = LI.match(lines[i]); ordered = m.group(2)[0].isdigit()
        tag = "ol" if ordered else "ul"
        items = []
        while i < len(lines):
            m = LI.match(lines[i])
            if not m or len(m.group(1)) < indent:
                break
            if len(m.group(1)) > indent:
                # nested list belongs to the last item
                sub, i = build(i, len(m.group(1)))
                if items: items[-1][1].append(sub)
                else: items.append(["", [sub]])
                continue
            text = m.group(3); i += 1
            sub = []
            while i < len(lines) and lines[i].strip() and not LI.match(lines[i]) and not FENCE.match(lines[i]) \
                    and lines[i].startswith(" "):
                text += " " + lines[i].strip(); i += 1
            items.append([text, sub])
            # allow blank lines between items
            j = i
            while j < len(lines) and not lines[j].strip(): j += 1
            if j < len(lines) and j > i and LI.match(lines[j]) and len(LI.match(lines[j]).group(1)) >= indent:
                i = j
        h = "<%s>%s</%s>" % (tag, "".join("<li>%s%s</li>" % (inline(t), "".join(s)) for t, s in items), tag)
        return h, i
    return build(i, len(LI.match(lines[i]).group(1)))

def is_block_start(l, nxt=None):
    return (not l.strip() or FENCE.match(l) or l.startswith("#") or l.startswith(">") or LI.match(l)
            or l.strip() == "---" or l.lstrip().startswith("|") or l.strip() in ("\\[",))

def render_blocks(lines):
    """-> list of dict(kind, html, text, level, flagged)"""
    out = []
    i = 0
    prev_text = ""
    while i < len(lines):
        l = lines[i]
        if not l.strip() or l.strip() == "---" or "This may or may not be related" in l:
            i += 1; continue
        m = FENCE.match(l)
        if m:
            lang = m.group(1).strip(); i += 1; buf = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i]); i += 1
            i += 1
            code = "\n".join(buf).rstrip("\n")
            out.append(dict(kind="code", html=code_block(lang, code, prev_text), text="", flagged=False))
            prev_text = ""
            continue
        if l.strip() == "\\[":
            i += 1; buf = []
            while i < len(lines) and lines[i].strip() != "\\]":
                buf.append(lines[i].strip()); i += 1
            i += 1
            out.append(dict(kind="math", html="<tex-block>%s</tex-block>" % tex_fix(" ".join(buf)), text="", flagged=False))
            continue
        m = re.match(r"^\\\[(.+)\\\]\s*$", l.strip())
        if m:
            out.append(dict(kind="math", html="<tex-block>%s</tex-block>" % tex_fix(m.group(1)), text="", flagged=False)); i += 1; continue
        m = re.match(r"^(#{2,4})\s+(.*)$", l)
        if m:
            lv = len(m.group(1)); t = m.group(2).strip()
            t = head_neutral(neut(t)) if PERSONAL.search(neut(t)) or re.search(r"\byour\b", t) and lv >= 3 else t
            out.append(dict(kind="h", level=lv, raw=t, html="", text=t, flagged=False)); i += 1
            prev_text = t; continue
        if l.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(re.sub(r"^>\s?", "", lines[i])); i += 1
            paras = []; cur = []
            for b in buf:
                if b.strip() == "":
                    if cur: paras.append(" ".join(cur)); cur = []
                else: cur.append(b.strip())
            if cur: paras.append(" ".join(cur))
            first = paras[0] if paras else ""
            plainq = (first.rstrip().endswith("?") and not first.startswith("I ")) or re.search(
                r"avoid saying|Interviewer|misconception|never execute", prev_text + first) or first.startswith("Python can")
            cls = "" if plainq else ' class="sample"'
            out.append(dict(kind="quote", html="<blockquote%s>%s</blockquote>" % (cls, "".join("<p>%s</p>" % inline(p) for p in paras)),
                            text=" ".join(paras), flagged=bool(PERSONAL.search(" ".join(paras))) and not plainq))
            continue
        if l.lstrip().startswith("|") and i + 1 < len(lines) and TBLSEP.match(lines[i + 1]):
            head = split_row(l)
            aligns = []
            for c in split_row(lines[i + 1]):
                c = c.strip()
                aligns.append("right" if c.endswith(":") and not c.startswith(":") else ("center" if c.startswith(":") and c.endswith(":") else ""))
            rows = [head]; i += 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(split_row(lines[i])); i += 1
            out.append(dict(kind="table", rows=rows, aligns=aligns, html="", text="", flagged=False))
            continue
        if LI.match(l):
            h, i = parse_list(lines, i)
            txt = re.sub(r"<[^>]+>", " ", h)
            out.append(dict(kind="list", html=h, text=txt, flagged=bool(PERSONAL.search(txt)))); continue
        buf = []
        while i < len(lines) and not is_block_start(lines[i]):
            buf.append(lines[i].rstrip("\n")); i += 1
        if not buf:
            i += 1; continue
        raw = ""
        for b in buf:
            raw += (("<br>" if raw.endswith("  ") else " ") if raw else "") + b.strip() if False else ""
        joined = ""
        for k, b in enumerate(buf):
            if k: joined += "\n" if buf[k - 1].endswith("  ") else " "
            joined += b.strip()
        joined = neut(joined)
        fl = bool(PERSONAL.search(joined))
        if fl and LEAD.search(joined.strip()):
            joined = lead_neutral(joined); fl = bool(PERSONAL.search(joined))
        h = "<p>%s</p>" % inline(joined).replace("\n", "<br>")
        out.append(dict(kind="p", html=h, text=joined, flagged=fl))
        prev_text = joined
    return out

def finish_blocks(blocks, revision=False, prio=False, wrap=False, tabletype=None):
    """convert block list to html, handling flagged -> callout."""
    parts = []
    i = 0
    def htmlof(b):
        if b["kind"] == "table":
            pr = prio and len(b["rows"][0]) >= 2 and re.search(r"priority|importance", b["rows"][0][-1], re.I)
            return render_table(b["rows"], b["aligns"], revision=revision, prio=bool(pr))
        if b["kind"] == "h":
            tag = "h%d" % min(b["level"] + (0 if b["level"] >= 3 else 1), 4)
            return "<%s>%s</%s>" % (tag, inline(b["raw"]), tag)
        return b["html"]
    n = len(blocks)
    while i < n:
        b = blocks[i]
        if b["kind"] == "h" and b["flagged"] and not wrap:
            lv = b["level"]; j = i + 1; inner = []
            while j < n and not (blocks[j]["kind"] == "h" and blocks[j]["level"] <= lv):
                inner.append(htmlof(blocks[j])); j += 1
            parts.append('<aside class="callout tip" data-title="Connect to your experience"><p><strong>%s</strong></p>\n%s</aside>' % (inline(b["raw"]), "\n".join(inner)))
            i = j; continue
        if b["kind"] in ("p", "list", "quote") and b["flagged"] and not wrap and b["kind"] != "quote":
            inner = []
            j = i
            while j < n and blocks[j]["kind"] in ("p", "list") and blocks[j]["flagged"]:
                inner.append(blocks[j]["html"]); j += 1
            parts.append('<aside class="callout tip" data-title="Connect to your experience">%s</aside>' % "\n".join(inner))
            i = j; continue
        parts.append(htmlof(b)); i += 1
    return "\n".join(parts)


POST = [
 ('<p>You may have noticed this directory in a Django and FastAPI projects:</p>', None),
 ('in a Django and FastAPI projects:', 'in Django and FastAPI projects:'),
 ('<p>Considering an existing judicial ingestion requirements:</p>', '<p>For a judicial ingestion pipeline, consider:</p>'),
 ("Since you already have professional experience with Python, Django, FastAPI, asynchronous programming and large-scale data processing, we will approach Python from an <strong>intermediate-to-advanced interview perspective</strong>, while explaining the underlying concepts in simple language.",
  "This chapter approaches Python from an <strong>intermediate-to-advanced interview perspective</strong>, while explaining the underlying concepts in simple language. It assumes some prior experience with Python, Django, FastAPI, asynchronous programming and large-scale data processing."),
 ("Since you work with Django, FastAPI, multiple LLM integrations, document-processing pipelines and asynchronous services, you should understand",
  "For developers working with Django, FastAPI, multiple LLM integrations, document-processing pipelines and asynchronous services, it is important to understand"),
 ("We will cover Python OOP fundamentals,", "This chapter covers Python OOP fundamentals,"),
 ("It is directly related to your professional experience with asynchronous Claude API calls, AWS Bedrock retrieval, judicial data scraping, Redis Streams, FastAPI and large-scale document processing.",
  "It is directly related to asynchronous Claude API calls, AWS Bedrock retrieval, large-scale data scraping, Redis Streams, FastAPI and large-scale document processing."),
 ("We are now moving towards the <strong>data analysis and business intelligence portion of Python development</strong>.", "This chapter moves towards the <strong>data analysis and business intelligence portion of Python development</strong>."),
 ("<p>For your applications, use ordinary classes", "<p>In applications like these, use ordinary classes"),
 ("SOLID principles in your AI applications", "SOLID principles in AI applications"),
 ("Suggested clean architecture for your Interact application", "Suggested clean architecture for an LLM chat application"),
 ("<h3>Example: Interact session lifecycle</h3>", "<h3>Example: chat session lifecycle</h3>"),
 ("Designing your Interact Stop button", "Designing a Stop button for streaming responses"),
 ("<h3>Application to Interact tabular mode</h3>", "<h3>Application to a tabular document-question mode</h3>"),
 ("Considering an existing judicial data ingestion plans, a suitable", "For a judicial data ingestion workload, a suitable"),
 ("This is a proposed execution architecture based on your project requirements, not a claim that every mechanism is already implemented in your application.",
  "This is a proposed execution architecture based on typical project requirements, not a claim that every mechanism is already implemented in a given application."),
 ("For a judicial datasets containing millions of records,", "For judicial datasets containing millions of records,"),
 ("<p>For your pipeline, a suitable selection policy could be:</p>", "<p>For such a pipeline, a suitable selection policy could be:</p>"),
 ("<h3>Practical application to judicial pipeline</h3>", "<h3>Practical application to a judicial pipeline</h3>"),
]

# ---------------- chapter assembly -----------------
def next_sec(title, old=None):
    global SEC
    SEC += 1
    if old is not None: OLD2NEW[old] = SEC
    return '<h2 id="s%d-%d"><span class="sec-num">%d.%d</span> %s</h2>' % (CH, SEC, CH, SEC, title)

def qa_details(idp, num, label, text, level, ans_html):
    return ('<details class="qa" id="%s" data-level="%s"><summary><span class="q-num">%s</span><span class="q-text">%s</span></summary>'
            '<div class="ans">%s</div></details>' % (idp, level, label, text, ans_html))

def level_for(idx, total, q):
    r = idx / max(total, 1)
    if re.search(r"^How would you|design|production|trade-?off", q, re.I) and r > .4: return "Advanced"
    if r < .35: return "Beginner"
    if r < .75: return "Intermediate"
    return "Advanced"

TITLE_FIX = {}   # filled from TITLES json if present

def segments(lines):
    """split into top-level '# ' segments (fence-aware)"""
    segs = []; cur = None; infence = False
    pre = []
    for l in lines:
        if l.strip().startswith("```"): infence = not infence
        if not infence and re.match(r"^# ", l):
            cur = [l]; segs.append(cur)
        elif cur is None: pre.append(l)
        else: cur.append(l)
    return pre, segs

def split_h2(lines):
    """-> (intro_lines, [(heading, body_lines)])"""
    intro = []; secs = []; infence = False; cur = None
    for l in lines:
        if l.strip().startswith("```"): infence = not infence
        if not infence and l.startswith("## "):
            cur = (l[3:].strip(), []); secs.append(cur)
        elif cur is None: intro.append(l)
        else: cur[1].append(l)
    return intro, secs

def convert(n, srcdir, outdir):
    global CH, SEC, OLD2NEW
    CH = n; SEC = 0; OLD2NEW = {}
    lines = open(os.path.join(srcdir, "section-%02d.md" % n), encoding="utf-8").read().split("\n")
    # cut footer
    idx = next(k for k, l in enumerate(lines) if l.startswith("# Preparation Progress"))
    footer = lines[idx:]
    lines = lines[:idx]
    nxt = []
    for l in footer:
        mm = re.match(r"^- (.*?)\.?$", l)
        if mm: nxt.append(mm.group(1))
    pre, segs = segments(lines)
    html_parts = []
    gl_cands = []
    # title line is segs[0] "# Topic N" or "# Phase"
    for s in segs:
        head = s[0]; body = s[1:]
        if re.match(r"^# (Phase|Topic)", head):
            # intro text
            blocks = render_blocks(body)
            intro = []
            first = True
            for b in blocks:
                if first and b["kind"] == "p" and re.search(r"interview|target role|job", b["text"], re.I):
                    intro.append('<aside class="callout tip" data-title="Target role">%s</aside>' % b["html"]); first = False
                    continue
                first = False
                intro.append(finish_blocks([b]))
            html_parts.append("\n".join(intro))
            continue
        m = re.match(r"^# Part ([A-Z]+):?\s*[—-]?\s*(.*)$", head)
        title = m.group(2).strip() if m else head[2:].strip()
        label = m.group(1) if m else None
        if m:
            html_parts.append('<div class="ch-part" id="c%d-p%s"><span class="ch-part-label">Part %s</span> %s</div>' % (n, label.lower(), label, inline(title)))
        low = title.lower()
        text = "\n".join(body)
        if m and re.search(r"relating|explain your professional|your existing", low):
            nt = "Connecting this chapter to real projects"
            html_parts[-1] = '<div class="ch-part" id="c%d-p%s"><span class="ch-part-label">Part %s</span> %s</div>' % (n, label.lower(), label, nt)
            html_parts.append(next_sec(nt))
            blocks = render_blocks(body)
            for b in blocks:
                if b["kind"] == "table":
                    b["rows"][0][0] = re.sub(r"(?i)your (existing )?(work|experience|professional experience)", "Project area", b["rows"][0][0])
                if b["kind"] == "h":
                    b["raw"] = re.sub(r"(?i)how to explain your (.*?)( during the interview)?$", r"How to explain \1", b["raw"])
            inner = finish_blocks(blocks, wrap=True)
            html_parts.append('<aside class="callout tip" data-title="Connect to your experience">\n%s\n</aside>' % inner)
            continue
        if re.search(r"^\|\s*Question\s*\|", text, re.M) and m:
            html_parts.append(next_sec("Interview questions and answers"))
            html_parts.append('<div class="qa-toolbar"></div>\n')
            rows = [split_row(l) for l in body if l.lstrip().startswith("|") and not TBLSEP.match(l)][1:]
            for k, r in enumerate(rows, 1):
                q = re.sub(r"^\*\*\d+\.\s*(.*?)\*\*$", r"\1", r[0].strip())
                a = r[1]
                html_parts.append(qa_details("q%d-%d" % (n, k), k, "Q%d" % k, inline(q), level_for(k - 1, len(rows), q), "<p>%s</p>" % inline(a)))
            extra = [l for l in body if not l.lstrip().startswith("|")]
            if "".join(extra).strip():
                html_parts.append(finish_blocks(render_blocks(extra)))
            continue
        if m and re.search(r"scenario", low) and re.search(r"^## Scenario", text, re.M):
            intro, secs = split_h2(body)
            html_parts.append(next_sec("Scenario-based interview questions"))
            html_parts.append('<div class="qa-toolbar"></div>\n')
            if "".join(intro).strip(): html_parts.append(finish_blocks(render_blocks(intro)))
            for k, (h, b) in enumerate(secs, 1):
                q = re.sub(r"^Scenario \d+:\s*", "", h)
                ans = finish_blocks(render_blocks(b), wrap=True)
                html_parts.append(qa_details("q%d-s%d" % (n, k), k, "S%d" % k, inline(q), "Scenario-based", ans))
            continue
        if m and re.search(r"^## Question", text, re.M):
            intro, secs = split_h2(body)
            kind = "t" if re.search(r"tricky|output", low) else "c"
            nt = "Tricky output-based questions" if kind == "t" else "Practical coding interview questions"
            html_parts.append(next_sec(nt))
            html_parts.append('<div class="qa-toolbar"></div>\n')
            if "".join(intro).strip(): html_parts.append(finish_blocks(render_blocks(intro)))
            for k, (h, b) in enumerate(secs, 1):
                q = re.sub(r"^Question \d+:\s*", "", h)
                ans = finish_blocks(render_blocks(b), wrap=True)
                html_parts.append(qa_details("q%d-%s%d" % (n, kind, k), k, "Q%d" % k, inline(q), "Coding", ans))
            continue
        # cheat sheet / priorities / takeaway / normal part
        if not m:
            if re.search(r"cheat sheet", low):
                html_parts.append('<div class="ch-part" id="c%d-prev"><span class="ch-part-label">Review</span> Revision and priorities</div>' % n)
                html_parts.append(next_sec("Revision cheat sheet"))
                blocks = render_blocks(body)
                for b in blocks:
                    if b["kind"] == "h": b["level"] = 3
                    if b["kind"] == "table":
                        for r in b["rows"][1:]:
                            gl_cands.append(r)
                html_parts.append(finish_blocks(blocks, revision=True, wrap=True))
                continue
            if re.search(r"prioriti", low):
                html_parts.append(next_sec("Interview preparation priorities"))
                intro, secs = split_h2(body)
                html_parts.append(finish_blocks(render_blocks(intro), prio=True, wrap=True))
                for h, b in secs:
                    if re.search(r"takeaway", h, re.I):
                        html_parts.append(next_sec("The most important takeaway"))
                        html_parts.append(finish_blocks(render_blocks(b), wrap=True))
                    else:
                        html_parts.append("<h3>%s</h3>" % inline(h))
                        html_parts.append(finish_blocks(render_blocks(b), prio=True, wrap=True))
                continue
            if re.search(r"takeaway", low):
                html_parts.append(next_sec("The most important takeaway"))
                html_parts.append(finish_blocks(render_blocks(body), wrap=True))
                continue
        # normal part
        intro, secs = split_h2(body)
        if "".join(intro).strip():
            html_parts.append(finish_blocks(render_blocks(intro)))
        for h, b in secs:
            mm = re.match(r"^(\d+)\.(\d+)\s+(.*)$", h)
            if mm:
                t = TITLE_FIX.get((n, int(mm.group(2))), mm.group(3))
                html_parts.append(next_sec(inline(t), old=int(mm.group(2))))
            else:
                html_parts.append(next_sec(inline(h)))
            html_parts.append(finish_blocks(render_blocks(b)))
    out = "\n".join(p for p in html_parts if p.strip()) + "\n"
    for a, b in POST:
        if b is None:
            out = out.replace('<aside class="callout tip" data-title="Connect to your experience">' + a + '</aside>', a)
        else:
            out = out.replace(a, b)
    # ch18: remap textual numbered references
    if OLD2NEW and any(k != v for k, v in OLD2NEW.items()):
        out = re.sub(r"\b%d\.(\d+)\b" % n, lambda mo: "%d.%d" % (n, OLD2NEW.get(int(mo.group(1)), int(mo.group(1)))) if int(mo.group(1)) in OLD2NEW and mo.group(0) else mo.group(0), out)
    return out, nxt, gl_cands

def split_files(out, n, outdir, nfiles):
    # split on top-level boundaries: lines starting with <h2 or <div class="ch-part"
    lines = out.split("\n")
    bounds = [k for k, l in enumerate(lines) if l.startswith("<h2 ") or l.startswith('<div class="ch-part"')]
    # merge ch-part + following h2 as one boundary
    bs = []
    for k in bounds:
        if bs and lines[bs[-1]].startswith('<div class="ch-part"') and k == bs[-1] + 1 or (bs and lines[bs[-1]].startswith('<div class="ch-part"') and all(not x.strip() for x in lines[bs[-1] + 1:k])):
            continue
        bs.append(k)
    total = len(out)
    target = total / nfiles
    cuts = []; acc = 0
    for bi, k in enumerate(bs):
        pos = sum(len(x) + 1 for x in lines[:k])
        if len(cuts) < nfiles - 1 and pos >= target * (len(cuts) + 1) - target * 0.15:
            cuts.append(k)
    pieces = []; prev = 0
    for c in cuts + [len(lines)]:
        pieces.append("\n".join(lines[prev:c]).strip("\n") + "\n"); prev = c
    for idx, p in enumerate(pieces):
        fn = os.path.join(outdir, "ch%02d-%s.html" % (n, "abcd"[idx]))
        open(fn, "w", encoding="utf-8", newline="\n").write(p)
    return len(pieces)

if __name__ == "__main__":
    chs = [int(x) for x in sys.argv[1:]] or list(range(18, 25))
    meta = {}
    for n in chs:
        out, nxt, gl = convert(n, os.path.join(ROOT, "sources"), None)
        sz = len(out)
        nf = 3 if sz > 120000 else (3 if sz > 70000 else 2)
        if sz > 220000: nf = 4
        k = split_files(out, n, os.path.join(ROOT, "content", "chapters"), nf)
        print(n, "chars", sz, "files", k, "sections", SEC)
        os.makedirs(os.path.join(ROOT, "tools", "_tmp"), exist_ok=True)
        json.dump({"next": nxt, "cheat": gl}, open(os.path.join(ROOT, "tools", "_tmp", "ch%02d.json" % n), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
