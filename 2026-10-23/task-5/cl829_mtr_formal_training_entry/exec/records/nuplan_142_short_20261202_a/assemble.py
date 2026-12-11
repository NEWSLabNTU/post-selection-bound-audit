from target import remote,r,t
from stage import stage,sha
import base64,hashlib,json,shlex,socket,shutil,sys
from pathlib import Path
ex=r.parents[1]
def enc(obj): return (json.dumps(obj,sort_keys=True,indent=2)+'\n').encode()
def digest(raw): return hashlib.sha256(raw).hexdigest()
def assemble(arm):
    base=stage+'/'+arm
    targetdir=r/arm
    targetdir.mkdir(exist_ok=False)
    doc=json.loads((r/'MTR_NUPLAN_S20261006_LANDED.json').read_bytes())
    f=doc['fields']
    m=doc['mtr']
    identity='cl829-nuplan-142-short-'+arm
    attempt=identity+'-a'
    bundle={}
    def file(name,raw):
        (targetdir/name).parent.mkdir(exist_ok=True,parents=True)
        (targetdir/name).write_bytes(raw)
        bundle[name]=base64.b64encode(raw).decode()
        return {'path':base+'/'+name,'sha256':digest(raw)}
    archive=ex/'checkpoint_archive'/'nuplan_142_short_20261202_a'/arm
    archive.mkdir(parents=True,exist_ok=False)
    from pc_archive_one import protocol
    purpose='timing_non_strict' if arm=='timing_non_strict' else 'acceptance'
    code=dict(f['entry_code_sha256']['value'])
    old=(ex/'entry_r3/train_entry.py').read_text(encoding='utf8')
    ref=(ex/'entry_womd_241_archive_r2/train_entry.py').read_text(encoding='utf8')
    segment=ref[ref.index('        read_dataset = dataset'):ref.index('    except OSError',ref.index('        read_dataset = dataset'))].replace("== 'womd'","== 'nuplan'")
    line="        problems = entry_samples.check_read_binding(dataset, values['train_roots'], bound_roots, sha256_file)\n"
    assert old.count(line)==1
    code['train_entry.py']=file('entry/train_entry.py',old.replace(line,segment).replace("    parent_rows = []", "    if model is not None:\n        parameter_names = [name for name, _ in model.named_parameters()]\n        files.write_new(os.path.join(run_dir, 'parameter_names.json'), json.dumps(parameter_names).encode())\n\n    parent_rows = []").encode())['sha256']
    ready=dict(schema=protocol.SCHEMA,identity=identity,source_transport='142',archive_host=socket.gethostname(),archive_root=str(archive),receiver_code_sha256=sha(ex/'pc_archive_one.py'),protocol_code_sha256=sha(ex/'entry_r3/replica_protocol.py'),per_tensor_readback=True,free_bytes=shutil.disk_usage(archive).free)
    reg=file('registration.json',enc(dict(identity=identity,dataset='nuplan',seed=20261006,purpose=purpose,attempt_ids=[attempt,identity+'-c'] if arm=='ref_a' else [attempt],approved_restart_bases=['planned_smoke_boundary'] if arm=='ref_a' else [])))
    rep=m['replica']
    rep.update(archive_root=str(archive),archive_host=ready['archive_host'],request_dir=base+'/control/requests',ack_dir=base+'/control/acks',receiver_ready=file('receiver_ready.json',enc(ready)))
    m.update(purpose=purpose,registered_identity=identity,registration=reg,reference_backward=arm.startswith('ref'),mount_status_path=base+'/control/mount_status.json')
    values=dict(run_phase='server_test',write_domain=base,output_dir=base+'/runs/'+attempt,run_identity=attempt,budget_reservation_bytes=8<<30,local_budget=dict(quota_bytes=8<<30,free_floor_bytes=20<<30),budget_save_hard_limit_bytes=2<<30,budget_log_reserve_bytes=256<<20,budget_recovery_copy_reserve_bytes=256<<20,budget_failure_retention_reserve_bytes=64<<20,budget_verification_reserve_bytes=16<<20,test_application=None,entry_code_sha256=code,deterministic=arm!='timing_non_strict',coverage_declared={'purpose':'fixed 512 examples; eight microbatches per epoch; two epochs'},segment=dict(max_epochs=2,compare_checkpoint_epochs=[1,2],sample_indices_file=file('indices.json',enc(list(range(512))))))
    for k in ('formal_run_application','formal_stage_cap_bytes','controlled_stop','first_seed_lineage_sha256','preregistered_recovery_reasons'): values[k]='__PENDING_DECISION__'
    for k,v in values.items(): f[k]['value']=v
    cfg=file('s2_bound.json',enc(doc))
    for name in ('check_attention_s1_real.py','run_womd_s2_241_r2.py','attribute_native_backward.py'):
        file(name,(ex/name).read_bytes().replace(b"'archive_entry_r2'",b"'entry'"))
    remote('assemble_'+arm,"set -eu\ncd "+stage+"\nmkdir "+arm+"\ncd "+arm+"\nmkdir -p entry control/requests control/acks home tmp cache runs\ncp ../entry/*.py entry/\npython3 -B - <<'PY'\nimport base64,json\nfrom pathlib import Path\nfor n,v in "+repr(bundle)+".items(): Path(n).write_bytes(base64.b64decode(v))\nPY\nsha256sum s2_bound.json\n")
    return cfg['sha256']
if __name__=='__main__':
    sys.path.insert(0,str(ex))
    assemble(sys.argv[1])
