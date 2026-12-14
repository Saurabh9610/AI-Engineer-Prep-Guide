#!/usr/bin/env python3
"""Convert sources/section-NN.md (Topic N) into content/chapters/chNN-*.html (+ glossary/technologies/meta)."""
import re, sys, json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from md2ch_C_data import INTRO, TITLE_FIX, REWRITES, TECH

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

# ---------------- inline ----------------
def tex_fix(s):
    s = re.sub(r'(?<=\d),(?=\d)', '{,}', s)
    s = s.replace('₹', '\\text{₹}')
    s = re.sub(r'<', r'\\lt ', s)
    s = s.replace('&', '&amp;')
    return s

def inline(s, ch):
    store = []
    def keep(h):
        store.append(h); return '\x00%d\x00' % (len(store) - 1)
    s = re.sub(r'(``)(.+?)\1|`([^`]+)`', lambda m: keep('<code>' + esc(m.group(2) or m.group(3)) + '</code>'), s)
    s = re.sub(r'\\\((.+?)\\\)', lambda m: keep('<tex>' + tex_fix(m.group(1)) + '</tex>'), s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', lambda m: keep('<a class="src" href="%s" target="_blank" rel="noopener">%s</a>' % (m.group(2), esc(m.group(1)))), s)
    for a, b in REWRITES:
        s = a.sub(b, s)
    s = re.sub(r'(^|[.!?:]\s+|\*\*)(the target role|the (?:web|legal) application|a document-analysis|a local offline LLM application|a legal technology|a judicial|a typical|a proposed)', lambda m: m.group(1) + m.group(2)[0].upper() + m.group(2)[1:], s)
    s = esc(s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\*\w])\*(?!\s)([^*]+?)(?<!\s)\*(?![\*\w])', r'<em>\1</em>', s)
    s = re.sub(r'\bTopics (\d+) and (\d+)\b', r'<a class="xref" href="#ch\1">Chapter \1</a> and <a class="xref" href="#ch\2">Chapter \2</a>', s)
    s = re.sub(r'\bTopic (\d+)\b', r'<a class="xref" href="#ch\1">Chapter \1</a>', s)
    s = re.sub(r'\b([Tt])his topic\b', lambda m: m.group(1) + 'his chapter', s)
    s = re.sub(r'\b([Tt])his lesson\b', lambda m: m.group(1) + 'his chapter', s)
    s = re.sub(r'\x00(\d+)\x00', lambda m: store[int(m.group(1))], s)
    return s

# ---------------- tables ----------------
def split_row(line):
    line = line.strip()
    if line.startswith('|'): line = line[1:]
    if line.endswith('|') and not line.endswith('\\|'): line = line[:-1]
    cells, cur, tick = [], '', False
    i = 0
    while i < len(line):
        c = line[i]
        if c == '`': tick = not tick
        if c == '\\' and i + 1 < len(line) and line[i + 1] == '|':
            cur += '|'; i += 2; continue
        if c == '|' and not tick:
            cells.append(cur.strip()); cur = ''
        else: cur += c
        i += 1
    cells.append(cur.strip())
    return cells

def cell_html(c, ch):
    parts = re.split(r'<br\s*/?>', c)
    return '<br>'.join(inline(p, ch) for p in parts)

def table_html(lines, ch, kind=None):
    rows = [split_row(l) for l in lines]
    head, sep, body = rows[0], rows[1], rows[2:]
    al = [('r' if x.strip().endswith(':') and not x.strip().startswith(':') else '') for x in sep]
    n = len(head)
    h = '<div class="tbl%s"><table><thead><tr>' % (' revision-block' if kind == 'cheat' else '')
    for i, c in enumerate(head):
        h += '<th%s>%s</th>' % (' class="num"' if al[i] == 'r' else '', inline(c, ch))
    h += '</tr></thead>\n<tbody>\n'
    for r in body:
        h += '<tr>'
        for i in range(n):
            c = r[i] if i < len(r) else ''
            cls = ''
            if al[i] == 'r': cls = ' class="num"'
            elif c in ('Yes', 'No'): cls = ' class="%s"' % ('ok' if c == 'Yes' else 'no')
            if kind == 'prio' and i == 1 and c:
                inner = '<span class="prio" data-p="%s">%s</span>' % (esc(c), esc(c))
            else: inner = cell_html(c, ch)
            h += '<td%s>%s</td>' % (cls, inner)
        h += '</tr>\n'
    return h + '</tbody></table></div>'

