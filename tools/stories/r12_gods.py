# Release 12 data edits on stories/pilot.js (run once):
#  1. gods and other figures drawn as SVG (stories/art/gods/*.svg) instead of emoji: cast "e" becomes "img:<id>"
#  2. scene emoji that stand for gods or foreign-looking figures become img: sprites; Gajraj loses his crown
#  3. gods never "shake" (trembling looked undignified): shake -> sway on their sprites
#  4. Hanuman and Rama's army are "vanaras", not "monkeys" (new tap word in 5 stories)
# Prints the page keys whose English narration must be regenerated.
import json,re,sys
P='stories/pilot.js'
L=open(P).read().split('\n'); i=[k for k,l in enumerate(L) if l.startswith('window.HAATHI_STORIES_PILOT=')][0]
arr=json.loads(L[i][len('window.HAATHI_STORIES_PILOT='):].rstrip().rstrip(';')); S={s['id']:s for s in arr}
CAST={'gmoon2':{'ganesha':'ganesha'},'grace2':{'ganesha':'ganesha','kartik':'kartikeya','shiva':'shiva','parvati':'parvati'},
 'butter2':{'krishna':'krishna_child'},'squirrel2':{'rama':'rama'},'hsun2':{'hanu':'hanuman_baby','anjana':'anjana','vayu':'vayu','indra':'indra'},
 'govardhan2':{'krishna':'krishna_child','indra':'indra'},'dhruva2':{'narada':'narada','vishnu':'vishnu'},'sudama2':{'krishna':'krishna'},
 'ram1b':{'rama':'rama_baby','laksh':'lakshmana_baby'},'ram2b':{'rama':'rama','laksh':'lakshmana','vish':'rishi'},'ram3b':{'rama':'rama','sita':'sita','vish':'rishi'},
 'ram4b':{'rama':'rama','sita':'sita','laksh':'lakshmana'},'ram5b':{'rama':'rama','laksh':'lakshmana'},'ram6b':{'rama':'rama','sita':'sita','laksh':'lakshmana','ravana':'ravana'},
 'ram7b':{'rama':'rama','laksh':'lakshmana'},'ram8b':{'hanuman':'hanuman','sita':'sita','ravana':'ravana'},'ram9b':{'rama':'rama','hanuman':'hanuman','ravana':'ravana'},
 'ram10b':{'rama':'rama','sita':'sita'},'mb5b':{'yaksha':'yaksha'},'mb7b':{'krishna':'krishna'},'mb8b':{'krishna':'krishna'},'mb9b':{'krishna':'krishna'},'mb10b':{'krishna':'krishna'},
 'axe2':{'devi':'river_goddess'}}
# (story, page or None for all pages, emoji, art); art None = remove the sprite
SCENE=[('hsun2',9,'👴🏽','brahma'),('hsun2',9,'🧔🏽','indra'),('hsun2',11,'🐒','hanuman'),('sudama2',0,'👦🏽','krishna_child'),('sudama2',1,'👦🏽','krishna_child'),  # then the two =Sudama tokens were put back to 👦🏽 by hand

 ('sudama2',0,'🪶',None),('sudama2',1,'🪶',None),('grace2',4,'🧑🏽','kartikeya'),('ram1b',11,'🤴🏽','rama'),('ram1b',11,'🧑🏽','lakshmana'),('ram3b',0,'🧑🏽','lakshmana'),
 ('ram8b',None,'🤴🏽','rama'),('ram8b',5,'🐉','surasa'),('ram9b',3,'🧜🏽‍♂️','samudra'),('ram9b',11,'👩🏽','sita'),('ram2b',None,'👹','rakshasa'),('ram6b',4,'👹','rakshasa'),('mb5b',12,'🌟','yaksha')]
GODS={'ganesha','kartikeya','shiva','parvati','krishna','krishna_child','rama','rama_baby','lakshmana','lakshmana_baby','sita','hanuman','hanuman_baby','anjana','vayu','indra','vishnu','narada','brahma','river_goddess','yaksha','samudra'}
changed=set()
for sid,m in CAST.items():
    for c in S[sid]['cast']:
        if c['k'] in m: c['e']='img:'+m[c['k']]; c.pop('acc',None); c.pop('at',None)
for sid,pg,emo,art in SCENE:
    pages=range(len(S[sid]['pages'])) if pg is None else [pg]; hit=0
    for p in pages:
        sp=S[sid]['pages'][p].get('s','')
        if '|' not in sp: continue
        bg,acts=sp.split('|',1); toks=acts.split(';'); out=[]
        for t in toks:
            if t.startswith(emo+'@'):
                hit+=1
                if art is None: continue
                t='img:'+art+t[len(emo):]
            out.append(t)
        S[sid]['pages'][p]['s']=bg+'|'+';'.join(out)
    assert hit, (sid,pg,emo)
# gods do not shake
for sid,m in CAST.items():
    keys=set(m)
    for p in S[sid]['pages']:
        sp=p.get('s','')
        if '|' not in sp: continue
        bg,acts=sp.split('|',1)
        toks=[re.sub(r'~shake','~sway',t) if (t.startswith(':') and t[1:].split('@')[0] in keys) or (t.startswith('img:') and t[4:].split('@')[0] in GODS) else t for t in acts.split(';')]
        p['s']=bg+'|'+';'.join(toks)
# Gajraj: no crown, so he cannot be taken for Ganesha
for c in S['mice2']['cast']:
    if c['k']=='gaj': c.pop('acc',None); c.pop('at',None)
# vanara wording
VDEF='A vanara is one of the forest people in the Ramayana. Vanaras look a little like monkeys, with tails, and they are brave, strong and loyal.'
EDITS={'hsun2':[(0,'a baby monkey was born','a baby {vanara} was born'),(6,'saw a tiny monkey rushing','saw a tiny vanara rushing')],
 'ram7b':[(11,'where the monkey king lives','where the {vanara} king lives'),(11,'to meet a monkey called Hanuman','to meet a vanara called Hanuman')],
 'ram8b':[(0,'Rama met a monkey called Hanuman','Rama met a {vanara} called Hanuman'),(0,'The monkey king sent his monkeys','The vanara king sent his vanaras'),(1,'The monkeys searching','The vanaras searching')],
 'ram9b':[(0,'of monkeys and bears','of vanaras and bears'),(1,'Some monkeys growled','Some vanaras growled'),(4,'a quiet monkey who','a quiet {vanara} who'),(6,'Big monkeys pulled','Big vanaras pulled'),(6,'Little monkeys carried','Little vanaras carried')],
 'squirrel2':[(1,"said the monkeys","said the {vanaras}"),(7,'The big monkeys laughed','The big vanaras laughed')]}
for sid,eds in EDITS.items():
    s=S[sid]
    for p,a,b in eds:
        t=s['pages'][p]['t']; assert t.count(a)==1,(sid,p,a); s['pages'][p]['t']=t.replace(a,b); changed.add(f'{sid}_{p}')
    key='vanaras' if sid=='squirrel2' else 'vanara'
    s['words'][key]=VDEF.replace('A vanara is','Vanaras are').replace('Vanaras look','They look') if key=='vanaras' else VDEF
    changed.add(f"{sid}_w{len(s['words'])-1}")
L[i]='window.HAATHI_STORIES_PILOT='+json.dumps(arr,ensure_ascii=False)+';'
open(P,'w').write('\n'.join(L))
print(' '.join(sorted(changed)))
