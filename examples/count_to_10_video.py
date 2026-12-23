import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
from ooki import *
import ooki
DUR=196; mouth=np.load('mouth.npy')
SP=[(150+255*(i%5)+(60 if i>4 else 0),(130 if i<5 else 300)+(25 if i%2 else 0)) for i in range(10)]
CUTS=[40,92,144,186]
def frame(t,fi):
    seg='m' if t<40 or t>=186 else 'p' if t<92 else 'f' if t<144 else 'n'
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);s.get_data()[:]=BGS[seg];s.mark_dirty();c=C.Context(s)
    ooki.SH[0]=(.11,.26,.29) if seg=='n' else (.40,.65,.34)
    hop=0;flap=.12+.10*sin(2*pi*t);ox,oy,os_=1590,750,1.12
    def cheer(v=1): return 60*abs(sin(pi*t))*v,.9+.18*sin(t*12)
    if seg!='n': clouds(c,t);(sun(c,t) if seg!='f' else None)
    if seg=='m' and t<40:
        n=int((t-12)//4) if 12<=t<32 else -1;ph=(t-12)%4
        for i in range(5):
            ts=12.4+4*i;u=(t-ts)/.6;hx,hy=HANG[i];lx,ly=LAND[i];sq=0
            if u<0: x,y,z,r=hx,hy,.72,.05*sin(pi*t+i)+(.18*sin(t*40) if u>-.6 else 0)
            elif u<1: x=hx+(lx-hx)*u;y=hy+(ly-hy)*u-720*u*(1-u);z=.72+.40*u;r=u*2*pi
            else:
                x,y,z,r=lx,ly,1.12,0;w=t-ts-.6;sq=.22*exp(-5*w)*cos(16*w);j=t-32-i
                if 0<=j<.6: y-=110*sin(pi*j/.6)
                if t>=37: y-=45*abs(sin(2*pi*(t-37)+i*.5))
                ell(c,x,ly+58,58,11,(.40,.65,.34))
            apple(c,x,y,z,sq,r)
        if n>=0: num(c,n,ph-.5,4-ph,930,370,430,655,130)
        elif 32<=t<37: num(c,int(t-32),(t-32)%1,1,930,370,430,655,130)
        elif 37<=t<39.8: num(c,4,t-36,39.8-t,930,370,430,655,130)
        if .3<t<7.8:
            z=back_out((t-.3)/.5)*min(1,(7.8-t)/.3);text(c,'Count',850,300,185,COL[0],z);text(c,'with Ooki!',860,515,165,COL[3],z)
        if n>=0 and .5<ph<1.3: q=sin(pi*(ph-.5)/.8);hop=80*q;flap=.12+.9*q
        if 32<=t<37: q=abs(sin(pi*(t%1)));hop=35*q;flap=.2+.35*q
        if t>=37 or .5<t<3 or 4.6<t<6.6: hop,flap=cheer(.7)
    elif seg=='p':
        for i in range(26):
            x=(i*311+t*22*(1 if i%2 else -1))%2100-90;y=650+(i*97)%410
            if x>1200: continue
            c.set_source_rgba(1,1,1,.35);c.set_line_width(6);c.set_line_cap(C.LINE_CAP_ROUND);c.new_path();c.arc(x,y+30,45,pi*1.25,pi*1.75);c.stroke()
        n=int((t-44)//4) if 44<=t<84 else -1;ph=t%4
        for i in range(10):
            ts=44+4*i;u=min(1,(t-ts)/1.3)
            if u<=0: continue
            tx=(1120 if i<5 else 1190)-215*(i%5);ty=740 if i<5 else 925;e=1-(1-u)**3;x=-150+(tx+150)*e;y=ty
            if t>=84: y-=30*abs(sin(2*pi*(t-84)+i*.6))*(t<91)
            duck(c,x,y,.98,t,i)
        if n>=0: num(c,n,ph-.5,4-ph,740,265,370,505,125)
        elif t>=84: num(c,9,t-83,91.4-t,740,265,370,505,125)
        oy=745
        if n>=0 and .5<ph<1.3: q=sin(pi*(ph-.5)/.8);hop=70*q;flap=.12+.9*q
        if t>=84: hop,flap=cheer(.8)
        if 41<t<43: flap=.9+.18*sin(t*12)
    elif seg=='f':
        k=int((t-96)//7) if 96<=t<138 else -1;ph=(t-96)%7
        for i in range(6):
            ts=96+7*i;u=t-ts
            if u<0: continue
            sx,sy=150+210*(i%2),165+300*(i//2);col=BC[i][1]
            e=1-(1-min(1,u/1.1))**3;x,y,r=870,1400-1000*e,195
            if u>6: q=min(1,u-6);q=q*q*(3-2*q);x+=(sx-x)*q;y+=(sy-y)*q;r+=(78-r)*q
            y+=9*sin(t*1.8+i)
            if t>=138: y-=22*abs(sin(pi*(t-138)+i*.6))
            balloon(c,x,y,r,col,t,u>4.3)
            if 1<u<4.3: text(c,'?',x,y,210,(1,1,1),back_out((u-1)/.35),0)
        if k>=0 and ph>4.3:
            z=back_out((ph-4.3)/.35)*min(1,max(0,(6.6-ph)/.25)) if ph<6.6 else 0
            if z>.01:
                w,col=BC[k];c.push_group();text(c,w,870,905,190,col,z,16)
                c.pop_group_to_source();c.paint()
        if t>=138.4:
            z=back_out((t-138.4)/.5)
            for i,ch in enumerate('Colors!'): text(c,ch,610+i*105,430+18*sin(t*5+i*.7),210,BC[i%6][1] if i!=2 else (.96,.72,.05),z,15)
        if k>=0 and 4.3<ph<5.1: q=sin(pi*(ph-4.3)/.8);hop=80*q;flap=.12+.9*q
        if k>=0 and .8<ph<2.4: flap=.55+.1*sin(t*8)
        if t>=138: hop,flap=cheer(.8)
        oy=790
    elif seg=='n':
        n=int((t-148)//3) if 148<=t<178 else -1;ph=(t-148)%3
        for i in range(10):
            u=t-148.3-3*i;x,y=SP[i]
            if u<=0: continue
            z=back_out(u/.4);
            if t>=178: z*=1+.12*sin(2*pi*(t-178)+i)
            if u<.9:
                c.set_source_rgba(1,.95,.6,.6*(1-u/.9));c.set_line_width(8);c.new_path();c.arc(x,y,70+90*u,0,2*pi);c.stroke()
            star(c,x,y,max(1,58*z),.12*sin(t*1.5+i))
        if n>=0: num(c,n,ph-.3,3-ph,760,600,330,820,120)
        elif t>=178: num(c,9,t-177,185.4-t,760,600,330,820,120)
        if n>=0 and .3<ph<1.1: q=sin(pi*(ph-.3)/.8);hop=40*q;flap=.12+.5*q
        if t>=178: hop,flap=30*abs(sin(pi*t)),.8+.15*sin(t*8)
        oy=800
    else:
        for i in range(5): ell(c,LAND[i][0],LAND[i][1]+58,58,11,(.40,.65,.34));apple(c,LAND[i][0],LAND[i][1]-40*abs(sin(pi*t+i*.5)),1.12)
        z=back_out((t-187)/.5) if t>187 else 0
        if z>.01:
            if t<189.8: text(c,'Great job!',860,430,185,COL[4],z)
            else: text(c,'Bye bye!',860,430,215,COL[3],back_out((t-189.8)/.5))
        for i in range(70):
            a=t-187;x=(i*197)%1920;y=-40-(i*167)%2300+a*(430+i%5*50)
            if a>0 and -40<y<H+40: c.save();c.translate(x+25*sin(a*3+i),y);c.rotate(a*3+i);c.set_source_rgb(*COL[i%5]);c.rectangle(-13,-8,26,16);c.fill();c.restore()
        hop,flap=cheer()
    owl(c,ox,oy,t,os_,hop,flap,mouth[min(fi,len(mouth)-1)])
    for q in CUTS:
        d=abs(t-q)
        if d<.55:
            r=max(0,d/.55)**1.5*2000;c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.set_source_rgb(.45,.38,.78);c.new_path();c.rectangle(0,0,W,H);c.new_sub_path();c.arc(1590,720,max(r,.1),0,2*pi);c.fill()
    s.flush();return s
if __name__=='__main__':
    if sys.argv[1]=='s': stills(frame,list(map(float,sys.argv[2:])))
    else: render(frame,DUR,'audio.wav',sys.argv[1])
