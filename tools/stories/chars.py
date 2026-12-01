from kit import *
def standard(f,dh,sash=None,border=RED,crown=None,hairk='short',face_kw={},earr=True,neck=True,leg=True):
    if leg: legs(f)
    dhoti(f,dh,border); torso(f,sash); 
    if neck: necklace(f)
    hair(f,hairk); head(f); face(f,**face_kw)
    if hairk in('short','curly','jata','whitebun'): hair(f,hairk) if False else None
    if crown=='mukut': mukut(f)
    elif crown=='tall': mukut(f,tall=1.45)
    elif crown=='small': mukut(f,tall=.7,jewel='#2e9e6a')
    elif crown=='tiara': tiara(f)
    elif crown=='feather': feather(f)
    if earr: earrings(f)
def hair_front(f,kind,col='#1d1b2b'):  # hair must sit above the head circle
    hair(f,kind,col=col)
C={}
# ---------- Rama: dark blue skin, crown, bow, yellow dhoti, blessing hand ----------
def rama():
    f=Fig('#4f7fc4'); bow(f,146,150,170); quiver(f); legs(f); dhoti(f,'#f7c948'); torso(f,sash='#e8572f'); necklace(f)
    f.limb('M72 108 Q58 96 56 80'); f.bless(56,72)
    f.limb('M128 108 Q144 124 148 146'); f.hand(148,148)
    head(f); hair(f,'short'); face(f,mood='smile',tilak='U'); mukut(f); earrings(f); armlets(f,[(64,98),(138,124)])
    return f.svg()
C['rama']=rama
def laksh():
    f=Fig('fair'); bow(f,148,156,150); legs(f); dhoti(f,'#f08a3c',border='#b8341f'); torso(f,sash='#2e9e6a'); necklace(f)
    f.limb('M72 108 Q62 130 66 150'); f.hand(66,152)
    f.limb('M128 108 Q144 128 150 150'); f.hand(150,152)
    head(f); hair(f,'short'); face(f,mood='smile',tilak='U'); mukut(f,tall=.75,jewel='#2e9e6a'); earrings(f)
    return f.svg()
C['lakshmana']=laksh
def sita():
    f=Fig('fair'); hair(f,'long'); saree(f,'#d23c3c',border=GOLD); necklace(f,big=True)
    f.limb('M74 112 Q78 136 98 132',12); f.limb('M126 112 Q122 136 102 132',12)
    f.front.append('<path d="M94 132 L100 116 L106 132 Z" fill="#f3c7a1" stroke="#b08460" stroke-width="2"/>')
    head(f); hair(f,'long'); face(f,mood='smile',tilak='dot',lash=True); tiara(f); earrings(f)
    f.front.append('<circle cx="70" cy="58" r="5" fill="#fff" stroke="#e5e5e5"/><circle cx="66" cy="64" r="4" fill="#fff" stroke="#e5e5e5"/>')
    return f.svg()
C['sita']=sita
def krishna_big():
    f=Fig('blue'); legs(f); dhoti(f,'#f7c948'); torso(f,sash='#e8572f')
    f.body.append('<path d="M74 104 Q100 168 126 104" fill="none" stroke="#f08a4b" stroke-width="7" stroke-dasharray="1 8" stroke-linecap="round"/>'); necklace(f)
    head(f); hair(f,'curly'); face(f,mood='smile',tilak='U'); mukut(f,tall=.8); 
    f.front.append('<g transform="translate(-2 4)">'); feather(f); f.front.append('</g>')
    flute(f,98,86,170,70)
    f.limb('M72 108 Q86 112 116 84',12,'front'); f.hand(118,82,7,'front')
    f.limb('M128 108 Q148 98 146 78',12,'front'); f.hand(146,76,7,'front')
    earrings(f); armlets(f,[(84,104),(140,98)])
    return f.svg()
