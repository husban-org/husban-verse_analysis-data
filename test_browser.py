from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in (390,1280):
  page=b.new_page(viewport={'width':width,'height':850},reduced_motion='reduce'); errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content(Path('preview.html').read_text()); n=0
  for i in range(1,8):
   page.locator(f'#nav button[data-ayah="{i}"]').click(); assert page.locator('#content > details').count()==8
   for r in page.locator('#content details.research').all():
    assert not r.evaluate('(e)=>e.open');r.locator('summary').click();assert r.evaluate('(e)=>e.open'); assert r.locator('.section').count()>=3;r.locator('summary').click();n+=1
   assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),i
  page.locator('#query').fill('৪:৬৯');page.locator('#find').click();assert page.locator('#results details.research').count()>0
  page.locator('#query').fill('999:999');page.locator('#find').click();assert page.locator('#results details.research').count()==0
  assert not errors,errors;print(f'PASS Chromium {width}px: seven verses, {n} research expansions, cross-reference lookup, no overflow or JS errors');page.close()
 b.close()
