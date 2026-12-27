from playwright.sync_api import sync_playwright
from pathlib import Path
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in (390,1280):
  page=b.new_page(viewport={'width':width,'height':850}); errors=[]; requests=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('request',lambda r:requests.append(r.url))
  # Browser policy blocks navigation; load actual code and JSON through an in-memory fetch fixture.
  files={str(f.relative_to(root)):json.loads(f.read_text()) for f in [root/'manifest.json',*root.glob('data/**/*.json')]}
  page.set_content((root/'staging.html').read_text().split('<script type="module">')[0])
  page.evaluate(r'(data)=>{window.fixture=data;window.requests=[];window.fetchFixture=async url=>{window.requests.push(url);const value=window.fixture[url.replace(/^\.\//, "")];return {ok:value!==undefined,status:value===undefined?404:200,json:async()=>structuredClone(value)}}}',files)
  code=(root/'integration.mjs').read_text().replace('export function ','function ')+(root/'staging.mjs').read_text().split('\n',1)[1].replace('export function ','function ')
  page.add_script_tag(content=code+'\nwindow.mountTadabbur=mountTadabbur;')
  page.evaluate('''async()=>{const input=document.querySelector('#ref');const panel=mountTadabbur(document.querySelector('#panel'),{baseURL:'.',allowDrafts:true,fetchImpl:fetchFixture,onNavigate:ref=>{input.value=ref;panel.show(ref)}});document.querySelector('#form').onsubmit=e=>{e.preventDefault();panel.show(input.value.trim().replace(/[০-৯]/g,d=>'০১২৩৪৫৬৭৮৯'.indexOf(d)))};await panel.show(input.value)}''')
  page.locator('#panel h2').wait_for()
  assert not any('/research/001/' in x for x in page.evaluate('window.requests'))
  d=page.locator('#panel > details').last; d.locator('summary').click();d.locator('section').first.wait_for(); assert any('/research/001/' in x for x in page.evaluate('window.requests'))
  page.locator('#ref').fill('৪:৬৯');page.locator('#form button').click();page.locator('#panel h2').wait_for();assert page.locator('#panel > details').count()>0
  page.locator('#ref').fill('999:999');page.locator('#form button').click();page.get_by_text('প্রকাশযোগ্য তাদাব্বুর বা গবেষণা নেই।').wait_for()
  # Default production gate does not reveal editorial drafts.
  page.evaluate('''async()=>{const panel=mountTadabbur(document.querySelector('#panel'),{baseURL:'.',fetchImpl:fetchFixture});await panel.show('1:5')}''');assert page.get_by_text('প্রকাশযোগ্য তাদাব্বুর বা গবেষণা নেই।').is_visible()
  assert not errors,errors;assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');print(f'PASS staging {width}px: actual JSON adapter, lazy research fetch, cross-ayah lookup, invalid reference, approved-only gate, no JS errors');page.close()
 b.close()
