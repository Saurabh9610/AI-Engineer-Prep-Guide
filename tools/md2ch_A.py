# -*- coding: utf-8 -*-
"""Convert sources/section-NN.md -> content/chapters/chNN-{a,b,c}.html (see CONVENTIONS.md)."""
import re, sys, json, os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# ---------- personal-reference neutralisation (applied to raw markdown) ----------
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from md2ch_A_repl import LIT, RE as REPL
PART_TITLE_OVERRIDE = [
    (r"Relating This Topic to Your (Existing|Professional) Experience", "Connecting this chapter to your experience"),
    (r"How to Explain Your Experience in the Interview", "Connecting this chapter to your experience"),
    (r"How to Explain OfflineLM in Your Interview", "Connecting this chapter to your experience"),
]

def esc(s): return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def tex_fix(s):
    s = s.strip()
    s = re.sub(r'(?<![\d,])\d{1,3}(?:,\d{2,3})*,\d{3}(?![\d,])(?!\d)', lambda m: m.group(0).replace(',', '{,}'), s)
    s = s.replace('<', r'\lt ').replace('>', r'\gt ')
    return s

def inline(s, ph=None):
    store = []
    def keep(h):
        store.append(h); return '\x00%d\x00' % (len(store) - 1)
    s = re.sub(r'`([^`]+)`', lambda m: keep('<code>' + esc(m.group(1)) + '</code>'), s)
    s = re.sub(r'\\\((.+?)\\\)', lambda m: keep('<tex>' + tex_fix(m.group(1)) + '</tex>'), s)
    s = esc(s)
    s = re.sub(r'\[([^\]]+)\]\((https?://[^)\s]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', s)
    s = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
    s = re.sub(r'(?<![\w*])\*(?!\s)([^*]+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', s)
    s = re.sub(r'\bTopics (\d+) and (\d+)\b', r'Chapters <a class="xref" href="#ch\1">\1</a> and <a class="xref" href="#ch\2">\2</a>', s)
    s = re.sub(r'\bTopic (\d+)\b', r'<a class="xref" href="#ch\1">Chapter \1</a>', s)
    s = re.sub(r'\x00(\d+)\x00', lambda m: store[int(m.group(1))], s)
    return s

# ---------- block parser ----------
def parse_blocks(lines):
    B = []; i = 0; n = len(lines)
    def is_special(l):
        s = l.strip()
        return (l.startswith('#') or l.startswith('```') or s.startswith('|') or s.startswith('>') or s == '\\['
                or re.match(r'^(\s*)([-*]|\d+\.)\s+', l) or re.match(r'^-{3,}$', s))
    while i < n:
        l = lines[i]; s = l.strip()
        if not s: i += 1; continue
        if l.startswith('```'):
            lang = l[3:].strip(); i += 1; buf = []
            while i < n and not lines[i].startswith('```'): buf.append(lines[i]); i += 1
            i += 1; B.append(('code', lang, '\n'.join(buf))); continue
        if re.match(r'^-{3,}$', s): i += 1; continue
        m = re.match(r'^(#{1,6})\s+(.*)$', l)
        if m: B.append(('h', len(m.group(1)), m.group(2).strip())); i += 1; continue
        if s == '\\[':
            i += 1; buf = []
            while i < n and lines[i].strip() != '\\]': buf.append(lines[i]); i += 1
            i += 1; B.append(('tex', '\n'.join(buf))); continue
        m = re.match(r'^\\\[(.+)\\\]$', s)
        if m: B.append(('tex', m.group(1))); i += 1; continue
        if s.startswith('|'):
            rows = []
            while i < n and lines[i].strip().startswith('|'): rows.append(lines[i].strip()); i += 1
            B.append(('table', rows)); continue
        if s.startswith('>'):
            buf = []
            while i < n and lines[i].strip().startswith('>'): buf.append(re.sub(r'^\s*>\s?', '', lines[i])); i += 1
            B.append(('quote', buf)); continue
        m = re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)$', l)
        if m:
            ordered = m.group(2)[0].isdigit(); items = []
            while i < n:
                mm = re.match(r'^(\s*)([-*]|\d+\.)\s+(.*)$', lines[i])
                if mm: items.append([len(mm.group(1)), mm.group(3)]); i += 1
                elif lines[i].strip() and lines[i].startswith('  ') and items and not is_special(lines[i]):
                    items[-1][1] += ' ' + lines[i].strip(); i += 1
                else: break
            B.append(('list', ordered, items)); continue
        buf = [s]; i += 1
        while i < n and lines[i].strip() and not is_special(lines[i]): buf.append(lines[i].strip()); i += 1
        B.append(('p', ' '.join(buf)))
    return B

