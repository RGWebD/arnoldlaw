import os,re,json,collections,sys
from bs4 import BeautifulSoup
D=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'docs')
pages=[os.path.relpath(os.path.join(r,f),D) for r,_,fs in os.walk(D) for f in fs if f.endswith('.html')]
bad=[];titles=collections.Counter();descs=collections.Counter()
HEDGE=re.compile(r"per their|from their site|their website|according to (their|the firm)|please confirm|as published|arnoldlawyers\.com|lorem ipsum|YOUR BUSINESS ADDRESS",re.I)
BAR=re.compile(r"\b(expert|expertise|specialist|speciali[sz]\w*|best|guarantee[ds]?|leading|skilled|aggressive\w*|top-notch|highly qualified|results you deserve|thousands of cases)\b",re.I)
ALLOW=re.compile(r"cannot guarantee( results)?|can guarantee an outcome|guarantee an outcome|best possible result|rights guaranteed|best interests?( of)?|\bbest\b(?= time)",re.I)
for p in sorted(pages):
    h=open(os.path.join(D,p)).read(); s=BeautifulSoup(h,'html.parser')
    t=s.title.string if s.title else ''; titles[t]+=1
    md=s.find('meta',attrs={'name':'description'}); descs[md['content'] if md else '']+=1
    for sc in s.find_all('script',type='application/ld+json'):
        try: json.loads(sc.string)
        except Exception as e: bad.append((p,'ldjson',str(e)))
    for sc in s.find_all('script'): sc.extract()
    txt=s.get_text(' ')
    m=HEDGE.search(txt)
    if m: bad.append((p,'hedge',txt[max(0,m.start()-60):m.end()+40]))
    for m in BAR.finditer(ALLOW.sub('',txt)): bad.append((p,'bar',m.group(0)))
    if re.search(r'\{[A-Z_]+\}',txt): bad.append((p,'placeholder',''))
    ids=[e['id'] for e in s.find_all(id=True)]; d=[i for i,c in collections.Counter(ids).items() if c>1]
    if d: bad.append((p,'dupid',d))
    srcs=[i['src'] for i in s.find_all('img') if '/img/' in i.get('src','') or i.get('src','').startswith(('img/','../img/'))]
    dd=[x for x,c in collections.Counter(srcs).items() if c>1]
    if dd: bad.append((p,'dupimg',dd))
    base=os.path.dirname(os.path.join(D,p))
    for e in s.find_all(['a','img','link','script']):
        u=e.get('href') or e.get('src')
        if not u or re.match(r'(https?:|mailto:|tel:|sms:|data:|#)',u): continue
        path=u.split('#')[0].split('?')[0]
        if not path: continue
        f=os.path.normpath(os.path.join('/workspace/arnoldlaw-web17/serve',path.lstrip('/'))) if path.startswith('/') else os.path.normpath(os.path.join(base,path))
        if os.path.isdir(f): f=os.path.join(f,'index.html')
        if not os.path.exists(f): bad.append((p,'deadlink',u))
        frag=u.split('#')[1] if '#' in u else None
        if frag and path.endswith('.html') and os.path.exists(f) and not path.startswith('/'):
            if f'id="{frag}"' not in open(f).read(): bad.append((p,'deadanchor',u))
for t,c in titles.items():
    if c>1: bad.append(('*','duptitle',t))
for t,c in descs.items():
    if c>1: bad.append(('*','dupdesc',t[:80]))
print(len(pages),'pages;',len(bad),'issues')
for b in bad[:80]: print(b)
