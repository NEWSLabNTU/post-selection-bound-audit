"""S8 read-only prepared-state checks. The generated probe embeds this source and the bound S7 rows."""
import stat
import re
import tarfile
import io
from pathlib import Path

CASE_SCRIPTS=('p14_common.py','p14_runtime.py','p14_roles.py','p14_entry.py','p14_writer.py','fixture_distinct_scorers.py','f4_hooks.py','f4_witness.py','p14_compare.py','f4_main_auth.py','f4_main_driver.py','cl822_scope.py','check_main.py')

def require(ok, reason):
    if not ok: raise ValueError(reason)

def json_bytes(obj):
    return (json.dumps(obj,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode('utf8')

def checked_path(base,path):
    path=Path(path)
    require(path.is_absolute() and path.is_relative_to(base) and path.resolve(strict=True)==path,
            'non-canonical synthetic member '+str(path))
    require(stat.S_ISREG(path.lstat().st_mode),'member not regular '+str(path))
    return path

def hash_file(base,path):
    path=checked_path(base,path)
    out=hashlib.sha256()
    with path.open('rb') as stream:
        for data in iter(lambda:stream.read(1<<20),b''):
            out.update(data)
    return out.hexdigest()

def equal(want, got, label):
    if got!=want: raise ValueError(label+': expected '+str(want)+' observed '+str(got))

def initial_children(label,observed):
    expected=set(CASE_SCRIPTS)|{'amendment04','inputs','amendment04_deploy.tar','CODE_FREEZE_CL286_AMENDMENT_04.md','REPORT_CL286.md','SYNTHETIC_NOT_RESULTS.txt','PREPARED.json','fixture_bindings.json'}
    equal(expected,observed,'no launch/run/main/observation evidence at '+label)

def process_disposition(pid,ident,last_write):
    if ident is None:
        return 'pid_absent'
    require(ident.get('state') not in (None,'unknown'),'unknown owned-preparer identity at '+str(pid))
    if ident['started_epoch']>last_write+2:
        return 'pid_reused_after_scope_write'
    raise ValueError('recorded preparation PID remains present/ambiguous: '+str(pid))

def names_below(directory):
    require(directory.is_dir() and directory.resolve(strict=True)==directory,'untrusted directory '+str(directory))
    return {item.name for item in directory.iterdir()}

def exact_subdirectories(base,keys):
    branches={}
    for key in keys:
        parts=Path(key).parts
        for end in range(1,len(parts)):
            branches.setdefault(parts[:end],set()).add(parts[end])
    for parts,names in sorted(branches.items()):
        equal(names,names_below(base.joinpath(*parts)),'prepared directory entries '+str(base.joinpath(*parts)))

def preparation_processes(root,logs):
    # All eight processes call install_scope(ROOT) before any preparation action.
    # PIDs are taken from that native record. No other process is searched.
    equal(8,len(logs),'one preparer plus seven children')
    require(not names_below(root/'preparation_records'),'unexpected artifact in preparation_records')
    result=[]
    for name in sorted(logs):
        path=checked_path(root,root/name)
        require(path.stat().st_uid==os.getuid() and path.stat().st_size>0,'empty/unowned preparation scope')
        pid=int(re.fullmatch(r'CL822_SCOPE_([1-9][0-9]*)\.jsonl',name)[1])
        ident=process_identity(pid,include_command=False)
        status=process_disposition(pid,ident,path.stat().st_mtime)
        result.append(dict(pid=pid,disposition=status))
    return result

def verify_case(root, row, payload):
    name=row['case'];case=root/'cases'/name
    equal(str(case),row['root'],'case root')
    files=set(row['members'])
    code_names={n.removeprefix('amendment04/') for n in files if n.startswith('amendment04/')}
    initial_children(name,names_below(case))
    exact_subdirectories(case,files)
    equal(json_bytes(row),checked_path(case,case/'PREPARED.json').read_bytes(),'prepared receipt '+name)
    for member,digest in row['members'].items():
        equal(digest,hash_file(case,case/member),'prepared member '+name+'/'+member)
    for entry in CASE_SCRIPTS:
        equal(payload[entry],hash_file(case,case/entry),'installed case script '+entry)
    equal('S6 synthetic fixture only\n',(case/'SYNTHETIC_NOT_RESULTS.txt').read_text(encoding='utf8'),'synthetic marker')
    freeze=checked_path(case,case/'CODE_FREEZE_CL286_AMENDMENT_04.md')
    equal(row['freeze_sha256'],hash_file(case,freeze),'freeze')
    mark='\n'+chr(96)*3+'json\n'
    require(freeze.read_text(encoding='utf8').count(mark)==1,'nonunique freeze')
    freeze_meta=json.loads(freeze.read_text(encoding='utf8').split(mark)[1].split('\n'+chr(96)*3)[0])
    archive=checked_path(case,case/'amendment04_deploy.tar')
    equal(freeze_meta['package_sha256'],hash_file(case,archive),'deployed tar')
    equal(freeze_meta['manifest_sha256'],hash_file(case,case/'amendment04/manifest.json'),'code manifest')
    with tarfile.open(archive,'r:') as tf:
        items=tf.getmembers()
        require(len(items)==len(code_names) and {i.name for i in items}==code_names and all(i.isfile() for i in items),'deploy archive member set')
        for i in items:
            equal(row['members']['amendment04/'+i.name],hashlib.sha256(tf.extractfile(i).read()).hexdigest(),'deploy member '+i.name)
    equal(str(case/'fixture_bindings.json'),row['bindings_path'],'binding destination')
    equal(row['bindings_sha256'],hash_file(case,Path(row['bindings_path'])),'binding digest')
    bindings=json.loads((case/'fixture_bindings.json').read_bytes())
    equal(row['freeze_sha256'],bindings['freeze_sha256'],'binding freeze')
    for item in bindings['files'].values():
        equal(item['sha256'],hash_file(case,Path(item['path'])),'synthetic binding '+item['path'])
    cfg=json.loads((case/'amendment04/config.json').read_bytes())
    equal(str(case/'truth_run_01'),cfg['paths']['run'],'case run binding')
    equal(str(case),cfg['launch']['work'],'case work path')
    for p in (Path(cfg['paths']['data']),case):
        require(p.resolve(strict=True)==p and p.is_relative_to(case) and shutil.disk_usage(p).free>=cfg['free_bytes'],'actual capacity for '+str(p))
    for n in ('cl286_truth.py','cl286_runtime.py'):
        equal(row['members']['amendment04/'+n],payload[row['version']+'/'+n],'candidate source '+n)
    print('PREPARED_CASE '+json.dumps(dict(case=name,version=row['version'],members=len(files),bindings=len(bindings['files']),launch_evidence='absent',package=freeze_meta['package_sha256'])),flush=True)

def verify_prepared(root, evidence):
    require(root.is_dir() and root.resolve(strict=True)==root,'wrong prepared bundle')
    equal(evidence['approval_sha256'],hash_file(root,root/'APPROVAL.json'),'original approval bytes')
    equal(evidence['payload_manifest_sha256'],hash_file(root,root/'PAYLOAD_MANIFEST.json'),'original payload manifest bytes')
    approval=json.loads((root/'APPROVAL.json').read_bytes())
    equal(evidence['payload_manifest_sha256'],approval['payload_manifest_sha256'],'approved manifest')
    manifest=json.loads((root/'PAYLOAD_MANIFEST.json').read_bytes())
    exact_subdirectories(root,manifest)
    for member,expected in sorted(manifest.items()):
        equal(expected,hash_file(root,root/member),'payload '+member)
    names=names_below(root)
    logs={n for n in names if re.fullmatch(r'CL822_SCOPE_[1-9][0-9]*\.jsonl',n)}
    expected_names={m.split('/')[0] for m in manifest}|{'PAYLOAD_MANIFEST.json','APPROVAL.json','cases','preparation_records'}
    equal(expected_names,names-logs,'prepared bundle children')
    dispositions=preparation_processes(root,logs)
    rows=evidence['cases']
    equal({row['case'] for row in rows},names_below(root/'cases'),'seven case roots')
    for row in rows:
        verify_case(root,row,manifest)
    print('PREPARED_BUNDLE '+json.dumps(dict(approval_sha256=evidence['approval_sha256'],manifest_sha256=evidence['payload_manifest_sha256'],members=len(manifest),preparer_processes=dispositions,verified_cases=len(rows))),flush=True)
