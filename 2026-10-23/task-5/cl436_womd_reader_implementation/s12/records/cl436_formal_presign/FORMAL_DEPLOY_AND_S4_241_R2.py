"""Stage issued bindings and compare the exact S2 metadata baseline on 241."""

import base64
from datetime import datetime, timedelta, timezone
import hashlib
import json
import os
from pathlib import Path
import runpy
import socket
import stat
import sys


TASK = Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20')
RUN = TASK / 'run-root'
SOURCE = Path('/mnt/evo/thsxw/womd_eval/formal_v1/converted')
PACKAGE = TASK / 'deploy/dev35'
PLAN_SHA = 'fa845cb56cb66b898b756263cedd42ecd04251f6a061ce3ca109cce5261eccd2'
RELEASE_SHA = '6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'
BASELINE_SHA = 'c4dae83fa071ec0c95185662388f0ae9057d624f720c5a28ef18e4a563e34078'
SET_SHA = '5a33f4f1e5975ab717c0f850a2f45f58a6893e71a95a767e27866a2ff95b5d8f'
INDEX_SHA = 'e2527ef9e03f2e138ad173015cf214f99c533b9e381caa67676613219e9e6745'
FIELDS = ('device','inode','size','ctime_ns','mtime_ns')
PHASES = ('20261006','20261007','20261008','joint')


class Hold(Exception):
    def __init__(self, step, path, expected, observed):
        self.result = {'step':step,'path':str(path),'expected':expected,'observed':observed}


def require(ok, step, path, expected, observed):
    if not ok:
        raise Hold(step,path,expected,observed)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def taipei_now():
    return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='milliseconds')


def read_pinned(path, digest):
    s = path.lstat()
    require(stat.S_ISREG(s.st_mode) and path.resolve(strict=True) == path,
            'pinned_file',path,'canonical regular file',s.st_mode)
    b = path.read_bytes()
    actual = sha(b)
    require(actual == digest,'pinned_sha256',path,digest,actual)
    return b


def sync_dir(path):
    fd = os.open(path,os.O_RDONLY|os.O_DIRECTORY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)


def write_new(path, raw):
    fd = os.open(path,os.O_WRONLY|os.O_CREAT|os.O_EXCL|os.O_NOFOLLOW,0o600)
    with os.fdopen(fd,'wb') as f:
        f.write(raw)
        f.flush()
        os.fsync(f.fileno())


def sample(item, expected, kind):
    info = item.lstat()
    mode_ok = (stat.S_ISDIR if kind == 'directory' else stat.S_ISREG)(info.st_mode)
    actual = (info.st_dev,info.st_ino,info.st_size,info.st_ctime_ns,info.st_mtime_ns)
    require(mode_ok and item.resolve(strict=True) == item and actual == tuple(expected),
            'S4_'+kind,item,dict(zip(FIELDS,expected)),
            {**dict(zip(FIELDS,actual)),'mode':info.st_mode})
    return actual


def s4(s2, plan, timing):
    started = taipei_now()
    anchors = s2['anchors']
    files = plan['files']
    shards = {SOURCE / (f'{int(i):05d}') for i in s2['shard_counts_bytes']}
    anchor_paths = {SOURCE,*shards,*(d/name for d in shards for name in ('conversion_stats.json','raw_identity.jsonl'))}
    require(len(anchor_paths)==61 and set(map(Path,anchors))==anchor_paths and
            len(files)==len(s2['source_stats'])==5867 and files.keys()==s2['source_stats'].keys() and
            tuple(s2['fields'])==tuple(plan['fields'])==FIELDS and plan['root']==str(SOURCE) and
            plan['s2_sha256']==BASELINE_SHA and plan['s1_sha256']==s2['s1_sha256'],
            'S4_baseline_contract',SOURCE,'61 anchors and 5867 bound sources','S2/read set mismatch')
    joint = hashlib.sha256()
    for n, expected in sorted(anchors.items()):
        p = Path(n)
        observed = sample(p,expected,'directory' if p in (shards | {SOURCE}) else 'regular_file')
        joint.update(json.dumps([n,observed],separators=(',',':')).encode()+b'\n')
    distinct, shard_counts = set(), {p:[0,0] for p in shards}
    for sid, row in sorted(files.items()):
        p = Path(row['path'])
        require(p not in distinct and p.parent in shards and p.suffix=='.pkl' and row['stat']==s2['source_stats'][sid],
                'S4_scene_binding',p,'one S2-pinned source per ID','source tuple or scope differs')
        distinct.add(p)
        observed = sample(p,row['stat'],'regular_file')
        shard_counts[p.parent][0] += 1
        shard_counts[p.parent][1] += observed[2]
        joint.update(json.dumps([sid,str(p),observed],separators=(',',':')).encode()+b'\n')
    values = {str(int(p.name)):v for p,v in shard_counts.items()}
    require(values==s2['shard_counts_bytes'],'S4_shard_totals',SOURCE,s2['shard_counts_bytes'],values)
    return {'timing':timing,'result':'pass','started_at_taipei':started,'checked_at_taipei':taipei_now(),
            's2_baseline_sha256':BASELINE_SHA,'s3_read_set_sha256':SET_SHA,'stat_fields':FIELDS,
            'anchors_matched':len(anchors),'scenes_matched':len(distinct),'sample_rows_sha256':joint.hexdigest()}


