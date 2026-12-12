from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    import os as _o
    b=p.chromium.launch(executable_path='/opt/pw-browsers/chromium') if _o.path.exists('/opt/pw-browsers/chromium') else p.chromium.launch()
    for n,w,h in (('m',390,844),('d',1280,800)):
        pg=b.new_page(viewport={'width':w,'height':h}); errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.route('**/*',lambda r:r.continue_() if r.request.url.startswith('file:') else r.abort())
        pg.goto('file://'+__import__('os').path.abspath(__import__('os').path.join(__import__('os').path.dirname(__file__),'..','index.html'))+'')
        pg.locator('.pin').nth(3).click(); pg.wait_for_timeout(300)
        pg.locator('#map').scroll_into_view_if_needed()
        pg.locator('#mapbox').screenshot(path=f'/tmp/map_{n}.png')
        pg.click('#gplay'); pg.wait_for_timeout(400)
        box=pg.locator('#ms').bounding_box()
        for r in range(5):
            pg.mouse.click(box['x']+box['width']*(0.3+0.1*r),box['y']+box['height']*0.4); pg.wait_for_timeout(200)
            if r==0: pg.screenshot(path=f'/tmp/game1_{n}.png')
            pg.click('#gnx'); pg.wait_for_timeout(150)
        pg.screenshot(path=f'/tmp/game_end_{n}.png')
        print(n,errs,pg.evaluate('document.documentElement.scrollWidth'),pg.inner_text('#gt'))
        pg.click('#gx'); print(pg.evaluate("document.querySelector('#gm').hidden"))
    b.close()