# ---------- renderers ----------
def split_row(r):
    r = r.strip()
    if r.startswith('|'): r = r[1:]
    if r.endswith('|') and not r.endswith('\\|'): r = r[:-1]
    cells = []; cur = ''; inc = False; i = 0
    while i < len(r):
        c = r[i]
        if c == '`': inc = not inc
        if c == '\\' and i + 1 < len(r) and r[i + 1] == '|': cur += '|'; i += 2; continue
        if c == '|' and not inc: cells.append(cur.strip()); cur = ''
        else: cur += c
        i += 1
    cells.append(cur.strip()); return cells

NUMRE = re.compile(r'^[~≈<>]?\s*[₹$]?\s*-?[\d,.]+\s*(%|x|×|ms|s|sec|seconds?|GB|MB|KB|TB|B|M|K|lakh|crore|tokens?|min|minutes?|[₹$])?\s*$')
def render_table(rows, cls='', prio_col=False):
    hdr = split_row(rows[0])
    start = 1; aligns = [''] * len(hdr)
    if len(rows) > 1 and re.match(r'^\|?\s*:?-{2,}', rows[1]):
        al = split_row(rows[1]); start = 2
        aligns = ['num' if a.endswith(':') and not a.startswith(':') else '' for a in al]
    body = [split_row(r) for r in rows[start:]]
    body = [(b + [''] * len(hdr))[:len(hdr)] for b in body]
    for j in range(len(hdr)):
        if not aligns[j] and body and all(NUMRE.match(re.sub(r'[*`]', '', b[j])) and re.search(r'\d', b[j]) for b in body if b[j] != ''
            ) and sum(1 for b in body if b[j]) >= 2 and j > 0:
            aligns[j] = 'num'
    h = '<div class="tbl%s"><table><thead><tr>' % (' ' + cls if cls else '')
    for j, c in enumerate(hdr):
        h += '<th%s>%s</th>' % (' class="num"' if aligns[j] else '', inline(c))
    h += '</tr></thead><tbody>\n'
    for b in body:
        h += '<tr>'
        for j, c in enumerate(b):
            plain = re.sub(r'\*\*|`', '', c).strip()
            cl = ['num'] if aligns[j] else []
            if plain == 'Yes': cl.append('ok')
            elif plain == 'No': cl.append('no')
            ca = ' class="%s"' % ' '.join(cl) if cl else ''
            if re.match(r'(?i)^priority$', hdr[j].strip('* ')) and plain:
                inner = '<span class="prio" data-p="%s">%s</span>' % (esc(plain), esc(plain))
            else: inner = inline(c)
            h += '<td%s>%s</td>' % (ca, inner)
        h += '</tr>\n'
    return h + '</tbody></table></div>\n'

ART = re.compile(r'[│├└┌┐┘┬┴┼─↑↕→↓┤]')
def try_flow(code):
    lines = [l.rstrip() for l in code.split('\n')]
    ne = [l.strip() for l in lines if l.strip()]
    if len(ne) == 1 and ne[0].count('→') >= 2 and '│' not in ne[0]:
        items = [x.strip() for x in ne[0].split('→')]
        return '<ol class="flow h">' + ''.join('<li>%s</li>' % esc(x) for x in items) + '</ol>'
    if not any(l.strip() == '↓' for l in lines): return None
    groups = []; cur = []
    for l in lines:
        t = l.strip()
        if t == '↓':
            if cur: groups.append(cur); cur = []
        elif t:
            if re.search(r'[│├└┌┐┘─→↑↕┬┴┼┤]', t) or re.match(r'^[\s/\\|]+$', t) or len(t) > 70: return None
            cur.append(t)
        else:
            if cur: groups.append(cur); cur = []
    if cur: groups.append(cur)
    if len(groups) < 2: return None
    if any(len(g) > 3 for g in groups): return None
    return '<ol class="flow">' + ''.join('<li>%s</li>' % ' — '.join(esc(x) for x in g) for g in groups) + '</ol>'

