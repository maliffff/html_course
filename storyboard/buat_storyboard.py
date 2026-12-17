import os
OUT='/home/user/html_course/storyboard'
GRID = """...........GG...........
...........GG...........
...........GG...........
..........RRRR..........
..........RWRR..........
..........RRRR..........
.....RRRRRRRRRRRRRR.....
....RRRRRRRRRRRRRRRR.G.G
....RRWWWRRRRRRWWWRR.GGG
....RRWWWRRRRRRWWWRR..G.
....RRWKKRRRRRRWKKRR..G.
....RRWKKRRRRRRWKKRR..G.
....RDDRRRRRRRRRRDDR..G.
..RRRRRRRRKRRKRRRRRRRRR.
..RRRRRRRRRKKRRRRRRRRRR.
....RRRRRRRRRRRRRRRR....
....RRRRRRRRRRRRRRRR....
.....RRRRRRRRRRRRRR.....
.......KK......KK.......
.......KK......KK.......
......WWWW....WWWW......""".split("\n")
C={'R':'#E10600','D':'#8A0300','K':'#0E0E0E','W':'#FFFFFF','G':'#BDBDBD'}
def mascot(x,y,cs,mood='happy'):
    g=[list(r) for r in GRID]
    if mood=='shock':
        g[13][10]='R'; g[13][13]='R'; g[13][11]='K'; g[13][12]='K'; g[14][11]='K'; g[14][12]='K'
        g[8][6]=g[8][7]=g[8][8]='R'; g[8][15]=g[8][16]=g[8][17]='R'  # mata kecil sikit
    if mood=='wink':
        for c in (15,16,17):
            for r in (8,9,11): g[r][c]='R'
            g[10][c]='K'
    o=[]
    for j,r in enumerate(g):
        for i,ch in enumerate(r):
            if ch in C:
                col=C[ch]
                if ch=='K' and j>=18: col='#4A4A4A'
                o.append(f'<rect x="{x+i*cs:.1f}" y="{y+j*cs:.1f}" width="{cs+.3:.1f}" height="{cs+.3:.1f}" fill="{col}"/>')
    return '<g shape-rendering="crispEdges">'+''.join(o)+'</g>'

def phone(x,y,w,h,screen='#1E1E1E',inner=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w*.14}" fill="#0E0E0E" stroke="#FFFFFF" stroke-width="3"/><rect x="{x+w*.08}" y="{y+h*.06}" width="{w*.84}" height="{h*.88}" rx="{w*.08}" fill="{screen}"/>'+inner
def battery(x,y,w,pct,col):
    h=w*.45
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="none" stroke="#FFF" stroke-width="3"/><rect x="{x+w}" y="{y+h*.3}" width="{w*.08}" height="{h*.4}" fill="#FFF"/><rect x="{x+4}" y="{y+4}" width="{(w-8)*pct}" height="{h-8}" rx="2" fill="{col}"/>'
def text(x,y,s,size=20,col='#FFF',w='800',anchor='middle'):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="DejaVu Sans, Arial, sans-serif" font-weight="{w}" font-size="{size}" fill="{col}">{s.replace("&","&amp;")}</text>'
def bubble(x,y,w,h,lines,size=17):
    t=''.join(text(x+w/2,y+26+i*(size+6),l,size,'#0E0E0E') for i,l in enumerate(lines))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#FFF"/><path d="M{x+30} {y+h} l10 14 l8 -14 z" fill="#FFF"/>'+t
def brand(): # placeholder logo: teks sahaja (logo sebenar diletak masa buat video)
    return f'<rect x="85" y="18" width="100" height="24" rx="6" fill="none" stroke="#555" stroke-dasharray="4 3"/>'+text(135,35,'IAM Fixcare',12,'#AAA','700')
def cross(x,y,s=26): return f'<circle cx="{x}" cy="{y}" r="{s/2+4}" fill="#E10600"/><path d="M{x-s/4} {y-s/4} L{x+s/4} {y+s/4} M{x+s/4} {y-s/4} L{x-s/4} {y+s/4}" stroke="#FFF" stroke-width="4" stroke-linecap="round"/>'
def tick(x,y,s=26): return f'<circle cx="{x}" cy="{y}" r="{s/2+4}" fill="#FFF"/><path d="M{x-s/4} {y} L{x-s/12} {y+s/4} L{x+s/3} {y-s/4}" stroke="#0E0E0E" stroke-width="4" fill="none" stroke-linecap="round"/>'
def bolt(x,y,s=1,col='#E10600'): return f'<path transform="translate({x} {y}) scale({s})" d="M8 0 L0 14 H7 L3 26 L16 9 H9 L13 0 Z" fill="{col}"/>'
def cta():
    return (mascot(75,70,5,'wink') + text(135,225,'Phone ada masalah?',20) + text(135,252,'Jom ke',20)
     + f'<rect x="35" y="268" width="200" height="44" rx="10" fill="#E10600"/>' + text(135,298,'IAM Fixcare',24,'#FFF','900')
     + text(135,345,'018-5911213',22,'#FFF','800') + text(135,372,'Sungai Karangan, Kulim',14,'#CCC','400')
     + f'<rect x="45" y="395" width="180" height="34" rx="17" fill="#FFF"/>' + text(135,418,'WhatsApp sekarang',15,'#0E0E0E','800'))