C['krishna']=krishna_big
def krishna_child():
    f=Fig('blue'); legs(f); dhoti(f,'#f7c948'); torso(f); necklace(f)
    f.body.append('<g transform="translate(150 168)"><path d="M-18 -16 Q-22 6 -12 14 H12 Q22 6 18 -16 Z" fill="#c8794a" stroke="#8a4f2a" stroke-width="2"/><ellipse cx="0" cy="-16" rx="18" ry="5" fill="#fffdf2" stroke="#8a4f2a" stroke-width="1.5"/><path d="M-12 -18 q12 -12 24 0" fill="#fffdf2"/></g>')
    f.limb('M128 108 Q146 128 140 150'); f.hand(140,152)
    f.limb('M72 108 Q58 92 62 76'); f.hand(62,72)
    f.body.append('<ellipse cx="62" cy="66" rx="8" ry="5" fill="#fffdf2" stroke="#d8cfa8" stroke-width="1.5"/>')
    head(f); hair(f,'curly'); face(f,mood='smile',tilak='U'); feather(f); earrings(f)
    return f.svg()
C['krishna_child']=krishna_child
def shiva():
    f=Fig('shiva'); trishul(f,156,250); legs(f); tiger_skin(f); torso(f)
    f.body.append('<path d="M78 104 Q100 140 122 104" fill="none" stroke="#7a4a22" stroke-width="5" stroke-dasharray="2 5" stroke-linecap="round"/>')
    f.limb('M72 108 Q58 96 56 80'); f.bless(56,72)
    f.limb('M128 108 Q146 120 154 132'); f.hand(155,134)
    head(f); hair(f,'jata',col='#2a2230'); face(f,mood='calm',tilak='lines',third=True); moon_hair(f); snake_neck(f)
    f.front.append('<circle cx="68" cy="76" r="4" fill="#d9d4c8" stroke="#a9a49a"/><circle cx="132" cy="76" r="4" fill="#d9d4c8" stroke="#a9a49a"/>')
    return f.svg()
C['shiva']=shiva
def parvati():
    f=Fig('warm'); hair(f,'long'); saree(f,'#c2185b',border=GOLD); necklace(f,big=True)
    f.limb('M74 112 Q60 100 58 86',12); f.bless(58,78)
    f.limb('M126 112 Q138 128 136 146',12); f.hand(136,148,7); lotus(f,140,138,1.1)
    head(f); hair(f,'long'); face(f,mood='smile',tilak='dot',lash=True); mukut(f,tall=.8); earrings(f)
    return f.svg()
C['parvati']=parvati
def vishnu():
    f=Fig('blue'); legs(f); dhoti(f,'#f7c948'); torso(f,sash='#e8572f'); necklace(f,big=True)
    f.body.append('<path d="M72 104 Q100 190 128 104" fill="none" stroke="#f6a3bb" stroke-width="7" stroke-dasharray="1 8" stroke-linecap="round"/>')
    f.limb('M74 106 Q52 92 46 70',12,'back'); chakra(f,44,60,'back')   # upper left: chakra (his right? kept simple)
    f.limb('M126 106 Q148 92 154 70',12,'back'); conch(f,156,62,'back')
    f.limb('M72 112 Q60 132 62 150',12); f.hand(62,152,7); lotus(f,60,146,1.0)
    f.limb('M128 112 Q140 128 138 146',12); f.bless(138,140)
    head(f); hair(f,'curly'); face(f,mood='calm',tilak='U'); mukut(f,tall=1.5); earrings(f)
    return f.svg()
