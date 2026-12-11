"""Build one local authentication-only F4main fixture. Never import the candidate or remote templates."""
import base64
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import stat
import tarfile

HERE = Path(__file__).resolve().parent
S7 = HERE.parent / 's7_f4_01'
PAYLOAD = S7 / 'payload'
CAND = HERE.parents[1] / 'amendment04_revision12_candidate' / 'amendment04'
PINS = {
    'payload/CANDIDATE_EXECUTABLE_MEMBERS.json':'48cfd171be34317108fb541222d636354352f045d7f6a117c4ffebf290de1ec2',
    'payload/CODE_DEPS.json':'c0ad202c6146b115e560ad12b3a053e501e0e617f0467ec8c30d5294604345d2',
    'ssh_records_retry_01/03_prepare_once.stdout.txt':'f66dd480e15b25696b8c5221fed1e968f9f8788002abccc594938684e5bca5b4',
    'payload/check_main.py':'e7df9edd2647241a17f9fbfd93e8ff2fbfdef5ca53fc32b45dd3d366c89860fc',
    'payload/cl822_scope.py':'06166b329cb3e9b0203a6c143076e3769a1eb9a85468e4a46ea4bf8584afc194',
}
def sha(raw):
    return hashlib.sha256(raw).hexdigest()

def exact(raw, expected, name):
    if sha(raw) != expected:
        raise ValueError('byte identity differs: '+str(name))
    return raw

def bounded(root, path):
    root=Path(root).absolute()
    path=Path(path).absolute()
    parts=path.relative_to(root).parts
    if '..' in parts or path.resolve()!=path:
        raise ValueError('unresolved or substituted fixture path: '+str(path))
    for n in range(len(parts)+1):
        p=root.joinpath(*parts[:n])
        if os.path.lexists(p):
            st=p.lstat()
            if stat.S_ISLNK(st.st_mode) or getattr(st,'st_file_attributes',0)&0x400:
                raise ValueError('reparse fixture path: '+str(p))
    return path

def local_member(name):
    p=PurePosixPath(name)
    if p.is_absolute() or '..' in p.parts or ':' in name or '\\' in name or p.as_posix()!=name:
        raise ValueError('unsafe relative member: '+name)
    return name

