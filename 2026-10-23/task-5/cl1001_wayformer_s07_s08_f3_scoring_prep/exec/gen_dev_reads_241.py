"""CL1001: generate the 241 scripts for the exploratory development reads (supplement 02 placebo x3, owner FDE x3).
usage: python -B gen_dev_reads_241.py test
       python -B gen_dev_reads_241.py real LOCK_JSON_SHA256
test -> records/dev_reads_01/test/: two configs on the 06 synthetic targets, setup_and_launch_test_241.sh (df, new
        roots, exec upload with digests, detached harness runs: placebo then FDE), read_test_241.sh.
real -> records/dev_reads_01/real/: six configs, log.base.md (byte copy of the PC log), stage_launch_real_241.sh
        (stages the log copy, launches one detached driver: placebo 06, 07, 08, then FDE 06, 07, 08; any failure stops
        the driver), status_real_241.sh, collect_real_241.sh (log suffix in base64, summaries, outputs of the reads).
New files only."""
import base64
import hashlib
import json
import sys
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]
T5 = TASK.parent
EXEC = TASK / 'exec'
PC_LOG = T5 / 'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md'
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'
PYTHONPATH = '/home/thsxw/cl812_s07_rehearsal_01/candidate_01'
P = '/home/thsxw/cl1001_placebo_real_01'
F = '/home/thsxw/cl1001_fde_explore_01'
REH = '/home/thsxw/cl1001_placebo_rehearsal_01'
LOCK_PATH = '/home/thsxw/cl1001_delta_wf_lock_01/real_01/DELTA_WF.json'
SYN_LOCK = ('/home/thsxw/cl1001_delta_wf_lock_01/synthetic_01/DELTA_WF_SYNTHETIC.json',
            'e747cfec83fa5a7b5582cd7c11c64b6805d1e41eb050d467403a69bba2abbbb1')
SYN_H5 = ('/home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/run/synthetic.h5',
          'cab9885b6e2152723a35862b213f4ef8f15dc361bfea2d34c66e723df94729fb')
SYN_RECEIPT = {'path': '/home/thsxw/cl812_s06_rehearsal_01/dec05_pair_01/run/score.primary/formal/RECEIPT.json',
               'sha256': '509b277baae16397d97e6a0c0080bc78a40f76b2706dd2e8743406c47fcfc544'}
P8_REF = REH + '/s06_01/SUMMARY.json'
GROUPS = {'path': '/home/thsxw/cl812_s06_production_01/groups.json',
          'sha256': '9fad0f6727af72800210fe1d81eac018b80124a301096d5979bea52abd4add8c'}
CACHE = {'path': '/home/thsxw/cl788/full01_20261130_s05/full/cache',
         'sha256': '7f5ba0c4f391312b862e34e53a885e9d707e7a82efe6b1038bde8a2619ebd90d'}
AGG = {'path': '/home/thsxw/cl131/cl149_gate/ego_scorer.py',
       'sha256': '2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5'}
