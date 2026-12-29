"""Split one recording of the 29 letter sounds (in ORDER, with pauses) into clips and put them in train/train.js.
python3 tools/train/add_sounds.py recording.mp3 [E] [11,19]
E_ = the ElevenLabs set, S_ = replaces the first voice. The numbers are repeats to leave out (counted from 0)."""
import sys,re,subprocess,base64,os,tempfile,numpy as np,soundfile as sf
ORDER='s a t i p n c e h r m d g o u l f b j v w x y z q sh ch th ng'.split()
SOFT={'s','f','sh','th','x','h','t','p','c','ch'}  # hissing and whispered sounds play softer
def split(path,need=len(ORDER),sr=24000):
    w=tempfile.mktemp(suffix='.wav'); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',path,'-ar',str(sr),'-ac','1',w],check=True); x,_=sf.read(w); os.remove(w)
    f=sr//100; e=np.array([np.sqrt((x[i:i+f]**2).mean()) for i in range(0,len(x)-f,f)]); floor=np.percentile(e,10); th=max(floor*3,e.max()*.012); on=e>th
    for gap in range(60,14,-3):  # longest pause (in 10 ms) that gives exactly 29 sounds
        seg=[];last=None
        for i in np.where(on)[0]:
            if last is None or i-last>gap: seg.append([i,i])
            seg[-1][1]=last=i
        seg=[s for s in seg if s[1]-s[0]>=2]
        if len(seg)==need: return x,sr,f,seg
    return x,sr,f,seg
if __name__=='__main__':
    drop=[int(k) for k in sys.argv[3].split(',')] if len(sys.argv)>3 else []; x,sr,f,seg=split(sys.argv[1],len(ORDER)+len(drop)); seg=[s for k,s in enumerate(seg) if k not in drop]; pre=(sys.argv[2] if len(sys.argv)>2 else 'E')+'_'
    if len(seg)!=len(ORDER): sys.exit(f'found {len(seg)} sounds, need {len(ORDER)}: '+str([(round(a/100,2),round(b/100,2)) for a,b in seg]))
    js=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../train/train.js'); t=open(js,encoding='utf-8').read(); t=re.sub(r'\nObject\.assign\(window\.HAATHI_TRAIN\.v,\{"'+pre+r'.*?\}\);','',t); out=[]
    for l,(a,b) in zip(ORDER,seg):
        s=x[max(0,(a-3)*f):(b+6)*f]; e=np.array([np.sqrt((s[i:i+f]**2).mean()) for i in range(0,len(s)-f,f)]); s=s*min((.11 if l in SOFT else .15)/e[e>e.max()*.3].mean(),.9/np.abs(s).max()); n=int(.012*sr); s[:n]*=np.linspace(0,1,n); s[-2*n:]*=np.linspace(1,0,2*n)
        w=tempfile.mktemp(suffix='.wav'); sf.write(w,s,sr); subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-b:a','40k',w+'.mp3'],check=True); out.append(f'"{pre}{l}":"{base64.b64encode(open(w+".mp3","rb").read()).decode()}"'); os.remove(w); os.remove(w+'.mp3'); print(l,round(len(s)/sr,2),end=' | ')
    open(js,'w',encoding='utf-8').write(t.rstrip('\n')+'\nObject.assign(window.HAATHI_TRAIN.v,{'+','.join(out)+'});\n')
