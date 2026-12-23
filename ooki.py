"""Ooki tekenmotor. Coordinaten 1920x1080. Tekenen met cairocffi; zie HANDLEIDING.md."""
import cairocffi as C, numpy as np, sys, subprocess, os, multiprocessing as mp
from math import sin,cos,pi,exp
W,H,F=1920,1080,30
SH=[(.40,.65,.34)]
INK=(.20,.16,.30)
def ell(c,x,y,rx,ry,col,rot=0,lw=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,2*pi);c.restore();c.set_source_rgb(*col)
    if lw: c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(lw);c.stroke()
    else: c.fill()
def text(c,s,x,y,size,col,sc=1,ol=16):
    c.save();c.translate(x,y);c.scale(sc,sc);c.select_font_face('Comic Relief',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size)
    e=c.text_extents(s);c.new_path();c.move_to(-e[2]/2-e[0],-e[3]/2-e[1]);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND)
    c.set_source_rgb(1,1,1);c.set_line_width(ol*2);c.stroke_preserve();c.set_source_rgb(*col);c.fill();c.restore()
def surf():
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);return s,C.Context(s)
def back():
    s,c=surf();g=C.LinearGradient(0,0,0,850);g.add_color_stop_rgb(0,.50,.80,.96);g.add_color_stop_rgb(1,.87,.96,.98);c.set_source(g);c.paint()
    ell(c,1500,1150,1000,430,(.66,.86,.55));ell(c,300,1200,1100,470,(.58,.81,.48))
    c.set_source_rgb(.48,.74,.40);c.rectangle(0,850,W,230);c.fill();ell(c,960,870,1300,70,(.48,.74,.40))
    r=np.random.default_rng(4)
    for i in range(16):
        x,y=r.uniform(40,1880),r.uniform(1010,1060)
        for k in range(5): ell(c,x+11*cos(k*2*pi/5),y+11*sin(k*2*pi/5),8,8,(1,1,1) if i%2 else (1,.80,.86))
        ell(c,x,y,7,7,(1,.8,.25))
    c.set_source_rgb(.56,.38,.26);c.new_path();c.move_to(235,900);c.curve_to(285,780,280,650,270,520);c.line_to(370,520);c.curve_to(360,650,360,780,410,900);c.close_path();c.fill()
    for x,y,q in [(320,300,215),(160,400,150),(480,400,150),(230,220,140),(420,225,140),(320,460,150)]: ell(c,x,y,q,q*.93,(.34,.66,.36))
    for x,y,q in [(240,200,80),(420,215,70),(140,370,70),(330,330,90)]: ell(c,x,y,q,q*.7,(.42,.73,.42))
    s.flush();return bytes(s.get_data())
BG=back()
HANG=[(165,430),(300,340),(440,300),(245,500),(490,470)]
LAND=[(600+165*i,905) for i in range(5)]
COL=[(.90,.27,.33),(.95,.52,.14),(.20,.58,.86),(.58,.36,.80),(.13,.62,.50)]
def apple(c,x,y,s,sq=0,rot=0):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(s*(1+sq),s*(1-sq))
    ell(c,-20,0,48,55,(.90,.22,.25));ell(c,20,0,48,55,(.90,.22,.25));ell(c,-32,-20,11,17,(1,.62,.60),.4)
    c.set_source_rgb(.42,.27,.18);c.set_line_width(9);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(0,-42);c.curve_to(0,-60,5,-68,10,-76);c.stroke()
    ell(c,32,-68,24,11,(.35,.70,.33),-.4);c.restore()