CORE_SHA = '00ddbf7367f935c97ba439d2f36a9a82341636ab2982a99c7040cc7191f7af40'
SEEDS = {
    '06': dict(seed=20261006, formal={'path': '/home/thsxw/cl812_s06_rehearsal_01/ledgers/formal',
                                      'sha256': '0010142df508811959bb2d0f31118ce3bbcdfcd62e6c643bd2a23e0ef51aff95'},
               receipt={'path': '/home/thsxw/cl812_s06_production_01/real_score_06_01/primary/formal/RECEIPT.json',
                        'sha256': '309dacb555fa5d74afb9ff09e86c362918c0d7b4ca81cf13f068d23f7c5ff4e2'}),
    '07': dict(seed=20261007, formal={'path': '/home/thsxw/cl812_s07_rehearsal_01/ledgers/formal',
                                      'sha256': 'e1ff1f4510f132a03680f6be09d0fa871a5b8409fe65965e43e478497bf14a59'},
               receipt={'path': '/home/thsxw/cl812_s07_rehearsal_01/real_score_07_01/primary/formal/RECEIPT.json',
                        'sha256': 'f62f6ff59cef807e14943bc51287167e5019fdb047279e931be4e6fec0eb7b01'}),
    '08': dict(seed=20261008, formal={'path': '/home/thsxw/cl812_s08_rehearsal_01/ledgers/formal',
                                      'sha256': '23f2999d931aea3be7bf47bd66779e51d908a7cc11ec2df4e437e9023b04a798'},
               receipt={'path': '/home/thsxw/cl812_s08_rehearsal_01/real_score_08_01/primary/formal/RECEIPT.json',
                        'sha256': 'f18243b17c397b533c89ce79c17881eedf13837c5d3eae98a2f3c17d5f19aafc'}),
}
PLACEBO_PURPOSE = 'placebo_donor_ratio_exploratory'
FDE_PURPOSE = 'FDE exploratory, unregistered'
PLACEBO_EXTRA = dict(task='CL1001 supplement 02 (exploratory)',
                     supplement_01_sha256='b5cf327f90bf1f18c01e5c5cb410b8464e5bb6e07d2821e2ef1bed243200ddb8',
                     supplement_02_sha256='c25fe93a35244511f65d99f1b57be3561f9103618a7d2f565345c333a5496b81')
FDE_EXTRA = dict(task='CL1001 owner FDE ruling (exploratory, unregistered)',
                 ruling_record_sha256='6cd90eb6e6bcfdaa3bdd9d58c6ba92bf3da68312a51a9281a71ca04a314195f1',
                 request_record_sha256='55c3a42a1d921490cdcfe6cb228cacdc9a1d79b6dc77a682276f31536eb2320b')
UPLOAD = {P: ['placebo_real.py', 'dev_access_cl1001.py', 'test_dev_scripts_synth.py'],
          F: ['fde_explore.py', 'dev_access_cl1001.py', 'test_dev_scripts_synth.py']}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def cfg_bytes(d):
    return (json.dumps(d, indent=1, sort_keys=True, ensure_ascii=False) + '\n').encode('utf-8')


def put(path, data):
    """bash lines: write PATH from base64 if absent, else require identical bytes; then sha -c."""
    s = sha(data)
    b = base64.b64encode(data).decode()
    return (f'if [ -e {path} ]; then echo "{s}  {path}" | sha256sum -c - || {{ echo "STOP: different file exists {path}"; exit 5; }}; '
            f'else echo \'{b}\' | base64 -d > {path}; fi\n'
            f'echo "{s}  {path}" | sha256sum -c -\n')