V1=[ # JAGA BATERI
 ('Intro', mascot(70,110,5.5)+bubble(30,270,210,70,['Hai! Aku MR.FIX','dari IAM Fixcare!'])+text(135,395,'Tips jaga BATERI',20,'#E10600','900'),
  'MR.FIX lompat masuk dari bawah, melambai. Tajuk "Tips Jaga BATERI" muncul.'),
 ('Tip 1', phone(95,90,80,140,'#3A0000',bolt(125,140,1.2,'#FFF'))+''.join(f'<path d="M{x} 80 q6 -10 0 -20" stroke="#E10600" stroke-width="3" fill="none"/>' for x in (110,135,160))
   +mascot(30,250,3.5,'shock')+cross(205,290)+text(135,410,'Jangan main game',18)+text(135,434,'sambil CAS',22,'#E10600','900'),
  'Phone tengah cas + main game, keluar asap panas. MR.FIX terkejut, tanda X merah muncul.'),
 ('Tip 2', phone(40,110,60,105)+phone(170,110,60,105)+f'<rect x="58" y="230" width="24" height="30" rx="4" fill="#FFF"/><rect x="188" y="230" width="24" height="30" rx="4" fill="#777"/>'
   +tick(70,290)+cross(200,290)+text(70,330,'Original',14)+text(200,330,'Murah/tiruan',14)+mascot(108,340,2.3)+text(135,450,'Guna charger ORIGINAL',17,'#FFF','900'),
  'Dua charger: original dapat ✓, tiruan dapat ✗. MR.FIX angguk.'),
 ('Tip 3', battery(65,110,140,.2,'#E10600')+text(135,98,'20%',22,'#E10600','900')+text(135,205,'⬇',22,'#FFF','900')+battery(65,225,140,.8,'#FFF')+text(135,322,'80%',22,'#FFF','900')
   +mascot(100,345,3.2,'wink')+text(135,460,'Cas antara 20% – 80%',18,'#FFF','900'),
  'Bar bateri naik dari 20% ke 80%, berhenti. MR.FIX kenyit mata.'),
 ('Penutup', cta(), 'Bateri kembung / cepat habis? MR.FIX ajak datang IAM Fixcare. Nombor dan alamat keluar.'),
]
V2=[ # JAGA SKRIN
 ('Intro', mascot(70,110,5.5)+bubble(30,270,210,70,['Skrin retak?','Mahal tu bang!'])+text(135,395,'Tips jaga SKRIN',20,'#E10600','900'),
  'MR.FIX muncul, buat muka risau sikit. Tajuk "Tips Jaga SKRIN".'),
 ('Masalah', phone(100,80,80,140,'#1E1E1E','<path d="M120 100 L140 140 L125 160 L150 190 M140 140 L165 130" stroke="#FFF" stroke-width="2" fill="none"/>')
   +'<path d="M70 70 l-12 -8 M210 70 l12 -8 M60 120 l-14 0" stroke="#FFF" stroke-width="3"/>'+mascot(85,250,4,'shock')+text(135,430,'Jatuh sekali, terus RETAK',17,'#FFF','900'),
  'Phone jatuh (animasi jatuh + gegar), skrin retak. MR.FIX terkejut.'),
 ('Tip 1', phone(95,80,80,140,'#1E1E1E',f'<rect x="88" y="72" width="94" height="156" rx="14" fill="#FFFFFF" opacity=".25" stroke="#FFF" stroke-width="2"/>')
   +mascot(85,250,4)+tick(215,120)+text(135,430,'Pasang TEMPERED GLASS',17,'#FFF','900'),
  'Tempered glass turun dan lekat atas skrin, berkilat. Tanda ✓.'),
 ('Tip 2', phone(95,80,80,140,'#1E1E1E')+'<rect x="88" y="72" width="94" height="156" rx="16" fill="none" stroke="#E10600" stroke-width="8"/>'
   +mascot(30,260,3.5)+cross(200,300)+text(200,345,'Poket belakang',13)+text(135,430,'Guna CASING, jangan',17,'#FFF','900')+text(135,454,'simpan poket belakang',17,'#FFF','900'),
  'Casing merah balut phone. Lepas tu ikon poket belakang dengan X (risiko patah bila duduk).'),
 ('Penutup', cta(), 'Skrin dah retak? Tukar skrin di IAM Fixcare. Nombor dan alamat keluar.'),
]
V3=[ # PORT CAS & AIR
 ('Intro', mascot(70,110,5.5)+bubble(30,270,210,70,['Cas lambat?','Phone kena air?'])+text(135,395,'Tips jaga PORT & AIR',19,'#E10600','900'),
  'MR.FIX muncul pegang sepana. Tajuk "Tips Jaga PORT & AIR".'),
 ('Tip 1', '<rect x="60" y="90" width="150" height="70" rx="35" fill="#333" stroke="#FFF" stroke-width="3"/><rect x="95" y="115" width="80" height="20" rx="10" fill="#0E0E0E"/>'
   +''.join(f'<circle cx="{x}" cy="{y}" r="3" fill="#8A6A4A"/>' for x,y in ((105,122),(120,128),(140,120),(158,127),(170,122)))
   +mascot(85,200,4)+text(135,385,'Bersihkan port cas',18,'#FFF','900')+text(135,410,'dengan berus lembut',16,'#CCC','400')+cross(46,440,16)+text(68,446,'Jangan guna pin besi',14,'#E10600','800','start'),
  'Zoom ke port cas penuh habuk. MR.FIX sapu dengan berus, habuk hilang. Pin besi dapat X.'),
 ('Tip 2', phone(95,70,80,140,'#1E1E1E')+''.join(f'<path d="M{x} {y} q-7 12 0 16 q7 -4 0 -16 z" fill="#FFF"/>' for x,y in ((80,60),(190,90),(70,160),(200,180)))
   +mascot(85,235,4,'shock')+text(135,415,'Kena air? MATIKAN phone',16,'#FFF','900')+text(135,440,'Jangan cas!',18,'#E10600','900'),
  'Titisan air jatuh atas phone. MR.FIX cepat-cepat tekan butang off.'),
 ('Tip 3', '<path d="M60 120 h150 l-15 90 h-120 z" fill="#FFF"/>'+''.join(f'<ellipse cx="{x}" cy="{y}" rx="5" ry="3" fill="#DDD"/>' for x,y in ((90,130),(120,140),(150,128),(180,138),(105,155),(165,152)))
   +cross(200,110)+mascot(85,240,4)+text(135,420,'Jangan rendam dalam beras,',15,'#FFF','800')+text(135,444,'terus hantar ke kedai',15,'#FFF','800'),
  'Mangkuk beras dapat X (mitos). MR.FIX tunjuk arah ke kedai.'),
 ('Penutup', cta(), 'Phone kena air atau port rosak? Bawa ke IAM Fixcare. Nombor dan alamat keluar.'),
]

