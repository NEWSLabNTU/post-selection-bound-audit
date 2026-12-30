"""Only the original pair of metadata records, never a mixed release or a derived roster."""
from access_h import *
import anchor_h as lock
from contract_h import SOURCES
from frozen.cursor import ROOT

def locate(sources,roster,bound):
    # read() authenticates each exact source on the same bytes before decoding.
    need(sha(''.join(sources[k]['sha256'] for k,_ in SOURCES).encode())==lock.PAIR)
    plan,registry=(parse(read(Path(sources[k]['path']),sources[k]['sha256'])) for k,_ in SOURCES)
    keys(plan,'root fields s1_sha256 s2_sha256 files')
    need(plan['root']==str(ROOT) and plan['fields']==['device','inode','size','ctime_ns','mtime_ns'])
    need(registry['script_sha256']==lock.SCRIPT)
    for k in ('s1_sha256','s2_sha256'):
        need(pin(plan[k]) and registry[k]==plan[k])
    need(sha((plan['s1_sha256']+plan['s2_sha256']).encode())==lock.LINEAGE)
    refs,digests=plan['files'],registry['digests']
    need(type(refs) is dict and type(digests) is dict and
         refs.keys()==digests.keys()==roster.universe and len(refs)==5867)
    unique=set()
    for sid,ref in refs.items():
        keys(ref,'path stat')
        p=Path(ref['path'])
        need(str(p)==ref['path'] and p.parent.parent==ROOT and p.suffix=='.pkl'
             and '..' not in p.parts and p not in unique and pin(digests[sid]))
        unique.add(p)
        need(type(ref['stat']) is list and len(ref['stat'])==5 and all(type(x) is int for x in ref['stat']))
    need(tuple(bound.layout.selected)==roster.store and len(roster.store)==len(roster.live)==5858)
    paths=[];objects=set();axis=[]
    for i,(pos,sid,ego) in enumerate(roster.live):
        ordinal=roster.store[i]
        c=bound.layout.cache[ordinal]
        row=bound.formal['windows'][ordinal]
        key=row['key']
        need(c.frame.ordinal==ordinal and c.frame.recording_id==key['recording_id']==sid
             and c.slots[0]==key['center_id']==ego and c.frame.window_id==row['window_id']==sha(wire(key)))
        # No filesystem operation on an excluded member.
        p=Path(refs[sid]['path'])
        st=clean(p).lstat()
        tag=tuple(refs[sid]['stat'])
        need(stat.S_ISREG(st.st_mode) and st.st_size>0 and stamp(st)==tag and tag[:2] not in objects)
        objects.add(tag[:2])
        paths.append((p,digests[sid],tag))
        axis.append([pos,sid,ego,ordinal,c.frame.window_id])
    return paths,sha(wire(axis))
