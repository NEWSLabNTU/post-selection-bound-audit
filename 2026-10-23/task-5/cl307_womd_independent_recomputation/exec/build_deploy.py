"""CL307 deploy bundle builder (local).  Writes exec/deploy/cl307_bundle.tar (deterministic), its SHA list, the formal
supervisor config and the 241 launch scripts (s_10_stage.sh: stage + validated extraction + rehearsal preparation;
s_20_rehearsal.sh / s_30_formal.sh: start the supervisor in a task-owned transient user unit).

  python build_deploy.py
"""
import base64
import hashlib
import io
import json
import os
import re
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.realpath(os.path.join(HERE, '..', '..'))
OUT = os.path.join(HERE, 'deploy')
T = '/home/thsxw/cl131/cl307_womd_recompute'
ENVD = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128'
PY = ENVD + '/bin/python'
WR = '/mnt/evo/thsxw/womd_eval/formal_v1'
CL131 = '/home/thsxw/cl131/formal_s20261007/code/cl131'
CL162 = '/home/thsxw/cl131/policy_pipeline_v1_2_cl224/supp01/code/cl162'
CODE_FILES = ['cl307_env.py', 'cl307_ref.py', 'cl307_hooks.py', 'cl307_adj.py', 'cl307_adjport.py', 'cl307_adjmain.py',
              'cl307_guard.py', 'cl307_sup.py', 'cl307_portrun.py', 'cl307_fixtures.py', 'cl307_synth.py', 'cl307_probe.py',
              'cl307_cov.py', 'cl307_nsview.py']
UNIT_PROPS = ['MemoryMax=12000000000', 'MemorySwapMax=0', 'TasksMax=512', 'LimitCORE=0', 'Nice=19', 'IOSchedulingClass=idle',
              'CPUAffinity=12-23', 'RuntimeMaxSec=86400']


def sha(b):
    return hashlib.sha256(b).hexdigest()


def baseline():
    """Training baseline from the preflight checkpoint listing (#564): epochs 52, 53, 54 (mtimes)."""
    log = open(os.path.join(T5, 'cl131_post_seed2_tools', 'phase_b', 'ssh_log', '0564_10.4.42.241', 'stdout.txt'), encoding='utf-8').read()
    import datetime
    ts = {}
    for m in re.finditer(r'(\d{4}-\d\d-\d\d) (\d\d:\d\d:\d\d)\.(\d{9}) \+0800 epoch=(\d{3})-', log):
        d = datetime.datetime.strptime(m.group(1) + ' ' + m.group(2), '%Y-%m-%d %H:%M:%S')
        ts[int(m.group(4))] = d.timestamp() + int(m.group(3)) / 1e9
    mins = [(ts[e] - ts[e - 1]) / 60.0 for e in (52, 53, 54)]
    return sum(mins) / 3.0, mins


def bound_map():
    m = {}
    for ln in open(os.path.join(T5, 'cl298_womd_one_forward_port', 'exec', 'deploy_v3.tar.sha256'), encoding='utf-8').read().splitlines()[1:]:
        h, n = ln.split()
        m[os.path.basename(n)] = h
    log = open(os.path.join(T5, 'cl131_post_seed2_tools', 'phase_b', 'ssh_log', '0566_10.4.42.241', 'stdout.txt'), encoding='utf-8').read()
    for h, p in re.findall(r'^([0-9a-f]{64})  (/home/thsxw/cl131/\S+\.py)$', log, re.M):
        if p.startswith(CL131 + '/'):
            m['cl131/' + os.path.basename(p)] = h
        elif p.startswith(CL162 + '/'):
            m['cl162/' + os.path.basename(p)] = h
    return m


