import re,sys,ast,html,json,os
FLOWS=os.environ.get('FLOWS')=='1'
NOZONE=os.environ.get('NOZONE')=='1'
LEGACY=os.environ.get('LEGACY')=='1'  # chapters 32-43: keep original flow/stat behaviour, apply only the code-glue repair
ROOT='d:/Projects/AI Engineer Prep Guide/'
WIDGET=re.compile(r'simulator|calculator|explorer|analyzer|selector|demonstration|estimator|executive|dashboard',re.I)
def esc(s): return s.replace('&','&amp;').replace('<','&lt;').replace('>','&gt;')
def clean(s):
    s=s.replace('&#x20;',' ').replace('\\_','_').replace('\\*','*').replace('\\@','@').replace('\\\\','\\') if False else s.replace('&#x20;',' ').replace('\\_','_').replace('\\*','*').replace('\\@','@')
    return s
def inline(s):
    s=clean(s)
    s=re.sub(r'\[image\]\(https?://www\.google\.com/s2/favicons[^)]*\)','',s)
    parts=re.split(r'(`[^`]+`)',s); out=[]
    for p in parts:
        if p.startswith('`') and p.endswith('`') and len(p)>1: out.append('<code>'+esc(p[1:-1])+'</code>'); continue
        # math inline
        def m(mm): return '<tex>'+texfix(mm.group(1))+'</tex>'
        p=re.sub(r'\\\\\((.+?)\\\\\)',lambda mm:'\0'+str(len(MATH.append(mm.group(1)) or MATH)-1)+'\0',p)
        p=esc(p)
        p=re.sub(r'\*\*(.+?)\*\*',r'<strong>\1</strong>',p)
        p=re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])',r'<em>\1</em>',p)
        def link(mm):
            u=mm.group(2).split('?utm')[0]
            return '<a href="%s">%s</a>'%(u,mm.group(1)) if u.startswith('http') else mm.group(0)
        p=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',link,p)
        p=p.replace('&lt;br&gt;','<br>')
        p=re.sub(r'\bTopic (\d+)\b',lambda mm:'<a class="xref" href="#ch%s">Chapter %s</a>'%(mm.group(1),mm.group(1)),p)
        out.append(p)
    s=''.join(out)
    s=re.sub('\0(\\d+)\0',lambda mm:'<tex>'+texfix(MATH[int(mm.group(1))])+'</tex>',s)
    return s
MATH=[]
TRUNC=[]
def texfix(t):
    t=t.replace('\\_','_').replace('\\\\%','\\%').replace('\\\\ ','\\ ').strip()
    t=re.sub(r'(?<=\d),(?=\d{3}\b)','{,}',t)
    t=re.sub(r'<(?![a-zA-Z]*>)','\\\\lt ',t).replace('\\\\%','\\%')
    return t
BOUND=[re.compile(r'(?<=[0-9)\]}"\'])(?=[A-Za-z@_])'),
       re.compile(r'(?<=[A-Za-z0-9_])(?=(?:except\b|else:|finally:|elif\b))')]
KW=re.compile(r'(?<=[A-Za-z0-9_])(?=(?:class |def |import |from |return |raise |async def |print\())')
def strmask(c):
    m=[False]*(len(c)+1); i=0; q=None
    while i<len(c):
        ch=c[i]
        if q is None:
            if c.startswith('"""',i) or c.startswith("'''",i): q=c[i:i+3]; m[i]=m[i+1]=m[i+2]=True; i+=3; continue
            if ch in '"\'': q=ch; m[i]=True
            elif ch=='#' and (i==0 or c[i-1] in ' \n'): 
                j=c.find('\n',i); j=len(c) if j<0 else j
                for k in range(i,j): m[k]=True
                i=j; continue
        else:
            m[i]=True
            if ch=='\\': 
                if i+1<len(c): m[i+1]=True
                i+=2; continue
            if c.startswith(q,i):
                for k in range(i,i+len(q)): m[k]=True
                i+=len(q); q=None; continue
        i+=1
    return m

