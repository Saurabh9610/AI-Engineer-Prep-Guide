"""Hand fixes for the last loose label/value runs in chapters 37-38 (run after md2ch_D + patch_H)."""
import glob, sys
ROOT = 'd:/Projects/AI Engineer Prep Guide/content/chapters/'
missed = []
def flow(items):
    return '<figure class="fig"><ol class="flow">' + ''.join('<li><strong>%s</strong><br>%s</li>' % it for it in items) + '</ol></figure>\n'
def table(head, rows):
    h = ''.join('<th>%s</th>' % c for c in head)
    b = ''.join('<tr>' + ''.join('<td>%s</td>' % c for c in r) + '</tr>' for r in rows)
    return '<div class="tbl plain"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>\n' % (h, b)
def rep(ch, first, last, new):
    a = '<p>%s</p>\n' % first; b = '<p>%s</p>\n' % last
    for f in sorted(glob.glob(ROOT + 'ch%d-*.html' % ch)):
        t = open(f, encoding='utf-8').read(); i = t.find(a)
        if i < 0: continue
        j = t.find(b, i)
        if j < 0: continue
        open(f, 'w', encoding='utf-8').write(t[:i] + new + t[j + len(b):]); return
    missed.append('%d: %s' % (ch, first))

rep(37, 'User asks a business question', 'Charts, tables, alerts and report exports', flow([
    ('User asks a business question', 'Why did profitability decline?'),
    ('LLM identifies analytical intent', 'Profit margin and period comparison'),
    ('KPI registry selects approved metrics', 'Revenue, expenses, profit and growth'),
    ('SQL / Python calculates metrics', 'Deterministic and validated calculations'),
    ('Analytical tools investigate contributors', 'Regional and product-level breakdown'),
    ('LLM generates explanation', 'Verified findings and investigation suggestions'),
    ('Dashboard displays results', 'Charts, tables, alerts and report exports')]))
rep(38, 'Exploratory data analysis', 'Take informed actions', flow([
    ('Exploratory data analysis', 'Discover patterns, distributions and relationships'),
    ('Business analysis / Feature engineering', 'Calculate KPIs or prepare model inputs'),
    ('Dashboard / Machine learning / AI', 'Present insights, predictions and recommendations'),
    ('Business decisions', 'Take informed actions')]))
rep(38, 'Data variables', 'Low, medium, high risk', table(['Variable type', 'Sub-type', 'Meaning / examples'], [
    ['Numerical', '—', 'Quantitative measurements'],
    ['Numerical', 'Discrete', 'Order count, number of employees, token count'],
    ['Numerical', 'Continuous', 'Temperature, latency, weight, duration'],
    ['Categorical', '—', 'Groups or classifications'],
    ['Categorical', 'Nominal', 'Region, court name, department'],
    ['Categorical', 'Ordinal', 'Low, medium, high risk']]))
rep(38, 'Skewness measures distribution asymmetry.', 'Long tail toward larger values',
    '<p>Skewness measures distribution asymmetry.</p>\n' + table(['Shape', 'Description'], [
        ['Negative skew — left-skewed', 'Long tail toward smaller values'],
        ['Symmetric distribution', 'Balanced tails around the center'],
        ['Positive skew — right-skewed', 'Long tail toward larger values']]))
rep(38, 'Trend', 'Irregular fluctuations', table(['Component', 'Meaning'], [
    ['Trend', 'Long-term growth'], ['Seasonality', 'Repeating periodic pattern'], ['Noise', 'Irregular fluctuations']]))
rep(38, 'User uploads dataset', 'Dashboard, charts, recommendations and limitations', flow([
    ('User uploads dataset', 'Excel, CSV or Parquet'),
    ('Dataset profiling', 'Schema, sample rows, types and quality checks'),
    ('AI analysis planner', 'Select relevant analytical operations'),
    ('Approved analytical tools', 'Pandas, SQL, statistics and visualization'),
    ('Result evaluation', 'Verify findings, calculations and evidence'),
    ('Additional investigation', 'Explore important segments or anomalies'),
    ('AI insight generator', 'Summarize verified analytical findings'),
    ('Final MIS report', 'Dashboard, charts, recommendations and limitations')]))
if missed:
    print('NOT PATCHED:', *missed, sep='\n  '); sys.exit(1)
print('patched OK')