def formal_config(bmin, mins, bound):
    seeds = {
        '20261006': {'ledger_root': WR + '/phase_b_r3/ledger_20261006', 'header_sha256': '54f2277a5b8521217dc2f8d066ecbfa7f2c8d6f6ec33746932b5260d4e841fe1',
                     'index_sha256': 'a540ac6f084f4ca96a01b39f148b343a2d430fea234e9d567174e7492bb9dba9',
                     'attestation': {'checkpoint_sha256': '6857f4393a3c3301e41baed28f105e649e34d89e7ce7b8bc362d8809613fe567',
                                     'lineage_sha256': '654a42b0f2b707d3c08919690122eb7a812d8a26f346c978d4ff27478043c3c2', 'epoch': 100,
                                     'path': '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261006-v2/runtime/womd-s20261006-v2/checkpoints/epoch=100-bff8acaf18c8744c3.ckpt',
                                     'basename': 'epoch=100-bff8acaf18c8744c3.ckpt'}},
        '20261007': {'ledger_root': WR + '/phase_b_r3/ledger_20261007', 'header_sha256': 'd1a0bd25ac81db95f7bac65dc919f5a87805a1f3e3580cb7baffa8eafca1f307',
                     'index_sha256': 'e312c05e1b2de6e4a1e1592887542d2357003989f69e6018c898ab6938b682eb',
                     'attestation': {'checkpoint_sha256': '980bb3dc41051df222b9a5234807eb039e18cac84e6d9aecc5d87e169f7cb67d',
                                     'lineage_sha256': 'bbd8a046e5e9f66c7bd4df4c910ee09c4fb614aff32583e14e95a1ef01aa94d0', 'epoch': 100,
                                     'path': '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261007-v2/runtime/womd-s20261007-v2/checkpoints/epoch=100-b5e9a8c4932ad491c.ckpt',
                                     'basename': 'epoch=100-b5e9a8c4932ad491c.ckpt'}}}
    csv = {'FOLDS_WOMD.csv': [WR + '/cl279_port/FOLDS_WOMD.csv', '400fcf4769ed723feec129e0d8dc5e03de3024de320c1d0481bd93a2d104a064'],
           'FEATURES_WOMD_HISTORY.csv': [WR + '/cl279_port/FEATURES_WOMD_HISTORY.csv', '2decaf62a49f8b8423cf1df393949c3eba86bec21c39a814a0d86eb8a7dff792'],
           'FEATURES_WOMD_S0_s20261006.csv': [WR + '/cl279_port/FEATURES_WOMD_S0_s20261006.csv', '7dfd7efe064b55ece4864206552e35d284a6c869a5c867acb48b6d407ce61276'],
           'FEATURES_WOMD_S0_s20261007.csv': [WR + '/cl279_port/FEATURES_WOMD_S0_s20261007.csv', '9e355d5ca2fd95a7497dec3b094ea36003a1fe608aed9966b66866ef0ea435ba']}
    control = '/home/thsxw/cl131/cl298_womd_port/c_run_v3/STAND-IN_CHECKS.json'
    ctl_sha = '4623b21fb7746eac8d47c255576ce1704c9cae27e595a6539393e949ab224993'
    ref = {'cache_root': WR + '/cache', 'cache_index_sha256': 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f',
           'tools_sha256': '914a27ae8607fa77b99972dede32da1370560b8acd0aa15d06750fd5967d6c26', 'workers': 8, 'chunk': 64,
           'seed_order': [20261006, 20261007], 'seeds': seeds}
    return {'task_dir': T, 'work_dir': T + '/work', 'coverage': False, 'python': PY, 'env_dir': ENVD, 'code_dir': T + '/code/cl307',
            'port_dir': T + '/code/port', 'port_config': T + '/code/port/config_c.json', 'cl131_dir': CL131, 'cl162_dir': CL162,
            'cache_root': ref['cache_root'], 'cache_index_sha256': ref['cache_index_sha256'],
            'ledgers': {s: {'root': v['ledger_root'], 'header_sha256': v['header_sha256'], 'index_sha256': v['index_sha256']} for s, v in seeds.items()},
            'csv': csv, 'control_checks': control, 'control_checks_sha256': ctl_sha,
            'cl308_status': '/home/thsxw/cl131/cl308_womd_noise_w1/work/status', 'cl308_chain_pattern': 'cl308_womd_noise_w1/code/chain.sh',
            'cl308_light_stage_tokens': [],
            'training_ckpt_dir': '/home/thsxw/womd_training/cl213/restart_v2/womd-s20261008-v2/runtime/womd-s20261008-v2/checkpoints',
            'training_baseline_min': bmin,
            'training_baseline_source': 'epochs 52-54 (%.3f, %.3f, %.3f min) from checkpoint mtimes read at 2026-11-19 13:04:57 (ssh_log #564), before CL307 work' % tuple(mins),
            'training_ckpt_reserve': 18228455 * 20, 'evo_mount': '/mnt/evo', 'reserve_bytes': 2_000_000_000, 'active_limit_s': 28800,
            'peak_memory_estimate': 6_000_000_000,
            'count_estimate': {'final_scenes': 5858, 'replaceable': 4972, 'own_swap_rows_per_seed': 2344300, 'donor_swap_rows_per_seed': 2344286,
                               'pass2_lanes': 200, 'note': 'counts from CL298 v3 timing (CODE_FREEZE_CL298_v3.md:60); independently re-derived in the run'},
            'adj': {'csv': csv, 'control_checks': control, 'control_checks_sha256': ctl_sha, 'bound_sha256': bound, 'reserve_bytes': 2_000_000_000,
                    'expect_workers': 8, 'expect_numpy': '2.2.6', 'expect_threads': '4'},
            'ref': ref}


