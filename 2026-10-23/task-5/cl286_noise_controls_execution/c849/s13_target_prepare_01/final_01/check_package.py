"""Check an S13 archive without extracting it, connecting, or loading the candidate."""
import base64
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import tarfile

HERE=Path(__file__).resolve().parent
S7=HERE.parents[1] / 's7_f4_01'
CAND=HERE.parents[2]/'amendment04_revision12_candidate/amendment04'
MODES=('positive','named_import','forbidden_access','helper_failure','publication','stalled_child')
HARNESS={'f4_main_auth.py','sitecustomize.py','closeout_logic.py','p14_common.py','linux_lifetime.py','target_suite.py'}
def sha(b):return hashlib.sha256(b).hexdigest()
def req(value,reason):
    if not value:raise ValueError(reason)

def require_fresh(path):
    if os.path.lexists(path):raise ValueError('occupied destination')

def read_archive(stream):
    data={}
    with tarfile.open(fileobj=stream,mode='r:') as t:
        for item in t:
            n=item.name;p=PurePosixPath(n)
            req(n and p.as_posix()==n and not p.is_absolute() and '..' not in p.parts and ':' not in n and '\\' not in n and n!='.','unsafe member')
            req(item.isfile() and n not in data,'invalid archive member')
            data[n]=t.extractfile(item).read()
    return data

def verify_files(data,config,members):
    req(set(data)==set(members),'outer member set')
    for n,b in data.items():req(sha(b)==members[n],'outer member digest')
    req(tuple(config['modes'])==MODES,'mode inventory')
    req(set(x for x in data if '/' not in x)==HARNESS,'harness set')
    req(all(x in HARNESS or any(x.startswith('cases/'+m+'/F4main/') for m in MODES) for x in data),'unexpected case path')
    prefix_base=PurePosixPath(config['attempt_path'])
    rows=[]
    for m in MODES:
        prefix='cases/'+m+'/F4main/'
        files={k[len(prefix):]:v for k,v in data.items() if k.startswith(prefix)}
        pp=json.loads(files['PREPARED.json']); path=prefix_base/prefix
        cfg=json.loads(files['amendment04/config.json'])
        req(pp['root']==str(path) and pp['bindings_path']==str(path/'fixture_bindings.json') and pp['case']=='F4main' and pp['version']=='revision12','prepared target root')
        req(cfg['launch']['work']==str(path) and cfg['paths']=={'run':str(path/'main_witness'),'data':str(path/'scratch_data')},'config target paths')
        req(cfg['split']=='synthetic','synthetic only')
        binding=files['fixture_bindings.json']; freeze=files['CODE_FREEZE_CL286_AMENDMENT_04.md']
        req(sha(binding)==pp['bindings_sha256'] and json.loads(binding)['freeze_sha256']==sha(freeze)==pp['freeze_sha256'],'binding identity')
        fence=chr(96)*3; identity=json.loads(freeze.decode().split('\n'+fence+'json\n')[1].split('\n'+fence)[0])
        code={n[len('amendment04/'):]:v for n,v in files.items() if n.startswith('amendment04/')}
        manifest=json.loads(code['manifest.json'])
        req(manifest=={n:sha(v) for n,v in code.items() if n!='manifest.json'},'inner manifest')
        req(manifest['cl286_truth.py']==pp['truth_sha256'] and manifest['cl286_runtime.py']==pp['runtime_sha256'],'prepared source pins')
        req(identity==dict(manifest_sha256=sha(code['manifest.json']),package_sha256=sha(files['amendment04_deploy.tar'])),'freeze identity')
        req(read_archive(io.BytesIO(files['amendment04_deploy.tar']))==code,'native archive')
        transfer={n:v for n,v in files.items() if n.startswith('amendment04/') or n in ('CODE_FREEZE_CL286_AMENDMENT_04.md','REPORT_CL286.md')}
        req(pp['members']=={n:sha(v) for n,v in transfer.items()},'transfer map')
        req(sha(files['LOCAL_TRANSFER.tar'])==pp['archive_sha256'] and read_archive(io.BytesIO(files['LOCAL_TRANSFER.tar']))==transfer,'transfer archive')
        for n,h in cfg['dependencies'].items():
            rel=PurePosixPath(n).relative_to(path).as_posix()
            req(sha(files[rel])==h,'dependency identity')
        req(all(manifest[n]==h for n,h in cfg['documents'].items()),'document identity')
        allowed=set(transfer)|{'fixture_bindings.json','PREPARED.json','LOCAL_TRANSFER.tar','amendment04_deploy.tar','check_main.py','cl822_scope.py'}|{PurePosixPath(k).relative_to(path).as_posix() for k in cfg['dependencies']}
        req(set(files)==allowed,'stale result or unexpected case member')
        rows.append(dict(mode=m,files=len(files),manifest=len(manifest),dependencies=len(cfg['dependencies'])))
    return rows

