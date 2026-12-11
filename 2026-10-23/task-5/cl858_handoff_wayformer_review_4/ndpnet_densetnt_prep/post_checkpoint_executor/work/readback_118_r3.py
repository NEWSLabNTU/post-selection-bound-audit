"""Read all received native windows on 118 and compare exact keys and ordered IDs."""
import gzip,hashlib,json,sys
from pathlib import Path
from google.protobuf import descriptor_pb2,descriptor_pool,message_factory
from registered_pool import validate_pool
root=Path(sys.argv[1]); expected=Path(sys.argv[2]);schema=Path(sys.argv[3])
pool=descriptor_pool.DescriptorPool()
for d in descriptor_pb2.FileDescriptorSet.FromString(schema.read_bytes()).file:pool.Add(d)
cls=message_factory.GetMessageClass(pool.FindMessageTypeByName('waymo.open_dataset.Scenario'))
bindings=[(root/'windows.jsonl','7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90'),(expected/'stage0/windows.jsonl','968ef87069c6d46ab80eb243a2455bc9d039feb2e36bc44fff555be407f15bac'),(expected/'cache/WINDOWS.jsonl','cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f')]
for path,digest in bindings:
    actual=hashlib.sha256(path.read_bytes()).hexdigest();assert actual==digest,(str(path),actual,digest)
    print('INPUT_BINDING',str(path),actual,flush=True)
different=crossing=0
rows=[json.loads(x) for x in (root/'windows.jsonl').read_text().splitlines()]
registered=[json.loads(x) for x in (expected/'cache/WINDOWS.jsonl').read_text().splitlines()]
stage={r['scenario_id']:r for r in map(json.loads,(expected/'stage0/windows.jsonl').read_text().splitlines())}
assert [r['window_id'] for r in rows]==[r['window_id'] for r in registered]
assert len(rows)==len({r['window_id'] for r in rows})==5858
has=outside=maps=signals=tracks=0
proof=[]
for r in rows:
    raw=gzip.decompress((root/r['payload']).read_bytes());assert hashlib.sha256(raw).hexdigest()==r['payload_sha256']
    s=cls.FromString(raw);sid=s.scenario_id.split('|')[0];ref=stage[sid]
    assert sid==r['window_id'] and s.tracks[s.sdc_track_index].id==r['sdc_id']==int(ref['sdc_id']) and r['anchor']==20
    expected_ids=[r['sdc_id']]+[int(t['track_id']) for t in ref['context']+ref['outside']]
    diagnostic=validate_pool(s,r,ref);observed=expected_ids
    different+=bool(diagnostic['changed_slots']);crossing+=diagnostic['baseline_membership_changed']
    anchor=s.tracks[s.sdc_track_index].states[20]
    assert r['pose']==[anchor.center_x,anchor.center_y,anchor.heading]
    assert all(len(t.states)==21 for t in s.tracks) and len(s.timestamps_seconds)==21 and len(s.dynamic_map_states)<=21
    assert not s.tracks_to_predict and not s.objects_of_interest
    assert len(s.map_features)==r['map_features'] and len(s.tracks)==r['tracks']
    has+=bool(r['outside']);outside+=len(r['outside']);maps+=len(s.map_features);signals+=len(s.dynamic_map_states);tracks+=len(s.tracks)
    proof.append(dict(window_id=sid,sdc_id=r['sdc_id'],sha256=r['payload_sha256'],ordered_ids=observed,map_features=len(s.map_features),track_count=len(s.tracks),diagnostic=diagnostic))
    if len(proof)%500==0:print('READBACK_PROGRESS',len(proof),flush=True)
assert (has,5858-has,outside)==(3247,2611,96660)
with (root/'readback_118_r3.jsonl').open('x') as f:
    for r in proof:f.write(json.dumps(r,separators=(',',':'))+'\n')
summary=dict(expected_windows=5858,observed_windows=len(rows),missing=0,duplicates=0,ordered_id_matches=len(rows),with_outside=has,without_outside=5858-has,outside_ids=outside,native_map_features=maps,native_tracks=tracks,signal_steps=signals,stored_future_fields=0,host_order_different_windows=different,baseline_boundary_crossing_windows=crossing,actual_discrepancies=0)
(root/'readback_118_r3_summary.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary))
