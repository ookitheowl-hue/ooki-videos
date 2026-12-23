"""Spraakcontrole: python3 luister.py video.mp4 -> schrijft per 15 s wat er te verstaan is."""
import sherpa_onnx,subprocess,sys,os,numpy as np
d=os.path.dirname(os.path.abspath(__file__))+'/voice/sherpa-onnx-whisper-base.en/'
R=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'base.en-encoder.int8.onnx',decoder=d+'base.en-decoder.int8.onnx',tokens=d+'base.en-tokens.txt')
x=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',sys.argv[1],'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
for a in range(0,len(x)//16000,15):
    s=R.create_stream();s.accept_waveform(16000,x[a*16000:(a+15)*16000]);R.decode_stream(s);print(a,s.result.text.strip())