C['vishnu']=vishnu
def brahma():
    f=Fig('#f0c27a')
    for dx in (-34,34):
        f.back.append(f'<g transform="translate({100+dx} 66) scale(.72) translate(-100 -62)"><circle cx="100" cy="62" r="33" fill="#e3b06a" stroke="#a87a3c" stroke-width="2.5"/><path d="M74 72 Q76 112 100 118 Q124 112 126 72 Q118 90 100 92 Q82 90 74 72Z" fill="#f2efe8"/><circle cx="92" cy="64" r="3.4" fill="#1b1424"/><circle cx="108" cy="64" r="3.4" fill="#1b1424"/><path d="M72 38 L80 16 L100 4 L120 16 L128 38Z" fill="#d9a441" stroke="#a87412" stroke-width="2"/></g>')
    legs(f); dhoti(f,'#e8572f',border=GOLD,long=True); torso(f,sash='#f7c948'); necklace(f)
    f.limb('M72 108 Q58 120 60 140'); f.hand(60,142)
    f.body.append('<g transform="translate(54 150) rotate(-8)"><rect x="-14" y="-10" width="28" height="20" rx="3" fill="#c8794a" stroke="#6e3f17" stroke-width="2"/><path d="M0 -10v20" stroke="#6e3f17" stroke-width="2"/><path d="M-10 -4h7M-10 2h7M3 -4h7M3 2h7" stroke="#f3e2b8" stroke-width="1.5"/></g>')
    f.limb('M128 108 Q142 124 140 142'); f.hand(140,144)
    f.body.append('<g transform="translate(146 158)"><path d="M-12 -8 Q-14 10 0 12 Q14 10 12 -8Z" fill="#d9a441" stroke="#a87412" stroke-width="2"/><path d="M12 -2 q8 -2 8 -10" fill="none" stroke="#a87412" stroke-width="3"/></g>')
    head(f); face(f,mood='calm',tilak='U',beard='#f2efe8',brows='#e6e2da'); mukut(f,tall=1.3); earrings(f)
    lotus(f,100,252,1.6,'back')
    return f.svg()
C['brahma']=brahma
def indra():
    f=Fig('#f0c27a'); legs(f); dhoti(f,'#ffffff',border=GOLD); torso(f,sash='#3a7bd5'); necklace(f,big=True)
    f.limb('M72 108 Q58 96 56 80'); f.bless(56,72)
    f.limb('M128 108 Q144 118 148 132'); f.hand(149,134); vajra(f,152,126)
    head(f); hair(f,'short'); face(f,mood='calm',tilak='dot',moust=True); mukut(f,tall=1.35,jewel='#3a7bd5'); earrings(f)
    return f.svg()
C['indra']=indra
def vayu():
    f=Fig('vayu')
    f.back.append('<path d="M20 200 q40 -30 80 -10 q40 20 80 -10" fill="none" stroke="#9fd3ee" stroke-width="6" stroke-linecap="round" opacity=".7"/><path d="M30 230 q40 -24 70 -6 q36 18 76 -8" fill="none" stroke="#9fd3ee" stroke-width="5" stroke-linecap="round" opacity=".6"/>')
    legs(f); dhoti(f,'#e3f4fb',border='#6fb6dc'); torso(f)
    f.back.append('<path d="M70 104 Q20 80 30 40 Q50 70 84 74" fill="#9fd3ee" stroke="#6fb6dc" stroke-width="2" opacity=".85"/>')
    f.limb('M72 108 Q58 96 56 80'); f.bless(56,72)
    f.limb('M128 108 Q144 118 150 100'); f.hand(151,98)
    f.front.append('<path d="M151 98 L151 30" stroke="#8a5a2b" stroke-width="4"/><path d="M151 32 Q172 28 186 38 Q172 44 151 52Z" fill="#6fb6dc"/>')
    head(f); hair(f,'curly',col='#3d6f8f'); face(f,mood='smile',tilak='dot'); mukut(f,tall=.8,jewel='#6fb6dc')
    return f.svg()
C['vayu']=vayu
def river_goddess():
    f=Fig('fair'); hair(f,'long'); saree(f,'#4fa7c7',border='#e6f6fb'); necklace(f,big=True)
    f.limb('M74 112 Q60 100 58 86',12); f.bless(58,78)
    f.limb('M126 112 Q140 126 140 142',12)
    f.body.append('<g transform="translate(146 150)"><path d="M-14 -10 Q-18 10 0 14 Q18 10 14 -10Z" fill="#d9a441" stroke="#a87412" stroke-width="2"/><rect x="-8" y="-18" width="16" height="9" rx="3" fill="#d9a441" stroke="#a87412" stroke-width="1.5"/><path d="M-6 -20 q6 -14 12 0" fill="#2e9e6a"/></g>'); f.hand(140,144,7)
    head(f); hair(f,'long'); face(f,mood='smile',tilak='dot',lash=True); mukut(f,tall=.8,jewel='#4fa7c7'); earrings(f)
    w=''.join(f'<path d="M{x} 236 q12 -12 24 0 q12 12 24 0" fill="none" stroke="#2f86b3" stroke-width="5" stroke-linecap="round"/>' for x in (6,54,102,150))
    f.front.append('<rect x="0" y="232" width="200" height="28" fill="#7cc4e8" opacity=".85"/>'+w)
    return f.svg()
