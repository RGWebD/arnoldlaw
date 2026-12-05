#!/usr/bin/env python3
"""Turn the crawled arnoldlawyers.com pages (WEB-17 crawl) into clean, Bar-filtered article blocks -> content/articles.json"""
import json,re,sys,os,html,collections
from bs4 import BeautifulSoup,NavigableString,Tag
OLD=sys.argv[1] if len(sys.argv)>1 else '/workspace/arnoldlaw-web17/old'
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
O='https://www.arnoldlawyers.com'
# old path -> (group, new path, menu label, subgroup)
G=collections.OrderedDict()
def add(g,sub,items):
    for old,new,label in items: G[old]=(g,new,label,sub)
add('criminal','Violent & personal offenses',[('/criminal-law/assault','criminal-law/assault.html','Assault'),('/criminal-law/battery','criminal-law/battery.html','Battery'),('/criminal-law/domestic-violence-defense','criminal-law/domestic-violence.html','Domestic violence'),('/criminal-law/violating-a-restraining-order','criminal-law/violating-a-restraining-order.html','Violating a restraining order'),('/criminal-law/florida-child-abuse-attorneys','criminal-law/child-abuse.html','Child abuse'),('/criminal-law/manslaughter-and-murder-defense','criminal-law/murder-manslaughter.html','Murder & manslaughter'),('/criminal-law/weapons-offenses','criminal-law/weapons-offenses.html','Weapons offenses')])
add('criminal','Drug offenses',[('/criminal-law/drug-offenses','criminal-law/drug-offenses.html','Drug offenses'),('/criminal-law/drug-trafficking','criminal-law/drug-trafficking.html','Drug trafficking'),('/criminal-law/possession-of-drug-paraphernalia','criminal-law/drug-paraphernalia.html','Drug paraphernalia')])
add('criminal','DUI, driving & traffic',[('/criminal-law/dui-defense','criminal-law/dui.html','DUI'),('/criminal-law/florida-drunk-driving-laws','criminal-law/florida-drunk-driving-laws.html','Florida drunk driving laws'),('/criminal-law/hit-and-run','criminal-law/hit-and-run.html','Hit and run'),('/criminal-law/suspended-license','criminal-law/suspended-license.html','Suspended license'),('/criminal-law/traffic-violations','criminal-law/traffic-infractions.html','Traffic infractions')])
add('criminal','Property & public-order offenses',[('/criminal-law/burglary-and-theft-defense','criminal-law/burglary-theft.html','Burglary & theft'),('/criminal-law/grand-theft-penalties','criminal-law/grand-theft-auto.html','Grand theft auto'),('/criminal-law/public-intoxication-and-disorderly-conduct','criminal-law/disorderly-conduct.html','Disorderly conduct & public intoxication')])
add('criminal','Sex offenses',[('/criminal-law/sex-crimes','criminal-law/sex-crimes.html','Sex crimes'),('/criminal-law/sexual-assault','criminal-law/sexual-assault.html','Sexual assault')])
add('criminal','Records, probation & guides',[('/criminal-law/juvenile-defense-attorneys','criminal-law/juvenile-offenses.html','Juvenile offenses'),('/criminal-law/violation-of-probation','criminal-law/probation-violation.html','Probation violation'),('/criminal-law/expungement-attorney-jacksonville','criminal-law/expungement.html','Expungement'),('/criminal-law/criminal-law-tips','criminal-law/criminal-law-tips.html','Criminal law tips')])
add('family','Divorce & separation',[('/family-law/divorce-guide','family-law/divorce.html','Divorce'),('/family-law/getting-divorced','family-law/getting-divorced.html','Getting divorced?'),('/family-law/the-insiders-guide-to-divorce-in-florida-spousal-support-tips','family-law/divorce-guide-spousal-support.html','Divorce guide: spousal support'),('/family-law/separation-or-divorce','family-law/separation.html','Separation or divorce'),('/family-law/the-gray-divorce','family-law/gray-divorce.html','Gray divorce'),('/family-law/divorce-mediation-a-path-to-getting-more-of-what-you-want-at-a-lower-cost','family-law/mediation.html','Divorce mediation'),('/family-law/prenuptial-agreements','family-law/prenuptial-agreements.html','Prenuptial agreements')])
add('family','Children & support',[('/family-law/custody','family-law/child-custody.html','Child custody'),('/family-law/can-i-lower-my-child-support-payments','family-law/child-support.html','Child support'),('/family-law/modifications-of-timesharing-agreements','family-law/modifications.html','Modifications of orders'),('/family-law/relocation','family-law/relocation.html','Relocation'),('/family-law/why-do-i-have-to-pay-alimony','family-law/alimony.html','Alimony')])
add('family','Adoption & name change',[('/family-law/adoption','family-law/adoption.html','Adoption'),('/family-law/name-change','family-law/name-change.html','Name change')])
add('estate','Wills, trusts & documents',[('/probate-state/estate-planning','estate-planning/estate-planning.html','Estate planning'),('/8-important-estate-planning-documents-you-need-now','estate-planning/8-estate-planning-documents.html','8 estate planning documents you need'),('/probate-state/last-will-and-testament','estate-planning/last-will-and-testament.html','Last will and testament'),('/probate-state/living-trust','estate-planning/living-trust.html','Living trust'),('/probate-state/irrevocable-trust','estate-planning/irrevocable-trust.html','Irrevocable trust'),('/probate-state/special-needs-trust','estate-planning/special-needs-trust.html','Special needs trust'),('/probate-state/gun-trust','estate-planning/gun-trust.html','Gun trust'),('/probate-state/land-trust','estate-planning/land-trust.html','Land trust'),('/probate-state/living-will','estate-planning/living-will.html','Living will'),('/probate-state/power-of-attorney','estate-planning/power-of-attorney.html','Power of attorney'),('/probate-state/lady-bird-deed','estate-planning/lady-bird-deed.html','Lady bird deed')])
add('estate','Probate & administration',[('/probate-state/probate','estate-planning/probate.html','Probate'),('/probate-state/probate-process','estate-planning/probate-process.html','The probate process'),('/probate-state/how-to-avoid-probate','estate-planning/how-to-avoid-probate.html','How to avoid probate'),('/probate-state/considerations-before-hiring-a-probate-attorney','estate-planning/hiring-a-probate-attorney.html','Before hiring a probate attorney'),('/probate-state/trust-administration','estate-planning/trust-administration.html','Trust administration'),('/probate-state/settlement-support','estate-planning/settlement-support.html','Settlement support')])
add('estate','Elder law, Medicaid & guardianship',[('/probate-state/elder-law-guardianship','estate-planning/elder-law-guardianship.html','Elder law & guardianship'),('/probate-state/medicaid-planning','estate-planning/medicaid-planning.html','Medicaid planning')])
add('estate','Taxes, digital assets & special topics',[('/probate-state/estate-inheritance-tax','estate-planning/estate-inheritance-tax.html','Estate & inheritance tax'),('/probate-state/inheritance-and-estate-tax','estate-planning/inheritance-and-estate-tax.html','Inheritance and estate tax laws'),('/probate-state/digital-assets-estate-planning','estate-planning/digital-assets.html','Digital assets'),('/probate-state/cryptocurrency-estate-planning','estate-planning/cryptocurrency.html','Cryptocurrency & estate planning'),('/probate-state/estate-planning-for-same-sex-couples','estate-planning/same-sex-couples.html','Estate planning for same-sex couples'),('/probate-state/estate-planning-changes-for-2022','estate-planning/changes-for-2022.html','Estate planning changes for 2022'),('/probate-state/estate-planning-terms','estate-planning/estate-planning-terms.html','Estate planning terms'),('/probate-state/title-insurance','estate-planning/title-insurance.html','Title insurance')])
add('realestate','Real estate',[('/real-estate-law/home-purchase','real-estate-law/home-purchase.html','Home purchase'),('/real-estate-law/real-estate-title-closings','real-estate-law/title-closings.html','Real estate title & closings'),('/real-estate-law/foreclosure-lawyer','real-estate-law/foreclosure-defense.html','Foreclosure defense'),('/real-estate-law/foreclosure-process','real-estate-law/foreclosure-process.html','The foreclosure process')])
add('injury','Injury & accidents',[('/medical-malpractice-lawyer-jacksonville','injury/medical-malpractice.html','Medical malpractice'),('/workers-compensation','injury/workers-compensation.html','Workers\' compensation')])
HUBS={'criminal':['/florida-criminal-defense','/jacksonville-criminal-attorney'],'family':['/family-law'],'estate':[],'realestate':['/real-estate-law'],'injury':['/personal-injury-lawyer-jacksonville']}
HUBPATH={'criminal':'criminal-law/index.html','family':'family-law/index.html','estate':'estate-planning/index.html','realestate':'real-estate-law/index.html','injury':'injury/index.html'}
EXTRA={'/about-us/payment-plans':'payment-plans.html','/privacy-policy':'legal.html','/terms-of-use':'legal.html'}
LINKMAP={o:n for o,(g,n,l,s) in G.items()}
LINKMAP.update({'/':'index.html','/contact-us':'contact.html','/about-us':'attorneys.html','/estate-planning-terms':'estate-planning/estate-planning-terms.html','/foreclosure-lawyer':'real-estate-law/foreclosure-defense.html','/home-purchase':'real-estate-law/home-purchase.html','/real-estate':'real-estate-law/index.html','/real-estate-law':'real-estate-law/index.html','/family-law':'family-law/index.html','/personal-injury-lawyer-jacksonville':'injury/index.html','/slip-and-fall-accidents':'injury/index.html','/florida-criminal-defense':'criminal-law/index.html','/jacksonville-criminal-attorney':'criminal-law/index.html','/recent-cases':'reviews.html'})
LINKMAP.update(EXTRA)
# Florida Bar advertising filter: sentences with these are dropped (puffery, unverifiable or results claims, other offices)
BAN=re.compile(r"expert|expertise|speciali[sz]|\bbest\b|guarantee|\bleading\b|highly (reputed|qualified|skilled|experienced|recommended|trained|regarded)|\bskilled\b|aggressive|top[- ]notch|\btop (rated|lawyers?|attorneys?|firm)|vast experience|proven|success|\bwin\b|\bwon\b|winning|results you deserve|(you|they) (need and )?deserve|reputation|reputed|unmatched|premier|renowned|seasoned|experienced|zealous|tireless|perfect (criminal|attorney|lawyer|firm|choice)|favorable|consistently|sleep easy|thousands of (cases|clients|criminal|divorce|families|people)|CALL NOW|near me|two offices|offices,? (which are |conveniently )?located|offices in|maximum compensation|dream team|dedicated (criminal|family|attorneys?|lawyers?|team|legal)|integrity and|don.t delay|act now|give (arnold law|us) a call|call (arnold law|us) today|contact (arnold law|us) today|extensive knowledge|knows the law inside|highest|superior|exceptional|outstanding|elite|unparalleled|second to none|number one|#1|years of experience|handled many|high-quality|count on us|rely on us|jacksonville(.s)? ([a-z]+ ){0,3}(attorneys|lawyers)|team of|attorneys now|decades of practice|many years of",re.I)
CTA_H=re.compile(r"near me|contact|\bcall\b|why (choose|hire)|hire|hiring arnold|choos(e|ing) (arnold|us|an?|the right)|let us help|can help you|we can help|speak (to|with) (an?|our)|get (legal )?help",re.I)
HBAN=BAN
SOFT_H=re.compile(r"arnold law|how can we help|how (a|an|can) [\w ]*(attorneys?|lawyers?) help|helps?$|why you need help|where to get|how to find|benefits of having a good|traffic violation defense attorneys",re.I)
KEEP_H=re.compile(r"^(why do i need|do i need|should i|when should|what does|what can|how can an? (attorney|lawyer)|the role of)",re.I)
dropped=collections.defaultdict(list)
def norm_old(h):
    if h.startswith(('http://','https://')):
        p=re.sub(r'^https?://(www\.)?arnoldlawyers\.com','',h)
        if p==h: return None
        h=p or '/'
    return h.split('#')[0].split('?')[0].rstrip('/') or '/'
