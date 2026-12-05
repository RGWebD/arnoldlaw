#!/usr/bin/env python3
"""Arnold Law — RGWebD design preview generator. Writes the static site to ./docs"""
import json, os, shutil, html, re
from PIL import Image, ImageDraw, ImageFilter
from data import *
ROOT=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(ROOT,'docs')
BASE=os.environ.get('BASE','https://rgwebd.github.io/arnoldlaw/')
REPO='/arnoldlaw/'
E=lambda s: html.escape(str(s),quote=True)
DESC_SITE=f'Arnold Law is a Green Cove Springs, Florida law firm established in 1973, across the street from the Clay County Courthouse. Attorneys Jim Arnold and Jimmy Arnold handle criminal defense, DUI, family law, probate, estate planning and real estate for Clay, Duval and St. Johns counties.'
SZ={}
def isz(n):
    if n not in SZ: SZ[n]=Image.open(f'{ROOT}/img/{n}.webp').size
    return SZ[n]
def img(k,cls='',lazy=True,alt=None,extra=''):
    n,a=PH[k]; w,h=isz(n)
    la=' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c=f' class="{cls}"' if cls else ''
    return f'<img src="img/{n}.webp" alt="{E(alt if alt is not None else a)}" width="{w}" height="{h}"{la}{c}{extra}>'
I={'phone':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 'pin':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/></svg>',
 'arrow':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 'file':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2-2h4l2 2h8a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg>',
 'gavel':'<svg viewBox="0 0 64 64" aria-hidden="true"><g fill="currentColor"><rect x="20" y="6" width="30" height="14" rx="3" transform="rotate(35 35 13)"/><rect x="14" y="14" width="10" height="20" rx="2" transform="rotate(35 19 24)"/><rect x="46" y="-6" width="10" height="20" rx="2" transform="rotate(35 51 4)"/><rect x="8" y="30" width="7" height="34" rx="3" transform="rotate(-55 11 47)"/><rect x="30" y="54" width="30" height="6" rx="2"/></g></svg>',
 'clock':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 'mail':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
 'star':'<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="m12 2 3 6.9 7.5.7-5.7 5 1.7 7.4L12 18.3 5.5 22l1.7-7.4-5.7-5 7.5-.7z"/></svg>',
}
NAV=[('index.html','Home'),('practice-areas.html','Practice Areas'),('attorneys.html','Attorneys'),('about.html','The Office'),('reviews.html','Reviews'),('faq.html','FAQ'),('library.html','Library'),('contact.html','Contact')]
def stars(r=RATING):
    pct=r/5*100
    return f'<span class="pstars" role="img" aria-label="Rated {r} out of 5 on Google"><span class="ps-b">{I["star"]*5}</span><span class="ps-t" style="width:{pct:.0f}%">{I["star"]*5}</span></span>'
def status(cls=''): return f'<span class="status {cls}" role="status"><i></i><b>Checking office hours…</b></span>'
def btn_call(cls='',label=None,tel=TEL,num=PHONE): return f'<a class="btn call {cls}" href="{tel}">{I["phone"]}<span>{label or "Call "+num}</span></a>'
def btn_consult(cls='ghost',label='Request a consultation'): return f'<a class="btn {cls}" href="contact.html#intake">{I["file"]}<span>{label}</span></a>'
def chip(t,href=None):
    if not t or 'their' in t.lower() or t in ('Google','From their site'): return ''
    return f'<a class="src" href="{href}" target="_blank" rel="noopener">{E(t)}</a>' if href else f'<span class="src">{E(t)}</span>'
def kick(t): return f'<p class="kick"><span>{t}</span></p>'
def sec_h(k,t,sub='',cls=''):
    return f'<header class="sh {cls}">{kick(k)}<h2 class="split">{t}</h2>{f"<p class=lede>{sub}</p>" if sub else ""}</header>'