def back_out(u): u=min(1,max(0,u));return 1+2.7*(u-1)**3+1.7*(u-1)**2
def owl(c,x,y,t,s,hop,flap,m):
    ell(c,x,y+190*s,(140-hop*.4)*s,20*s,SH[0])
    c.save();c.translate(x,y-hop);sq=.018*sin(2*pi*t);c.translate(0,180*s);c.scale(s*(1-sq),s*(1+sq));c.translate(0,-180)
    B=(.45,.38,.78);D=(.36,.29,.67)
    for k in (-1,1):
        ell(c,k*52,178,36,16,(1,.68,.20))
        c.set_source_rgb(*D);c.new_path();c.move_to(k*140,-90);c.line_to(k*128,-232);c.line_to(k*40,-165);c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(20);c.fill_preserve();c.stroke()
    for k in (-1,1):
        c.save();c.translate(k*138,-5);c.rotate(-k*(.25+flap*1.9));ell(c,0,72,38,88,D);c.restore()
    ell(c,0,0,160,182,B);ell(c,0,72,105,98,(.93,.88,1))
    for r,n in ((48,3),(85,2)):
        for i in range(n): ell(c,(i-(n-1)/2)*52,r,13,9,(.76,.68,.94))
    bl=t%3.1; bl=max(.08,abs(bl-.09)/.09) if bl<.18 else 1
    for k in (-1,1):
        ell(c,k*62,-62,66,66,(1,1,1))
        ell(c,k*56,-58,34,34*bl,INK)
        if bl>.6: ell(c,k*56+11,-71,12,12,(1,1,1));ell(c,k*56-10,-46,6,6,(1,1,1))
        ell(c,k*112,6,24,15,(1,.62,.72))
    o=min(1,m*1.8)*26
    ell(c,0,-6+o*.75,20,12+o*.5,(.80,.28,.30));ell(c,0,-14,26,19,(1,.70,.20))
    c.restore()
EN=['one','two','three','four','five','six','seven','eight','nine','ten']
COL10=COL+[(.90,.27,.33),(.95,.52,.14),(.20,.58,.86),(.58,.36,.80),(.13,.62,.50)]
BC=[('red',(.91,.22,.26)),('blue',(.20,.50,.90)),('yellow',(1,.82,.12)),('green',(.24,.68,.34)),('orange',(.98,.55,.13)),('purple',(.58,.34,.80))]
def grab(f):
    s,c=surf();f(c);s.flush();return bytes(s.get_data())
def grad(c,a,b,h=850):
    g=C.LinearGradient(0,0,0,h);g.add_color_stop_rgb(0,*a);g.add_color_stop_rgb(1,*b);c.set_source(g);c.paint()
def pond(c):
    grad(c,(.55,.83,.97),(.92,.98,.98),620)
    ell(c,350,760,800,240,(.64,.85,.55));ell(c,1500,780,900,300,(.56,.80,.48))
    g=C.LinearGradient(0,600,0,1080);g.add_color_stop_rgb(0,.45,.78,.93);g.add_color_stop_rgb(1,.24,.58,.85);c.set_source(g);c.rectangle(0,610,W,470);c.fill()
    ell(c,1760,1010,520,300,(.80,.72,.50));ell(c,1775,1015,505,285,(.48,.74,.40))
    for x,h in((40,250),(85,310),(130,220)):
        c.set_source_rgb(.33,.60,.33);c.set_line_width(11);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(x,1080);c.curve_to(x,950,x+8,900,x+12,1080-h);c.stroke();ell(c,x+12,1080-h,15,46,(.55,.36,.22))
def fair(c):
    grad(c,(.72,.80,.98),(1,.93,.90));ell(c,500,1230,1200,400,(.70,.87,.62));ell(c,1500,1200,1000,350,(.56,.80,.50));c.set_source_rgb(.56,.80,.50);c.rectangle(0,1000,W,80);c.fill()
    r=np.random.default_rng(8)
    for i in range(14):
        x,y=r.uniform(40,1880),r.uniform(1015,1060)
        for k in range(5): ell(c,x+11*cos(k*2*pi/5),y+11*sin(k*2*pi/5),8,8,(1,1,1))
        ell(c,x,y,7,7,(1,.8,.25))
