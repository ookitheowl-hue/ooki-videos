import sys,os,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from ooki import *
import ooki
J=json.load(open('tijden.json'));DUR=J['DUR'];Q=J['CUE'];QZ=J['QZ'];SEC=J['SEC'];mouth=np.load('mouth.npy')
CUTS=[e for n,e in SEC[:-2]]; ST=dict(zip([n for n,e in SEC],[0]+[e for n,e in SEC]))
CO=dict(circle=(.93,.30,.30),square=(.20,.50,.90),triangle=(1,.70,.10),rectangle=(.16,.64,.42),heart=(.96,.38,.60))
TX=dict(CO,triangle=(.92,.52,.05))
GOLD=(1,.86,.25)
def ease(u): u=min(1,max(0,u));return u*u*(3-2*u)
def dark(k,q=.78): return [v*q for v in k]
def poly(c,p,col,lw=0,closed=True):
    c.new_path();[c.line_to(*q) for q in p]
    if closed: c.close_path()
    c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_cap(C.LINE_CAP_ROUND);c.set_source_rgb(*col)
    if lw: c.set_line_width(lw)
    if closed: (c.fill_preserve(),c.stroke()) if lw else c.fill()
    else: c.stroke()
def line(c,p,col,w): poly(c,p,col,w,False)
def rrect(c,x,y,w,h,r,col):
    c.new_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path();c.set_source_rgb(*col);c.fill()
def corners(k,r):
    if k=='square': a=b=.88*r
    if k=='rectangle': a,b=.66*r,1.12*r
    if k=='wide': a,b=1.25*r,.70*r
    if k=='triangle': return [(0,-1.1*r),(1.1*r,.80*r),(-1.1*r,.80*r)]
    return [(-a,-b),(a,-b),(a,b),(-a,b)]
def pts(k,r,n=120):
    if k=='circle': return [(r*sin(2*pi*i/n),-r*cos(2*pi*i/n)) for i in range(n)]
    if k=='heart': return [(r/15.5*16*sin(a)**3,-r/15.5*(13*cos(a)-5*cos(2*a)-2*cos(3*a)-cos(4*a)+1)) for a in (2*pi*i/n for i in range(n))]
    return corners(k,r)
def shp(c,k,x,y,r,t,m=0,rot=0,legs=1,wave=0,sh=1,face=1,z=1,hop=0):
    """Vormfiguur; (x,y) = midden. Schaduw alleen met poten."""
    if z<=.01: return
    kk='rectangle' if k=='wide' else k;col=CO[kk];r*=z
    bot=dict(circle=1,square=.88,triangle=.80,rectangle=1.12,wide=.70,heart=1.06)[k]*r
    if legs and sh: ell(c,x,y+bot+44*r/170,r*.85,17*r/170,ooki.SH[0])
    c.save();c.translate(x,y-hop);c.rotate(rot);c.scale(1-.012*sin(2*pi*t),1+.012*sin(2*pi*t));q=r/170
    if legs:
        for j in(-1,1):
            lx=j*(.12 if k=='heart' else .34)*r;y0=bot*(.8 if k in('circle','heart') else .95)
            line(c,[(lx,y0),(lx,bot+30*q)],dark(col),17*q);ell(c,lx+j*8*q,bot+36*q,25*q,14*q,dark(col))
        ax=dict(circle=.95,square=.90,triangle=.62,rectangle=.68,wide=1.25,heart=.9)[k]*r
        for j in(-1,1):
            up=wave*(.8+.35*sin(t*9+j));a=.9-up*1.5
            line(c,[(j*ax,.12*r),(j*(ax+44*q*cos(a)),.12*r+44*q*sin(a))],dark(col),16*q);ell(c,j*(ax+50*q*cos(a)),.12*r+50*q*sin(a),15*q,15*q,dark(col))
    p=pts(k,r)
    poly(c,p,dark(col,.86),26*q);poly(c,[(a*.965,b*.965) for a,b in p],col,14*q)
    c.save();c.set_source_rgba(1,1,1,.32);hx,hy=dict(circle=(-.52,-.55),square=(-.62,-.66),triangle=(-.12,-.62),rectangle=(-.42,-.88),wide=(-.98,-.46),heart=(-.55,-.52))[k];c.translate(hx*r,hy*r);c.rotate(-.7);c.scale(.17*r,.08*r);c.new_path();c.arc(0,0,1,0,2*pi);c.restore();c.fill()
    if face:
        fy=dict(circle=0,square=0,triangle=.30,rectangle=-.15,wide=0,heart=-.12)[k]*r;bl=(t+len(k)*.37)%3.4;bl=max(.1,abs(bl-.09)/.09) if bl<.18 else 1
        for j in(-1,1):
            ell(c,j*.27*r,fy-.10*r,.13*r,.16*r,(1,1,1));ell(c,j*.26*r,fy-.08*r,.085*r,.11*r*bl,INK)
            if bl>.6: ell(c,j*.26*r+.03*r,fy-.12*r,.03*r,.035*r,(1,1,1))
            ell(c,j*.42*r,fy+.12*r,.09*r,.055*r,[v+(1-v)*.45 for v in col])
        if m>.1: ell(c,0,fy+.19*r,.12*r,(.05+.11*min(1,m))*r,(.55,.14,.20))
        else: c.new_path();c.arc(0,fy+.10*r,.15*r,.25,pi-.25);c.set_source_rgb(*INK);c.set_line_width(.045*r);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    c.restore()
