"""Chapter 40: turn text arrow chains into flow diagrams (run after md2ch_D + patch_H)."""
import glob, re
ROOT = 'd:/Projects/AI Engineer Prep Guide/content/chapters/'

# ---- chapter 40: text arrow chains (written with a down arrow) become flow diagrams
for f in sorted(glob.glob(ROOT + 'ch40-*.html')):
    t = open(f, encoding='utf-8').read()
    def to_flow(m):
        items = [x.strip() for x in re.split(r'\n\s*[↓]\s*\n', m.group(1).strip()) if x.strip()]
        if len(items) < 3: return m.group(0)
        return '<figure class="fig"><ol class="flow">' + ''.join('<li>%s</li>' % x for x in items) + '</ol></figure>'
    new = re.sub(r'<pre class="code" data-lang="text"><code>([^<]*↓[^<]*)</code></pre>', to_flow, t)
    if new != t: open(f, 'w', encoding='utf-8').write(new); print('flow(s) built in', f.split('/')[-1])

# ---- chapter 40: hand fixes for loose runs
def _rep(first, last, new):
    a = '<p>%s</p>\n' % first; b = '<p>%s</p>\n' % last
    for f in sorted(glob.glob(ROOT + 'ch40-*.html')):
        t = open(f, encoding='utf-8').read(); i = t.find(a)
        if i < 0: continue
        j = t.find(b, i)
        if j < 0: continue
        open(f, 'w', encoding='utf-8').write(t[:i] + new + t[j + len(b):]); return
    print('NOT PATCHED:', first)
def _tbl(head, rows, num=()):
    h = ''.join('<th%s>%s</th>' % (' class="num"' if i in num else '', c) for i, c in enumerate(head))
    b = ''.join('<tr>' + ''.join('<td%s>%s</td>' % (' class="num"' if i in num else '', c) for i, c in enumerate(r)) + '</tr>' for r in rows)
    return '<div class="tbl plain"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>\n' % (h, b)
_rep('Interact', '12.18%', _tbl(['Module', 'Tokens', 'Share'], [['Interact', '1,43,000 tokens', '72.59%'], ['Ask', '30,000 tokens', '15.23%'], ['Draft', '24,000 tokens', '12.18%']], num=(1, 2)))
_rep('Contract lifecycle pipeline', '35%', '<p>Contract lifecycle pipeline</p>\n' + _tbl(['Stage', 'Contracts'], [['Contracts created', '1000'], ['Under review', '750'], ['Approved', '500'], ['Sent for signature', '400'], ['Executed', '350']], num=(1,)) + '<p>Creation-to-execution conversion: <strong>35%</strong></p>\n')
_rep('Financial dashboards often contain large numbers.', 'Use a formatter.', '<p>Financial dashboards often contain large numbers.</p>\n<p>Instead of displaying: 1000000, 2000000, 3000000</p>\n<p>Use a formatter.</p>\n')
_rep('Automatic business chart selector', 'Recommended visualizationLine chart', '<p>Automatic business chart selector: what do you want to understand?</p>\n<ul><li>Revenue changes over time</li><li>Performance across regions</li><li>Module-wise token consumption share</li><li>Distribution of request latency</li><li>Relationship between tokens and latency</li><li>Actual sales versus target</li></ul>\n<p>For the first option, the recommended visualization is a <strong>line chart</strong>.</p>\n')
_rep('Architecture', 'Dashboard API, object storage or scheduled email', '<figure class="fig"><ol class="flow"><li><strong>Excel / CSV / PostgreSQL</strong><br>Business data sources</li><li><strong>Pandas processing</strong><br>Validation, cleaning and aggregation</li><li><strong>KPI calculation engine</strong><br>Revenue, profit, growth and target achievement</li><li><strong>AI analysis planner</strong><br>Select relevant investigations and charts</li><li>Generate controlled static visualizations</li><li><strong>Report generation</strong><br>Embed charts into Excel, PDF or HTML</li><li><strong>Distribution</strong><br>Dashboard API, object storage or scheduled email</li></ol></figure>\n')