# ---------------- code ----------------
LANG = {'python': 'python', 'py': 'python', 'sql': 'sql', 'json': 'json', 'bash': 'bash', 'shell': 'bash', 'sh': 'bash',
        'http': 'http', 'yaml': 'yaml', 'yml': 'yaml', 'js': 'js', 'javascript': 'js', 'ts': 'ts', 'typescript': 'ts',
        'env': 'env', 'text': 'text', '': 'text', 'output': 'output', 'error': 'error'}
BOX = set('│├└┌┐┘┬┴┼─↓→←↑▼▲╔╗╚╝║═')

def code_html(lang, code, ctx=''):
    dl = LANG.get(lang, 'text')
    if dl == 'text': code = code.replace('LEGALOS', 'WEB APP').replace('LegalOS', 'Web App')
    body = esc(code)
    if dl == 'text' and any(c in BOX for c in code):
        lines = [l for l in code.split('\n') if l.strip()]
        arrows = [l for l in lines if l.strip() == '↓']
        items = [l.strip() for l in lines if l.strip() != '↓']
        simple = (arrows and len(items) == len(arrows) + 1 and all(lines[i].strip() == '↓' for i in range(1, len(lines), 2))
                  and not any(c in BOX for l in items for c in l) and len(items) >= 3)
        if simple:
            li = ''.join('<li>%s</li>' % esc(x) for x in items)
            return '<figure class="fig">\n<ol class="flow">%s</ol>\n</figure>' % li
        return '<figure class="fig">\n<pre class="code" data-lang="text"><code>%s</code></pre>\n</figure>' % body
    extra = ''
    if dl == 'bash' and not re.search(r'#!/|\bdef |^\s*(if|for|while)\b', code, re.M): extra = ' data-kind="terminal"'
    return '<pre class="code" data-lang="%s"%s><code>%s</code></pre>' % (dl, extra, body)

# ---------------- blocks ----------------
LIST_RE = re.compile(r'^(\s*)([-*]|\d+\.)\s+(.*)$')

def render_list(items, ch):
    # items: list of (indent, ordered, number, text, [extra lines])
    out = []
    def build(idx, indent):
        ordered = items[idx][1]
        tag = 'ol' if ordered else 'ul'
        start = items[idx][2]
        s = '<%s%s>' % (tag, (' start="%d"' % start) if ordered and start != 1 else '')
        while idx < len(items) and items[idx][0] >= indent:
            it = items[idx]
            if it[0] > indent:
                # nested list
                inner, idx = build(idx, it[0])
                s = s[:-5] + inner + '</li>' if s.endswith('</li>') else s + '<li>' + inner + '</li>'
                continue
            s += '<li>' + inline(' '.join([it[3]] + it[4]), ch) + '</li>'
            idx += 1
        return s + '</%s>' % tag, idx
    html_, idx = build(0, items[0][0])
    return html_

