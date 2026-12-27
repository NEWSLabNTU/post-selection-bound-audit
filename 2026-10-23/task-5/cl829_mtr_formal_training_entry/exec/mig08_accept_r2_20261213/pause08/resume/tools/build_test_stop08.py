"""Write remote/test_check_stop08.sh: check_stop08.py on the folders the rehearsal left on 142 (records written by the real entry code, stand-in card and
lab drive), and the two trainings' seconds per batch around the rehearsal.  Writes only below the rehearsal folder.  usage: python -B build_test_stop08.py OUT.sh"""
import base64
import hashlib
import sys
from pathlib import Path

b = (Path(__file__).resolve().parent / 'check_stop08.py').read_bytes()
text = '''nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
set -u
W=/tmp3/thsxw_cl1103_rehearsal_20261213
D=$W/cl1103_rehearsal_02
date -Is
test ! -e $W/stop08 || exit 3
mkdir $W/stop08
base64 -d > $W/stop08/check_stop08.py <<'B64'
%s
B64
echo "%s  $W/stop08/check_stop08.py" | sha256sum -c || exit 4
one() {
  PATH=$D/$1/bin:/usr/bin:/bin /usr/bin/python3 -I -S -B $W/stop08/check_stop08.py --root $D/$1/tmp3 --nas $D/$1/nas/mtr_formal/nuplan/20261008 > $W/stop08/$3.txt 2>&1
  L=$(tail -n 1 $W/stop08/$3.txt)
  if [ "$L" = "$2" ]; then echo "PASS  $3: $L"; else echo "FAIL  $3: $L"; cat $W/stop08/$3.txt; fi
}
G='RESULT: PASS (5 rows)'
B='RESULT: FAIL (5 rows)'
one R8_no_owner_words "$G" stopped_as_asked
one R1_checkpoint_byte "$B 2 checkpoint, three digests" checkpoint_byte
one R1_lab_copy_byte "$B 2 checkpoint, three digests" lab_copy_byte
one R4_no_accepted_line "$B 3 stop records" no_accepted_line
one killed_not_stopped "$B 1 exit code 12, process gone" killed
one next_attempt_exists "$B 3 nothing restarted it" restarted
one R2_other_mig_device "$B 4 GPU0 empty, MIG unchanged" other_mig_device
cp -r $D/R8_no_owner_words/bin $W/stop08/ && cp $D/R8_no_owner_words/mig $W/stop08/ && echo 4242 > $W/stop08/gpu_apps
PATH=$W/stop08/bin:/usr/bin:/bin /usr/bin/python3 -I -S -B $W/stop08/check_stop08.py --root $D/R8_no_owner_words/tmp3 --nas $D/R8_no_owner_words/nas/mtr_formal/nuplan/20261008 > $W/stop08/card_in_use.txt 2>&1
L=$(tail -n 1 $W/stop08/card_in_use.txt); if [ "$L" = "$B 4 GPU0 empty, MIG unchanged" ]; then echo "PASS  card_in_use: $L"; else echo "FAIL  card_in_use: $L"; fi
echo "== real run, still training"
/usr/bin/python3 -I -S -B $W/stop08/check_stop08.py
echo "== seconds per batch of 08 around the rehearsal"
/usr/bin/python3 -I -S -B - <<'PY'
import datetime, glob, json, time
rows = [json.loads(x) for x in open(glob.glob('/tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001/runs/*/timing_rank0.jsonl')[0]) if x.endswith('\\n')]
shift = time.time() - time.perf_counter()
ends = [r['end_s'] + shift for r in rows]
for a, b in (('19:46', '19:56'), ('19:56', '20:06'), ('20:06', '20:16'), ('20:17', '20:23'), ('20:23', '20:27'), ('20:27', '20:33'), ('20:33', '20:59')):
    lo, hi = (datetime.datetime.fromisoformat('2026-12-13 ' + x).timestamp() for x in (a, b))
    e = [t for t in ends if lo <= t < hi]
    if len(e) > 2:
        print('08 %%s-%%s batches %%d seconds per batch %%.2f' %% (a, b, len(e), (e[-1] - e[0]) / (len(e) - 1)))
PY
echo "== files the Wayformer training writes"
ls -l /proc/778564/fd 2>/dev/null | grep -v -E 'socket|pipe|/dev|\\.h5|anon' | awk '{print $NF}' | sort -u | head -20
tr '\\0' ' ' < /proc/778564/cmdline | cut -c1-600; echo
date -Is
echo TEST_DONE
''' % (base64.encodebytes(b).decode().strip(), hashlib.sha256(b).hexdigest())
Path(sys.argv[1]).write_bytes(text.encode())
print(hashlib.sha256(text.encode()).hexdigest(), sys.argv[1])