def along(p,u):
    p=p+[p[0]];d=[((p[i+1][0]-p[i][0])**2+(p[i+1][1]-p[i][1])**2)**.5 for i in range(len(p)-1)];s=sum(d)*u;o=[p[0]]
    for i,l in enumerate(d):
        if s<=l: v=s/l if l else 0;o.append((p[i][0]+(p[i+1][0]-p[i][0])*v,p[i][1]+(p[i+1][1]-p[i][1])*v));break
        o.append(p[i+1]);s-=l
    return o
def trace(c,k,x,y,r,t,t0):
    w=t-t0+1.2
    if not 0<w<5.6: return
    p=[(x+a,y+b) for a,b in pts(k,r)];c.save();c.set_dash([2,34]);line(c,p+[p[0]],(1,1,1),17);c.restore()
    u=min(1,max(0,(t-t0)/3.5));o=along(p,u)
    if u>0: line(c,o,GOLD,24)
    star(c,*o[-1],(34+5*sin(t*8))*min(1,w*3),t*2)
def side(c,k,x,y,r,i,col,lab,tt):
    if tt<0: return
    p=corners(k,r);a,b=p[i],p[(i+1)%len(p)];z=back_out(tt/.35);line(c,[(x+a[0],y+a[1]),(x+b[0],y+b[1])],(1,1,1),40*z);line(c,[(x+a[0],y+a[1]),(x+b[0],y+b[1])],col,26*z)
    if lab:
        mx,my=(a[0]+b[0])/2,(a[1]+b[1])/2;dx,dy=b[1]-a[1],-(b[0]-a[0]);l=(dx*dx+dy*dy)**.5;text(c,lab,x+mx+dx/l*78,y+my+dy/l*78,105,(.45,.30,.70),z+.001,11)
def word(c,s,a,b,t,x,y,size,col):
    if a<t<b: text(c,s,x,y,size,col,back_out((t-a)/.35)*min(1,(b-t)/.2)*(1+.025*sin(6*t))+.001,18)
def pop_(c,f,x,y,tt,t,rot=0):
    if tt<=0: return
    z=back_out(tt/.4);c.save();c.translate(x,y-(26*abs(sin(2*pi*tt)) if tt<1 else 0));c.rotate(rot+.05*sin(t*3));c.scale(z,z);f(c);c.restore()
# voorwerpen (midden op 0,0, ongeveer 120 groot)
def wheel(c):
    ell(c,0,0,142,142,(1,1,1));ell(c,0,0,130,130,(.27,.27,.34));ell(c,0,0,98,98,(.86,.90,.95))
    for i in range(8): a=i*pi/4;line(c,[(0,0),(92*cos(a),92*sin(a))],(.58,.62,.70),8)
    ell(c,0,0,26,26,(.93,.60,.20))
def cookie(c):
    ell(c,0,0,140,140,(1,1,1));ell(c,0,0,128,128,(.76,.52,.28));ell(c,0,-3,118,117,(.89,.68,.42))
    for x,y in((-50,-52),(28,-70),(72,-8),(-12,4),(-74,22),(34,56),(-28,74)): ell(c,x,y,17,15,(.42,.25,.17));ell(c,x-4,y-5,5,4,(.62,.42,.32))
def picture(c):
    poly(c,corners('square',138),(1,1,1),26);poly(c,corners('square',136),(.86,.58,.26),10);poly(c,corners('square',105),(.70,.88,.98))
    c.save();c.new_path();c.rectangle(-92,-92,184,184);c.clip();ell(c,-30,110,130,90,(.48,.76,.42));ell(c,70,120,110,80,(.40,.68,.38));ell(c,42,-42,25,25,(1,.84,.32));c.restore()
def pillow(c):
    p=corners('square',128);poly(c,p,(1,1,1),50);poly(c,p,(.96,.60,.68),28);c.save();c.new_path();c.rectangle(-116,-116,232,232);c.clip()
    for i in range(-1,2):
        for j in range(-1,2): ell(c,i*72,j*72,14,14,(1,.88,.90))
    c.restore()
    for x,y in p: ell(c,x*1.09,y*1.09,17,17,(1,.80,.35))
