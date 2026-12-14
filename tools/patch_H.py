"""For plain-text sources (chapters 37, 38): widget fragments arrive as alternating label / value paragraphs.
Turn runs of such paragraphs into two-column tables. Run after: NOZONE=1 python tools/md2ch_D.py N"""
import re, glob, sys
ROOT = 'd:/Projects/AI Engineer Prep Guide/content/chapters/'
P = re.compile(r'<p>([^<]{1,90})</p>\n')
NUM = re.compile(r'^[−\-+]?\s*[₹$]?\s*[\d][\d,.]*\s*(%|L|M|K|ms|s|sec|x|×|lakh|months?|h|hours?|min|days?|tokens?|/100|/ ?\d+)?(\s|$)', re.I)
def convert(t):
    out = []; i = 0; count = 0
    while i < len(t):
        m = P.match(t, i)
        if not m:
            nxt = t.find('<p>', i + 1) if t[i] != '<' or not t.startswith('<p>', i) else i + 1
            j = t.find('\n', i) + 1 or len(t)
            out.append(t[i:j]); i = j; continue
        run = []; j = i
        while True:
            mm = P.match(t, j)
            if not mm: break
            run.append(mm.group(1)); j = mm.end()
        k = len(run)
        # find the first offset from which label/value pairs alternate for >= 3 pairs
        best = None
        for st in range(k):
            pairs = []; q = st
            while q + 1 < k and not NUM.match(run[q]) and NUM.match(run[q + 1]):
                pairs.append((run[q], run[q + 1])); q += 2
            if len(pairs) >= 3:
                best = (st, pairs, q); break
        if best:
            st, pairs, q = best
            for r in run[:st]: out.append('<p>%s</p>\n' % r)
            rows = ''.join('<tr><td>%s</td><td class="num">%s</td></tr>' % p for p in pairs)
            out.append('<div class="tbl plain"><table><thead><tr><th>Item</th><th class="num">Value</th></tr></thead><tbody>%s</tbody></table></div>\n' % rows)
            for r in run[q:]: out.append('<p>%s</p>\n' % r)
            count += 1
        else:
            for r in run: out.append('<p>%s</p>\n' % r)
        i = j
    return ''.join(out), count
GLUE = re.compile(r'<p>([^<]*?[A-Za-z\)%x])([−\-+]?[₹$]?\d[\d,.]*\s*(?:%|L|M|ms|sec|s|x|×|lakh|months?|h|hours?|min|days?|/100)?)</p>\n')
def glue_pass(t):
    out = []; i = 0; c = 0
    while i < len(t):
        m = GLUE.match(t, i)
        if not m:
            j = t.find('\n', i) + 1 or len(t); out.append(t[i:j]); i = j; continue
        run = []; j = i
        while True:
            mm = GLUE.match(t, j)
            if not mm: break
            run.append((mm.group(1).strip(), mm.group(2).strip())); j = mm.end()
        if len(run) >= 2:
            rows = ''.join('<tr><td>%s</td><td class="num">%s</td></tr>' % r for r in run)
            out.append('<div class="tbl plain"><table><thead><tr><th>Item</th><th class="num">Value</th></tr></thead><tbody>%s</tbody></table></div>\n' % rows); c += 1
        else:
            out.append(t[i:j])
        i = j
    return ''.join(out), c
total = 0
for n in (37, 38, 40):
    for f in sorted(glob.glob(ROOT + 'ch%d-*.html' % n)):
        t = open(f, encoding='utf-8').read()
        new, c = convert(t); new, c2 = glue_pass(new); c += c2; total += c
        if c: open(f, 'w', encoding='utf-8').write(new)
print('tables created:', total)
