"""Synthetic record producer for three fixed CL1229C cases, no reader or model."""
import hashlib,os,sys,time,pathlib
P=pathlib.Path
Z=P('/home/thsxw/cl788/cl1229c_synth')
sys.path.insert(0,str(Z/'branch'))
from cl449 import wire
def emit():
    _,root,tag,system,wfd,bfd,lock,bsha,t0,delay,period=sys.argv
    if (tag not in ('nf','unknown','bad') or system!='20261230' or P(root)!=Z/'cases'/tag
        or os.environ.get('CUDA_VISIBLE_DEVICES')!='' or not sys.flags.isolated):return 2
    fd=int(bfd)
    if hashlib.sha256(os.pread(fd,os.fstat(fd).st_size,0)).hexdigest()!=bsha:return 2
    data=wire.pack(3,int(system),nonfinite=None if tag=='unknown' else 1)
    if tag=='bad':
        data=b'!'+data[1:]  # one incorrect magic byte, flag 1 left in place
        time.sleep(max(0,int(t0)+int(delay)+0.15-time.time()))
    return 3 if os.write(int(wfd),data)==wire.SIZE else 2
if __name__=='__main__':sys.exit(emit())
