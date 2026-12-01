# Haathi god drawings: a small SVG kit so every figure shares one style (flat, soft gradient, darker outline, big friendly head).
# Canvas 200 x 260, feet on y~252. Run: python3 kit.py -> out/<id>.svg
import os, math
OUT='out'
def shade(hex_, f):
    h=hex_.lstrip('#');r,g,b=[int(h[i:i+2],16) for i in (0,2,4)]
    if f<1: r,g,b=[int(c*f) for c in (r,g,b)]
    else: r,g,b=[int(c+(255-c)*(f-1)) for c in (r,g,b)]
    return '#%02x%02x%02x'%(max(0,min(255,r)),max(0,min(255,g)),max(0,min(255,b)))
GOLD='#f2b731'; GOLD_D='#c4860f'; RED='#d6452f'
SKIN={'blue':'#5d8fd8','fair':'#f3c7a1','warm':'#e8a878','ganesha':'#f6b993','shiva':'#8db6cf','orange':'#e9824a','dark':'#a8714f','green':'#7fbf7a','vayu':'#bfe3f5','sea':'#4fa7c7','purple':'#9b7fc4'}
def grad(id_,c):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{shade(c,1.18)}"/><stop offset="1" stop-color="{shade(c,.92)}"/></linearGradient>'
class Fig:
    def __init__(s,skin):
        s.skin=SKIN.get(skin,skin); s.ol=shade(s.skin,.72); s.back=[]; s.body=[]; s.front=[]; s.defs={grad('sk',s.skin),grad('gd',GOLD)}
    def g(s,id_,c): s.defs.add(grad(id_,c)); return f'url(#{id_})'
    def limb(s,d,w=14,layer='body',col=None):
        col=col or s.skin; ol=shade(col,.72)
        L=getattr(s,layer); L.append(f'<path d="{d}" fill="none" stroke="{ol}" stroke-width="{w+3.5}" stroke-linecap="round" stroke-linejoin="round"/>'); L.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
    def hand(s,x,y,r=8,layer='body'):
        getattr(s,layer).append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{s.skin}" stroke="{s.ol}" stroke-width="2"/>')
    def bless(s,x,y,layer='body'):  # open palm facing out
        getattr(s,layer).append(f'<g transform="translate({x} {y})"><ellipse cx="-10" cy="2" rx="4" ry="7" fill="{s.skin}" stroke="{s.ol}" stroke-width="2" transform="rotate(-30 -10 2)"/><rect x="-9" y="-14" width="18" height="22" rx="8" fill="{s.skin}" stroke="{s.ol}" stroke-width="2"/><path d="M-4 -12v8M1 -13v9M6 -12v8" stroke="{s.ol}" stroke-width="1.2" opacity=".6"/><circle cx="0" cy="0" r="2.6" fill="{RED}"/></g>')
    def svg(s,extra_back='',extra_front=''):
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 260"><defs>{"".join(sorted(s.defs))}</defs>{extra_back}{"".join(s.back)}{"".join(s.body)}{"".join(s.front)}{extra_front}</svg>'
# ---- parts ----
def legs(f,col=None,anklet=True):
    col=col or f.skin
    f.limb('M88 214 L86 246',13,'back',col); f.limb('M112 214 L114 246',13,'back',col)
    f.back.append(f'<ellipse cx="82" cy="250" rx="11" ry="5" fill="{col}" stroke="{shade(col,.72)}" stroke-width="2"/><ellipse cx="118" cy="250" rx="11" ry="5" fill="{col}" stroke="{shade(col,.72)}" stroke-width="2"/>')
    if anklet: f.back.append(f'<path d="M78 240h16M106 240h16" stroke="{f.g("gd",GOLD)}" stroke-width="4" stroke-linecap="round"/>')
def dhoti(f,col,border=RED,long=False):
    y2=244 if long else 222
    f.body.append(f'<path d="M66 150 H134 L142 {y2} Q100 {y2+10} 58 {y2} Z" fill="{f.g("dh"+col[1:],col)}" stroke="{shade(col,.75)}" stroke-width="2"/>')
    f.body.append(f'<path d="M100 152 V{y2+4}" stroke="{shade(col,.82)}" stroke-width="2"/><path d="M60 {y2-6} Q100 {y2+4} 140 {y2-6}" fill="none" stroke="{border}" stroke-width="5"/>')
    f.body.append(f'<rect x="64" y="146" width="72" height="9" rx="4" fill="{border}" stroke="{shade(border,.75)}" stroke-width="1.5"/>')
