import sys,os,json; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from ooki import *
from dieren_beeld import *
from dieren_beeld import _arc
import ooki
J=json.load(open('tijden.json'));DUR=J['DUR'];EV=J['EV'];Q=J['CUE'];QZ=J['QZ'];SEC=J['SEC'];mouth=np.load('mouth.npy')
CUTS=[e for n,e in SEC[:-2]]
ORD=['cow','dog','cat','sheep','frog'];SAY=dict(cow='Moo!',dog='Woof!',cat='Meow!',sheep='Baa!',frog='Ribbit!')
TC=dict(cow=(.86,.28,.32),dog=(.20,.50,.86),cat=(.55,.34,.78),sheep=(.92,.42,.60),frog=(.16,.58,.28))
def meadow(c,sky,a,b,g,seed):
    grad(c,*sky);ell(c,1450,1130,1050,440,a);ell(c,350,1180,1150,480,b);c.set_source_rgb(*g);c.rectangle(0,850,W,230);c.fill();ell(c,960,872,1300,70,g)
def flowers(c,seed,y0,y1,n,cols):
    r=np.random.default_rng(seed)
    for i in range(n):
        x,y=r.uniform(40,1880),r.uniform(y0,y1)
        for k in range(5): ell(c,x+10*cos(k*2*pi/5),y+10*sin(k*2*pi/5),7,7,cols[i%len(cols)])
        ell(c,x,y,6,6,(1,.85,.3))
def rrect(c,x,y,w,h,r,col):
    c.new_path();c.arc(x+w-r,y+r,r,-pi/2,0);c.arc(x+w-r,y+h-r,r,0,pi/2);c.arc(x+r,y+h-r,r,pi/2,pi);c.arc(x+r,y+r,r,pi,1.5*pi);c.close_path();c.set_source_rgb(*col);c.fill()
def b_farm(c):
    meadow(c,((.98,.82,.62),(1,.96,.84)),(.78,.84,.46),(.70,.80,.42),(.60,.76,.38),1)
    for i in range(7): c.set_source_rgb(.86,.74,.34);c.set_line_width(12);c.new_path();c.arc(1560,1500,720+i*26,-2.2,-.9);c.stroke()
    for x in range(20,1920,150): rrect(c,x,742,26,130,8,(.99,.96,.90))
    for y in(772,820): rrect(c,-10,y,1940,20,6,(.99,.96,.90))
    flowers(c,5,1000,1060,14,[(1,1,1),(1,.62,.55)])
def barn(c):
    R=(.80,.27,.26);poly(c,[(180,860),(180,480),(400,290),(620,480),(620,860)],R,14)
    c.set_source_rgb(1,.97,.92);c.set_line_width(24);c.set_line_join(C.LINE_JOIN_ROUND);c.new_path();c.move_to(150,505);c.line_to(400,282);c.line_to(650,505);c.stroke()
    rrect(c,290,590,220,276,10,(1,.97,.92));rrect(c,306,606,188,260,6,(.62,.18,.20));c.set_source_rgb(1,.97,.92);c.set_line_width(13)
    for a,b in((306,494),(494,306)): c.move_to(a,606);c.line_to(b,866);c.stroke()
    ell(c,400,450,48,48,(1,.97,.92));ell(c,400,450,34,34,(.48,.30,.24))
def b_garden(c):
    meadow(c,((.45,.78,.92),(.90,.98,.94)),(.50,.80,.56),(.44,.76,.52),(.40,.72,.46),2)
    for x in(1050,1230,1410,1600,1790,1930): ell(c,x,770,130,120,(.28,.60,.40));ell(c,x-30,740,60,45,(.36,.68,.46))
    r=np.random.default_rng(7)
    for i in range(22): x,y=r.uniform(980,1900),r.uniform(690,830);ell(c,x,y,13,13,[(1,.55,.62),(1,.86,.40),(1,1,1)][i%3])
    flowers(c,8,1000,1060,12,[(1,.75,.85),(1,1,1)])
