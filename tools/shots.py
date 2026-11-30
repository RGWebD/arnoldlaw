import asyncio,sys
from playwright.async_api import async_playwright
BASE=sys.argv[1];TAG=sys.argv[2];PAGES=sys.argv[3].split(',')
async def run():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in [(1440,900),(390,844)]:
      ctx=await b.new_context(viewport={'width':w,'height':h});await ctx.add_init_script("try{sessionStorage.setItem('al_rise','1')}catch(e){}")
      for pg in PAGES:
        page=await ctx.new_page();errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        await page.goto(BASE+pg,wait_until='domcontentloaded',timeout=60000);await page.wait_for_timeout(1200)
        y=0
        while y<await page.evaluate('document.body.scrollHeight'):
          await page.evaluate(f'scrollTo(0,{y})');await page.wait_for_timeout(90);y+=600
        await page.wait_for_timeout(2200);await page.evaluate('scrollTo(0,0)');await page.wait_for_timeout(400)
        await page.screenshot(path=f'/workspace/lead7/qa/shots/{TAG}_{pg[:-5]}_{w}.png',full_page=True)
        ov=await page.evaluate('document.documentElement.scrollWidth-innerWidth')
        print(pg,w,'overflow',ov,'errs',errs[:3]);await page.close()
      await ctx.close()
    await b.close()
asyncio.run(run())