def inline(el,ctx):
    out=''
    for ch in el.children:
        if isinstance(ch,NavigableString):
            out+=html.escape(str(ch),quote=False)
        elif isinstance(ch,Tag):
            n=ch.name
            if n in ('strong','b'): out+=f'<strong>{inline(ch,ctx)}</strong>'
            elif n in ('em','i'): out+=f'<em>{inline(ch,ctx)}</em>'
            elif n=='br': out+='<br>'
            elif n=='joomla-hidden-mail': out+='<a href="mailto:arnoldlawyers@gmail.com">arnoldlawyers@gmail.com</a>'
            elif n=='a':
                href=(ch.get('href') or '').strip(); t=inline(ch,ctx)
                if href.lower().startswith('tel:'):
                    d=re.sub(r'\D','',href)[-10:]
                    out+=f'<a href="tel:+1{d}">{t}</a>' if d in('9042643627','9042845618') else t
                elif 'lendingusa' in href or 'google.com/maps' in href: out+=t
                else:
                    o=norm_old(href) if (href.startswith('/') or 'arnoldlawyers.com' in href) else None
                    if o is not None:
                        nw=LINKMAP.get(o)
                        out+=f'<a href="@@/{nw}">{t}</a>' if nw else t
                        if not nw: ctx['unmapped'].add(o)
                    elif href.startswith('http'):
                        out+=f'<a href="{html.escape(href,quote=True)}" target="_blank" rel="noopener">{t}</a>'
                    else: out+=t
            elif n in ('span','u','sup','time','address','dd','div','p'): out+=inline(ch,ctx)
            elif n=='img': pass
            else: out+=inline(ch,ctx)
    return out