def hat(c):
    p=[(0,-135),(105,105),(-105,105)];poly(c,p,(1,1,1),42);poly(c,p,(.35,.72,.90),18)
    for x,y,k in((0,-55,0),(-30,5,1),(32,20,2),(-58,72,2),(4,74,0),(66,80,1)): ell(c,x,y,13,13,[(1,.86,.3),(1,1,1),(.98,.50,.62)][k])
    for a in range(9): ell(c,16*cos(a*.7),-146+16*sin(a*.7),14,14,(.98,.50,.62))
def pizza(c):
    p=[(-118,-88),(118,-88),(0,138)];poly(c,p,(1,1,1),44);poly(c,p,(1,.82,.36),18)
    line(c,[(-116,-94),(116,-94)],(.84,.56,.28),40)
    for x,y in((-46,-38),(40,-28),(-4,34)): ell(c,x,y,26,26,(.86,.28,.24));ell(c,x-6,y-7,8,6,(.95,.48,.42))
    for x,y in((2,-46),(-24,8),(30,26),(2,84)): ell(c,x,y,9,6,(.34,.62,.30),.6)
def book(c):
    p=corners('rectangle',118);poly(c,p,(1,1,1),40);rrect(c,-84,-138,176,282,10,(1,.98,.92));rrect(c,-90,-142,174,276,10,(.58,.36,.76));rrect(c,-90,-142,30,276,8,(.46,.27,.64))
    star(c,12,-42,40,0)
    for y in(48,76): rrect(c,-36,y,96,12,6,(.90,.82,.97))
# achtergronden
def hillpath(x): return 870-430*(1-ease((x+100)/700))
def flowers(c,seed,y0,y1,n,cols):
    r=np.random.default_rng(seed)
    for i in range(n):
        x,y=r.uniform(40,1880),r.uniform(y0,y1)
        for k in range(5): ell(c,x+10*cos(k*2*pi/5),y+10*sin(k*2*pi/5),7,7,cols[i%len(cols)])
        ell(c,x,y,6,6,(1,.85,.3))