def tar_bytes(files):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w', format=tarfile.USTAR_FORMAT) as t:
        for name, data in sorted(files.items()):
            ti = tarfile.TarInfo(name)
            ti.size = len(data)
            ti.mtime = 1795392000
            ti.mode = 0o644
            ti.uid = ti.gid = 0
            ti.uname = ti.gname = ''
            t.addfile(ti, io.BytesIO(data))
    return buf.getvalue()


def main():
    os.makedirs(OUT, exist_ok=True)
    bmin, mins = baseline()
    bound = bound_map()
    files = {}
    for f in CODE_FILES:
        files['cl307/' + f] = open(os.path.join(HERE, 'code', f), 'rb').read()
    files['extract_v3.py'] = open(os.path.join(HERE, 'extract_v3.py'), 'rb').read()
    files['prep_rehearsal.py'] = open(os.path.join(HERE, 'prep_rehearsal.py'), 'rb').read()
    v3 = os.path.join(T5, 'cl298_womd_one_forward_port', 'exec')
    files['deploy_v3.tar'] = open(os.path.join(v3, 'deploy_v3.tar'), 'rb').read()
    files['deploy_v3.tar.sha256'] = open(os.path.join(v3, 'deploy_v3.tar.sha256'), 'rb').read()
    cfg = formal_config(bmin, mins, bound)
    files['sup_formal.json'] = (json.dumps(cfg, indent=1, sort_keys=True) + '\n').encode('utf-8')
    sums = ''.join('%s  %s\n' % (sha(d), n) for n, d in sorted(files.items()))
    files['SHA256SUMS'] = sums.encode('utf-8')
    tb = tar_bytes(files)
    open(os.path.join(OUT, 'cl307_bundle.tar'), 'wb').write(tb)
    open(os.path.join(OUT, 'SHA256SUMS_bundle.txt'), 'w', encoding='utf-8', newline='\n').write(sums + '%s  cl307_bundle.tar\n' % sha(tb))
    b64 = base64.b64encode(tb).decode('ascii')
    unit = ' '.join('-p %s' % p for p in UNIT_PROPS)
    stage = r'''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Ins
T=%(T)s; PY=%(PY)s
test -e $T && { echo "STOP: $T exists"; exit 3; }
df -B1 /home | tail -1
mkdir $T && mkdir $T/code && cd $T/code
base64 -d > cl307_bundle.tar <<'B64'
%(B64)s
B64
echo "%(TSHA)s  cl307_bundle.tar" | sha256sum -c - || { echo "STOP: bundle digest"; exit 4; }
tar -xf cl307_bundle.tar && sha256sum -c SHA256SUMS | grep -v ': OK$'; sha256sum -c --quiet SHA256SUMS || { echo "STOP: member digest"; exit 4; }
nice -n 19 $PY -I -B extract_v3.py deploy_v3.tar deploy_v3.tar.sha256 $T/code/port || exit 4
chmod -R a-w $T/code
mkdir $T/rehearsal
cd $T/rehearsal && OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4 CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c3 \
  $PY -B -s $T/code/prep_rehearsal.py $T > $T/rehearsal/STAND-IN_prep.out 2> $T/rehearsal/STAND-IN_prep.err; echo "prep rc=$?"
tail -n 5 $T/rehearsal/STAND-IN_prep.out; tail -c 1500 $T/rehearsal/STAND-IN_prep.err
ls $T $T/code $T/rehearsal
date -Ins
''' % {'T': T, 'PY': PY, 'B64': b64, 'TSHA': sha(tb)}
    open(os.path.join(OUT, 's_10_stage.sh'), 'w', encoding='utf-8', newline='\n').write(stage)
    for name, cfgp, work in (('s_20_rehearsal.sh', T + '/rehearsal/sup_rehearsal.json', T + '/rehearsal/work'),
                             ('s_30_formal.sh', T + '/code/sup_formal.json', T + '/work')):
        run = r'''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Ins
T=%(T)s; PY=%(PY)s; W=%(W)s
test -e $W && { echo "STOP: $W exists"; exit 3; }
mkdir $W
export XDG_RUNTIME_DIR=/run/user/$(id -u)
U=cl307-%(KIND)s-$(date +%%s)
systemd-run --user --unit=$U --collect %(UNIT)s -p StandardOutput=file:$W/STAND-IN_sup_stdout.txt -p StandardError=file:$W/STAND-IN_sup_stderr.txt \
  --working-directory=$W $PY -I -B $T/code/cl307/cl307_sup.py %(CFG)s
echo "unit $U"; echo $U > $W/STAND-IN_unit_name.txt
sleep 20; ls $W; cat $W/artifacts/STAND-IN_supervisor.log 2>/dev/null | tail -n 20
date -Ins
''' % {'T': T, 'PY': PY, 'W': work, 'CFG': cfgp, 'UNIT': unit, 'KIND': 'rehearsal' if 'rehearsal' in name else 'formal'}
        open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n').write(run)
    print('bundle', sha(tb), len(tb), 'baseline_min', round(bmin, 4), [round(x, 3) for x in mins], 'bound', len(bound))
    _update(cfg, files)