# ---------- schema ----------
def hours_spec(): return [{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:30","closes":"17:30"}]
def person(k):
    a=ATT[k]
    return {"@type":["Person"],"@id":BASE+f"attorneys.html#{k}","name":a['name'],"alternateName":a['legal'],"jobTitle":"Attorney","worksFor":{"@id":BASE+"#firm"},
            "alumniOf":{"@type":"CollegeOrUniversity","name":a['school'].split(' (')[0]},"knowsAbout":a['areas'],
            "hasCredential":{"@type":"EducationalOccupationalCredential","credentialCategory":"license","name":f"Member, The Florida Bar (admitted {a['admitted']})","recognizedBy":{"@type":"Organization","name":"The Florida Bar"}}}
def schema_firm():
    return {"@context":"https://schema.org","@type":["LegalService","Attorney"],"@id":BASE+"#firm","name":NAME,"url":BASE,"telephone":"+1-904-284-5618",
      "faxNumber":"+1-904-284-5937","email":EMAIL,"foundingDate":"1973","slogan":SLOGAN,"description":DESC_SITE,
      "image":[BASE+f"img/{PH['court'][0]}.webp",BASE+f"img/{PH['street'][0]}.webp"],"logo":BASE+"brand/logo-original-1200.png",
      "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
      "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GMAPS,"openingHoursSpecification":hours_spec(),
      "areaServed":[{"@type":"AdministrativeArea","name":f"{c} County, Florida"} for c in COUNTIES],
      "knowsAbout":[p['tab'] for p in PRACTICE]+ALSO,
      "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":COUNT,"bestRating":5},
      "employee":[person('jim'),person('jimmy')],"sameAs":[GMAPS],
      "amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ["Wheelchair accessible entrance","Wheelchair accessible parking","Free parking lot","Online appointments","Language assistance"]]}
def schema_reviews():
    return [{"@context":"https://schema.org","@type":"Review","itemReviewed":{"@id":BASE+"#firm"},"author":{"@type":"Person","name":n},"reviewBody":t,"publisher":{"@type":"Organization","name":"Google"}} for n,_,t in REVIEWS]
def schema_faq(items):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}
def crumbs(name,url):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":name,"item":BASE+url}]}
# ---------- layout ----------
def head(title,desc,url,schema,og_img=None,abs_=False):
    pre=REPO if abs_ else ''
    lds=''.join(f'<script type="application/ld+json">{json.dumps(s,ensure_ascii=False)}</script>' for s in schema)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{BASE}{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{BASE}{url}"><meta property="og:image" content="{BASE}og.jpg"><meta property="og:site_name" content="Arnold Law">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{E(title)}"><meta name="twitter:description" content="{E(desc)}"><meta name="twitter:image" content="{BASE}og.jpg">
<meta name="theme-color" content="#0f1c2e"><meta name="robots" content="index,follow">
<link rel="icon" href="{pre}favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="{pre}brand/favicon-32.png"><link rel="apple-touch-icon" href="{pre}brand/favicon-180.png">
<link rel="preload" href="{pre}fonts/bodoni.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{pre}fonts/jost.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}site.css">{lds}</head>'''
def dd_menu(pre,cur):
    cols=''
    for g,G_ in GROUPS.items():
        top=BYG[g][:6]
        cols+=f'<div class="dd-col"><a class="dd-h" href="{pre}{G_["hub"]}">{E(G_["name"])}<small>{len(BYG[g])} pages</small></a><ul>'+''.join(f'<li><a href="{pre}{a["path"]}">{E(a["label"])}</a></li>' for a in top)+f'</ul><a class="dd-all" href="{pre}{G_["hub"]}">All {E(G_["short"].lower())} pages →</a></div>'
    on=' aria-current=page' if cur=='practice-areas.html' or cur.split('/')[0] in [G_['hub'].split('/')[0] for G_ in GROUPS.values()] else ''
    return f'<div class="dd"><a href="{pre}practice-areas.html"{on}>Practice Areas</a><button class="dd-btn" type="button" aria-expanded="false" aria-controls="ddp" aria-label="Show practice area pages"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/></svg></button><div class="dd-panel" id="ddp"><div class="dd-in">{cols}</div><p class="dd-foot"><a href="{pre}library.html">Search all {len(ARTS)} pages in the legal library →</a><a href="{pre}payment-plans.html">Payment plans</a></p></div></div>'
def m_acc(pre):
    inner=''.join(f'<a href="{pre}{G_["hub"]}">{E(G_["name"])} <small>{len(BYG[g])}</small></a>' for g,G_ in GROUPS.items())
    return f'<button class="acc" type="button" aria-expanded="false" aria-controls="macc">Browse practice areas <span aria-hidden="true">+</span></button><div class="acc-p" id="macc" hidden>{inner}<a href="{pre}payment-plans.html">Payment plans</a><a href="{pre}library.html">Legal library · all pages</a></div>'
def header(cur,abs_=False):
    pre=REPO if abs_ else ''
    links=''.join(dd_menu(pre,cur) if h=='practice-areas.html' else f'<a href="{pre}{h}"{" aria-current=page" if h==cur else ""}>{t}</a>' for h,t in NAV[1:])
    mlinks=''.join(f'<a href="{pre}{h}"{" aria-current=page" if h==cur else ""}><small>{i:02d}</small>{t}</a>'+(m_acc(pre) if h=='practice-areas.html' else '') for i,(h,t) in enumerate(NAV,1))
    return f'''<a class="skip" href="#main">Skip to content</a><div class="tape" aria-hidden="true"><i></i></div>
<header class="nav" id="top"><div class="nav-in"><a class="brand" href="{pre}index.html" aria-label="Arnold Law home"><img src="{pre}brand/logo-light-1200.webp" alt="Arnold Law" width="1200" height="366"></a>
<nav class="links" aria-label="Main">{links}</nav><div class="nav-cta"><a class="btn call sm" href="{TEL}">{I["phone"]}<span>{PHONE}</span></a>
<button class="burger" aria-label="Open menu" aria-expanded="false" aria-controls="mmenu"><i></i><i></i><i></i></button></div></div></header>
<div class="mmenu" id="mmenu" aria-hidden="true"><div class="mm-in"><p class="mm-k">Case file index</p>{mlinks}<div class="mm-cta">{btn_call()}<a class="btn ghost" href="{pre}contact.html#intake">{I["file"]}<span>Request a consultation</span></a></div><p class="mm-a">{ADDR}<br>{HOURS_TXT}</p></div></div>'''
def footer(abs_=False):
    pre=REPO if abs_ else ''
    links=''.join(f'<a href="{pre}{h}">{t}</a>' for h,t in NAV)
    return f'''<footer class="foot"><div class="wrap foot-g">
<div class="f-brand"><img src="{pre}brand/logo-light-1200.webp" alt="Arnold Law" width="1200" height="366" loading="lazy"><p class="f-slogan">“{SLOGAN}.”</p><p>Est. 1973 · Across the street from the Clay County Courthouse.</p></div>
<div><h3 class="f-h">Visit</h3><p><a href="{DIRS}" target="_blank" rel="noopener">{STREET}<br>{CITY}, {REGION} {ZIP}</a></p><p>{HOURS_TXT}<br>Sat–Sun closed</p></div>
<div><h3 class="f-h">Call</h3><p><a href="{TEL}">{PHONE}</a><br><a href="{TEL2}">{PHONE2}</a><br><span class="muted">Fax {FAX}</span><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><h3 class="f-h">Practice areas</h3><nav class="f-links" aria-label="Practice areas">{"".join(f'<a href="{pre}{G_["hub"]}">{E(G_["name"])}</a>' for G_ in GROUPS.values())}<a href="{pre}payment-plans.html">Payment plans</a><a href="{pre}library.html">Legal library · all pages</a></nav></div>
<div><h3 class="f-h">Index</h3><nav class="f-links" aria-label="Footer">{links}<a href="{pre}legal.html">Legal notices</a></nav></div></div>
<div class="wrap f-legal"><p><strong>Attorney advertising.</strong> {DISCLAIMER}</p><p>{NOT_ADVICE}</p><p>{REVIEW_NOTE}</p>
<p class="f-small">© 2026 Arnold Law · Design preview by RGWebD, not the official website · <span class="egg-hint">psst: type “objection”</span></p></div></footer>
<div class="mbar" aria-label="Quick actions"><a href="{TEL}">{I["phone"]}<span>Call</span></a><a href="{DIRS}" target="_blank" rel="noopener">{I["pin"]}<span>Directions</span></a><a href="{pre}contact.html#intake">{I["file"]}<span>Consult</span></a></div>
<div class="demo" role="note"><span>Design preview by <b>RGWebD</b></span><button type="button" aria-label="Dismiss design preview notice">×</button></div>
<script src="{pre}site.js" defer></script></body></html>'''
def page(cur,title,desc,url,body,schema,abs_=False,intro=False):
    intro_html='''<div class="boot" hidden aria-hidden="true"><div class="boot-in"><p class="boot-k">Clay County · Green Cove Springs</p><p class="boot-rise">All rise</p><div class="boot-stamp"><span>Court is in session</span><b>Est. 1973</b></div></div></div>''' if intro else ''
    return head(title,desc,url,schema,abs_=abs_)+f'<body class="p-{cur.split(".")[0]}">'+intro_html+header(cur,abs_)+f'<main id="main">{body}</main>'+footer(abs_)
# ---------- components ----------
def phero(tab,title,lead,photo,crumb,stamp='Received',exhibit='A',ctas=True,trail=()):
    return f'''<section class="phero"><div class="pleat" aria-hidden="true"></div><div class="wrap phero-g">
<div class="ph-copy"><nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span>{"".join(f'<a href="{u}">{E(n)}</a><span aria-hidden="true">/</span>' for u,n in trail)}<span aria-current="page">{E(crumb)}</span></nav>
<p class="kick"><span>Case file · {tab}</span></p><h1 class="split">{title}</h1><p class="lede">{lead}</p>{f'<div class="ctas">{btn_call()}{btn_consult()}</div>' if ctas else ''}</div>
<figure class="folder" data-tab="{E(tab)}"><div class="folder-back" aria-hidden="true"></div><div class="folder-photo">{img(photo,lazy=False)}</div><span class="exh" aria-hidden="true">Exhibit<br><b>{exhibit}</b></span><span class="stampr" aria-hidden="true">{stamp}<small>Clay Co. · FL</small></span><figcaption>{E(PH[photo][1])}</figcaption></figure></div></section>'''
def cta_band(title,sub,word='IN RE:'):
    return f'''<section class="cta-band"><div class="cta-word" aria-hidden="true">{word}</div><div class="wrap cta-in">{kick("Next on the docket: you")}<h2 class="split">{title}</h2><p class="lede">{sub}</p>
<div class="ctas">{btn_call('xl')}{btn_consult('ghost xl','Start an intake sheet')}</div><p class="cta-note">{status()} <span>{HOURS_TXT} · Free consultation</span></p></div></section>'''
def stamper(val,label,src):
    # clerk's date-stamp bands: each digit is a rolling band
    cols=''
    for ch in val:
        if ch.isdigit(): cols+=f'<span class="band" data-d="{ch}"><span class="reel">0123456789</span></span>'
        else: cols+=f'<span class="fix">{E(ch)}</span>'
    return f'<div class="stamper rv"><div class="st-face" aria-hidden="true">{cols}</div><span class="sr">{E(val)}</span><p class="st-l">{label}</p>{chip(src)}</div>'
def transcript(n,when,text,src='Google review',cls=''):
    lines=''.join(f'<i>{i}</i>' for i in range(1,13))
    return f'''<figure class="tx rv {cls}"><div class="tx-n" aria-hidden="true">{lines}</div><div class="tx-b"><p class="tx-h"><span>Statement of</span> <b>{E(n)}</b></p><blockquote class="rq"><p class="tw" aria-label="{E(text)}">{E(text)}</p></blockquote><figcaption><span class="tag">{src}</span>{f"<span>{E(when)}</span>" if when else ""}</figcaption></div></figure>'''
def binder(items,bid='b1'):
    tabs=''.join(f'<button role="tab" id="{bid}-t{i}" aria-controls="{bid}-p{i}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}"><span>Exhibit</span> {chr(65+i)}</button>' for i,(k,l) in enumerate(items))
    pages=''.join(f'<figure class="bpage{" on" if i==0 else ""}" role="tabpanel" id="{bid}-p{i}" aria-labelledby="{bid}-t{i}"{"" if i==0 else " hidden"}>{img(k,lazy=(i>0))}<figcaption><b>Exhibit {chr(65+i)}</b> · {E(l)}</figcaption></figure>' for i,(k,l) in enumerate(items))
    return f'''<div class="binder rv" role="region" aria-roledescription="carousel" aria-label="Exhibit binder of photos from the office and courthouse">
<div class="b-tabs" role="tablist" aria-label="Exhibits">{tabs}</div><div class="b-body"><div class="b-clip" aria-hidden="true"></div><div class="b-pages">{pages}<span class="b-sticker" aria-hidden="true">EXHIBIT<b>A</b></span><span class="b-stamp" aria-hidden="true">Received</span></div>
<div class="b-ctl"><button class="b-prev" type="button" aria-label="Previous exhibit">‹</button><span class="b-cap" aria-live="polite">Exhibit A of {len(items)}</span><button class="b-next" type="button" aria-label="Next exhibit">›</button></div></div></div>'''
def docket():
    tabs=''.join(f'<button role="tab" id="dk-t-{p["id"]}" aria-controls="dk-p-{p["id"]}" aria-selected="{"true" if i==0 else "false"}" tabindex="{0 if i==0 else -1}">{E(p["tab"])}</button>' for i,p in enumerate(PRACTICE))
    panels=''
    for i,p in enumerate(PRACTICE):
        who='Jim Arnold (estate planning) &amp; Jimmy Arnold (probate)' if p['who']=='both' else ATT[p['who']]['name']
        items=''.join(f'<li>{E(x)}</li>' for x in p['items'][:9])
        more=len(p['items'])-9
        panels+=f'''<div class="dk-p" role="tabpanel" id="dk-p-{p["id"]}" aria-labelledby="dk-t-{p["id"]}"{"" if i==0 else " hidden"}>
<p class="dk-cap"><span>In re:</span> {E(p["caption"].replace("In re: ",""))}</p><div class="dk-g"><div><p class="dk-lead">{E(p["lead"])}</p><ul class="dk-list">{items}<li class=more><a href="{PHUB[p["id"]]}">See all {len(p["items"])} matters</a></li></ul></div>
<aside class="dk-side"><p class="dk-who"><span>Attorney</span>{who}</p><div class="dk-q"><p class="q">“{E(p["q"])}”</p><p>{E(p["a"])}</p></div><a class="btn sm" href="{PHUB[p["id"]]}">{I["arrow"]}<span>{E(p["tab"])} details</span></a></aside></div></div>'''
    return f'''<div class="docket rv"><div class="dk-head" aria-hidden="true"><span>In the matter of</span><span>Case type ▾</span></div><div class="dk-tabs" role="tablist" aria-label="Choose a practice area">{tabs}</div>{panels}<p class="dk-foot">Use ← → to move between case types</p></div>'''
# ---------- pages ----------
def home():
    t=f'''<section class="hero"><div class="hero-bg">{img("court",lazy=False)}</div><div class="hero-shade" aria-hidden="true"></div><div class="lines" aria-hidden="true">{"".join(f"<i>{i}</i>" for i in range(1,26))}</div>
<div class="wrap hero-in"><p class="kick"><span>Arnold Law · Green Cove Springs, Florida · Est. 1973</span></p>
<h1 class="htitle"><span class="sr">Arnold Law: criminal defense, DUI, family, probate, estate planning and real estate attorneys in Green Cove Springs, Florida, since 1973.</span><span aria-hidden="true" class="hl"><span>Two generations</span> <span>of counsel,</span> <em>across from</em> <span>the courthouse.</span></span></h1>
<p class="lede">Jim Arnold opened the firm in 1973. Today he and Jimmy Arnold handle criminal defense, DUI, family law, probate, estate planning and real estate for Clay, Duval and St. Johns counties.</p>
<div class="ctas">{btn_call('xl')}{btn_consult('ghost xl','Request a consultation')}</div>
<div class="dcard"><div class="dc-row"><span class="dc-k">Google rating</span><span class="dc-v"><b>{RATING}</b>{stars()}<small>{COUNT} reviews</small></span></div><div class="dc-row">{status()}</div><div class="dc-row dc-addr">{I["pin"]}<a href="{DIRS}" target="_blank" rel="noopener">{ADDR}</a></div></div></div>
<p class="hero-cap">Jim and Jimmy Arnold in a Clay County courtroom</p></section>
<div class="ticker" aria-label="Matters the firm handles"><div class="tk-in">{"".join(f"<span><b>Case type:</b> {E(x)}</span>" for x in ["Divorce","DUI / BUI","Probate","Wills & trusts","Real estate closings","Child custody","Drug offenses","Adoption","Expungement","Guardianship","Foreclosure defense","Juvenile offenses"]*2)}</div></div>
<section class="sec sec-docket"><div class="wrap">{sec_h("Docket selector · choose your matter","What brings you in?","Pick a case type to see what the firm handles, who handles it, and a straight answer from the attorneys.")}{docket()}</div></section>
<section class="sec sec-gen"><div class="wrap gen-g"><figure class="gen-photo rv">{img("shake")}<figcaption>Jimmy &amp; Jim Arnold</figcaption></figure>
<div class="gen-copy">{sec_h("Counsel of record","Two attorneys. One family name on the door.")}<p>The sign by the office door still reads <em>Law Offices L.J. Arnold III</em>. Jim Arnold (L.J. Arnold III) was admitted to The Florida Bar in 1973 and started the firm that year. Jimmy Arnold (L.J. Arnold IV) joined the Bar in 2010.</p>
<div class="stampers">{stamper("1973","Firm established","From their site")}{stamper("1973","Jim admitted to The Florida Bar","Florida Bar directory")}{stamper("2010","Jimmy admitted to The Florida Bar","Florida Bar directory")}{stamper("4.5","Google rating · "+str(COUNT)+" reviews","Google")}</div>
<a class="btn" href="attorneys.html">{I["arrow"]}<span>Meet the attorneys</span></a></div></div></section>
<section class="sec sec-record"><div class="wrap rec-g"><div class="rec-copy">{sec_h("Points of record","Why people walk across the street to see them.")}
<ol class="paras"><li class="rv"><b>¶1 · Next to the courthouse.</b> Their office is across the street from the Clay County Courthouse, at the same intersection as the CVS.</li><li class="rv"><b>¶2 · Office or phone.</b> The firm offers office and phone consultations, and the first consultation is free.</li><li class="rv"><b>¶3 · Fees explained up front.</b> Criminal cases are generally a flat fee and payment plans may be accepted. Family cases use a retainer with an hourly rate.</li><li class="rv"><b>¶4 · Clay, Duval &amp; St. Johns.</b> Serving the three counties since 1973, with a real estate department for closings.</li></ol></div>
<div class="rec-binder">{binder([("chouse","Jim & Jimmy Arnold at the Clay County courthouse"),("door","The office door, 718 N Orange Ave"),("conf","The conference room"),("doors","Fourth Judicial Circuit courtroom doors"),("hist","A framed historic photo on the office wall"),("wait","The waiting room")],"hb")}</div></div></section>
<section class="sec sec-tx"><div class="wrap">{sec_h("On the record · client statements","In their own words.",f"Rated {RATING} on Google from {COUNT} reviews. A few, quoted exactly:")}
<div class="tx-g">{transcript(*REVIEWS[0])}{transcript(*REVIEWS[2])}{transcript(*REVIEWS[3])}</div><p class="fine">{REVIEW_NOTE} <a href="reviews.html">Read more statements →</a></p></div></section>
<section class="sec sec-files"><div class="wrap">{sec_h("Case file index","Everything else, filed where you'd expect.")}
<div class="files">{"".join(f'<a class="fcard rv" href="{h}" style="--i:{i}"><span class="f-tab">{tab}</span>{img(k)}<span class="f-t">{t}</span><span class="f-s">{s}</span><span class="f-go">{I["arrow"]}</span></a>' for i,(h,tab,k,t,s) in enumerate([("practice-areas.html","Tab 1","lectern","Practice areas","Criminal, DUI, family, probate & estates, real estate"),("attorneys.html","Tab 2","library","The attorneys","Jim Arnold & Jimmy Arnold, with Florida Bar facts"),("about.html","Tab 3","street","The office","718 N Orange Ave, across from the courthouse"),("contact.html","Tab 4","tower","Contact & directions","Hours, phones, map and an intake sheet")]))}</div></div></section>
{cta_band("Let's open your file.","Call the office, or fill in a short intake sheet and bring it to your consultation.")}'''
    return page('index.html','Arnold Law | Attorneys in Green Cove Springs, FL since 1973',DESC_SITE,'',t,[schema_firm(),{"@context":"https://schema.org","@type":"WebSite","@id":BASE+"#website","url":BASE,"name":"Arnold Law","publisher":{"@id":BASE+"#firm"}},*schema_reviews()],intro=True)
def practice():
    secs=''
    for i,p in enumerate(PRACTICE):
        who='Jim Arnold (estate planning) and Jimmy Arnold (probate)' if p['who']=='both' else ATT[p['who']]['name']
        items=''.join(il(x) for x in p['items'])
        secs+=f'''<section class="pa rv" id="{p["id"]}"><div class="pa-photo">{img(p["photo"])}<span class="pa-no" aria-hidden="true">No. {i+1:02d}</span></div><div class="pa-copy"><p class="dk-cap"><span>In re:</span> {E(p["caption"].replace("In re: ",""))}</p><h2>{E(p["tab"])}</h2><p class="lede">{E(p["lead"])}</p>
<p class="pa-who"><span>Attorney</span> {who}</p><ul class="dk-list cols">{items}</ul><details class="pa-q"><summary>“{E(p["q"])}”</summary><p>{E(p["a"])}</p></details><a class="btn sm pa-go" href="{PHUB[p["id"]]}">{I["arrow"]}<span>{"Open the DUI file" if p["id"]=="dui" else "Open the full "+E(p["tab"].lower())+" file · "+str(len(BYG[{"criminal":"criminal","family":"family","estate":"estate","realestate":"realestate"}[p["id"]]]))+" pages"}</span></a></div></section>'''
    t=phero('Practice areas','Practice areas','Five core areas, more than seventy in-depth pages, and the attorney who handles each one.','lectern','Practice areas','Filed','B')+f'''
<section class="sec"><div class="wrap"><nav class="jump" aria-label="Jump to a practice area">{"".join(f'<a href="#{p["id"]}">{E(p["tab"])}</a>' for p in PRACTICE)}</nav>{secs}
<div class="also rv"><h2>Also: injury &amp; accidents</h2><p>{" · ".join(ALSO)}</p><p class="fine">Call the office to ask whether the firm is taking a particular injury matter.</p><a class="btn sm" href="injury/index.html">{I["arrow"]}<span>Injury &amp; accident pages</span></a> <a class="btn ghost sm" href="library.html">{I["file"]}<span>Search the legal library</span></a></div></div></section>
<section class="sec sec-proc"><div class="wrap">{sec_h("Docket entries · how a matter moves","How working with the firm goes.")}<ol class="proc">{"".join(f'<li class="rv"><span class="doc">Doc. {i}</span><h3>{h}</h3><p>{p}</p></li>' for i,(h,p) in enumerate([("Call or stop by",f"Reach the office at {PHONE} or {PHONE2}, Monday to Friday 8:30 to 5:30. Call or stop by the office."),("Consultation","Meet in the office or talk by phone. The first consultation is free."),("Fees in writing","Criminal cases are generally a flat fee and family cases use a retainer with an hourly rate."),("Your matter moves","Filings, hearings, mediation or a closing, depending on the case. Real estate closings can even be done by mail."),("Kept informed","Clients mention being kept informed and having things explained clearly.")],1))}</ol></div></section>
{cta_band("Not sure which box to check?","Call and describe what's going on. The office will tell you who to talk to.","IN RE:")}'''
    fq=[(p['q'],p['a']) for p in PRACTICE]
    return page('practice-areas.html','Practice Areas | Criminal, DUI, Family, Probate & Real Estate | Arnold Law','Criminal defense, DUI/BUI, family law, probate and estate planning, and real estate law from Arnold Law in Green Cove Springs, Florida, serving Clay, Duval and St. Johns counties.','practice-areas.html',t,[schema_firm(),schema_faq(fq),crumbs('Practice areas','practice-areas.html')])
def attorneys():
    def card(k,ph1,ph2):
        a=ATT[k]
        facts=''.join(f'<div class="fact"><dt>{E(l)}</dt><dd>{E(v)} {chip(s,"https://www.floridabar.org/directories/find-mbr/profile/?num="+a["bar"] if s=="Florida Bar directory" else None)}</dd></div>' for l,v,s in a['facts'])
        return f'''<article class="att rv" id="{k}"><div class="att-ph">{img(ph1,cls="a1")}{img(ph2,cls="a2")}<span class="att-tab" aria-hidden="true">{E(a["legal"])}</span></div><div class="att-copy"><p class="kick"><span>{E(a["role"])}</span></p><h2>{E(a["name"])} <small>{E(a["legal"])}</small></h2>
<p class="att-areas">{" · ".join(a["areas"])}</p><p>{E(a["bio"])}</p><dl class="facts">{facts}</dl><p class="fine">Florida Bar #{a["bar"]} · member in good standing per The Florida Bar's public directory (checked Nov 30, 2026).</p></div></article>'''
    t=phero('Attorneys','The attorneys','Jim Arnold started the firm in 1973. Jimmy Arnold joined The Florida Bar in 2010. Credentials below are checked against The Florida Bar\'s public directory.','library','Attorneys','Admitted','C')+f'''
<section class="sec"><div class="wrap">{card("jim","jim","jimsign")}{card("jimmy","jimmy","jimmybw")}</div></section>
<section class="sec sec-hist"><div class="wrap hist-g"><figure class="rv">{img("jimhist")}<figcaption>Jim Arnold with a framed historic photograph that hangs in the office</figcaption></figure><div>{sec_h("Exhibit · a family practice","Two generations, one docket.")}<p><q>Generations of experience.</q> Jim handles family law, real estate and estate planning. Jimmy handles criminal defense, DUI and probate. Between them, the firm covers the matters people in Clay County most often walk in with.</p></div></div></section>
{cta_band("Talk to the attorney who handles your matter.","Tell the office what's going on and they'll put you with Jim or Jimmy.","COUNSEL")}'''
    return page('attorneys.html','Attorneys Jim Arnold & Jimmy Arnold | Arnold Law, Green Cove Springs','Meet Jim Arnold (L.J. Arnold III, admitted to The Florida Bar in 1973) and Jimmy Arnold (L.J. Arnold IV, admitted in 2010) of Arnold Law in Green Cove Springs, Florida.','attorneys.html',t,[schema_firm(),{"@context":"https://schema.org",**person('jim')},{"@context":"https://schema.org",**person('jimmy')},crumbs('Attorneys','attorneys.html')])
def about():
    tl=[('1972','Jim Arnold graduates from the University of Florida College of Law.','Florida Bar directory'),('1973','Jim is admitted to The Florida Bar on May 1 and starts Arnold Law.','Florida Bar directory'),('2009','Jimmy Arnold graduates from Florida Coastal School of Law.','Florida Bar directory'),('2010','Jimmy is admitted to The Florida Bar on April 16.','Florida Bar directory'),('Today',f'Two attorneys at {STREET}, across the street from the Clay County Courthouse.','')]
    t=phero('No. 718 N Orange','The office','Across the street from the Clay County Courthouse, at the same intersection as the CVS. ','street','The office','On file','D')+f'''
<section class="sec"><div class="wrap ab-g"><div>{sec_h("The record · public facts","Since 1973.")}<ol class="tl">{"".join(f'<li class="rv"><span class="tl-y">{y}</span><p>{E(x)}</p>{chip(s)}</li>' for y,x,s in tl)}</ol></div>
<div>{binder([("portico","The entrance and its red tile portico"),("door","Law Offices L.J. Arnold III"),("conf","The conference room and law library"),("wait","The waiting room"),("hist","A framed historic photo on the office wall"),("tower","The courthouse clock tower, across the street"),("seal","The Florida seal in etched glass")],"ab")}</div></div></section>
<section class="sec sec-visit"><div class="wrap visit-g"><div>{sec_h("Directions · finding the office","Easy to find, easy to park.")}<ul class="amen"><li>Across from the Clay County Courthouse, same intersection as the CVS</li><li>Free parking lot and street parking</li><li>Wheelchair-accessible entrance, parking and restroom</li><li>Language assistance and online appointments</li><li>Appointments recommended</li></ul><div class="ctas">{btn_call()}<a class="btn ghost" href="{DIRS}" target="_blank" rel="noopener">{I["pin"]}<span>Get directions</span></a></div></div>
<figure class="rv">{img("flags")}<figcaption>Outside the courthouse, across the street</figcaption></figure></div></section>
{cta_band("Stop by, or call ahead.","Appointments are recommended. The office is open Monday to Friday, 8:30 to 5:30.","718")}'''
    return page('about.html','The Office | 718 N Orange Ave, Green Cove Springs | Arnold Law','Arnold Law has served Green Cove Springs since 1973 from 718 N Orange Ave, across the street from the Clay County Courthouse. Hours, parking, accessibility and history.','about.html',t,[schema_firm(),crumbs('The office','about.html')])
def reviews():
    t=phero('On the record','Client statements','What clients have written about the firm, quoted exactly. Long reviews that Google shortens end in “…”.','chouse','Reviews','Sworn','E',ctas=False)+f'''
<section class="sec"><div class="wrap rvw-top"><div class="seal rv"><div class="seal-in"><b>{RATING}</b>{stars()}<span>{COUNT} Google reviews</span></div></div><div><h2>Rated {RATING} out of 5 on Google.</h2><p>From {COUNT} reviews on the firm's Google Business Profile. Read every review, good and bad, on Google.</p><a class="btn" href="{GMAPS}" target="_blank" rel="noopener">{I["star"]}<span>See all reviews on Google</span></a></div></div></section>
<section class="sec sec-tx"><div class="wrap">{sec_h("Google reviews","Statements from clients.")}<div class="tx-g two">{"".join(transcript(*r) for r in REVIEWS)}</div>
<div class="snips rv">{"".join(f'<p><span>“{E(s)}”</span><small>Google review excerpt</small></p>' for s in SNIPPETS)}</div>
{sec_h("Client testimonials","What clients and colleagues have said.")}<div class="tx-g two">{"".join(transcript(n,org,txt,"Client testimonial") for n,org,txt in SITE_T)}</div><p class="fine">{REVIEW_NOTE}</p></div></section>
{cta_band("Ready to add your matter to the docket?","Call the office or start an intake sheet.","SWORN")}'''
    return page('reviews.html',f'Reviews | Arnold Law, Green Cove Springs FL | {RATING} on Google','Arnold Law is rated 4.5 out of 5 on Google from 132 reviews. Read client statements about attorneys Jim Arnold and Jimmy Arnold in Green Cove Springs, Florida.','reviews.html',t,[schema_firm(),*schema_reviews(),crumbs('Reviews','reviews.html')])
def faq():
    blocks=''; allq=[]
    for g,items in FAQ.items():
        allq+=items
        blocks+=f'<section class="fq rv"><h2>{E(g)}</h2>'+''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q,a in items)+'</section>'
    t=phero('Questions','Frequently asked questions','Straight answers from the attorneys. General information only, not legal advice for your situation.','doors','FAQ','Answered','F')+f'''
<section class="sec"><div class="wrap fq-g">{blocks}<p class="fine">{NOT_ADVICE}</p></div></section>{cta_band("Your question not here?","Every case is different. Call and ask.","Q &amp; A")}'''
    return page('faq.html','FAQ | Criminal, Family, Probate & Real Estate Questions | Arnold Law','Answers from Arnold Law about arrests and criminal fees, divorce and custody, wills and probate, and real estate closings in Florida.','faq.html',t,[schema_firm(),schema_faq(allq),crumbs('FAQ','faq.html')])
def contact():
    mats=[p['tab'] for p in PRACTICE]+['Something else']
    cnty=COUNTIES+['Putnam','Other']
    t=phero('Contact','Contact the office',f'Call {PHONE} or {PHONE2}, Monday to Friday 8:30 to 5:30, or stop by {STREET}.','wait','Contact','On file','G')+f'''
<section class="sec"><div class="wrap ct-g">
<div class="ct-info"><div class="ct-card rv"><h2>Visit &amp; call</h2>{status()}<dl><div><dt>Address</dt><dd><a href="{DIRS}" target="_blank" rel="noopener">{ADDR}</a><br><small>Across the street from the Clay County Courthouse</small></dd></div><div><dt>Phone</dt><dd><a href="{TEL}">{PHONE}</a> · <a href="{TEL2}">{PHONE2}</a></dd></div><div><dt>Fax</dt><dd>{FAX}</dd></div><div><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd></div><div><dt>Hours</dt><dd>Monday–Friday 8:30 AM – 5:30 PM<br>Saturday &amp; Sunday closed</dd></div><div><dt>Serving</dt><dd>Clay, St. Johns, Duval and Putnam counties. The firm assists Florida residents statewide.</dd></div></dl>
<div class="ctas">{btn_call()}<a class="btn ghost" href="{DIRS}" target="_blank" rel="noopener">{I["pin"]}<span>Directions</span></a></div></div>
<div class="map rv"><iframe title="Map to Arnold Law, 718 N Orange Ave, Green Cove Springs" src="https://maps.google.com/maps?q={LAT},{LNG}&amp;z=16&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div>
<form class="pad rv" id="intake" novalidate><div class="pad-top" aria-hidden="true"></div><div class="pad-body"><p class="kick"><span>Intake sheet · demo</span></p><h2>Start your intake sheet</h2><p class="pad-note"><b>Design preview:</b> this form doesn't send anything. It builds a summary you can read out when you call. {NOT_ADVICE}</p>
<fieldset><legend>Type of matter</legend><div class="chips">{"".join(f'<label><input type="radio" name="matter" value="{E(m)}"{" checked" if i==0 else ""}><span>{E(m)}</span></label>' for i,m in enumerate(mats))}</div></fieldset>
<fieldset><legend>County</legend><div class="chips">{"".join(f'<label><input type="radio" name="county" value="{E(c)}"{" checked" if i==0 else ""}><span>{E(c)}</span></label>' for i,c in enumerate(cnty))}</div></fieldset>
<fieldset><legend>Consultation</legend><div class="chips">{"".join(f'<label><input type="radio" name="consult" value="{v}"{" checked" if i==0 else ""}><span>{v}</span></label>' for i,v in enumerate(["In the office","By phone"]))}</div></fieldset>
<div class="row2"><label class="fld"><span>Your name</span><input name="fname" autocomplete="name"></label><label class="fld"><span>Phone number</span><input name="fphone" type="tel" autocomplete="tel"></label></div>
<label class="fld"><span>Upcoming court date, if any</span><input name="fdate" placeholder="e.g. Dec 14"></label>
<label class="fld"><span>In a sentence, what's going on? <small>(no confidential details)</small></span><textarea name="fmsg" rows="3"></textarea></label>
<button class="btn" type="submit">{I["file"]}<span>Prepare my intake summary</span></button>
<div class="ticket" hidden aria-live="polite"><p class="t-h">INTAKE SUMMARY · ARNOLD LAW · DEMO</p><pre class="t-body"></pre><p class="t-note">Nothing was sent. Call the office and read this out, or bring it with you.</p>{btn_call()}</div></div></form>
</div></section>'''
    return page('contact.html','Contact Arnold Law | (904) 284-5618 | Green Cove Springs, FL','Call Arnold Law at (904) 284-5618 or (904) 264-3627, or visit 718 N Orange Ave, Green Cove Springs, FL 32043, across from the Clay County Courthouse. Open Mon–Fri 8:30–5:30.','contact.html',t,[schema_firm(),crumbs('Contact','contact.html')])
def e404():
    t=f'''<section class="e404"><div class="wrap e404-g"><div><p class="kick"><span>Error 404 · not in the record</span></p><h1 class="obj">Objection!</h1><p class="lede">That page isn't in the record. <em>Sustained.</em> Even the bobblehead couldn't find it.</p><div class="ctas"><a class="btn" href="{REPO}index.html">{I["arrow"]}<span>Back to the home page</span></a>{btn_call('ghost')}</div></div>
<figure class="folder" data-tab="Exhibit 404"><div class="folder-back" aria-hidden="true"></div><div class="folder-photo"><img src="{REPO}img/{PH["bobble"][0]}.webp" alt="{E(PH["bobble"][1])}" width="{isz(PH["bobble"][0])[0]}" height="{isz(PH["bobble"][0])[1]}"></div><span class="stampr" aria-hidden="true">Not found<small>Sustained</small></span><figcaption>{E(PH["bobble"][1])}</figcaption></figure></div></section>'''
    return page('404.html','Page not found | Arnold Law','This page is not in the record. Head back to the Arnold Law home page.','404.html',t,[],abs_=True)
def llms():
    L=[f'# {NAME}',f'> {DESC_SITE}','','Design preview by RGWebD (not the official site).','','## Contact',f'- Address: {ADDR} (across the street from the Clay County Courthouse)',f'- Phone: {PHONE} (also {PHONE2}); fax {FAX}',f'- Email: {EMAIL}',f'- Hours: Monday–Friday 8:30 AM–5:30 PM; Saturday–Sunday closed',f'- Google rating: {RATING} from {COUNT} reviews',f'- Google Maps: {GMAPS}','','## Attorneys']
    for k in ('jim','jimmy'):
        a=ATT[k]; L.append(f'- {a["name"]} ({a["legal"]}), {a["role"]}. Admitted to The Florida Bar {a["admitted"]} (Bar #{a["bar"]}). {a["school"]}. Handles: {", ".join(a["areas"])}.')
    L+=['','## Practice areas']+[f'- {p["tab"]}: {", ".join(p["items"])}' for p in PRACTICE]+[f'- Injury & accidents: {", ".join(ALSO)}','','## Facts',f'- Established 1973; slogan "{SLOGAN}"','- Represents Clay, St. Johns, Duval and Putnam County residents; assists Florida residents statewide','- Office or phone consultations; first consultation is free','- Criminal fees generally flat fee; payment plans may be accepted (payment plans on criminal cases through Lending USA). Family matters: retainer with hourly rate.','','## Pages']
    L+=[f'- [{t}]({BASE}{"" if h=="index.html" else h})' for h,t in NAV]
    L+=['- [Payment plans]('+BASE+'payment-plans.html)','- [Legal notices]('+BASE+'legal.html)']
    for g,G_ in GROUPS.items():
        L+=['',f'## {G_["name"]} library ({len(BYG[g])} pages)',f'- [{G_["name"]} overview]({BASE}{G_["hub"]}): {G_["lead"]}']
        L+=[f'- [{a["label"]}]({BASE}{a["path"]}): {a["excerpt"]}' for a in BYG[g]]
    L+=['',f'## Notice','- '+DISCLAIMER,'- '+NOT_ADVICE]
    return '\n'.join(L)+'\n'
def og():
    W,H=1200,630; im=Image.open(f'{ROOT}/img/{PH["court"][0]}.webp').convert('RGB')
    s=max(W/im.width,H/im.height); im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS); im=im.crop(((im.width-W)//2,(im.height-H)//2,(im.width-W)//2+W,(im.height-H)//2+H))
    ov=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(ov)
    for x in range(W): d.line([(x,0),(x,H)],fill=(15,28,46,int(235*max(0,1-x/760))))
    im=Image.alpha_composite(im.convert('RGBA'),ov)
    lg=Image.open(f'{ROOT}/brand/logo-light.png'); lg=lg.resize((520,round(lg.height*520/lg.width)),Image.LANCZOS); im.alpha_composite(lg,(60,220))
    d=ImageDraw.Draw(im); d.rectangle([0,H-10,W,H],fill=(179,38,30))
    im.convert('RGB').save(f'{OUT}/og.jpg',quality=86)
def main():
    if os.path.exists(OUT):
        for f in os.listdir(OUT):
            p=os.path.join(OUT,f); shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
    os.makedirs(OUT,exist_ok=True)
    shutil.copytree(f'{ROOT}/img',f'{OUT}/img'); shutil.copytree(f'{ROOT}/fonts',f'{OUT}/fonts'); os.makedirs(f'{OUT}/brand')
    for f in os.listdir(f'{ROOT}/brand'):
        if not f.startswith('_') and f.endswith(('.svg','.png','.ico','.webp')): shutil.copy(f'{ROOT}/brand/{f}',f'{OUT}/brand/{f}')
    shutil.copy(f'{ROOT}/brand/favicon.ico',f'{OUT}/favicon.ico')
    shutil.copy(f'{ROOT}/src/site.css',f'{OUT}/site.css'); shutil.copy(f'{ROOT}/src/site.js',f'{OUT}/site.js')
    pages={'index.html':home(),'practice-areas.html':practice(),'attorneys.html':attorneys(),'about.html':about(),'reviews.html':reviews(),'faq.html':faq(),'contact.html':contact()}
    pages.update(more_pages()); pages['404.html']=e404()
    for k,v in list(pages.items()):
        pre='../'*k.count('/')
        v=v.replace('@@/',pre)
        if pre:
            v=re.sub(r'((?:href|src)=")(?!https?:|#|mailto:|tel:|sms:|data:|/|\.\./)',lambda m:m.group(1)+pre,v)
        os.makedirs(os.path.dirname(f'{OUT}/{k}'),exist_ok=True)
        pages[k]=v
    for k,v in pages.items():
        if re.search(r'\{[A-Z_]+\}',re.sub(r'<script.*?</script>','',v,flags=re.S)): raise SystemExit(f'placeholder leak in {k}')
        if re.search(r'\b(best|expert|specialist|guarantee[ds]?)\b',re.sub(r'<script.*?</script>|cannot guarantee|can guarantee an outcome|guarantee an outcome|best possible result|rights guaranteed|best interest','',v,flags=re.S|re.I),re.I): raise SystemExit(f'bar-rule word in {k}: '+re.search(r'.{40}\b(best|expert|specialist|guarantee[ds]?)\b.{40}',re.sub(r'<script.*?</script>|cannot guarantee|guarantee an outcome|best possible result|rights guaranteed|best interest','',v,flags=re.S|re.I),re.I|re.S).group(0))
        open(f'{OUT}/{k}','w').write(v)
    open(f'{OUT}/llms.txt','w').write(llms())
    open(f'{OUT}/robots.txt','w').write(f'User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    urls=''.join(f'<url><loc>{BASE}{"" if k=="index.html" else k}</loc><lastmod>2026-12-05</lastmod></url>' for k in pages if k!='404.html')
    open(f'{OUT}/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    open(f'{OUT}/.nojekyll','w').write('')
    og(); print('built',len(pages),'pages ->',OUT)
exec(open(os.path.join(ROOT,'more.py')).read())
if __name__=='__main__': main()
