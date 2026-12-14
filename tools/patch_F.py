"""After re-running chapters 32-43 with LEGACY=1 FLOWS=1 (md2ch_D.py), turn two list-like
"flow" detections back into tables, because they are components / shares, not sequences."""
import re
R = 'd:/Projects/AI Engineer Prep Guide/content/chapters/'

def swap(fname, a, b, new):
    t = open(R + fname, encoding='utf-8').read()
    i = t.find(a)
    if i < 0:
        print('NOT FOUND', fname, a[:40]); return
    j = t.find(b, i) + len(b)
    open(R + fname, 'w', encoding='utf-8').write(t[:i] + new + t[j:])

swap('ch36-a.html', '<figure class="fig"><ol class="flow"><li><strong>West</strong>', '</ol></figure>',
     '<div class="tbl"><table><thead><tr><th>Region</th><th class="num">Decline</th><th class="num">Contribution</th></tr></thead><tbody>'
     '<tr><td>West</td><td class="num">₹11L</td><td class="num">73.33%</td></tr>'
     '<tr><td>South</td><td class="num">₹3L</td><td class="num">20.00%</td></tr>'
     '<tr><td>North</td><td class="num">₹1L</td><td class="num">6.67%</td></tr></tbody></table></div>')
swap('ch41-a.html', '<figure class="fig"><ol class="flow"><li><strong>Data</strong>', '</ol></figure>',
     '<div class="tbl"><table><thead><tr><th>Section</th><th>Contains</th></tr></thead><tbody>'
     '<tr><td>Data</td><td>Traces, chart types, X and Y values</td></tr>'
     '<tr><td>Layout</td><td>Titles, axes, legends, styling</td></tr>'
     '<tr><td>Frames</td><td>Optional animation states</td></tr></tbody></table></div>')
print('patched')