BASH_NONTERM = re.compile(r'^(#!|if |for |while |\w+=)')
def render_code(lang, code, prev_p=None, caption=None):
    lang = lang.lower()
    code = code.rstrip('\n')
    if lang in ('text', '', 'markdown', 'html', 'txt'):
        if lang in ('text', ''):
            fl = try_flow(code)
            if fl:
                cap = '<figcaption>%s</figcaption>' % inline(caption) if caption else ''
                return '<figure class="fig">\n%s\n%s</figure>\n' % (fl, cap + '\n' if cap else '')
        L = 'text'
        if lang in ('text', '') and prev_p and re.search(r'(?i)\boutput\b[^.]*:$', prev_p): L = 'output'
        pre = '<pre class="code" data-lang="%s"><code>%s</code></pre>\n' % (L, esc(code))
        if lang in ('text', '') and ART.search(code) and L == 'text':
            cap = '<figcaption>%s</figcaption>\n' % inline(caption) if caption else ''
            return '<figure class="fig">\n%s%s</figure>\n' % (pre, cap)
        return pre
    L = {'py': 'python', 'javascript': 'js', 'typescript': 'ts', 'sh': 'bash', 'shell': 'bash', 'yml': 'yaml'}.get(lang, lang)
    if L not in ('python', 'bash', 'json', 'sql', 'yaml', 'js', 'ts', 'env', 'http', 'text', 'output', 'error', 'pseudo'): L = 'text'
    attrs = 'data-lang="%s"' % L
    if L == 'bash' and not BASH_NONTERM.match(code.strip().split('\n')[0]): attrs += ' data-kind="terminal"'
    if prev_p and L != 'text':
        m = re.search(r'`([\w./-]+\.\w{1,6})`[^`]*:$', prev_p)
        if m and len(prev_p) < 90: attrs += ' data-file="%s"' % esc(m.group(1))
    return '<pre class="code" %s><code>%s</code></pre>\n' % (attrs, esc(code))

def render_list(ordered, items):
    tag = 'ol' if ordered else 'ul'
    out = []; stack = []
    def close_to(ind):
        nonlocal out
        while stack and stack[-1][0] > ind:
            out.append('</li></%s>' % stack.pop()[1])
    for ind, txt in items:
        if not stack:
            out.append('<%s><li>%s' % (tag, inline(txt))); stack.append((ind, tag))
        elif ind > stack[-1][0]:
            out.append('<%s><li>%s' % (tag, inline(txt))); stack.append((ind, tag))
        else:
            close_to(ind)
            out.append('</li><li>%s' % inline(txt))
    while stack: out.append('</li></%s>' % stack.pop()[1])
    return ''.join(out).replace('</li></li>', '</li>') + '\n'

def callout(kind, title, inner):
    t = ' data-title="%s"' % esc(title) if title else ''
    return '<aside class="callout %s"%s>%s</aside>\n' % (kind, t, inner)

FIRST_PERSON = re.compile(r"^(I |I'|In my|My |At my)")
def render_quote(lines, prev_p=None, intro=False):
    paras = [p for p in re.split(r'\n\s*\n|\n(?=\s*$)', '\n'.join(lines)) if p.strip()]
    # lines with only '' separate paragraphs
    paras = []; cur = []
    for l in lines:
        if l.strip() == '':
            if cur: paras.append(' '.join(cur)); cur = []
        else: cur.append(l.strip())
    if cur: paras.append(' '.join(cur))
    inner = ''.join('<p>%s</p>' % inline(p) for p in paras)
    if intro: return callout('tip', 'Target role', inner)
    if prev_p and prev_p.startswith('**Interviewer'): return '<blockquote>%s</blockquote>\n' % inner
    if paras and FIRST_PERSON.match(paras[0]): return '<blockquote class="sample">%s</blockquote>\n' % inner
    return '<blockquote>%s</blockquote>\n' % inner

