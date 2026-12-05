# ---------- WEB-17: full content library (exec'd inside build.py; shares its globals) ----------
from bs4 import BeautifulSoup as _BS
CONTENT=json.load(open(os.path.join(ROOT,'content','articles.json')))
GROUPS={
 'criminal':{'name':'Criminal defense','short':'Criminal','hub':'criminal-law/index.html','who':'jimmy','photos':['doors','flags','tower','lectern','chouse','seal','court'],'word':'STATE v.',
   'lead':'Juvenile, misdemeanor and felony charges in Clay, Duval and St. Johns counties, from DUI and drug offenses to violent and sex crimes. Jimmy Arnold handles the firm\'s criminal defense work.'},
 'family':{'name':'Family law','short':'Family','hub':'family-law/index.html','who':'jim','photos':['shake','conf','wait','jimsign','hist','portico'],'word':'IN RE:',
   'lead':'Divorce, custody and timesharing, support, adoption, prenuptial agreements and name changes. Jim Arnold handles the firm\'s family law work.'},
 'estate':{'name':'Probate & estate planning','short':'Estates','hub':'estate-planning/index.html','who':'both','photos':['library','jimhist','conf','door','seal','hist','jim'],'word':'ESTATE',
   'lead':'Wills, trusts, powers of attorney, Medicaid planning, guardianship and probate. Jim Arnold handles estate planning and Jimmy Arnold handles probate.'},
 'realestate':{'name':'Real estate law','short':'Real estate','hub':'real-estate-law/index.html','who':'jim','photos':['portico','street','door','tower'],'word':'DEED',
   'lead':'Home purchases, title and closings (including mail-away closings), title insurance and foreclosure defense. Jim Arnold handles the firm\'s real estate law.'},
 'injury':{'name':'Injury & accidents','short':'Injury','hub':'injury/index.html','who':None,'photos':['street','wait','flags'],'word':'CLAIM',
   'lead':'Personal injury, medical malpractice and workers\' compensation questions. Call the office to talk through what happened.'},
}
ARTS=CONTENT['articles']; HUBC=CONTENT['hubs']; EXTRA=CONTENT['extra']
BYG={g:[a for a in ARTS if a['group']==g] for g in GROUPS}
def _plain(h): return re.sub(r'\s+',' ',_BS(h,'html.parser').get_text()).strip()
def _slug(t): return re.sub(r'[^a-z0-9]+','-',t.lower()).strip('-')[:60]
def _who(a):
    g=GROUPS[a['group']]['who']
    if a['group']=='estate': return 'jimmy' if a['sub'].startswith('Probate') else 'jim'
    return g
def _sent(h):
    return re.split(r'(?<=[.!?])\s+(?=[A-Z“"(<])',h)
def lead_split(blocks):
    """Take the opening sentences of the first paragraph as the hero lead; return (lead_text, remaining_blocks)."""
    bl=[dict(b) for b in blocks]
    for i,b in enumerate(bl):
        if b['t']!='p': continue
        ss=_sent(b['h']); take=[]
        while ss and (not take or len(_plain(' '.join(take)))<150):
            if len(_plain(' '.join(take+[ss[0]])))>300 and take: break
            take.append(ss.pop(0))
        lead=_plain(' '.join(take))
        if len(lead)>300: lead=lead[:297].rsplit(' ',1)[0]+'…'; return lead,bl
        if ss: bl[i]={'t':'p','h':str(_BS(' '.join(ss),'html.parser'))}
        else: bl.pop(i)
        return lead,bl
    return '',bl
def meta_desc(t,extra=''):
    t=(t+' '+extra).strip()
    return t if len(t)<=158 else t[:155].rsplit(' ',1)[0]+'…'
def render_blocks(blocks,toc=None):
    out=[];seen=set()
    for b in blocks:
        if b['t'] in('h2','h3'):
            i=_slug(b['h']) or 'sec'; k=i;n=2
            while k in seen: k=f'{i}-{n}';n+=1
            seen.add(k)
            if toc is not None and b['t']=='h2': toc.append((k,b['h']))
            out.append(f'<{b["t"]} id="{k}">{E(b["h"])}</{b["t"]}>')
        elif b['t']=='p': out.append(f'<p>{b["h"]}</p>')
        else: out.append(f'<{b["t"]}>'+''.join(f'<li>{x}</li>' for x in b['i'])+f'</{b["t"]}>')
    return '\n'.join(out)
