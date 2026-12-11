"""New r2 only; copy scientific payload bytes and reuse exact r1 detach code."""
from pathlib import Path
import ast,base64,difflib,hashlib,json,sys,traceback
C=Path(__file__).resolve().parent;B=C.parent;O=B/'amendment04_revision09_cl568_n_r1';R=C/'records';P=C/'n_payload';D=C/'n_sources'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
def save(p,v):
    with p.open('x',encoding='utf-8') as f:json.dump(v,f,indent=2)
def copy(p,q):
    q.parent.mkdir(parents=True,exist_ok=True)
    with q.open('xb') as f:f.write(p.read_bytes())
before={str(p):sha(p) for p in O.rglob('*') if p.is_file()};before[str(Path(__file__))]=sha(__file__);save(R/'build.before.json',before)
rc=1
with (R/'build.stdout.txt').open('x',encoding='utf-8') as out,(R/'build.stderr.txt').open('x',encoding='utf-8') as err:
    oldout=sys.stdout;sys.stdout=out
    try:
        assert json.loads((R/'FOUNDATION.json').read_bytes())['passed'];P.mkdir();D.mkdir()
        for p in (O/'n_sources').glob('*.py'):copy(p,D/p.name)
        for p in (O/'n_payload').rglob('*'):
            if p.is_file() and p.name not in ('PLAN.json','PAYLOAD_MANIFEST.json'):copy(p,P/p.relative_to(O/'n_payload'))
        for name in ('p14_prepare_control.py','p14_detached_worker.py'):copy(O/'n_payload'/name,P/'comparison'/name)
        copy(C/'comparison_adapter.py',P/'comparison/p14_prepare_remote.py');copy(C/'comparison_approval.py',P/'comparison/p14_common.py')
        for name in ('p14_retry.py','p14_lock_holder.py','run_saved_local.py'):copy(O/name,C/name)
        plan=json.loads((O/'PLAN.json').read_bytes());plan.update(remote_root='/home/thsxw/cl131/cl286_noise_controls_execution/cl578_p14_n_r2_01',local_roots={'N':str(B/'p14nc578_r2_01')},status='CL578 local r2 review only; no approval generation/upload/preparation/N run',resume='--approval <future approved file> --resume',comparison='unchanged r1 control/worker under comparison/; job N; adapter calls unchanged p14_compare.py')
        save(C/'PLAN.json',plan);save(P/'PLAN.json',plan)
        query=B/'amendment04_revision09_cl562_small/records/READONLY_RESULT.json';assert sha(query)=='d65593bd22c39e8968b068459184fae77690602f6dd53df3e8c3001165a8b3c3'
        facts=json.loads(query.read_bytes());expected=json.loads((P/'RAW_EXPECTATIONS.json').read_bytes())['seeds']
        for row in facts['raw_size']:
            observed=expected[row['seed']];print(json.dumps(dict(seed=row['seed'],observed=observed,expected=row)))
            assert observed['draws_per_share']==row['draws_per_share'] and observed['npz_bytes']==row['expected_uncompressed_npz_bytes']
        manifest={p.relative_to(P).as_posix():sha(p) for p in sorted(P.rglob('*')) if p.is_file()};save(P/'PAYLOAD_MANIFEST.json',manifest)
        members={p.relative_to(P).as_posix():base64.b64encode(p.read_bytes()).decode() for p in sorted(P.rglob('*')) if p.is_file()}
        source=(O/'p14_upload_n.py').read_text(encoding='utf-8');tree=ast.parse(source);lines=source.splitlines(True)
        for node in reversed(tree.body):
            if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id in ('MEMBERS','ROOT'):
                name=node.targets[0].id;lines[node.lineno-1:node.end_lineno]=[name+'='+(repr(members) if name=='MEMBERS' else 'Path('+repr(plan['remote_root'])+')')+'\n']
        with (C/'p14_upload_n.py').open('x',encoding='utf-8',newline='\n') as f:f.write(''.join(lines))
        helpers={name:sha(C/name) for name in ('p14_retry.py','p14_resume_state.py','p14_resume_transport.py','p14_stdin_ssh.py','p14_inventory_remote.py')};save(C/'LOCAL_HELPERS.json',helpers)
        approval=(O/'approve_n_r1.py').read_text(encoding='utf-8').replace('local_helpers={n:review[n] for n in (\'p14_retry.py\',\'p14_prepare_client.py\')}','local_helpers_manifest_sha256=sha(C/\'LOCAL_HELPERS.json\'),local_helpers=json.loads((C/\'LOCAL_HELPERS.json\').read_bytes())')
        assert 'p14_prepare_client.py' not in approval
        with (C/'approve_n_r2.py').open('x',encoding='utf-8',newline='\n') as f:f.write(approval)
        review={p.relative_to(C).as_posix():sha(p) for p in sorted(P.rglob('*')) if p.is_file()}
        for name in list(helpers)+['LOCAL_HELPERS.json','p14_native_driver.py','p14_lock_holder.py','p14_upload_n.py','approve_n_r2.py']:review[name]=sha(C/name)
        save(C/'REVIEW_IDENTITIES.json',review)
        scope=[];diffroot=R/'diffs';diffroot.mkdir()
        for p in sorted(C.glob('*.py')):
            q=O/('approve_n_r1.py' if p.name=='approve_n_r2.py' else p.name);diff=diffroot/(p.name+'.diff')
            with diff.open('x',encoding='utf-8',newline='\n') as f:f.write(''.join(difflib.unified_diff(q.read_text(encoding='utf-8').splitlines(True) if q.exists() else [],p.read_text(encoding='utf-8').splitlines(True),fromfile=str(q) if q.exists() else '/dev/null',tofile=str(p))))
            scope.append(dict(path=str(p),old_sha256=sha(q) if q.exists() else None,new_sha256=sha(p),diff=str(diff)))
        unchanged=[]
        for p in sorted((O/'n_payload').rglob('*')):
            if p.is_file() and p.name not in ('PLAN.json','PAYLOAD_MANIFEST.json'):
                q=P/p.relative_to(O/'n_payload');assert p.read_bytes()==q.read_bytes();unchanged.append(dict(path=str(q),old_sha256=sha(p),new_sha256=sha(q)))
        for p in D.glob('*.py'):assert p.read_bytes()==(O/'n_sources'/p.name).read_bytes()
        for name in ('p14_prepare_control.py','p14_detached_worker.py'):assert (P/'comparison'/name).read_bytes()==(O/'n_payload'/name).read_bytes()
        compiled=[]
        for p in sorted(C.rglob('*.py')):compile(p.read_bytes(),str(p),'exec');compiled.append(dict(path=str(p),sha256=sha(p)))
        save(R/'BUILD_RESULT.json',dict(passed=True,changes=scope,unchanged_payload=unchanged,compiled=compiled,new_detach_implementation=False,server_probe_required=False,review_items=len(review)))
        assert all(sha(p)==h for p,h in before.items());rc=0
    except BaseException:traceback.print_exc(file=err);raise
    finally:sys.stdout=oldout;save(R/'build.after.json',dict(rc=rc,unchanged=all(sha(p)==h for p,h in before.items()),scripts=before))
print(json.dumps(dict(passed=True,compiled=len(compiled),review_items=len(review))))