SPAM='This email address is being protected from spambots. You need JavaScript enabled to view it.'
def tidy(s):
    s=s.replace(SPAM,'<a href="mailto:arnoldlawyers@gmail.com">arnoldlawyers@gmail.com</a>').replace('\xa0',' ')
    s=re.sub(r'\s+',' ',s).strip()
    s=re.sub(r'</strong>(?=\w)','</strong> ',s); s=re.sub(r'([a-z])([?])([A-Z])',r'\1\2 \3',s)
    s=s.replace('L. J. Mr. Arnold IV','Jimmy Arnold (L.J. Arnold IV)')
    s=s.replace('YOUR BUSINESS ADDRESS','718 N. Orange Avenue, Green Cove Springs, FL 32043')
    return s
def plain(s): return re.sub(r'\s+',' ',BeautifulSoup(s,'html.parser').get_text()).strip()
def filt(s,key):
    s=tidy(s)
    parts=re.split(r'(?<=[.!?])\s+(?=[A-Z“"(<])',s)
    keep=[]
    for p in parts:
        t=plain(p)
        if not t: continue
        if BAN.search(t): dropped[key].append(t); continue
        if re.fullmatch(r'[\d\-–() .,or]+',t): dropped[key].append(t); continue
        keep.append(p)
    out=' '.join(keep).strip()
    if out: out=str(BeautifulSoup(out,'html.parser'))
    return out