def faq_from(blocks,maxn=8):
    qs=[]
    for i,b in enumerate(blocks):
        if b['t'] in('h2','h3') and b['h'].strip().endswith('?'):
            ans=[]
            for c in blocks[i+1:]:
                if c['t'] in('h2','h3'): break
                ans.append(_plain(c['h']) if c['t']=='p' else '; '.join(_plain(x) for x in c['i']))
                if len(' '.join(ans))>500: break
            a=' '.join(ans).strip()
            if len(a)>40: qs.append((b['h'].strip(),a if len(a)<=700 else a[:697].rsplit(' ',1)[0]+'…'))
        if len(qs)>=maxn: break
    return qs
def att_card(k):
    if k is None:
        return f'<div class="ar-card"><p class="ar-k">Counsel</p><p class="ar-n">Ask the office</p><p class="ar-s">Call and describe what happened. The office will tell you whether the firm can help with your matter.</p></div>'
    if k=='both':
        return f'<div class="ar-card"><p class="ar-k">Counsel</p><p class="ar-n"><a href="attorneys.html#jim">Jim Arnold</a> &amp; <a href="attorneys.html#jimmy">Jimmy Arnold</a></p><p class="ar-s">Estate planning · Probate</p></div>'
    a=ATT[k]
    return f'<div class="ar-card"><p class="ar-k">Counsel</p><p class="ar-n"><a href="attorneys.html#{k}">{E(a["name"])}</a></p><p class="ar-s">{E(a["legal"])} · admitted to The Florida Bar {a["admitted"]}</p></div>'
def crumbs3(trail):
    items=[{"@type":"ListItem","position":1,"name":"Home","item":BASE}]+[{"@type":"ListItem","position":i+2,"name":n,"item":BASE+u} for i,(u,n) in enumerate(trail)]
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items}
def svc_schema(name,url,desc,g):
    return {"@context":"https://schema.org","@type":"Service","name":name,"serviceType":GROUPS[g]['name'] if g else name,"url":BASE+url,"description":desc,"provider":{"@id":BASE+"#firm"},
            "areaServed":[{"@type":"AdministrativeArea","name":f"{c} County, Florida"} for c in COUNTIES+['Putnam']]}
def firm_ref():
    s=schema_firm(); return {k:s[k] for k in ("@context","@type","@id","name","url","telephone","address","geo","openingHoursSpecification","areaServed","image","logo")}
def related_cards(items,cls=''):
    return '<div class="rcards">'+''.join(f'<a class="rcard rv {cls}" href="{a["path"]}" style="--i:{i%6}"><span class="rc-doc">Doc. {i+1:02d} · {E(a["sub"])}</span><span class="rc-t">{E(a["label"])}</span><span class="rc-x">{E(a.get("excerpt",""))}</span><span class="rc-go">{I["arrow"]}</span></a>' for i,a in enumerate(items))+'</div>'
exec(open(os.path.join(ROOT,'content','leads.py')).read())
for g,L in BYG.items():
    for a in L:
        k=a['path'].split('/')[-1][:-5]
        assert k in LEADS, k
        a['lead']=LEADS[k]; a['excerpt']=LEADS[k]
