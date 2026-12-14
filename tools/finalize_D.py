import json,re,os,glob
R='d:/Projects/AI Engineer Prep Guide/'
chs=[32,33,34,35,36,39,41,42,43]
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
led={32:'Exceptions, custom errors, logging, structured logging, retries, backoff, circuit breakers and fault-tolerant LLM integration.',
33:'Big-O, memory management, profiling, caching, vectorization, memory mapping, GIL, load testing and LLM pipeline optimization.',
34:'Pytest, mocking, end-to-end testing, Git, CI/CD, Docker, cloud deployment, MLOps, LLMOps and evaluation-driven releases.',
35:'What MIS is, report types, business departments, KPIs, ERP and CRM, data governance and the role of AI in MIS.',
36:'BI, the four kinds of analytics, OLTP vs OLAP, warehouses, star schemas, semantic layers and conversational BI.',
39:'Sampling, probability, Bayes, distributions, the CLT, confidence intervals, hypothesis tests, regression and A/B testing.',
41:'Plotly Express and Graph Objects, interactive charts, Dash, FastAPI and Next.js integration and AI-driven chart generation.',
42:'Streamlit execution model, session state, caching, forms, fragments, chat apps, AI agents, security and deployment.',
43:'Dashboard architecture, KPI contracts, filters, APIs, aggregation, caching, real-time updates, multi-tenancy and AI dashboards.'}
byn={c['n']:c for p in b['parts'] for c in p['chapters']}
for n in chs:
    c=byn[n]; c.pop('planned',None); c['lede']=led[n]
    if n+1 in byn and meta[n]: byn[n+1]['planned']=meta[n]
json.dump(b,open(R+'content/book.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
print({n:len(v) for n,v in meta.items()})