def saree(f,col,border=GOLD):
    f.body.append(f'<path d="M68 112 Q100 104 132 112 L146 246 Q100 256 54 246 Z" fill="{f.g("sa"+col[1:],col)}" stroke="{shade(col,.72)}" stroke-width="2"/>')
    f.body.append(f'<path d="M56 238 Q100 250 144 238" fill="none" stroke="{border}" stroke-width="6"/>')
    f.body.append(f'<path d="M70 114 Q104 150 130 112 L136 132 Q100 170 66 128 Z" fill="{shade(col,1.12)}" stroke="{shade(col,.72)}" stroke-width="1.5"/>')
    f.body.append(f'<path d="M126 110 Q150 170 140 240" fill="none" stroke="{border}" stroke-width="5" opacity=".9"/>')
def torso(f,sash=None,top=None):
    if top: f.body.append(f'<path d="M70 102 Q100 92 130 102 L134 152 H66 Z" fill="{top}" stroke="{shade(top,.72)}" stroke-width="2"/>')
    else: f.body.append(f'<path d="M70 102 Q100 92 130 102 L134 152 H66 Z" fill="url(#sk)" stroke="{f.ol}" stroke-width="2"/>')
    if sash: f.body.append(f'<path d="M72 104 Q104 132 132 152" fill="none" stroke="{sash}" stroke-width="10" stroke-linecap="round"/><path d="M72 104 Q104 132 132 152" fill="none" stroke="{shade(sash,1.25)}" stroke-width="3" stroke-linecap="round" opacity=".6"/>')
def necklace(f,big=False):
    f.body.append(f'<path d="M80 104 Q100 {126 if big else 118} 120 104" fill="none" stroke="{f.g("gd",GOLD)}" stroke-width="5"/><circle cx="100" cy="{124 if big else 116}" r="4.5" fill="{RED}" stroke="{GOLD}" stroke-width="2"/>')
def head(f,cy=62,r=33,ears=True):
    if ears: f.body.append(f'<circle cx="{100-r+2}" cy="{cy+4}" r="7" fill="{f.skin}" stroke="{f.ol}" stroke-width="2"/><circle cx="{100+r-2}" cy="{cy+4}" r="7" fill="{f.skin}" stroke="{f.ol}" stroke-width="2"/>')
    f.body.append(f'<circle cx="100" cy="{cy}" r="{r}" fill="url(#sk)" stroke="{f.ol}" stroke-width="2"/>')
def face(f,cy=62,mood='smile',tilak='U',lash=False,beard=None,moust=False,third=False,brows=None):
    ey=cy+6
    for x in (88,112):
        f.body.append(f'<ellipse cx="{x}" cy="{ey}" rx="3.8" ry="4.6" fill="#1b1424"/><circle cx="{x+1.3}" cy="{ey-1.5}" r="1.3" fill="#fff"/>')
        if lash: f.body.append(f'<path d="M{x-4.5} {ey-3} q4.5 -4 9 0" fill="none" stroke="#1b1424" stroke-width="1.8" stroke-linecap="round"/>')
    if brows: f.body.append(f'<path d="M81 {ey-8} q7 -4 13 0M106 {ey-8} q7 -4 13 0" stroke="{brows}" stroke-width="2.2" fill="none" stroke-linecap="round"/>')
    f.body.append(f'<circle cx="82" cy="{cy+16}" r="4.2" fill="#ff8fa3" opacity=".35"/><circle cx="118" cy="{cy+16}" r="4.2" fill="#ff8fa3" opacity=".35"/>')
    if moust: f.body.append(f'<path d="M88 {cy+18} q12 -6 24 0 q-6 4 -12 1 q-6 3 -12 -1z" fill="#2a1d17"/>')
    if beard: f.body.append(f'<path d="M72 {cy+10} Q74 {cy+52} 100 {cy+58} Q126 {cy+52} 128 {cy+10} Q122 {cy+30} 100 {cy+32} Q78 {cy+30} 72 {cy+10}Z" fill="{beard}" stroke="{shade(beard,.8)}" stroke-width="1.5"/>')
    if mood=='smile': f.body.append(f'<path d="M92 {cy+20} q8 7 16 0" fill="none" stroke="{shade(f.skin,.45)}" stroke-width="2.4" stroke-linecap="round"/>')
    elif mood=='calm': f.body.append(f'<path d="M94 {cy+21} q6 4 12 0" fill="none" stroke="{shade(f.skin,.45)}" stroke-width="2.2" stroke-linecap="round"/>')
    elif mood=='stern': f.body.append(f'<path d="M93 {cy+23} h14" stroke="{shade(f.skin,.4)}" stroke-width="2.4" stroke-linecap="round"/>')
    if tilak=='U': f.body.append(f'<path d="M97 {cy-14} q3 9 6 0" fill="none" stroke="#fff4dc" stroke-width="2.4" stroke-linecap="round"/><circle cx="100" cy="{cy-7}" r="1.8" fill="{RED}"/>')
    elif tilak=='dot': f.body.append(f'<circle cx="100" cy="{cy-8}" r="2.8" fill="{RED}"/>')
    elif tilak=='lines': f.body.append(f'<path d="M88 {cy-12}h24M89 {cy-8}h22M90 {cy-4}h20" stroke="#f5f2ea" stroke-width="2.2" stroke-linecap="round"/>')
    if third: f.body.append(f'<ellipse cx="100" cy="{cy-17}" rx="2.2" ry="3.6" fill="{RED}"/>')
