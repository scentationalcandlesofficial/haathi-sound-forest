# English game clips like clips.js: Kokoro af_heart, speed 1.0, silence trimmed, 24 kHz mono 40 kbps.
# Usage: python3 tts_en_clips.py jobs.json outdir part nparts   (jobs: {"D_key": "text"})
import sys,json,os,subprocess,tempfile,warnings
warnings.filterwarnings('ignore')
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
jobs=json.load(open(sys.argv[1])); out=sys.argv[2]; part=int(sys.argv[3]); n=int(sys.argv[4]); os.makedirs(out,exist_ok=True)
k=Kokoro('/tmp/kk/kokoro.onnx','/tmp/kk/voices.bin')
for key,text in sorted(jobs.items())[part::n]:
    f=f'{out}/{key}.mp3'
    if os.path.exists(f): continue
    s,sr=k.create(text,voice='af_heart',speed=1.0,lang='en-us')
    a=np.abs(s);th=0.02*a.max();idx=np.where(a>th)[0];s=s[max(0,idx[0]-int(.03*sr)):idx[-1]+int(.06*sr)]
    pad=np.zeros(int(sr*.04),dtype=s.dtype);tmp=tempfile.mktemp(suffix='.wav');sf.write(tmp,np.concatenate([pad,s,pad]),sr)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',tmp,'-ar','24000','-ac','1','-b:a','40k',f],check=True);os.remove(tmp);print('ok',key,flush=True)
