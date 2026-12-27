from pathlib import Path
from hashlib import sha256
import sys,math
print('Python',sys.version,'stdlib, no fitting, no resampling. Full population per cell; paired means only.')
file=Path('cl1329_keyan11/b2_1226/look_item4b_02_done.txt')
pin='ae4b29480ec46af141fa3a8c0179d3d61c23d87440cb7292b2d8a93fbf63f42b'
raw=file.read_bytes()
print('input sha256 observed',sha256(raw).hexdigest(),'expected',pin)
if sha256(raw).hexdigest()!=pin:raise SystemExit(2)
all_lines=raw.decode('utf-8-sig').splitlines()
def check(s,x,exp,t=0):
    print(s,'observed',x,'expected',exp,'tol',t)
    assert (x==exp if t==0 else abs(x-exp)<=t)
for name,first,low in [('AutoBot',650,1626),('NDPNet',640,1492)]:
    data=[]
    for i in range(10):
        line=all_lines[first-1+i]
        check('L'+str(first+i)+' prefix',line.split()[:3],['I4B_LAYER',name,'v'+str(i)])
        fields={k:float(v) for token in line.split() if '=' in token for k,v in [token.split('=',1)] if k!='A95'}
        n=int(fields['n'])
        c,h,s=[fields['inc:'+k+'|F0'] for k in ('C','CG','S')]
        check('S-G',s-h,fields['S-CG|F0'],2e-12)
        data.append((n,c,h,s))
    N=sum(row[0] for row in data)
    check(name+' N',N,5858)
    check('low',sum(row[0] for row in data[:3]),low)
    parts={}
    for key,t in [('low',data[:3]),('rest',data[3:]),('total',data)]:
        count=sum(row[0] for row in t)
        c,g,s=[math.fsum(row[0]*row[i] for row in t)/N for i in range(1,4)]
        parts[key]=(c,g,s)
        print(name,key,'counts',count,'total denominator in mm',N,'C0 CG S S-C0 S-CG',*(round(k,9) for k in [c,g,s,s-c,s-g]))
        print(name,key,'subgroup means C0 CG S S-C0 S-CG',*(round(k*N/count,9) for k in [c,g,s,s-c,s-g]))
    for col in range(3):check('sum group contributions',parts['low'][col]+parts['rest'][col],parts['total'][col],1e-12)
    c,g,s=parts['total']
    print(name,'S minus C0 with low off, S minus CG with low off, C0 vs CG at rest / all',s-parts['rest'][0],s-parts['rest'][1],parts['rest'][0]-parts['rest'][1])
    print(name,'fraction of S-C0 from low (signed)',(parts['low'][2]-parts['low'][0])/(s-c))
    print(name,'fraction of S-CG from low (signed)',(parts['low'][2]-parts['low'][1])/(s-g))
    print(name,'fraction L0-L2 in all',low/N)
    for k in [0,1]:
        print(name,'mean of absolute signed stratum contributions at rest',k,sum(abs((r[3]-r[k+1])*r[0]/N) for r in data[3:]))
        print(name,'sum positive / negative signed contributions at rest',k,*(sum(val for r in data[3:] for val in [(r[3]-r[k+1])*r[0]/N] if sgn*val>0) for sgn in [1,-1]))
print('Random replacement AutoBot rounded E|gain|',.5052*18.691+(1-.5052)*22.240,'native denominator. Not an error norm of a student.')
print('No intervals reconstructed. No inference about CG-closed windows from marginal speed rates.')
