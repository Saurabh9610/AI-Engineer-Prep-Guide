"""Post-conversion patches for chapters 44-45.

The source lessons contain interactive widgets (calculators, simulators, mock emails, conversation
demos) that were pasted as loose text. md2ch_D.py cannot rebuild widgets, so this script replaces each
fragment with a static equivalent (tables / flow diagrams) using only the numbers given in the source.
Run after: python tools/md2ch_D.py 44 && python tools/md2ch_D.py 45
"""
import glob, re, sys

ROOT = 'd:/Projects/AI Engineer Prep Guide/content/chapters/'
missed = []


def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')


def table(head, rows, caption=None, plain=True, num_cols=()):
    h = ''.join('<th%s>%s</th>' % (' class="num"' if i in num_cols else '', c) for i, c in enumerate(head))
    b = ''.join('<tr>' + ''.join('<td%s>%s</td>' % (' class="num"' if i in num_cols else '', c) for i, c in enumerate(r)) + '</tr>' for r in rows)
    cap = '<caption>%s</caption>' % caption if caption else ''
    return '<div class="tbl%s"><table>%s<thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (' plain' if plain else '', cap, h, b)


def flow(items, caption=None):
    li = ''.join('<li><strong>%s</strong><br>%s</li>' % (a, b) if b else '<li>%s</li>' % a for a, b in items)
    cap = '<figcaption>%s</figcaption>' % caption if caption else ''
    return '<figure class="fig"><ol class="flow">%s</ol>%s</figure>' % (li, cap)


def note(text):
    return '<aside class="callout note" data-title="Editor\'s note"><p>%s</p></aside>' % text


def replace_between(ch, start, end, new, include_end=False):
    for f in sorted(glob.glob(ROOT + 'ch%d-*.html' % ch)):
        t = open(f, encoding='utf-8').read()
        i = t.find(start)
        if i < 0:
            continue
        j = t.find(end, i + len(start))
        if j < 0:
            continue
        if include_end:
            j += len(end)
        open(f, 'w', encoding='utf-8').write(t[:i] + new + t[j:])
        return
    missed.append('%d: %s -> %s' % (ch, start[:50], end[:40]))


# ------------------------------------------------------------------ chapter 44
replace_between(44, '<p><strong>Monthly_MIS_November_2026.xlsx</strong></p>', '<h2 id="s44-13"',
    table(['Worksheet', 'Contents'], [
        ['01 — Executive Summary', 'Primary KPIs and management insights'],
        ['02 — Financial Performance', 'Revenue, expenses, profitability and growth'],
        ['03 — Regional Analysis', 'Region-wise revenue and target achievement'],
        ['04 — Charts', 'Financial trends and comparisons'],
        ['05 — Exceptions', 'Loss-making regions and performance alerts'],
        ['06 — Source Data', 'Authorized underlying business records']],
        caption='Monthly_MIS_November_2026.xlsx — illustrative workbook structure') + '\n\n')

replace_between(44, '<p>Illustrative automated management email</p>', '<p>Email templates should be tested',
    '<aside class="callout example" data-title="Illustrative automated management email">'
    '<p><strong>November 2026 — Monthly MIS Report</strong><br>Business Intelligence System</p>'
    '<p>Dear Management Team,</p><p>Please find the financial performance summary for November 2026.</p>'
    + table(['Metric', 'Value', 'Change'], [['Revenue', '₹35L', '−30% MoM'], ['Profit', '₹4L', '−80% MoM']], num_cols=(1, 2)) +
    '<p><strong>Key findings</strong><br>Revenue declined while operating expenses increased. West contributed the largest share of the revenue decline and recorded a loss of ₹2 lakh.</p>'
    '<p><strong>Attachments (illustrative):</strong> November_MIS.pdf · November_MIS.xlsx</p>'
    '<p><em>This email was generated automatically.</em></p></aside>\n')

replace_between(44, '<h3>Large report workload estimator</h3>', '<p>Illustrative estimates assuming',
    '<h3>Large report workload estimator</h3>'
    + table(['Input', 'Value'], [['Number of records', '10,00,000'], ['Estimated writing speed', '10,000 / sec'],
                                   ['Estimated raw bytes per record', '500 B'], ['Processing batch size', '10,000']], num_cols=(1,))
    + table(['Estimate', 'Result'], [['Estimated writing time', '1.67 min'], ['Raw data size', '500.0 MB'],
                                       ['Raw batch size', '5.00 MB'], ['Minimum Excel sheets', '1']], num_cols=(1,)))

