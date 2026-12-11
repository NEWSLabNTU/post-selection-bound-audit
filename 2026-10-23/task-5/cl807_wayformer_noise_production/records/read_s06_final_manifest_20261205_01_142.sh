#!/usr/bin/env bash
set -eu
exec /usr/bin/python3 -I -S -B - <<'PY'
from pathlib import Path
from datetime import datetime
from hashlib import sha256
import json,time

def read(p):return json.loads(p.read_bytes())
def digest(p):return sha256(p.read_bytes()).hexdigest()
def stamp(t):return datetime.fromtimestamp(t).astimezone().isoformat(timespec='milliseconds')
def proc(pid,ticks,command):
    p=Path('/proc')/str(pid)
    try:return (p/'stat').read_text().split(') ',1)[1].split()[19]==str(ticks) and [s.decode() for s in (p/'cmdline').read_bytes().split(b'\0') if s]==command
    except FileNotFoundError:return False

base=Path('/tmp3/thsxw_wf/cl807');stage=base/'s06_resume_memory_v5';trace=stage/'attempt01'
target=base/'production_s20261006_r1';data=target/'data_production'
cp=stage/'CONTINUATION_S06_MIG_MEMORY_v5.json'
assert digest(cp)=='232c09b5b4be26bda3c55224098b473e39154f1a0d74331dba3060c5613265be','continuation differs'
cfg=read(cp);release=Path(cfg['prediction_release']);raw=release.read_bytes();doc=json.loads(raw)
assert sha256(raw).hexdigest()==cfg['prediction_release_sha256']=='cb90f81867dcd0ed25e097a869b3cbc3d556e99702d1e512aad3893ce4227f23','release differs'
assert (target/'PRODUCTION_RELEASE.json').read_bytes()==raw and str(target)==doc['destination'],'prediction root differs'
assert digest(stage/'run_cl807_resume_memory_v5.py')==cfg['wrapper_sha256'],'wrapper differs'
assert digest(Path(cfg['prediction_entry']))==cfg['prediction_entry_sha256'],'prediction entry differs'
launch=read(trace/'launch.json')
assert launch['continuation_sha256']==digest(cp) and launch['prediction_release_sha256']==cfg['prediction_release_sha256'],'launch identity differs'
cache=Path(doc['nas_input'].get('history_cache_path','/home/thsxw/labdrive_home/wayformer_cl807/history_7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'))
cacheindex=cache/'INDEX.json'
assert digest(cacheindex)=='7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d','NAS index differs'
windows=read(cacheindex)['windows'];positive={r['window_id'] for r in windows if sum(s is not None for s in r['slot_ids'])-1>0 and r['candidate_ids']};whole={r['window_id'] for r in windows}
assert len(positive)==1915 and len(whole)==2915,'registered window counts differ'
planned=[m+'_a'+str(a)+'_'+v for m,a,v in doc['shares']]
assert len(planned)==20 and {p.name for p in data.iterdir()}==set(planned),'share directory set differs'
shares=[];expectedfiles={};headers={};missing=[]
for m,a,v in doc['shares']:
    name=m+'_a'+str(a)+'_'+v;d=data/name;hp=d/'HEADER.json';ip=d/'INDEX.json';required=whole if m=='N2' else positive
    h=read(hp);hs=digest(hp);headers[name]=h
    assert (h['seed'],h['method'],h['amplitude_index'],h['version'],h['scope'])==(20261006,m,a,v,'production'),'share scientific identity differs'
    assert (h['production_release_sha256'],h['production_entry_sha256'],h['protected_training_binding_sha256'],h['nas_input_binding_sha256'])==(cfg['prediction_release_sha256'],cfg['prediction_entry_sha256'],doc['training_control']['binding_sha256'],doc['nas_input']['binding_sha256']),'share bindings differ'
    if not ip.is_file():missing.append(name);shares.append(dict(share=name,index_exists=False));continue
    ix=read(ip);assert ix['identity']==h and ix['header_sha256']==hs,'index identity differs'
    assert len(ix['windows'])==len(required) and {r['window_id'] for r in ix['windows']}==required,'index window set differs'
    expected={'HEADER.json','INDEX.json'};predictionbytes=0
    expectedfiles[name+'/HEADER.json']=dict(bytes=hp.stat().st_size,sha256=hs,kind='header')
    expectedfiles[name+'/INDEX.json']=dict(bytes=ip.stat().st_size,sha256=digest(ip),kind='index')
    for r in ix['windows']:
        wid=r['window_id'];f=r['file'];assert f==wid+'.npz' and r['version']==v and r['header_sha256']==hs,'window index binding differs'
        np=d/f;jp=d/(wid+'.json');assert np.is_file() and jp.is_file(),'committed pair absent'
        assert np.stat().st_size==r['bytes'],'prediction shard size differs'
        expected.update((f,wid+'.json'));predictionbytes+=r['bytes']
        expectedfiles[name+'/'+f]=dict(bytes=r['bytes'],sha256=r['sha256'],kind='prediction')
        expectedfiles[name+'/'+wid+'.json']=dict(bytes=jp.stat().st_size,sha256=None,kind='window_json')
    assert {p.name for p in d.iterdir()}==expected,'extra or missing share files'
    shares.append(dict(share=name,index_exists=True,windows=len(required),index_sha256=expectedfiles[name+'/INDEX.json']['sha256'],files=len(expected),prediction_bytes=predictionbytes))
