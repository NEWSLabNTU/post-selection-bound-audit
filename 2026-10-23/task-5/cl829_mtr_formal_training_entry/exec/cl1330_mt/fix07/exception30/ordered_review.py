import hashlib,json,math,re
from collections import Counter

KEYS=('winner','ordered','all64')
N=3150786
W=5858
PACKAGE='b0fd73f4b0f228be0cd7aca7fe7d439b5901aee80c73a33cb49a5af171cb7965'
CHAIN='8462138db24ff7d5bbaf32e2015e0361e9489e5815115dc8a62aed5a737381a0'

def need(ok):
    if not ok:raise ValueError('preserve evidence for review')
def sha(raw):return hashlib.sha256(raw).hexdigest()
def digest(h):return isinstance(h,str) and re.fullmatch('[0-9a-f]{64}',h) is not None
def canonical(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def finite(x):return type(x) in (int,float) and math.isfinite(x) and x>=0

def cover(rows,summary):
    need(len(rows)==W and sum(x['all64'][0] for x in rows)==N)
    for x in rows:
        n=x['all64'][0]
        need(type(n) is int and n>0 and 0<=x['sets']<=x['order']<=n)
        need(len(set(t[0] for t in x['flips']))==len(x['flips']))
        need(all(0<=j<n and 0<=a<64 and 0<=b<64 and a!=b and finite(g) and finite(h)
                 for j,a,b,g,h in x['flips']))
        need(finite(x['Asum']) and finite(x['Wmax']))
        for k in KEYS+('shared',):
            size,peak,tenth,one=x[k]
            need(all(type(v) is int for v in (size,tenth,one)) and 0<=one<=tenth<=size<=n)
            need(k=='shared' or size==n)
            need(finite(peak) if size else peak is None)
    total=dict(windows=W,actions=N,winner_changes=sum(len(x['flips']) for x in rows),
               order_changes=sum(x['order'] for x in rows),set_changes=sum(x['sets'] for x in rows),
               A_mm=math.fsum(x['Asum'] for x in rows)/N,W_mm=math.fsum(x['Wmax'] for x in rows)/W)
    for k in KEYS+('shared',):
        total[k]=[sum(x[k][0] for x in rows),max((x[k][1] for x in rows if x[k][0]),default=None),
                  sum(x[k][2] for x in rows),sum(x[k][3] for x in rows)]
    need(total==summary)
    return total

class OrderedReview:
    def __init__(self):
        self.rows=[]
        self.windows=set()
        self.masks=Counter()
        self.h=hashlib.sha256()
    def push(self,raw):
        rows,windows,masks=self.rows,self.windows,self.masks
        i=len(rows)
        self.h.update(hashlib.sha256(raw).digest())
        d=json.loads(raw)
        need(i<W and d['k']==i and d['window'] not in windows)
        windows.add(d['window'])
        x=d['counts']
        rows.append(x)
        seen=set()
        n=x['all64'][0]
        hits=[0,0,0]
        aligned={e['action0']:e for e in d['above1']}
        need(len(aligned)==len(d['above1'])==x['all64'][3])
        flips={f[0]:f[1:] for f in x['flips']}
        for (j,v),e in zip(d['union'],d['details'],strict=True):
            need(j==e['action0'] and 0<=j<n and j not in seen and len(e['key'])==3)
            seen.add(j)
            need(len(v)==len(e['peaks'])==3 and all(finite(t) for t in v))
            mask=sum(1<<a for a,t in enumerate(v) if t>1)
            need(mask!=0)
            masks[mask]+=1
            a,b=e['ids']
            for ids in (a,b):
                need(len(ids)==7 and len(set(ids[1:]))==6 and all(0<=u<64 for u in ids))
            need((a[0]!=b[0])==e['winner_changed']==(j in flips))
            if j in flips:need(flips[j]==[a[0],b[0],*e['gaps']])
            need(e['order_changed']==(a[1:]!=b[1:]) and e['set_changed']==(set(a[1:])!=set(b[1:])))
            for k,(u,w,t,axis,mm) in enumerate(e['peaks']):
                need(0<=t<30 and axis in (0,1) and mm==v[k])
                if k==0:need([u,w]==[a[0],b[0]])
                if k==1:need((u,w) in zip(a[1:],b[1:]))
                if k==2:need(u==w and 0<=u<64)
                hits[k]+=int(mm>1)
            ids=set(e['affected'])
            need(bool(ids)==(j in aligned)==(v[2]>1) and all(0<=u<64 for u in ids))
            need(e['touches_top']==bool(ids & {a[0],b[0]}))
            need(e['touches_six']==bool(ids & set(a[1:]+b[1:])))
            if ids:
                old=aligned[j]
                need(all(old[k]==e[k] for k in ('key','affected','touches_top','touches_six')))
                need([old['winner_mm'],old['six_mm'],old['peak_mm']]==v)
                need(e['peaks'][2]==[old['mode0'],old['mode0'],old['t0'],'xy'.index(old['xy']),old['peak_mm']])
        need(hits==[x[k][3] for k in KEYS] and set(aligned)<=seen)
    def finish(self,evidence):
        need(self.h.hexdigest()==evidence['ordered_window_hashes'])
        need(sum(self.masks.values())==evidence['union'])
        cover(self.rows,evidence['summary'])
        return [self.masks[i] for i in range(1,8)]