TAKEAWAY = re.compile(r'^\*\*(The most important takeaway|A strong AI Engineer should|Important interview point|Interview point|Interview answer|Important)[^*]*\*\*')
def render_p(text, kind=None):
    if text.startswith('[[CONNECT]]'):
        return callout('tip', 'Connect to your experience', '<p>%s</p>' % inline(text[11:].strip()))
    if kind == 'exp' and re.match(r'^(Only |Present |Describe )', text):
        return callout('tip', 'Interview Trap', '<p>%s</p>' % inline(text))
    m = re.match(r'^\*\*(The most important takeaway|Most important takeaway):?\*\*:?\s*(.*)$', text)
    if m: return callout('remember', 'Most important takeaway', '<p>%s</p>' % inline(m.group(2)))
    m = re.match(r'^\*\*(Important interview point|Interview point|Interview answer):\*\*\s*(.*)$', text)
    if m: return callout('tip', m.group(1), '<p>%s</p>' % inline(m.group(2)))
    m = re.match(r'^\*\*Important:\*\*\s*(.*)$', text)
    if m: return callout('key', 'Important', '<p>%s</p>' % inline(m.group(1)))
    return '<p>%s</p>\n' % inline(text)

def level_for(q):
    ql = q.lower()
    if re.search(r'how (would|do|can) you (design|build|implement|architect|create|automate|set up|deploy|integrate|structure|develop|generate|use)|design a|build a', ql): return 'System design'
    if re.search(r'debug|troubleshoot|root cause|why (is|are|does|did) .*(slow|fail|wrong|incorrect)', ql): return 'Debugging'
    if re.search(r'how (would|do|can) you (handle|monitor|secure|prevent|reduce|scale|optimi[sz]e|ensure|protect|measure|verify|improve|detect|avoid|control|manage|test|evaluate)', ql): return 'Production'
    if re.search(r'difference|\bvs\b|compare|versus', ql): return 'Intermediate'
    if re.match(r'(what is|what are|what does|what do|define|what\'s)', ql): return 'Beginner'
    if re.match(r'(can|does|do|is|are|should|would|will)\b', ql): return 'Intermediate'
    if re.match(r'why', ql): return 'Intermediate'
    return 'Advanced'

def qa_html(chn, qid, num, qtext, ans, level):
    return ('<details class="qa" id="q%d-%s" data-level="%s"><summary><span class="q-num">%s</span>'
            '<span class="q-text">%s</span></summary><div class="ans">%s</div></details>\n\n') % (
        chn, qid, level, num, inline(qtext), ans)

