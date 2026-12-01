# Builds gk/gk-data.js (adds the General knowledge topics to window.DISCOVER) and the voice job lists.
# Run from the repo root: python3 tools/gk/build_gk.py  -> gk/gk-data.js, /tmp/gk_en_jobs.json, /tmp/gk_hi.json
import json,sys,os
sys.path.insert(0,os.path.dirname(__file__)); from content import *
reg={};secs=[];en={};hi={}
for s in SECTIONS:
    items=[]
    for k,e,n,f,hn,hf,c in s['items']:
        reg[k]=dict(e=e,n=n,f=f,c=c); items.append(dict(k=k,e=e,n=n,f=f,c=c))
        en['D_'+k]=n; en['F_'+k]=f; hi['D_'+k]=hn; hi['F_'+k]=hf
    secs.append(dict(id=s['id'],name=s['name'],icon=s['icon'],age=s['age'],label='thing',items=items,games=s['games'],maxAge=99,gk=True))
    en['SEC_'+s['id']]=s['name']; hi['SEC_'+s['id']]=s['hi']
for k,e,n,hn in EXTRA: reg[k]=dict(e=e,n=n,f='',c=''); en['D_'+k]=n; hi['D_'+k]=hn
quiz={sid:[[i,v,t] for i,v,t,h in qs] for sid,qs in QUIZ.items()}
for qs in QUIZ.values():
    for i,v,t,h in qs: en[f'Q_{i}']=t; hi[f'Q_{i}']=h
mcq={sid:[[i,a,ds,t] for i,a,ds,t,h in qs] for sid,qs in MCQ.items()}
for qs in MCQ.values():
    for i,a,ds,t,h in qs: en[f'MC_{i}']=t; hi[f'MC_{i}']=h
sort={}
for key,sp in SORT.items():
    sort[key]=dict(name=sp['name'],bins=[dict(k=b,e=e,n=n,items=it) for b,e,n,h,it in sp['bins']])
    en['SQ_'+key]=sp['name']; hi['SQ_'+key]=sp['hi']
    for b,e,n,h,it in sp['bins']: en['BIN_'+b]=n; hi['BIN_'+b]=h
order={}
for key,o in ORDER.items(): order[key]=dict(name=o['name'],steps=o['steps']); en['OQ_'+key]=o['name']; hi['OQ_'+key]=o['hi']
for k,(e,h) in P_LINES.items(): en[k]=e; hi[k]=h
fam={s['id']:s['family'] for s in SECTIONS}
js=('/* General knowledge topics (Release 13), built by tools/gk/build_gk.py from tools/gk/content.py. Adds to window.DISCOVER before app.js runs. */\n'
 '(function(){var D=window.DISCOVER;if(!D)return;\n'
 'Object.assign(D.reg,'+json.dumps(reg,ensure_ascii=False)+');\n'
 'D.sections.push.apply(D.sections,'+json.dumps(secs,ensure_ascii=False)+');\n'
 'Object.assign(D.quiz,'+json.dumps(quiz,ensure_ascii=False)+');\nObject.assign(D.mcq,'+json.dumps(mcq,ensure_ascii=False)+');\n'
 'Object.assign(D.sort,'+json.dumps(sort,ensure_ascii=False)+');\nObject.assign(D.order,'+json.dumps(order,ensure_ascii=False)+');\n'
 'window.HAATHI_GK={topics:'+json.dumps([s['id'] for s in SECTIONS])+',also:'+json.dumps(EXISTING_GK)+',family:'+json.dumps(fam)+'};})();\n')
open('gk/gk-data.js','w').write(js)
json.dump(en,open('/tmp/gk_en_jobs.json','w'),ensure_ascii=False,indent=0); json.dump(hi,open('/tmp/gk_hi.json','w'),ensure_ascii=False,indent=0)
print('reg',len(reg),'sections',len(secs),'en lines',len(en),'hi lines',len(hi))
