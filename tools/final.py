import asyncio
from playwright.async_api import async_playwright
B='https://rgwebd.github.io/arnoldlaw/';O='/workspace/lead7/qa/shots/final_'
async def prep(page,url):
  await page.goto(B+url,wait_until='domcontentloaded',timeout=60000);await page.wait_for_timeout(1500)
  y=0
  while y<await page.evaluate('document.body.scrollHeight'):
    await page.evaluate(f'scrollTo(0,{y})');await page.wait_for_timeout(100);y+=500
  await page.wait_for_timeout(2500)
async def at(page,sel,off=90):
  y=await page.evaluate(f'document.querySelector("{sel}").getBoundingClientRect().top+scrollY-{off}');await page.evaluate(f'scrollTo(0,{y})');await page.wait_for_timeout(1300)
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in [(1440,900),(390,844)]:
      ctx=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=1 if w>400 else 2)
      await ctx.add_init_script("try{sessionStorage.setItem('al_rise','1')}catch(e){}")
      pg=await ctx.new_page();await prep(pg,'index.html')
      await pg.evaluate('scrollTo(0,0)');await pg.wait_for_timeout(1500);await pg.screenshot(path=f'{O}hero_{w}.png')
      await at(pg,'.sec-docket .docket',110 if w>400 else 80);await pg.click('#dk-t-family');await pg.wait_for_timeout(700);await pg.screenshot(path=f'{O}docket_{w}.png')
      await at(pg,'.sec-gen .stampers',300 if w>400 else 120);await pg.screenshot(path=f'{O}stampers_{w}.png')
      await at(pg,'.rec-binder',160 if w>400 else 80);await pg.click('.binder .b-next');await pg.wait_for_timeout(1200);await pg.screenshot(path=f'{O}binder_{w}.png')
      await at(pg,'.sec-tx',40);await pg.screenshot(path=f'{O}transcripts_{w}.png')
      for u,n in [('attorneys.html','attorneys'),('practice-areas.html','practice')]:
        await prep(pg,u);await pg.evaluate('scrollTo(0,0)');await pg.wait_for_timeout(1200);await pg.screenshot(path=f'{O}{n}_{w}.png')
      await prep(pg,'contact.html');await pg.fill('input[name=fname]','Jane Example');await pg.check('input[value="Probate & estates"]',force=True);await pg.click('#intake button[type=submit]');await pg.wait_for_timeout(800)
      await at(pg,'#intake .ticket',300 if w>400 else 200);await pg.screenshot(path=f'{O}intake_{w}.png')
      await pg.goto(B+'missing-page',wait_until='domcontentloaded');await pg.wait_for_timeout(1500);await pg.screenshot(path=f'{O}404_{w}.png')
      if w>400:
        await pg.goto(B+'index.html');await pg.evaluate("sessionStorage.removeItem('al_rise')")
        ctx2=await b.new_context(viewport={'width':1440,'height':900});p2=await ctx2.new_page();await p2.goto(B+'index.html',wait_until='domcontentloaded');await p2.wait_for_timeout(1350);await p2.screenshot(path=f'{O}intro_1440.png');await ctx2.close()
      await ctx.close()
    await b.close()
asyncio.run(run())
