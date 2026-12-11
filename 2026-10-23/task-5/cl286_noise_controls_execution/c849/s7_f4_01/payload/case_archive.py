import base64,hashlib,io,json,tarfile
from p14_common import digest,load,write_new
CASE_SCRIPTS = ('p14_common.py','p14_runtime.py','p14_roles.py','p14_entry.py','p14_writer.py','fixture_distinct_scorers.py','f4_hooks.py','f4_witness.py','p14_compare.py','f4_main_auth.py','f4_main_driver.py','cl822_scope.py','check_main.py')

def publish(case,source,cfg,binding,version,bundle):
    code=case/'amendment04'
    code.mkdir()
    for rel,expected in load(bundle/'CANDIDATE_EXECUTABLE_MEMBERS.json')[version].items():
        origin=source/rel
        if digest(origin)!=expected: raise ValueError(rel)
        dest=code/rel
        dest.parent.mkdir(parents=True,exist_ok=True)
        with dest.open('xb') as out: out.write(origin.read_bytes())
    write_new(code/'config.json',cfg)
    manifest={p.relative_to(code).as_posix():digest(p) for p in sorted(code.rglob('*')) if p.is_file()}
    write_new(code/'manifest.json',manifest)
    archive=case/'amendment04_deploy.tar'
    with tarfile.open(archive,'x') as tar:
        for path in sorted(code.rglob('*')):
            if path.is_file(): tar.add(path,arcname=path.relative_to(code).as_posix())
    freeze=case/'CODE_FREEZE_CL286_AMENDMENT_04.md'
    with freeze.open('x',encoding='utf8') as out:
        out.write('SYNTHETIC FIXTURE ONLY\n'+chr(96)*3+'json\n'+json.dumps(dict(manifest_sha256=digest(code/'manifest.json'),package_sha256=digest(archive)))+'\n'+chr(96)*3+'\n')
    binding['freeze_sha256']=digest(freeze)
    write_new(case/'fixture_bindings.json',binding)
    for filename in CASE_SCRIPTS:
        with (case/filename).open('xb') as out: out.write((bundle/filename).read_bytes())
    for filename,body in [('REPORT_CL286.md','# Isolated synthetic report\n'),('SYNTHETIC_NOT_RESULTS.txt','S6 synthetic fixture only\n')]:
        with (case/filename).open('x',encoding='utf8') as out: out.write(body)
    members={p.relative_to(case).as_posix():p.read_bytes() for p in code.rglob('*') if p.is_file()}
    for filename in (freeze.name,'REPORT_CL286.md'):
        members[filename]=(case/filename).read_bytes()
    stream=io.BytesIO()
    with tarfile.open(fileobj=stream,mode='w') as tar:
        for filename,body in sorted(members.items()):
            item=tarfile.TarInfo(filename);item.size=len(body)
            tar.addfile(item,io.BytesIO(body))
    data=stream.getvalue()
    identity=dict(case=case.name,root=str(case),version=version,truth_sha256=manifest['cl286_truth.py'],runtime_sha256=manifest['cl286_runtime.py'],freeze_sha256=digest(freeze),bindings_sha256=digest(case/'fixture_bindings.json'),bindings_path=str(case/'fixture_bindings.json'),archive_sha256=hashlib.sha256(data).hexdigest(),members={n:hashlib.sha256(body).hexdigest() for n,body in members.items()})
    write_new(case/'PREPARED.json',identity)
    return dict(identity,archive_base64=base64.b64encode(data).decode())

