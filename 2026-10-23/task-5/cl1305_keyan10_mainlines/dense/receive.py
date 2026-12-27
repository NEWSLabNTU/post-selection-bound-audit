"""Separate 241 acceptance against signed inputs. Does not perform transfer."""
from hashlib import sha256
import json,math,struct
def guard(x):
    if not x:raise ValueError('R9 rejection')
def receive(stream,trust,manifest):
    guard(trust.separate_receiving_permission(manifest) is True)
    seed=manifest.seed;guard(seed in (20261006,20261007,20261008))
    weight=trust.anchored_dense_weight(seed)
    guard(weight==manifest.checkpoint and trust.validate_whole_manifest(manifest) is True)
    full=sha256();pos=0;seen=set();scenes=set()
    for i,rec in enumerate(trust.independent_source_rows()):
        part=manifest.window(i);guard(part.start==pos)
        guard(rec['window_id'] not in seen and rec['scenario_id'] not in scenes)
        seen.add(rec['window_id']);scenes.add(rec['scenario_id'])
        wh=sha256();kh=sha256();count=0
        # Physical enumeration must come from pinned shared_actions.py, not b3.actions.
        for key,roster,old,new in trust.registered_actions(rec):
            blob=stream.read(2933)
            guard(len(blob)==2933)
            j,best=struct.unpack_from('<IB',blob)
            xy=struct.unpack_from('<360d',blob,5)
            scores=struct.unpack_from('<6d',blob,2885)
            guard(j==pos and all(map(math.isfinite,xy+scores)))
            guard(best==scores.index(max(scores)) and min(scores)>=0 and abs(math.fsum(scores)-1)<=1e-6)
            obj=['DenseTNT',seed,weight,rec['window_id'],rec['scenario_id'],rec['sdc_id'],20,
                 rec['pose'],key,list(roster),old,new]
            kh.update(sha256(json.dumps(obj,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()).digest())
            full.update(blob);wh.update(blob);count+=1;pos+=1
        guard(part.count==count and part.short_sha256==wh.hexdigest() and part.key_sha256==kh.hexdigest())
    guard(len(seen)==len(scenes)==5858 and pos==3299254 and stream.read(1)==b'')
    guard(full.hexdigest()==manifest.r9_sha256 and pos*2933==9676711982)
    return trust.independent_acceptance(seed,manifest,full.hexdigest())
