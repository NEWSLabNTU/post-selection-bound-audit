# CL1156 on 241: the failure cases first; only when all pass, land the files, check every digest again, write the marker. CPU only, nice 19. Deletes nothing.
set -u
W=/home/thsxw/womd_recv_v1/cl1156_work; export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=
free() { df -B1 --output=avail /home | tail -1 | tr -d ' '; }
log() { echo "$(date -Is) $*"; }
end() { log "JOB_END $1 rc=$2 free $(free)"; echo "$(date -Is) $1 rc=$2" > "$W/ENDED_${TAG:-01}"; exit "$2"; }
step() { n=$1; shift; log "STEP $n free $(free)"; nice -n 19 python3 -B "$@"; rc=$?; log "STEP_EXIT $n $rc"; [ "$rc" = 0 ] || end "failed $n" "$rc"; }
log "JOB_START pid $$ load $(cut -d' ' -f1-3 /proc/loadavg)"
if [ ! -e "$W/MUST_FAIL_PASSED" ]; then step must_fail "$W/code/must_fail_cl1156.py" "$W/test_${TAG:-01}"; date -Is > "$W/MUST_FAIL_PASSED"; fi
step land "$W/code/copy_verified.py" land "$W/code/config_cl1156.json"
step check "$W/code/copy_verified.py" check "$W/code/config_cl1156.json"
step finalize "$W/code/copy_verified.py" finalize "$W/code/config_cl1156.json"
ls -l --time-style=full-iso /home/thsxw/womd_recv_v1/densetnt; end "landed, checked, marked" 0
