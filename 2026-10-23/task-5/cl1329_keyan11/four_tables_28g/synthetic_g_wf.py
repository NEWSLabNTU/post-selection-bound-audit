"""Only invented records. No path reader."""
import io,csv,hashlib,json,struct
import numpy as np

S=('20261006','20261007','20261008')
K=tuple('case_'+str(i) for i in range(7))
N=(1,32,33,34,45,65,66)
M=np.array([list(range(7)),list(reversed(range(7))),[0,1,1,3,4,5,6]],dtype='<i8')
H=hashlib.sha256(M.tobytes()).hexdigest()
def fold(w):return int.from_bytes(hashlib.sha256(('womd-fold-v1|'+w).encode()).digest(),'big')%5
def js(x):return json.dumps(x,separators=(',',':')).encode()
def jl(rows):return b''.join(js(x)+b'\n' for x in rows)
def csv_byte(rows):
    f=io.StringIO()
    writer=csv.DictWriter(f,list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)
    return f.getvalue().encode()
def wf_byte(z):
    parts=[]
    def enc(v):
        if isinstance(v,np.ndarray):
            parts.append(v.tobytes())
            return ['a',v.dtype.str,list(v.shape)]
        if isinstance(v,dict):return ['map',[[k,enc(w)] for k,w in v.items()]]
        if isinstance(v,(list,tuple)):return ['l',[enc(x) for x in v]]
        return v
    header=js(enc(z))
    return struct.pack('>Q',len(header))+header+b''.join(parts)
def digest(b):return hashlib.sha256(b).hexdigest()
def score(q):return [2]+[-1]*(q-1) if q else []
def cal(i):return (0,1,1,1,3,5,5)[i]
def inc(i):
    return (0,0,0) if not i else (1,2,3) if i<4 else (4,3,2) if i==4 else (7,4,2)
def pair(m,i):
    n=N[i]
    a=min(14 if m=='AutoBot' else 31,n)
    return a,a*(n-a)
def build():
    out={}
    for j,s in enumerate(S):
        nd=[];ab=[];q=[];identity=[];ade=[];off=[0];wf=[];b7=[]
        dual=np.zeros((7,8));arms=np.zeros((7,18))
        for i,(w,n) in enumerate(zip(K,N)):
            b=cal(i);a,c,f=inc(i)
            active=i>0
            h0=2 if active else 0
            bad=20 if j==1 and active else 0
            slots=list(range(min(n,31)+1))
            outside=list(range(32,n+1))
            k,r=pair('NDPNet',i)
            step=[['S0']]+[['D',x] for x in slots[1:]]
            step+=[['R',x,y] for x in slots[1:] for y in range(len(outside))]
            values=[16]*(k+1)+[16-z for z in score(r)]
            actions=step+[['O',x] for x in slots[1:]]
            stats=dict(C_eval=b,S=b+a+bad,N6=b+f,other_totals={'CG|F0':b+c},W1=a+bad,W4=f,
                       W2=a+bad-f,S_abstain=not active,S_action=['R',1,0] if active else None)
            nd.append(dict(id=w,fold=fold(w),index=2*i,slots=slots,outside=outside,actions=actions,
                           action_ade=values+[16]*k,top1=[0]*len(actions),**{'F0-29':stats}))
            # Same non-ego pool with a different ordering and disjoint high-window slot pairs allowed.
            wf.append((list(map(str,slots))+[None]*(31-k),list(map(str,reversed(outside))),
                       np.array(values,dtype=float),None,None,None))
            b7.append((w,len(outside),16,h0))
            dual[i,0]=b
            arms[i,[2,1,12]]=[a,c,f]
            k,r=pair('AutoBot',i)
            tail=list(range(k+1,n+1))
            moves=[[0,-1,-1]]+[[1,t,-1] for t in range(1,k+1)]
            moves+=[[2,t,jj] for t in range(1,k+1) for jj in range(len(tail))]
            identity.append(dict(scenario_id=w,slot_ids=list(range(k+1)),candidate_ids=tail,action_ids=moves))
            ade.extend([16]*(k+1)+[16-z for z in score(r)])
            off.append(len(ade))
            ab.append(dict(scenario_id=w,fold=fold(w),replaceable=int(active),S0_ADE_mm=16,
                           C_eval_minus_S0_mm=b,S_F0_total_mm=b+a+bad,CG_F0_total_mm=b+c,N6_F0_total_mm=b+f,
                           S_F0_increment_mm=a+bad,N6_F0_increment_mm=f,S_F0_action_row=(k+1 if active else -1)))
            q.append(dict(window_id=w,L_w=len(tail),H_top1=h0))
        out[s+'nd-actions']=jl(nd)
        out[s+'nd-meta']=js({'gate':{'pass':j!=1},'bootstrap':{'sha':H}})
        out[s+'ab-id']=jl(identity)
        out[s+'ab-meta']=js({'gate':{'pass':j!=1},'n':7})
        out[s+'ab-arm']=csv_byte(ab[::-1])
        out[s+'ab-q']=csv_byte(q)
        f=io.BytesIO()
        np.savez(f,offsets=np.array(off),top1_ade=np.array(ade),top1_mode=np.zeros(len(ade)),
                 window_ids_json=np.frombuffer(js(K),dtype=np.uint8))
        out[s+'ab-store']=f.getvalue()
        out[s+'wf']=wf_byte([int(s),["fixture","v",H,digest(M[:2].tobytes())],None,{'gate':{'pass':True},'duals':[dual]},None,None,None,None,None,wf,arms,b7])
    out['history']=jl([dict(id=w,fold=fold(w),speed=.2) for w in K])
    return out,{s:digest(out[s+'ab-id']) for s in S}

class Buffer:
    def __init__(self,files):
        self.files=files;self.reads=[];self.writes={};self.events=[]
    def get(self,k):
        if k in self.reads:raise ValueError('repeat')
        self.reads.append(k); self.events.append(k)
        return self.files[k]
    def stage(self,name,meta=None):self.events.append(name)
    def save(self,k,blob):
        if k in self.writes:raise ValueError('repeat')
        self.writes[k]=blob; self.events.append(k)