def doghouse(c,dx):
    c.save();c.translate(dx,0);rrect(c,230,520,420,350,14,(.88,.35,.30));poly(c,[(180,530),(440,320),(700,530)],(.42,.34,.62),26)
    c.new_path();c.arc(440,690,110,pi,2*pi);c.line_to(550,870);c.line_to(330,870);c.close_path();c.set_source_rgb(.36,.20,.22);c.fill()
    ell(c,440,470,30,30,(1,.95,.88));[ell(c,440+a*17,456,7,8,(.88,.35,.30)) for a in(-1,0,1)];ell(c,440,476,14,11,(.88,.35,.30));c.restore()
def b_room(c):
    grad(c,(.99,.90,.78),(1,.94,.86));
    for x in range(60,1920,120):
        for y in range(70,740,120): ell(c,x+(60 if (y//120)%2 else 0),y,9,9,(.97,.83,.70))
    c.set_source_rgb(.80,.58,.42);c.rectangle(0,800,W,280);c.fill()
    for i in range(5): c.set_source_rgb(.74,.52,.37);c.rectangle(0,800+i*62,W,5);c.fill()
    rrect(c,-10,780,1940,26,4,(1,.99,.95))
    rrect(c,80,120,400,440,20,(1,1,1));rrect(c,104,144,352,392,8,(.55,.70,.90));c.save();c.new_path();c.rectangle(104,144,352,392);c.clip();ell(c,200,560,190,80,(.94,.97,1));ell(c,380,570,170,90,(.90,.95,1));c.restore()
    rrect(c,80,535,400,60,10,(1,1,1))
    ell(c,800,960,560,95,(.55,.75,.80));ell(c,800,956,470,72,(.70,.86,.88))
    rrect(c,1180,250,20,550,6,(.60,.42,.32));poly(c,[(1130,310),(1250,310),(1225,200),(1155,200)],(1,.82,.45),14);ell(c,1190,800,70,16,(.60,.42,.32))
def basket(c,dx,front):
    c.save();c.translate(dx,0);A=(.82,.60,.34);B=(.70,.48,.26)
    if not front: ell(c,800,800,235,52,B);ell(c,800,806,205,38,(.45,.30,.20))
    else:
        c.new_path();c.move_to(565,800);c.curve_to(570,930,600,960,640,968);c.line_to(960,968);c.curve_to(1000,960,1030,930,1035,800);c.curve_to(960,868,640,868,565,800);c.close_path();c.set_source_rgb(*A);c.fill()
        for i in range(3):
            for j in range(8): ell(c,625+j*50+(12 if i%2 else -12),876+i*32,19,9,B)
        line(c,[(567,800),(640,868),(960,868),(1033,800)],B,20)
    c.restore()
def b_snow(c):
    meadow(c,((.62,.76,.92),(.93,.95,1)),(.86,.92,.99),(.90,.95,1),(.95,.98,1),3)
    for x,y,s in((150,760,1.2),(330,790,.8),(1330,745,1.0),(1840,750,1.1)):
        rrect(c,x-14*s,y,28*s,90*s,5,(.50,.36,.30))
        for k in range(3): w=(125-30*k)*s;q=y-85*s*k;poly(c,[(x-w,q+20*s),(x+w,q+20*s),(x,q-110*s)],(.32,.58,.52),12);poly(c,[(x-w*.42,q-50*s),(x+w*.42,q-50*s),(x,q-108*s)],(1,1,1),10)
def b_pond(c):
    grad(c,(.66,.88,.86),(.97,.98,.84),560);ell(c,400,640,900,170,(.52,.76,.46));ell(c,1500,640,900,200,(.44,.70,.44))
    g=C.LinearGradient(0,560,0,1080);g.add_color_stop_rgb(0,.44,.80,.80);g.add_color_stop_rgb(1,.16,.54,.66);c.set_source(g);c.rectangle(0,560,W,520);c.fill()
    ell(c,1760,1010,470,150,(.72,.62,.44));ell(c,1770,1002,450,135,(.52,.76,.46))
    for x,h in((1840,420),(1880,350),(1800,330),(20,520),(60,440)):
        line(c,[(x,1000),(x,900),(x+6,860),(x+8,1000-h)],(.36,.60,.34),11);ell(c,x+8,1000-h,14,44,(.56,.38,.24))
def pad(c,x,y,q=0):
    y+=q;ell(c,x,y+10,140,36,(.20,.50,.36));ell(c,x,y,140,36,(.36,.70,.40))
    for a in range(5): c.new_path();c.move_to(x,y);c.line_to(x+120*cos(.4+a*1.25),y+30*sin(.4+a*1.25));c.set_source_rgb(.46,.78,.48);c.set_line_width(5);c.stroke()
def b_stage(c):
    grad(c,(.98,.76,.80),(1,.95,.82));ell(c,300,1130,1000,380,(.62,.82,.66));ell(c,1600,1130,1000,400,(.56,.78,.62));c.set_source_rgb(.50,.74,.56);c.rectangle(0,900,W,180);c.fill();ell(c,960,905,1400,50,(.50,.74,.56))
    for y0,x0 in((40,0),):
        c.set_source_rgb(1,1,1);c.set_line_width(7);c.new_path();c.move_to(-20,60);c.curve_to(400,190,560,190,960,70);c.curve_to(1360,190,1520,190,1940,60);c.stroke()
    for i in range(20):
        x=40+i*98;h=960*(1 if x>960 else 0);u=(x-h)/960;y=60+4*96*u*(1-u)+12*u
        poly(c,[(x-26,y),(x+26,y),(x,y+54)],BC[i%6][1],6)
    flowers(c,11,1010,1062,14,[(1,1,1),(1,.72,.80)])
def b_hedge(c): meadow(c,((.52,.74,.96),(.94,.97,1)),(.62,.84,.60),(.56,.80,.54),(.50,.76,.46),4);flowers(c,4,1000,1062,14,[(1,1,1),(1,.85,.45)])
BGN=dict(intro=grab(b_hedge),koe=grab(b_farm),hond=grab(b_garden),kat=grab(b_room),schaap=grab(b_snow),kikker=grab(b_pond),quiz=grab(b_stage));BGN['koor']=BGN['dag']=BGN['quiz']
env={k:None for k in ORD}
import dieren
for k in ORD:
    x=abs(dieren.geluid(k));f=1470;x=x[:len(x)//f*f].reshape(-1,f).max(1);env[k]=np.minimum(1,x/x.max()*1.35)
def sing(k,t):
    for a,q,d in EV:
        if q==k and 0<=t-a<d: i=int((t-a)*F);return float(env[k][min(i,len(env[k])-1)])
    return 0
def ease(u): u=min(1,max(0,u));return u*u*(3-2*u)
def word(c,s,a,b,t,x,y,size,col):
    if a<t<b: text(c,s,x,y,size,col,back_out((t-a)/.35)*min(1,(b-t)/.2)*(1+.03*sin(6*t)),18)
def note_(c,x,y,s,col):
    ell(c,x,y,17*s,13*s,col,-.3);c.set_source_rgb(*col);c.set_line_width(6*s);c.move_to(x+14*s,y-3*s);c.line_to(x+14*s,y-58*s);c.line_to(x+36*s,y-44*s);c.stroke()
SK=dict(koe='cow',hond='dog',kat='cat',schaap='sheep',kikker='frog')
PADX=[215,510,805,1100]
def frame(t,fi):
    a0=0
    for n,e in SEC:
        if t<e or n=='dag': break
        a0=e
    s,c=start(BGN[n]);ooki.SH[0]=dict(intro=(.38,.64,.36),koe=(.48,.64,.30),hond=(.30,.60,.38),kat=(.64,.44,.32),schaap=(.80,.87,.95),kikker=(.42,.65,.38)).get(n,(.40,.64,.48));sh=ooki.SH[0]
    hop=0;flap=.12+.08*sin(2*pi*t);oy=750
    if n in('intro','koe','hond'): clouds(c,t)
    if n in SK:
        k=SK[n];cu=Q[n];e1,e2=[e[0] for e in EV if e[1]==k][:2];d1=next(e[2] for e in EV if e[1]==k);m=sing(k,t);u=t-cu;hid=u<0;shake=sin(t*38)*7 if e1<t<e1+d1 else 0
        if 0<=u<1.2 or e2<=t<e2+1: hop,flap=cheer(t,.7)
        if e2+d1+.2<t<e2+6.2: flap=.55+.12*sin(t*7)
    if n=='intro':
        for i,k in enumerate(ORD):
            pk=ease((t-1.2-.5*i)/.5);animal(c,k,170+265*i,(1010-150*pk)+(12*abs(sin(pi*t+i))),.85,t,0,sh=None)
        for i in range(12): ell(c,-20+128*i,985,120,125+(i%3)*12,(.27,.58,.36));ell(c,-50+128*i,955,52,38,(.36,.68,.44))
        for i in range(18): ell(c,20+82*i,935+(i*37)%110,13,13,[(1,.6,.68),(1,.9,.5),(1,1,1)][i%3])
        if t>Q['titel']: z=back_out((t-Q['titel'])/.5);text(c,'Animal Sounds',760,250,180,TC['cat'],z);text(c,'with Ooki!',760,470,150,TC['cow'],back_out((t-Q['titel']-.5)/.5) if t>Q['titel']+.5 else .001)
        if t<2.7 or t>5.2: hop,flap=cheer(t,.6)
    elif n=='koe':
        x=400+590*ease(u/1.0);eat=t>Q['koe_eet']-2.9;z=1.22
        if hid: line(c,[(610,700),(690,700),(690,640+25*sin(t*4)),(725,620+35*sin(t*4))],(.90,.85,.78),16);ell(c,727,618+35*sin(t*4),20,26,(.36,.28,.30))
        if not hid: animal(c,'cow',x,640,z,t,max(m,(.35+.35*sin(t*13)) if eat else 0),50*abs(sin(pi*u*2)) if 0<u<1 else 0,sh=sh)
        c.save();c.translate(shake,22);barn(c);c.restore()
        for i in range(9):
            q=i*24;line(c,[(860+q,900),(860+q,880),(855+q,870),(850+q+8*sin(t*2+i),835)],(.36,.66,.30),12)
        if eat: line(c,[(960,645),(930,655),(915,665),(900,650+8*sin(t*13))],(.36,.70,.30),10);line(c,[(975,650),(960,668),(945,678),(930,672+8*sin(t*13))],(.45,.76,.35),10)
    elif n=='hond':
        doghouse(c,shake);b0=Q['bal'];w=t-b0
        if hid: ell(c,405,858,36,20,(1,.93,.82));ell(c,475,858,36,20,(1,.93,.82))
        else:
            x=440+500*ease(u/.9);h=160*sin(pi*min(1,u/.9)) if u<.9 else 0;r=0
            if 0<w<6: h=95*abs(sin(pi*w/1.4*1))**1 if w<4.2 else 60*abs(sin(2*pi*w))
            animal(c,'dog',x,660,.6+.6*ease(u/.7),t,max(m,.5 if w>0 else 0),h,sh=sh)
        if w>-2.4:
            i=max(0,w)/1.4;p=int(i);q=i-p;L,R=1130,1330
            if w<=0: bx,by=-150+(1130+150)*ease((w+2.4)/2.2),842
            elif w<4.2: fr,to=(L,R) if p%2==0 else (R,L);bx=fr+(to-fr)*q;by=842-330*sin(pi*q)
            else: bx,by=R,842
            ell(c,bx,892,52,10,sh);ell(c,bx,by,52,52,(1,.80,.22));c.save();c.translate(bx,by);c.rotate(bx/52);ell(c,0,0,52,17,(.90,.32,.36));ell(c,0,0,14,14,(1,1,1));c.restore()
    elif n=='kat':
        r=np.random.default_rng(2)
        for i in range(24): xx,yy=r.uniform(112,448),(r.uniform(0,380)+t*28)%370;ell(c,xx,150+yy,5,5,(1,1,1))
        for a in(0,1): rrect(c,(272,104)[a],(144,335)[a],(16,352)[a],(392,16)[a],2,(1,1,1))
        sl=t>Q['slaap'];basket(c,shake,0)
        if hid: line(c,[(930+shake,810),(990,760),(960,690),(1010+20*sin(t*3),650+10*sin(t*3))],(.62,.66,.78),34)
        else: animal(c,'cat',800,900-280*back_out(u/.5)+(90*ease((t-Q['slaap'])/1.2) if sl else 0),1.15,t,m,sleep=sl,sh=None)
        basket(c,shake,1);
        if hid: ell(c,800+shake,808,190,42,(.96,.60,.66));[ell(c,690+j*55+shake,800+(j%2)*10,12,12,(1,.85,.88)) for j in range(5)]
        if sl:
            for i in range(3):
                q=((t-Q['slaap'])*.45+i/3)%1;text(c,'z',960+120*q+12*sin(4*q+i),560-250*q,50+60*q,(.45,.45,.75),min(1,q*5,(1-q)*5)+.001,8)
    elif n=='schaap':
        z=1.3;f=max(0,min(1.15,back_out(u/.45))) if u>0 else 0
        animal(c,'sheep',800+shake,(650 if not hid else 730),z,t,m,70*sin(pi*min(1,u/.6)) if 0<u<.6 else 0,sh=(.80,.87,.95),face=f)
        for i in range(70):
            v=60+i%5*18;xx=(i*173+30*sin(t*.7+i))%1920;yy=(i*97+t*v)%1130-30;ell(c,xx,yy,5+i%4*2,5+i%4*2,(1,1,1))
        if t>120: hop=30*abs(sin(pi*t))
    elif n=='kikker':
        sp=Q['spring'];ho=[max(0,min(1,(t-sp-.1-1.2*i)/.7)) for i in range(3)]
        for i in range(16):
            xx=(i*233+t*16*(1 if i%2 else -1))%1500-60;_arc(c,xx,640+(i*83)%400,40,pi*1.25,pi*1.75,6,(.70,.92,.92))
        for i,xx in enumerate(PADX):
            pr=0
            if i and 0<(w:=t-sp-.1-1.2*(i-1)-.7)<.8: pr=16*exp(-4*w)*cos(14*w)
            if i==0 and .7<u<1.5: pr=16*exp(-4*(u-.7))*cos(14*(u-.7))
            pad(c,xx,880,pr+4*sin(t*1.5+i))
        ell(c,700,1000,16,16,(1,.6,.75));[ell(c,700+24*cos(j*pi/4+t*.1),1000+13*sin(j*pi/4+t*.1),16,11,(1,.76,.86)) for j in range(8)];ell(c,700,1000,12,9,(1,.9,.5))
        if hid:
            for i in range(9):
                q=(t*(.5 if not shake else 1.1)+i/9)%1;r=10+14*q*(1+i%2*.5);c.set_source_rgba(1,1,1,.75*(1-q));c.new_path();c.arc(365+45*sin(i*2.1),860-150*q,r,0,2*pi);c.set_line_width(5);c.stroke()
        else:
            p=sum(ho);b=int(min(2,p));q=p-b;x=PADX[b]+(PADX[b+1]-PADX[b])*q;y=700-230*sin(pi*q)+4*sin(t*1.5+b)
            if u<.7: v=u/.7;x=365+(215-365)*v;y=880+(700-880)*v-330*sin(pi*v)
            if t>sp+3.5: y-=45*abs(sin(pi*(t-sp-3.5)*1.5))
            animal(c,'frog',x,y,.9,t,m,sh=None)
        if t>sp: hop,flap=cheer(t,.8)
        oy=770
    else:
        cur=None;ans=None
        for a,k,d in EV:
            if n=='quiz' and a-.2<t<a+d+3.4: cur=k
            if n=='koor' and a<=t<a+min(d,1.6 if k!='cow' else 2): cur=k
        for k,a in QZ:
            if a<=t<a+1.9: ans=k;cur=None
        for i,k in enumerate(ORD):
            x=172+256*i;h=0;z=.80;mm=0;R=0
            if n=='koor': mm=sing(k,t);h=70*mm;R=.05*sin(2*pi*t+i)
            if n=='quiz' and ans==k: h=80*abs(sin(2*pi*(t-dict(QZ)[k])));z=.92;mm=.5
            if n=='dag' or (n=='quiz' and t>QZ[-1][1]+1.9): h=45*abs(sin(pi*t+i*.6))
            if n=='quiz' and t<160.8: h=40*abs(sin(pi*t+i*.6))
            animal(c,k,x,740+(.80-z)*200,z,t,mm,h,sh=sh,rot=R)
        if n=='quiz':
            for a,k,d in EV:
                if a<t<a+d+3.1 and a>160: word(c,'?',a,a+d+3.1,t,680,340,240,TC['cat'])
            for k,a in QZ: word(c,k,a,a+1.9,t,680,325,210,TC[k])
            if ans: hop,flap=cheer(t,.8)
            elif cur: flap=.6+.1*sin(t*7)
        elif n=='koor':
            for i in range(6):
                q=(t*.3+i/6)%1;note_(c,130+230*i+25*sin(5*q+i),540-230*q,1.1*min(1,q*6,(1-q)*6)+.01,BC[(i+3)%6][1])
            for a,k,d in EV:
                if a>200: word(c,SAY[k],a,a+(1.9 if k=='cow' else 1.4),t,680,325,200,TC[k])
            word(c,'Hoo, hoo!',Q['oehoe']-1.4,Q['oehoe']+1.2,t,700,340,190,(.45,.38,.78));hop=35*abs(sin(pi*t));flap=.4+.2*sin(t*6)
        else:
            if t<Q['dag']-.1: word(c,'Great job!',224.7,Q['dag']-.1,t,700,340,190,TC['frog'])
            else: word(c,'Bye bye!',Q['dag'],DUR+1,t,700,340,215,TC['cat'])
            confetti(c,t-SEC[-2][1]);hop,flap=cheer(t)
        oy=790
    if n in SK:
        col=TC[k];tx=950 if n!='schaap' else 800;tx=dict(koe=960,hond=900,kat=800,schaap=800,kikker=700)[n];ty=175 if n!='kikker' else 300
        q=dict(koe=(400,170),hond=(440,190),kat=(800,480),schaap=(800,400),kikker=(365,430))[n]
        word(c,'?',e1+d1,cu-.05,t,*q,230,col)
        word(c,k,cu+.3,e2-.4,t,tx,ty,200,col);word(c,'Woof, woof!' if k=='dog' else SAY[k],e2-.35,e2+6.2,t,tx,ty,200 if k!='dog' else 170,col)
    owl(c,1590,oy,t,1.12,hop,flap,mouth[min(fi,len(mouth)-1)])
    iris(c,t,CUTS);s.flush();return s
def thumb():
    s,c=start(BGN['quiz']);ooki.SH[0]=sh=(.40,.64,.48)
    text(c,'Animal Sounds!',960,205,215,TC['cat'],1,24)
    for k,x,z in(('cow',290,1.15),('dog',705,1.15),('frog',1105,1.1)): animal(c,k,x,985-198*z,z,.6,.8,sh=sh)
    text(c,'Moo!',290,425,130,TC['cow'],1,14);text(c,'Woof!',705,475,125,TC['dog'],1,14);text(c,'Ribbit!',1105,510,115,TC['frog'],1,14)
    owl(c,1590,735,1,1.3,0,.9,.5);s.flush();import cv2;cv2.imwrite('thumb.png',cv2.resize(pixels(s),(1280,720),interpolation=cv2.INTER_AREA))
if __name__=='__main__':
    if sys.argv[1]=='s': stills(frame,list(map(float,sys.argv[3:])),sys.argv[2])
    elif sys.argv[1]=='thumb': thumb()
    else: render(frame,DUR,'audio.wav',sys.argv[1])
