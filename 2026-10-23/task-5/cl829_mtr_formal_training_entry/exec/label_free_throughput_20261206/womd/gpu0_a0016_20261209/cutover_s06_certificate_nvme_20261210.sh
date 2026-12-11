set -eu
r=/home/thsxw/mtr_formal_241/throughput06_20261206
old="$r/code/derived/womd_production_s06.py"
orig="$r/inputs_full_s06_20261209"
new=/mnt/evo/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209
o="$r/production_s06_gpu0_20261209"
p=3758565
g=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
date -Iseconds
test "$(findmnt -T "$new" -n -o SOURCE)" = /dev/nvme1n1p1
test ! -e "$o/nvme_resume.log"
test ! -e "$o/certificate/LEDGER.jsonl"
test ! -e "$o/certificate/READBACK.json"
printf '%s  %s\n' 'a5448a16160049919013f3f4cd275a5cde37e10443808c9b3b3876525e86c436' "$r/code/derived/womd_production_s06_nvme_resume.py" | sha256sum -c -
for f in INPUT.json SELECTION.json BUILD_RECEIPT.json; do cmp -s "$orig/$f" "$new/$f"; done
start=$(python3 -B - "$p" "$old" "$orig" "$o" <<'PY'
from pathlib import Path
import os,sys
pid,entry,inp,out=sys.argv[1:]
r=Path('/proc')/pid
assert r.stat().st_uid==os.getuid()
actual=[s.decode() for s in (r/'cmdline').read_bytes().split(b'\0') if s]
assert actual[1:]==['-B',entry,'certificate',inp,out],actual
print((r/'stat').read_text().split(') ',1)[1].split()[19])
PY
)
free=$(nvidia-smi -i "$g" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')
own=$(nvidia-smi -i "$g" --query-compute-apps=pid,used_memory --format=csv,noheader,nounits | awk -F, -v p="$p" '$1==p {gsub(/ /,"",$2); print $2}')
test -n "$own"
test "$((free+own))" -ge 8192
test "$(awk '{print $22}' "/proc/$p/stat")" = "$start"
echo "STOP_CONFIRMED_TARGET $p EXPECTED_FREE_MIB $((free+own))"
kill -TERM "$p"
for i in $(seq 1 45); do
  if ! test -r "/proc/$p/stat" || test "$(awk '{print $3}' "/proc/$p/stat")" = Z; then break; fi
  sleep 1
done
if test -r "/proc/$p/stat" && test "$(awk '{print $3}' "/proc/$p/stat")" != Z; then echo OLD_NOT_EXITED; exit 8; fi
if nvidia-smi -i "$g" --query-compute-apps=pid --format=csv,noheader,nounits | grep -Fxq "$p"; then echo OLD_GPU_CONTEXT_PRESENT; exit 8; fi
test "$(nvidia-smi -i "$g" --query-gpu=memory.free --format=csv,noheader,nounits | tr -d ' ')" -ge 8192
echo OLD_CERTIFICATE_EXITED
set -eu
R=/home/thsxw/mtr_formal_241/throughput06_20261206
P="$R/production_s06_gpu0_20261209"
D=/mnt/evo/thsxw/mtr_formal_241/throughput06_20261206/inputs_full_s06_20261209
B="$R/code/derived/womd_production_s06_nvme_resume.py"
PY=/home/thsxw/cl870_mtr_5090_short/venv/bin/python
GPU=GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f
test "$(findmnt -T "$D" -n -o SOURCE)" = /dev/nvme1n1p1
printf '%s  %s\n' 'a5448a16160049919013f3f4cd275a5cde37e10443808c9b3b3876525e86c436' "$B" | sha256sum -c -
test ! -e "$P/nvme_resume.log"
"$PY" -B - "$P" <<'PY_PROC'
import pathlib, sys
root=sys.argv[1].encode()
for p in pathlib.Path('/proc').glob('[0-9]*/cmdline'):
    try: args=p.read_bytes().split(b'\0')
    except (FileNotFoundError, PermissionError, ProcessLookupError): continue
    if root in args and (b'certificate' in args or b'resume_certificate' in args):
        raise SystemExit('Certificate worker still active: '+p.parent.name)
PY_PROC
cd "$R"
export CUBLAS_WORKSPACE_CONFIG=:4096:8 CUDA_DEVICE_ORDER=PCI_BUS_ID PYTHONHASHSEED=20261006 PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True
set -C
nohup setsid bash -c '
    CUDA_VISIBLE_DEVICES="$4" "$1" -B "$2" resume_certificate "$3" "$5"
    rc=$?; echo "LEDGER_GPU_EXIT certificate $rc $(date -Iseconds)"
    test "$rc" = 0 || exit "$rc"
    CUDA_VISIBLE_DEVICES= nice -n 19 ionice -c 3 "$1" -B "$6" verify_certificate "$3" "$5"
    rc=$?; echo "LEDGER_VERIFY_EXIT certificate $rc $(date -Iseconds)"
    exit "$rc"
' nvme_resume "$PY" "$B" "$D" "$GPU" "$P" "$R/code/derived/womd_production_s06.py" > "$P/nvme_resume.log" 2>&1 < /dev/null &
echo "NVME_RESUME_DRIVER=$!"

for i in $(seq 1 45); do
  if grep -qE 'LEDGER_PROGRESS|Traceback|LEDGER_GPU_EXIT' "$P/nvme_resume.log" 2>/dev/null; then break; fi
  sleep 2
done
tail -18 "$P/nvme_resume.log"
ps -u "$(id -un)" -o pid,stat,args | grep '[w]omd_production_s06_nvme_resume.py' | grep '[r]esume_certificate' | cut -c1-360 || true
date -Iseconds
