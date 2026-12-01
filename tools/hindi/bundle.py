# Builds the Hindi files the app loads: hi/clips-hi-{games,cards,maths,quiz}.js, stories/pilot-hi.js, and copies riddle/story audio.
import json, os, base64, shutil, glob
R='/home/claude/haathi-sound-forest'
SEC={'games':('P_',),'cards':('D_','F_','SEC_','SND_'),'maths':('N_','T_','STY_'),'quiz':('Q_','MC_','MQ_','OQ_','SQ_','BIN_')}
os.makedirs(f'{R}/hi',exist_ok=True)
allt=json.load(open('hi/ALL_b2.json'))
missing=[]
for sec,pre in SEC.items():
    d={}
    for k in sorted(allt):
        if not k.startswith(pre): continue
        f=f'audio/H{k}.mp3'
        if not os.path.exists(f): missing.append(f); continue
        d['H'+k]=base64.b64encode(open(f,'rb').read()).decode()
    extra=''
    if sec=='quiz': extra='window.HAATHI_RIDDLES_HI='+json.dumps(json.load(open('hi/RID.json')),ensure_ascii=False,separators=(',',':'))+';\n'
    js=('/* Haathi Hindi clips, section: %s (voice: Kokoro hf_beta). Being checked by the family. */\n' % sec
        +'window.HAATHI_VOICES=window.HAATHI_VOICES||{A:{}};Object.assign(window.HAATHI_VOICES.A,'+json.dumps(d,separators=(',',':'))+');\n'
        +extra+'window.__hiSec=window.__hiSec||{};window.__hiSec.%s=1;\n' % sec)
    open(f'{R}/hi/clips-hi-{sec}.js','w').write(js)
    print(sec,len(d),round(len(js)/1e6,2),'MB')
os.makedirs(f'{R}/riddles/audio-hi',exist_ok=True)
for f in glob.glob('riddles-hi/*.mp3'): shutil.copy(f,f'{R}/riddles/audio-hi/')
os.makedirs(f'{R}/stories/audio-hi',exist_ok=True)
for f in glob.glob('stories-hi/*.mp3'): shutil.copy(f,f'{R}/stories/audio-hi/')
H={};H.update(json.load(open('hi/stories_A1.json')));H.update(json.load(open('hi/stories_A2.json')))
open(f'{R}/stories/pilot-hi.js','w').write('/* Hindi text for the bedtime stories (batch A: ages 3 to 4). Pages line up one to one with stories/pilot.js. Being checked by the family. */\nwindow.HAATHI_STORIES_HI='+json.dumps(H,ensure_ascii=False,separators=(',',':'))+';\n')
print('riddles',len(glob.glob(f'{R}/riddles/audio-hi/*.mp3')),'stories audio',len(glob.glob(f'{R}/stories/audio-hi/*.mp3')),'missing',len(missing),missing[:5])
