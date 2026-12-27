"""Validate native membership; permit only the explicitly ruled invalid-anchor ties."""
import numpy as np
from womd_roster import ranked_track_ids

def eligible_ids(scene):
    ids=[t.id for t in scene.tracks]
    assert len(ids)==len(set(ids)), 'duplicate native IDs'
    return [t.id for t in scene.tracks if any(s.valid for s in t.states[:21])]

def validate_pool(scene, row, ref):
    center=row['sdc_id']; expected=[center]+[int(t['track_id']) for t in ref['context']+ref['outside']]
    assert len(expected)==len(set(expected)), 'duplicate registered IDs'
    assert row['roster']==expected[:32] and row['outside']==expected[32:], 'registered slices'
    eligible=eligible_ids(scene)
    assert set(eligible)==set(expected), 'eligible pool differs'
    ids=[t.id for t in scene.tracks]; states=[t.states[:21] for t in scene.tracks]
    pos=np.asarray([[(s.center_x,s.center_y,s.center_z) for s in h] for h in states],np.float32)
    valid=np.asarray([[s.valid for s in h] for h in states],bool)
    ci=ids.index(center); assert valid[ci,20]
    a=-np.float32(states[ci][20].heading); c,s=np.cos(a),np.sin(a)
    relative=pos-pos[ci,20]; relative[...,:2]=np.matmul(relative[...,:2],np.array([[c,s],[-s,c]],np.float32));relative[~valid]=0
    keep=valid.any(1);distance=np.linalg.norm(relative[keep,-1,:2].astype(np.float64),axis=-1);distance[~valid[keep,-1]]=1e10
    keys=dict(zip(eligible,distance.tolist())); validity=dict(zip(ids,valid[:,20].tolist()))
    public={int(t['track_id']):t for t in ref['context']+ref['outside']}
    for actor in expected[1:]:
        assert validity[actor]==public[actor]['current_valid'], ('validity',actor)
        assert int(valid[ids.index(actor)].sum())==public[actor]['history_valid_frames'], ('eligibility frames',actor)
    observed=ranked_track_ids(scene,center)
    assert len(observed)==len(expected) and set(observed)==set(expected)
    changed=[]
    for slot,(x,y) in enumerate(zip(expected,observed)):
        if x==y:continue
        for actor in (x,y):
            assert actor!=center and not validity[actor] and keys[actor]==1e10 and not public[actor]['current_valid'] and public[actor]['sorting_distance']==1e10, ('non-permitted order difference',slot,actor)
        changed.append(slot)
    crossing=set(expected[:32])!=set(observed[:32])
    return dict(recomputed_ids=observed,eligible_ids=eligible,raw20_valid=[validity[i] for i in eligible],distance_keys=[keys[i] for i in eligible],changed_slots=changed,baseline_membership_changed=crossing)
