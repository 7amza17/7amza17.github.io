from playwright.sync_api import sync_playwright
from pathlib import Path
root=Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text().replace('<head>','<head><script>'+(root/'tests/indexeddb_mock.js').read_text()+'</script>',1)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html);page.wait_for_function('storageReady&&!storageBusy');page.set_default_timeout(10000)
 page.locator('nav [data-go="dictionary"]').click();page.locator('#search').fill('enhance');page.wait_for_function("document.querySelector('#results').innerText.includes('to improve the quality')");assert 'to improve the quality' in page.locator('#results').inner_text()
 page.locator('nav [data-go="add"]').click();page.locator('#word').fill('zzidbgame');page.locator('#meaning').fill('kata uji');page.locator('#wordForm button[type=submit]').click();page.wait_for_function('!storageBusy&&data.words.length===3065')
 page.locator('nav [data-go="games"]').click();page.locator('#gameScope').select_option('today');page.locator('[data-start="flash"]').click();page.locator('[data-reveal]').click();page.locator('[data-rate="1"]').click();page.wait_for_function('session.answered&&!storageBusy');page.locator('[data-next]').click();assert page.evaluate('xp()')==10
 for kind in ['mc','reverse','typing','scramble','match']:
  page.evaluate(f"screen='games';gameScope='all';gameCount=5;start('{kind}')")
  if kind=='match':
   for id in page.evaluate('session.pairs.map(x=>x.id)'):
    page.locator('[data-left="'+id+'"]').click();page.locator('[data-right="'+id+'"]').click();page.wait_for_function('(id)=>!storageBusy&&session.matched.includes(id)',arg=id)
  elif kind in ['mc','reverse']:
   idx=page.evaluate("session.options.indexOf(session.words[session.i][session.kind==='mc'?'meaning_id':'word'])");page.locator(f'[data-answer="{idx}"]').click()
  else:
   page.locator('[name=answer]').fill(page.evaluate('session.words[session.i].word'));page.locator('#answerForm button[type=submit]').click()
  page.wait_for_function('session.answered&&!storageBusy');print(kind,'passed',flush=True)
 assert page.evaluate('async()=> (await dbRead()).state.activity[day()].correct')==10
 assert not errors,errors
 b.close();print('PASS: add/search and 6 games with asynchronous commit (simulated IndexedDB)')
