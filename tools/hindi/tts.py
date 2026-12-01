# Hindi TTS with Kokoro voice hf_beta (voice B, chosen 1 Dec 2026). Usage: python3 tts.py jobs.json part nparts
# jobs.json: {"out/path.mp3": "हिंदी पाठ", ...}. Skips files that exist. Writes 48 kbps mono mp3.
import sys, json, os, subprocess, tempfile, warnings
warnings.filterwarnings('ignore')
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
jobs = json.load(open(sys.argv[1])); part = int(sys.argv[2]); n = int(sys.argv[3])
k = Kokoro('/tmp/kk/kokoro.onnx', '/tmp/kk/voices.bin')
SPEED = float(os.environ.get('SPEED', '0.9'))
items = sorted(jobs.items())[part::n]
for out, text in items:
    if os.path.exists(out): continue
    os.makedirs(os.path.dirname(out) or '.', exist_ok=True)
    try:
        ph = k.tokenizer.phonemize(text.replace('"', '').replace('“','').replace('”',''), 'hi')
        s, sr = k.create(ph, voice='hf_beta', speed=SPEED, is_phonemes=True)
        pad = np.zeros(int(sr * 0.12), dtype=s.dtype)
        tmp = tempfile.mktemp(suffix='.wav'); sf.write(tmp, np.concatenate([pad, s, pad]), sr)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-ac', '1', '-b:a', '48k', out], check=True); os.remove(tmp)
        print('ok', out, flush=True)
    except Exception as e:
        print('FAIL', out, e, flush=True)
