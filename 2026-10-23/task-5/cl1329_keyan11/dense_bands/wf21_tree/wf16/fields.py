"""Private units only. Tables are lossless projections of the registered scalar summaries."""
import io,csv,json
from math import isfinite
from .item7 import SEEDS,need
from .pair_store import PairStore,digest
from .receipt import wire
NAMES={168:('window_cross','T1_H_consistency','T2_D_within','T3_oracle_transfer','T4_supplement_posthoc'),
       176:('PER_WINDOW_CL176','T1_effect_agreement','T2_transfer_split','T3_checks')}
HEAD={168:['L','left','right','rho'],176:['L','winners','R2','flags','raw','ranks','split']}
def number(x): return type(x) in (float,int) and isfinite(x)
def vector(x,n):return type(x) is list and len(x)==n and all(y is None or number(y) for y in x)
def scalar(k,z,seeds):
    need(len(z)==len(HEAD[k]) and type(z[0]) is int and z[0]>=0)
    if k==168:
        need(vector(z[1],8) and vector(z[2],8) and (z[3] is None or number(z[3])))
        return
    _,w,r,f,raw,ranks,pieces=z
    need(len(w)==2 and {a for a,b in w}==set(seeds))
    for a,b in w:need(b is None or vector(b,2))
    need(vector(r,2) and (f is None or len(f)==4 and all(type(x) is bool for x in f)))
    need((raw is None or vector(raw,2)) and vector(ranks,3))
    need(len(pieces)==4 and {tuple(i) for i,v in pieces}=={(x,y) for x in seeds for y in seeds})
    for i,v in pieces:need(vector(v,6) and all(number(x) for x in v))

def csv_bytes(header,rows):
    a=io.StringIO(newline='')
    w=csv.writer(a,lineterminator='\n')
    w.writerow(header)
    for row in rows:w.writerow([wire(v).decode() for v in row])
    return a.getvalue().encode()
def projected(summary,k):
    z=json.loads(summary)
    keys=['T'+str(i) for i in range(1,len(NAMES[k]))]
    if k==168:keys+=['m_mm','n','replaceable']
    need(len(z)==len(keys) and set(dict(z))==set(keys))
    return dict(z)

class Fields:
    def __init__(self,proof):self.proof=proof
    def original_pair(self,root,seeds,mm,ids):
        p=self.proof
        return p.root==root and p.seeds==seeds and p.ids==ids and p.mm==mm and p.verified is True
    def original_threshold(self,seeds,mm):
        return seeds==self.proof.seeds and mm==self.proof.mm
    def project(self,seeds,k,field,data):
        need(seeds==self.proof.seeds and k in NAMES)
        if type(field) is tuple:
            z=json.loads(data)
            need(z[:3]==[k,field[1],field[2]] and len(z)==4 and wire(z)==data)
            scalar(k,z[3],seeds)
        elif field=='table':projected(data,k)
        elif field.startswith('prefix_'):
            v=json.loads(data)
            need(len(v)==2000 and all(vector(a,3) for a in v) and wire(v)==data)
        else:need(self.expected[field]==digest(data))
        return True
    def project_tables(self,seeds,k,mm,rows,summary):
        names=NAMES[k]
        tab=projected(summary,k)
        header=['phase','ordinal','id']+HEAD[k]
        files={names[0]+'.csv':csv_bytes(header,(v[:3]+v[3] for v in map(json.loads,rows)))}
        for i,n in enumerate(names[1:],1):
            files[n+'.csv']=csv_bytes(['field','value'],tab['T'+str(i)])
        # Preserve full interval objects and all wrapper fields without flattening pair keys.
        files['BANDS.json']=summary
        files['RUN_CHECKS.json']=wire([list(seeds),k,len(rows),mm])
        files['WRAPPER_VALUES.json']=wire([[key,v] for key,v in tab.items() if not key.startswith('T')])
        self.inputs=(rows,summary)
        return files
    def compare_tables(self,seeds,k,pins,files,mm):
        rows,summary=self.inputs
        need(pins[0:2]==(k,5858) and pins[3]==digest(summary))
        need(files['BANDS.json']==summary and json.loads(files['RUN_CHECKS.json'])==[list(seeds),k,5858,mm])
        names=NAMES[k]
        def read(n,header):
            z=csv.reader(io.StringIO(files[n+'.csv'].decode(),newline=''),strict=True)
            need(next(z)==header)
            for r in z:
                need(len(r)==len(header))
                yield list(map(json.loads,r))
        obs=read(names[0],['phase','ordinal','id']+HEAD[k])
        for row in rows:
            x=next(obs)
            need(wire(x[:3]+[x[3:]])==row)
        need(next(obs,None) is None)
        tab=projected(summary,k)
        for i,n in enumerate(names[1:],1):
            need(wire(list(read(n,['field','value'])))==wire(tab.pop('T'+str(i))))
        need(files['WRAPPER_VALUES.json']==wire(tab))
        self.expected={name:digest(data) for name,data in files.items()}
        del self.inputs
        return True
