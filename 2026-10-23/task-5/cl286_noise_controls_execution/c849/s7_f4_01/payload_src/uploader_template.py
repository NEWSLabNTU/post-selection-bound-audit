"""Single-use root installation of manifest-verified synthetic bytes from the pinned bundle."""
import base64
import datetime
import hashlib
import json
import os
import sys
from pathlib import Path, PurePosixPath
ROOT=Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01')
AUTHORITY='5bd475a3c35c20d20ad22df480ff0eb3e00b95c6740ae6a8bdeb0f3bd1add79e'
GOVERNING='a72395239ae99e005828791d0f9f717094c6ba92473735be183a70862d1e8111'
CASES=['F4a','F4b','F4c','F4d','F4e','F4old','F4main']
MEMBERS = None  # injection point for pinned data, only by local builder

def check(value,msg):
    if not value: raise ValueError(msg)

def main():
    raw=base64.b64decode(sys.argv[1],validate=True)
    a=json.loads(raw)
    sha=lambda b:hashlib.sha256(b).hexdigest()
    check(os.environ.get('CL286_P14_BUNDLE')==str(ROOT) and ROOT.resolve()==ROOT and not os.path.lexists(ROOT),'occupied or wrong root')
    check(sha(raw)==os.environ['CL286_P14_APPROVAL_SHA'] and a['approved'] is True and a['synthetic_f4_authorized'] is True and a['ruling_sha256']==AUTHORITY and a['governing_sha256']==GOVERNING,'approval')
    now=datetime.datetime.now(datetime.timezone.utc)
    check(datetime.datetime.fromisoformat(a['not_before_utc'])<=now<datetime.datetime.fromisoformat(a['expires_at_utc']),'approval time')
    data={name:base64.b64decode(encoded,validate=True) for name,encoded in MEMBERS.items()}
    manifest=json.loads(data['PAYLOAD_MANIFEST.json'])
    check(set(data)==set(manifest)|{'PAYLOAD_MANIFEST.json'} and 'APPROVAL.json' not in data,'member set')
    check(sha(data['PAYLOAD_MANIFEST.json'])==a['payload_manifest_sha256'],'member list digest')
    for name,expected in manifest.items():
        path=PurePosixPath(name)
        check(not path.is_absolute() and path.as_posix()==name and name!='.' and '..' not in path.parts and '\\' not in name and sha(data[name])==expected,'member '+name)
    check(json.loads(data['PLAN.json'])['cases']==CASES and a['training_watch']==json.loads(data['RESOURCE_CONFIG.json'])['training_watch'],'case or monitor')
    check(os.getpriority(os.PRIO_PROCESS,0)==19 and all(os.environ.get(k)=='1' for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS')),'execution limits')
    ROOT.mkdir(mode=0o700)
    for name,body in sorted(data.items()):
        path=ROOT/name
        check(path.resolve()==path and path.is_relative_to(ROOT),'destination')
        path.parent.mkdir(parents=True,exist_ok=True)
        with path.open('xb') as out:out.write(body)
    with (ROOT/'APPROVAL.json').open('xb') as out: out.write(raw)
    print('P14_UPLOADED '+json.dumps(dict(root=str(ROOT),files=len(data),approval_sha256=sha(raw))),flush=True)

if __name__=='__main__':
    main()