def capacity(cfg):
    disks = {}
    for name in ('/home','/mnt/evo',str(TASK)):
        path = Path(name)
        v = os.statvfs(path)
        disks[name] = {'path':str(path.resolve(strict=True)),'device':path.stat().st_dev,
                       'available_bytes':v.f_bavail*v.f_frsize}
    ram = next(int(x.split()[1])*1024 for x in Path('/proc/meminfo').read_text().splitlines()
               if x.startswith('MemAvailable:'))
    swaps = len([x for x in Path('/proc/swaps').read_text().splitlines()[1:] if x.strip()])
    bound = {'disk_bytes':8_500_000_000,'ram_bytes':25_769_803_776}
    observed = {'at_taipei':taipei_now(),'disks':disks,'available_ram_bytes':ram,'active_swap_devices':swaps,
                'configured':cfg['budget'],'home_available_after_budget':disks[str(TASK)]['available_bytes']-bound['disk_bytes']}
    required = {'home_after_budget_bytes':1_000_000_000,'evo_available_bytes':20_000_000_000,
                'ram_bytes':bound['ram_bytes'],'swap_devices':0,'budget':bound}
    require(cfg['budget']==bound and observed['home_available_after_budget']>=1_000_000_000 and
            disks['/mnt/evo']['available_bytes']>=20_000_000_000 and ram>=bound['ram_bytes'] and not swaps and
            disks[str(TASK)]['device']==disks['/home']['device']!=disks['/mnt/evo']['device'],
            'startup_capacity',TASK,required,observed)
    return observed


def check_code(manifest):
    archived_manifest = TASK/'deploy/dev35.tar.sha256'
    raw = read_pinned(archived_manifest,'09dfa22b1b0ca5369482bf7ed26f9f335382f9b6b90fb5f07fa2eaa60cb9ddf5')
    archive = TASK/'deploy/dev35.tar'
    read_pinned(archive,'c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b')
    members = {name:digest for digest,name in [x.split('  ',1) for x in raw.decode().splitlines()[1:]]}
    deployed = {p.relative_to(PACKAGE).as_posix() for p in PACKAGE.rglob('*') if p.is_file() or p.is_symlink()}
    require(len(members)==99 and set(members)==deployed,'candidate_tree',PACKAGE,
            {'member_count':99,'count_differences':0},{'missing':sorted(set(members)-deployed),'extra':sorted(deployed-set(members))})
    for rel,digest in members.items():
        read_pinned(PACKAGE/rel,digest)
    for rel,digest in manifest['files'].items():
        if rel.startswith('/'):
            read_pinned(Path(rel),digest)
        else:
            require(members.get(rel)==digest,'signed_code_manifest',rel,digest,members.get(rel))
    return {'archive_sha256':'c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b',
            'archived_members_verified':len(members),'signed_manifest_files':len(manifest['files'])}


