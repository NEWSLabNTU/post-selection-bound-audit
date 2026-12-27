"""Authenticated, monotonic, single-seed converted-source access. No CLI or grant."""
from dataclasses import dataclass
from hashlib import sha256
import json
import os
from pathlib import Path
import pickle
import re
import stat
import threading
import numpy as np

ROOT=Path('/mnt/evo/thsxw/womd_eval/formal_v1/converted')
RELEASE='6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'
STAGE='968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac'
EXCLUDED='ae4127bfed3b81f47ea854a3d04efeae5c83fdc7f4dcc147f2329000dd9b7d7d'
WF9_START='2b942cbad6b0b4629daa932b614ffc46521f7544f549b9cc15259a4fb5b2e0d8'
BUILD='8133f23b47a2007645beb3d9bfcfb1e436d936c25b328c57cd4c4016cfdd336c'
SEEDS=(20261006,20261007,20261008)

def need(v):
    if not v:raise ValueError('WF source hold')

def sha(b):return sha256(b).hexdigest()
def wire(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def checked(b,h):
    need(type(b) is bytes and sha(b)==h)
    return b

@dataclass(frozen=True,repr=False)
class Record:
    i:int
    sid:str
    ego:str
    path:Path
    digest:str
    excluded:bool

def registry(stage_bytes,excluded_bytes,release_bytes,wf9_start):
    """Already authenticated in-memory metadata only. No validity, trace payload or annotation lookup."""
    stage=checked(stage_bytes,STAGE).splitlines()
    holes=[json.loads(x) for x in checked(excluded_bytes,EXCLUDED).splitlines()]
    wf=json.loads(checked(wf9_start,WF9_START))
    need(wf['run']=='WF9-CL1314-a01' and wf['build']==BUILD)
    text=checked(release_bytes,RELEASE).decode('utf8')
    token,=re.finditer(r'"locators"\s*:\s*\{',text)
    loc,_=json.JSONDecoder().raw_decode(text,token.end()-1)
    need(len(stage)==len(loc)==5867 and len(holes)==len(wf['files'])==9)
    gone={}
    for x,f in zip(holes,wf['files']):
        i=x['superset_index']
        need(type(i) is int and 0<=i<5867 and i==f['index'] and i not in gone)
        gone[i]=(x['scenario_id'],f['path'],f['sha256'])
    out=[]; paths=set(); keys=set()
    for i,line in enumerate(stage):
        row=json.loads(line)
        sid=row['scenario_id']; ego=str(row['sdc_id'])
        need(row['superset_index']==i and type(sid) is str and sid and sid not in keys)
        v=loc[sid]
        need(v['scenario_id']==sid and str(v['sdc_id'])==ego and ego)
        p=Path(v['path']); d=v['sha256']
        need(str(p)==v['path'] and p.parent.parent==ROOT and p.suffix=='.pkl' and p not in paths)
        need(re.fullmatch('[0-9a-f]{64}',d))
        if i in gone:need(gone[i]==(sid,str(p),d))
        out.append(Record(i,sid,ego,p,d,i in gone))
        paths.add(p);keys.add(sid)
    need(keys==set(loc))
    return tuple(out)

class Cursor:
    def __init__(self,authority,t,plan,writer):
        self._authority=authority
        self._t=t
        self._plan=plan
        self._writer=writer
        self._state='ready'
        self._lock=threading.Lock()
        self._i=self._full=self._bits=0
        self._valid=sha256()
        self._order=sha256()
    def _begin(self):
        need(self._state=='ready')
        self._state='hold'
        self._authority._live(self._t)
        need(self._authority._cursor is self)
    def _take(self,i,sid,ego,excluded,span):
        with self._lock:
            self._begin()
            try:
                need(type(i) is int and i==self._i and i<len(self._plan))
                rec=self._plan[i]
                need((i,sid,ego,excluded)==(rec.i,rec.sid,rec.ego,rec.excluded))
                if excluded:
                    need(span==(21,51) and all(type(v) is int for v in span))
                # One descriptor, one byte stream. Authenticate the identical bytes before pickle.loads.
                path=rec.path
                need(path.resolve(strict=True)==path)
                fd=os.open(path,os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC|os.O_NONBLOCK)
                with os.fdopen(fd,'rb') as f:
                    before=os.fstat(fd)
                    need(stat.S_ISREG(before.st_mode) and before.st_size>0)
                    data=f.read()
                    def stamp(x):return x.st_dev,x.st_ino,x.st_size,x.st_ctime_ns,x.st_mtime_ns
                    need(len(data)==before.st_size and stamp(before)==stamp(os.fstat(fd))==stamp(path.lstat()))
                scene=pickle.loads(checked(data,rec.digest))
                del data
                need(scene['id']==rec.sid and str(scene['metadata']['sdc_id'])==rec.ego and rec.ego in scene['tracks'])
                # C18. For an excluded scene, reach only identity and this validity slice.
                v=np.asarray(scene['tracks'][ego]['state']['valid'])
                if v.ndim==2 and v.shape[1]==1:v=v[:,0]
                need(v.ndim==1 and len(v)>=51)
                bits=v[21:51]
                need(bits.dtype.kind in 'biuf' and np.isin(bits,(0,1)).all())
                valid=bits.astype(np.bool_,copy=True)
                del v,bits
                self._valid.update(valid.tobytes())
                self._order.update(wire([i,sid,ego,excluded,rec.digest]))
                if excluded:
                    del scene
                    self._bits+=1
                    result=valid
                else:
                    self._writer.CURRENT['key']=sid
                    self._full+=1
                    result=scene
                self._i+=1
                self._state='ready'
                return result
            except BaseException:
                raise ValueError('WF source hold') from None
    def scene_once(self,i,sid,ego):
        return self._take(i,sid,ego,False,None)
    def sdc_validity_once(self,i,sid,ego,start,stop):
        return self._take(i,sid,ego,True,(start,stop))
    def finish_exact(self,total,kept,exceptions):
        with self._lock:
            self._begin()
            counts=(self._i,self._full,self._bits)
            need(counts==(total,kept,exceptions)==(5867,5858,9) and self._i==len(self._plan))
            t=self._t
            self._authority._eof=dict(seed=t.seed,prelog=t.digest,identity=t.identity,roster=t.roster,
                                     validity=self._valid.hexdigest(),counts=(total,exceptions,kept))
            self._authority._source_order=self._order.hexdigest()
            self._state='closed'
            return True
