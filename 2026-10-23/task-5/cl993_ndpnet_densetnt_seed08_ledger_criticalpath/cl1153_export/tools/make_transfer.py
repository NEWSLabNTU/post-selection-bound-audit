"""CL1156: configs and the scripts for both hosts. Usage: python -B make_transfer.py NN. Writes new files only, and records the plan's digest."""
import base64, gzip, hashlib, io, json, sys, tarfile, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; nn = sys.argv[1]; C = H / 'code_cl1156'
NAS = '/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay'; ROOT = '/home/thsxw/womd_recv_v1'; W241 = f'{ROOT}/cl1156_work'
cfg = dict(source='/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/cl1153_recv_export/full', relay=NAS, landing=f'{ROOT}/densetnt', receipts=f'{W241}/receipts', rows=3299254, seeds=[20261006, 20261007, 20261008],
           floor_bytes=460_000_000_000, wait_seconds=7200)
conf = (json.dumps(cfg, indent=1) + '\n').encode(); (C / 'config_cl1156.json').open('xb').write(conf)
plan = (H / 'ACCEPTANCE_PLAN_CL1156.md').read_bytes(); job241 = f'''# CL1156 on 241: the failure cases first; only when all pass, land the files, check every digest again, write the marker. CPU only, nice 19. Deletes nothing.
set -u
W={W241}; export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=
free() {{ df -B1 --output=avail /home | tail -1 | tr -d ' '; }}
log() {{ echo "$(date -Is) $*"; }}
end() {{ log "JOB_END $1 rc=$2 free $(free)"; echo "$(date -Is) $1 rc=$2" > "$W/ENDED_${{TAG:-01}}"; exit "$2"; }}
step() {{ n=$1; shift; log "STEP $n free $(free)"; nice -n 19 python3 -B "$@"; rc=$?; log "STEP_EXIT $n $rc"; [ "$rc" = 0 ] || end "failed $n" "$rc"; }}
log "JOB_START pid $$ load $(cut -d' ' -f1-3 /proc/loadavg)"
if [ ! -e "$W/MUST_FAIL_PASSED" ]; then step must_fail "$W/code/must_fail_cl1156.py" "$W/test_${{TAG:-01}}"; date -Is > "$W/MUST_FAIL_PASSED"; fi
step land "$W/code/copy_verified.py" land "$W/code/config_cl1156.json"
step check "$W/code/copy_verified.py" check "$W/code/config_cl1156.json"
step finalize "$W/code/copy_verified.py" finalize "$W/code/config_cl1156.json"
ls -l --time-style=full-iso {ROOT}/densetnt; end "landed, checked, marked" 0
'''.encode(); (C / 'land_job.sh').open('xb').write(job241)
job133 = f'''# CL1156 on 133: the three verified exports and their lists to the share. CPU only, nice 19. Deletes nothing.
set -u
W={NAS}/cl1156_work; export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=; PY=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/venv/bin/python
echo "$(date -Is) JOB_START pid $$ share free $(df -B1 --output=avail {NAS} | tail -1 | tr -d ' ')"
nice -n 19 "$PY" -B "$W/code/copy_verified.py" relay "$W/code/config_cl1156.json"; rc=$?
echo "$(date -Is) JOB_END relay rc=$rc"; echo "$(date -Is) relay rc=$rc" > "$W/ENDED_${{TAG:-01}}"; exit "$rc"
'''.encode(); (C / 'relay_job.sh').open('xb').write(job133)
NV = 'nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader\n'
def bundle(files):
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode='w') as t:
        for k, b in sorted(files.items()):
            i = tarfile.TarInfo(k); i.size = len(b); i.mode = 0o644; t.addfile(i, io.BytesIO(b))
    return '\n'.join(base64.encodebytes(gzip.compress(buf.getvalue(), 9, mtime=0)).decode().split()), '\n'.join(f'{hashlib.sha256(b).hexdigest()}  {k}' for k, b in sorted(files.items()))
py = {f'code/{n}': (C / n).read_bytes() for n in ('copy_verified.py', 'must_fail_cl1156.py')}; assert all(b'\r' not in b for b in py.values())
common = {'code/copy_verified.py': py['code/copy_verified.py'], 'code/config_cl1156.json': conf, 'ACCEPTANCE_PLAN_CL1156.md': plan}
out = {}
for host, w, job, jobname, sess, gate in (('133', f'{NAS}/cl1156_work', job133, 'relay_job.sh', 'cl1156_relay', f'if test -e "{NAS}"; then echo "REFUSED: relay folder exists"; exit 1; fi\nmkdir "{NAS}"'),
                                    ('241', W241, job241, 'land_job.sh', 'cl1156_land', f'f=$(df -B1 --output=avail /home | tail -1 | tr -d " "); echo "FREE_BEFORE $f"; if test "$f" -lt 460000000000; then echo "REFUSED: free space"; exit 1; fi\nif test -e "{ROOT}"; then echo "REFUSED: {ROOT} exists"; exit 1; fi\nmkdir "{ROOT}"')):
    files = dict(common); files[f'code/{jobname}'] = job
    if host == '241': files['code/must_fail_cl1156.py'] = py['code/must_fail_cl1156.py']
    b64, sums = bundle(files)
    out[f'deploy{host}_cl1156_{nn}.sh'] = NV + f'''# CL1156 on {host}: new folder with code, config and plan, then the job in its own tmux session {sess}. Deletes nothing, touches no other session.
set -eu
echo "START $(date -Is)"; if tmux has-session -t "={sess}" 2>/dev/null; then echo "REFUSED: session exists"; exit 1; fi
{gate}
W={w}; mkdir "$W"; base64 -d > "$W/bundle.tgz" <<'B64'
{b64}
B64
tar -xzf "$W/bundle.tgz" -C "$W"; cd "$W"; sha256sum -c <<'SUMS'
{sums}
SUMS
tmux new-session -d -s {sess} "bash $W/code/{jobname} >> $W/job.log 2>&1"
sleep 8; tmux ls; tmux list-panes -t "={sess}:" -F 'pane pid #{{pane_pid}}'; cat "$W/job.log"; echo "END $(date -Is)"
'''
    out[f'progress{host}_cl1156_{nn}.sh'] = NV + f'''# CL1156 on {host}, read only.
echo "NOW $(date -Is)"; df -B1 --output=avail,target /home; W={w}; cat "$W/job.log"; ls -l --time-style=full-iso {NAS if host == '133' else ROOT + '/densetnt'}; cat "$W"/ENDED_* 2>/dev/null; tmux ls; cat /proc/loadavg
'''
for k, v in out.items():
    f = H / 'scripts' / k; f.open('xb').write(v.encode()); print(hashlib.sha256(f.read_bytes()).hexdigest(), f.name)
rec = [f'CL1156 plan and code digests, recorded {time.strftime("%Y-%m-%dT%H:%M:%S%z")} before the first run'] + [f'{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.relative_to(H).as_posix()}' for p in [H / 'ACCEPTANCE_PLAN_CL1156.md', *sorted(C.iterdir())]]
(H / f'PLAN_DIGESTS_CL1156_{nn}.txt').open('x', encoding='utf-8').write('\n'.join(rec) + '\n'); print('\n'.join(rec))
