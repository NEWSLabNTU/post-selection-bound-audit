"""The release of zero gates and positive sets of one seed, from its sealed full action ledger: waiter config, release file with sidecar, and the script that places and arms them.
make_later_release.py OUT_DIR SS P6_MANIFEST REF_SEAL GATES_SEAL LEDGER_SEAL MIN_FREE_MIB FIT_EXIT [SITE_JSON]
Basis: make_p7g_release.py; the action ledger is not a segment any more, its seal digest is an argument (patch_later_release.py)."""
import hashlib
import json
import sys
from pathlib import Path

SITE = dict(p6='/mnt/evo/thsxw/womd_eval/wf_p6_cl1020', p7='/mnt/evo/thsxw/womd_eval/wf_p7_cl1020', code='/mnt/evo/thsxw/womd_eval/wf_p7_cl1020/code_p7g',
            python='/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python', nvidia_smi='nvidia-smi', device='cuda:0', windows=5858,
            index='64cd34cf4b8292fd044593a51c6f8151b08bd523408a5d69b50d73f034672a72', poll_seconds=15, session='wfp7_s%s_later', allocator=None, sets=None)
if len(sys.argv) == 10:
    change = json.loads(Path(sys.argv[9]).read_bytes())
    assert set(change) <= set(SITE)
    SITE.update(change)
BASE = Path(SITE['code'])
P6, P7, PY, INDEX, CODE = (SITE[k] for k in ('p6', 'p7', 'python', 'index', 'code'))
GPU1 = 'GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581'
GATES = P7 + '/sets/input_gates'
SETS = SITE['sets'] or P7 + '/sets'
ALLOC = 'PYTORCH_CUDA_ALLOC_CONF=%s ' % SITE['allocator'] if SITE['allocator'] else ''      # the waiter's segments inherit it
FLOOR = 20 * 10 ** 9
# dispatch order: the 0.1 m group first, then 0.3, 1.0 and 3.0 m
ORDER = [('N1', 0), ('N1b', 0), ('N2', 0), ('N2', 1), ('N1', 1), ('N1b', 1), ('N1', 2), ('N1b', 2), ('N1', 3), ('N1b', 3)]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def new(folder, name, data):
    with (folder / name).open('xb') as handle:
        handle.write(data)
    print(sha(data), len(data), name)


def manifest():
    files = sorted(BASE.rglob('*.py'), key=lambda f: f.relative_to(BASE).as_posix().split('/'))
    return files, b''.join(('%s  %s\n' % (sha(f.read_bytes()), f.relative_to(BASE).as_posix())).encode() for f in files)