def night(c):
    grad(c,(.11,.15,.42),(.47,.63,.84));ell(c,300,1150,1000,370,(.20,.28,.42));ell(c,1500,1120,1000,330,(.16,.34,.38));c.set_source_rgb(.16,.34,.38);c.rectangle(0,960,W,120);c.fill()
    for r,q in((190,.05),(150,.07)): c.set_source_rgba(1,1,.8,q);c.new_path();c.arc(1700,190,r,0,2*pi);c.fill()
    ell(c,1700,190,115,115,(1,.94,.72));ell(c,1650,150,18,16,(.95,.86,.62));ell(c,1745,250,14,12,(.95,.86,.62))
    c.set_source_rgb(*INK);c.set_line_width(7);c.set_line_cap(C.LINE_CAP_ROUND)
    for k in(-1,1): c.new_path();c.arc(1700+k*38,185,15,.2,pi-.2);c.stroke()
    c.new_path();c.arc(1700,210,24,.4,pi-.4);c.stroke()
BGS=dict(m=BG,p=grab(pond),f=grab(fair),n=grab(night))
def clouds(c,t):
    for x0,y,q,v in((700,110,1,9),(1330,190,.8,6),(1950,330,.7,8)):
        x=(x0+v*t)%2300-150
        for a,b,r in((-70,12,45),(0,-10,65),(70,12,48),(0,25,60)): ell(c,x+a*q,y+b*q,r*q*1.1,r*q*.8,(1,1,1))
def sun(c,t):
    c.save();c.translate(1720,165);c.rotate(t*.15);c.set_source_rgb(1,.82,.30);c.set_line_width(20);c.set_line_cap(C.LINE_CAP_ROUND)
    for k in range(12): a=k*pi/6;c.move_to(118*cos(a),118*sin(a));c.line_to(145*cos(a),145*sin(a));c.stroke()
    c.restore();ell(c,1720,165,95,95,(1,.86,.36))
    for k in(-1,1): ell(c,1720+k*30,152,8,11,INK);ell(c,1720+k*54,180,13,9,(1,.70,.45))
    c.new_path();c.arc(1720,170,28,.3,pi-.3);c.set_source_rgb(*INK);c.set_line_width(7);c.stroke()
def duck(c,x,y,s,t,i):
    y+=6*sin(2*pi*t/2+i*.9)
    c.save();c.translate(x,y);c.scale(s,s);c.rotate(.04*sin(2*pi*t/2+i))
    c.set_source_rgba(1,1,1,.35);c.save();c.scale(1,.18);c.new_path();c.arc(0,290,98,0,2*pi);c.restore();c.fill()
    Y=(1,.84,.25);c.set_source_rgb(*Y);c.new_path();c.move_to(-60,-5);c.line_to(-108,-42);c.line_to(-85,30);c.close_path();c.fill()
    ell(c,0,12,88,48,Y);ell(c,48,-48,42,42,Y);ell(c,-15,8,42,24,(.97,.72,.16),-.15)
    ell(c,94,-42,24,11,(.98,.52,.14));ell(c,58,-58,8,10,INK);ell(c,61,-62,3,3,(1,1,1));ell(c,38,-38,9,6,(1,.62,.50));c.restore()
def balloon(c,x,y,r,col,t,face):
    c.save();c.translate(x,y);c.scale(r/100,r/100);c.rotate(.04*sin(t*1.7+x))
    c.set_source_rgb(.45,.42,.52);c.set_line_width(3.5);c.new_path();c.move_to(0,125);c.curve_to(18,155,-18,185,5,220);c.stroke()
    c.set_source_rgb(*[v*.85 for v in col]);c.new_path();c.move_to(0,112);c.line_to(-14,133);c.line_to(14,133);c.close_path();c.fill()
    ell(c,0,0,98,117,col);c.set_source_rgba(1,1,1,.45);c.save();c.translate(-45,-55);c.rotate(.5);c.scale(14,26);c.new_path();c.arc(0,0,1,0,2*pi);c.restore();c.fill()
    if face:
        for k in(-1,1): ell(c,k*30,-8,9,12,INK);ell(c,k*30+3,-12,3,4,(1,1,1))
        c.new_path();c.arc(0,14,22,.25,pi-.25);c.set_source_rgb(*INK);c.set_line_width(6);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    c.restore()