def article_page(a,idx):
    g=a['group'];G_=GROUPS[g];photo=G_['photos'][idx%len(G_['photos'])]
    lead=a['lead'];bl=a['blocks'];toc=[]
    body=render_blocks(bl,toc);faq=faq_from(a['blocks'])
    sibs=[x for x in BYG[g] if x['sub']==a['sub'] and x is not a]
    others=[x for x in BYG[g] if x['sub']!=a['sub']]
    rel=(sibs+others)[:6]
    who=_who(a)
    toc_html=''.join(f'<li><a href="#{k}">{E(t)}</a></li>' for k,t in toc[:16])
    side=f'''<aside class="art-side" aria-label="About this matter">{att_card(who)}
<div class="ar-cta">{btn_call('sm')}<a class="btn ghost sm" href="contact.html#intake">{I["file"]}<span>Request a consultation</span></a><p class="fine">{status()}</p></div>
{f'<nav class="ar-toc" aria-label="On this page"><p class="ar-k">On this page</p><ol>{toc_html}</ol></nav>' if len(toc)>1 else ''}
<nav class="ar-file" aria-label="{E(a['sub'])}"><p class="ar-k">In this file · {E(a['sub'])}</p><ul>{''.join(f'<li><a href="{x["path"]}">{E(x["label"])}</a></li>' for x in [y for y in BYG[g] if y['sub']==a['sub']])}</ul><a class="ar-hub" href="{G_['hub']}">{I["arrow"]}<span>All {len(BYG[g])} {E(G_['name'].lower())} pages</span></a></nav></aside>'''
    mtoc=f'<details class="m-toc"><summary>On this page · {len(toc)} sections</summary><ol>{toc_html}</ol></details>' if len(toc)>1 else ''
    title=f'{a["label"]} | {G_["name"]} | Arnold Law, Green Cove Springs FL'
    if len(title)>70: title=f'{a["label"]} | Arnold Law, Green Cove Springs FL'
    desc=meta_desc(lead or G_['lead'])
    trail=[('practice-areas.html','Practice areas'),(G_['hub'],G_['name']),(a['path'],a['label'])]
    t=phero(G_['short'],E(a['label']),E(lead),photo,a['label'],'Filed',chr(65+idx%26),trail=trail[:2])+f'''
<section class="sec art"><div class="wrap art-g"><article class="prose" aria-label="{E(a['label'])}">{mtoc}{body}
<div class="art-note"><p><strong>General information, not legal advice.</strong> Florida statutes, penalties and procedures change, and every case turns on its own facts. {NOT_ADVICE}</p></div></article>{side}</div></section>
<section class="sec sec-rel"><div class="wrap">{sec_h("Related files · "+G_['name'],"Keep reading.")}{related_cards(rel)}<p class="rel-more"><a class="btn ghost" href="{G_['hub']}">{I["arrow"]}<span>Open the full {E(G_['name'].lower())} file</span></a> <a class="btn ghost" href="library.html">{I["file"]}<span>Search the legal library</span></a></p></div></section>
{cta_band("Talk to the attorney who handles "+E(a['label'].lower())+" matters." if who else "Tell the office what happened.","Call the office, or start an intake sheet and bring it to your consultation.",G_['word'])}'''
    sch=[firm_ref(),svc_schema(a['label'],a['path'],desc,g),crumbs3(trail),{"@context":"https://schema.org","@type":"WebPage","name":a['label'],"url":BASE+a['path'],"isPartOf":{"@id":BASE+"#website"},"about":{"@id":BASE+"#firm"},"inLanguage":"en-US"}]
    if len(faq)>=2: sch.append(schema_faq(faq))
    return page(a['path'],title,desc,a['path'],t,sch)
