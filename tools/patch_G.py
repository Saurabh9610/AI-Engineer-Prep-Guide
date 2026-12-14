"""Post-conversion patches for chapter 47 (static equivalents of the lesson's interactive widgets/diagrams).
Run after: python tools/md2ch_D.py 47"""
import glob, sys
ROOT = 'd:/Projects/AI Engineer Prep Guide/content/chapters/'
missed = []
def table(head, rows, num=(), plain=True):
    h = ''.join('<th%s>%s</th>' % (' class="num"' if i in num else '', c) for i, c in enumerate(head))
    b = ''.join('<tr>' + ''.join('<td%s>%s</td>' % (' class="num"' if i in num else '', c) for i, c in enumerate(r)) + '</tr>' for r in rows)
    return '<div class="tbl%s"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (' plain' if plain else '', h, b)
def flow(items):
    return '<figure class="fig"><ol class="flow">' + ''.join('<li><strong>%s</strong><br>%s</li>' % (a, b) if b else '<li>%s</li>' % a for a, b in items) + '</ol></figure>'
def note(t):
    return '<aside class="callout note" data-title="Editor\'s note"><p>%s</p></aside>' % t
def rep(start, end, new):
    for f in sorted(glob.glob(ROOT + 'ch47-*.html')):
        t = open(f, encoding='utf-8').read(); i = t.find(start)
        if i < 0: continue
        j = t.find(end, i + len(start))
        if j < 0: continue
        open(f, 'w', encoding='utf-8').write(t[:i] + new + t[j:]); return
    missed.append(start[:60])
def drop(s):
    for f in sorted(glob.glob(ROOT + 'ch47-*.html')):
        t = open(f, encoding='utf-8').read()
        if s in t: open(f, 'w', encoding='utf-8').write(t.replace(s, '')); return
    missed.append(s[:60])

drop('<p>₹30L₹35L₹40L₹45L₹50LJanFebMarAprMayJunJulAugSepOctNov</p>')
rep('<p><strong>Historical business data</strong></p>', '<p>The forecasting model produces',
    flow([('Historical business data', 'Revenue, expenses, orders, usage and operational metrics'),
          ('Forecasting models', 'Predict future values'), ('Anomaly detection', 'Identify unusual behavior'),
          ('LLM analytical agent', 'Interpret predictions, investigate findings and explain uncertainty'),
          ('Dashboard, alerts and decision support', '')]))
rep('<h3>Moving-average forecasting simulator</h3>', '<p>Forecast = average of the latest',
    '<h3>Moving-average forecasting simulator</h3>' + table(['Item', 'Value'], [['Historical window', '3 months'], ['December forecast', '₹43.33L'], ['Latest actual revenue', '₹35L']], num=(1,)))
rep('<h3>Exponential smoothing simulator</h3>', '<p>Educational implementation initialized',
    '<h3>Exponential smoothing simulator</h3>' + table(['Item', 'Value'], [['Smoothing parameter (alpha)', '0.30'], ['Next-period forecast', '₹40.79 lakh']], num=(1,)))
rep('<h3>Forecast error calculator</h3>', '<h2 id="s47-80"',
    '<h3>Forecast error calculator</h3>' + table(['Period', 'Actual', 'Prediction'], [['January', '100', '95'], ['February', '120', '130'], ['March', '90', '100'], ['April', '150', '140']], num=(1, 2))
    + table(['Metric', 'Result'], [['MAE', '8.75'], ['RMSE', '9.01'], ['MAPE', '7.78%'], ['WAPE', '7.61%'], ['MSE', '81.25'], ['Mean error (actual − predicted)', '-1.25']], num=(1,)))
rep('<h3>Z-score anomaly detection</h3>', '<p>Normal-distribution illustration.',
    '<h3>Z-score anomaly detection</h3>' + table(['Item', 'Value'], [['Historical mean', '₹10,000'], ['Historical standard deviation', '₹2,000'], ['Current expenditure', '₹18,000'], ['Anomaly threshold', '±3.0σ'], ['Calculated Z-score', '4.00'], ['Outcome', 'Potential anomaly detected']], num=(1,)))
rep('<h3>LLM token quota predictor</h3>', '<p>Illustrative constant-rate projection.',
    '<h3>LLM token quota predictor</h3>' + table(['Input', 'Value'], [['Total allocated tokens', '10M'], ['Quota already consumed', '60%'], ['Expected daily usage', '0.50M tokens'], ['Days until quota reset', '20 days']], num=(1,))
    + table(['Result', 'Value'], [['Remaining quota', '4.00M'], ['Estimated exhaustion', '8.0 days'], ['Projected additional demand', '10.00M'], ['Potential quota shortfall', '6.00M'], ['Current quota utilization', '60%']], num=(1,))
    + '<p><strong>Automated insight:</strong> At the assumed usage rate, the organization could exhaust its available quota before the next reset. Estimated unmet demand is 6.00 million tokens.</p>')
rep('<p>Actual usage (K tokens)Expected usage</p>', "<p>Friday's usage is 200,000 tokens",
    table(['Day', 'Actual (K tokens)', 'Expected (K tokens)', 'Illustrative upper bound (K tokens)'], [['Friday', '200', '125', '145']], num=(1, 2, 3)))
rep('<p><strong>Incorrect: random split</strong></p>', '<p>Time-series validation should preserve',
    '<div class="compare"><div class="card bad"><h4>Incorrect: random split</h4><p>The model may learn from future observations.</p></div>'
    '<div class="card good"><h4>Correct: chronological split</h4><p>Earlier observations (training) come before later observations (testing).</p></div></div>')
rep('<p>Fold 1</p>', '<p>This more closely simulates',
    table(['Fold', 'Training', 'Validation', 'Future'], [['Fold 1', 'Earliest observations', 'Next block', 'Not yet used'], ['Fold 2', 'Earlier + previous validation block', 'Next block', 'Not yet used'], ['Fold 3', 'All earlier observations', 'Next block', 'Not yet used']]))
rep('<p>Central forecast</p>', '<p>Conceptual illustration using synthetic',
    '<p>The illustration shows a central forecast line surrounded by a shaded uncertainty range.</p>')
rep('<p>Input features</p>', '<p>If trained primarily on normal',
    flow([('Input features', ''), ('Encoder', ''), ('Latent representation', ''), ('Decoder', ''), ('Reconstructed input', ''), ('Calculate reconstruction error', '')]))
rep('<p>Forecasting and anomaly monitoring workspace</p>', '<p><strong>Forecast results</strong></p>',
    '<p>Forecasting and anomaly monitoring workspace.</p>'
    + table(['Control / metric', 'Value'], [['Business metric', 'Revenue'], ['Forecast method', 'Trend'], ['Forecast horizon', '3 months'],
        ['November actual', '₹35.0L'], ['December forecast', '₹49.4L'], ['Historical baseline deviation', '-19.4%'], ['Next 3 months total', '₹155.0L'],
        ['Chart legend', 'Scenario bands · Anomaly markers · Historical · Forecast · Potential anomaly']], num=(1,)))
drop(' Copy forecast CSV')
if missed:
    print('NOT PATCHED:', *missed, sep='\n  '); sys.exit(1)
print('patched OK')
