from tr import *
import sys
def go(k,wins):
    f=glob.glob('/mnt/user-data/uploads/'+k+'*')[0];a=load(f);print('##',f[30:],len(a)/16000,flush=True)
    for s0,e0 in wins:
        x=rec(a[int(s0*16000):int(e0*16000)]);print(s0,[(round(s0+q,1),t) for q,t in zip(x.segment_timestamps,x.segment_texts)],flush=True)