# ---------- chapter conversion ----------
class Conv:
    def __init__(self, n, text):
        self.n = n
        for old, new in LIT: text = text.replace(old, new)
        for pat, rep in REPL: text = re.sub(pat, rep, text, flags=re.M)
        text = re.sub(r'\b(This|this) topic\b', lambda m: m.group(1) + ' chapter', text)
        text = text.replace('This may or may not be related to the current task.', '')
        lines = text.split('\n')
        # footer
        foot = len(lines); infence = False
        for i, l in enumerate(lines):
            if l.startswith('```'): infence = not infence
            if infence: continue
            if re.match(r'^(\*\*Preparation progress|# Preparation Progress|# Phase \d+ Completed|# Next: Topic)', l, re.I):
                foot = i; break
        self.next_planned = []
        tail = lines[foot:]; lines = lines[:foot]
        started = False
        for l in tail:
            if re.search(r'Next: Topic', l): started = True; continue
            if started and re.match(r'^\s*[-*]\s+', l): self.next_planned.append(re.sub(r'^\s*[-*]\s+', '', l).strip().rstrip('.'))
        if not self.next_planned:
            m = re.search(r'We will (?:also )?cover (.*?)(?<!\bvs)\.(?:\s|$)', '\n'.join(tail), re.S)
            if m:
                txt = re.sub(r'\*\*', '', m.group(1)).replace('\n', ' ')
                parts = re.split(r',\s+(?:and\s+)?|\s+and\s+(?=[A-Za-z]+\s+[a-z]+ing\b)', txt)
                self.next_planned = [x.strip() for x in parts if x.strip()]
        self.blocks = parse_blocks(lines)
        self.out = []          # list of html pieces (units)
        self.sec = 0           # last section number
        self.sections = []     # (id, title) for glossary
        self.sec_text = {}     # id -> first paragraph text
        self.revision = []     # (term, def)
        self.qs = 0

    def emit(self, h): self.out.append(h)

    def new_sec(self, title, id=None):
        self.sec += 1
        sid = 's%d-%d' % (self.n, self.sec)
        self.emit('<h2 id="%s"><span class="sec-num">%d.%d</span> %s</h2>\n' % (sid, self.n, self.sec, inline(title)))
        self.sections.append((sid, title)); return sid

    def run(self):
        B = self.blocks; n = self.n; i = 0
        part = None; kind = None; cur_sid = None; prev_p = None; prev_h = None
        intro = True; sc_done = 0
        total = len(B)
        def render_block(b, prev_p, prev_kind):
            t = b[0]
            if t == 'p': return render_p(b[1], kind)
            if t == 'code':
                cap = None
                if prev_kind == 'h': cap = prev_p
                return render_code(b[1], b[2], prev_p if prev_kind == 'p' else None, cap)
            if t == 'table': return render_table(b[1], 'revision-block' if kind == 'rev' else '')
            if t == 'quote': return render_quote(b[1], intro=(intro and kind is None))
            if t == 'list': return render_list(b[1], b[2])
            if t == 'tex': return '<tex-block>%s</tex-block>\n' % tex_fix(b[1])
            if t == 'h':
                lvl = min(b[1], 4)
                if lvl < 3: lvl = 3
                return '<h%d>%s</h%d>\n' % (lvl, inline(b[2]), lvl)
            return ''
        pk = None; pt = None
        while i < total:
            b = B[i]
            if b[0] == 'h' and b[1] == 1:
                title = b[2]; i += 1
                m = re.match(r'^Part ([A-Z]):\s*(.*)$', title)
                if re.match(r'^Topic \d+', title): continue
                if m:
                    letter, ptitle = m.group(1), m.group(2)
                    for pat, rep in PART_TITLE_OVERRIDE: ptitle = re.sub(pat, rep, ptitle)
                    if re.search(r'Interview Questions and Answers', ptitle): kind = 'qa'; ptitle = 'Interview questions and answers'
                    elif re.search(r'Scenario-Based', ptitle): kind = 'sc'; ptitle = 'Scenario-based interview questions'
                    elif ptitle == 'Connecting this chapter to your experience': kind = 'exp'
                    else: kind = 'part'
                    intro = False
                    self.emit('<div class="ch-part" id="c%d-p%s"><span class="ch-part-label">Part %s</span> %s</div>\n\n' % (n, letter.lower(), letter, inline(ptitle)))
                    if kind in ('qa', 'sc'):
                        self.new_sec(ptitle); self.emit('<div class="qa-toolbar"></div>\n\n')
                    elif kind == 'exp':
                        self.new_sec(ptitle)
                        self.emit(callout('tip', 'Connect to your experience', '<p>Map your own projects and responsibilities onto the concepts below. The wording is illustrative; only claim work and implementation details you can substantiate.</p>'))
                    continue
                if re.match(r'^Revision Cheat Sheet', title, re.I):
                    kind = 'rev'; self.new_sec('Revision cheat sheet'); continue
                if re.match(r'^What should you prioritize', title, re.I):
                    kind = 'prio'; self.new_sec('Interview preparation priorities'); continue
                kind = 'part'
                self.emit('<h3>%s</h3>\n' % inline(title)); continue
            if b[0] == 'h' and b[1] == 2:
                title = b[2]; i += 1
                m = re.match(r'^(\d+)\.(\d+)\.?\s+(.*)$', title)
                if m:
                    intro = False
                    self.sec = int(m.group(2)) - 1
                    cur_sid = self.new_sec(m.group(3)); prev_p = None; pk = None; continue
                mq = re.match(r'^Q(\d+)\.\s+(.*)$', title)
                ms = re.match(r'^Scenario (\d+):\s*(.*)$', title)
                if mq or ms:
                    body = []
                    while i < total and not (B[i][0] == 'h' and B[i][1] <= 2): body.append(B[i]); i += 1
                    ans = ''; pp = None; pkk = None
                    for bb in body:
                        ans += render_block(bb, pp, pkk)
                        pkk = bb[0]; pp = bb[1] if bb[0] == 'p' else (bb[2] if bb[0] == 'h' else None)
                    if mq:
                        q = mq.group(2); self.emit(qa_html(n, mq.group(1), 'Q' + mq.group(1), q, ans, level_for(q)))
                    else:
                        self.emit(qa_html(n, 's' + ms.group(1), 'S' + ms.group(1), ms.group(2), ans, 'Scenario-based'))
                    continue
                self.emit('<h3>%s</h3>\n' % inline(title)); continue
            # table-form Q&A
            if kind == 'qa' and b[0] == 'table':
                rows = b[1]; i += 1
                for r in rows[2:]:
                    c = split_row(r)
                    mm = re.match(r'^\*\*(\d+)\.\s*(.*?)\*\*$', c[0])
                    if not mm: mm = re.match(r'^(\d+)\.\s*(.*)$', c[0])
                    q = mm.group(2); ans = '<p>%s</p>' % inline(c[1])
                    self.emit(qa_html(n, mm.group(1), 'Q' + mm.group(1), q, ans, level_for(q)))
                continue
            # normal block
            if kind == 'rev' and b[0] == 'table':
                for r in b[1][2:]:
                    c = split_row(r)
                    if len(c) >= 2: self.revision.append((re.sub(r'\*\*', '', c[0]), re.sub(r'\*\*', '', c[1])))
            if b[0] == 'p' and cur_sid and cur_sid not in self.sec_text and not b[1].startswith('**'):
                self.sec_text[cur_sid] = b[1]
            h = render_block(b, prev_p, pk)
            if intro and b[0] == 'quote': intro = True
            self.emit(h)
            pk = b[0]; prev_p = b[1] if b[0] == 'p' else (b[2] if b[0] == 'h' else None)
            if b[0] == 'h': prev_p = b[2]
            i += 1
        return self

