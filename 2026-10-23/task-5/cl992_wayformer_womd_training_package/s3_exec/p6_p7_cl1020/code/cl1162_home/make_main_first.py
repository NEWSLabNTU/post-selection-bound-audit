"""On the PC: the scripts of "main ledgers first" (dispatch CL1038).  Nothing is sent or run here.
make_main_first.py seed OUT_DIR SS P6_MANIFEST [SITE_JSON]    hold seed 06's chain, run segments 1 and 2 of seed SS, let the chain go on
make_main_first.py hold OUT_DIR NAME AFTER [SITE_JSON]        hold seed 06's chain after segment AFTER exactly, and the step that lets it go on
Seed SS gets what seed 06 got: the code folders code_s06 (segment 1) and code_p7g (segment 2), the released handover.py, the allocator, the threshold of
segment 1 and the rule for the threshold of segment 2.  Its own are seed, checkpoint, configs and P6 manifest."""
import hashlib
import io
import json
import sys
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(H / 'code'))
import make_handover_package as K  # noqa: E402

HERE = Path(__file__).resolve().parent
W = '/mnt/evo/thsxw/womd_eval/wf_p7_cl1020'
SITE = dict(p7=W, p6='/mnt/evo/thsxw/womd_eval/wf_p6_cl1020', python=K.PY, session='wfp7_', poll_seconds=15, step_poll_seconds=5, max_polls=None, nvidia_smi='nvidia-smi',
            code_1=W + '/code_s06', code_1_manifest='1af7b7669f3597777890b5bd064bab827f2ce8945329aac75c22e673ae9ff076',
            code_2=W + '/code_p7g', code_2_manifest='89d17248a9e76c216f988c89614031e80a40ae4b076cd0b4a0458336ee9190d0',
            min_free_mib=22928, allocator='expandable_segments:True', fit_exit='/home/thsxw/cl788/wayformer_nuplan_policy31_fit_cl1019_a01/EXIT.json',
            chain=W + '/waiter_s06_later', chain_release=W + '/RELEASE/RELEASE_P7_S06_LATER.json', segment={}, tool={}, gates_code=None, sets=None)      # sets: CL1162 proposal; None = p7 + '/sets'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def dumps(doc):
    return json.dumps(doc, indent=1, sort_keys=True).encode()


def sums(files):
    return ''.join('%s  %s\n' % (sha(d), n) for n, d in files)


def tmux(s, name, command):
    return f"""if tmux has-session -t '={s['session']}{name}' 2>/dev/null; then echo "STOP tmux session exists"; exit 2; fi
tmux new-session -d -s {s['session']}{name} "{command}"
"""


def refuse(paths):
    return 'for x in %s; do if [ -e $x ]; then echo "STOP exists: $x"; exit 2; fi; done\n' % ' '.join(paths)


def step(s, name, config, files=(), refused=()):
    """One self-contained script: puts the step program, its config and its files into a new folder, checks them, starts the step in tmux."""
    work, pkg = '%s/%s' % (s['p7'], name), '%s/%s_package' % (s['p7'], name)
    cfg = dumps(dict(config, work=work, poll_seconds=s['step_poll_seconds'], max_polls=s['max_polls'], chain=s['chain'], release=s['chain_release']))
    files = [('card_step.py', (HERE / 'card_step.py').read_bytes()), ('STEP.json', cfg)] + list(files)
    return cfg, f"""# {name}: one step of dispatch CL1038, only after the coordinator's release; refuses existing paths, sends no signal, deletes nothing
set -u
export LC_ALL=C.UTF-8
nvidia-smi
date '+%F %T %z'
{refuse([work, pkg, *refused])}mkdir {pkg}
{s['python']} -I -B - <<'PY'
import io, tarfile
tarfile.open(fileobj=io.BytesIO(bytes.fromhex('{K.hexes(files)}'))).extractall('{pkg}')
PY
( cd {pkg} && sha256sum -c <<'SUMS'
{sums(files)}SUMS
) || {{ echo "STOP package differs"; exit 2; }}
{tmux(s, name, f"exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 nice -n 10 {s['python']} -B -s {pkg}/card_step.py {pkg}/STEP.json {sha(cfg)}")}sleep 5
cat {work}/events.jsonl
date '+%F %T %z'
""".encode()