C['river_goddess']=river_goddess
def vanara_head(f,cy=62,crown=True):
    sk=f.skin
    f.body.append(f'<circle cx="64" cy="{cy+2}" r="11" fill="{sk}" stroke="{f.ol}" stroke-width="2"/><circle cx="64" cy="{cy+2}" r="6" fill="#f4c9a4"/><circle cx="136" cy="{cy+2}" r="11" fill="{sk}" stroke="{f.ol}" stroke-width="2"/><circle cx="136" cy="{cy+2}" r="6" fill="#f4c9a4"/>')
    f.body.append(f'<circle cx="100" cy="{cy}" r="34" fill="url(#sk)" stroke="{f.ol}" stroke-width="2"/>')
    f.body.append(f'<path d="M76 {cy+4} Q76 {cy-14} 92 {cy-12} Q100 {cy-6} 108 {cy-12} Q124 {cy-14} 124 {cy+4} Q126 {cy+34} 100 {cy+34} Q74 {cy+34} 76 {cy+4}Z" fill="#f4c9a4" stroke="{f.ol}" stroke-width="1.5"/>')
    for x in (89,111): f.body.append(f'<ellipse cx="{x}" cy="{cy}" rx="3.8" ry="4.6" fill="#1b1424"/><circle cx="{x+1.3}" cy="{cy-1.5}" r="1.3" fill="#fff"/>')
    f.body.append(f'<ellipse cx="100" cy="{cy+14}" rx="5" ry="3" fill="#7a3b22"/><path d="M90 {cy+22} q10 8 20 0" fill="none" stroke="#7a3b22" stroke-width="2.4" stroke-linecap="round"/>')
    f.body.append(f'<path d="M96 {cy-24} v10M100 {cy-25} v11M104 {cy-24} v10" stroke="{RED}" stroke-width="2" stroke-linecap="round"/>')
def hanuman():
    f=Fig('orange')
    f.back.append('<path d="M70 200 Q20 190 26 130 Q30 96 48 92 Q40 120 44 140 Q48 176 80 186" fill="none" stroke="#b65a2a" stroke-width="13" stroke-linecap="round"/><path d="M70 200 Q20 190 26 130 Q30 96 48 92 Q40 120 44 140 Q48 176 80 186" fill="none" stroke="#e9824a" stroke-width="9" stroke-linecap="round"/>')
    legs(f); dhoti(f,'#f2a02c',border=RED); torso(f,sash=RED); necklace(f)
    gada(f,152,184,'back')
    f.limb('M128 108 Q150 128 152 160'); f.hand(152,164)
    f.limb('M72 108 Q58 96 56 80'); f.bless(56,72)
    vanara_head(f); mukut(f,tall=.9); armlets(f,[(64,98),(140,128)])
    return f.svg()
C['hanuman']=hanuman
def hanuman_baby():
    f=Fig('orange')
    f.back.append('<path d="M84 210 Q40 210 44 160 Q46 140 60 136" fill="none" stroke="#b65a2a" stroke-width="11" stroke-linecap="round"/><path d="M84 210 Q40 210 44 160 Q46 140 60 136" fill="none" stroke="#e9824a" stroke-width="7" stroke-linecap="round"/>')
    f.back.append('<g transform="translate(0 30)">'); f.limb('M90 180 L88 214',13,'back'); f.limb('M110 180 L112 214',13,'back')
    f.back.append('<ellipse cx="85" cy="218" rx="10" ry="5" fill="#e9824a"/><ellipse cx="115" cy="218" rx="10" ry="5" fill="#e9824a"/></g>')
    f.body.append(f'<ellipse cx="100" cy="176" rx="34" ry="36" fill="url(#sk)" stroke="{f.ol}" stroke-width="2"/><ellipse cx="100" cy="182" rx="22" ry="24" fill="#f4c9a4"/>')
    f.body.append('<path d="M74 196 Q100 214 126 196 L124 212 Q100 226 76 212Z" fill="#f2a02c" stroke="#c07a1e" stroke-width="2"/>')
    f.limb('M72 160 Q56 146 58 128',12); f.hand(58,124,7); f.limb('M128 160 Q144 146 142 128',12); f.hand(142,124,7)
    vanara_head(f,cy=104)
    f.front.append('<path d="M86 140 Q100 152 114 140" fill="none" stroke="url(#gd)" stroke-width="4"/>')
    return f.svg()