def hair(f,kind,cy=62,col='#1d1b2b'):
    if kind=='long':  # behind shoulders
        f.back.append(f'<path d="M66 60 Q64 150 74 176 Q100 186 126 176 Q136 150 134 60 Z" fill="{col}"/>')
        f.body.append(f'<path d="M67 {cy} Q68 {cy-36} 100 {cy-36} Q132 {cy-36} 133 {cy} Q122 {cy-20} 100 {cy-22} Q78 {cy-20} 67 {cy}Z" fill="{col}"/>')
    elif kind=='curly':
        f.body.append(f'<path d="M67 {cy+2} Q66 {cy-36} 100 {cy-36} Q134 {cy-36} 133 {cy+2} Q126 {cy-14} 116 {cy-18} Q108 {cy-10} 100 {cy-14} Q90 {cy-10} 84 {cy-18} Q74 {cy-14} 67 {cy+2}Z" fill="{col}"/>')
        for x,y in ((68,cy+8),(132,cy+8),(70,cy+20),(130,cy+20)): f.body.append(f'<circle cx="{x}" cy="{y}" r="6" fill="{col}"/>')
    elif kind=='short':
        f.body.append(f'<path d="M67 {cy} Q68 {cy-36} 100 {cy-36} Q132 {cy-36} 133 {cy} Q124 {cy-18} 100 {cy-20} Q76 {cy-18} 67 {cy}Z" fill="{col}"/>')
    elif kind=='jata':  # Shiva: matted hair bun on top, locks at shoulders
        f.back.append(f'<path d="M66 64 Q58 120 70 132 Q72 100 74 80Z M134 64 Q142 120 130 132 Q128 100 126 80Z" fill="{col}"/>')
        f.body.append(f'<path d="M67 {cy} Q68 {cy-34} 100 {cy-34} Q132 {cy-34} 133 {cy} Q124 {cy-18} 100 {cy-20} Q76 {cy-18} 67 {cy}Z" fill="{col}"/>')
        f.body.append(f'<path d="M82 {cy-30} Q78 {cy-64} 100 {cy-70} Q122 {cy-64} 118 {cy-30} Z" fill="{col}"/><path d="M86 {cy-36} q14 -10 28 0M88 {cy-48} q12 -8 24 0" stroke="{shade(col,1.6)}" stroke-width="1.5" fill="none"/>')
    elif kind=='whitebun':
        f.body.append(f'<path d="M67 {cy} Q68 {cy-34} 100 {cy-34} Q132 {cy-34} 133 {cy} Q124 {cy-18} 100 {cy-20} Q76 {cy-18} 67 {cy}Z" fill="{col}"/><ellipse cx="100" cy="{cy-40}" rx="14" ry="11" fill="{col}" stroke="{shade(col,.8)}" stroke-width="1.5"/>')
def mukut(f,cy=62,tall=1.0,jewel=RED):
    t=int(34*tall);y0=cy-24
    f.front.append(f'<path d="M72 {y0} L76 {y0-t+8} L86 {y0-t*0.55} L100 {y0-t} L114 {y0-t*0.55} L124 {y0-t+8} L128 {y0} Z" fill="url(#gd)" stroke="{GOLD_D}" stroke-width="2"/>')
    f.front.append(f'<rect x="70" y="{y0-4}" width="60" height="10" rx="4" fill="url(#gd)" stroke="{GOLD_D}" stroke-width="2"/>')
    f.front.append(f'<circle cx="100" cy="{y0-t*0.5}" r="5" fill="{jewel}" stroke="#fff3c4" stroke-width="1.5"/><circle cx="86" cy="{y0+1}" r="2.6" fill="#2e9e6a"/><circle cx="114" cy="{y0+1}" r="2.6" fill="#2e9e6a"/><circle cx="100" cy="{y0+1}" r="2.6" fill="{RED}"/>')