def seed(out, ss, p6_manifest, ref_seal, gates_seal, ledger_seal, free, fit):
    number = 20261000 + int(ss)
    man = Path(p6_manifest).read_bytes()
    doc = json.loads(man)
    assert doc['seed'] == number
    rows = {r['name']: r['sha256'] for r in doc['files']}
    (ck,), (cf,) = [n for n in rows if n.startswith('checkpoint/')], [n for n in rows if n == 'configs/womd-s%d-v1-application-corrected.json' % number]
    base = dict(seed=number, device=SITE['device'], windows=SITE['windows'], action_cache=P7 + '/action_cache', action_cache_index_sha256=INDEX, min_free_disk_bytes=FLOOR,
                landing='%s/s%s' % (P6, ss), landing_manifest_sha256=sha(man), checkpoint=ck, checkpoint_sha256=rows[ck], config=cf, config_sha256=rows[cf])
    place = SETS + '/s%s_' % ss
    both = dict(base, ledger=place + 'full_actions', ledger_seal_sha256=ledger_seal, input_gates=GATES, input_gates_seal_sha256=gates_seal)
    zero = dict(both, segment='zero_gates', output=place + 'zero_gates')
    sets = [dict(both, segment='positive', method=m, amplitude_index=a, output='%s%s_a%d' % (place, m, a), zero_gates=zero['output'],
                 zero_gates_seal_sha256='SEAL_OF_SEGMENT_0') for m, a in ORDER]
    _, code_manifest = manifest()
    release = json.dumps(dict(release='P7 seed %s: zero gates R and V, ten positive sets, from the sealed full action ledger; allocator %s' % (ss, SITE['allocator'] or 'default'), seed=number,
                              code_manifest_sha256=sha(code_manifest), card=dict(rule='ours_absent_free', min_free_mib=int(free)),
                              segments=[zero] + sets), indent=1, sort_keys=True).encode()
    name = 'RELEASE_P7_S%s_LATER.json' % ss
    side = ('%s  %s\n' % (sha(release), name)).encode()
    new(out, name, release)
    new(out, name + '.sha256', side)
    cfg = json.dumps(dict(seed=number, gpu_uuid=GPU1, fit_exit=fit, release='%s/RELEASE/%s' % (P7, name), work='%s/waiter_s%s_later' % (P7, ss), poll_seconds=SITE['poll_seconds'],
                          max_polls=None, nvidia_smi=SITE['nvidia_smi'], python=PY, output_root=SETS, allow_no_process=False, sample_seconds=30),
                     indent=1, sort_keys=True).encode()
    new(out, 'WAITER_CONFIG.json', cfg)
    work, session = '%s/waiter_s%s_later' % (P7, ss), SITE['session'] % ss
    new(out, 'arm_and_place_241.sh', f"""# after the coordinator's release: place it and arm the waiter for the later P7 segments of seed {ss}; refuses existing paths
set -u
nvidia-smi
date '+%F %T %z'
df -B1 {P7}
( cd {CODE} && echo "{sha(code_manifest)}  CODE_MANIFEST.sha256" | sha256sum -c && sha256sum -c CODE_MANIFEST.sha256 ) || {{ echo "STOP code differs"; exit 2; }}
echo "{ref_seal}  {place}reference_xy30/SEAL.json" | sha256sum -c || {{ echo "STOP segment 1 seal differs"; exit 2; }}
echo "{ledger_seal}  {place}full_actions/SEAL.json" | sha256sum -c || {{ echo "STOP ledger seal differs"; exit 2; }}
echo "{gates_seal}  {GATES}/SEAL.json" | sha256sum -c || {{ echo "STOP input gates seal differs"; exit 2; }}
for x in {work} {work}.json {P7}/RELEASE/{name}; do if [ -e $x ]; then echo "STOP exists: $x"; exit 2; fi; done
if tmux has-session -t '={session}' 2>/dev/null; then echo "STOP tmux session exists"; exit 2; fi
{PY} -I -B - <<'PY'
open('{work}.json', 'xb').write(bytes.fromhex('{cfg.hex()}'))
PY
tmux new-session -d -s {session} "exec env TMPDIR=/tmp PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=4 {ALLOC}nice -n 5 {PY} -B -s {CODE}/waiter.py {work}.json {sha(cfg)}"
sleep 10
P=$({PY} -I -c "import json; print(json.loads(open('{work}/events.jsonl').readline())['pid'])")
S=$(tr '\\0' '\\n' < /proc/$P/environ | grep '^PYTORCH_CUDA_ALLOC_CONF=')
if [ "$S" != "{ALLOC.strip()}" ]; then echo "STOP the waiter has another allocator setting; no release is placed: $S"; exit 3; fi
echo "ALLOCATOR ${{S:-default}}"
{PY} -I -B - <<'PY'
for path, data in (('{P7}/RELEASE/{name}', '{release.hex()}'), ('{P7}/RELEASE/{name}.sha256', '{side.hex()}')):
    open(path, 'xb').write(bytes.fromhex(data))
PY
( cd {P7}/RELEASE && sha256sum -c {name}.sha256 ) || exit 2
sleep 2
cat {work}/events.jsonl
tmux list-sessions | grep {session}
date '+%F %T %z'
""".encode())


if __name__ == '__main__':
    target = Path(sys.argv[1])
    target.mkdir(parents=True)
    seed(target, *sys.argv[2:9])