C['hanuman_baby']=hanuman_baby
def anjana():
    f=Fig('orange'); saree(f,'#2e9e6a',border=GOLD); necklace(f,big=True)
    f.limb('M74 112 Q78 136 98 132',12); f.limb('M126 112 Q122 136 102 132',12)
    f.front.append('<path d="M94 132 L100 116 L106 132 Z" fill="#e9824a" stroke="#b65a2a" stroke-width="2"/>')
    vanara_head(f); tiara(f)
    f.front.append('<circle cx="72" cy="52" r="5" fill="#fff" stroke="#e5e5e5"/><circle cx="68" cy="58" r="4" fill="#fff" stroke="#e5e5e5"/>')
    return f.svg()
C['anjana']=anjana
def ganesha():
    f=Fig('ganesha'); sk=f.skin; ol=f.ol
    legs(f); dhoti(f,'#f7c948',border=RED)
    f.body.append(f'<path d="M66 104 Q100 92 134 104 Q150 150 128 164 H72 Q50 150 66 104Z" fill="url(#sk)" stroke="{ol}" stroke-width="2"/><ellipse cx="100" cy="142" rx="24" ry="20" fill="{shade(sk,1.08)}"/><circle cx="100" cy="146" r="2.4" fill="{shade(sk,.6)}"/>')
    f.body.append(f'<path d="M70 106 Q104 132 132 156" fill="none" stroke="{RED}" stroke-width="9" stroke-linecap="round"/>')
    f.body.append('<path d="M128 108 Q150 120 154 138" fill="none" stroke="'+ol+'" stroke-width="17" stroke-linecap="round"/><path d="M128 108 Q150 120 154 138" fill="none" stroke="'+sk+'" stroke-width="13.5" stroke-linecap="round"/>')
    f.body.append('<g transform="translate(158 146)"><ellipse cx="0" cy="6" rx="18" ry="5" fill="#c9cdd3" stroke="#9aa0a8" stroke-width="1.5"/><path d="M-12 4 q3 -13 6 -14 q3 1 5 14z M-2 4 q3 -15 6 -16 q3 1 5 16z M8 4 q3 -11 5 -12 q3 1 4 12z" fill="#fff4e0" stroke="#d8c3a0" stroke-width="1.2"/></g>')
    # ears
    f.body.append(f'<path d="M74 52 Q36 40 30 72 Q30 104 66 98 Z" fill="url(#sk)" stroke="{ol}" stroke-width="2"/><path d="M126 52 Q164 40 170 72 Q170 104 134 98 Z" fill="url(#sk)" stroke="{ol}" stroke-width="2"/>')
    f.body.append('<path d="M66 60 Q42 56 40 74 Q42 92 62 90Z M134 60 Q158 56 160 74 Q158 92 138 90Z" fill="#f2a3a0" opacity=".55"/>')
    f.body.append(f'<ellipse cx="100" cy="64" rx="32" ry="31" fill="url(#sk)" stroke="{ol}" stroke-width="2"/>')
    # tusks behind trunk: whole on his right (our left), broken on his left (our right)
    f.body.append('<path d="M86 80 Q78 94 86 102 Q90 92 92 82Z" fill="#fffaf0" stroke="#d8c3a0" stroke-width="1.5"/><path d="M112 80 Q118 84 117 90 L110 88Z" fill="#fffaf0" stroke="#d8c3a0" stroke-width="1.5"/>')
    # trunk curling to his left
    f.body.append(f'<path d="M93 78 Q90 104 100 118 Q110 130 122 122 Q130 116 124 110 Q118 106 114 112 Q110 116 106 110 Q101 100 107 78 Z" fill="url(#sk)" stroke="{ol}" stroke-width="2"/>')
    f.body.append(f'<path d="M96 88h10M97 96h10M99 104h9" stroke="{ol}" stroke-width="1.3" opacity=".7"/>')
    for x in (86,114): f.body.append(f'<ellipse cx="{x}" cy="66" rx="3.8" ry="4.6" fill="#2b1b12"/><circle cx="{x+1.3}" cy="64.5" r="1.3" fill="#fff"/>')
    f.body.append(f'<path d="M80 58 q6 -4 12 0M108 58 q6 -4 12 0" stroke="#7a4a33" stroke-width="2" fill="none" stroke-linecap="round"/><path d="M96 42 q4 10 8 0" fill="none" stroke="{RED}" stroke-width="3" stroke-linecap="round"/><circle cx="100" cy="50" r="2.6" fill="{RED}"/>')
    f.limb('M72 110 Q54 112 50 100',14,'front'); f.bless(50,92,'front')
    mukut(f,cy=60,tall=1.0); armlets(f,[(60,110)])
    f.front.append('<g transform="translate(40 232)"><ellipse cx="0" cy="8" rx="15" ry="9" fill="#9aa3ad" stroke="#6f7781" stroke-width="1.5"/><circle cx="12" cy="2" r="7.5" fill="#9aa3ad" stroke="#6f7781" stroke-width="1.5"/><circle cx="13" cy="-5" r="4" fill="#f2b6c0"/><circle cx="15" cy="1" r="1.4" fill="#222"/><circle cx="19" cy="4" r="1.6" fill="#e88"/><path d="M-14 10q-12 2 -14 -8" fill="none" stroke="#6f7781" stroke-width="2"/></g>')
    return f.svg()
