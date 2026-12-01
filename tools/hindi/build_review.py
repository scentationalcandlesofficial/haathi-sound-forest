import json, re, base64, os, glob, subprocess, shutil
R='/home/claude/haathi-sound-forest'; OUT='review'
allt=json.load(open('hi/ALL_b2.json')); en=json.load(open('en_b2.json')); enP=json.load(open('en_P.json'))
pk=json.load(open('p_keys.json')); newP=set(pk['missing'])
app=open(f'{R}/app.js').read()
def cap(k):
    for m in re.finditer(r"'%s'"%re.escape(k),app):
        mm=re.match(r"[^\]]*\]\s*,\s*(['`\"])(.*?)\1",app[m.end():m.end()+400])
        if mm and len(mm.group(2))>1: return mm.group(2)
    return ''
def js(cmd): return json.loads(subprocess.check_output(['node','-e','global.window={};'+cmd]))
EN_ST=js('eval(require("fs").readFileSync("%s/stories/pilot.js","utf8"));console.log(JSON.stringify(window.HAATHI_STORIES_PILOT.filter(s=>s.band==="3 to 4")))'%R)
RID_EN=js('eval(require("fs").readFileSync("%s/riddles/riddles.js","utf8"));console.log(JSON.stringify(window.HAATHI_RIDDLES))'%R)
RID_HI=json.load(open('hi/RID.json'))
H={};H.update(json.load(open('hi/stories_A1.json')));H.update(json.load(open('hi/stories_A2.json')))
rows=[]
strip=lambda t:(t or '').replace('{','').replace('}','')
for s in EN_ST:
    h=H[s['id']];g=h['title'];gs=s['title']+(f" · {s['series']} {s['ep']}" if s.get('series') else '')
    add=lambda **r: rows.append(dict(s='stories',g=g,gs=gs,**r))
    add(id=f"{s['id']} title",lab='Title',en=s['title'],hi=h['title'],a=f"ST_{s['id']}_t")
    for i,(p,q) in enumerate(zip(s['pages'],h['pages'])):
        if p.get('ask'):
            add(id=f"{s['id']} p{i+1} question",lab=f'Page {i+1}, question',ask=1,en=p['ask']+' '+' / '.join(o[1] for o in p['opts']),hi=q[0]+' '+' / '.join(q[1]),a=f"ST_{s['id']}_{i}")
            add(id=f"{s['id']} p{i+1} answer",lab=f'Page {i+1}, after the answer',en=p['yes'],hi=q[2],a=f"ST_{s['id']}_{i}y")
        else:
            t=q['t'] if isinstance(q,dict) else q
            add(id=f"{s['id']} p{i+1}",lab=f'Page {i+1}'+(' (Try it)' if p.get('ctx') else '')+(' (verse: same Sanskrit audio as English)' if p.get('sh') else ''),en=strip(p['t']),hi=strip(t),a=f"ST_{s['id']}_{i}")
    add(id=f"{s['id']} end",lab='Last page: moral and question',en=(s['moral']+' ' if s['moral'] else '')+s['talk'],hi=(h['moral']+' ' if h['moral'] else '')+h['talk'],a=f"ST_{s['id']}_e")
    for k,((we,de),(wh,dh)) in enumerate(zip(s['words'].items(),h['words'].items())):
        add(id=f"{s['id']} word {k+1}",lab=f'Word to tap: {wh}',en=f'{we}: {de}',hi=dh,a=f"ST_{s['id']}_w{k}")
SEC=[('instructions',('P_',)),('cards',('D_',)),('facts',('SEC_','SND_','F_')),('maths',('N_','T_','STY_')),('quiz',('Q_','MC_','MQ_','OQ_','SQ_','BIN_'))]
GN={'P_':None,'D_':None,'SEC_':'Section names','SND_':'Animal and thing sounds','F_':'Facts','N_':'Numbers','T_':'Clock times','STY_':'Story sums','Q_':'True or false','MC_':'Pick the answer','MQ_':'Pick the answer (more)','OQ_':'Order games','SQ_':'Sort games','BIN_':'Sorting baskets'}
def nkey(k):
    m=re.match(r'([A-Z]+_)(\d+)$',k);return (m.group(1),int(m.group(2))) if m else (k,0)
for sec,pres in SEC:
    for pre in pres:
        ks=sorted([k for k in allt if k.startswith(pre)],key=nkey)
        for k in ks:
            e=en.get(k) or enP.get(k) or cap(k) or '(a piece the app joins with other words)'
            rows.append(dict(s=sec,g=GN[pre],id=k,en=e,hi=allt[k],a='H'+k,nw=1 if k in newP else 0))
D=json.load(open('hi/D.json'))
for k,cl in RID_EN.items():
    for i,c in enumerate(cl):
        rows.append(dict(s='riddles',g=D.get('D_'+k,k),gs=k,id=f'riddle {k} {i+1}',lab=f'Clue {i+1}',en=c,hi=RID_HI[k][i],a=f'RID_{k}_{i}'))
os.makedirs(OUT,exist_ok=True)
json.dump(rows,open(f'{OUT}/review-data.json','w'),ensure_ascii=False,separators=(',',':'))
def bundle(pattern,prefix,name,only=None):
    d={}
    for f in sorted(glob.glob(pattern)):
        if only and os.path.basename(f).rsplit('_',1)[0] not in only: continue
        d[prefix+os.path.basename(f)[:-4]]=base64.b64encode(open(f,'rb').read()).decode()
    open(f'{OUT}/{name}','w').write('window.HAATHI_VOICES=window.HAATHI_VOICES||{A:{}};Object.assign(window.HAATHI_VOICES.A,'+json.dumps(d,separators=(',',':'))+');')
    return len(d)
print('stories audio',bundle('stories-hi/*.mp3','ST_','rv-stories.js',{s['id'] for s in EN_ST}),'riddles audio',bundle('riddles-hi/*.mp3','RID_','rv-riddles.js'))
for sec in ['games','cards','maths','quiz']: shutil.copy(f'{R}/hi/clips-hi-{sec}.js',f'{OUT}/')
print('rows',len(rows),{s:sum(1 for r in rows if r['s']==s) for s in ['stories','instructions','cards','facts','maths','quiz','riddles']})
print('no english',sum(1 for r in rows if r['en'].startswith('(a piece')))
for f in sorted(os.listdir(OUT)): print(f, round(os.path.getsize(f'{OUT}/{f}')/1e6,2))