def board(title, sub, scenes, fname):
    FW,FH,GAP=270,480,30
    W=len(scenes)*(FW+GAP)+GAP; H=760
    s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#F4F4F4"/>',
       text(GAP,58,title,34,'#0E0E0E','900','start'), text(GAP,90,sub,17,'#555','400','start')]
    for i,(name,body,desc) in enumerate(scenes):
        x=GAP+i*(FW+GAP); y=120
        s.append(f'<g transform="translate({x} {y})"><rect width="{FW}" height="{FH}" rx="16" fill="#0E0E0E"/>{brand()}{body}</g>')
        s.append(f'<rect x="{x}" y="{y-14}" width="74" height="28" rx="14" fill="#E10600"/>'+text(x+37,y+6,f'BABAK {i+1}',13,'#FFF','800'))
        s.append(text(x,y+FH+34,name,18,'#0E0E0E','900','start'))
        # wrap desc
        words=desc.split(); lines=[]; cur=''
        for w in words:
            if len(cur)+len(w)>32: lines.append(cur); cur=w
            else: cur=(cur+' '+w).strip()
        lines.append(cur)
        for k,l in enumerate(lines): s.append(text(x,y+FH+60+k*22,l,15,'#333','400','start'))
    s.append('</svg>')
    open(f'{OUT}/{fname}.svg','w').write(''.join(s))
    return W,H

sizes={}
sizes['video1-jaga-bateri']=board('Video 1: Tips Jaga Bateri','MR.FIX × IAM Fixcare · 9:16 · ±15 saat · latar hitam kosong',V1,'video1-jaga-bateri')
sizes['video2-jaga-skrin']=board('Video 2: Tips Jaga Skrin','MR.FIX × IAM Fixcare · 9:16 · ±15 saat · latar hitam kosong',V2,'video2-jaga-skrin')
sizes['video3-port-dan-air']=board('Video 3: Tips Jaga Port Cas & Elak Air','MR.FIX × IAM Fixcare · 9:16 · ±15 saat · latar hitam kosong',V3,'video3-port-dan-air')
import json; print(json.dumps(sizes))
