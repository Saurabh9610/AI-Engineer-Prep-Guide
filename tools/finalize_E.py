import json,re,os,glob
R='d:/Projects/AI Engineer Prep Guide/'
chs=[37,38,40,44,45,46,47,48]
meta={}
def footer(n):
    t=open(R+'sources/section-%02d.md'%n,encoding='utf-8').read()
    m=re.search(r'Next: Topic \d+.*',t); 
    if not m: return []
    seg=t[m.start():]
    return [re.sub(r'[*`]','',r.split('|')[1]).strip() for r in seg.split('\n') if r.startswith('|') and not re.match(r'^\|[\s:-]+\|',r) and 'Upcoming concept' not in r][:40]
for n in chs:
    html=''.join(open(f,encoding='utf-8').read() for f in sorted(glob.glob(R+'content/chapters/ch%02d-*.html'%n)))
    ids=re.findall(r'<h2 id="(s\d+-\d+)"',html)
    gl=[];seen=set()
    for m in re.finditer(r'<details class="qa" id="q\d+-\d+" data-level="[^"]*"><summary><span class="q-num">Q\d+</span><span class="q-text">What is (?:a |an |the )?([^?<]+)\?</span></summary><div class="ans"><p>(.*?)</p>',html):
        term=m.group(1).strip(); d=re.sub('<[^>]+>','',m.group(2))
        if term.lower() in seen or len(term)>40: continue
        seen.add(term.lower()); ref=ids[0] if ids else 's%d-1'%n
        gl.append({'term':term[0].upper()+term[1:] if term.islower() else term,'aliases':[],'def':d,'ref':ref,'cs':term.isupper()})
    os.makedirs(R+'content/glossary',exist_ok=True)
    json.dump(gl,open(R+'content/glossary/ch%02d.json'%n,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    json.dump([],open(R+'content/technologies/ch%02d.json'%n,'w',encoding='utf-8'))
    meta[n]=footer(n)
b=json.load(open(R+'content/book.json',encoding='utf-8'))
led={40:'Visualization fundamentals, Matplotlib and Seaborn, chart selection, customization, subplots, exporting charts and LLM-driven chart generation.',
37:'KPIs and metrics across finance, SaaS, sales, marketing, HR, operations, support, inventory and AI, plus a Python and SQL KPI engine.',
38:'Exploratory data analysis: profiling, descriptive statistics, distributions, outliers, correlation, missing data, time series and AI-assisted EDA.',
48:'The complete AI Business Analyst platform: architecture, ETL, semantic layer, agents, forecasting, workflows, reporting, security, deployment, evaluation and interview strategy.',
47:'Time series, stationarity, baselines, exponential smoothing, ARIMA/SARIMA, Prophet, ML and deep forecasting, leakage, backtesting, intervals, anomaly detection and drift.',
44:'Automated reporting pipelines, Excel with XlsxWriter, PDFs with ReportLab and WeasyPrint, Jinja2 templates, scheduling, email, S3 storage, versioning, validation and ROI.',
46:'Automated insights, variance and contribution analysis, drivers, root cause, cohorts, scenarios, recommendations, human-in-the-loop and insight evaluation.',
45:'Text-to-SQL, schema linking and schema RAG, semantic layers, SQL security, structured metric compilers, agentic SQL, conversational memory and evaluation.'}
byn={c['n']:c for p in b['parts'] for c in p['chapters']}
for n in chs:
    c=byn[n]; c.pop('planned',None); c['lede']=led[n]
    if n+1 in byn and meta[n] and not glob.glob(R+'content/chapters/ch%02d-*.html'%(n+1)): byn[n+1]['planned']=meta[n]
json.dump(b,open(R+'content/book.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print({n:len(v) for n,v in meta.items()})
