"""Lieve dieren om te tekenen: koe, hond, kat, schaap, kikker. (x,y)=midden, voeten op y+200*s. m=mond 0-1."""
from ooki import *
def _arc(c,x,y,r,a,b,w=7,col=INK): c.new_path();c.arc(x,y,r,a,b);c.set_source_rgb(*col);c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def poly(c,p,col,w=16): c.new_path();[c.line_to(*q) for q in p];c.close_path();c.set_source_rgb(*col);c.set_line_join(C.LINE_JOIN_ROUND);c.set_line_width(w);c.fill_preserve();c.stroke()
def line(c,p,col,w): c.new_path();c.move_to(*p[0]);c.curve_to(*p[1],*p[2],*p[3]);c.set_source_rgb(*col);c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def eyes(c,dx,y,r,t,sleep=0,ph=0):
    b=(t+ph)%3.7;b=max(.1,abs(b-.09)/.09) if b<.18 else 1
    for k in(-1,1):
        if sleep: _arc(c,k*dx,y,r*.8,.25,pi-.25,6)
        else:
            ell(c,k*dx,y,r,r*1.2*b,INK)
            if b>.6: ell(c,k*dx+r*.32,y-r*.45,r*.36,r*.36,(1,1,1));ell(c,k*dx-r*.3,y+r*.4,r*.17,r*.17,(1,1,1))
def mouth_(c,y,w,m,smile=1):
    if m>.12: ell(c,0,y+m*w*.45,w*(.55+.1*m),w*.65*m,(.62,.20,.28));ell(c,0,y+m*w*.75,w*.32,w*.28*m,(1,.55,.60))
    elif smile: _arc(c,-w*.36,y-w*.12,w*.36,.15,pi-.3,6);_arc(c,w*.36,y-w*.12,w*.36,.3,pi-.15,6)
def animal(c,k,x,y,s,t,m=0,hop=0,sleep=0,sh=(.40,.65,.34),face=1,rot=0):
    if sh: ell(c,x,y+198*s,(135-hop*.2)*s,18*s,sh)
    c.save();c.translate(x,y-hop);c.translate(0,190*s);q=.016*sin(2*pi*t*(.4 if sleep else .8)+x);c.rotate(rot);c.scale(s*(1-q),s*(1+q));c.translate(0,-190)
    globals()['_'+k](c,t,min(1,m),sleep,face);c.restore()
def _cow(c,t,m,sl,f):
    W_=(1,.99,.96);B=(.36,.28,.30);P=(1,.74,.76)
    line(c,[(120,60),(190,60),(180,-10+20*sin(t*3)),(215,-30+25*sin(t*3))],W_,14);ell(c,215,-32+25*sin(t*3),18,24,B)
    for a in(-85,-35,35,85): ell(c,a,150,27,48,W_);ell(c,a,186,28,15,B)
    ell(c,0,70,150,105,W_);ell(c,-85,45,45,38,B,.4);ell(c,95,95,38,42,B);ell(c,75,20,26,20,B)
    for a in(-1,1):
        line(c,[(a*48,-165),(a*62,-200),(a*78,-205),(a*70,-232)],(.88,.70,.44),22)
        ell(c,a*128,-122,46,25,W_ if a<0 else B,a*.35);ell(c,a*126,-119,28,13,P,a*.35)
    ell(c,0,-85,108,108,W_);c.save();c.new_path();c.save();c.translate(0,-85);c.scale(108,108);c.arc(0,0,1,0,2*pi);c.restore();c.clip();ell(c,62,-115,62,68,B,-.2);c.restore()
    ell(c,46,-100,31,36,W_);eyes(c,46,-98,17,t,sl)
    ell(c,0,-22,88,52,P)
    for a in(-1,1): ell(c,a*32,-38,9,12,(.80,.45,.50))
    mouth_(c,-10,44,m)
    line(c,[(-62,38),(-20,58),(20,58),(62,38)],(.86,.30,.30),13);ell(c,0,72,25,27,(1,.80,.25));ell(c,0,86,7,7,INK)
def _dog(c,t,m,sl,f):
    A=(.93,.72,.45);D=(.60,.38,.24);L=(1,.93,.82)
    c.save();c.translate(105,95);c.rotate(.5+.45*sin(t*11));ell(c,0,-50,17,62,D);c.restore()
    ell(c,0,85,108,108,A);ell(c,0,100,66,78,L)
    for a in(-1,1): ell(c,a*82,160,46,32,A);ell(c,a*46,176,36,20,L)
    ell(c,0,-75,122,110,A);ell(c,58,-98,46,50,D,.2)
    for a in(-1,1): ell(c,a*122,-62,36,84,D,-a*.22)
    ell(c,48,-90,28,32,A);eyes(c,48,-88,18,t,sl,1)
    ell(c,0,-30,62,46,L);mouth_(c,-22,44,m);ell(c,0,-52,23,16,INK);ell(c,-6,-57,6,4,(1,1,1))
    for a in(-1,1): ell(c,a*88,-42,19,12,(1,.60,.55))
    line(c,[(-72,32),(-30,56),(30,56),(72,32)],(.25,.55,.90),18);ell(c,0,64,18,18,(1,.82,.25))