def json_bytes(obj):
    return (json.dumps(obj,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode()

def tar_bytes(files):
    sink=io.BytesIO()
    with tarfile.open(fileobj=sink,mode='w') as tar:
        for name,body in sorted(files.items()):
            member=tarfile.TarInfo(local_member(name))
            member.size=len(body)
            tar.addfile(member,io.BytesIO(body))
    return sink.getvalue()

def build(case_root,harness_source_dir):
    root=bounded(HERE,case_root)
    if root.relative_to(HERE).parts[:1]!=('cases',) or len(root.relative_to(HERE).parts)!=3 or root.name!='F4main':
        raise ValueError('expected S11/cases/<scenario>/F4main')
    harness=bounded(HERE,harness_source_dir)
    if not harness.is_dir() or os.path.lexists(root):
        raise ValueError('missing harness root or occupied case destination')
    inputs={name:exact(bounded(S7,S7/name).read_bytes(),pin,name) for name,pin in PINS.items()}
    prefix='P14_PREPARED '
    records=(json.loads(line[len(prefix):]) for line in inputs['ssh_records_retry_01/03_prepare_once.stdout.txt'].decode().splitlines() if line.startswith(prefix))
    selected=[row for row in records if row['case']=='F4main']
    if len(selected)!=1:raise ValueError('expected one original F4main record')
    old=selected[0]
    packed=exact(base64.b64decode(old['archive_base64'],validate=True),old['archive_sha256'],'original F4main transfer')
    original={}
    with tarfile.open(fileobj=io.BytesIO(packed),mode='r:') as tar:
        for item in tar:
            name=local_member(item.name)
            if not item.isfile() or name in original:raise ValueError('invalid transfer member: '+name)
            original[name]=exact(tar.extractfile(item).read(),old['members'][name],name)
    if set(original)!=set(old['members']):raise ValueError('incomplete original F4main transfer')
    cfg0=json.loads(original['amendment04/config.json'])
    execs=json.loads(inputs['payload/CANDIDATE_EXECUTABLE_MEMBERS.json'])['revision12']
    deps=json.loads(inputs['payload/CODE_DEPS.json'])
    code={}
    origins=[]
    for name,pin in execs.items():
        src=bounded(CAND,CAND/local_member(name))
        body=exact(src.read_bytes(),pin,src)
        if original['amendment04/'+name]!=body:raise ValueError('source/transfer differ: '+name)
        code[name]=body
        origins.append(dict(source=str(src),asset='amendment04/'+name,sha256=pin))
    # Map only the two declared remote package namespaces. Never open a path from that metadata.
    remote_bundle=PurePosixPath(old['root']).parent.parent
    extra={}
    cfgdeps={}
    for name,pin in cfg0['dependencies'].items():
        rel=PurePosixPath(name).relative_to(remote_bundle)
        area=rel.parts[0]
        member=local_member(PurePosixPath(*rel.parts[1:]).as_posix())
        if area=='source' and deps.get(member)==pin:
            src=bounded(PAYLOAD,PAYLOAD/'source'/member)
            dest='dependencies/'+member
            extra[dest]=exact(src.read_bytes(),pin,src)
            origins.append(dict(source=str(src),asset=dest,sha256=pin))
        elif area=='revision12' and execs.get(member)==pin:
            dest='amendment04/'+member
        else:raise ValueError('no approved dependency identity: '+name)
        cfgdeps[str(root/dest)]=pin
    if not cfgdeps or len(cfgdeps)!=len(cfg0['dependencies']):
        raise ValueError('dependency mapping lost a member')
    for name,pin in cfg0['documents'].items():
        exact(code[local_member(name)],pin,name)
    cfg=dict(dependencies=cfgdeps,documents=cfg0['documents'],split='synthetic',free_bytes=cfg0['free_bytes'],
             launch=dict(work=str(root)),paths=dict(data=str(root/'scratch_data'),run=str(root/'main_witness')))
    code['config.json']=json_bytes(cfg)
    manifest={name:sha(body) for name,body in code.items()}
    code['manifest.json']=json_bytes(manifest)
    archive=tar_bytes(code)
    identity=dict(manifest_sha256=sha(code['manifest.json']),package_sha256=sha(archive))
    fence=chr(96)*3
    freeze=('LOCAL SYNTHETIC AUTHENTICATION ONLY\n'+fence+'json\n'+json.dumps(identity)+'\n'+fence+'\n').encode()
    binding=json_bytes(dict(freeze_sha256=sha(freeze),purpose='S11 local pre-access authentication witness'))
    report=original['REPORT_CL286.md']
    transfer={'amendment04/'+n:b for n,b in code.items()}
    transfer.update({'CODE_FREEZE_CL286_AMENDMENT_04.md':freeze,'REPORT_CL286.md':report})
    transfer_bytes=tar_bytes(transfer)
    prepared=dict(case='F4main',root=str(root),version='revision12',truth_sha256=manifest['cl286_truth.py'],
                  runtime_sha256=manifest['cl286_runtime.py'],freeze_sha256=sha(freeze),bindings_sha256=sha(binding),
                  bindings_path=str(root/'fixture_bindings.json'),archive_sha256=sha(transfer_bytes),
                  members={n:sha(b) for n,b in transfer.items()})
    files={**transfer,**extra,'fixture_bindings.json':binding,'amendment04_deploy.tar':archive,
           'LOCAL_TRANSFER.tar':transfer_bytes,'PREPARED.json':json_bytes(prepared)}
    for name in ('check_main.py','cl822_scope.py'):
        files[name]=inputs['payload/'+name]
        origins.append(dict(source=str(PAYLOAD/name),asset=name,sha256=sha(files[name])))
    detail=dict(original_prepared_archive_sha256=old['archive_sha256'],original_bindings_sha256=old['bindings_sha256'],
                template_pins=PINS,copy_origins=origins,harness_source=str(harness),
                locally_generated_files={n:sha(b) for n,b in files.items()},
                original_config_keys=sorted(cfg0),local_config_keys=sorted(cfg),original_document_count=len(cfg0['documents']),
                dependency_count=len(cfgdeps),note='Preserves authentic executable, all dependency bytes and document bindings. The original transport omits the input binding. Local synthetic binding, minimal pre-access config, deploy archive, transfer, manifest, freeze and PREPARED are newly generated. No input dataset is prepared.')
    files['LOCAL_FIXTURE_SOURCES.json']=json_bytes(detail)
    root.parent.mkdir(parents=True,exist_ok=True)
    root.mkdir()
    for name,body in files.items():
        p=bounded(root,root/local_member(name))
        p.parent.mkdir(parents=True,exist_ok=True)
        with p.open('xb') as stream:stream.write(body)
    (root/'scratch_data').mkdir()
    return prepared
