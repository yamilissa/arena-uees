"""Desde la raíz del proyecto, con Python 3 y ReportLab."""
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from reportlab.lib.pagesizes import A4, landscape
from reportlab.pdfbase.pdfmetrics import stringWidth

ink,accent,muted,light,white='#10243C','#006B63','#445970','#EAF2F4','#FFFFFF'
B='Helvetica-Bold'
R='Helvetica'
def box(x,y,w,h,col,r=0):
    c.setFillColor(HexColor(col))
    c.roundRect(x,H-y-h,w,h,r,stroke=0,fill=1)
def t(x,y,s,z=11,f=R,col=ink):
    c.setFont(f,z)
    c.setFillColor(HexColor(col))
    c.drawString(x,H-y,s)
def para(x,y,s,w,z=11,step=14,col=ink):
    for line in simpleSplit(s,R,z,w):
        t(x,y,line,z,R,col)
        y+=step
    return y
def source(name):return Path(name).read_text(encoding='utf8').strip()
W,H=A4
c=Canvas('docs/Caso de negocio - ARENA.pdf',pagesize=A4,invariant=1)
c.setTitle('ARENA | Caso de negocio · Avance 1')
parts=source('docs/CASO-DE-NEGOCIO.md').split('## ')
box(0,0,W,99,ink)
t(39,32,parts[0].splitlines()[1].upper(),10,B,'#88E6CC')
t(38,77,'ARENA',37,B,white)
t(340,73,'Duelos 1v1 entre jugadores de Ecuador',11,B,white)
y=129
for i,section in enumerate(parts[1:6],1):
    h,p=section.strip().split('\n')
    t(39,y,f'{i:02}',11,B,accent)
    t(70,y,h,14,B)
    y=para(70,y+18,p,W-110,10.9,13.8)+17
print('Fin de secciones',y)
assert y<626
h,m,p=parts[6].strip().splitlines()
y=max(y-8,573)
box(38,y,W-76,132,light,9)
t(53,y+21,h.upper(),9,B,accent)
t(53,y+43,m,14,B)
end=para(53,y+62,p,W-106,10.7,13.6)
assert end<=y+143
h,u,n=parts[7].strip().splitlines()
t(39,770,u,11,B,accent)
repo=u.split()[0]
split=39+stringWidth(repo,'Helvetica-Bold',11)
c.linkURL(repo,(38,H-774,split,H-756),relative=0)
c.linkURL(repo+'/tree/avance-1',(split+6,H-774,535,H-756),relative=0)
para(39,790,n,W-78,9.6,12,muted)
c.save()
W,H=landscape(A4)
c=Canvas('prototipo/ARENA - Prototipo multijuego.pdf',pagesize=(W,H),invariant=1)
c.setTitle('ARENA | Mapa y prototipo de baja fidelidad')
intro,views,routes,notes=source('prototipo/FUENTE-WIREFRAMES.md').split('## ')
def rows(s):return [l[2:].split(' | ') for l in s.splitlines() if l.startswith('- ')]
screens=rows(views)
def header(n,title):
    t(32,33,'ARENA    /    AVANCE 1                                         PROTOTIPO MÓVIL ESTÁTICO    /    iOS + Android',10,B,accent)
    t(756,33,f'0{n}  /  04',10,B)
    t(32,70,title,24,B)
    box(32,84,W-64,1,ink)
    t(32,573,'Expo Go  ·  Expo Router     /     Diseño previsto. Datos ilustrativos. Seis modalidades sin verificar. Partidas externas.',10,R,muted)
header(1,'Mapa de navegación')
for j,(name,path) in enumerate(rows(routes)):
    y=104+j*47
    t(32,y+19,name,11,B)
    for k,code in enumerate(path.split()):
        x=203+76*k
        if k:t(x-13,y+20,'>',12,B,accent)
        box(x,y,59,30,ink if not k else light,4)
        t(x+20,y+19,code,11,B,white if not k else ink)
for k,(name,*_) in enumerate(screens):
    t(32+192*(k%4),453+19*(k//4),name,10.5,B,accent)
para(32,524,notes.splitlines()[1],W-70,10.3,13)
c.showPage()
for n,title in enumerate(['Elegir juego y rival','Acordar y confirmar el duelo','Consultar actividad y gestionar casos'],2):
    header(n,title)
    subset=screens[(n-2)*4:(n-1)*4]
    for k,(name,fields,action,alt) in enumerate(subset):
        x=32+k*197+(4-len(subset))*98
        box(x,105,184,397,ink,14)
        box(x+2,107,180,393,white,12)
        box(x+71,116,42,4,muted,2)
        t(x+12,148,name,14,B)
        for a,field in enumerate(fields.split(' / ')):
            y=161+a*40
            box(x+10,y,164,36,light,4)
            assert para(x+17,y+15,field,151,10.1,12)<=y+40
        t(x+12,421,alt,9.6,B,accent)
        box(x+10,440,164,42,ink,6)
        assert stringWidth(action,B,10.5)<154
        t(x+17,465,action,10.5,B,white)
    para(32,528,notes.splitlines()[2],W-72,10.5,13,muted)
    c.showPage()
c.save()
