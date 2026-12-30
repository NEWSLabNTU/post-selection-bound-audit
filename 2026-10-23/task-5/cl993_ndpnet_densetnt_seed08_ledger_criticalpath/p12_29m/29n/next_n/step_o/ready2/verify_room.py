"""New edge only. Original parent and worker ticket placement, not a site measurement."""
from pathlib import Path
from hashlib import sha256
import sys
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
from startup_room import headroom,enough
def eq(k,x,y):
    print(k,'observed=',x,'expected=',y,flush=True)
    if type(x)!=type(y) or x!=y:raise ValueError(k)
M=1048576
for f,pin in [('joint_n/fit_r3/meter_r3.py','9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8'),
              ('ready_n/batch_n.py','686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36')]:
    eq(f,sha256((D.parents[2]/f).read_bytes()).hexdigest(),pin)
q=dict(scratch=9*M+4096,inodes=10,quota=9*M+4096,free_bytes=10*M+8192,free_inodes=13)
def room(control=4096,more=0,inos=0,**changes):
    return headroom(resources={**q,**changes},control_bytes=control,frsize=4096,
                    other_bytes=more,other_inodes=inos)
eq('booked once',(q['scratch'],q['inodes']),(9441280,10))
eq('second check at conservative fit',(q['free_bytes'],q['free_inodes']),(10493952,13))
eq('parent and worker margins',room(),dict(quota_margin=0,before_control=(1052672,2),worker_lower_margin=(0,0)))
eq('exact fit',enough(room()),True)
for label,params in [('inode',dict(free_inodes=12)),('byte',dict(free_bytes=q['free_bytes']-1)),
                     ('control next block',dict(control=4097))]:
    m=room(**params)
    eq(label+' passes first comparison only',(min(m['before_control'])>=0,enough(m)),(True,False))
eq('full quota charged once',enough(room(quota=q['quota']-1)),False)
eq('same volume additions',room(more=8192,inos=2,scratch=q['scratch']+8192,inodes=12,
   quota=q['quota']+8192,free_bytes=q['free_bytes']+16384,free_inodes=17)['worker_lower_margin'],(0,0))
eq('full control',room(control=M)['worker_lower_margin'],(-1044480,0))
print('PC STARTUP MARGINS PASS. Illustrative block size only.')