def split_files(out, k=3):
    # candidate split indices (unit boundaries): ch-part dividers, or h2 not right after a divider
    cands = []
    for idx, u in enumerate(out):
        if u.startswith('<div class="ch-part"'): cands.append(idx)
        elif u.startswith('<h2') and not (idx > 0 and out[idx - 1].startswith('<div class="ch-part"')): cands.append(idx)
    sizes = [len(u) for u in out]; total = sum(sizes)
    cuts = []
    for t in range(1, k):
        target = total * t / k
        best = None; acc = 0; accs = []
        for idx in range(len(out)):
            accs.append(acc); acc += sizes[idx]
        best = min((c for c in cands if c > 0 and (not cuts or c > cuts[-1])), key=lambda c: abs(accs[c] - target))
        cuts.append(best)
    bounds = [0] + cuts + [len(out)]
    return [''.join(out[bounds[j]:bounds[j + 1]]) for j in range(k)]

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    info = {}
    for n in [int(a) for a in sys.argv[1:]]:
        text = open(os.path.join(ROOT, 'sources', 'section-%02d.md' % n), encoding='utf-8').read()
        c = Conv(n, text).run()
        files = split_files(c.out)
        for suf, body in zip('abc', files):
            open(os.path.join(ROOT, 'content', 'chapters', 'ch%02d-%s.html' % (n, suf)), 'w', encoding='utf-8', newline='\n').write(body)
        info[n] = {'sections': c.sec, 'sizes': [len(f) for f in files], 'next_planned': c.next_planned,
                   'revision': c.revision, 'sections_list': c.sections, 'sec_text': c.sec_text}
        print(n, 'sections', c.sec, [len(f) for f in files], 'next', len(c.next_planned), file=sys.stderr)
    json.dump(info, open(os.path.join(ROOT, 'tools', '_conv_info_A.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