def tiara(f,cy=62):
    y=cy-26
    f.front.append(f'<path d="M76 {y+6} Q100 {y-6} 124 {y+6}" fill="none" stroke="url(#gd)" stroke-width="5"/><path d="M92 {y+2} L100 {y-12} L108 {y+2}Z" fill="url(#gd)" stroke="{GOLD_D}" stroke-width="1.5"/><circle cx="100" cy="{y-2}" r="3" fill="{RED}"/>')
    f.front.append(f'<path d="M100 {y+6} v10" stroke="{GOLD}" stroke-width="2"/><circle cx="100" cy="{y+18}" r="2.4" fill="{RED}"/>')
def feather(f,cy=62):
    f.front.append(f'<path d="M72 {cy-22} Q100 {cy-34} 128 {cy-22}" fill="none" stroke="url(#gd)" stroke-width="6"/>')
    f.front.append(f'<g transform="rotate(16 116 {cy-40})"><path d="M116 {cy-20} Q102 {cy-44} 116 {cy-70} Q130 {cy-44} 116 {cy-20}Z" fill="#2e9e6a" stroke="#1d6b47" stroke-width="1.2"/><ellipse cx="116" cy="{cy-56}" rx="7.5" ry="9" fill="#1f6fb8"/><ellipse cx="116" cy="{cy-55}" rx="4.4" ry="5.4" fill="#0d3d75"/><circle cx="116" cy="{cy-54}" r="2.2" fill="#e0b52a"/></g>')
def earrings(f,cy=62,r=33):
    f.front.append(f'<circle cx="{100-r+1}" cy="{cy+14}" r="3.6" fill="url(#gd)" stroke="{GOLD_D}" stroke-width="1"/><circle cx="{100+r-1}" cy="{cy+14}" r="3.6" fill="url(#gd)" stroke="{GOLD_D}" stroke-width="1"/>')
def armlets(f,pts):
    for x,y in pts: f.front.append(f'<circle cx="{x}" cy="{y}" r="4" fill="url(#gd)" stroke="{GOLD_D}" stroke-width="1"/>')
# ---- props ----
def bow(f,x=150,y=150,h=150,layer='back'):
    getattr(f,layer).append(f'<path d="M{x} {y-h/2} Q{x+34} {y} {x} {y+h/2}" fill="none" stroke="#8a5a2b" stroke-width="6" stroke-linecap="round"/><path d="M{x} {y-h/2} L{x} {y+h/2}" stroke="#e8dcc0" stroke-width="1.6"/><path d="M{x+14} {y-6}h10v12h-10z" fill="{GOLD}"/>')
def quiver(f):
    f.back.append(f'<g transform="rotate(-22 70 120)"><rect x="56" y="70" width="18" height="70" rx="6" fill="#a0602b" stroke="#6e3f17" stroke-width="2"/><path d="M60 70l-2 -16M65 70v-18M70 70l2 -16" stroke="#6e3f17" stroke-width="2"/><path d="M54 52l4 6 4 -6M61 50l4 6 4 -6M68 52l4 6 4 -6" fill="#d6452f"/></g>')
def flute(f,x1,y1,x2,y2,layer='front'):
    getattr(f,layer).append(f'<path d="M{x1} {y1} L{x2} {y2}" stroke="#6e3f17" stroke-width="8.5" stroke-linecap="round"/><path d="M{x1} {y1} L{x2} {y2}" stroke="#b57a3c" stroke-width="6" stroke-linecap="round"/>')
    for t in (.55,.65,.75,.85): getattr(f,layer).append(f'<circle cx="{x1+(x2-x1)*t}" cy="{y1+(y2-y1)*t}" r="1.3" fill="#4a2a10"/>')
def gada(f,x,y,layer='front'):  # mace held upright, head at top
    getattr(f,layer).append(f'<path d="M{x} {y} L{x} {y-74}" stroke="#a87412" stroke-width="7" stroke-linecap="round"/><circle cx="{x}" cy="{y-88}" r="20" fill="url(#gd)" stroke="{GOLD_D}" stroke-width="2"/><path d="M{x-20} {y-88}h40M{x} {y-108}v40" stroke="{GOLD_D}" stroke-width="2" opacity=".6"/><circle cx="{x}" cy="{y-110}" r="4" fill="url(#gd)" stroke="{GOLD_D}" stroke-width="1.5"/>')
