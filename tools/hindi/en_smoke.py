import json
from playwright.sync_api import sync_playwright
prof={"profile":{"name":"Ria","age":6,"limit":15},"settings":{"sfx":True},"placed":3}
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome');ctx=b.new_context(viewport={'width':360,'height':740},service_workers='block');pg=ctx.new_page();errs=[];reqs=[]
    pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('request',lambda r:reqs.append(r.url))
    pg.add_init_script('localStorage.setItem("haathi-journey-v3",%s);localStorage.setItem("haathi-nd-note","seen")'%json.dumps(json.dumps(prof)))
    pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(2500);H='window.__haathi'
    print('langs',pg.evaluate(H+'.S().settings.langs'))
    print('hi files requested',[u for u in reqs if '/hi/' in u])
    print('hiKey P_add2',pg.evaluate(H+'.r11.hiKey("P_add2")'),'cards',pg.evaluate(H+'.r11.hiCards(["D_apple"])'))
    pg.evaluate(H+'.openStory("crow2")');pg.wait_for_timeout(800)
    print('title',pg.locator('#st-title').inner_text(),'btn',pg.locator('#st-lang').inner_text())
    pg.evaluate(H+'.go("corner");'+H+'.openStories()');pg.wait_for_timeout(600)
    print('badges',pg.locator('.st-hib').count(),'first title',pg.locator('.st-card b').first.inner_text())
    # start a game to make sure say() works
    pg.evaluate(H+'.go("home")');pg.wait_for_timeout(300)
    pg.evaluate('window.__SAY=[]');pg.evaluate(H+'.ACT.d_whoami&&0')
    print('errors',errs)
    b.close()
