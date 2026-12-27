"""One pass over the same ordinary bytes or an in-memory archive. No path probes here."""
import io
import re
import zipfile

SAFE=frozenset('RESULTS_DESCRIPTIVE.json RESULTS_MAIN.json MAIN_SEAL.json SCENE_AGGREGATES.json WRITE_RECEIPT.json WINDOW_ERRORS_MAIN.npz EVENTS.jsonl DONE.json STOP.json'.split())

class Detection(ValueError):
    def __init__(self,report):
        self.report=report
        super().__init__('Q10 stopped')

def fresh():
    return dict(hits=[],strict={},edited={},ok=True)

def inspect(report,label,blob,tok,edited):
    for key,ts in tok.items():
        variants=ts if key!='date' else [x for t in ts for x in (t,t.replace(b'-',b'.'),t.replace(b'-',b''))]
        strict=0
        for x in variants:
            i=blob.find(x)
            if i<0:
                continue
            strict+=1
            while i>=0:
                left=i>0 and blob[i-1:i].isdigit()
                right=blob[i+len(x):i+len(x)+1].isdigit()
                eligible=key=='date' and len(x)==8 and x.isdigit() and left and right
                report['hits'].append(dict(location=label,offset=i,kind=key,
                    left='digit' if left else 'non-digit',right='digit' if right else 'non-digit',
                    eligible=eligible))
                report['ok'] &= eligible
                i=blob.find(x,i+1)
        count=edited(key,ts,blob)
        report['strict'][key]=report['strict'].get(key,0)+strict
        report['edited'][key]=report['edited'].get(key,0)+count
        report['ok'] &= count==0

def archive(report,index,name,data,tok,edited):
    label='file#%d'%index
    if name in SAFE:
        label+='/'+name
    inspect(report,label,data,tok,edited)
    inspect(report,label+'/basename',name.encode(),tok,edited)
    stream=io.BytesIO(data)
    if zipfile.is_zipfile(stream):
        with zipfile.ZipFile(stream) as z:
            for i,entry in enumerate(z.infolist()):
                member=label+'/member#%d'%i
                inspect(report,member,z.read(entry),tok,edited)
                inspect(report,member+'/name',entry.filename.encode(),tok,edited)

def ordinary(paths,tok,walk,edited):
    report=fresh()
    for i,p in enumerate(sorted(walk(paths))):
        with open(p,'rb') as f:
            data=f.read()
        archive(report,i,p.rsplit('/',1)[-1],data,tok,edited)
    return report

def memory(data,tok,edited):
    report=fresh()
    archive(report,0,'WINDOW_ERRORS_MAIN.npz',data,tok,edited)
    if not report['ok']:
        raise Detection(report)
    return report

def found(k,ts,b):
    if k!='date':
        return sum(t in b for t in ts)
    n=sum(x in b for t in ts for x in (t,t.replace(b'-',b'.')))
    return n+sum(re.search(rb'(?<![0-9])'+t.replace(b'-',b'')+rb'(?![0-9])',b) is not None for t in ts)

def planted_dates(ts):
    return all(found('date',ts,b'_'+t.replace(b'-',sep)+b'_')>0
               for t in ts for sep in (b'-',b'.',b''))
