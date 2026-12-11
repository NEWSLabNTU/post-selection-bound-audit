"""Focused non-forward checks of the changed reader route and continuation identity."""
import ast
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

task=Path(__file__).resolve().parents[1]
def module(name,path):
    spec=importlib.util.spec_from_file_location(name,path)
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
nas=module('nas',task/'code/cl807_nas_input_r1.py')
entry=module('candidate',task/'code/run_cl807_production_nas_r3.py')

def rejected(label,call):
    try:call()
    except (ValueError,FileNotFoundError):print('PASS',label);return
    raise AssertionError(label+' did not refuse')

with TemporaryDirectory(prefix='cl807_nas_') as d:
    mount=Path(d).resolve()/'mount';mount.mkdir()
    cache=mount/'wayformer_cl807'/('history_'+nas.INDEX_SHA);cache.mkdir(parents=True)
    wid='a'*64;(cache/(wid+'.npz')).write_bytes(b'NAS payload')
    doc=dict(mount=dict(target=str(mount),source='thsxw@140.112.28.100:/home',fstype='fuse.sshfs'),cache_path=str(cache))
    row=dict(window_id=wid)
    run=SimpleNamespace(nas_input=doc,cache_path=cache,rows={wid:row})
    reads=[]
    def load(directory,row):
        p=directory/(row['window_id']+'.npz');reads.append(str(p));return p.read_bytes()
    base=SimpleNamespace(load_window=load)
    listing=str(mount)+' thsxw@140.112.28.100:/home fuse.sshfs\n'
    with patch.object(nas,'MOUNT',mount),patch.object(nas.subprocess,'check_output',return_value=listing):
        assert nas.window(run,wid,base)==b'NAS payload' and reads==[str(cache/(wid+'.npz'))]
        print('PASS payload_reader_receives_NAS_directory')
        # A local cache still existing cannot rescue missing NAS input.
        local=Path(d)/'local';local.mkdir();(local/(wid+'.npz')).write_bytes(b'NAS payload')
        rejected('missing_NAS_member_no_local_fallback',lambda:nas.window(run,'b'*64,base))
        assert len(reads)==1
        wrong=dict(doc,cache_path=str(local))
        rejected('alternate_local_locator_refused',lambda:nas.available(wrong))
    with patch.object(nas,'MOUNT',mount),patch.object(nas.subprocess,'check_output',return_value=str(mount)+' /dev/root ext4\n'):
        rejected('lost_SSHFS_mount_refused_before_payload',lambda:nas.window(run,wid,base))

old=ast.parse((task/'code/run_cl807_production_mtr_r2.py').read_text())
new=ast.parse((task/'code/run_cl807_production_nas_r3.py').read_text())
def method(tree,name):return next(n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef) and n.name==name)
assert ast.dump(method(old,'share_worker'))==ast.dump(method(new,'share_worker'))
print('PASS numerical_share_worker_AST_unchanged')
source=(task/'code/run_cl807_production_nas_r3.py').read_text()
assert "if args.op=='parent' else None" in source and 'admission-probe' not in source
assert "if args.op=='plan':" in source and 'nas_reads=nas.plan_reads(run)' in source
print('PASS NAS_plan_cannot_retry_admission_or_capture_baseline')
assert "command=[sys.executable,'-B',str(Path(__file__).resolve()),str(args.release.resolve()),args.release_sha]" in source
assert "['share',*map(str,row)]" in source and "['manifest']" in source
assert source.count('**run.control_identity')==1 and source.count('**self.control_identity')==1
assert 'nas_input_binding_sha256=' in source and 'history_cache_path=str(run.cache_path)' in source
print('PASS child_and_manifest_reuse_same_entry_release_and_NAS_header')

# Use the actual prior Share identity consumer, without prediction generation.
sys.path[:0]=[str(task/'code'),str(task.parent/'cl471_wayformer_training/cl787_stage_a')]
from cl807_artifacts import Share
with TemporaryDirectory(prefix='cl807_resume_') as d:
    root=Path(d)/'share'
    header=dict(nas_input_binding_sha256='a'*64,history_cache_path='/NAS/fixed')
    Share(root,header,verify_space=False)
    Share(root,header,verify_space=False)
    print('PASS same_source_resume_header_accepted')
    rejected('changed_NAS_identity_resume_refused',lambda:Share(root,dict(header,nas_input_binding_sha256='b'*64),verify_space=False))
    rejected('changed_NAS_locator_resume_refused',lambda:Share(root,dict(header,history_cache_path='/local/cache'),verify_space=False))

template=json.loads((task/'PRODUCTION_RELEASE_TEMPLATE_CL807_S06_MTR_r2.json').read_bytes())
template['entry_sha256']=sha256((task/'code/run_cl807_production_nas_r3.py').read_bytes()).hexdigest()
entry.validate_release(template,template['entry_sha256'],False)
rejected('draft_refuses_production_before_any_input_or_GPU',lambda:entry.validate_release(template,template['entry_sha256'],True))
print('CL807_NAS_LOCAL_CHECKS_PASS',json.dumps(dict(checks=11,GPU_forward_calls=0,production_submitted=False)))