UPDATE_SH = r'''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Ins
T=%(T)s; PY=%(PY)s; CV=%(CV)s
test -e $CV && { echo "STOP: $CV exists"; exit 3; }
mkdir $CV && cd $CV
base64 -d > code.tar <<'B64'
%(B64)s
B64
echo "%(TSHA)s  code.tar" | sha256sum -c - || exit 4
tar -xf code.tar && sha256sum -c --quiet SHA256SUMS || { echo "STOP: member digest"; exit 4; }
chmod -R a-w $CV
$PY -I -B - <<'PYX'
import json
r = json.load(open('%(T)s/rehearsal/sup_rehearsal.json'))
r['code_dir'] = '%(CV)s/cl307'
r['work_dir'] = '%(T)s/rehearsal/work_v%(V)d'
json.dump(r, open('%(T)s/rehearsal/sup_rehearsal_v%(V)d.json', 'x'), indent=1, sort_keys=True)
print('CL307-UPDATE ok v%(V)d')
PYX
ls $CV $CV/cl307 | head -30
date -Ins
'''

RUN_SH = r'''nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Ins
T=%(T)s; PY=%(PY)s; W=%(W)s
test -e $W && { echo "STOP: $W exists"; exit 3; }
mkdir $W
export XDG_RUNTIME_DIR=/run/user/$(id -u)
U=cl307-%(KIND)s-v%(V)d-$(date +%%s)
systemd-run --user --unit=$U --collect %(UNIT)s -p StandardOutput=file:$W/STAND-IN_sup_stdout.txt -p StandardError=file:$W/STAND-IN_sup_stderr.txt --working-directory=$W $PY -I -B %(CV)s/cl307/cl307_sup.py %(CFG)s
echo "unit $U"; echo $U > $W/STAND-IN_unit_name.txt
sleep 20; ls $W; tail -n 20 $W/artifacts/STAND-IN_supervisor.log 2>/dev/null | cut -c1-300
date -Ins
'''


def _update(cfg, files):
    """Versioned code update: a fresh T/code_vN (the frozen port extraction stays at T/code/port)."""
    ver = int(os.environ.get('CL307_CODE_VERSION', '0'))
    if ver < 2:
        return
    nl = '\n'
    cv = '%s/code_v%d' % (T, ver)
    cfg2 = dict(cfg, code_dir=cv + '/cl307', work_dir=(T + '/work_v%d' % ver) if ver >= 6 else cfg['work_dir'])
    upd = {('cl307/' + f): files['cl307/' + f] for f in CODE_FILES}
    upd['sup_formal.json'] = (json.dumps(cfg2, indent=1, sort_keys=True) + nl).encode('utf-8')
    sums2 = ''.join('%s  %s%s' % (sha(d), n, nl) for n, d in sorted(upd.items()))
    upd['SHA256SUMS'] = sums2.encode('utf-8')
    tb2 = tar_bytes(upd)
    open(os.path.join(OUT, 'code_v%d.tar' % ver), 'wb').write(tb2)
    with open(os.path.join(OUT, 'SHA256SUMS_code_v%d.txt' % ver), 'w', encoding='utf-8', newline=nl) as f:
        f.write(sums2 + '%s  code_v%d.tar%s' % (sha(tb2), ver, nl))
    script = UPDATE_SH % {'T': T, 'PY': PY, 'CV': cv, 'V': ver, 'B64': base64.b64encode(tb2).decode('ascii'), 'TSHA': sha(tb2)}
    with open(os.path.join(OUT, 's_15_update_v%d.sh' % ver), 'w', encoding='utf-8', newline=nl) as f:
        f.write(script)
    unit = ' '.join('-p %s' % p for p in UNIT_PROPS)
    for name, cfgp, work, kind in (('s_21_rehearsal_v%d.sh' % ver, T + '/rehearsal/sup_rehearsal_v%d.json' % ver, T + '/rehearsal/work_v%d' % ver, 'rehearsal'),
                                   ('s_31_formal_v%d.sh' % ver, cv + '/sup_formal.json', cfg2['work_dir'], 'formal')):
        run = RUN_SH % {'T': T, 'PY': PY, 'W': work, 'CFG': cfgp, 'UNIT': unit, 'KIND': kind, 'V': ver, 'CV': cv}
        with open(os.path.join(OUT, name), 'w', encoding='utf-8', newline=nl) as f:
            f.write(run)
    print('code_v%d' % ver, sha(tb2))


if __name__ == '__main__':
    main()