def star(c,x,y,r,rot):
    c.save();c.translate(x,y);c.rotate(rot);c.scale(r/60,r/60);c.new_path()
    for k in range(10): a=-pi/2+k*pi/5;q=56 if k%2==0 else 30;c.line_to(q*cos(a),q*sin(a))
    c.close_path();c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgb(1,.85,.32);c.set_line_width(16);c.fill_preserve();c.stroke()
    for k in(-1,1): ell(c,k*13,-3,5,7,INK)
    c.new_path();c.arc(0,7,10,.2,pi-.2);c.set_source_rgb(*INK);c.set_line_width(4);c.stroke();c.restore()
def num(c,k,tt,left,x,y,sz,wy,ws):
    z=back_out(tt/.35)*min(1,max(0,left/.25))
    if tt>0 and z>.01: text(c,str(k+1),x,y,sz,COL10[k],z,20);text(c,EN[k],x,wy,ws,COL10[k],z,13)

def confetti(c,a,n=70):
    for i in range(n):
        x=(i*197)%1920;y=-40-(i*167)%2300+a*(430+i%5*50)
        if a>0 and -40<y<H+40: c.save();c.translate(x+25*sin(a*3+i),y);c.rotate(a*3+i);c.set_source_rgb(*COL[i%5]);c.rectangle(-13,-8,26,16);c.fill();c.restore()
def cheer(t,v=1): return 60*abs(sin(pi*t))*v,.9+.18*sin(t*12)   # geeft (hop,flap)
def iris(c,t,cuts):
    for q in cuts:
        d=abs(t-q)
        if d<.55:
            r=max(0,d/.55)**1.5*2000;c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.set_source_rgb(.45,.38,.78);c.new_path();c.rectangle(0,0,W,H);c.new_sub_path();c.arc(1590,720,max(r,.1),0,2*pi);c.fill()
def start(bg):
    """Nieuw beeld met achtergrond (bytes uit grab()). Geeft (surface, context). HOU surface vast tot de bytes gekopieerd zijn."""
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);s.get_data()[:]=bg;s.mark_dirty();return s,C.Context(s)
def pixels(s): s.flush();return np.frombuffer(bytes(s.get_data()),np.uint8).reshape(H,W,4)[:,:,:3]
def stills(frame,times,out='sheet.png'):
    import cv2
    f=[cv2.resize(pixels(frame(t,int(t*F))),(800,450),interpolation=cv2.INTER_AREA) for t in times]
    if len(f)%2: f.append(f[-1])
    cv2.imwrite(out,np.vstack([np.hstack(f[i:i+2]) for i in range(0,len(f),2)]))
def _part(a):
    frame,x,y,o=a
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s','1920x1080','-r','30','-i','-','-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','tmp_'+o],stdin=subprocess.PIPE)
    for i in range(x,y): s=frame(i/F,i);p.stdin.write(bytes(s.get_data()))
    p.stdin.close()
    if p.wait(): raise RuntimeError(o)
    os.rename('tmp_'+o,o)
def render(frame,dur,audio,out):
    n=int(dur*F);k=mp.cpu_count();e=[n*i//k for i in range(k+1)]
    ps=[mp.get_context('fork').Process(target=_part,args=((frame,e[i],e[i+1],f'part{i}.mp4'),)) for i in range(k)]
    [p.start() for p in ps];[p.join() for p in ps]
    if any(p.exitcode for p in ps): sys.exit('render mislukt')
    open('parts.txt','w').write(''.join(f'file part{i}.mp4\n' for i in range(k)))
    subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-i','parts.txt','-i',audio,'-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-af','loudnorm=I=-16:TP=-1.5','-ar','44100','-movflags','+faststart',out],check=True)
    for i in range(k): os.remove(f'part{i}.mp4')
    os.remove('parts.txt')