def trishul(f,x,y,layer='back'):
    getattr(f,layer).append(f'<path d="M{x} {y} L{x} {y-200}" stroke="#7c6a55" stroke-width="5" stroke-linecap="round"/><path d="M{x-20} {y-196} Q{x-18} {y-176} {x} {y-172} Q{x+18} {y-176} {x+20} {y-196} M{x} {y-172} L{x} {y-222}" fill="none" stroke="#9aa3ad" stroke-width="6" stroke-linecap="round"/><path d="M{x-24} {y-200}l4 -12 4 12z M{x+16} {y-200}l4 -12 4 12z M{x-4} {y-220}l4 -14 4 14z" fill="#9aa3ad"/>')
    getattr(f,layer).append(f'<g transform="translate({x} {y-150})"><path d="M-10 -10 L10 10 M10 -10 L-10 10" stroke="#a0602b" stroke-width="0"/><path d="M-10 -9 Q0 0 -10 9 L10 9 Q0 0 10 -9Z" fill="#c98a4a" stroke="#7a4a22" stroke-width="1.5"/></g>')
def conch(f,x,y,layer='front'):
    getattr(f,layer).append(f'<g transform="translate({x} {y})"><path d="M-10 6 Q-14 -10 0 -14 Q14 -10 12 4 Q4 14 -10 6Z" fill="#fffaf0" stroke="#c9b89a" stroke-width="1.8"/><path d="M-4 -6 q6 -2 8 4" fill="none" stroke="#c9b89a" stroke-width="1.5"/></g>')
def chakra(f,x,y,layer='front'):
    s=''.join(f'<path d="M0 0 L{12*math.cos(a):.1f} {12*math.sin(a):.1f}" stroke="{GOLD_D}" stroke-width="1.5"/>' for a in [i*math.pi/4 for i in range(8)])
    getattr(f,layer).append(f'<g transform="translate({x} {y})"><circle r="13" fill="url(#gd)" stroke="{GOLD_D}" stroke-width="2"/>{s}<circle r="4" fill="{RED}"/></g>')
def lotus(f,x,y,s=1,layer='front'):
    getattr(f,layer).append(f'<g transform="translate({x} {y}) scale({s})"><path d="M0 4 Q-8 -8 0 -18 Q8 -8 0 4Z M0 4 Q-16 0 -16 -10 Q-6 -8 0 4Z M0 4 Q16 0 16 -10 Q6 -8 0 4Z" fill="#f6a3bb" stroke="#d66d8e" stroke-width="1.5"/></g>')
def vajra(f,x,y,layer='front'):
    getattr(f,layer).append(f'<g transform="translate({x} {y}) rotate(-20)"><rect x="-3" y="-8" width="6" height="16" fill="url(#gd)" stroke="{GOLD_D}" stroke-width="1.2"/><path d="M0 -8 Q-10 -18 -6 -28 Q0 -22 0 -32 Q0 -22 6 -28 Q10 -18 0 -8Z M0 8 Q-10 18 -6 28 Q0 22 0 32 Q0 22 6 28 Q10 18 0 8Z" fill="url(#gd)" stroke="{GOLD_D}" stroke-width="1.5"/></g>')
def snake_neck(f):
    f.front.append('<path d="M76 104 Q100 124 124 104" fill="none" stroke="#2f7d4f" stroke-width="7" stroke-linecap="round"/><path d="M124 104 q8 -8 6 -18" fill="none" stroke="#2f7d4f" stroke-width="6" stroke-linecap="round"/><ellipse cx="131" cy="84" rx="6" ry="5" fill="#2f7d4f"/><circle cx="133" cy="83" r="1.2" fill="#fff"/>')
def moon_hair(f,cy=62):
    f.front.append(f'<path d="M104 {cy-58} a10 10 0 1 0 12 12 a8 8 0 1 1 -12 -12z" fill="#fff6c8" stroke="#d9c46a" stroke-width="1"/>')
    f.front.append(f'<path d="M96 {cy-70} q-6 -10 2 -16" fill="none" stroke="#7cc4e8" stroke-width="3" stroke-linecap="round"/>')
def tiger_skin(f):
    f.body.append(f'<path d="M64 150 H136 L144 220 Q100 232 56 220 Z" fill="#f0a23b" stroke="#c07a1e" stroke-width="2"/>')
    for x in (72,90,108,126): f.body.append(f'<path d="M{x} 160 q4 12 -2 24M{x+6} 196 q4 10 -2 18" stroke="#3a2a1a" stroke-width="3" fill="none" stroke-linecap="round"/>')
    f.body.append(f'<rect x="62" y="146" width="76" height="9" rx="4" fill="#7c5a3a"/>')
def write(id_,svgtxt):
    os.makedirs(OUT,exist_ok=True); open(f'{OUT}/{id_}.svg','w').write(svgtxt)