def render_blocks(lines, ch, mode=None, state=None):
    out = []
    i, n = 0, len(lines)
    para = []
    def flush():
        nonlocal para
        if para:
            txt = ' '.join(p.strip() for p in para)
            out.append('<p>%s</p>' % inline(txt, ch))
            para = []
    while i < n:
        l = lines[i]
        s = l.strip()
        if s.startswith('```'):
            flush()
            lang = s[3:].strip().lower()
            j = i + 1; buf = []
            while j < n and not lines[j].strip().startswith('```'):
                buf.append(lines[j]); j += 1
            ch_ = code_html(lang, '\n'.join(buf).strip('\n'))
            if LANG.get(lang, 'text') == 'text' and out and re.search(r'(result|output|response|sample|returns|returned)[^<]{0,40}:</p>$', out[-1], re.I) and 'class="fig"' not in ch_:
                ch_ = ch_.replace('data-lang="text"', 'data-lang="output"', 1)
            out.append(ch_)
            i = j + 1; continue
        if s.startswith('\\['):
            flush()
            buf = [s[2:]]
            j = i
            if '\\]' in s[2:]:
                buf = [s[2:s.rindex('\\]')]]
            else:
                j = i + 1
                while j < n and '\\]' not in lines[j]:
                    buf.append(lines[j]); j += 1
                buf.append(lines[j].split('\\]')[0])
            t = '\n'.join(x for x in buf if x.strip())
            out.append('<tex-block>%s</tex-block>' % tex_fix(t.strip()))
            i = j + 1; continue
        if s == '' or re.fullmatch(r'-{3,}', s):
            flush(); i += 1; continue
        if s.startswith('|') and i + 1 < n and re.match(r'^\s*\|[\s:\-|]+\|\s*$', lines[i + 1]):
            flush()
            j = i
            while j < n and lines[j].strip().startswith('|'): j += 1
            out.append(table_html(lines[i:j], ch, (state or {}).get('tkind')))
            i = j; continue
        m = re.match(r'^(#{3,4})\s+(.*)$', s)
        if m:
            flush()
            t = TITLE_FIX.get(m.group(2), m.group(2))
            out.append('<h%d>%s</h%d>' % (len(m.group(1)), inline(t, ch), len(m.group(1))))
            i += 1; continue
        if s.startswith('>'):
            flush()
            j = i; buf = []
            while j < n and lines[j].strip().startswith('>'):
                buf.append(re.sub(r'^\s*> ?', '', lines[j])); j += 1
            inner = render_blocks(buf, ch)
            plain = re.match(r'\s*<p>(November revenue|Summarize this)', inner)
            out.append('<blockquote%s>%s</blockquote>' % ('' if plain else ' class="sample"', inner))
            i = j; continue
        m = LIST_RE.match(l)
        if m and not re.match(r'^\*\*', s):
            flush()
            items = []
            j = i
            while j < n:
                mm = LIST_RE.match(lines[j])
                if mm and not lines[j].strip().startswith('**'):
                    ind = len(mm.group(1).replace('\t', '    '))
                    ordered = mm.group(2)[0].isdigit()
                    items.append([ind, ordered, int(mm.group(2)[:-1]) if ordered else 1, mm.group(3), []])
                    j += 1
                elif lines[j].strip() and lines[j].startswith(' ') and items and not lines[j].strip().startswith('```'):
                    items[-1][4].append(lines[j].strip()); j += 1
                elif lines[j].strip() == '' and j + 1 < n and LIST_RE.match(lines[j + 1]) and not lines[j+1].strip().startswith('**') and (items[-1][1] == LIST_RE.match(lines[j+1]).group(2)[0].isdigit() or len(LIST_RE.match(lines[j+1]).group(1)) > 0):
                    j += 1
                else: break
            # normalise indents
            base = min(it[0] for it in items)
            for it in items: it[0] -= base
            out.append(render_list(items, ch))
            i = j; continue
        if re.match(r'^\*\*Interviewer:\*\*', s):
            flush(); out.append('<p>%s</p>' % inline(s, ch)); i += 1; continue
        if re.match(r'^\*\*Suggested answer:?\*\*:?$', s):
            flush(); i += 1; continue
        para.append(l); i += 1
    flush()
    return '\n'.join(out)

# ---------------- level heuristic ----------------
def level_of(q, ans, idx, total):
    ql = q.lower(); f = idx / max(total, 1)
    lvl = 0 if f <= 0.4 else 1 if f <= 0.8 else 2
    if re.search(r'\b(design|architect|scal|production|trade-?off|prevent|optimi[sz]e|secure|security|internals?|guarantee|exactly-once|consisten|deadlock|isolation|race|distributed|concurren|backpressure|integrat)', ql): lvl = 2
    elif re.search(r' vs\.? |difference|versus|\bwhy\b|\bhow\b|\bshould\b|\bwould\b|\bcompare', ql): lvl = max(lvl, 1)
    return ['Beginner', 'Intermediate', 'Advanced'][lvl]