replace_between(44, '<h3>Automated MIS Report Builder</h3>', '<p>This functionality can become',
    '<h3>Automated MIS Report Builder</h3><p>Configure and preview a management report.</p>'
    + table(['Option', 'Choices shown in the demonstration'], [
        ['Reporting month', 'November 2026'], ['Region', 'All regions'],
        ['Preferred report format', 'PDF · Excel · HTML'],
        ['Report sections', 'Executive summary · Financial charts · Regional breakdown · Exceptions and alerts'],
        ['Action', 'Generate report preview']])
    + note('In the original lesson this is an interactive educational preview. It does not create or send actual PDF, Excel or HTML files, and its summaries are calculated without calling an external LLM.'))

replace_between(44, '<h3>Reporting automation business case</h3>', '<p>Assumes consistent monthly workload',
    '<h3>Reporting automation business case</h3>'
    + table(['Input', 'Value'], [['Monthly reports', '20'], ['Manual effort per report', '120 min'],
                                   ['Human effort after automation', '15 min'], ['Estimated hourly employee cost', '₹500'],
                                   ['Monthly automation operating cost', '₹2,000'], ['Development investment', '₹50,000']], num_cols=(1,))
    + table(['Result', 'Value'], [['Monthly hours saved', '35.0 h'], ['Human effort reduction', '87.5%'],
                                    ['Monthly net productivity value', '₹15,500'], ['Estimated payback', '3.2 months'],
                                    ['First-year net benefit', '₹1,36,000'], ['First-year ROI', '183.8%'],
                                    ['Before automation', '40.0 hours / month'], ['After automation', '5.0 hours / month']], num_cols=(1,)))

# ------------------------------------------------------------------ chapter 45
replace_between(45, '<p>For example:</p>\n<p>What was our revenue in November?</p>', '<p>Illustrative conversation using synthetic',
    '<p>For example:</p>'
    + table(['Speaker', 'Message'], [
        ['User', 'What was our revenue in November?'],
        ['Assistant', 'November revenue was <strong>₹35 lakh</strong>, representing a 30% decline compared with October.'],
        ['User', 'Break it down by region.'],
        ['Assistant', 'West <strong>₹14L</strong> · South <strong>₹12L</strong> · North <strong>₹9L</strong>'],
        ['User', 'Which region made a loss?'],
        ['Assistant', 'West recorded a loss of <strong>₹2 lakh</strong>, with ₹14 lakh in revenue and ₹16 lakh in expenses.']]),
    )

replace_between(45, '<p><strong>Database metadata ingestion</strong></p>', '<h2 id="s45-19"',
    flow([('Database metadata ingestion', 'Tables, columns, descriptions, relationships and business metrics'),
          ('Generate metadata embeddings', ''), ('Vector database / Search index', ''),
          ("User's analytical question", ''), ('Retrieve relevant authorized schemas', ''),
          ('Expand required table relationships', ''), ('Generate SQL using retrieved context', '')]) + '\n\n')

replace_between(45, '<p><strong>Direct SQL generation</strong></p>', '<p>The structured approach offers',
    '<div class="compare"><div class="card bad"><h4>Direct SQL generation</h4><p>LLM controls query structure.</p>'
    '<ol class="flow"><li>User question</li><li>LLM-generated SQL</li><li>Complex validation</li></ol></div>'
    '<div class="card good"><h4>Structured compiler</h4><p>Application controls query structure.</p>'
    '<ol class="flow"><li>User question</li><li>Validated metric request</li><li>Trusted SQL compiler</li></ol></div></div>\n')