def _cat(c,t,m,sl,f):
    A=(.62,.66,.78);D=(.47,.51,.65);L=(.97,.97,1);P=(1,.70,.76)
    line(c,[(80,150),(200,160),(150+15*sin(t*2),40),(195+22*sin(t*2),-10)],A,34)
    ell(c,0,85,100,108,A);ell(c,0,90,56,70,L)
    for a in(-1,1): ell(c,a*44,174,38,21,L)
    for a in(-1,1): poly(c,[(a*108,-110),(a*98,-200),(a*34,-160)],A,22);poly(c,[(a*92,-128),(a*88,-178),(a*52,-154)],P,6)
    ell(c,0,-75,122,102,A)
    for a in(-24,0,24): ell(c,a,-152+abs(a)*.25,7,22,D,a*.008)
    eyes(c,50,-85,20,t,sl,2);ell(c,0,-38,44,30,L);poly(c,[(-9,-54),(9,-54),(0,-44)],P,7);mouth_(c,-28,34,m)
    for a in(-1,1):
        ell(c,a*84,-46,18,11,P)
        for j in(-1,0,1): line(c,[(a*62,-38+j*9),(a*90,-38+j*13),(a*110,-38+j*17),(a*142,-36+j*24)],L,4)
def _sheep(c,t,m,sl,f):
    W_=(1,.98,.93);D=(.90,.87,.82);K=(.45,.38,.42)
    if f:
        for a in(-60,60): ell(c,a,162,20,40,K);ell(c,a,190,24,11,(.30,.25,.30))
    for col,g in((D,1.05),(W_,1)):
        for i in range(12): a=i*pi/6;ell(c,132*cos(a),62+88*sin(a)+(6 if col is D else 0),46*g,42*g,col)
    ell(c,0,60,140,95,W_)
    for i,(a,b) in enumerate(((-70,40),(70,60),(-40,100),(45,110),(0,125),(95,20),(-100,80))): _arc(c,a,b,17,.3,pi-.2,5,D)
    if not f: return
    c.save();c.translate(0,-70);c.scale(f,f);c.translate(0,70)
    for a in(-1,1): ell(c,a*100,-62,42,20,K,a*.45);ell(c,a*99,-60,26,10,(1,.72,.74),a*.45)
    ell(c,0,-50,82,92,K);eg=(1,1,1)
    for a in(-1,1): ell(c,a*35,-66,25,29,eg)
    if sl: eyes(c,35,-66,16,t,1)
    else: eyes(c,33,-64,15,t,0,3)
    for a,b,r in((-58,-125,34),(58,-125,34),(-24,-142,40),(24,-142,40),(0,-118,34)): ell(c,a,b,r,r*.9,W_)
    ell(c,0,-18,42,30,(.98,.80,.76));ell(c,-12,-28,5,6,K);ell(c,12,-28,5,6,K);mouth_(c,-12,30,m)
    for a in(-1,1): ell(c,a*60,-30,14,9,(1,.60,.62))
    c.restore()
def _frog(c,t,m,sl,f):
    G=(.42,.76,.36);D=(.30,.62,.30);L=(.88,.96,.66)
    for a in(-1,1): ell(c,a*112,120,52,70,D,-a*.35);ell(c,a*122,180,56,18,G);[ell(c,a*(88+j*32),188,15,10,G) for j in range(3)]
    ell(c,0,85,112,105,G);ell(c,0,100,78,82,L)
    for a in(-1,1): ell(c,a*62,150,22,46,G,a*.15);ell(c,a*62,190,32,12,G)
    for a in(-1,1): ell(c,a*66,-128,46,46,G);ell(c,a*66,-130,34,34,(1,1,1))
    ell(c,0,-50,142,92,G)
    for a in(-1,1): ell(c,a*66,-130,34,34,(1,1,1) if not sl else G)
    eyes(c,64,-128,19,t,sl,1.5)
    for a in(-1,1): ell(c,a*102,-38,21,13,(1,.66,.60));ell(c,a*14,-78,5,5,D)
    if m>.12: ell(c,0,-22,62+12*m,8+34*m,(.62,.20,.28));ell(c,0,-8+14*m,36,18*m,(1,.55,.60))
    else: line(c,[(-72,-42),(-40,-2),(40,-2),(72,-42)],INK,7)
