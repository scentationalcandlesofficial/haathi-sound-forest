# Review page for a batch of Hindi stories only. Usage: python3 build_review_st.py OUTDIR "Title" band stories_files...
import json, subprocess, sys, base64, os, glob, re
R='/home/claude/haathi-sound-forest'; OUT,TITLE,BAND=sys.argv[1],sys.argv[2],sys.argv[3]
H={}
for f in sys.argv[4:]: H.update(json.load(open(f)))
EN=json.loads(subprocess.check_output(['node','-e','global.window={};eval(require("fs").readFileSync("%s/stories/pilot.js","utf8"));console.log(JSON.stringify(window.HAATHI_STORIES_PILOT.filter(s=>s.band==="%s")))'%(R,BAND)]))
strip=lambda t:(t or '').replace('{','').replace('}','')
rows=[]
for s in EN:
    h=H[s['id']];g=h['title'];gs=s['title']+(f" · {s['series']} {s['ep']}" if s.get('series') else '')
    add=lambda **r: rows.append(dict(s='stories',g=g,gs=gs,**r))
    add(id=f"{s['id']} title",lab='Title',en=s['title'],hi=h['title'],a=f"ST_{s['id']}_t")
    for i,(p,q) in enumerate(zip(s['pages'],h['pages'])):
        if p.get('ask'):
            add(id=f"{s['id']} p{i+1} question",lab=f'Page {i+1}, question',ask=1,en=p['ask']+' '+' / '.join(o[1] for o in p['opts']),hi=q[0]+' '+' / '.join(q[1]),a=f"ST_{s['id']}_{i}")
            add(id=f"{s['id']} p{i+1} answer",lab=f'Page {i+1}, after the answer',en=p['yes'],hi=q[2],a=f"ST_{s['id']}_{i}y")
        else:
            t=q['t'] if isinstance(q,dict) else q
            add(id=f"{s['id']} p{i+1}",lab=f'Page {i+1}'+(' (Try it)' if p.get('ctx') else '')+(' (the Sanskrit verse before it plays as in English)' if p.get('sh') else ''),en=strip(p['t']),hi=strip(t),a=f"ST_{s['id']}_{i}")
    add(id=f"{s['id']} end",lab='Last page: moral and question',en=(s['moral']+' ' if s['moral'] else '')+s['talk'],hi=(h['moral']+' ' if h['moral'] else '')+h['talk'],a=f"ST_{s['id']}_e")
    for k,((we,de),(wh,dh)) in enumerate(zip(s['words'].items(),h['words'].items())):
        add(id=f"{s['id']} word {k+1}",lab=f'Word to tap: {wh}',en=f'{we}: {de}',hi=dh,a=f"ST_{s['id']}_w{k}")
os.makedirs(OUT,exist_ok=True)
json.dump(rows,open(f'{OUT}/review-data.json','w'),ensure_ascii=False,separators=(',',':'))
d={}
for id in H:
    for f in sorted(glob.glob(f'stories-hi/{id}_*.mp3')): d['ST_'+os.path.basename(f)[:-4]]=base64.b64encode(open(f,'rb').read()).decode()
open(f'{OUT}/rv-stories.js','w').write('window.HAATHI_VOICES=window.HAATHI_VOICES||{A:{}};Object.assign(window.HAATHI_VOICES.A,'+json.dumps(d,separators=(',',':'))+');')
print('rows',len(rows),'audio',len(d),'MB',round(os.path.getsize(f'{OUT}/rv-stories.js')/1e6,1))