stdout=(trace/'stdout.txt').read_text(errors='replace');stderr=(trace/'stderr.txt').read_text(errors='replace')
manifestevents=[json.loads(s.split(' ',1)[1]) for s in stdout.splitlines() if s.startswith('CL807_PRODUCTION_MANIFEST ')]
mp=target/'records/PRODUCTION_PREDICTION_MANIFEST.json';mi=dict(path=str(mp),exists=mp.is_file(),producer_events=manifestevents)
if mp.is_file():
    mr=mp.read_bytes();mh=sha256(mr).hexdigest();md=json.loads(mr)
    assert isinstance(md,list) and len(md)==len(expectedfiles),'manifest count differs'
    assert len({r['path'] for r in md})==len(md) and {r['path'] for r in md}==set(expectedfiles),'manifest exact membership differs'
    counts={};boundhashes=0
    for r in md:
        e=expectedfiles[r['path']];name=r['path'].split('/')[0]
        assert r['identity']==headers[name] and r['bytes']==e['bytes'],'manifest identity/size differs'
        assert len(r['sha256'])==64 and all(c in '0123456789abcdef' for c in r['sha256']),'manifest hash format differs'
        if e['sha256'] is not None:assert r['sha256']==e['sha256'],'manifest/index or actual metadata digest differs';boundhashes+=1
        counts[e['kind']]=counts.get(e['kind'],0)+1
    assert len(manifestevents)==1 and manifestevents[0]['sha256']==mh and manifestevents[0]['files']==len(md),'producer manifest event differs'
    mi.update(sha256=mh,bytes=len(mr),mtime=stamp(mp.stat().st_mtime),entries=len(md),entry_kinds=counts,total_listed_bytes=sum(r['bytes'] for r in md),index_bound_or_actual_metadata_hashes_checked=boundhashes,exact_membership_and_identities_match=True,large_prediction_payloads_rehashed=False)
ep=trace/'exit.txt';mep=trace/'manifest_exit.txt';ec=int(ep.read_text()) if ep.is_file() else None;mec=int(mep.read_text()) if mep.is_file() else None
shareexits={p.name:int(p.read_text()) for p in trace.glob('*_exit.txt') if p.name!='manifest_exit.txt'}
operation=trace/'manifest';oprecords={}
for name in ('EXECUTION_STARTED.json','EXECUTION_COMPLETED.json'):
    p=operation/name
    if p.is_file():oprecords[name]=read(p)
alive=proc(launch['pid'],launch['pid_start_ticks'],launch['command'])
complete=ec==0 and mec==0 and not missing and mi.get('exact_membership_and_identities_match') is True and 'EXECUTION_COMPLETED.json' in oprecords
result=dict(observed_at=stamp(time.time()),attempt=str(trace),launch_at=launch['at'],launcher_pid=launch['pid'],launcher_alive=alive,total_exit_code=ec,total_exit_mtime=stamp(ep.stat().st_mtime) if ep.is_file() else None,manifest_exit_code=mec,share_exit_codes=shareexits,complete=complete,completed_indices=len(shares)-len(missing),total_shares=20,missing_indices=missing,shares=shares,prediction_manifest=mi,manifest_execution=oprecords,stderr_bytes=len(stderr.encode()),verification_scope='Current metadata/indices/exact file set/sizes and final manifest hash are read back; prediction payload hashes are cross-bound to INDEX and completed production manifest, without rehashing all prediction payloads.',original_historical_exit=(base/'s06_production_r4/production_exec_01/exit.txt').read_text().strip())
print('CL807_S06_FINAL_MANIFEST_READBACK',json.dumps(result,sort_keys=True),flush=True)
if ec not in (None,0) or mec not in (None,0):print('CL807_S06_FINAL_STDERR_RAW',stderr[-24000:],flush=True)
print('CL807_S06_FINAL_STDOUT_TAIL',stdout[-3500:],flush=True)
PY
