import asyncio, sys
from playwright.async_api import async_playwright
BASE=sys.argv[1]; TAG=sys.argv[2] if len(sys.argv)>2 else 'q1'
OUT='/workspace/lead7/qa/shots'
PAGES=['index.html','practice-areas.html','attorneys.html','about.html','reviews.html','faq.html','contact.html','nope-404-test.html']
JS=r'''() => {
 const o=document.documentElement.scrollWidth-window.innerWidth;
 const imgs=[...document.images].filter(i=>!i.closest('[hidden]'));
 const broken=imgs.filter(i=>i.getAttribute('src')&&i.complete&&i.naturalWidth===0).map(i=>i.src);
 const srcs=[...document.images].map(i=>i.getAttribute('src')).filter(s=>s&&/img\//.test(s));
 const dup=srcs.filter((s,i)=>srcs.indexOf(s)!==i);
 const hidden=[...document.querySelectorAll('.rv,.split')].filter(e=>parseFloat(getComputedStyle(e).opacity)<0.99).length;
 const stamps=[...document.querySelectorAll('.stamper')].map(s=>{const shown=[...s.querySelector('.st-face').children].map(c=>{if(c.classList.contains('band')){const m=new DOMMatrix(getComputedStyle(c.querySelector('.reel')).transform);const em=parseFloat(getComputedStyle(c).fontSize);return String(Math.round(-m.m42/em))}return c.textContent}).join('');return [shown,s.querySelector('.sr').textContent]});
 let ld=[];for(const s of document.querySelectorAll('script[type="application/ld+json"]')){try{const j=JSON.parse(s.textContent);ld.push([].concat(j['@type']).join('+'))}catch(e){ld.push('INVALID')}}
 const txt=document.body.innerText; const ph=/\{[A-Z_]+\}/.test(txt);
 const bar=(txt.replace(/cannot guarantee|guarantee an outcome|best possible result|rights guaranteed|best interest/gi,'').match(/\b(best|expert|specialist|guarantee[ds]?|results you deserve)\b/gi)||[]);
 const starChar=txt.includes('★');
 const stBad=[...document.querySelectorAll('.status b')].some(b=>/Checking/.test(b.textContent));
 const offBtns=[...document.querySelectorAll('.btn')].filter(b=>{const r=b.getBoundingClientRect();return r.width>0&&r.right>innerWidth+1}).length;
 const tw=[...document.querySelectorAll('.tw')].filter(p=>p.textContent!==p.getAttribute('aria-label')).length;
 const ring=[...document.querySelectorAll('[class*=cursor]')].length;
 return {overflow:o,broken,dup,hidden,stamps,ld,ph,bar,starChar,stBad,offBtns,tw,ring,h:document.documentElement.scrollHeight};
}'''
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    report=[]
    for w,h in [(1440,900),(390,844)]:
      for rm in ['no-preference','reduce']:
        ctx=await b.new_context(viewport={'width':w,'height':h},reduced_motion=rm)
        await ctx.add_init_script("try{sessionStorage.setItem('al_rise','1')}catch(e){}")
        for pg in PAGES:
          page=await ctx.new_page(); errs=[]
          page.on('console',lambda m: errs.append(m.text) if m.type=='error' and 'google' not in m.text.lower() and 'maps' not in m.text.lower() and not (pg.startswith('nope') and '404' in m.text) else None)
          page.on('pageerror',lambda e: errs.append(str(e)))
          await page.goto(BASE+pg,wait_until='domcontentloaded',timeout=60000); await page.wait_for_timeout(1500)
          y=0
          while y < await page.evaluate('document.body.scrollHeight'):
            await page.evaluate(f'window.scrollTo(0,{y})'); await page.wait_for_timeout(110); y+=500
          await page.wait_for_timeout(2800)
          r=await page.evaluate(JS)
          if pg.startswith('nope'): r['is404']=await page.evaluate('!!document.querySelector(".obj") && [...document.images].every(i=>i.naturalWidth>0)')
          if pg=='index.html' and rm=='no-preference':
            await page.evaluate('document.querySelector(".docket").scrollIntoView({block:"center"})'); await page.wait_for_timeout(300)
            await page.click('#dk-t-estate'); await page.wait_for_timeout(500)
            r['docket']=await page.evaluate('!document.getElementById("dk-p-estate").hidden && document.getElementById("dk-p-criminal").hidden')
            await page.focus('#dk-t-estate'); await page.keyboard.press('ArrowRight'); await page.wait_for_timeout(300)
            r['dkkey']=await page.evaluate('document.activeElement.id')
            await page.evaluate('document.querySelector(".binder").scrollIntoView({block:"center"})'); await page.wait_for_timeout(300)
            r['b0']=await page.evaluate('[...document.querySelectorAll(".binder .bpage")].findIndex(p=>p.classList.contains("on"))')
            await page.click('.binder .b-next'); await page.wait_for_timeout(6000)
            r['binder']=await page.evaluate('(()=>{const b=document.querySelector(".binder");const on=[...b.querySelectorAll(".bpage")].findIndex(p=>p.classList.contains("on"));const im=b.querySelectorAll(".bpage")[on].querySelector("img");return [on,b.querySelector(".b-cap").textContent,im.naturalWidth>0]})()')
            if w==1440: await page.screenshot(path=f'{OUT}/{TAG}_binder_1440.png')
            await page.keyboard.type('objection'); await page.wait_for_timeout(500)
            r['egg']=await page.evaluate('!!document.querySelector(".egg")')
            if w==390:
              await page.evaluate('window.scrollTo(0,0)'); await page.wait_for_timeout(300)
              await page.click('.burger'); await page.wait_for_timeout(500)
              r['menu']=await page.evaluate('getComputedStyle(document.querySelector(".mmenu")).visibility')
              await page.screenshot(path=f'{OUT}/{TAG}_menu_390.png')
              await page.click('.burger'); await page.wait_for_timeout(400)
          if pg=='contact.html' and rm=='no-preference':
            await page.fill('input[name=fname]','Test Person'); await page.check('input[value="Family law"]',force=True)
            await page.click('#intake button[type=submit]'); await page.wait_for_timeout(500)
            r['form']=await page.evaluate('(()=>{const t=document.querySelector(".ticket");return !t.hidden && t.textContent.includes("Family law") && t.textContent.includes("Test Person")})()')
          r.update(page=pg,w=w,rm=rm,errs=errs); report.append(r)
          if rm=='no-preference' and pg!='nope-404-test.html':
            await page.evaluate('window.scrollTo(0,0)'); await page.wait_for_timeout(500)
            await page.screenshot(path=f'{OUT}/{TAG}_{pg[:-5]}_{w}.png')
          await page.close()
        await ctx.close()
    await b.close()
    bad=0
    for r in report:
      iss=[]
      if r['overflow']>0: iss.append(f"overflow {r['overflow']}")
      if r['broken']: iss.append(f"broken {r['broken']}")
      if r['dup']: iss.append(f"dup {r['dup']}")
      if r['hidden']: iss.append(f"hidden {r['hidden']}")
      if any(a!=b for a,b in r['stamps']): iss.append(f"stamps {r['stamps']}")
      if 'INVALID' in r['ld']: iss.append('ld invalid')
      if r['ph']: iss.append('placeholder')
      if r['bar']: iss.append(f"bar words {r['bar']}")
      if r['starChar']: iss.append('star char')
      if r['stBad']: iss.append('status unset')
      if r['offBtns']: iss.append(f"btn off {r['offBtns']}")
      if r['tw']: iss.append(f"typewriter {r['tw']}")
      if r['ring']: iss.append('cursor element')
      if r['errs']: iss.append(f"errs {r['errs'][:3]}")
      if 'docket' in r and not r['docket']: iss.append('docket')
      if 'dkkey' in r and r['dkkey']!='dk-t-realestate': iss.append(f"dkkey {r['dkkey']}")
      if 'binder' in r and not (r['binder'][0]==(r['b0']+1)%6 and chr(66+r['b0']) in r['binder'][1] and r['binder'][2]): iss.append(f"binder {r['binder']}")
      if 'egg' in r and not r['egg']: iss.append('egg')
      if 'menu' in r and r['menu']!='visible': iss.append('menu')
      if 'is404' in r and not r['is404']: iss.append('404 page broken')
      if 'form' in r and not r['form']: iss.append('form')
      bad+=bool(iss)
      print(f"{r['page']:20} {r['w']} {r['rm']:13} h={r['h']:6} ld={r['ld']} {'OK' if not iss else iss}")
    print('ISSUES' if bad else 'ALL CLEAN')
asyncio.run(run())