def hub_page(g):
    G_=GROUPS[g];arts=BYG[g];h=HUBC[g];toc=[]
    subs=[]
    for a in arts:
        if a['sub'] not in subs: subs.append(a['sub'])
    idx=''
    n=0
    for si,s in enumerate(subs):
        items=[a for a in arts if a['sub']==s]
        idx+=f'<section class="hub-grp rv" id="part-{si+1}"><h3><span>Part {si+1:02d}</span> {E(s)}</h3>'+related_cards(items)+'</section>'
    prose=render_blocks(h['blocks'],toc) if h['blocks'] else ''
    pid={'criminal':['criminal','dui'],'family':['family'],'estate':['estate'],'realestate':['realestate'],'injury':[]}[g]
    pr=[p for p in PRACTICE if p['id'] in pid]
    lists=''.join(f'<div class="hub-list"><p class="ar-k">{E(p["tab"])} · matters handled</p><ul class="dk-list cols">{"".join(f"<li>{E(x)}</li>" for x in p["items"])}</ul></div>' for p in pr)
    if g=='injury': lists='<div class="hub-list"><p class="ar-k">Injuries & accidents</p><ul class="dk-list cols">'+''.join(f'<li>{x}</li>' for x in ['Car accidents','Motorcycle accidents','Truck accidents','Cruise ship injuries','Bus injuries','Slip and fall accidents','Dog bites','Brain injuries','Workplace injuries','Wrongful death','Medical malpractice injuries'])+'</ul></div>'
    fq_key={'criminal':'Criminal defense','family':'Family law','estate':'Probate & estate planning','realestate':'Real estate'}.get(g)
    fq=FAQ.get(fq_key,[]) if fq_key else []
    fq_html=(f'<section class="fq rv hub-fq"><h2>Common questions</h2>'+''.join(f'<details><summary>{E(q)}</summary><p>{E(x)}</p></details>' for q,x in fq)+'</section>') if fq else ''
    who=G_['who']
    t=phero(G_['short'],E(G_['name']),E(G_['lead']),G_['photos'][0],G_['name'],'Indexed','§',trail=[('practice-areas.html','Practice areas')])+f'''
<section class="sec hub-idx"><div class="wrap">{sec_h(f"File index · {len(arts)} pages",f"Everything in the {E(G_['name'].lower())} file.","Every topic from the firm's library, grouped the way you'd look for it.")}
<nav class="jump" aria-label="Jump to a group">{''.join(f'<a href="#part-{i+1}">{E(s)}</a>' for i,s in enumerate(subs))}</nav>
{idx}</div></section>
<section class="sec art hub-prose"><div class="wrap art-g"><article class="prose">{lists}{('<h2 id="overview">Overview</h2>'+prose) if prose else ''}{fq_html}
<div class="art-note"><p><strong>General information, not legal advice.</strong> {NOT_ADVICE}</p></div></article>
<aside class="art-side">{att_card(who)}<div class="ar-cta">{btn_call('sm')}<a class="btn ghost sm" href="contact.html#intake">{I["file"]}<span>Request a consultation</span></a><p class="fine">{status()}</p></div>
<nav class="ar-file" aria-label="Other practice areas"><p class="ar-k">Other files</p><ul>{''.join(f'<li><a href="{GROUPS[k]["hub"]}">{E(GROUPS[k]["name"])}</a></li>' for k in GROUPS if k!=g)}<li><a href="payment-plans.html">Payment plans</a></li><li><a href="library.html">Legal library (all pages)</a></li></ul></nav></aside></div></section>
{cta_band("Open your "+E(G_['short'].lower())+" file with us.","Call the office, or start an intake sheet and bring it to your consultation.",G_['word'])}'''
    items=[{"@type":"ListItem","position":i+1,"url":BASE+a['path'],"name":a['label']} for i,a in enumerate(arts)]
    sch=[firm_ref(),svc_schema(G_['name'],G_['hub'],G_['lead'],g),crumbs3([('practice-areas.html','Practice areas'),(G_['hub'],G_['name'])]),{"@context":"https://schema.org","@type":"ItemList","name":G_['name']+" library","itemListElement":items}]
    if fq: sch.append(schema_faq(fq))
    return page(G_['hub'],f'{G_["name"]} Attorney | Green Cove Springs & Clay County | Arnold Law',meta_desc(G_['lead']),G_['hub'],t,sch)
def simple_page(path,tab,title,lead,photo,blocks,ptitle,pdesc,extra_html='',side_extra=''):
    toc=[];body=render_blocks(blocks,toc)
    toc_html=''.join(f'<li><a href="#{k}">{E(t)}</a></li>' for k,t in toc[:18])
    t=phero(tab,title,lead,photo,tab,'On file','¶')+f'''
<section class="sec art"><div class="wrap art-g"><article class="prose">{extra_html}{body}</article>
<aside class="art-side">{side_extra}<div class="ar-cta">{btn_call('sm')}<a class="btn ghost sm" href="contact.html#intake">{I["file"]}<span>Request a consultation</span></a><p class="fine">{status()}</p></div>{f'<nav class="ar-toc" aria-label="On this page"><p class="ar-k">On this page</p><ol>{toc_html}</ol></nav>' if len(toc)>1 else ''}</aside></div></section>'''
    return t
