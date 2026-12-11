"""History-only native projection; no inference or outcome access."""
import datetime, gzip, hashlib, io, json, struct, sys, tarfile, builtins
def print(*a,**k):builtins.print(*a,file=sys.stderr,**k)
from pathlib import Path
from google.protobuf import descriptor_pb2, descriptor_pool, message_factory
import numpy as np
from womd_roster import ranked_track_ids
ROOT=Path('/home/thsxw/ndpnet_densetnt_evalprep_20261203')
SRC=Path('/mnt/evo/thsxw/womd_eval/formal_v1')
SHARDS=[0,3,5,16,19,26,40,49,53,57,71,74,78,81,98,124,128,133,135,143]
def rows(p):return [json.loads(x) for x in p.read_text().splitlines()]
def event(kind,**kw):
    row=dict(kind=kind,time=datetime.datetime.now().astimezone().isoformat(),purpose='build, not a read; history-only native projection',**kw)
    with (ROOT/'access_stream.jsonl').open('a') as f:f.write(json.dumps(row)+'\n');f.flush()
    print('ACCESS',json.dumps(row),flush=True)
def main():
    indexed=rows(SRC/'stage0/windows.jsonl'); retained=rows(SRC/'cache/WINDOWS.jsonl'); excluded=rows(SRC/'EXCLUDED_INPUT_WINDOWS.jsonl')
    by={r['scenario_id']:r for r in indexed}; wanted=[r['window_id'] for r in retained]
    assert len(by)==len(indexed)==5867 and len(set(wanted))==len(wanted)==5858
    assert set(by)-set(wanted)=={r['scenario_id'] for r in excluded} and len(excluded)==9
    pool=descriptor_pool.DescriptorPool()
    for d in descriptor_pb2.FileDescriptorSet.FromString((ROOT/'scenario_descriptor_set.pb').read_bytes()).file:pool.Add(d)
    desc=pool.FindMessageTypeByName('waymo.open_dataset.Scenario')
    cls=message_factory.GetMessageClass(desc) if hasattr(message_factory,'GetMessageClass') else message_factory.MessageFactory(pool).GetPrototype(desc)
    out=ROOT/'native_v1'
    reference={r['window_id']:r for r in rows(out/'windows.jsonl')}
    archive=tarfile.open(fileobj=sys.stdout.buffer,mode='w|')
    total_bytes=0
    def put(name,data):
        info=tarfile.TarInfo('native_v1/'+name);info.size=len(data);info.mode=0o600
        archive.addfile(info,io.BytesIO(data))
    found={};deserialized=0; outside=has=0
    event('start',shards=SHARDS,expected_windows=5858)
    try:
        for number in SHARDS:
            path=SRC.parent/'raw/validation'/('validation.tfrecord-%05d-of-00150'%number)
            shard_count=0
            with path.open('rb') as f:
                while True:
                    header=f.read(12)
                    if not header:break
                    assert len(header)==12
                    size=struct.unpack('<Q',header[:8])[0];raw=f.read(size);assert len(raw)==size and len(f.read(4))==4
                    scene=cls.FromString(raw);deserialized+=1
                    # Remove inaccessible future and label annotations before all processing.
                    for track in scene.tracks:del track.states[21:]
                    del scene.dynamic_map_states[21:];del scene.timestamps_seconds[21:]
                    scene.ClearField('tracks_to_predict');scene.ClearField('objects_of_interest')
                    sid=scene.scenario_id.split('|')[0]
                    if sid not in wanted:continue
                    assert sid not in found
                    row=by[sid];center=int(row['sdc_id']);assert scene.tracks[scene.sdc_track_index].id==center
                    expected=[center]+[int(t['track_id']) for t in row['context']+row['outside']]
                    observed=ranked_track_ids(scene,center)
                    assert observed==expected,(sid,'ordered IDs',observed,expected)
                    assert all(len(t.states)==21 for t in scene.tracks)
                    assert len(scene.dynamic_map_states)<=21 and len(scene.timestamps_seconds)==21
                    native=scene.SerializeToString();name='payloads/'+sid+'.pb.gz'
                    assert hashlib.sha256(native).hexdigest()==reference[sid]['payload_sha256'],(sid,'rebuild differs from original')
                    compressed=gzip.compress(native,compresslevel=1,mtime=0);put(name,compressed);total_bytes+=len(compressed)
                    n=min(31,len(expected)-1);L=max(0,len(expected)-32);outside+=L;has+=int(L>0)
                    pose=scene.tracks[scene.sdc_track_index].states[20]
                    found[sid]=dict(window_id=sid,scenario_id=sid,sdc_id=center,anchor=20,roster=expected[:32],outside=expected[32:],payload=name,payload_sha256=hashlib.sha256(native).hexdigest(),source_shard=number,tracks=len(scene.tracks),map_features=len(scene.map_features),signal_steps=len(scene.dynamic_map_states),pose=[pose.center_x,pose.center_y,pose.heading],actions=1+2*n+n*L)
                    shard_count+=1
            print('SHARD_DONE',number,shard_count,flush=True)
        assert set(found)==set(wanted) and has==3247 and 5858-has==2611 and outside==96660
        put('windows.jsonl',(''.join(json.dumps(found[sid],separators=(',',':'))+'\n' for sid in wanted)).encode())
        result=dict(windows=len(found),with_outside=has,without_outside=5858-has,outside_ids=outside,deserialized=deserialized,actions=sum(r['actions'] for r in found.values()),numpy=np.__version__,bytes=total_bytes,rebuild_payload_hash_matches=len(found))
        put('summary.json',json.dumps(result,indent=2).encode());archive.close();print('RESULT',json.dumps(result),flush=True)
    finally:event('end',deserialized_scenarios=deserialized,stored_windows=len(found),stored_future_fields=0)
if __name__=='__main__':main()
