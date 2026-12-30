"""28K W13. Synthetic, single-parameter deltas on the member-to-T4 interface."""
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parent))
import fixture_k as f
from curve_k import consume


def toy():
    return f.fixture(f.seeds[0],curve=True)


seen=[]
def take(d):
    return consume(d.x,'mock:t4',d.named,iter(d.groups),lambda s,seq:seen.append((s,seq)))


d=toy()
sheet=take(d)
f.check('phase', (sheet['phase'],sheet['display_only']), ('T4',True))
f.check('group order',tuple(sheet['rows']),(('N1b','2'),('N1','3')))
for key in sheet['rows']:
    m=sheet['rows'][key]['metrics']
    f.check(key[0]+' complete reversal',m['P']['point'],7.5)
    f.check(key[0]+' restored heads',(m['matched']['n'],m['matched']['point']),(5,2.))
f.check('one callback with original objects',
        (len(seen),seen[0][0]==f.seeds[0],len(seen[0][1]),
         all(a is b for a,b in zip(seen[0][1],d.originals))),(1,True,5,True))

d=toy()
d.groups[0].members[0][1]['stream_amplitude']=0.1
f.reject('different stream',lambda:take(d),'arm')
d=toy()
d.groups[0].members[1][1]['n0_sha256']='mock:unrelated'
f.reject('different producer',lambda:take(d),'origin')
d=toy()
d.groups[0].members[1][2][0][0]=f.ids[1]
f.reject('misplaced row',lambda:take(d),'member_window')
d=toy()
d.groups[0].members[0][2].pop(0)
f.reject('missing empty scene',lambda:take(d),'coverage')
d=toy()
keys=d.groups[0].members[1][2][0][1]
keys[0]=keys[1]
f.reject('repeated draw id',lambda:take(d),'duplicate_draw')
d=toy()
d.groups[1].members[1][2][0][1][0]='N1:31:33'
f.reject('wrong slot draw id',lambda:take(d),'draw_identity')
d=toy()
d.groups.pop()
f.reject('premature EOF',lambda:take(d),'curve_missing')
d=toy()
d.groups.append(d.groups[0])
f.reject('unrequested group',lambda:take(d),'curve_extra')
f.check('no callbacks on rejection',len(seen),1)
f.locked()