def payment_page():
    bl=EXTRA['/about-us/payment-plans']['blocks']
    lead,bl2=lead_split(bl)
    t=simple_page('payment-plans.html','Payment plans','Payment plans',E(lead),'lectern',bl2,'','',
      extra_html='',side_extra=att_card('jimmy'))+cta_band("Ask about a payment plan.","Payment plans can be discussed at your free consultation, in the office or by phone.","PLAN")
    return page('payment-plans.html','Payment Plans for Criminal Defense | Arnold Law, Green Cove Springs','Arnold Law accepts payment plans on criminal defense cases, including DUI, drug, battery, theft and other charges in Clay, Duval and St. Johns counties.','payment-plans.html',t,[firm_ref(),crumbs3([('payment-plans.html','Payment plans')])])
def legal_page():
    bl=[{'t':'h2','h':'Attorney advertising & disclaimers'},{'t':'p','h':E(DISCLAIMER)},{'t':'p','h':E(NOT_ADVICE)},{'t':'p','h':E(REVIEW_NOTE)},{'t':'p','h':f'Responsible attorney: Jim Arnold (L.J. Arnold III), Arnold Law, {E(ADDR)}.'},
        {'t':'h2','h':'Privacy policy'}]+[b for b in EXTRA['/privacy-policy']['blocks'] if not (b['t'] in('h2','h3') and 'privacy policy' in b['h'].lower())]+[{'t':'h2','h':'Terms of use'}]+[b for b in EXTRA['/terms-of-use']['blocks'] if not (b['t'] in('h2','h3') and 'terms' in b['h'].lower())]
    t=simple_page('legal.html','Legal notices','Legal notices, privacy &amp; terms','Attorney advertising disclaimers, the firm\'s privacy policy and the terms of use for this website.','seal',bl,'','')
    return page('legal.html','Legal Notices, Privacy Policy & Terms of Use | Arnold Law','Attorney advertising disclaimers, privacy policy and terms of use for the Arnold Law website, Green Cove Springs, Florida.','legal.html',t,[firm_ref(),crumbs3([('legal.html','Legal notices')])])
def library_page():
    cols=''
    for g,G_ in GROUPS.items():
        subs=[]
        for a in BYG[g]:
            if a['sub'] not in subs: subs.append(a['sub'])
        inner=''.join(f'<div class="cat-sub"><p class="cat-s">{E(s)}</p><ul>'+''.join(f'<li data-q="{E((a["label"]+" "+a["sub"]+" "+G_["name"]+" "+a.get("excerpt","")).lower())}"><a href="{a["path"]}">{E(a["label"])}</a></li>' for a in BYG[g] if a['sub']==s)+'</ul></div>' for s in subs)
        cols+=f'<section class="drawer rv" data-g="{g}"><header class="dr-h"><span class="dr-pull" aria-hidden="true"></span><h2><a href="{G_["hub"]}">{E(G_["name"])}</a></h2><span class="dr-n">{len(BYG[g])} cards</span></header>{inner}</section>'
    more=[('payment-plans.html','Payment plans'),('attorneys.html','The attorneys'),('about.html','The office'),('faq.html','FAQ'),('reviews.html','Reviews'),('contact.html','Contact'),('legal.html','Legal notices')]
    cols+=f'<section class="drawer rv" data-g="firm"><header class="dr-h"><span class="dr-pull" aria-hidden="true"></span><h2>The firm</h2><span class="dr-n">{len(more)} cards</span></header><div class="cat-sub"><ul>'+''.join(f'<li data-q="{E(l.lower())}"><a href="{h}">{E(l)}</a></li>' for h,l in more)+'</ul></div></section>'
    total=len(ARTS)+len(GROUPS)+len(more)
    t=phero('Legal library','The legal library',f'{len(ARTS)} in-depth pages on Florida criminal, family, probate, estate planning, real estate and injury law, written by the firm. Search the card catalog or browse by drawer.','library','Legal library','Indexed','L')+f'''
<section class="sec lib"><div class="wrap"><div class="lib-search rv"><label for="libq"><span class="ar-k">Search the card catalog</span></label><div class="lib-in"><input id="libq" type="search" placeholder="Try “DUI”, “custody”, “living trust”…" autocomplete="off"><span class="lib-count" aria-live="polite">{total} cards</span></div>
<div class="lib-chips" role="group" aria-label="Quick searches">{''.join(f'<button type="button" data-q="{q}">{q}</button>' for q in ['DUI','divorce','custody','probate','trust','drug','theft','Medicaid','foreclosure','expungement'])}</div></div>
<div class="catalog">{cols}</div><p class="lib-empty" hidden>No cards match that search. Try a shorter word, or <a href="contact.html">ask the office</a>.</p></div></section>
{cta_band("Didn't find your situation?","Every case is different. Call and describe what's going on.","INDEX")}'''
    return page('library.html','Legal Library | Florida Criminal, Family, Probate & Real Estate Law | Arnold Law',f'Browse {len(ARTS)} pages from Arnold Law on Florida criminal defense, DUI, divorce and custody, wills, trusts and probate, real estate and injury law.','library.html',t,[firm_ref(),crumbs3([('library.html','Legal library')])])
