"""Stelt dieren.json af met een gratis geluidsherkenner (sherpa-onnx ced-small in voice/). Draai in werk/: python3 ../examples/zoek_geluid.py cow 1 240"""
import sys,json;sys.path.insert(0,'..')
import dieren,sherpa_onnx as s,numpy as np,glob
from scipy.signal import resample_poly
d=glob.glob('../voice/*ced*')[0]
T=s.AudioTagging(s.AudioTaggingConfig(model=s.AudioTaggingModelConfig(ced=d+'/model.onnx',num_threads=1),labels=d+'/class_labels_indices.csv',top_k=527))
LB=dict(cow=['Moo','Cattle, bovinae'],dog=['Bark','Dog','Bow-wow'],cat=['Meow','Cat'],sheep=['Bleat','Sheep','Goat'],frog=['Croak','Frog'])
def tag(x):
    x=resample_poly(x,160,441);x=np.concatenate([np.zeros(4000),x*.5,np.zeros(8000)]);st=T.create_stream();st.accept_waveform(16000,x.astype(np.float32));return {e.name:e.prob for e in T.compute(st)}
def score(k,p): r=tag(dieren.FN[k](p));return np.mean([np.log(r[l]+1e-5) for l in LB[k]])
if __name__=='__main__':
    k=sys.argv[1];g=np.random.default_rng(int(sys.argv[2]));N=24
    X=g.uniform(size=(N,16));S=[score(k,p) for p in X]
    import time;t0=time.time()
    while time.time()-t0<float(sys.argv[3]):
        for i in range(N):
            a,b,c=X[g.integers(N,size=3)];best=X[int(np.argmax(S))];v=np.clip(X[i]+.6*(best-X[i])*(g.random()<.6)+.6*(a-b),.0,1);v=np.where(g.random(16)<.8,v,X[i]);q=score(k,v)
            if q>S[i]: X[i]=v;S[i]=q
    p=X[int(np.argmax(S))];r=tag(dieren.FN[k](p));json.dump(list(map(float,p)),open(f'p_{k}.json','w'));print(k,round(max(S),2),sorted(((round(v,2),n) for n,v in r.items()),reverse=True)[:5],np.round(p,2))
