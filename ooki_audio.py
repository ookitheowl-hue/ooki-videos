"""Ooki geluid: vaste stem A (Kokoro, 50% af_heart + 50% af_sarah, toon x1.06) en zelfgemaakte muziek."""
import numpy as np, soundfile as sf, os
from kokoro_onnx import Kokoro
SR=44100; HERE=os.path.dirname(os.path.abspath(__file__))
K=Kokoro(HERE+'/voice/kokoro-v1.0.onnx',HERE+'/voice/voices-v1.0.bin')
MIX=.5*K.get_voice_style('af_heart')+.5*K.get_voice_style('af_sarah'); UP=1.06
def say(txt,sp,st=None):
    x,r=K.create(txt,voice=MIX if st is None else st,speed=sp/UP,lang='en-us')
    return x,int(r*UP)
def cut(x,r):
    f=int(.01*r);e=np.array([np.sqrt((x[i:i+f]**2).mean()) for i in range(0,len(x)-f,f)]);q=e<.03*e.max()*1.0
    nz=np.where(~q)[0];best=(0,0);i=nz[0]
    while i<nz[-1]:
        if q[i]:
            j=i
            while q[j]: j+=1
            if j-i>best[0]: best=(j-i,j)
            i=j
        else: i+=1
    return x[max(0,(best[1]-1)*f):],best[0]*10
CH={'C':(48,[60,64,67]),'G':(43,[59,62,67]),'Am':(45,[60,64,69]),'F':(41,[60,65,69]),'Dm':(50,[62,65,69]),'Em':(52,[59,64,67])}
class Track:
    def __init__(s,dur): s.dur=dur;s.N=int(dur*SR);s.voice=np.zeros(s.N);s.m=np.zeros(s.N+SR*3);s.fx=np.zeros(s.N+SR*3);s.rng=np.random.default_rng(1)
    def speak(s,lines):
        """lines: lijst (starttijd, tekst, snelheid ~.8-1). Losse woorden worden schoon uitgeknipt. Meldt OVERLAP."""
        end=0;ok=True
        for t,txt,sp in sorted(lines):
            if ' ' not in txt: x,r=say('Hooray, friends! '+txt,sp);x,_=cut(x,r)
            else: x,r=say(txt,sp)
            nz=np.where(abs(x)>.02)[0];x=x[max(0,nz[0]-200):nz[-1]+1500]
            x=np.interp(np.arange(0,len(x),r/SR),np.arange(len(x)),x);x*=.8/abs(x).max();x[-600:]*=np.linspace(1,0,600)
            if t<end: print('OVERLAP',t,round(end,2),txt);ok=False
            end=t+len(x)/SR;k=int(t*SR);y=s.voice[k:k+len(x)];y+=x[:len(y)]
        print('laatste zin eindigt op',round(end,2),'van',s.dur);return ok
    def note(s,t,mid,g=.14,dec=.35,b=0):
        f=440*2**((mid-69)/12);u=np.arange(int(min(dec*5,2.5)*SR))/SR
        x=(np.sin(2*np.pi*f*u)+.3*np.sin(4*np.pi*f*u))*np.exp(-u/dec) if b else np.sin(2*np.pi*f*u)*np.exp(-u/dec)+.3*np.sin(8*np.pi*f*u)*np.exp(-u/dec*5)
        x*=np.minimum(1,u/.004);k=int(t*SR);y=s.m[k:k+len(x)];y+=g*x[:len(y)]
    def section(s,t,end,tr,chords,mel,calm=False):
        """Muziek van t tot end (maten van 2 s). mel: per maat 8 noten (midi of None). calm=True: rustig, zonder ritme."""
        b=0
        while t<end:
            r,c=CH[chords[b%len(chords)]];s.note(t,r+tr,.24,.5,1)
            if calm:
                for q,p in enumerate(c+[c[1]]): s.note(t+q*.5,p+tr,.09,.5)
            else:
                s.note(t+1,r+7+tr,.2,.3,1)
                for q in (1,3):
                    for p in c: s.note(t+q*.5,p+tr,.08,.18)
                for q in range(8):
                    x=np.diff(s.rng.normal(size=1800)*np.exp(-np.arange(1800)/350),prepend=0);k=int((t+q*.25)*SR);s.m[k:k+1800]+=x*(.03 if q%2 else .015)
            for q,p in enumerate(mel[b%len(mel)]):
                if p: s.note(t+q*.25,p+tr,.13,.6 if calm else .22)
            t+=2;b+=1
    def pop(s,t):
        k=int(t*SR);u=np.arange(int(.16*SR))/SR;s.m[k:k+len(u)]+=.28*np.sin(2*np.pi*(500*u-1100*u*u))*np.exp(-u/.05)
    def sound(s,t,x,g=.5):
        """Eigen geluid (numpy, 44100 Hz), wordt niet zachter gezet onder de stem."""
        x=np.asarray(x,float);x=x*g/max(1e-6,abs(x).max());k=int(t*SR);y=s.fx[k:k+len(x)];y+=x[:len(y)]
    def save(s,wav='audio.wav',mouth='mouth.npy'):
        env=np.convolve(abs(s.voice),np.ones(4410)/4410,'same')
        mix=s.voice*.9+s.m[:s.N]*(1-.5*np.minimum(1,env/.1))*.8+s.fx[:s.N];mix*=.89/abs(mix).max();mix[-2*SR:]*=np.linspace(1,0,2*SR)
        sf.write(wav,np.stack([mix,mix],1),SR);fr=SR//30;n=s.N//fr
        q=np.sqrt((s.voice[:n*fr].reshape(-1,fr)**2).mean(1));np.save(mouth,q/q.max())