import keyword as _kw
IMP=re.compile(r'(?<![\w.])(from\s+[\w.]+\s+import\s+|import\s+[\w.]+\s+as\s+|import\s+)(?=[A-Za-z_])')
def fix_glue(code):
    """Split statements glued after an import line, choosing the split by which name is used later."""
    pos=0; out=code
    while True:
        m=IMP.search(out,pos)
        if not m: break
        j=m.end(); mk=strmask(out)
        if mk[m.start()]: pos=j; continue
        # read comma-separated names
        k=j
        while True:
            w=re.compile(r'[\w.]+').match(out,k)
            if not w: break
            end=w.end(); c=re.compile(r'\s*,\s*').match(out,end)
            if c and re.compile(r'[A-Za-z_]').match(out,c.end()): k=c.end(); continue
            break
        mw=re.compile(r'[\w.]+').match(out,k)
        if not mw: pos=j; continue
        W=mw.group(0); a=mw.start(); rest=out[mw.end():]
        if m.group(1).startswith('from') and '.' in W: W=W.split('.')[0]
        cut=None
        dm=re.match(r'^(\w+)\1\.',W)
        ALIAS=('np','pd','plt','sns','px','go','st','tf','nx','sk')
        if out[mw.end():mw.end()+1]=='@': cut=len(W)
        elif m.group(1).rstrip().endswith('as') and not re.search(r'(?<![\w.])'+re.escape(W)+r'(?![\w])',rest):
            for al in sorted(ALIAS,key=len,reverse=True):
                if W.startswith(al) and len(W)>len(al) and re.search(r'(?<![\w.])'+al+r'[.(]',rest): cut=len(al); break
            if cut is None:
                for al in sorted(ALIAS,key=len,reverse=True):
                    if W.startswith(al) and len(W)>len(al): cut=len(al); break
        if cut is not None: pass
        elif dm and not m.group(1).startswith('from') : cut=len(dm.group(1))
        elif re.search(r'(?<![\w.])'+re.escape(W)+r'(?![\w])',rest) and '.' not in W: pass
        elif '.' not in W:
            for kk in range(len(W)-1,0,-1):
                nm=W[:kk]
                if (W[kk].isalpha() or W[kk]=='_') and not _kw.iskeyword(nm) and re.search(r'(?<![\w.])'+re.escape(nm)+r'(?![\w])',out[mw.start()+kk:]):
                    cut=kk; break
        if cut:
            out=out[:a+cut]+'\n'+out[a+cut:]; pos=a+cut+1
        else: pos=mw.end()
    return out
def reflow(code,n0=None):
    if (code.count('\n') if n0 is None else n0)>3 or len(code)<40: return code,True
    m=strmask(code); cuts=set()
    for r in re.finditer(r' {4,}(?=\S)',code):
        if not m[r.start()]: cuts.add(r.start())
    def variants(v):
        pats=[BOUND[0]]
        if v>=1: pats.append(BOUND[1])
        if v>=2: pats.append(KW)
        res=set()
        for pt in pats:
            for r in pt.finditer(code):
                if not m[r.start()]: res.add(r.start())
        return res
    for v in (0,1,2):
        cs=cuts|variants(v); out=[];last=0
        for pos in sorted(cs):
            out.append(code[last:pos]); out.append('\n'); last=pos
        out.append(code[last:]); t=''.join(out)
        t='\n'.join(x.rstrip() for x in t.split('\n'))
        t=re.sub(r'\n{2,}','\n',t)
        try: ast.parse(t); return t,True
        except Exception: pass
    # repair glued identifiers: try newline splits on the failing line
    for _ in range(12):
        try: ast.parse(t); return t,True
        except SyntaxError as e:
            ln=(e.lineno or 1)-1; lines=t.split('\n')
            if ln>=len(lines): break
            line=lines[ln]; mk=strmask(line); best=None
            for k in range(1,len(line)):
                if mk[k] or not (line[k-1].isalnum() or line[k-1] in ')]}"\'_') or not (line[k].isalpha() or line[k]=='@'): continue
                cand=lines[:ln]+[line[:k].rstrip(),line[k:]]+lines[ln+1:]
                try: ast.parse('\n'.join(cand)); best=(k,10**9); break
                except SyntaxError as e2:
                    sc=e2.lineno or 0
                    if sc>ln+1 and (best is None or sc>best[1]): best=(k,sc)
                except Exception: pass
            if best is None: break
            k=best[0]; lines=lines[:ln]+[line[:k].rstrip(),line[k:]]+lines[ln+1:]; t='\n'.join(lines)
    return t,False