def pre(payload, baseline, source_set):
    binding = TASK/'bindings'
    spec_raw = base64.b64decode(payload['index'],validate=True)
    require(sha(spec_raw)==INDEX_SHA,'issuance_index',binding,INDEX_SHA,sha(spec_raw))
    spec = json.loads(spec_raw)['placement']
    content = {k:base64.b64decode(v,validate=True) for k,v in payload['issued_files'].items()}
    require(spec.keys()==content.keys() and len(content)==13,'binding_set',binding,13,len(content))
    require(spec['FORMAL_LAUNCH.json']['sha256']==PLAN_SHA and spec['RELEASE.json']['sha256']==RELEASE_SHA,
            'external_approval',binding,[PLAN_SHA,RELEASE_SHA],[spec['FORMAL_LAUNCH.json']['sha256'],spec['RELEASE.json']['sha256']])
    task_device = TASK.stat().st_dev
    for k,c in content.items():
        target = binding/k
        require(target.parent==binding and str(target)==spec[k]['path'] and sha(c)==spec[k]['sha256'],
                'issued_install_input',target,spec[k],sha(c))
        if os.path.lexists(target):
            read_pinned(target,spec[k]['sha256'])
    launcher = json.loads(content['FORMAL_LAUNCH.json'])
    require(launcher['mode']=='real' and launcher['run_root']==str(RUN) and launcher['phases']==list(PHASES)
            and launcher['release']==spec['RELEASE.json'] and launcher['config']==spec['config.json'] and
            launcher['code_manifest']==spec['CODE_MANIFEST.json'] and launcher['formal_issuance']==spec['FORMAL_ISSUANCE.json'],
            'issued_phase_scope',binding,'signed formal references and phases','mismatch')
    entry = Path(launcher['entry']['path'])
    controller = Path(launcher['controller']['path'])
    require(entry==TASK/'tools/formal_evo_entry.py' and controller==TASK/'control/formal_serial_controller.py',
            'controller_paths',TASK,'exact formal entry and controller','scope differs')
    for ref in (launcher['entry'],launcher['controller'],*launcher['support'].values()):
        read_pinned(Path(ref['path']),ref['sha256'])
    ctl = runpy.run_path(str(controller),run_name='cl436_formal_admin_layout')
    ctl['check_layout'](TASK,RUN)
    for forbidden in ('control/admission.lock','control/ADMISSION.jsonl','capture/controller.out',
                      'capture/controller.err','audit/reader.exit','audit/FORMAL_PRELAUNCH.json',
                      *(f'history/{u}.jsonl' for u in PHASES),
                      *(f'capture/{u}.{ext}' for u in PHASES for ext in ('out','err'))):
        require(not os.path.lexists(TASK/forbidden),'fresh_formal_paths',TASK/forbidden,'absent','exists')
    py_actual = sha(Path(sys.executable).read_bytes())
    require(py_actual==ctl['PY_SHA'],'interpreter_sha',sys.executable,ctl['PY_SHA'],py_actual)
    if not os.path.lexists(binding):
        binding.mkdir(mode=0o700)
        sync_dir(TASK)
    require(binding.is_dir() and binding.resolve(strict=True)==binding and binding.stat().st_dev==task_device,
            'bindings_device',binding,task_device,binding.stat().st_dev)
    staged = {}
    for k, c in sorted(content.items()):
        path = binding/k
        existed = os.path.lexists(path)
        if not existed:
            write_new(path,c)
        observed = read_pinned(path,spec[k]['sha256'])
        staged[k] = {**spec[k],'bytes':len(observed),'disposition':'reused_exact' if existed else 'created_exclusive'}
    sync_dir(binding)
    code = check_code(json.loads(content['CODE_MANIFEST.json']))
    cap = capacity(json.loads(content['config.json']))
    checked = s4(baseline,source_set,'immediately_before_formal_admission')
    receipt = {'host':socket.gethostname(),'at_taipei':taipei_now(),'launch_plan_sha256':PLAN_SHA,
               'release_sha256':RELEASE_SHA,'issuance_index_sha256':INDEX_SHA,'bindings':staged,'code':code,
               'controller':launcher['controller'],'entry':launcher['entry'],'interpreter_sha256':py_actual,
               'layout':'original_check_layout_pass','capacity':cap,'s4':checked}
    pathname = TASK/'audit/FORMAL_PRELAUNCH.json'
    report = (json.dumps(receipt,sort_keys=True,separators=(',',':'))+'\n').encode()
    write_new(pathname,report)
    sync_dir(pathname.parent)
    print(json.dumps({'receipt':str(pathname),'receipt_sha256':sha(report),'result':receipt},sort_keys=True))


def main():
    require(socket.gethostname()=='newslab-server-241','host',TASK,'newslab-server-241',socket.gethostname())
    envelope = json.load(sys.stdin)
    baseline = base64.b64decode(envelope['s2'],validate=True)
    source_set = base64.b64decode(envelope['read_set'],validate=True)
    require(sha(baseline)==BASELINE_SHA and sha(source_set)==SET_SHA,'S4_external_pins',SOURCE,
            [BASELINE_SHA,SET_SHA],[sha(baseline),sha(source_set)])
    if envelope['operation']=='pre':
        pre(envelope,json.loads(baseline),json.loads(source_set))
    else:
        require(envelope['operation']=='post','S4_operation',TASK,'post',envelope['operation'])
        require((RUN/'joint/DONE').is_file(),'joint_completion',RUN/'joint/DONE','present','absent')
        print(json.dumps(s4(json.loads(baseline),json.loads(source_set),'after_joint_completion'),sort_keys=True))


if __name__ == '__main__':
    try:
        main()
    except Hold as exc:
        print(json.dumps({'event':'HOLD',**exc.result},sort_keys=True),flush=True)
        sys.exit(4)
