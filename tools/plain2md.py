"""Convert a plain-text lesson (copied from a rendered page: tab-separated tables, \[ \] math,
collapsed code lines) into the markdown dialect that md2ch_D.py expects.
Usage: python tools/plain2md.py N  -> keeps sources/section-NN.raw.txt, writes sources/section-NN.md"""
import re, sys, os, shutil
ROOT = 'd:/Projects/AI Engineer Prep Guide/sources/'
n = int(sys.argv[1])
raw = ROOT + 'section-%02d.raw.txt' % n
md = ROOT + 'section-%02d.md' % n
if not os.path.exists(raw):
    shutil.copy(md, raw)
lines = open(raw, encoding='utf-8').read().split('\n')

# explicit multi-line code blocks (1-based inclusive line numbers) found by inspection
RANGES = {
    37: [(1270, 1294, 'sql'), (1299, 1346, 'sql')],
    40: [(978, 985, 'json'), (954, 969, 'text')],
    38: [(1018, 1022, 'json'), (1035, 1057, 'json'), (505, 511, 'text'), (559, 561, 'text')],
}.get(n, [])

CODE = re.compile(r'^(fig, |fig = |fig\.|ax\d?\.|ax\d? = |g = |sns\.|regions = |modules = |models = |expenses = |labels = |activity = |model_[a-z]+ = |input_tokens = |expenses = |from matplotlib|from fastapi|from pathlib|from io |from typing |files = |[a-z_]+, [a-z_0-9]+ = |import |from [\w.]+ import |def |class |@\w+|pip install|print\(|plt\.|sns\.|pd\.|np\.|df\.|df\[|series\.|usage\.|s = |q1 = |values = |salaries = |latencies = |mean = |a = np|numeric = |profile = |missing_|exact_|duplicate_|monthly = |regional = |failures = |daily_usage|summary = |engine = |model = |result = |[a-z_]+ = [\w.]+\(.*)')
HEAD = re.compile(r'^(\d+)\.(\d+) \S')

def is_code(l):
    if not CODE.match(l): return False
    if len(l) < 12: return False
    # prose guard: real code collapsed from many lines has brackets/underscores/equals
    return bool(re.search(r'[()=\[\]{}_.]', l)) and not l.rstrip().endswith(('.', ':')) or l.startswith(('import ', 'from ', 'def ', 'class ', 'pip install'))

out = []
i = 0
N = len(lines)
def blank():
    if out and out[-1] != '': out.append('')
while i < N:
    ln = lines[i]; s = ln.strip(); num = i + 1
    rng = next((r for r in RANGES if r[0] == num), None)
    if rng:
        blank(); out.append('```' + rng[2]); out.extend(lines[num - 1:rng[1]]); out.append('```'); out.append(''); i = rng[1]; continue
    if i == 0 and s.startswith('Topic'):
        out.append('# ' + s); out.append(''); i += 1; continue
    if re.match(r'^Part [A-Z]{1,2}: ', s):
        blank(); out.append('# ' + s); out.append(''); i += 1; continue
    if HEAD.match(s) and int(HEAD.match(s).group(1)) == n and len(s) < 120:
        blank(); out.append('## ' + s); out.append(''); i += 1; continue
    if re.match(r'^Scenario \d+: ', s):
        blank(); out.append('## ' + s); out.append(''); i += 1; continue
    if s in ('Revision Cheat Sheet', 'Preparation Progress') or s.startswith('Next: Topic'):
        blank(); out.append('# ' + s); out.append(''); i += 1; continue
    if s == '\\[':
        j = i + 1; buf = []
        while j < N and lines[j].strip() != '\\]': buf.append(lines[j].strip()); j += 1
        blank(); out.append('\\\\[ ' + ' '.join(buf) + ' \\\\]'); out.append(''); i = j + 1; continue
    if '\t' in ln:
        rows = []
        while i < N and '\t' in lines[i]:
            rows.append([c.strip() for c in lines[i].split('\t')]); i += 1
        w = max(len(r) for r in rows)
        rows = [r + [''] * (w - len(r)) for r in rows]
        blank()
        out.append('| ' + ' | '.join(rows[0]) + ' |'); out.append('|' + ' --- |' * w)
        for r in rows[1:]: out.append('| ' + ' | '.join(r) + ' |')
        out.append(''); continue
    if is_code(s):
        lang = 'bash' if s.startswith('pip ') else 'python'
        blank(); out.append('```' + lang); out.append(s); out.append('```'); out.append(''); i += 1; continue
    if s.startswith('Say Next'):
        i += 1; continue
    if not s:
        blank(); i += 1; continue
    # inline math and escapes
    t = ln.rstrip()
    t = t.replace('\\(', '\\\\(').replace('\\)', '\\\\)').replace('\\%', '\\\\%')
    if re.match(r'^- ', t):
        out.append(t)
    else:
        blank(); out.append(t); out.append('')
    i += 1
text = '\n'.join(out)
text = re.sub(r'\n{3,}', '\n\n', text)
open(md, 'w', encoding='utf-8').write(text)
print('wrote', md, len(text.split('\n')), 'lines;', text.count('```') // 2, 'code blocks;', text.count('\n| ---') + text.count('\n|' + ' --- |'), 'table seps')
