"""Word Train clips: words and lines in the app's own voice (Kokoro af_heart). Builds train/train.js.
python3 tools/train/make.py   (needs /tmp/kk/kokoro.onnx and voices.bin)"""
import json, re, os, base64, subprocess, tempfile, warnings; warnings.filterwarnings('ignore')
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
root=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../..'); D=json.load(open(root+'/tools/train/words.json'))
have=set(re.findall(r'"([A-Za-z0-9_]+)":\s*"[A-Za-z0-9+/=]{200,}',open(root+'/clips.js').read()))
words={w.split()[0] for l in D['levels'][1:] for s in l['stations'] for w in s}|{w.split()[0] for v in D['first'].values() for w in v}|set(D['links'])
jobs={'W_'+w:('yo-yo' if w=='yoyo' else w)+'.' for w in sorted(words) if 'W_'+w not in have}
jobs.update({'P_tr_hello':"All aboard Haathi's Word Train!",'P_tr_tap':'Tap the coaches, one by one. Then put the sounds together!','P_tr_pick':'What word did you make? Tap the picture.','P_tr_find':'Now find the word','P_tr_build':'Build the word','P_tr_swap':'Now change one coach, to make','P_tr_which':'Which coach says this sound?','P_tr_starts':'Tap the coach. Then find the picture that starts with that sound.','P_tr_lock':"Let's finish this train first!",'P_tr_new':'Hooray! A longer train is ready!'})
# stand-in sounds only, until real recordings arrive
ph={'S_v':'vːːə','S_w':'wːə','S_x':'ks','S_y':'jːə','S_z':'zːːz','S_j':'ʤə','S_q':'kwə','S_sh':'ʃːːʃ','S_ch':'ʧə','S_th':'θːːθ','S_ng':'ɪŋːː'}
k=Kokoro('/tmp/kk/kokoro.onnx','/tmp/kk/voices.bin'); out={}
def enc(s,sr):
    a=np.abs(s); i=np.where(a>.02*a.max())[0]; s=s[max(0,i[0]-int(.03*sr)):i[-1]+int(.06*sr)]; s=s/max(1e-6,np.abs(s).max())*.85; pad=np.zeros(int(sr*.04),dtype=s.dtype)
    t=tempfile.mktemp(suffix='.wav'); sf.write(t,np.concatenate([pad,s,pad]),sr); o=t[:-3]+'mp3'; subprocess.run(['ffmpeg','-y','-loglevel','error','-i',t,'-ar','24000','-ac','1','-b:a','40k',o],check=True); b=open(o,'rb').read(); os.remove(t); os.remove(o); return base64.b64encode(b).decode(),len(s)/sr
for key,text in jobs.items():
    p=k.tokenizer.phonemize(text,'en-us'); s,sr=k.create(p,voice='af_heart',speed=.92 if key[0]=='W' else 1.0,is_phonemes=True); out[key],d=enc(s,sr)
    if key[0]=='W': print(key[2:],p.strip(),round(d,2),end=' | ')
print()
for key,p in ph.items():
    if key in have: continue
    s,sr=k.create(p,voice='af_heart',speed=1.0,is_phonemes=True); out[key],d=enc(s,sr); print(key,round(d,2),end=' | ')
open(root+'/train/train.js','w').write("/* Haathi's Word Train: words and clips. Built by tools/train/make.py */\nwindow.HAATHI_TRAIN="+json.dumps(D,ensure_ascii=False,separators=(',',':'))+';\nwindow.HAATHI_TRAIN.v='+json.dumps(out,separators=(',',':'))+';\n')
print('\n',len(out),'clips',os.path.getsize(root+'/train/train.js')//1024,'KB'); print('already in the app:',sorted(w for w in words if 'W_'+w in have))