def lang(code,info):
    info=info.strip().lower()
    m={'python':'python','py':'python','bash':'bash','sh':'bash','json':'json','sql':'sql','yaml':'yaml','yml':'yaml','js':'js','javascript':'js','ts':'ts','tsx':'ts','typescript':'ts','http':'http','toml':'env','dockerfile':'text','text':'text','html':'text'}
    if info in m: return m[info]
    s=code.strip()
    if s.startswith('{') or s.startswith('['): 
        try: json.loads(s); return 'json'
        except Exception: pass
    if re.match(r'(pip|python|pytest|docker|npm|git|streamlit|locust|ruff|mypy|curl|uvicorn|celery|kubectl)\b',s): return 'bash'
    if re.search(r'^(SELECT|WITH|CREATE|ALTER|INSERT|UPDATE)\b',s,re.M): return 'sql'
    if re.search(r'(^|\n)\s*(import |from \w+ import|def |class |@\w+|print\(|async def)',s) or re.search(r'\w+ = [\w\[({"\']',s) and ('(' in s): return 'python'
    if re.search(r'^(FROM|services:|name:|\[)',s,re.M): return 'yaml' if 'services:' in s or 'name:' in s else 'text'
    return 'text'
def table(rows):
    hdr=[c.strip() for c in rows[0].strip().strip('|').split('|')]
    body=[[c.strip() for c in r.strip().strip('|').split('|')] for r in rows[2:]]
    def isnum(col):
        vals=[b[col] for b in body if col<len(b)]
        return bool(vals) and all(re.fullmatch(r'[-−+₹$]?[\d,.]+\s*(%|ms|s|MB|GB|x|×|L|lakh)?',v.replace('`','')) for v in vals)
    nums=[isnum(i) for i in range(len(hdr))]
    h=''.join('<th%s>%s</th>'%(' class="num"' if nums[i] else '',inline(c)) for i,c in enumerate(hdr))
    b=''.join('<tr>'+''.join('<td%s>%s</td>'%(' class="num"' if i<len(nums) and nums[i] else '',inline(c)) for i,c in enumerate(r))+'</tr>' for r in body)
    return '<div class="tbl"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'%(h,b)
def level(q):
    ql=q.lower()
    if any(w in ql for w in ['how do you','how would','scenario']): return 'Scenario-based'
    if ql.startswith(('what is','what are','what does')): return 'Beginner'
    return 'Intermediate'