C['ganesha']=ganesha
def kartikeya():
    f=Fig('warm'); legs(f); dhoti(f,'#e8572f',border=GOLD); torso(f,sash='#2e9e6a'); necklace(f)
    f.back.append('<path d="M150 250 L150 40" stroke="#8a5a2b" stroke-width="5" stroke-linecap="round"/><path d="M150 18 Q140 34 150 52 Q160 34 150 18Z" fill="#cfd6dd" stroke="#8a939c" stroke-width="2"/>')
    f.limb('M128 108 Q144 116 150 130'); f.hand(150,132)
    f.limb('M72 108 Q58 96 56 80'); f.bless(56,72)
    head(f); hair(f,'short'); face(f,mood='smile',tilak='lines'); mukut(f,tall=.9,jewel='#2e9e6a'); earrings(f)
    return f.svg()
C['kartikeya']=kartikeya
def rishi(veena=False):
    f=Fig('#e2a77c'); legs(f); dhoti(f,'#f08a3c',border='#b8341f',long=True); torso(f,sash='#f08a3c')
    f.body.append('<path d="M78 104 Q100 150 122 104" fill="none" stroke="#7a4a22" stroke-width="5" stroke-dasharray="2 5" stroke-linecap="round"/>')
    if veena:
        f.front.append('<g transform="rotate(-30 110 140)"><rect x="104" y="60" width="10" height="130" rx="4" fill="#a0602b" stroke="#6e3f17" stroke-width="1.5"/><circle cx="109" cy="72" r="16" fill="#c8794a" stroke="#6e3f17" stroke-width="2"/><circle cx="109" cy="182" r="20" fill="#c8794a" stroke="#6e3f17" stroke-width="2"/><path d="M106 66v120M112 66v120" stroke="#f3e2b8" stroke-width="1"/></g>')
        f.limb('M72 108 Q74 136 96 140',12,'front'); f.hand(98,140,7,'front'); f.limb('M128 108 Q140 130 128 150',12,'front'); f.hand(127,152,7,'front')
    else:
        f.back.append('<path d="M156 250 L148 40" stroke="#8a5a2b" stroke-width="5" stroke-linecap="round"/>')
        f.limb('M128 108 Q144 118 150 128'); f.hand(151,130)
        f.limb('M72 108 Q60 128 64 146'); f.hand(64,148)
        f.body.append('<g transform="translate(60 162)"><path d="M-12 -8 Q-14 10 0 12 Q14 10 12 -8Z" fill="#8a5a2b" stroke="#5a3a1b" stroke-width="2"/><path d="M12 -2 q8 -2 8 -10" fill="none" stroke="#5a3a1b" stroke-width="3"/></g>')
    head(f); hair(f,'whitebun',col='#f2efe8'); face(f,mood='calm',tilak='lines',beard='#f2efe8',brows='#e6e2da')
    return f.svg()
