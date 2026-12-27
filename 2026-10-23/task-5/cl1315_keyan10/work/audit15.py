from c15 import *
import re,ast,subprocess
def equal(name,got,want):
 print(name,'observed',got,'expected',want,flush=True)
 if got!=want:raise ValueError(name)
def pin(f,d):
 equal(f.relative_to(T),h(f),d)
pin(F,'8c6c41d8527382fff80a29263613c3fc462ad0a21f686fef0d2806302e445d36')
pin(R,'1c0dbf0351b8c1333fafa80258357f5f18f754dc3b9012cd3c431c3eb07cef87')
fullcheck(F)
equal('dispatch',len(claims(F)),50)
for f in (q(3),dd/'cl1315_dense/RECONCILE_CL1315_DENSE.md',dd/'cl1315_dense/STATUS_CL1315_DENSE.md',T/'cl1315_hp_origin/STATUS_PHASE_CL1315.md'):
 fullcheck(f)
 print('adjacent v6 and original files expected PASS observed PASS',f.name)
for base,d in [('cl1315_wf_cursor_r2','ad4d1d3166835b62bb969860e5d0a763fba23ebd18e93ef84cd1766d32ddb526'),('cl1315_wf_first','d0d3621c6d580032b0ddeec32c377e97cea9f5aead458a624bb715211cbe1230')]:
 x=T/base/'CHAIN.json'
 pin(x,d)
 for rel,digest in j(x)['files'].items():pin(x.parent/rel,digest)
for count,group,d in [(72,'wf','3e88bf9b0d26f8558b315c9e12f0f9a242db284e01c534f76c701c1a492c4f58'),(76,'wf2','9787b49800905fb8175a39717609744f3d5a73c9c359151371d6a8a9d9ef7712')]:
 x=P/group/'READS.tsv'
 pin(x,d)
 lines=t(x).splitlines()
 equal('distinct files',len(set(lines)),count)
 for l in lines:
    sha,rel=l.split('\t')
    pin(T/rel,sha)
    if rel.endswith('.py'):ast.parse(t(T/rel))
def delta(n):
 f=dd/('cl13%d_dense'%n)/('DELTA%d.txt'%n)
 out={}
 for l in t(f).splitlines():
    if not re.match(r'C\d+ \| sha \| T5\\',l):continue
    k,_,rel,d=l.split(' | ')
    if int(k[1:])<=29:
        pin(T/rel[3:],d)
        out[k]=d
 equal('both-end scope',len(out),29)
 return out
a,b=delta(14),delta(15)
equal('changed',[k for k in a if a[k]!=b[k]],['C07','C12','C14'])
for num,d in [(9656,'cc511f76e50f675fdad05f9775aa85d916430ab641a5b7636bc69e84b0a0cbd2'),(9657,'4900df61c08077acdbf50de472da91cbc904de6223c1f36756b626e617c5a992'),(9658,'11b1bfeecb83961c8d93d2a8af317534f8b82ac39fbd52f8daae21165afc0ee5')]:
 pin(T/'cl131_post_seed2_tools/phase_b/ssh_log'/('%s_10.4.42.241'%num)/'stdout.txt',d)
r=subprocess.run([sys.executable,'-B',str(B/'timing.py')],capture_output=True,check=True)
equal('timing only same evidence',r.stdout==(P/'TIME.txt').read_bytes(),True)
print('additional descriptive scalars maximum',3150786*24,'bytes')
print('separate allowance for 2000 row mirror RNG',5858*2000*8,'bytes')
print('HP + WF after description staging remaining before other terms',38990295480-3150786*24)
print('end static only')