def convert(n,src):
    global MATH; MATH=[]
    lines=open(src,encoding='utf-8').read().split('\n')
    out=[];bad=[];i=0;N=len(lines)
    para=[];section_open=False;qa_mode=None;qcount=0;scount=0;zone=False;part_idx=0;title_skipped=False
    def flush():
        nonlocal para
        if para:
            out.append('<p>'+inline(' '.join(para))+'</p>'); para=[]
    def strip(s): return re.sub(r'^\s*#+\s*','',s).replace('**','').replace('&#x20;',' ').strip()
    sample_next=False
    while i<N:
        ln=lines[i]; s=ln.strip()
        if s.startswith('```'):
            flush(); info=s[3:]; j=i+1; buf=[]
            while j<N and not lines[j].strip().startswith('```'): buf.append(lines[j]); j+=1
            code='\n'.join(buf).replace('&#x20;',' ')
            code=code.rstrip()
            L=lang(code,info)
            if L in('python',) or (L=='text' and re.search(r'(^|\n)\s*(import|def |class )',code)):
                n0=code.count('\n'); code=fix_glue(code) if n0<=3 else code
                code,ok=reflow(code,n0)
                if not ok: bad.append('%s:%d'%(os.path.basename(src),i+1)); TRUNC.append(len(out))
                L='python'
            if code.startswith('# ') and L=='text' and 'pip' in code: L='bash'
            attr=' data-kind="terminal"' if L=='bash' else ''
            out.append('<pre class="code" data-lang="%s"%s><code>%s</code></pre>'%(L,attr,esc(code)))
            if L=='python' and TRUNC and TRUNC[-1]==len(out)-1:
                out.append('<aside class="callout note" data-title="Editor\'s note"><p>The source text of this snippet ends here; the remainder of the original listing was not included in the supplied material.</p></aside>')
            i=j+1; continue
        if s.startswith('|') and i+1<N and re.match(r'^\s*\|[\s:|-]+\|\s*$',lines[i+1]):
            flush(); j=i; rows=[]
            while j<N and lines[j].strip().startswith('|'): rows.append(lines[j]); j+=1
            if qa_mode=='qa' and len(rows[0].split('|'))>=4 and 'nterview' in rows[0]:
                for r in rows[2:]:
                    c=[x.strip() for x in r.strip().strip('|').split('|')]
                    qcount+=1
                    out.append('<details class="qa" id="q%d-%d" data-level="%s"><summary><span class="q-num">Q%d</span><span class="q-text">%s</span></summary><div class="ans"><p>%s</p></div></details>'%(n,qcount,level(c[0]),qcount,inline(c[0]),inline(c[1])))
            else:
                cls='tbl revision-block' if qa_mode=='rev' else 'tbl'
                t=table(rows)
                if qa_mode=='prio': t=re.sub(r'<td>(Very High|High|Medium to High|Medium|Low)</td>',lambda m:'<td><span class="prio" data-p="%s">%s</span></td>'%(m.group(1),m.group(1)),t)
                if qa_mode=='rev': t=t.replace('<div class="tbl">','<div class="tbl revision-block">',1)
                out.append(t)
            i=j; continue
        if re.match(r'^#\s',s):
            flush(); t=strip(s)
            if re.match(r'(Topic \d+|Phase \d)',t) : i+=1; continue
            if re.match(r'(Preparation Progress|Next:)',t) or 'Phase 2 Completed' in t:
                break
            m=re.match(r'Part ([A-Z]+):\s*(.*)',t)
            if m:
                part_idx+=1; qa_mode=None
                out.append('<div class="ch-part" id="c%d-p%s"><span class="ch-part-label">Part %s</span> %s</div>'%(n,m.group(1).lower(),m.group(1),inline(m.group(2))))
                if re.search(r'Interview Questions and Answers',m.group(2)): qa_mode='qa'; out.append('<div class="qa-toolbar"></div>')
                if re.search(r'Scenario',m.group(2)): qa_mode='scen'; out.append('<div class="qa-toolbar"></div>')
            elif t.startswith('Revision Cheat'):
                qa_mode='rev'; out.append('<h2 id="s%d-rev"><span class="sec-num">★</span> Revision Cheat Sheet</h2>'%n)
            elif t.startswith('What Should You Prioritize'):
                qa_mode='prio'; out.append('<h2 id="s%d-prio"><span class="sec-num">★</span> What to prioritize for the interview</h2>'%n)
            elif t.startswith('The Most Important Takeaway'):
                out.append('<h3>The most important takeaway</h3>')
            else:
                if not LEGACY or len(t)>25 or t.endswith('.'): out.append('<p><strong>%s</strong></p>'%inline(t))
            i+=1; continue
        m=re.match(r'^##\s+(.*)',s)
        if m:
            flush(); t=strip(s); zone=False
            mm=re.match(r'(\d+)\.(\d+)\s+(.*)',t)
            sm=re.match(r'(?:Scenario|Question) (\d+):\s*(.*)',t)
            if mm:
                qa_mode=None if qa_mode in('rev','prio') else qa_mode
                out.append('<h2 id="s%s-%s"><span class="sec-num">%s.%s</span> %s</h2>'%(mm.group(1),mm.group(2),mm.group(1),mm.group(2),inline(mm.group(3))))
                zone=bool(WIDGET.search(t))
            elif sm:
                k=int(sm.group(1)); title=sm.group(2)
                # answer = following content until next heading
                j=i+1; buf=[]
                while j<N and not re.match(r'^#{1,2}\s',lines[j]): buf.append(lines[j]); j+=1
                paras=[p.strip() for p in '\n'.join(buf).split('\n\n') if p.strip()]
                paras=[re.sub(r'^\*\*(?:Suggested answer|Answer):\*\*\s*','',p) for p in paras]
                paras=[p for p in paras if p and p not in ('**Suggested answer:**','**Answer:**')]
                out.append('<details class="qa" id="q%d-s%d" data-level="Scenario-based"><summary><span class="q-num">S%d</span><span class="q-text">%s</span></summary><div class="ans">%s</div></details>'%(n,k,k,inline(title),''.join('<p>'+inline(p.replace('\n',' '))+'</p>' for p in paras)))
                i=j; continue
            else:
                out.append('<h3>%s</h3>'%inline(t))
                zone=bool(WIDGET.search(t))
            i+=1; continue
        m=re.match(r'^(#{3,4})\s+(.*)',s)
        if m:
            flush(); t=strip(s); zone=bool(WIDGET.search(t))
            out.append('<h%d>%s</h%d>'%(len(m.group(1)) if len(m.group(1))==3 else 4,inline(t),len(m.group(1)) if len(m.group(1))==3 else 4)); i+=1; continue
        m=re.match(r'^\\\\\[\s*(.*?)\s*\\\\\]\s*$',s)
        if m:
            flush(); out.append('<tex-block>%s</tex-block>'%texfix(m.group(1))); i+=1; continue
        if s.startswith('\\\\[') :
            flush(); j=i; buf=[]
            while j<N:
                buf.append(lines[j])
                if lines[j].strip().endswith('\\\\]'): break
                j+=1
            t=' '.join(buf).strip(); t=t[3:-3].strip()
            out.append('<tex-block>%s</tex-block>'%texfix(t)); i=j+1; continue
        if re.fullmatch(r'\*\*[^*]+\*\*',s) and not zone and (not LEGACY or FLOWS):
            # pipeline: repeated "**Label**" + one description line -> vertical flow diagram
            BOLD=re.compile(r'\*\*[^*]+\*\*')
            steps=[]; j=i
            while j<N and BOLD.fullmatch(lines[j].strip()):
                k=j+1
                while k<N and not lines[k].strip(): k+=1
                if k>=N: break
                d=lines[k].strip()
                if not re.match(r'\*\*[A-Za-z]',lines[j].strip()) or BOLD.fullmatch(d) or d.startswith(('#','|','```','>','-','*','!','[')) or re.match(r'^\d+\.\s',d): break
                steps.append((lines[j].strip()[2:-2].replace('&#x20;',' ').strip(),d))
                j=k+1
                while j<N and not lines[j].strip(): j+=1
            if len(steps)>=3:
                flush()
                out.append('<figure class="fig"><ol class="flow">'+''.join('<li><strong>%s</strong><br>%s</li>'%(inline(a),inline(b)) for a,b in steps)+'</ol></figure>')
                i=j; continue
        if re.match(r'^(-|\*)\s+',s) or re.match(r'^\d+\.\s+',s):
            flush(); ordered=bool(re.match(r'^\d+\.\s',s)); items=[]
            while i<N and (re.match(r'^(-|\*)\s+',lines[i].strip()) or (ordered and re.match(r'^\d+\.\s+',lines[i].strip()))):
                items.append(re.sub(r'^((-|\*)|\d+\.)\s+','',lines[i].strip())); i+=1
            tag='ol' if ordered else 'ul'
            out.append('<%s>%s</%s>'%(tag,''.join('<li>'+inline(x)+'</li>' for x in items),tag)); continue
        if s.startswith('>'):
            flush(); buf=[]
            while i<N and lines[i].strip().startswith('>'):
                buf.append(re.sub(r'^>\s?','',lines[i].strip())); i+=1
            paras=[p.strip() for p in ' '.join(x if x else '\n\n' for x in buf).split('\n\n')]
            paras=[p for p in paras if p]
            first=paras[0] if paras else ''
            cls='sample' if re.match(r'(In my|I |My |I\'|Suppose|Imagine)',first) and len(paras)>1 else ''
            body=''.join('<p>'+inline(p)+'</p>' for p in paras)
            out.append('<blockquote%s>%s</blockquote>'%(' class="sample"' if cls else '',body)); continue
        if not s or s=='---':
            flush(); i+=1; continue
        if re.match(r'^\[image\]|^(SciPy|plotly\.com|Streamlit Docs|Matplotlib|seaborn|PostgreSQL|MDN|TanStack|Plotly Dash)[^.]{0,60}$',s): i+=1; continue
        if zone and not NOZONE and len(s)<70 and not s.endswith('.'):
            i+=1; continue
        if re.match(r'^This may or may not',s): i+=1; continue
        para.append(s); i+=1
    flush()
    return '\n'.join(out),bad
if __name__=='__main__':
    n=int(sys.argv[1]); h,bad=convert(n,ROOT+'sources/section-%02d.md'%n)
    parts=re.split(r'(?=<h2 id=)',h); head=parts[0]; secs=parts[1:]
    k=3 if len(secs)>45 else 2; per=(len(secs)+k-1)//k
    chunks=[head+''.join(secs[:per])]+[''.join(secs[per*x:per*(x+1)]) for x in range(1,k)]
    for idx,c in enumerate(chunks):
        if c.strip(): open(ROOT+'content/chapters/ch%02d-%s.html'%(n,'abcd'[idx]),'w',encoding='utf-8').write(c+'\n')
    print(n,'sections',len(secs),'qa',h.count('<details class="qa"'),'bad',bad)
