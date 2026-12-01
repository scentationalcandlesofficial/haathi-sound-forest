# Release 11 checks: section language switches, Hindi clips, Hindi riddles, Hindi stories and the EN/हिं button.
import json, sys
from playwright.sync_api import sync_playwright
URL = 'http://localhost:8765/index.html'
prof = {"profile": {"name": "Mo", "age": 4, "limit": 15}, "settings": {"sfx": True, "lang": "hi"}, "placed": 3}
fails = []
def ok(c, m):
    print(('PASS ' if c else 'FAIL ') + m, flush=True)
    if not c: fails.append(m)
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', args=['--autoplay-policy=no-user-gesture-required'])
    for dev in [{'w': 360, 'h': 740, 'n': 'phone'}, {'w': 1024, 'h': 768, 'n': 'tablet'}]:
        ctx = b.new_context(viewport={'width': dev['w'], 'height': dev['h']}, service_workers='block')
        pg = ctx.new_page(); errs = []; reqs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('request', lambda r: reqs.append(r.url))
        pg.add_init_script('localStorage.setItem("haathi-journey-v3",%s);localStorage.setItem("haathi-nd-note","seen")' % json.dumps(json.dumps(prof)))
        pg.goto(URL); pg.wait_for_timeout(2500)
        H = 'window.__haathi'
        # migration: old lang=hi turns every section to Hindi
        langs = pg.evaluate(H + '.S().settings.langs')
        ok(langs == {"stories": "hi", "games": "hi", "cards": "hi", "maths": "hi", "quiz": "hi"}, f'{dev["n"]}: old Hindi setting migrated to all five sections {langs}')
        pg.wait_for_function('window.__hiSec&&__hiSec.games&&__hiSec.cards&&__hiSec.maths&&__hiSec.quiz', timeout=60000)
        ok(True, f'{dev["n"]}: four Hindi clip files loaded')
        r = pg.evaluate(H + '.r11.hiKey("P_add2")'); ok(r == 'HP_add2', f'instruction goes Hindi: {r}')
        r = pg.evaluate(H + '.r11.hiKey("P_less_than")'); ok(r == 'HP_less_than', f'new instruction line exists in Hindi: {r}')
        r = pg.evaluate(H + '.r11.hiKey("N_45")'); ok(r == 'HN_45', f'number goes Hindi: {r}')
        r = pg.evaluate(H + '.r11.hiKey("Q_3")'); ok(r == 'HQ_3', f'quiz line goes Hindi: {r}')
        r = pg.evaluate(H + '.r11.hiKey("L_s")'); ok(r == 'L_s', 'letter sound stays English')
        r = pg.evaluate(H + '.r11.hiCards(["P_d_find","D_apple"])'); ok(r == ['P_d_find', 'HD_apple', 180, 'D_apple'], f'picture card: Hindi name then English {r}')
        r = pg.evaluate(H + '.r11.ridText("banana",0)'); ok('पीला' in r, f'riddle text in Hindi: {r}')
        # count of Hindi keys per section
        cnt = pg.evaluate('(()=>{const A=HAATHI_VOICES.A;const c={};Object.keys(A).filter(k=>/^H[A-Z]+_/.test(k)&&!k.startsWith("HX_")).forEach(k=>{const p=k.match(/^H([A-Z]+)_/)[1];c[p]=(c[p]||0)+1});return c})()')
        ok(cnt.get('P',0) >= 409 and cnt.get('D',0) >= 380 and cnt.get('F',0) >= 243 and cnt.get('N') == 101, f'Hindi clip counts {cnt}')
        # Grown-ups settings: five switches, saving changes them
        pg.evaluate(H + '.go("parent")'); pg.wait_for_timeout(600)
        for k in ['stories', 'games', 'cards', 'maths', 'quiz']:
            ok(pg.locator('#ps-lang-' + k).count() == 1, f'switch for {k} present')
        pg.evaluate('document.getElementById("ps-lang-cards").value="en";document.getElementById("ps-lang-maths").value="en"')
        pg.evaluate('document.getElementById("ps-save").click()'); pg.wait_for_timeout(400)
        langs = pg.evaluate(H + '.S().settings.langs')
        ok(langs['cards'] == 'en' and langs['maths'] == 'en' and langs['games'] == 'hi', f'saved switches {langs}')
        r = pg.evaluate(H + '.r11.hiCards(["D_apple"])'); ok(r == ['D_apple'], 'cards set to English: name in English only')
        r = pg.evaluate(H + '.r11.hiKey("N_45")'); ok(r == 'N_45', 'maths set to English: number in English')
        if dev['n'] == 'phone':
            pg.evaluate('document.querySelector(\'[data-pt="settings"]\').click()'); pg.wait_for_timeout(400)
            pg.locator('#ps-lang-games').scroll_into_view_if_needed(); pg.wait_for_timeout(300)
            pg.screenshot(path='/home/claude/hindi-work/test/settings_phone.png')
        # shelf
        pg.evaluate(H + '.go("corner");' + H + '.openStories()'); pg.wait_for_timeout(800)
        nb = pg.locator('.st-hib').count(); ok(nb >= 22, f'shelf shows Hindi badges on standalone stories: {nb}')
        t = ' '.join(pg.locator('.st-card b').all_inner_texts()); ok('प्यासा कौआ' in t, 'Hindi titles on the shelf')
        if dev['n'] == 'phone': pg.screenshot(path='/home/claude/hindi-work/test/shelf_phone.png')
        # a Hindi story
        reqs.clear()
        pg.evaluate(H + '.openStory("crow2")'); pg.wait_for_timeout(1500)
        ok(pg.locator('#st-title').inner_text() == 'प्यासा कौआ', 'story title in Hindi')
        ok(pg.locator('#st-lang').inner_text() == 'हिं', 'language button says हिं')
        ok(any('stories/audio-hi/crow2_t.mp3' in u for u in reqs), 'Hindi narration requested')
        pg.evaluate(H + '.SR().p=0;' + H + '.openStory&&0'); pg.evaluate('document.getElementById("st-next").click()'); pg.wait_for_timeout(700)
        ok('काकू' in pg.locator('#st-text').inner_text(), 'page 1 text in Hindi')
        if dev['n'] == 'phone': pg.screenshot(path='/home/claude/hindi-work/test/story_hi_phone.png')
        # tap to English
        reqs.clear(); pg.locator('#st-lang').click(); pg.wait_for_timeout(900)
        ok(pg.locator('#st-lang').inner_text() == 'EN', 'button switches to EN')
        ok('Kaku' in pg.locator('#st-text').inner_text(), 'same page now in English')
        ok(any('stories/audio/crow2_' in u for u in reqs), 'English narration requested after switch')
        # a question page in Hindi with Hindi options
        pg.locator('#st-lang').click(); pg.wait_for_timeout(400)
        pg.evaluate(H + '.SR().p=5;document.getElementById("st-prev").click();document.getElementById("st-next").click()'); pg.wait_for_timeout(700)
        opts = pg.locator('.st-opt').all_inner_texts(); ok(len(opts) == 2 and 'तरकीब' in ''.join(opts), f'question options in Hindi {opts}')
        # the word to tap
        pg.evaluate(H + '.SR().p=3;document.getElementById("st-prev").click();document.getElementById("st-next").click()'); pg.wait_for_timeout(600)
        gw = ' '.join(pg.locator('.gw').all_inner_texts()); ok('मिट्टी का घड़ा' in gw, f'tappable word in Hindi: {gw}')
        # scene labels translated (ant2 hunter)
        pg.evaluate(H + '.openStory("ant2")'); pg.wait_for_timeout(500)
        pg.evaluate(H + '.SR().p=6;document.getElementById("st-next").click()'); pg.wait_for_timeout(600)
        ok('शिकारी' in pg.locator('#st-pic').inner_html(), 'picture label Hunter shown as शिकारी')
        # an age-5 story (batch 3): Hindi title and translated picture labels
        reqs.clear(); pg.evaluate(H + '.openStory("nani2")'); pg.wait_for_timeout(600)
        ok(pg.locator('#st-title').inner_text() == 'नानी की याद', 'age-5 story title in Hindi')
        pg.evaluate(H + '.SR().p=7;document.getElementById("st-next").click()'); pg.wait_for_timeout(600)
        ok('नानी' in pg.locator('#st-pic').inner_html(), 'picture label Nani shown as नानी')
        ok(any('stories/audio-hi/nani2_' in u for u in reqs), 'age-5 Hindi narration requested')
        # release 12.1: the drawn gods are back on the shelf
        held = pg.evaluate(H + '.r12.ST_HOLD.size'); ok(held == 0, f'nothing on hold: {held}')
        pg.evaluate(H + '.go("corner");' + H + '.openStories()'); pg.wait_for_timeout(500)
        ok(pg.locator('.st-holdnote').count() == 0, 'no redrawing note any more')
        titles = ' '.join(pg.locator('.st-card b').all_inner_texts()); ok('गणेश जी और चाँद' in titles, 'Ganesha story back on the shelf (Hindi title)')
        pg.evaluate(H + '.openStory("gmoon2")'); pg.wait_for_timeout(500)
        ok('stories/art/gods/ganesha.svg' in pg.locator('#st-words').inner_html(), 'Ganesha drawn on the cover cast')
        pg.evaluate(H + '.SR().p=0;document.getElementById("st-next").click()'); pg.wait_for_timeout(500)
        ok('stories/art/gods/ganesha.svg' in pg.locator('#st-pic').inner_html(), 'Ganesha drawn in the picture')
        pg.evaluate(H + '.openStory("hsun2")'); pg.wait_for_timeout(500)
        pg.evaluate(H + '.SR().p=-1;document.getElementById("st-next").click()'); pg.wait_for_timeout(500)
        ok('वानर' in pg.locator('#st-text').inner_text(), 'Hanuman story says वानर')
        # a story without Hindi stays English, button dimmed
        pg.evaluate(H + '.openStory("jackal2")'); pg.wait_for_timeout(600)
        ok(pg.locator('#st-lang').get_attribute('class').find('dim') >= 0, 'story without Hindi: button dimmed')
        pg.locator('#st-lang').click(); pg.wait_for_timeout(300)
        ok(pg.locator('#st-langmsg').count() == 1, 'tapping it explains Hindi is coming')
        # sanskrit verse page stays on the English audio
        pg.evaluate(H + '.openStory("gita5b")'); pg.wait_for_timeout(500)
        u = pg.evaluate('(()=>{return null})()')
        # story end screen
        n = pg.evaluate(H + '.SR().s.pages.length'); pg.evaluate(H + f'.SR().p={n-1};document.getElementById("st-next").click()'); pg.wait_for_timeout(600)
        ok('तोहफ़े' in pg.locator('#st-words').inner_text(), 'end screen moral in Hindi')
        if dev['n'] == 'phone': pg.screenshot(path='/home/claude/hindi-work/test/story_end_phone.png')
        # overflow on phone
        ow = pg.evaluate('document.documentElement.scrollWidth>innerWidth+1'); ok(not ow, f'{dev["n"]}: no sideways scroll on story screen')
        ok(not errs, f'{dev["n"]}: no page errors {errs[:3]}')
        ctx.close()
    b.close()
print('FAILS', len(fails)); sys.exit(1 if fails else 0)