def b_intro(c):
    grad(c,(.80,.94,.90),(.97,.99,.90));r=np.random.default_rng(6)
    for i in range(26):
        x,y=70+(i%9)*225+r.uniform(-30,30),70+(i//9)*240+r.uniform(-30,30);k=list(CO)[i%5]
        c.save();c.translate(x,y);c.rotate(r.uniform(-.4,.4));poly(c,pts(k,36),(.70,.89,.84),6);c.restore()
    c.set_source_rgb(.93,.80,.62);c.rectangle(0,850,W,230);c.fill();rrect(c,-10,835,1940,26,4,(1,1,1))
    for i in range(6): c.set_source_rgb(.88,.74,.56);c.rectangle(0,880+i*38,W,4);c.fill()
def b_circle(c):
    grad(c,(.42,.76,.96),(.90,.97,.92));ell(c,1500,1000,900,330,(.62,.84,.52));ell(c,900,1040,900,260,(.54,.79,.47))
    poly(c,[(-20,1100)]+[(x,hillpath(x)) for x in range(-20,1940,20)]+[(1940,1100)],(.44,.72,.38));line(c,[(x,hillpath(x)+14) for x in range(-20,1960,20)],(.90,.80,.58),34)
    flowers(c,12,985,1060,16,[(1,1,1),(1,.70,.45),(.95,.75,1)])
def b_square(c):
    grad(c,(.36,.34,.62),(.98,.70,.56));r=np.random.default_rng(2)
    for i in range(22): x,y=r.uniform(720,1900),r.uniform(20,330);ell(c,x,y,4,4,(1,.96,.80))
    for x,w,h,k in((1000,210,260,(.52,.42,.66)),(1230,230,340,(.60,.46,.64)),(1480,220,290,(.50,.40,.62)),(1720,260,370,(.58,.44,.62))):
        rrect(c,x-w/2,880-h,w,h+10,6,k);poly(c,[(x-w/2-14,880-h),(x+w/2+14,880-h),(x,780-h)],dark(k,.8),14)
        for a in(-1,1):
            for b in range(2): rrect(c,x+a*w*.24-24,880-h+45+b*95,48,48,5,(1,.86,.50))
    c.set_source_rgb(.62,.60,.70);c.rectangle(0,870,W,210);c.fill();c.set_source_rgb(.72,.70,.78);c.rectangle(0,870,W,22);c.fill()
    for y in range(3):
        for x in range(14): rrect(c,x*150-(y%2)*75,905+y*60,136,46,14,(.67,.65,.75))
    rrect(c,70,120,720-0,760,10,(.98,.86,.70));
    for y in range(6):
        for x in range(3): rrect(c,100+x*250+(y%2)*70,210+y*110,60,26,6,(.94,.79,.62))
    poly(c,[(30,130),(830,130),(740,-60),(120,-60)],(.74,.36,.34),20)
    rrect(c,212,672,436,30,8,(.74,.50,.36));
WX,WY,WS=430,440,360   # raam
def b_sea(c):
    grad(c,(.50,.84,.96),(1,.95,.84),560);g=C.LinearGradient(0,540,0,1080);g.add_color_stop_rgb(0,.30,.72,.88);g.add_color_stop_rgb(1,.12,.48,.76);c.set_source(g);c.rectangle(0,540,W,540);c.fill()
    ell(c,300,545,190,38,(.50,.74,.50));ell(c,1850,1010,640,250,(1,1,1));ell(c,1860,1020,630,245,(.98,.88,.64))
    r=np.random.default_rng(3)
    for i in range(18): ell(c,r.uniform(1400,1900),r.uniform(900,1060),6,4,(.90,.77,.52))
    ell(c,1830,1000,34,12,(.96,.62,.52));star(c,1835,985,26,.3)
def b_library(c):
    grad(c,(.95,.86,.74),(.98,.92,.82));r=np.random.default_rng(5);BK=[(.80,.36,.34),(.28,.52,.76),(.90,.68,.30),(.52,.40,.70),(.36,.62,.54),(.88,.52,.42)]
    for x0,w in((-40,240),(660,1300)):
        rrect(c,x0,90,w,770,10,(.58,.38,.26))
        for j in range(4):
            y=115+j*185;rrect(c,x0+18,y,w-36,160,4,(.44,.28,.20));x=x0+26
            while x<x0+w-70:
                bw=r.integers(28,46);bh=r.integers(100,146);rrect(c,x,y+160-bh,bw,bh,4,BK[r.integers(6)]);rrect(c,x+5,y+160-bh+18,bw-10,8,3,(1,.95,.82));x+=bw+3
    c.set_source_rgba(.98,.93,.84,.30);c.rectangle(660,90,1300,770);c.fill()
    c.set_source_rgb(.72,.50,.36);c.rectangle(0,850,W,230);c.fill();rrect(c,-10,842,1940,20,4,(.50,.33,.24));ell(c,1000,985,900,85,(.62,.32,.40));ell(c,1000,982,850,68,(.78,.46,.52))
DX,DW,DT,DB=430,340,262,850  # deur
def b_wind(c):
    grad(c,(.60,.78,.98),(1,.90,.86));ell(c,400,1130,1000,350,(.93,.80,.48));ell(c,1500,1140,1000,370,(.88,.72,.40));c.set_source_rgb(.80,.68,.38);c.rectangle(0,930,W,150);c.fill();ell(c,960,935,1300,45,(.80,.68,.38))
    for x,y,s in((140,800,1.),(1180,800,.8)):
        rrect(c,x-14*s,y,28*s,130*s,6,(.52,.36,.28));ell(c,x,y-60*s,95*s,105*s,(.92,.52,.30));ell(c,x-25*s,y-90*s,50*s,45*s,(.97,.64,.36))
    r=np.random.default_rng(9)
    for i in range(40): x=r.uniform(0,W);y=r.uniform(985,1070);line(c,[(x,y),(x+14,y-30)],(.70,.58,.30),6)
PX=[250,660,1070]
def b_quiz(c):
    grad(c,(.40,.28,.62),(.62,.44,.80))
    for i in range(16): c.set_source_rgba(1,1,1,.05 if i%2 else 0);c.rectangle(i*120,0,120,860);c.fill()
    for i in range(13): ell(c,i*160,0,95,78,(.88,.36,.46));ell(c,i*160,-12,80,66,(.95,.46,.54))
    c.set_source_rgb(.90,.68,.44);c.rectangle(0,850,W,230);c.fill();c.set_source_rgb(.98,.80,.56);c.rectangle(0,850,W,18);c.fill()
    for x in PX: rrect(c,x-165,790,330,150,16,(.98,.94,.86));rrect(c,x-165,790,330,30,14,(1,.82,.36))
def b_train(c):
    grad(c,(.58,.82,.98),(.95,.98,1))
    for x,h,w in((200,420,360),(620,340,330),(1080,470,420),(1600,390,400)):
        poly(c,[(x-w,830),(x,830-h),(x+w,830)],(.66,.74,.90),20);poly(c,[(x-w*.24,830-h*.76),(x,830-h),(x+w*.24,830-h*.76),(x+w*.08,830-h*.70),(x-w*.06,830-h*.78)],(1,1,1),14)
    ell(c,500,1040,1100,280,(.72,.87,.62));ell(c,1500,1040,1000,300,(.64,.82,.54));c.set_source_rgb(.54,.76,.44);c.rectangle(0,850,W,230);c.fill()
BGN=dict(intro=grab(b_intro),circle=grab(b_circle),square=grab(b_square),triangle=grab(b_sea),rectangle=grab(b_library),heart=grab(b_wind),quiz=grab(b_quiz),trein=grab(b_train));BGN['dag']=BGN['trein']
def scroll(t): u=max(0,t-Q['rijden']);return 130*u*u if u<1 else 130+260*(u-1)
def train(c,t):
    s=scroll(t)
    for i in range(9):
        x=(i*280+s*.7)%2520-250;z=.8+.15*(i%3)
        rrect(c,x-13*z,790,26*z,90*z,5,(.55,.39,.30))
        ell(c,x,755,80*z,92*z,[(.36,.66,.42),(.44,.72,.44),(.30,.60,.46)][i%3])
    c.set_source_rgb(.78,.70,.58);c.rectangle(0,905,W,60);c.fill()
    for i in range(24): x=(i*90+s)%2160-120;rrect(c,x,915,46,38,5,(.55,.40,.30))
    rrect(c,-10,903,1940,12,3,(.52,.55,.62))
    for i in range(16): x=(i*150+s*1.0)%2400-200;y=1000+(i*37)%60;[ell(c,x+10*cos(k*1.257),y+10*sin(k*1.257),7,7,[(1,1,1),(1,.72,.80),(1,.88,.5)][i%3]) for k in range(5)];ell(c,x,y,6,6,(1,.8,.25))
    run=t>Q['rijden'];b=4*sin(t*14) if run else 0
    def dy(k,d=.6): u=(t-Q[k])/d;return None if u<0 else -900*(1-ease(u))
    if run:
        for i in range(6):
            q=((t-Q['rijden'])*.45+i/6)%1
            if t-Q['rijden']>q/.45: c.set_source_rgba(1,1,1,.9*(1-q));c.new_path();c.arc(452+330*q,375-150*q+10*sin(i+4*q),22+46*q,0,2*pi);c.fill()
    y=dy('b_tri')
    if y is not None: c.save();c.translate(452,512+y+b);poly(c,[(0,-108),(92,92),(-92,92)],CO['triangle'],18);c.restore()
    y=dy('b_square')
    if y is not None:
        c.save();c.translate(958,482+y+b);poly(c,corners('square',140),CO['square'],20);c.restore();shp(c,'square',958,482+y+b,140,t,.5 if t>Q['trein'] and sin(t*7)>0 else 0,legs=0)
    y=dy('b_rect')
    if y is not None: rrect(c,325,612+y+b,765,200,18,dark(CO['rectangle'],.86));rrect(c,335,622+y+b,745,180,14,CO['rectangle'])
    for i in range(3):
        u=t-Q[f'b_c{i}']
        if u>0:
            c.save();c.translate(440+268*i,822);z=back_out(u/.4);c.scale(z,z);c.rotate(-s/85);ell(c,0,0,86,86,dark(CO['circle'],.82));ell(c,0,0,72,72,CO['circle'])
            for k in range(3): line(c,[(58*cos(k*pi/3),58*sin(k*pi/3)),(-58*cos(k*pi/3),-58*sin(k*pi/3))],(1,.72,.66),9)
            c.restore();text(c,str(i+1),440+268*i,700,95,(.45,.30,.70),z*min(1,max(.001,(Q['b_heart']-t)/.2)),10) if t<Q['b_heart'] else None
    y=dy('b_heart')
    if y is not None: shp(c,'heart',574,694+y+b,66*(1+.05*sin(t*5)),t,legs=0,face=0)
def frame(t,fi):
    a0=0
    for n,e in SEC:
        if t<e or n=='dag': break
        a0=e
    s,c=start(BGN[n]);ooki.SH[0]=dict(intro=(.86,.72,.54),circle=(.36,.63,.32),square=(.52,.50,.62),triangle=(.88,.76,.52),rectangle=(.64,.34,.42),heart=(.68,.57,.30),quiz=(.80,.58,.36)).get(n,(.45,.66,.36))
    hop=0;flap=.12+.08*sin(2*pi*t);oy=750;m=mouth[min(fi,len(mouth)-1)]
    if n in CO:
        cu=Q[n];u=t-cu;ti=Q[n+'_in'];w=t-ti;happy=1 if 0<u<2.2 else 0;hp=40*abs(sin(2*pi*u*.9)) if happy else 0;wv=1 if happy else .25
        if happy: hop,flap=cheer(t,.7)
        if t>Q[n+'_q'] and u<0: flap=.5+.12*sin(t*7)
        q=t-Q[n+'_q']+.35
        if n+'_t' in Q and 0<t-Q[n+'_t']<4.2: flap=.6+.2*sin(t*4)
    if n=='intro':
        for i,k in enumerate(CO):
            z=back_out((t-3.0-.35*i)/.45) if t>3+.35*i else 0
            shp(c,k,150+245*i,730+(-12 if k=='rectangle' else 0),104,t,.5 if sin(t*6+i)>.4 else 0,z=z,wave=1,hop=30*abs(sin(pi*t+i*.6)))
        z=back_out((t-Q['titel'])/.5) if t>Q['titel'] else .001;text(c,'Shapes',740,210,230,(.55,.34,.78),z+.001);text(c,'with Ooki!',740,440,150,(.93,.36,.42),(back_out((t-Q['titel']-.5)/.5) if t>Q['titel']+.5 else 0)+.001)
        if t<2.7 or t>4.6: hop,flap=cheer(t,.6)
    elif n=='circle':
        clouds(c,t);sun(c,t);p=ease(w/2.3) if w>0 else 0;x=-260+960*p;R=190
        pop_(c,wheel,285,hillpath(285)-140,t-Q['circle_a'],t,t*.8);pop_(c,cookie,1130,700,t-Q['circle_b'],t)
        if w>0:
            lg=ease((w-2.3)/.3);y=hillpath(x)-R-6-40*lg;shp(c,'circle',x,y,R,t,.6 if happy and sin(t*12)>0 else 0,rot=-960*(1-p)/R*1.0 if p<1 else 0,legs=lg>.3,wave=wv,hop=hp)
            trace(c,'circle',700,hillpath(700)-R-46,238,t,Q['circle_t'])
    elif n=='square':
        op=ease((t-(Q['square_in']-1.3))/.8);h=WS/2
        rrect(c,WX-h-24,WY-h-24,WS+48,WS+48,8,(1,.97,.90));c.set_source_rgb(1,.88,.52);c.rectangle(WX-h,WY-h,WS,WS);c.fill()
        jmp=ease(u/.8) if u>0 else 0;x=WX+(860-WX)*jmp;y=WY+(660-WY)*jmp-190*sin(pi*jmp);r=150+20*jmp
        if u<.15 and w>-.3:
            c.save();c.new_path();c.rectangle(WX-h,WY-h,WS,WS);c.clip();shp(c,'square',WX,WY+330*(1-back_out((w+.3)/.5)),r,t,legs=0);c.restore()
        for i in range(7): xx=250+i*60;ell(c,xx,656,28,22,(.38,.64,.38));ell(c,xx,646,14,14,[(1,.55,.62),(1,.85,.4),(1,1,1)][i%3])
        for j in(-1,1):   # luiken
            wd=h*(1-op)+op*70;x0=WX+j*h;x1=x0-j*wd if op<.5 else x0+j*wd*(op*2-1)
            if op<.5: x1=x0-j*h*(1-2*op)
            a,b=min(x0,x1),max(x0,x1)
            if b-a>3: rrect(c,a,WY-h,b-a,WS,3,(.40,.62,.58)); [rrect(c,a+(b-a)*.14,WY-h+22+k*54,(b-a)*.72,34,3,(.50,.72,.67)) for k in range(6)]
        if u>=.15:
            shp(c,'square',x,y,r,t,.6 if happy and sin(t*12)>0 else 0,wave=wv,hop=hp if u>.8 else 0,sh=u>.7)
            if t<Q['square_a']:
                for i in range(4): side(c,'square',860,660,190,i,GOLD,str(i+1),t-Q[f'square_n{i}'])
        pop_(c,picture,1225,410,t-Q['square_a'],t);pop_(c,pillow,1225,790,t-Q['square_b'],t)
    elif n=='triangle':
        clouds(c,t)
        for i in range(26):
            xx=(i*211+t*22*(1+i%2))%2100-90;yy=590+(i*71)%440
            if xx<1330: c.new_path();c.arc(xx,yy+34,44,pi*1.25,pi*1.75);c.set_source_rgb(.62,.88,.95);c.set_line_width(6);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
        p=ease((w+2.2)/3.8);x=-420+1040*p;y=585+8*sin(1.7*t);rk=.03*sin(1.7*t+1) if u<3.5 or t>Q['triangle_a'] else 0
        c.save();c.translate(x,y);c.rotate(rk);line(c,[(0,-190),(0,290)],(.56,.38,.26),20)
        poly(c,[(-270,235),(270,235),(180,345),(-180,345)],(.80,.40,.30),24);line(c,[(-268,250),(268,250)],(1,.95,.86),18);c.restore()
        c.save();c.translate(x,y);c.rotate(rk);shp(c,'triangle',0,0,200,t,.6 if happy and sin(t*12)>0 else 0,legs=0);c.restore()
        if t<Q['triangle_a']:
            for i in range(3): side(c,'triangle',x,y,222,i,(.98,.40,.55),str(i+1),t-Q[f'triangle_n{i}'])
        c.set_source_rgba(.62,.88,.95,.9);c.new_path();c.move_to(x-330,y+365)
        for i in range(12): c.line_to(x-330+60*i,y+(330 if i%2 else 358))
        c.line_to(x+330,y+372);c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(14);c.fill()
        pop_(c,hat,1130,400,t-Q['triangle_a'],t);pop_(c,pizza,1130,745,t-Q['triangle_b'],t)
    elif n=='rectangle':
        op=ease((t-(ti-1.0))/.8);h=DW/2;sk=5*sin(t*45) if any(0<t-(Q['rectangle_in']-3.35+.28*i)<.12 for i in range(3)) else 0
        if t>Q['rectangle_a'] and t<Q['rectangle_b']+.0: g=8+8*abs(sin(5*t));rrect(c,DX-h-26-g,DT-26-g,DW+52+2*g,DB-DT+26+g,10,GOLD)
        rrect(c,DX-h-24,DT-24,DW+48,DB-DT+24,6,(1,.96,.88));c.set_source_rgb(.99,.86,.56);c.rectangle(DX-h,DT,DW,DB-DT);c.fill()
        jmp=ease(u/.8) if u>0 else 0;x=DX+(880-DX)*jmp;y=632+28*jmp-120*sin(pi*jmp);r=165+10*jmp
        if u<=.1 and w>-1: shp(c,'rectangle',DX+16,632,r,t,wave=.5)
        dw=DW*(1-op)+46*op if True else 0
        if t>Q['rectangle_a']-.8: v=ease((t-Q['rectangle_a']+.8)/.6);dw=46+(DW-46)*v
        c.save();c.translate(DX-h+sk,0);k=dw/DW;c.scale(k,1);c.set_source_rgb(.36,.62,.72);c.rectangle(0,DT,DW,DB-DT);c.fill()
        for yy,hh in((DT+36,230),(DT+300,250)): rrect(c,44,yy,DW-88,hh,8,(.46,.72,.80))
        ell(c,DW-34,DT+300,16,16,(1,.82,.36));c.restore()
        if u>.1:
            shp(c,'rectangle',x,y,r,t,.6 if happy and sin(t*12)>0 else 0,wave=wv,hop=hp if u>.8 else 0,sh=u>.7)
            if t<Q['rectangle_a']:
                for i in(1,3): side(c,'rectangle',880,660,198,i,GOLD,'',t-Q['rectangle_n0'])
                for i in(0,2): side(c,'rectangle',880,660,198,i,(.98,.45,.58),'',t-Q['rectangle_n1'])
        pop_(c,book,1200,640,t-Q['rectangle_b'],t)
    elif n=='heart':
        clouds(c,t*3)
        for i in range(12):
            xx=(i*197+t*170)%2200-140;yy=430+(i*83)%520+40*sin(t*1.6+i);ell(c,xx,yy,17,9,[(.93,.50,.28),(.98,.72,.32),(.85,.40,.32)][i%3],t*2+i)
        p=back_out((w+2.4)/1.8) if w>-2.4 else 0;st=t>cu+2.2;amp=1 if not st else .25
        x=640+70*amp*sin(1.3*t);y=560-(1-min(1,p))*900+26*amp*sin(2.1*t);R=180
        if Q['heart_t']-1.5<t<Q['heart_t']+4.6: x,y=640,560
        else:
            for tt in(Q['heart_t']-1.5,Q['heart_t']+4.6):
                v=ease(abs(t-tt)/.8);x=640+(x-640)*v;y=560+(y-560)*v
        c.set_source_rgb(1,1,1);c.set_line_width(5);c.new_path();c.move_to(x,y+R*.95);c.curve_to(x+140,y+390,1150,960,1440,800-hop);c.stroke()
        tail=[(x-14*i*.9+22*sin(t*3+i*.7),y+R*1.05+i*24) for i in range(10)];line(c,tail,(.98,.70,.30),8)
        for i in(3,6,9): a,b=tail[i];poly(c,[(a-26,b-13),(a-26,b+13),(a+26,b-13),(a+26,b+13)],[(.40,.66,.95),(1,.82,.3),(.55,.80,.5)][i//3-1],8)
        shp(c,'heart',x,y,R,t,.6 if happy and sin(t*12)>0 else 0,rot=.07*amp*sin(1.7*t) if not(Q['heart_t']-1.5<t<Q['heart_t']+4.6) else 0,legs=0)
        trace(c,'heart',640,560,228,t,Q['heart_t'])
        if t>Q['heart_a']:
            for i in range(9):
                q=((t-Q['heart_a'])*.32+i/9)%1
                if t-Q['heart_a']>q/.32: shp(c,'heart',1330+65*i+20*sin(4*q+i) if i>4 else 200+230*i+20*sin(4*q+i),900-640*q,30*min(1,q*6,(1-q)*5)+.5,t,legs=0,face=0)
        if t>Q['hug']-2: flap=-.12+.05*sin(3*t);hop=14*abs(sin(pi*t))
    if n in CO:
        X=dict(circle=700,square=1200,triangle=620,rectangle=1040,heart=640)[n];Y=150 if n=='square' else 165;tr=Q.get(n+'_t')
        word(c,'?',Q[n+'_q']-.2,cu-.05,t,X,Y,230,TX[n]);S=170 if n=='rectangle' else 195
        if n in('square','rectangle','triangle'): word(c,n,cu+.2,Q[n+'_n0']-.05,t,X,Y,S,TX[n]);word(c,n,Q[n+'_a']-.2,e+1,t,X,Y,S,TX[n])
        else: word(c,n,cu+.2,e+1,t,X,Y if n=='circle' else 165,S,TX[n])
    if n=='quiz':
        if t<QZ[0][2]-.15: word(c,'Shape game!',a0+.6,QZ[0][2]-.15,t,660,330,170,(1,.80,.25))
        for i,(k,row,a,b,z0) in enumerate(QZ):
            z1=QZ[i+1][2] if i<4 else 999
            if a-.1<=t<z1-.1:
                an=t>=b
                for j,kk in enumerate(row):
                    z=back_out((t-a+.1-.12*j)/.4) if t>a-.1+.12*j else 0;hit=an and kk==k;tt=t-b
                    if an and not hit: z*=1-.18*ease(tt/.3)
                    dk='wide' if kk=='rectangle' and j!=0 else kk
                    bt=dict(circle=1,square=.88,triangle=.80,rectangle=1.12,wide=.70,heart=1.06)[dk]*122+34
                    if hit:
                        c.save();c.translate(PX[j],790-bt);
                        for g in range(12): an_=g*pi/6+t*.5;sin(an_)<.6 and line(c,[(178*cos(an_),178*sin(an_)),(215*cos(an_),215*sin(an_))],GOLD,13)
                        c.restore()
                    shp(c,dk,PX[j],790-bt*z,122*(1.06 if hit else 1),t,.6 if hit and sin(t*12)>0 else 0,z=z,wave=1 if hit else .1,hop=55*abs(sin(2*pi*tt)) if hit else 0,sh=0)
                word(c,k+(' ?' if not an else '!'),a+.3 if not an else b,b if not an else z1-.1,t,660,250,175,(1,1,1) if False else TX[k])
                if an: hop,flap=cheer(t,.8)
                elif t>a+1: flap=.55+.12*sin(t*7)
    if n in('trein','dag'):
        clouds(c,t-150);train(c,t)
        word(c,'?',Q['b_heart']+1.6,Q['trein']-.05,t,640,170,230,(.55,.34,.78));word(c,'train!',Q['trein']+.1,Q['rijden']+1.4,t,640,175,210,(.55,.34,.78))
        word(c,'Choo, choo!',Q['rijden']+1.5,ST['dag']+.3,t,640,175,185,(.93,.36,.42))
        if t>Q['trein']-.0:
            v=ease((t-Q['trein'])/1.2);oy=750-60*v;hop=0
        if t>Q['trein']: flap=.5+.25*sin(t*7)
        if n=='dag':
            word(c,'Great job!',ST['dag']+.5,Q['dag']-.1,t,640,175,195,CO['rectangle']);word(c,'Bye bye!',Q['dag'],DUR+1,t,640,175,215,(.55,.34,.78));_,flap=cheer(t)
    wag=n in('trein','dag') and t>Q['trein']
    owl(c,1590,oy+(4*sin(t*14) if t>Q['rijden'] and wag else 0),t,1.12,hop,flap,m)
    if wag:   # wagentje waar Ooki in staat
        v=ease((t-Q['trein'])/1.2);x=1590+520*(1-v);bb=4*sin(t*14) if t>Q['rijden'] else 0
        line(c,[(1100,800),(x-190,800)],(.45,.45,.52),16) if v>.98 else None
        rrect(c,x-225,790+bb,450,138,24,(.85,.50,.20));rrect(c,x-212,800+bb,424,115,18,(.98,.66,.30))
        for i in range(5): star(c,x-150+75*i,856+bb,22,0)
    if n=='dag': confetti(c,t-ST['dag'])
    iris(c,t,CUTS);s.flush();return s
def thumb():
    s,c=start(BGN['intro']);ooki.SH[0]=(.86,.72,.54)
    text(c,'Learn Shapes!',960,185,225,(.55,.34,.78),1,24)
    for k,x,y,r in(('circle',250,520,160),('heart',1000,515,155),('triangle',630,560,165),('square',420,868,112),('wide',850,880,108)): shp(c,k,x,y,r,.6,.8,wave=.8,sh=y>700)
    owl(c,1540,725,1,1.38,0,.9,.5);s.flush();import cv2;cv2.imwrite('thumb.png',cv2.resize(pixels(s),(1280,720),interpolation=cv2.INTER_AREA))
if __name__=='__main__':
    if sys.argv[1]=='s': stills(frame,[eval(a,dict(Q,ST=ST,QZ=QZ,DUR=DUR)) for a in sys.argv[3:]],sys.argv[2])
    elif sys.argv[1]=='thumb': thumb()
    else: render(frame,DUR,'audio.wav',sys.argv[1])