C['rishi']=lambda: rishi(False)
C['narada']=lambda: rishi(True)
def yaksha():
    f=Fig('#6fb3a8')
    f.back.append('<ellipse cx="100" cy="246" rx="90" ry="14" fill="#7cc4e8" opacity=".8"/><ellipse cx="100" cy="150" rx="86" ry="118" fill="#bff0e6" opacity=".45"/>')
    legs(f); dhoti(f,'#2f7d6f',border=GOLD,long=True); torso(f,sash=GOLD); necklace(f,big=True)
    f.limb('M72 108 Q58 96 58 78'); f.hand(58,74)
    f.front.append('<path d="M58 66 v-10" stroke="#3f8f80" stroke-width="5" stroke-linecap="round"/>')
    f.limb('M128 108 Q140 124 138 142'); f.hand(138,144)
    head(f); hair(f,'curly',col='#24493f'); face(f,mood='calm',tilak='dot'); mukut(f,tall=1.1,jewel='#2e9e6a'); earrings(f)
    return f.svg()
C['yaksha']=yaksha
def ravana():
    f=Fig('#9c6a4c')
    # side heads behind
    for dx,sc in ((-52,.62),(52,.62),(-30,.78),(30,.78)):
        g=f'<g transform="translate({100+dx} 70) scale({sc}) translate(-100 -62)">'
        g+=f'<circle cx="100" cy="62" r="33" fill="#8a5a3c" stroke="#5f3b26" stroke-width="2.5"/><path d="M88 66 h6M106 66 h6" stroke="#1b1424" stroke-width="4" stroke-linecap="round"/><path d="M86 82 q14 -8 28 0" fill="#2a1d17"/><path d="M72 38 L80 14 L100 0 L120 14 L128 38Z" fill="#d9a441" stroke="#a87412" stroke-width="2"/></g>'
        f.back.append(g)
    legs(f); dhoti(f,'#8e1f2a',border=GOLD); torso(f,top='#d9a441'); 
    f.body.append('<path d="M76 108 h48 M74 122 h52 M72 136 h56" stroke="#a87412" stroke-width="2"/>'); necklace(f,big=True)
    f.limb('M72 108 Q56 124 60 146'); f.hand(60,148); f.limb('M128 108 Q144 124 140 146'); f.hand(140,148)
    head(f); hair(f,'short'); face(f,mood='stern',tilak='lines',moust=True,brows='#2a1d17'); mukut(f,tall=1.3,jewel='#7b2cbf'); earrings(f)
    return f.svg()
C['ravana']=ravana
def rakshasa():
    f=Fig('green'); legs(f); dhoti(f,'#6b4f8f',border='#3d2a57'); torso(f)
    f.limb('M72 108 Q56 96 54 78'); f.body.append('<ellipse cx="54" cy="66" rx="16" ry="12" fill="#8d8a86" stroke="#5c5955" stroke-width="2"/>'); f.hand(54,78)
    f.limb('M128 108 Q144 124 140 146'); f.hand(140,148)
    head(f); hair(f,'curly',col='#3d2a57')
    f.front.append('<path d="M76 34 l-6 -18 l14 12z M124 34 l6 -18 l-14 12z" fill="#f3ead6" stroke="#b8ad98" stroke-width="1.5"/>')
    face(f,mood='smile',tilak=None,brows='#3d2a57')
    f.front.append('<path d="M92 84 l2 6 l2 -6z M104 84 l2 6 l2 -6z" fill="#fff"/>')
    return f.svg()
