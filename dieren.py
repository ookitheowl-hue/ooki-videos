"""Zelfgemaakte dierengeluiden (formant-synthese, geen opnames). Elk geluid: numpy, 44100 Hz.
P = afgestelde waarden (0-1) per dier; zie zoek_geluid in examples/."""
import numpy as np, json, os
SR=44100
def _sm(r,n,step):
    k=n//step+3;return np.interp(np.arange(n)/step,np.arange(k),r.normal(size=k))
def _voice(dur,f0,forms,amp,tilt,noise,jit,shim,rough,trem=(0,0),seed=3):
    """f0, amp: [(tijd 0-1, waarde)]; forms: [(tijd,[(freq,breedte,sterkte)..])]"""
    n=int(dur*SR);u=np.linspace(0,1,n);r=np.random.default_rng(seed);t=np.arange(n)/SR
    ip=lambda p:np.interp(u,[a for a,_ in p],[b for _,b in p])
    am=1+trem[1]*np.sin(2*np.pi*trem[0]*t+.5*_sm(r,n,4000))
    f=ip(f0)*(1+jit*_sm(r,n,1500)+jit*.5*_sm(r,n,200))*(1+.035*trem[1]*np.sin(2*np.pi*trem[0]*t));ph=2*np.pi*np.cumsum(f)/SR
    F=[[np.interp(u,[a for a,_ in forms],[q[k][j] for _,q in forms]) for j in range(3)] for k in range(len(forms[0][1]))]
    G=lambda fr:.004+sum(g/(1+((fr-c)/(b/2))**2) for c,b,g in F)
    x=np.zeros(n)
    for h in range(1,71):
        fr=h*f;ok=np.clip((10000-fr)/1500,0,1)
        if ok.max()<=0: break
        x+=np.sin(h*ph+r.uniform(0,6.28)*min(1,h/12))*(1+shim*_sm(r,n,500))*G(fr)*ok/h**tilt
        if rough: x+=rough*np.sin((h-.5)*ph+h)*G(fr)*ok/h**tilt
    w=r.normal(size=n);W=np.zeros(n)          # ruis door dezelfde formanten, in korte stukjes
    L=1024;win=np.hanning(L);q=np.fft.rfftfreq(L,1/SR)
    for k in range(0,n-L,L//2):
        g=.01+sum(c3[k]/(1+((q-c1[k])/(c2[k]*.7))**2) for c1,c2,c3 in F);W[k:k+L]+=np.fft.irfft(np.fft.rfft(w[k:k+L]*win)*g,L)
    x=x/abs(x).max()+noise*W/max(1e-9,abs(W).max());x*=ip(amp)*am;return x/abs(x).max()
def _room(x,wet,sec,seed=5):
    r=np.random.default_rng(seed);n=int(sec*SR);h=r.normal(size=n)*np.exp(-np.arange(n)/(n/5));h=np.convolve(h,np.ones(6)/6,'same');h[:int(.008*SR)]=0
    N=len(x)+n;y=np.fft.irfft(np.fft.rfft(x,N)*np.fft.rfft(h/np.sqrt((h**2).sum()),N),N);y[:len(x)]+=x/max(wet,.02);return y/abs(y).max()
def _l(p,i,a,b): return a+(b-a)*float(np.clip(p[i],0,1))
def _common(p): return dict(tilt=_l(p,0,.3,1.6),noise=_l(p,1,0,.6),jit=_l(p,2,.002,.04),shim=_l(p,3,0,.4),rough=_l(p,4,0,.5))
def _end(x,p): return _room(x,_l(p,5,.03,.5),_l(p,6,.1,.5))
def _fm(p,i,F,lo=.8,hi=1.25): return [(c*_l(p,i+k,lo,hi),b,g*_l(p,i+3+k,.3,1.7)) for k,(c,b,g) in enumerate(F)]
def cow(p):
    m=[(240,140,1),(900,250,.06),(2200,400,.03)];o=_fm(p,8,[(480,190,1),(900,260,.7),(2400,500,.2)]);u=[(340,160,1),(750,220,.4),(2200,400,.08)]
    f=_l(p,7,90,190);k=_l(p,14,1.1,1.6);return _end(_voice(1.9,[(0,f),(.3,f*k),(.65,f*k*.97),(1,f*.85)],[(0,m),(.12,m),(.32,o),(.75,o),(1,u)],[(0,0),(.06,.5),(.3,1),(.78,.9),(1,0)],**_common(p)),p)
def _bark(p,s,seed):
    a=_fm(p,8,[(650,300,.9),(1300,420,1),(2700,700,.5)]);b=[(450,220,1),(950,320,.6),(2400,700,.2)];f=_l(p,7,180,520)*s;k=_l(p,14,1.1,1.9)
    return _voice(_l(p,15,.13,.26),[(0,f),(.25,f*k),(1,f*.75)],[(0,b),(.2,a),(.55,a),(1,b)],[(0,0),(.08,1),(.4,.8),(1,0)],seed=seed,**_common(p))
def dog(p):
    z=np.zeros(int(.25*SR));return _end(np.concatenate([_bark(p,1,3),z,_bark(p,1.04,4),np.zeros(3000)]),p)
def cat(p):
    i=[(420,220,.6),(2300,400,1),(3300,600,.5)];a=_fm(p,8,[(950,320,1),(1650,400,.9),(3200,700,.4)]);o=[(600,220,1),(1050,280,.6),(3000,700,.15)]
    f=_l(p,7,350,650);k=_l(p,14,1.1,1.7);return _end(_voice(_l(p,15,.75,1.3),[(0,f),(.3,f*k),(.6,f*k*.96),(1,f*.8)],[(0,i),(.18,i),(.45,a),(.7,a),(1,o)],[(0,0),(.1,.5),(.4,1),(.75,.8),(1,0)],**_common(p)),p)
def sheep(p):
    a=_fm(p,8,[(750,300,1),(1750,420,.9),(2800,600,.6)]);f=_l(p,7,170,420)
    return _end(_voice(1.25,[(0,f*.85),(.15,f),(.7,f*.95),(1,f*.8)],[(0,a),(1,a)],[(0,0),(.05,.9),(.7,1),(1,0)],trem=(_l(p,14,5,13),_l(p,15,.3,.85)),**_common(p)),p)
def frog(p):
    def c(d,f,rate,seed):
        F=_fm(p,8,[(900,200,1),(1900,350,.7),(3100,600,.3)]);G=[(a*f,b,g) for a,b,g in F]
        return _voice(d,[(0,rate*.9),(1,rate*1.15)],[(0,F),(1,G)],[(0,0),(.15,.8),(.7,1),(1,0)],seed=seed,**_common(p))
    r=_l(p,7,35,130);z=np.zeros(int(.05*SR));o=np.concatenate([c(.2,1,r,1),z,c(.22,_l(p,14,1,1.6),r*_l(p,15,1,1.6),2)]);return _end(np.concatenate([o,np.zeros(int(.3*SR)),o,np.zeros(3000)]),p)
FN=dict(cow=cow,dog=dog,cat=cat,sheep=sheep,frog=frog)
_f=os.path.join(os.path.dirname(os.path.abspath(__file__)),'dieren.json')
P=json.load(open(_f)) if os.path.exists(_f) else {}
def geluid(k): return FN[k](P.get(k,[.4]*16))