replace_between(45, '<h3>Natural-language analytics simulator</h3>', '<p>Educational simulation using synthetic',
    '<h3>Natural-language analytics simulator</h3>'
    + table(['Request option', 'Selected value'], [['Business metric', 'Revenue'], ['Reporting period', 'November 2026'],
                                                    ['Group by', 'Region'], ['Sort order', 'Highest first']])
    + '<p>Equivalent natural-language question: <strong>Show revenue by region in November 2026.</strong></p>'
    '<p>Compiled PostgreSQL:</p>'
    '<pre class="code" data-lang="sql"><code>SELECT\n    region,\n    SUM(revenue) AS value\nFROM analytics.sales\nWHERE organization_id = :organization_id\n  AND month = :month\nGROUP BY region\nORDER BY value DESC NULLS LAST,\n         region ASC\nLIMIT 20;</code></pre>'
    '<p>Bound parameters:</p>'
    '<pre class="code" data-lang="json"><code>{\n  "organization_id": "DEMO-ORG",\n  "month": "2026-11"\n}</code></pre>'
    '<p><strong>Query results</strong></p>'
    + table(['Region', 'Revenue'], [['West', '₹14.00L'], ['South', '₹12.00L'], ['North', '₹9.00L']], num_cols=(1,), plain=False)
    + '<p><strong>Business interpretation:</strong> West has the highest revenue at ₹14.00L for the selected reporting period.</p>')

replace_between(45, '<p>₹0L₹4L₹8L₹12L₹16LWestSouthNorth</p>', '<h2 id="s45-84"', '\n')

replace_between(45, 'Suppose an evaluation contains 200 questions.</p>', '<p>Synthetic evaluation results',
    'Suppose an evaluation contains 200 questions.</p>'
    + table(['Measure', 'Result', 'Questions'], [['SQL syntax validity', '98%', '196 / 200'], ['Successful execution', '95%', '190 / 200'],
                                                   ['Correct analytical results', '88%', '176 / 200'], ['Correct final answers', '86%', '172 / 200']], num_cols=(1, 2), plain=False))

replace_between(45, '<p>Intent</p>\n<p><strong>300 ms</strong></p>', '<p>The example suggests that LLM inference',
    '<p><strong>Estimated sequential latency: 4.27 seconds</strong></p>\n')

replace_between(45, '<h3>Schema pruning cost simulator</h3>', '<p>Hypothetical pricing, not a current',
    '<h3>Schema pruning cost simulator</h3>'
    + table(['Input', 'Value'], [['Monthly analytical questions', '10,000'], ['Full schema tokens per request', '50,000'],
                                   ['Retrieved schema tokens', '4,000'], ['Illustrative input price / million tokens', '$3']], num_cols=(1,))
    + table(['Result', 'Value'], [['Full schema monthly cost', '$1,500'], ['Pruned schema monthly cost', '$120'],
                                    ['Monthly input cost saved', '$1,380'], ['Schema token reduction', '92.0%']], num_cols=(1,)))

replace_between(45, '<figure class="fig"><ol class="flow"><li><strong>Streamlit / Next.js</strong>', '<h2 id="s45-100"',
    flow([('Streamlit / Next.js', 'Chat interface, interactive dashboards and data uploads'),
          ('FastAPI', 'Authentication, sessions, streaming and request management'),
          ('Analytical agent', 'Intent classification, planning and tool orchestration'),
          ('Schema RAG · Semantic layer · SQL compiler · Query validator',
           'Metadata retrieval · Metric definitions · Trusted query generation · Policy enforcement'),
          ('Restricted query execution', 'PostgreSQL / DuckDB, authorization and execution budgets'),
          ('Outputs', 'AI explanation · Plotly charts · PDF / Excel reports')]) + '\n\n')

replace_between(45, '<h3>AI Business Analyst</h3>', '<div class="ch-part" id="c45-px"',
    '<h3>AI Business Analyst</h3><p>Conversational intelligence workspace.</p>'
    + table(['Control', 'Options'], [['Reporting period', 'October · November'],
        ['Select a business question', 'What was our total revenue? · Break down revenue by region. · Which regions recorded a loss? · Are we achieving our sales target? · Why did profitability decline from October to November?'],
        ['Action', 'Analyze business data']])
    + note('In the original lesson this is an interactive deterministic demonstration. No live LLM, database connection or SQL execution is involved.'))

if missed:
    print('NOT PATCHED:')
    for m in missed:
        print('  ', m)
    sys.exit(1)
print('patched OK')
