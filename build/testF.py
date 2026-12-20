from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as a:
 b=a.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
 page=b.new_page(accept_downloads=True)
 page.on("pageerror",lambda e: print(e))
 page.goto(Path('watch/Ori-height-F.html').resolve().as_uri())
 for w,h in [(360,800),(390,844),(430,900),(768,1000),(1024,768),(1280,832),(1536,960)]:
    page.set_viewport_size({'width':w,'height':h})
    page.evaluate('document.fonts.ready');page.locator('img').evaluate('i=>i.decode()')
    page.screenshot(path=f'build/qaF/ui{w}.jpg',full_page=True)
    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert page.locator('#wood').inner_text()=='300.8 mm'
    page.locator('#fold').click()
    assert page.locator('#topHeight').inner_text()=='66 mm'
    page.locator('nav button').last.click()
    assert page.locator('#wood').inner_text()=='360 mm'
    page.locator('#rise').press('ArrowLeft')
    assert page.locator('#rise').input_value()=='99'
    page.locator('nav button').nth(2).click()
 for v in [40,80,100]:
    page.get_by_role('button',name=str(v)+'%',exact=True).click()
    with page.expect_download() as dl:page.locator('#save').click()
    dl.value.save_as('build/qaF/'+str(v)+'.dxf')
 print('screen and download checks ok')
 b.close()