def blocks_of(el,key,ctx):
    B=[]
    def walk(e):
        for ch in e.children:
            if isinstance(ch,NavigableString):
                t=str(ch).strip()
                if t: B.append({'t':'p','h':html.escape(t,quote=False)})
                continue
            if not isinstance(ch,Tag): continue
            n=ch.name
            if n in ('h1','h2','h3','h4','h5'): B.append({'t':'h2' if n in('h1','h2') else 'h3','h':tidy(plain(inline(ch,ctx)))})
            elif n in ('p','address'): B.append({'t':'p','h':inline(ch,ctx)})
            elif n in ('ul','ol'):
                items=[inline(li,ctx) for li in ch.find_all('li',recursive=False)]
                B.append({'t':n,'i':items})
            elif n in ('div','section','article'): walk(ch)
            elif n=='img': pass
            else: B.append({'t':'p','h':inline(ch,ctx)})
    walk(el)
    # section filter on headings, then sentence filter
    out=[];skip=None
    for b in B:
        if b['t'] in('h2','h3'):
            lvl=2 if b['t']=='h2' else 3
            skip=None
            t=b['h']
            if CTA_H.search(t) and not KEEP_H.search(t):
                dropped[key].append('[CTA SECTION] '+t); skip=9; continue
            if BAN.search(t) or (SOFT_H.search(t) and not KEEP_H.search(t)):
                dropped[key].append('[HEADING] '+t); continue
            out.append(b)
        else:
            if skip is not None:
                dropped[key].append('[SECTION] '+(plain(b.get('h','')) if b['t']=='p' else ' / '.join(plain(x) for x in b['i']))); continue
            if b['t']=='p':
                h=filt(b['h'],key)
                if len(plain(h))>1: out.append({'t':'p','h':h})
            else:
                it=[filt(x,key) for x in b['i']]; it=[x for x in it if len(plain(x))>1]
                if it: out.append({'t':b['t'],'i':it})
    # drop headings left with no content beneath them
    res=[]
    for i,b in enumerate(out):
        if b['t'] in('h2','h3'):
            nxt=out[i+1] if i+1<len(out) else None
            if nxt is None or (nxt['t'] in('h2','h3') and (b['t']=='h3' or nxt['t']=='h2')): dropped[key].append('[EMPTY HEADING] '+b['h']); continue
        res.append(b)
    return res
