# Usage: python3 story_jobs.py out.json stories_X.json [...]  -> TTS jobs for Hindi story narration (stories-hi/{id}_{key}.mp3)
import json,re,sys
nw=json.load(open('hi/numwords.json'))
n2w=lambda t: re.sub(r'\d+',lambda m: nw[int(m.group(0))] if int(m.group(0))<=100 else m.group(0),t)
clean=lambda t: n2w(t.replace('{','').replace('}',''))
H={}
for f in sys.argv[2:]: H.update(json.load(open(f)))
jobs={}
for id,h in H.items():
  jobs[f'stories-hi/{id}_t.mp3']=h['title']
  for i,p in enumerate(h['pages']):
    if isinstance(p,list):
      jobs[f'stories-hi/{id}_{i}.mp3']=clean(p[0]+' '+', या '.join(p[1])+'?')
      jobs[f'stories-hi/{id}_{i}y.mp3']=clean(p[2])
    elif isinstance(p,dict): jobs[f'stories-hi/{id}_{i}.mp3']=clean(p['t'])
    else: jobs[f'stories-hi/{id}_{i}.mp3']=clean(p)
  jobs[f'stories-hi/{id}_e.mp3']=clean((h['moral']+' ' if h['moral'] else '')+h['talk'])
  for k,(w,d) in enumerate(h['words'].items()): jobs[f'stories-hi/{id}_w{k}.mp3']=clean(d)
json.dump(jobs,open(sys.argv[1],'w'),ensure_ascii=False)
print(len(jobs),'jobs; longest',max(len(v) for v in jobs.values()))
