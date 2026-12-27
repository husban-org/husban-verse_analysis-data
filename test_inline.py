from pathlib import Path
from playwright.sync_api import sync_playwright
import json
root=Path(__file__).resolve().parent
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content((root/'preview.html').read_text())
 # Verify anchors generated inside paragraphs and headings, not separate chips/buttons.
 all_links=page.locator('#content p a.ayah-inline').all();assert all_links
 for link in all_links:
  href=link.get_attribute('href');assert href.startswith('https://husban.org/#/quran/')
 assert page.locator('#content button').count()==0
 assert page.locator('#content .refs, #content a.ref').count()==0
 assert page.locator('a.ayah-inline').filter(has_text='১:৬–৭').first.get_attribute('href')=='https://husban.org/#/quran/1/6'
 # Test safe plain text, Bangla/ASCII/Arabic numerals, ranges, invalid bounds, and host callback.
 result=page.evaluate('''()=>{let d=document.createElement('div');let seen=[];appendAyahText(d,'বাংলা ৪:৬৯, English 3:8, Arabic ٢:١٥٣, range ৬:১৫১–১৫৩; invalid 114:7, 115:1; <img src=x>',['4:69','6:152','6:153','1:5'],{counts:D.counts,onNavigate:r=>seen.push(r)});d.querySelector('a').click();return {anchors:[...d.querySelectorAll('a')].map(a=>[a.textContent,a.getAttribute('href')]),seen,img:d.querySelectorAll('img').length,text:d.textContent}}''')
 assert result['anchors']==[['৪:৬৯','https://husban.org/#/quran/4/69'],['3:8','https://husban.org/#/quran/3/8'],['٢:١٥٣','https://husban.org/#/quran/2/153'],['৬:১৫১–১৫৩','https://husban.org/#/quran/6/151'],['১:৫','https://husban.org/#/quran/1/5']],result
 assert result['seen']==['4:69'] and result['img']==0 and '114:7' in result['text']
 # Intercept a real click in the standalone preview to confirm navigation target without contacting live site.
 target=page.locator('#content p a.ayah-inline').first;url=target.get_attribute('href');page.evaluate('''()=>{window.clicked=null;document.addEventListener('click',e=>{let a=e.target.closest('a.ayah-inline');if(a){window.clicked=a.href;e.preventDefault()}},true)}''');target.click();assert page.evaluate('window.clicked')==url
 n=0
 for i in range(1,8):
  page.locator(f'#nav button[data-ayah="{i}"]').click()
  for r in page.locator('#content details.research').all():
   r.locator('summary').click();assert r.locator('a.ayah-inline').count()>0;r.locator('summary').click();n+=1
 assert n==43 and not errors,errors
 print('PASS inline anchors: Bengali/ASCII/Arabic numerals, range target, canonical bounds, duplicate metadata suppression, safe text, host navigation callback, actual click target and all 43 research records; no reference buttons.')
 b.close()
