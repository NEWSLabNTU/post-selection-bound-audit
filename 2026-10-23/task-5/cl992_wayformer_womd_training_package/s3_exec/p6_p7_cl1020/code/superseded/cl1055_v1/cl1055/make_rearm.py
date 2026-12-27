"""On the PC: the one-off scripts of dispatch CL1055.  Nothing is sent or run here.
make_rearm.py segment_1 OUT_DIR [SITE_JSON]    seed 06's xy30 reference (waiter_s06_x) and its hand-over
make_rearm.py ledger OUT_DIR [SITE_JSON]       seed 06's action ledger, the first segment of the later chain (waiter_s06_later)
The start commands are those of release_seg1x_T22928/switch_241.sh, release_handover_s06_x/deploy_and_start_handover_241.sh and make_p7g_release.py."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'cl1038'))
import make_main_first as M  # noqa: E402
K = M.K
HOLD = 300          # seconds; records/HOLD_PERIOD.txt: the lows between two highs lasted 2 to 4 minutes
MORE = dict(gpu_uuid='GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581', hold_seconds=HOLD, handover_package=M.W + '/handover_s06_package', session_x='wfp7_s06_x', session_handover='wfp7_s06_handover',
            session_later='wfp7_s06_later', handover_config='CONFIG_SEED_06.json')


def build(target, s, more):
    p7, setting = s['p7'], 'PYTORCH_CUDA_ALLOC_CONF=' + s['allocator']
    start = lambda code, waiter: f"exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 {setting} nice -n 5 {s['python']} -B -s {code}/waiter.py {p7}/{waiter}.json CONFIG_SHA256"
    one = target == 'segment_1'
    waiter, name = ('waiter_s06_x', 'RELEASE_P7_S06_X.json') if one else ('waiter_s06_later', 'RELEASE_P7_S06_LATER.json')
    hand = None
    if one:
        pkg = more['handover_package']
        raw = more.get('handover_config_bytes') or (H / 'release_handover_s06_x/CONFIG_SEED_06.json').read_bytes()
        hand = dict(folder=p7 + '/handover_s06', session=more['session_handover'],
                    command=f"exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 nice -n 10 {s['python']} -B -s {pkg}/handover.py {pkg}/{more['handover_config']} {M.sha(raw)}")
    where = dict(s, chain='%s/%s' % (p7, waiter), chain_release='%s/RELEASE/%s' % (p7, name))
    config = dict(step='rearm', aside=where['chain_release'] + '.waits_for_rearm', session=more['session_x' if one else 'session_later'],
                  command=start(s['code_1'] if one else s['code_2'], waiter), code_manifest_sha256=s['code_1_manifest' if one else 'code_2_manifest'], allocator=setting,
                  output='%s/sets/%s' % (p7, 's06_reference_xy30' if one else 's06_full_actions'), handover=hand, gpu_uuid=more['gpu_uuid'], nvidia_smi=s['nvidia_smi'],
                  hold_seconds=more['hold_seconds'], max_rearms=2)
    cfg, script = M.step(where, 's06_rearm_' + target, config, [('rearm.py', (HERE / 'rearm.py').read_bytes())])
    assert script.count(b'/card_step.py ') == 1
    return {'STEP_REARM.json': cfg, 'step_rearm_241.sh': script.replace(b'/card_step.py ', b'/rearm.py ').replace(b'one step of dispatch CL1038', b'one step prepared under dispatch CL1055')}


H = M.H
if __name__ == '__main__':
    target, out = sys.argv[1], Path(sys.argv[2])
    assert target in ('segment_1', 'ledger')
    files = build(target, dict(M.SITE), dict(MORE))
    out.mkdir(parents=True)
    for n, b in files.items():
        (out / n).write_bytes(b)
        print(M.sha(b), len(b), n)
