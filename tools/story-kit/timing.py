"""Sentence timings for the story reader, taken from the pauses in the narration.
Writes stories/timing.js: {lang:{clip:[[words so far, seconds],...]}} at each sentence end. Run from the repo root."""
import json, os, re, subprocess
from concurrent.futures import ThreadPoolExecutor
def load(path, var):
    s = open(path, encoding='utf-8').read(); s = s[s.index(var + '=') + len(var) + 1:]
    return json.JSONDecoder().raw_decode(s)[0]
en = load('stories/pilot.js', 'window.HAATHI_STORIES_PILOT'); hi = load('stories/pilot-hi.js', 'window.HAATHI_STORIES_HI')
jobs = []
for s in en:
    for i, p in enumerate(s['pages']):
        if p.get('ask') or p.get('ctx') or not p.get('t'): continue
        jobs.append(('en', f"{s['id']}_{i}", p['t']))
        h = hi.get(s['id'])
        if h:
            q = h['pages'][i]; t = q['t'] if isinstance(q, dict) else q
            if isinstance(t, str): jobs.append(('hi', f"{s['id']}_{i}", t))
def split(t):
    w = re.sub(r'[{}]', '', t).split(); ends = [k + 1 for k, x in enumerate(w) if re.search(r"[.!?।]['\"’”]*$", x)]
    if not ends or ends[-1] != len(w): ends.append(len(w))
    return w, ends
def run(j):
    lang, key, t = j; f = ('stories/audio-hi/' if lang == 'hi' else 'stories/audio/') + key + '.mp3'
    w, ends = split(t)
    if not os.path.exists(f) or len(ends) < 2: return None
    o = subprocess.run(['ffmpeg', '-hide_banner', '-nostdin', '-i', f, '-af', 'silencedetect=n=-38dB:d=0.1', '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = re.search(r'Duration: 0*(\d+):0*(\d+):([\d.]+)', o); D = int(m[1]) * 3600 + int(m[2]) * 60 + float(m[3])
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', o)]; en_ = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', o)]
    sil = [(a, b) for a, b in zip(st, en_) if a > .35 and b < D - .25]
    n = len(ends) - 1
    if len(sil) < n: return (lang, key, None)
    L = [0]
    for x in w: L.append(L[-1] + len(x) + 1)
    exp = [.3 + (D - .75) * L[e] / L[-1] for e in ends[:-1]]
    INF = 1e9; c = [[INF] * (len(sil) + 1) for _ in range(n + 1)]; back = {}; c[0] = [0] * (len(sil) + 1)
    for i in range(1, n + 1):
        for k in range(1, len(sil) + 1):
            a, b = sil[k - 1]; take = c[i - 1][k - 1] + abs((a + b) / 2 - exp[i - 1]) / D * 6 - (b - a) * 4
            if take < c[i][k - 1]: c[i][k] = take; back[i, k] = True
            else: c[i][k] = c[i][k - 1]; back[i, k] = False
    i, k, cut = n, len(sil), []
    while i:
        if back[i, k]: cut.append(sil[k - 1][1] - .08); i -= 1
        k -= 1
    cut.reverse()
    if any(abs(x - e) > .25 * D for x, e in zip(cut, exp)): return (lang, key, None)
    # speaking speed must be believable in every sentence, or the page is shown whole
    b, pc, avg = 0.25, 0, L[-1] / (D - .7)
    for e, x in list(zip(ends, cut)) + [(ends[-1], D - .4)]:
        sp = (L[e] - pc) / max(.05, x - b)
        if not .4 * avg < sp < 1.9 * avg: return (lang, key, None)
        b, pc = x, L[e]
    return (lang, key, [[e, round(x, 2)] for e, x in zip(ends, cut)])
out = {'en': {}, 'hi': {}}; bad = 0
with ThreadPoolExecutor(2) as ex:
    for r in ex.map(run, jobs):
        if r and r[2]: out[r[0]][r[1]] = r[2]
        elif r: bad += 1
open('stories/timing.js', 'w').write('/* sentence timings for the story reader: tools/story-kit/timing.py */\nwindow.HAATHI_STORY_TIMING=' + json.dumps(out, separators=(',', ':')) + ';\n')
print(len(jobs), 'clips;', len(out['en']), 'English and', len(out['hi']), 'Hindi timed;', bad, 'left as whole pages'); print(out['en'].get('crow2_0'), out['en'].get('crow2_7'), out['hi'].get('crow2_0'))