def qa_details(qid, num, level, q, ans_html):
    return ('<details class="qa" id="%s" data-level="%s"><summary><span class="q-num">%s</span><span class="q-text">%s</span></summary>'
            '<div class="ans">%s</div></details>') % (qid, level, num, q, ans_html)

# ---------------- chapter ----------------
def split_top(lines):
    segs, cur, fence = [], None, False
    for l in lines:
        if l.strip().startswith('```'): fence = not fence
        if not fence and re.match(r'^# \S', l):
            cur = [l]; segs.append(cur)
        elif cur is None:
            cur = [l]; segs.append(cur)   # preamble (before any heading)
        else: cur.append(l)
    return segs

def split_h2(lines):
    """split into [(heading_or_None, body_lines)] on '## ' outside fences"""
    res, cur, fence = [], (None, []), False
    for l in lines:
        if l.strip().startswith('```'): fence = not fence
        if not fence and l.startswith('## '):
            res.append(cur); cur = (l[3:].strip(), [])
        else: cur[1].append(l)
    res.append(cur)
    return [r for r in res if r[0] is not None or any(x.strip() for x in r[1])]

def convert(n):
    src = open(os.path.join(ROOT, 'sources', 'section-%d.md' % n), encoding='utf-8').read()
    src = src.replace('This may or may not be related to the current task.', '')
    lines = src.split('\n')
    blocks = []   # (html, boundary)
    sec = {'cur': 0}
    sections = []  # (id, title, text)
    qa_rows = []   # (q, a)
    cheat_rows = []
    next_planned = []
    counters = {'q': 0, 's': 0, 'c': 0}
    def add(h, boundary=False): blocks.append((h, boundary))
    def h2(num, title, sid=None):
        sid = sid or 's%d-%d' % (n, num)
        sections.append([sid, title, ''])
        add('<h2 id="%s"><span class="sec-num">%d.%d</span> %s</h2>' % (sid, n, num, inline(title, n)), True)
    def synth(title):
        sec['cur'] += 1
        h2(sec['cur'], title)
    for seg in split_top(lines):
        head = seg[0]
        body = seg[1:]
        m = re.match(r'^# (.*)$', head)
        title = m.group(1).strip() if m else None
        if title is None:
            continue
        if re.match(r'Topic \d+:', title):
            intro = [x for x in body]
            add(INTRO[n]); continue
        mode = 'normal'; part = re.match(r'Part ([A-Z]+): (.*)$', title)
        if part:
            pt = TITLE_FIX.get(part.group(2), part.group(2))
            add('\n<div class="ch-part" id="c%d-p%s"><span class="ch-part-label">Part %s</span> %s</div>\n' % (n, part.group(1).lower(), part.group(1), inline(pt, n)), True)
            low = part.group(2).lower()
            if 'scenario-based' in low: mode = 'scen'
            elif 'coding interview' in low: mode = 'coding'
            elif 'important' in low and 'questions and answers' in low: mode = 'qa'
            elif re.search(r'relat|how to explain|professional experience|existing projects', low):
                mode = 'exp'
                blocks[-1] = (blocks[-1][0].replace(inline(pt, n), 'Relating this chapter to practical experience'), True)
        elif title.startswith('How to Relate'): mode = 'exp'
        elif title.startswith('Revision Cheat'): mode = 'cheat'
        elif title.startswith('What Should You Prioritize'): mode = 'prio'
        elif title.startswith('The Most Important Takeaway'): mode = 'take'
        elif title.startswith('Preparation Progress'): continue
        elif title.startswith('Next:'):
            for l in body:
                if l.startswith('|') and not re.match(r'^\|\s*(Upcoming|-)', l):
                    c = split_row(l)[0]
                    if c: next_planned.append(re.sub(r'`', '', c))
            continue
        else:
            add('\n<h2>%s</h2>' % inline(title, n))
        state = {}
        if mode == 'qa':
            synth('Interview questions and answers')
            add('<div class="qa-toolbar"></div>\n')
            rows = [split_row(l) for l in body if l.startswith('|')][2:]
            total = len(rows)
            for k, r in enumerate(rows, 1):
                q = re.sub(r'^\*\*|\*\*$', '', r[0]); q = re.sub(r'^\d+\.\s*', '', q).strip().rstrip('*').strip()
                a = r[1]
                qa_rows.append((q, a, sec['cur']))
                paras = ''.join('<p>%s</p>' % inline(p, n) for p in re.split(r'<br\s*/?>', a))
                add(qa_details('q%d-%d' % (n, k), 'Q%d' % k, level_of(q, a, k, total), inline(q, n), paras) + '\n')
            continue
        if mode in ('scen', 'coding'):
            synth('Scenario-based interview questions' if mode == 'scen' else 'Practical coding interview questions')
            add('<div class="qa-toolbar"></div>\n')
            for hd, b in split_h2(body):
                if hd is None: continue
                mm = re.match(r'(Scenario|Question) (\d+):\s*(.*)$', hd)
                if not mm:
                    add('<h3>%s</h3>' % inline(hd, n)); add(render_blocks(b, n)); continue
                k = int(mm.group(2)); t = TITLE_FIX.get(mm.group(3), mm.group(3))
                if mode == 'scen':
                    add(qa_details('q%d-s%d' % (n, k), 'S%d' % k, 'Scenario-based', inline(t, n), render_blocks(b, n)) + '\n')
                else:
                    add(qa_details('q%d-c%d' % (n, k), 'C%d' % k, 'Coding', inline(t, n), render_blocks(b, n)) + '\n')
            continue
        if mode == 'exp':
            synth('Relating this chapter to practical experience')
            first = True
            for hd, b in split_h2(body):
                if hd is not None: add('<h3>%s</h3>' % inline(TITLE_FIX.get(hd, hd), n))
                h = render_blocks(b, n, state=state)
                if first:
                    first = False
                    mp_ = re.match(r'\s*<p>(.*?)</p>\n?(.*)$', h, re.S)
                    if mp_ and not h.lstrip().startswith('<div'):
                        h = '<aside class="callout tip" data-title="Connect to your experience"><p>%s</p></aside>\n%s' % (mp_.group(1), mp_.group(2))
                    else:
                        h = '<aside class="callout tip" data-title="Connect to your experience"><p>Hands-on project work provides concrete examples of the concepts in this chapter. Use the mapping below to connect your own experience to them.</p></aside>\n' + h
                add(h)
            continue
        if mode == 'cheat':
            synth('Revision cheat sheet'); state['tkind'] = 'cheat'
            for l in body:
                pass
            rows = [split_row(l) for l in body if l.startswith('|')][2:]
            cheat_rows += [(r[0], r[1]) for r in rows if len(r) > 1]
            add(render_blocks(body, n, state=state)); continue
        if mode == 'prio':
            synth('Interview preparation priorities'); state['tkind'] = 'prio'
            add(render_blocks(body, n, state=state)); continue
        if mode == 'take':
            synth('The most important takeaway')
            h = render_blocks(body, n, state=state)
            h = re.sub(r'<p><strong>(.*?)</strong></p>', r'<aside class="callout remember"><p>\1</p></aside>', h)
            add(h); continue
        # normal part: split on ## numbered
        for hd, b in split_h2(body):
            if hd is not None:
                mm = re.match(r'(\d+)\.(\d+)\s+(.*)$', hd)
                if mm:
                    sec['cur'] = int(mm.group(2))
                    t = TITLE_FIX.get(mm.group(3), mm.group(3))
                    h2(sec['cur'], t)
                else:
                    add('<h3>%s</h3>' % inline(TITLE_FIX.get(hd, hd), n))
            h = render_blocks(b, n, state=state)
            if sections and hd is not None: sections[-1][2] += ' ' + ' '.join(b)
            elif sections: sections[-1][2] += ' ' + ' '.join(b)
            add(h)
    return blocks, sections, qa_rows, cheat_rows, next_planned

