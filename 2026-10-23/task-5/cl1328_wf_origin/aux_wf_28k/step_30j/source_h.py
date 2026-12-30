"""Authenticated current holder's private pipe only. No registry file, release or annotation."""
from access_h import *
from frozen.cursor import ROOT,RELEASE
import projection_j

def locate(sources,roster,bound):
    need(sources['release']==RELEASE)
    packet=take_payload()
    need(sha(packet)==sources['projection'])
    refs,actual=projection_j.bind(packet,ROOT,RELEASE,roster.all_rows)
    del packet
    need(actual==sources)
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
        path,digest=refs[i]
        p=Path(path)
        st=clean(p).lstat()
        tag=stamp(st)
        need(stat.S_ISREG(st.st_mode) and st.st_size>0 and tag[:2] not in objects)
        objects.add(tag[:2])
        paths.append((p,digest,tag))
        axis.append([pos,sid,ego,ordinal,c.frame.window_id])
    return paths,sha(wire(axis))