C['rakshasa']=rakshasa
def surasa():
    f=Fig('#4caf6a')
    f.back.append('<path d="M40 250 Q20 200 60 180 Q100 160 90 120 Q84 90 100 70" fill="none" stroke="#2f7d4f" stroke-width="34" stroke-linecap="round"/><path d="M40 250 Q20 200 60 180 Q100 160 90 120 Q84 90 100 70" fill="none" stroke="#4caf6a" stroke-width="28" stroke-linecap="round"/><path d="M40 250 Q20 200 60 180 Q100 160 90 120 Q84 90 100 70" fill="none" stroke="#d8f0b8" stroke-width="10" stroke-linecap="round" stroke-dasharray="4 10"/>')
    f.body.append('<path d="M60 70 Q60 20 100 18 Q140 20 140 70 Q140 92 100 96 Q60 92 60 70Z" fill="#4caf6a" stroke="#2f7d4f" stroke-width="2.5"/>')
    f.body.append('<path d="M74 78 Q100 120 126 78 Q100 88 74 78Z" fill="#b8344a" stroke="#7a1f2e" stroke-width="2"/>')
    f.body.append('<ellipse cx="84" cy="50" rx="6" ry="7" fill="#fff6c8"/><circle cx="85" cy="51" r="3" fill="#1b1424"/><ellipse cx="116" cy="50" rx="6" ry="7" fill="#fff6c8"/><circle cx="117" cy="51" r="3" fill="#1b1424"/>')
    mukut(f,cy=44,tall=.8,jewel='#2e9e6a')
    w=''.join(f'<path d="M{x} 238 q12 -12 24 0 q12 12 24 0" fill="none" stroke="#2f86b3" stroke-width="5" stroke-linecap="round"/>' for x in (6,54,102,150))
    f.front.append('<rect x="0" y="234" width="200" height="26" fill="#7cc4e8" opacity=".85"/>'+w)
    return f.svg()
C['surasa']=surasa
def samudra():
    f=Fig('sea'); dhoti(f,'#2f86b3',border='#e6f6fb'); torso(f); f.body.append('<path d="M80 104 Q100 130 120 104" fill="none" stroke="#fff" stroke-width="5" stroke-dasharray="1 6" stroke-linecap="round"/>')
    f.limb('M72 108 Q58 96 56 80'); f.bless(56,72)
    f.limb('M128 108 Q142 120 146 136'); f.hand(146,138); conch(f,150,130)
    head(f); hair(f,'curly',col='#1d4f6b'); face(f,mood='calm',tilak='dot',moust=True); mukut(f,tall=1.0,jewel='#4fa7c7'); earrings(f)
    w=''.join(f'<path d="M{x} 192 q12 -12 24 0 q12 12 24 0" fill="none" stroke="#2f86b3" stroke-width="5" stroke-linecap="round"/>' for x in (6,54,102,150))
    f.front.append('<rect x="0" y="188" width="200" height="72" fill="#7cc4e8" opacity=".9"/>'+w)
    return f.svg()
C['samudra']=samudra
def baby(skin,crownj,name):
    f=Fig(skin)
    f.body.append(f'<ellipse cx="100" cy="190" rx="46" ry="38" fill="#fff8e6" stroke="#d8c3a0" stroke-width="2"/>')
    f.body.append(f'<path d="M60 184 Q100 210 140 184" fill="none" stroke="#f2c64b" stroke-width="5"/>')
    head(f,cy=130,r=36); hair(f,'short',cy=128); face(f,cy=128,mood='smile',tilak='dot')
    f.front.append(f'<circle cx="100" cy="{128-34}" r="7" fill="url(#gd)" stroke="{GOLD_D}" stroke-width="1.5"/><circle cx="100" cy="{128-34}" r="3" fill="{crownj}"/>')
    f.limb('M66 186 Q60 172 70 164',11); f.hand(70,162,7); f.limb('M134 186 Q140 172 130 164',11); f.hand(130,162,7)
    return f.svg()
C['rama_baby']=lambda: baby('#4f7fc4',RED,'rama')
C['lakshmana_baby']=lambda: baby('fair','#2e9e6a','laksh')
if __name__=='__main__':
    for k,fn in C.items(): write(k,fn())
    print(len(C),'drawn')
