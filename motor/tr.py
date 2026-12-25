import sherpa_onnx as s,sys,subprocess,numpy as np,json,time,glob,os
d='/home/claude/m/sherpa-onnx-whisper-turbo/turbo-'
kw=dict(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language='tr',task='transcribe',num_threads=2)
try: r=s.OfflineRecognizer.from_whisper(**kw,enable_token_timestamps=False,enable_segment_timestamps=True)
except TypeError as e: print(e); r=s.OfflineRecognizer.from_whisper(**kw)
def load(f): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
def rec(a):
    st=r.create_stream(); st.accept_waveform(16000,a); r.decode_stream(st); return st.result
if __name__=='__main__':
  for k in sys.argv[1:]:
    f=glob.glob('/mnt/user-data/uploads/'+k+'*')[0]; a=load(f); print('##',f[30:],flush=True)
    # cut at quietest point between 18 and 28s
    p=0;out=[]
    while p<len(a)-16000:
        e=min(p+28*16000,len(a))
        if e<len(a):
            seg=a[p+18*16000:e]; n=4800; en=[np.sum(seg[i:i+n]**2) for i in range(0,len(seg)-n,800)]
            e=p+18*16000+int(np.argmin(en))*800+n//2
        t=time.time();x=rec(a[p:e]); db=20*np.log10(np.sqrt(np.mean(a[p:e]**2))+1e-6)
        ss=getattr(x,'segment_timestamps',None)
        print(f'[{p/16000:.1f}-{e/16000:.1f}] {db:.0f}dB {time.time()-t:.0f}s {x.text}', [(round(p/16000+q,1),t2) for q,t2 in zip(ss,x.segment_texts)] if ss else '',flush=True)
        p=e
