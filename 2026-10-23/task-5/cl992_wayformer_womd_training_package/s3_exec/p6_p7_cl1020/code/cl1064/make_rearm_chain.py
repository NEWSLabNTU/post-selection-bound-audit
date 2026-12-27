"""On the PC: the one-off step "the rest of a chain after lack of memory" (gate CL1064 section 4).  Nothing is sent or run here.
make_rearm_chain.py OUT_DIR SS [NEXT_STEP_SCRIPT]
SS: the seed whose later chain (waiter_sSS_later) is watched.  NEXT_STEP_SCRIPT: the script with which the later step of the next seed was sent; its folder,
session and command are taken from that script.  The waiter's command is the one the released tools write (make_p7g_release.py, make_later_release.py)."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE.parent / 'cl1038'), str(HERE.parent / 'cl1055')]
import make_main_first as M  # noqa: E402
MORE = dict(gpu_uuid='GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581', hold_seconds=300, watch_seconds=15, look_after_seconds=20, session_later='wfp7_s%s_later')


def following(text, seconds):
    """Folder, session and command of a step that was sent with this script."""
    (session, command), = re.findall(r'^tmux new-session -d -s (\S+) "(exec [^"]*/later_step\.py [^"]*)"$', text, re.M)
    folder = re.search(r'/later_step\.py (\S+)_package/STEP\.json ', command).group(1)
    return dict(folder=folder, session=session, command=command, look_after_seconds=seconds)


def build(ss, s, more, next_script=None):
    p7, setting, waiter = s['p7'], 'PYTORCH_CUDA_ALLOC_CONF=' + s['allocator'], 'waiter_s%s_later' % ss
    where = dict(s, chain='%s/%s' % (p7, waiter), chain_release='%s/RELEASE/RELEASE_P7_S%s_LATER.json' % (p7, ss))
    config = dict(step='rearm_chain', aside=where['chain_release'] + '.waits_for_rearm', session=more['session_later'] % ss, code_manifest_sha256=s['code_2_manifest'], allocator=setting,
                  command=f"exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 {setting} nice -n 5 {s['python']} -B -s {s['code_2']}/waiter.py {p7}/{waiter}.json CONFIG_SHA256",
                  gpu_uuid=more['gpu_uuid'], nvidia_smi=s['nvidia_smi'], hold_seconds=more['hold_seconds'], watch_seconds=more['watch_seconds'],
                  next=following(next_script, more['look_after_seconds']) if next_script else None)
    files = [('rearm_chain.py', (HERE / 'rearm_chain.py').read_bytes()), ('rearm.py', (HERE.parent / 'cl1055/rearm.py').read_bytes())]
    cfg, script = M.step(where, 's%s_rearm_chain' % ss, config, files)
    assert script.count(b'/card_step.py ') == 1
    return {'STEP_REARM_CHAIN.json': cfg, 'step_rearm_chain_241.sh': script.replace(b'/card_step.py ', b'/rearm_chain.py ').replace(b'one step of dispatch CL1038', b'one step prepared under gate CL1064')}


if __name__ == '__main__':
    out, ss = Path(sys.argv[1]), sys.argv[2]
    files = build(ss, dict(M.SITE), dict(MORE), Path(sys.argv[3]).read_text(encoding='utf-8') if len(sys.argv) == 4 else None)
    out.mkdir(parents=True)
    for n, b in files.items():
        with (out / n).open('xb') as h:
            h.write(b)
        print(M.sha(b), len(b), n)
