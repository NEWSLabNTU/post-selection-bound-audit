"""Attended target entry. Invoke with -I -B and an independently supplied approval digest."""
import argparse
import datetime as dt
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import runpy
import sys
import tarfile

BUNDLE='/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01'
DEST=BUNDLE+'/F4main_S13_01'
STAGE=BUNDLE+'/s13_review_package_01'
MODES=['positive','named_import','forbidden_access','helper_failure','publication','stalled_child']
ASSETS=('target_entry.py','target_preflight.py','linux_lifetime.py','PRECHECK_INPUTS.json',
        'TARGET_CONFIG.json','TARGET_PACKAGE.tar','PACKAGE_MEMBERS.json','TARGET_IDENTITY_TABLE.json')
def sha(data):
    return hashlib.sha256(data).hexdigest()
def require(value,label):
    if not value:raise ValueError(label)
def validate_authority(authority, cfg, actual, now):
    require(isinstance(authority,dict) and authority.get('approved') is True,'inactive authority')
    require(authority.get('purpose')=='S13 attended synthetic main witness','authority purpose')
    require(cfg.get('target_root')==BUNDLE and cfg.get('attempt_path')==authority.get('attempt_path')==DEST
            and cfg.get('staging_path')==authority.get('staging_path')==STAGE,'authority path')
    require(cfg.get('interpreter')==authority.get('interpreter') and cfg.get('modes')==authority.get('modes')==MODES,'authority configuration')
    require(set(actual)==set(ASSETS) and authority.get('assets')==actual,'authority asset hashes')
    attendant=authority.get('attendant')
    require(isinstance(attendant,dict) and all(k in attendant for k in ('pid','uid','boot_id','start_ticks'))
            and type(attendant['pid']) is int and attendant['pid']>1,'attendant identity')
    start=dt.datetime.fromisoformat(authority['not_before_utc'])
    end=dt.datetime.fromisoformat(authority['expires_at_utc'])
    require(start.utcoffset()==end.utcoffset()==dt.timedelta(0) and start<=now<end,'authority window')
def verify_archive(raw,members):
    require(isinstance(members,dict) and bool(members),'empty member manifest')
    contents={}
    with tarfile.open(fileobj=io.BytesIO(raw),mode='r:') as archive:
        for m in archive:
            name=m.name
            rel=PurePosixPath(name)
            require(m.isfile() and not rel.is_absolute() and '..' not in rel.parts and
                    rel.as_posix()==name and name not in ('','.','..') and '\\' not in name and
                    name not in contents and name in members,'unsafe archive member')
            require(not {'records','main_witness','scratch_data'}.intersection(rel.parts),'stale execution evidence')
            body=archive.extractfile(m).read()
            require(sha(body)==members[name],'member digest')
            contents[name]=body
    require(contents.keys()==members.keys(),'missing archive member')
    return contents
def require_fresh(dest):
    require(not os.path.lexists(dest),'occupied attempt destination')
def exclusive_install(dest,contents):
    require_fresh(dest)
    dest.mkdir(mode=0o700)
    for name,body in contents.items():
        path=dest/name
        path.parent.mkdir(parents=True,exist_ok=True)
        with path.open('xb') as stream:stream.write(body)
    (dest/'records').mkdir()
def main():
    args=argparse.ArgumentParser()
    args.add_argument('--authority',required=True,type=Path)
    args.add_argument('--authority-sha256',required=True)
    opt=args.parse_args()
    staging=Path(STAGE)
    require(sys.platform.startswith('linux') and sys.flags.isolated and sys.dont_write_bytecode,'Linux -I -B required')
    require(Path(__file__).resolve()==staging/'target_entry.py' and staging.resolve()==staging,'staged entry identity')
    require(opt.authority==staging/'ACTIVE_AUTHORITY.json' and opt.authority.resolve()==opt.authority,'authority file path')
    raw=opt.authority.read_bytes()
    require(sha(raw)==opt.authority_sha256,'authority file digest')
    authority=json.loads(raw)
    paths={name:staging/name for name in ASSETS}
    require(all(p.resolve()==p and p.is_file() for p in paths.values()),'staged member identity')
    files={name:p.read_bytes() for name,p in paths.items()}
    actual={n:sha(b) for n,b in files.items()}
    cfg=json.loads(files['TARGET_CONFIG.json'])
    def gate():
        require(sha(opt.authority.read_bytes())==opt.authority_sha256,'current authority digest')
        validate_authority(authority,cfg,actual,dt.datetime.now(dt.timezone.utc))
    gate()
    require(Path(cfg['interpreter']).resolve()==Path(sys.executable).resolve(),'actual interpreter mismatch')
    require(not sys.flags.optimize,'disabled native assertions')
    sys.path.insert(0,str(staging))
    import target_preflight
    import linux_lifetime
    attendant=authority['attendant']
    owner=linux_lifetime.snapshot(os.getppid())
    require(owner and all(owner[k]==attendant[k] for k in ('pid','uid','boot_id','start_ticks'))
            and owner['uid']==os.getuid(),'live attendant identity')
    linux_lifetime.arm_parent_death(attendant['pid'])
    proof=json.loads(files['PRECHECK_INPUTS.json'])
    readback=target_preflight.preflight(cfg,proof['historical'],proof['prior_processes'])
    print('S13_PREFLIGHT '+json.dumps(readback,sort_keys=True),flush=True)
    require(readback.get('passed') is True,'current readback refused')
    contents=verify_archive(files['TARGET_PACKAGE.tar'],json.loads(files['PACKAGE_MEMBERS.json']))
    dest=Path(DEST)
    require(dest.parent.resolve()==Path(BUNDLE),'bundle identity')
    gate()
    exclusive_install(dest,contents)
    sys.path.remove(str(staging))
    sys.path.insert(0,str(dest))
    suite=runpy.run_path(str(dest/'target_suite.py'))
    os.environ['S13_AUTH_PATH']=str(opt.authority)
    os.environ['S13_AUTH_SHA256']=opt.authority_sha256
    suite['main'](gate)
if __name__=='__main__':main()