def verify_archive(archive_path,config,members):
    with Path(archive_path).open('rb') as stream:
        return verify_files(read_archive(stream),config,members)

def run():
    cfg=json.loads((HERE/'TARGET_CONFIG.json').read_bytes());members=json.loads((HERE/'PACKAGE_MEMBERS.json').read_bytes())
    table=json.loads((HERE/'TARGET_IDENTITY_TABLE.json').read_bytes())
    p=HERE/'TARGET_PACKAGE.tar'
    with p.open('rb') as f:data=read_archive(f)
    req(table['package_sha256']==sha(p.read_bytes()) and table['members_sha256']==sha((HERE/'PACKAGE_MEMBERS.json').read_bytes()) and table['config_sha256']==sha((HERE/'TARGET_CONFIG.json').read_bytes()),'package identity table')
    scenarios=verify_archive(p,cfg,members)
    pins=json.loads((S7/'payload/CANDIDATE_EXECUTABLE_MEMBERS.json').read_bytes())['revision12']
    deps=json.loads((S7/'payload/CODE_DEPS.json').read_bytes())
    raws=(S7/'ssh_records_retry_01/03_prepare_once.stdout.txt').read_text(encoding='utf8')
    old,=[json.loads(x[13:]) for x in raws.splitlines() if x.startswith('P14_PREPARED ') and json.loads(x[13:])['case']=='F4main']
    oldfiles=read_archive(io.BytesIO(base64.b64decode(old['archive_base64'],validate=True)))
    sourcecfg=json.loads(oldfiles['amendment04/config.json'])
    for m in MODES:
        prefix='cases/'+m+'/F4main/'
        actual=json.loads(data[prefix+'amendment04/config.json'])
        expected_deps={}
        for n,h in sourcecfg['dependencies'].items():
            parts=PurePosixPath(n).relative_to(PurePosixPath(old['root']).parent.parent).parts
            area=parts[0]; member='/'.join(parts[1:]); req(area in ('source','revision12'),'original dependency source')
            sub='dependencies/' if area=='source' else 'amendment04/'
            src=S7/'payload/source'/member if area=='source' else CAND/member
            required=deps[member] if area=='source' else pins[member]
            req(h==required==sha(src.read_bytes())==sha(data[prefix+sub+member]),'immutable dependency')
            expected_deps[str(PurePosixPath(cfg['attempt_path'])/prefix/(sub+member))]=h
        req(actual['documents']==sourcecfg['documents'] and actual['dependencies']==expected_deps,'original mappings complete')
        for n,h in pins.items():
            req(data[prefix+'amendment04/'+n]==oldfiles['amendment04/'+n]==(CAND/n).read_bytes() and sha(data[prefix+'amendment04/'+n])==h,'immutable executable')
        for n in ('cl822_scope.py','check_main.py'):
            req(data[prefix+n]==(S7/'payload'/n).read_bytes(),'original checker or scope')
        req(data[prefix+'REPORT_CL286.md']==oldfiles['REPORT_CL286.md'],'original report bytes')
    controls=[]
    def negative(label,call):
        try:call()
        except ValueError as exc:
            req(str(exc)==label,'incorrect rejection: '+str(exc))
            controls.append(dict(expected=label,observed=str(exc)))
        else:raise AssertionError('accepted negative: '+label)
    key='cases/positive/F4main/amendment04/cl286_truth.py'
    negative('outer member digest',lambda:verify_files(dict(data,**{key:data[key]+b'X'}),cfg,members))
    key='cases/positive/F4main/fixture_bindings.json'; altered=dict(data);altered[key]=b'{}\n';newmembers=dict(members);newmembers[key]=sha(altered[key])
    negative('binding identity',lambda:verify_files(altered,cfg,newmembers))
    key='cases/positive/F4main/main_witness/ownership.json'
    negative('stale result or unexpected case member',lambda:verify_files(dict(data,**{key:b'{}'}),cfg,dict(members,**{key:sha(b'{}')})))
    negative('occupied destination',lambda:require_fresh(p))
    require_fresh(HERE/'unused_package_destination_control')
    return dict(passed=True,scenarios=scenarios,immutable_files_per_mode=len(pins),negative=controls)

if __name__=='__main__':
    result=run()
    with (HERE/'PACKAGE_CHECK_RESULT.json').open('x',encoding='utf8') as f:json.dump(result,f,indent=2)
    print(json.dumps(result))