def more_pages():
    P={}
    for g in GROUPS:
        P[GROUPS[g]['hub']]=hub_page(g)
        for i,a in enumerate(BYG[g]): P[a['path']]=article_page(a,i)
    P['payment-plans.html']=payment_page(); P['legal.html']=legal_page(); P['library.html']=library_page()
    return P
PHUB={'criminal':'criminal-law/index.html','dui':'criminal-law/dui.html','family':'family-law/index.html','estate':'estate-planning/index.html','realestate':'real-estate-law/index.html'}
_IL={'Assault & battery':'criminal-law/assault.html','Burglary & theft':'criminal-law/burglary-theft.html','Domestic violence':'criminal-law/domestic-violence.html','Drug offenses & trafficking':'criminal-law/drug-offenses.html','Drug paraphernalia':'criminal-law/drug-paraphernalia.html','Expungement':'criminal-law/expungement.html','Hit and run':'criminal-law/hit-and-run.html','Juvenile offenses':'criminal-law/juvenile-offenses.html','Probation violation':'criminal-law/probation-violation.html','Sex crimes':'criminal-law/sex-crimes.html','Suspended license':'criminal-law/suspended-license.html','Traffic infractions':'criminal-law/traffic-infractions.html','Violating a restraining order':'criminal-law/violating-a-restraining-order.html','Weapons offenses':'criminal-law/weapons-offenses.html','Manslaughter & murder defense':'criminal-law/murder-manslaughter.html',
 'DUI':'criminal-law/dui.html','BUI (boating under the influence)':'criminal-law/dui.html','Florida drunk driving laws':'criminal-law/florida-drunk-driving-laws.html','Payment plans':'payment-plans.html',
 'Divorce, contested & uncontested':'family-law/divorce.html','Alimony':'family-law/alimony.html','Child custody & timesharing':'family-law/child-custody.html','Child support':'family-law/child-support.html','Modifications of orders':'family-law/modifications.html','Paternity':'family-law/index.html#overview','Adoption':'family-law/adoption.html','Name change':'family-law/name-change.html','Prenuptial agreements':'family-law/prenuptial-agreements.html','Relocation':'family-law/relocation.html','Separation':'family-law/separation.html','Mediation':'family-law/mediation.html','Gray divorce':'family-law/gray-divorce.html','Domestic violence injunctions':'criminal-law/domestic-violence.html',
 'Last will and testament':'estate-planning/last-will-and-testament.html','Living trust':'estate-planning/living-trust.html','Irrevocable trust':'estate-planning/irrevocable-trust.html','Living will':'estate-planning/living-will.html','Power of attorney':'estate-planning/power-of-attorney.html','Lady bird deed':'estate-planning/lady-bird-deed.html','Land trust':'estate-planning/land-trust.html','Special needs trust':'estate-planning/special-needs-trust.html','Gun trust':'estate-planning/gun-trust.html','Medicaid planning':'estate-planning/medicaid-planning.html','Elder law & guardianship':'estate-planning/elder-law-guardianship.html','Probate':'estate-planning/probate.html','Trust administration':'estate-planning/trust-administration.html','Digital assets & cryptocurrency':'estate-planning/digital-assets.html',
 'Home purchases':'real-estate-law/home-purchase.html','Title & closings':'real-estate-law/title-closings.html','Title insurance':'estate-planning/title-insurance.html','Mail-away closings':'real-estate-law/title-closings.html','Foreclosure defense':'real-estate-law/foreclosure-defense.html'}
def il(x): 
    h=_IL.get(x)
    return f'<li><a href="{h}">{E(x)}</a></li>' if h else f'<li>{E(x)}</li>'