def load():
    inv=json.load(open(f'{OLD}/inventory.json'))
    return {i['url'].replace(O,'').rstrip('/') or '/':i for i in inv}
def main():
    inv=load(); ctx={'unmapped':set()}; arts=[];hubs={};extra={}
    def body(path):
        i=inv[path]; s=BeautifulSoup(open(f"{OLD}/{i['file']}").read(),'html.parser')
        e=s.select_one('[itemprop=articleBody]') or s.select_one('.item-page')
        h1=s.select_one('.item-page h1, .item-page h2, .page-header h1, .page-header h2')
        md=s.find('meta',attrs={'name':'description'})
        return e,(h1.get_text(strip=True) if h1 else ''),(md['content'] if md else ''),i['title']
    for old,(g,new,label,sub) in G.items():
        e,h1,md,tt=body(old)
        if 'Lorem ipsum' in e.get_text(): continue
        bl=blocks_of(e,new,ctx)
        arts.append({'old':O+old,'path':new,'group':g,'sub':sub,'label':label,'old_h1':h1,'old_title':tt,'old_desc':md,'blocks':bl,'words':sum(len(plain(b.get('h','') or ' '.join(b.get('i',[]))).split()) for b in bl)})
    for g,paths in HUBS.items():
        bl=[]
        for p in paths:
            e,h1,md,tt=body(p); bl+=blocks_of(e,HUBPATH[g],ctx)
        hubs[g]={'path':HUBPATH[g],'old':[O+p for p in paths],'blocks':bl}
    for p in ('/about-us/payment-plans','/privacy-policy','/terms-of-use'):
        e,h1,md,tt=body(p); extra[p]={'old':O+p,'blocks':blocks_of(e,EXTRA[p],ctx)}
    json.dump({'articles':arts,'hubs':hubs,'extra':extra},open(f'{ROOT}/content/articles.json','w'),indent=0,ensure_ascii=False)
    json.dump(dropped,open(f'{OLD}/dropped.json','w'),indent=1,ensure_ascii=False)
    print(len(arts),'articles;',sum(a['words'] for a in arts),'words kept; dropped',sum(len(v) for v in dropped.values()),'fragments; unmapped',ctx['unmapped'])
    for a in arts: print(f"{a['words']:5d} {a['path']} {len(a['blocks'])}")
    for g,h in hubs.items(): print('HUB',g,len(h['blocks']))
main()