def write_files(n, blocks):
    # split into k files at boundaries
    total = sum(len(h) for h, _ in blocks)
    k = max(2, min(4, -(-total // 50000)))
    target = total / k
    files, cur, size = [], [], 0
    for h, b in blocks:
        if b and size >= target * 0.95 and len(files) < k - 1:
            files.append(cur); cur, size = [], 0
        cur.append(h); size += len(h)
    files.append(cur)
    d = os.path.join(ROOT, 'content', 'chapters')
    for f in os.listdir(d):
        if re.match(r'ch%02d-[a-z]\.html$' % n, f): os.remove(os.path.join(d, f))
    for idx, parts in enumerate(files):
        name = 'ch%02d-%s.html' % (n, 'abcd'[idx])
        open(os.path.join(d, name), 'w', encoding='utf-8', newline='\n').write('\n'.join(parts).strip('\n') + '\n')
    return [len(''.join(p)) for p in files]

def find_ref(n, term, sections, default):
    vs = [term.lower(), term.lower().replace('-', ' '), term.lower().replace(' ', '-'), term.lower().rstrip('s')]
    for v in vs:
        for sid, title, text in sections:
            if v in title.lower(): return sid
    for v in vs:
        for sid, title, text in sections:
            if v in text.lower(): return sid
    return default

def glossary(n, qa_rows, cheat_rows, sections):
    out, seen = [], set()
    qa_sid = 's%d-%d' % (n, qa_rows[0][2]) if qa_rows else 's%d-1' % n
    for q, a, _ in qa_rows:
        m = re.match(r'What (?:is|are) (?:a |an |the )?(.+?)\?$', q)
        if not m: continue
        term = m.group(1).strip()
        if len(term) > 45 or term.lower() in seen or ' vs' in term: continue
        seen.add(term.lower())
        a2 = re.sub(r'`', '', a)
        out.append({'term': term, 'aliases': [], 'def': a2, 'ref': find_ref(n, term, sections, qa_sid),
                    'cs': bool(re.fullmatch(r'[A-Z][A-Z0-9]{1,6}', term))})
    for t, r in cheat_rows:
        t = re.sub(r'[`*]', '', t).strip()
        if t.lower() in seen or len(t) < 3: continue
        if not (re.search(r'[A-Z].*[A-Z]', t) or re.search(r'\d', t)) or len(r.split()) < 3: continue
        seen.add(t.lower())
        out.append({'term': t, 'aliases': [], 'def': re.sub(r'`', '', r).rstrip('.') + '.', 'ref': find_ref(n, t, sections, qa_sid),
                    'cs': bool(re.fullmatch(r'[A-Z][A-Z0-9]{1,6}', t))})
    return out

def technologies(n):
    src = open(os.path.join(ROOT, 'sources', 'section-%d.md' % n), encoding='utf-8').read()
    out = []
    for name, desc, cat, pat in TECH:
        if re.search(pat, src): out.append({'name': name, 'desc': desc, 'cat': cat})
    return out

if __name__ == '__main__':
    meta = {}
    nums = [int(a) for a in sys.argv[1:]] or list(range(25, 32))
    mp = os.path.join(ROOT, 'content', '_meta', 'C.json')
    if os.path.exists(mp): meta = json.load(open(mp, encoding='utf-8'))
    from md2ch_C_data import LEDE
    for n in nums:
        blocks, sections, qa_rows, cheat_rows, nxt = convert(n)
        sizes = write_files(n, blocks)
        g = glossary(n, qa_rows, cheat_rows, sections)
        json.dump(g, open(os.path.join(ROOT, 'content', 'glossary', 'ch%02d.json' % n), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        json.dump(technologies(n), open(os.path.join(ROOT, 'content', 'technologies', 'ch%02d.json' % n), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        meta[str(n)] = {'lede': LEDE[n], 'next_planned': nxt}
        print(n, 'files', sizes, 'sections', len(sections), 'qa', len(qa_rows), 'gloss', len(g), 'tech', len(technologies(n)))
    json.dump(meta, open(mp, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