def new(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('xb') as f:
        f.write(data)
    print(path.name, sha(data))


HEAD = ('set -eu\numask 077\ndate "+NOW %F %T"\nnvidia-smi --query-gpu=index,utilization.gpu --format=csv,noheader\n'
        'free=$(df -B1 --output=avail /home | tail -1 | tr -d " "); echo avail=$free\n'
        '[ "$free" -gt 20000000000 ] || { echo "STOP: df"; exit 3; }\n')


def exec_setup():
    s = ''
    for root, files in UPLOAD.items():
        s += f'[ -d {root} ] || mkdir -m 700 {root}\n[ -d {root}/exec ] || mkdir -m 700 {root}/exec\n'
        for name in files:
            s += put(f'{root}/exec/{name}', (EXEC / name).read_bytes())
    wf = (EXEC / 'wf_placebo.py').read_bytes()
    s += f'echo "{sha(wf)}  {REH}/exec/wf_placebo.py" | sha256sum -c -\n'
    s += f'echo "{CORE_SHA}  {REH}/exec/cl240_core.py" | sha256sum -c -\n'
    s += f'[ -e {P}/exec/wf_placebo.py ] || cp {REH}/exec/wf_placebo.py {P}/exec/wf_placebo.py\n'
    s += f'[ -e {P}/exec/cl240_core.py ] || cp {REH}/exec/cl240_core.py {P}/exec/cl240_core.py\n'
    s += f'echo "{sha(wf)}  {P}/exec/wf_placebo.py" | sha256sum -c -\n'
    s += f'echo "{CORE_SHA}  {P}/exec/cl240_core.py" | sha256sum -c -\n'
    return s


def placebo_cfg(nn, out_dir, lock, log, score):
    d = SEEDS[nn]
    return dict(seed=d['seed'], formal=d['formal'], groups=GROUPS, cache=CACHE, score={'receipt': score},
                core_dir=P + '/exec', aggregator=AGG, out_dir=out_dir, lock=lock, log=log,
                purpose=PLACEBO_PURPOSE, log_extra=PLACEBO_EXTRA)


def fde_cfg(nn, out_dir, lock, log, score):
    d = SEEDS[nn]
    return dict(seed=d['seed'], formal=d['formal'], groups=GROUPS, score={'receipt': score}, aggregator=AGG,
                out_dir=out_dir, lock=lock, log=log, purpose=FDE_PURPOSE, log_extra=FDE_EXTRA)


def gen_test():
    out = TASK / 'records/dev_reads_01/test'
    lock = {'path': SYN_LOCK[0], 'sha256': SYN_LOCK[1]}
    tlog = P + '/TEST_ACCESS_LOG.md'
    cp = cfg_bytes(placebo_cfg('06', P + '/test_synth_s06_01', lock, tlog, SYN_RECEIPT))
    cf = cfg_bytes(fde_cfg('06', F + '/test_synth_s06_01', lock, tlog, SYN_RECEIPT))
    new(out / 'CFG_TEST_PLACEBO_s06.json', cp)
    new(out / 'CFG_TEST_FDE_s06.json', cf)
    s = HEAD + exec_setup()
    s += put(f'{P}/exec/CFG_TEST_PLACEBO_s06.json', cp) + put(f'{F}/exec/CFG_TEST_FDE_s06.json', cf)
    s += (f'[ -e {tlog} ] || printf "# CL1001 synthetic test log (not the development access log)\\n" > {tlog}\n'
          f'test ! -e {P}/test_synth_s06_01 && test ! -e {F}/test_synth_s06_01 || {{ echo "STOP: test output exists"; exit 6; }}\n'
          f'test ! -e {P}/TEST.rc || {{ echo "STOP: test already launched"; exit 6; }}\n')
    run = (f'cd {P}/exec; export PYTHONPATH={PYTHONPATH}; export CUDA_VISIBLE_DEVICES=; '
           f'nice -n 15 ionice -c2 -n7 {PY} -Bu test_dev_scripts_synth.py {SYN_H5[0]} {SYN_H5[1]} {P}/exec/placebo_real.py '
           f'{P}/exec/CFG_TEST_PLACEBO_s06.json {sha(cp)} {P8_REF} > {P}/TEST_PLACEBO.out 2>&1; r1=$?; '
           f'cd {F}/exec; nice -n 15 ionice -c2 -n7 {PY} -Bu test_dev_scripts_synth.py {SYN_H5[0]} {SYN_H5[1]} '
           f'{F}/exec/fde_explore.py {F}/exec/CFG_TEST_FDE_s06.json {sha(cf)} > {F}/TEST_FDE.out 2>&1; r2=$?; '
           f'echo "$r1 $r2" > {P}/TEST.rc')
    s += f'date "+START test %F %T"\nsetsid nohup bash -c \'{run}\' > /dev/null 2>&1 < /dev/null &\nsleep 3\n'
    s += 'pgrep -u thsxw -af "test_dev_scripts_synth.py" | grep -v pgrep || echo "NO_PROCESS_AFTER_3S"\necho TEST_LAUNCH_END\n'
    new(out / 'setup_and_launch_test_241.sh', s.encode())
    r = ('set -u\ndate "+NOW %F %T"\npgrep -u thsxw -af "test_dev_scripts_synth.py" | grep -v pgrep || echo NO_TEST_PROCESS\n'
         f'echo "== TEST.rc"; cat {P}/TEST.rc 2>/dev/null || echo NO_RC\n'
         f'echo "== TEST_PLACEBO.out"; cat {P}/TEST_PLACEBO.out 2>/dev/null\n'
         f'echo "== TEST_FDE.out"; cat {F}/TEST_FDE.out 2>/dev/null\n'
         f'echo "== TEST_ACCESS_LOG.md"; cat {tlog}\n'
         f'ls -la {P}/test_synth_s06_01 {F}/test_synth_s06_01 2>&1\necho READ_END\n')
    new(out / 'read_test_241.sh', r.encode())


def gen_real(lock_sha):
    out = TASK / 'records/dev_reads_01/real'
    lock = {'path': LOCK_PATH, 'sha256': lock_sha}
    base = PC_LOG.read_bytes()
    new(out / 'log.base.md', base)
    plog, flog = P + '/ACCESS_LOG.md', F + '/ACCESS_LOG.md'
    s = HEAD + exec_setup()
    s += f'echo "{lock_sha}  {LOCK_PATH}" | sha256sum -c -\n'
    steps = []
    for nn in SEEDS:
        c = cfg_bytes(placebo_cfg(nn, f'{P}/s{nn}', lock, plog, SEEDS[nn]['receipt']))
        new(out / f'CFG_PLACEBO_s{nn}.json', c)
        s += put(f'{P}/exec/CFG_PLACEBO_s{nn}.json', c)
        steps.append((f'placebo_s{nn}', P, 'placebo_real.py', f'CFG_PLACEBO_s{nn}.json', sha(c), 'PLACEBO_REAL_DONE'))
    for nn in SEEDS:
        c = cfg_bytes(fde_cfg(nn, f'{F}/s{nn}', lock, flog, SEEDS[nn]['receipt']))
        new(out / f'CFG_FDE_s{nn}.json', c)
        s += put(f'{F}/exec/CFG_FDE_s{nn}.json', c)
        steps.append((f'fde_s{nn}', F, 'fde_explore.py', f'CFG_FDE_s{nn}.json', sha(c), 'FDE_DONE'))
    s += (f'test ! -e {plog} && test ! -e {flog} || {{ echo "STOP: a log copy exists"; exit 6; }}\n'
          f'for d in s06 s07 s08; do test ! -e {P}/$d && test ! -e {F}/$d || {{ echo "STOP: output exists $d"; exit 6; }}; done\n'
          f'test ! -e {P}/REAL.rc || {{ echo "STOP: driver already launched"; exit 6; }}\n'
          f'pgrep -u thsxw -f "placebo_real.py|fde_explore.py|delta_wf_lock.py|scoring_entries.py" && {{ echo "STOP: another CL1001 process runs"; exit 6; }} || true\n')
    s += put(plog, base)
    drv = ['#!/bin/bash', '# CL1001 exploratory development reads: placebo 06/07/08 then FDE 06/07/08; CPU; any failure stops.',
           'set -u', f'export PYTHONPATH={PYTHONPATH}', 'export CUDA_VISIBLE_DEVICES=', f'PY={PY}', f'LOG={P}/RUN_REAL.log',
           f'stop() {{ echo "RUN_STOP $1 $(date \'+%F %T\')" >> $LOG; echo 1 > {P}/REAL.rc; exit 1; }}']
    for name, root, script, cfgname, csha, done in steps:
        if name == 'fde_s06':
            drv.append(f'cp {plog} {flog} || stop "log copy"')
        drv.append(f'echo "START {name} $(date \'+%F %T\')" >> $LOG; cd {root}/exec')
        drv.append(f'nice -n 15 ionice -c2 -n7 "$PY" -Bu {script} {cfgname} {csha} > {root}/{name}.out 2>&1; rc=$?')
        drv.append(f'echo "END {name} rc=$rc $(date \'+%F %T\')" >> $LOG')
        drv.append(f'[ $rc -eq 0 ] && grep -q "^{done} " {root}/{name}.out || stop "{name}"')
    drv.append(f'echo "RUN_DONE $(date \'+%F %T\')" >> $LOG; echo 0 > {P}/REAL.rc')
    d = ('\n'.join(drv) + '\n').encode()
    new(out / 'run_real_241.sh', d)
    s += put(f'{P}/exec/run_real_241.sh', d)
    s += (f'date "+START real %F %T"\nsetsid nohup bash {P}/exec/run_real_241.sh > /dev/null 2>&1 < /dev/null &\nsleep 3\n'
          f'cat {P}/RUN_REAL.log 2>/dev/null; pgrep -u thsxw -af "run_real_241.sh|placebo_real.py" | grep -v pgrep || echo NO_PROCESS_AFTER_3S\n'
          'echo REAL_LAUNCH_END\n')
    new(out / 'stage_launch_real_241.sh', s.encode())
    st = ('set -u\ndate "+NOW %F %T"\npgrep -u thsxw -af "run_real_241.sh|placebo_real.py|fde_explore.py" | grep -v pgrep || echo NO_PROCESS\n'
          f'echo "== RUN_REAL.log"; cat {P}/RUN_REAL.log 2>/dev/null\necho "== REAL.rc"; cat {P}/REAL.rc 2>/dev/null || echo NO_RC\n'
          f'for f in {P}/placebo_s06.out {P}/placebo_s07.out {P}/placebo_s08.out {F}/fde_s06.out {F}/fde_s07.out {F}/fde_s08.out; do '
          '[ -e $f ] && { echo "== tail $f"; tail -c 600 $f | grep -v "^SUMMARY "; echo; }; done\necho STATUS_END\n')
    new(out / 'status_real_241.sh', st.encode())
    n = len(base)
    col = ('set -u\ndate "+NOW %F %T"\npgrep -u thsxw -af "run_real_241.sh|placebo_real.py|fde_explore.py" | grep -v pgrep || echo NO_PROCESS\n'
           f'echo "== REAL.rc"; cat {P}/REAL.rc 2>/dev/null || echo NO_RC\necho "== RUN_REAL.log"; cat {P}/RUN_REAL.log\n'
           f'L={flog}; [ -e $L ] || L={plog}; echo "== LOG_COPY $L"\n'
           f'echo "PREFIX_EXPECTED {sha(base)}"; echo "PREFIX_GOT $(head -c {n} $L | sha256sum | cut -c1-64)"\n'
           'echo "== SUFFIX_B64"; tail -c +' + str(n + 1) + ' $L | base64 -w0; echo\n'
           f'for name in placebo_s06 placebo_s07 placebo_s08; do echo "== OUT $name"; cat {P}/$name.out 2>/dev/null; done\n'
           f'for name in fde_s06 fde_s07 fde_s08; do echo "== OUT $name"; cat {F}/$name.out 2>/dev/null; done\n'
           f'for d in {P}/s06 {P}/s07 {P}/s08 {F}/s06 {F}/s07 {F}/s08; do echo "== DIR $d"; ls -la $d 2>&1; '
           'for j in CHECK_SPLIT.json ACCESS.json READ_COUNTS.json SUMMARY.json; do [ -e $d/$j ] && { echo "-- $j"; cat $d/$j; echo; sha256sum $d/$j; }; done; done\n'
           f'sha256sum {P}/exec/* {F}/exec/*\necho COLLECT_END\n')
    new(out / 'collect_real_241.sh', col.encode())


if __name__ == '__main__':
    if sys.argv[1] == 'test':
        gen_test()
    elif sys.argv[1] == 'real':
        gen_real(sys.argv[2])
    else:
        raise SystemExit('usage')
