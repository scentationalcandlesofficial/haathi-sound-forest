# Release 13 checks: General knowledge door, topics by age, games run with voice, My world untouched, Hindi lines present.
import json,sys
from playwright.sync_api import sync_playwright
fails=[]
def ok(c,m):
    print(('PASS ' if c else 'FAIL ')+m,flush=True)
    if not c: fails.append(m)
def run(age,lang):
    prof={"profile":{"name":"Mo","age":age,"limit":15},"settings":{"sfx":True,"lang":lang},"placed":3}
    with sync_playwright() as p:
        b=p.chromium.launch(channel='chrome');pg=b.new_page(viewport={'width':360,'height':740});errs=[]
        pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.add_init_script('localStorage.setItem("haathi-journey-v3",%s);localStorage.setItem("haathi-nd-note","seen")'%json.dumps(json.dumps(prof)))
        pg.goto('http://localhost:8765/index.html');pg.wait_for_timeout(2500);H='window.__haathi'
        pg.evaluate(H+'.go("lib")');pg.wait_for_timeout(300)
        ok(pg.locator('[data-door="gk"]').count()==1,f'age {age}: General knowledge door in the Library')
        if age==3: pg.screenshot(path='/home/claude/hindi-work/test/gk_lib.png')
        pg.locator('[data-door="gk"]').click();pg.wait_for_timeout(600)
        tiles=pg.locator('#corner-body .tile span').all_inner_texts()
        ok(pg.locator('#corner-title').inner_text()=='General knowledge',f'age {age}: shelf title')
        want={3:['Things Around Us','Sports and Games','Calendar and Time'],7:['Things Around Us','Sports and Games','Calendar and Time','Know India','India Quiz','Our World']}[age]
        ok(all(w in tiles for w in want),f'age {age}: topics {tiles}')
        if age==3: ok('Know India' not in tiles,'age 3: Know India not shown yet')
        if age==4 or age==3: pg.screenshot(path='/home/claude/hindi-work/test/gk_shelf.png')
        pg.locator('#corner-body .tile',has_text='Sports and Games').click();pg.wait_for_timeout(500)
        ok(pg.locator('#corner-body .pill-btn.small').first.inner_text()=='← General knowledge','back button returns to General knowledge')
        games=pg.locator('#corner-body .tile span').all_inner_texts();ok(len(games)>=6,f'sports games: {games}')
        pg.screenshot(path='/home/claude/hindi-work/test/gk_sports.png')
        missing=pg.evaluate('''(()=>{const D=window.DISCOVER,V=window.HAATHI_VOICES.A,m=[];
          D.sections.filter(s=>s.gk).forEach(s=>{if(!V['SEC_'+s.id])m.push('SEC_'+s.id);s.items.forEach(i=>{if(!V['D_'+i.k])m.push('D_'+i.k);if(i.f&&!V['F_'+i.k])m.push('F_'+i.k)});
            (D.quiz[s.id]||[]).forEach(q=>{if(!V['Q_'+q[0]])m.push('Q_'+q[0])});(D.mcq[s.id]||[]).forEach(q=>{if(!V['MC_'+q[0]])m.push('MC_'+q[0]);[q[1],...q[2]].forEach(k=>{if(!V['D_'+k])m.push('D_'+k)})})});
          ['SQ_whereitgoes','SQ_withball','OQ_timeofday','P_nd_gk','BIN_ballgame','BIN_noball','BIN_school_t','BIN_kitchen_t','BIN_toybox_t'].forEach(k=>{if(!V[k])m.push(k)});return m})()''')
        ok(not missing,f'every GK line has English voice {missing[:6]}')
        for sec,g in [('sports','mcq'),('calendar','quiz'),('around','colour'),('around','sort:whereitgoes'),('calendar','order:timeofday'),('sports','odd'),('calendar','mcq')]:
            pg.evaluate('window.__SAY=[]')
            try:
                pg.evaluate(H+f'.startRun({H}.r7.dNode("{sec}","{g}"),{{corner:"discover",sec:"{sec}"}})');pg.wait_for_timeout(900)
                said=pg.evaluate('window.__SAY.slice()');ok(len(said)>0,f'{sec} {g} runs and speaks {said[:4]}')
                if g=='colour': pg.screenshot(path='/home/claude/hindi-work/test/gk_colour.png')
                if g=='mcq' and sec=='calendar': pg.screenshot(path='/home/claude/hindi-work/test/gk_mcq.png')
            except Exception as e: ok(False,f'{sec} {g}: {e}')
        pg.evaluate(H+'.go("lib")');pg.locator('[data-door="world"]').click();pg.wait_for_timeout(500)
        w=' '.join(pg.locator('#corner-body .tile span').all_inner_texts());ok('Sports and Games' not in w and 'Things Around Us' not in w,'My world does not list the new GK topics')
        if lang=='hi':
            pg.wait_for_function('window.__hiSec&&__hiSec.cards&&__hiSec.quiz&&__hiSec.games',timeout=60000)
            hk=pg.evaluate('(()=>{const V=window.HAATHI_VOICES.A;return ["HD_cricket","HF_cricket","HQ_117","HMC_29","HSEC_sports","HSQ_withball","HBIN_noball","HOQ_timeofday","HP_nd_gk"].filter(k=>!V[k])})()')
            ok(not hk,f'Hindi GK lines loaded {hk}')
            ok(pg.evaluate(H+'.r11.hiCards(["D_cricket"])')==['HD_cricket',180,'D_cricket'],'cricket card: Hindi name then English')
        ok(not errs,f'no page errors {errs[:2]}')
        b.close()
run(3,'en');run(7,'hi')
print('FAILS',len(fails));sys.exit(1 if fails else 0)