def seed(s, ss, manifest):
    """-> {file name: bytes}"""
    p7, number, out = s['p7'], 20261000 + int(ss), {}
    doc = json.loads(manifest)
    assert doc['seed'] == number and ss != '06'
    rows = {r['name']: r['sha256'] for r in doc['files']}
    (ck,), cf = [n for n in rows if n.startswith('checkpoint/')], 'configs/womd-s%d-v1-application-corrected.json' % number
    # segment 1: seed 06's released parameters with this seed's own files
    old = json.loads((H / 'release_seg1x_T22928/RELEASE_P7_S06_X.json').read_bytes())
    sets = s['sets'] or p7 + '/sets'
    landing, place = '%s/s%s' % (s['p6'], ss), '%s/s%s_' % (sets, ss)
    params = dict(old['segments'][0], **s['segment'], seed=number, landing=landing, landing_manifest_sha256=sha(manifest), checkpoint=ck, checkpoint_sha256=rows[ck],
                  config=cf, config_sha256=rows[cf], output=place + 'reference_xy30')
    release = dumps(dict(release='P7 seed %s, segment 1: formal xy30 reference, allocator %s' % (ss, s['allocator']), seed=number, segments=[params],
                         code_manifest_sha256=s['code_1_manifest'], card=dict(rule='ours_absent_free', min_free_mib=s['min_free_mib'])))
    name, one = 'RELEASE_P7_S%s.json' % ss, '%s/waiter_s%s' % (p7, ss)
    side = ('%s  %s\n' % (sha(release), name)).encode()
    waiter = dumps(dict(json.loads((H / 'release_seg1x_T22928/WAITER_CONFIG_S06_X.json').read_bytes()), seed=number, release='%s/RELEASE/%s' % (p7, name), work=one,
                        output_root=sets, python=s['python'], fit_exit=s['fit_exit'], nvidia_smi=s['nvidia_smi'], poll_seconds=s['poll_seconds']))
    out.update({name: release, name + '.sha256': side, 'WAITER_CONFIG_S%s.json' % ss: waiter, 'PREFLIGHT_PARAMS_S%s.json' % ss: dumps(params)})
    pkg = '%s/s%s_main_first_2_start_package' % (p7, ss)
    setting = 'PYTORCH_CUDA_ALLOC_CONF=' + s['allocator']
    out['arm_segment_1_241.sh'] = f"""# run by the start step: segment 1 of seed {ss}; the waiter first, its allocator setting read back, the release file last
set -u
{refuse([one, one + '.json', f'{p7}/RELEASE/{name}', f'{p7}/RELEASE/{name}.sha256', place + 'reference_xy30', place + 'full_actions'])}( cd {s['code_1']} && echo "{s['code_1_manifest']}  CODE_MANIFEST.sha256" | sha256sum -c && sha256sum -c --quiet CODE_MANIFEST.sha256 ) || {{ echo "STOP code differs"; exit 2; }}
cp -n {pkg}/WAITER_CONFIG_S{ss}.json {one}.json
{tmux(s, f's{ss}_reference', f"exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 {setting} nice -n 5 {s['python']} -B -s {s['code_1']}/waiter.py {one}.json {sha(waiter)}")}sleep 8
P=$({s['python']} -I -c "import json; print(json.loads(open('{one}/events.jsonl').readline())['pid'])")
tr '\\0' '\\n' < /proc/$P/environ | grep -x '{setting}' || {{ echo "STOP the allocator setting did not reach the waiter; no release is placed"; exit 3; }}
cp -n {pkg}/{name} {pkg}/{name}.sha256 {p7}/RELEASE/
( cd {p7}/RELEASE && sha256sum -c {name}.sha256 ) || exit 2
cat {one}/events.jsonl
date '+%F %T %z'
""".encode()
    # segment 2: the released hand-over program with the tool that writes a release of segment 2 only
    tool = (HERE / 'make_main_release.py').read_bytes()
    hand, main = '%s/handover_s%s_main' % (p7, ss), '%s/waiter_s%s_main' % (p7, ss)
    cfg = json.loads(K.config('waiter_s%s' % ss, s['allocator']))
    cfg.update(ss=ss, seed=number, segment_1_exit=one + '/EXIT.json', reference=place + 'reference_xy30', input_gates=p7 + '/sets/input_gates', tool=pkg + '/make_main_release.py',
               tool_sha256=sha(tool), p6_manifest=landing + '/MANIFEST.json', p6_manifest_sha256=sha(manifest), fit_exit=s['fit_exit'], site=pkg + '/SITE.json', work=hand,
               release_out=hand + '/release', later_waiter=main, poll_seconds=s['poll_seconds'])
    if s['gates_code']:
        cfg['input_gates_code_sha256'] = s['gates_code']
    cfg = dumps(cfg)
    out.update({'HANDOVER_CONFIG_S%s.json' % ss: cfg, 'SITE.json': dumps(dict(s['tool'], allocator=s['allocator'], **({'sets': sets} if s['sets'] else {})))})
    out['start_handover_241.sh'] = f"""# run by the start step: the released hand-over program waits for segment 1 of seed {ss}, then arms segment 2
set -u
{refuse([hand, main, main + '.json', f'{p7}/RELEASE/RELEASE_P7_S{ss}_MAIN.json'])}{tmux(s, f's{ss}_handover', f"exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 nice -n 10 {s['python']} -B -s {pkg}/handover.py {pkg}/HANDOVER_CONFIG_S{ss}.json {sha(cfg)}")}sleep 3
cat {hand}/events.jsonl
date '+%F %T %z'
""".encode()
    inside = [(n, out[n]) for n in sorted(out) if not n.startswith('PREFLIGHT')] + [('handover.py', (K.T / 'handover.py').read_bytes()), ('make_main_release.py', tool)]
    # the three steps
    aside = s['chain_release'] + '.held_for_s' + ss
    base = 's%s_main_first_' % ss
    out['STEP_1_PAUSE.json'], out['step_1_pause_241.sh'] = step(s, base + '1_pause', dict(step='pause', aside=aside, after=0, exact=False), refused=[aside])
    scripts = [[pkg + '/' + n, sha(out[n])] for n in ('arm_segment_1_241.sh', 'start_handover_241.sh')]
    out['STEP_2_START.json'], out['step_2_start_241.sh'] = step(s, base + '2_start', dict(
        step='start', aside=aside, before='%s/%s1_pause' % (p7, base), landing=landing, manifest_sha256=sha(manifest), preflight_console='%s/preflight_s%s_console.txt' % (p7, ss),
        scripts=scripts, segment_1=one, handover=hand, main=main, sealed=[place + 'reference_xy30', place + 'full_actions']), inside)
    out['STEP_3_RESUME.json'], out['step_3_resume_241.sh'] = step(s, base + '3_resume', dict(step='resume', aside=aside, before='%s/%s2_start' % (p7, base)))
    pre = out['PREFLIGHT_PARAMS_S%s.json' % ss]
    out['preflight_241.sh'] = f"""# after P6 of seed {ss} lands: strict load of the moved checkpoint and 8 windows on the CPU; no GPU, no prediction stored
set -u
nvidia-smi
date '+%F %T %z'
{refuse([f'{p7}/preflight_s{ss}.json', f'{p7}/preflight_s{ss}_console.txt'])}{s['python']} -I -B - <<'PY'
open('{p7}/preflight_s{ss}.json', 'xb').write(bytes.fromhex('{pre.hex()}'))
PY
cd {p7}
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 MKL_NUM_THREADS=4 TMPDIR=/tmp
( nice -n 19 {s['python']} -B -s {s['code_1']}/preflight_cpu.py {p7}/preflight_s{ss}.json {sha(pre)} 8; echo "PREFLIGHT_RC $?" ) > {p7}/preflight_s{ss}_console.txt 2>&1
cat {p7}/preflight_s{ss}_console.txt
date '+%F %T %z'
""".encode()
    return out


def hold(s, name, after):
    aside, out = '%s.held_%s' % (s['chain_release'], name), {}
    out['STEP_HOLD.json'], out['step_hold_241.sh'] = step(s, 'hold_%s' % name, dict(step='pause', aside=aside, after=int(after), exact=True), refused=[aside])
    out['STEP_LET_GO.json'], out['step_let_go_241.sh'] = step(s, 'let_go_%s' % name, dict(step='resume', aside=aside, before='%s/hold_%s' % (s['p7'], name)))
    return out


def build(kind, args, change=None):
    s = dict(SITE, **(change or {}))
    assert set(s) == set(SITE)
    return seed(s, args[0], Path(args[1]).read_bytes()) if kind == 'seed' else hold(s, *args)


if __name__ == '__main__':
    kind, target, args = sys.argv[1], Path(sys.argv[2]), sys.argv[3:]
    files = build(kind, args[:2], json.loads(Path(args[2]).read_bytes()) if len(args) == 3 else None)
    target.mkdir(parents=True)
    for n, b in files.items():
        with (target / n).open('xb') as handle:
            handle.write(b)
        print(sha(b), len(b), n)
