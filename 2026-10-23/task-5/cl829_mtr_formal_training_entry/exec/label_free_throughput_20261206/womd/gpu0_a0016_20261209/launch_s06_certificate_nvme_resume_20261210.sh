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
