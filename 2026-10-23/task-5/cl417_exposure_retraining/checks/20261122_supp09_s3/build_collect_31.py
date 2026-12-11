"""Build collect_31_241.sh: a read-only collector of facts for supplement 09 section 3.1.  It compares nothing.
The list of bound environment and source paths comes from the seed-2 payload as delivered (56daae53...), never from M_X's own payload.

usage: python -I -B build_collect_31.py OUT_SH"""
import hashlib, json, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
S2 = T5 + 'cl128_seed2_launch_241/formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_04_00.0.json'
raw = open(S2, 'rb').read()
if hashlib.sha256(raw).hexdigest() != '56daae5355d35f654032bd525fec45e1247ad3375f4d8d443ca917303945693e':
    sys.exit('STOP: seed-2 payload SHA')
c = json.loads(raw)['common']
paths = [e['real_path'] for e in c['approved_environment_exceptions']] + [c['method_yaml']['path'], c['upstream_config_yaml']['path']]
paths += [c['site_pth_bindings']['purelib'] + '/' + n for n in c['site_pth_bindings']['files']]
paths += [c['unitraj_root'] + '/' + r for r in c['bound_source_sha256']]
paths += [c['site_pth_bindings']['purelib'] + '/' + r for r in c['bound_import_sha256']]
paths = sorted(set(paths))
assert all("'" not in p and ' ' not in p for p in paths)

SH = r'''# CL417 supplement 09 section 3.1 collector. Read-only: creates, changes and signals nothing. Output is facts only.
nvidia-smi --query-gpu=index,pci.bus_id,uuid,driver_version --format=csv,noheader
export LC_ALL=C
H=/home/thsxw/cl417_exposure
X=$H/mx_r2
V1=$H/mx
C2=/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007
R2=/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1
JOB=3011940
ENTRY=3012027
PY=__INTERP__
echo "HOST|$(hostname)|$(date -Iseconds)|$(sed -n 's/^btime //p' /proc/stat)|$(getconf CLK_TCK)"
echo "INTERP|$(readlink -f $PY)"
nvidia-smi --query-gpu=index,pci.bus_id,uuid,driver_version --format=csv,noheader | sed 's/^/CARD|/; s/, /|/g'

pf() { sed 's/^.*) //' "/proc/$1/stat" 2>/dev/null | cut -d' ' -f"$2"; }
proc() {
  echo "PROC|$1|$(stat -c %U /proc/$1 2>/dev/null)|$(pf $1 2)|$(pf $1 20)|$(pf $1 17)|$(readlink /proc/$1/exe)|$(tr '\0' '\t' < /proc/$1/cmdline)"
  tr '\0' '\n' < /proc/$1/environ 2>/dev/null | grep -E '^(CUDA_VISIBLE_DEVICES|CUDA_DEVICE_ORDER|PYTHONHASHSEED|CUBLAS_WORKSPACE_CONFIG|PYTHONPATH|ATEN_CPU_CAPABILITY|MKL_CBWR)=' | sed "s/^/ENV|$1|/"
  for d in /proc/$1/fd/*; do
    t=$(readlink "$d" 2>/dev/null)
    case "$t" in *.h5) echo "OPENH5|$1|$(stat -L -c '%d:%i' "$d" 2>/dev/null)|$t";; esac
  done
}
proc $JOB
proc $ENTRY
for p in $(pgrep -P $ENTRY); do proc $p; done

one() { echo "FILE|$(sha256sum < "$1" | cut -c1-64)|$(stat -L -c '%s|%.9Y|%.9Z|%a' "$1")|$1"; }

find $X/code -mindepth 1 -printf 'ENT|%y|%P\n'
find $X/code -type f ! -name job.out | while read -r f; do one "$f"; done
find $C2 -type f ! -name job.out ! -path '*/logs/*' | while read -r f; do one "$f"; done
find $V1/code/configs $V1/code/job -type f ! -name job.out | while read -r f; do one "$f"; done
one $V1/code/frozen/formal_application.json
one $V1/code/frozen/frozen_roots.json
find $X/inputs -type f | while read -r f; do one "$f"; done
find $X/inputs -type l | while read -r l; do echo "LINK|$(readlink "$l")|$(stat -c %.9Z "$l")|$(stat -L -c '%s|%Y|%.9Z|%d:%i' "$l")|$l"; done
one $H/ctl/SEAL_mx_inputs.sha256
for f in __PATHS__; do one "$f"; done

echo "PYC_CODE|$(find $X/code -name '*.pyc' | wc -l)"
find __UROOT__/unitraj/datasets __UROOT__/unitraj/models/autobot __UROOT__/unitraj/models/base_model -name '*.pyc' | while read -r f; do echo "PYC|$(sha256sum < "$f" | cut -c1-64)|$(stat -c %.9Z "$f")|$f"; done

RR=$(find $X/runtime -mindepth 4 -maxdepth 4 -name run_record.json)
RD=$(dirname "$RR")
R2R=$(find $R2/runs -mindepth 2 -maxdepth 2 -name run_record.json)
R2D=$(dirname "$R2R")
echo "RUNS|$(echo "$RR" | grep -c .)|$(echo "$R2R" | grep -c .)"
echo "MANIFEST|run|$(sha256sum < $RD/sample_manifest.jsonl | cut -c1-64)|$(wc -l < $RD/sample_manifest.jsonl)|$(nice -n 19 sort --parallel=2 -S 700M $RD/sample_manifest.jsonl | sha256sum | cut -c1-64)"
echo "MANIFEST|frozen|$(sha256sum < $X/code/frozen/frozen_h_manifest.jsonl | cut -c1-64)|$(wc -l < $X/code/frozen/frozen_h_manifest.jsonl)|$(nice -n 19 sort --parallel=2 -S 700M $X/code/frozen/frozen_h_manifest.jsonl | sha256sum | cut -c1-64)"

blob() { echo "BLOB|$1|$(sha256sum < "$2" | cut -c1-64)|$(base64 -w0 "$2")"; }
headblob() { echo "HEAD|$1|$(head -n "$3" "$2" | sha256sum | cut -c1-64)|$(head -n "$3" "$2" | base64 -w0)"; }
trio() {  # tag, code dir, run id
  blob "$1.config" "$2/configs/$3.json"
  blob "$1.payload" "$2/job/job_payload.json"
  blob "$1.job" "$2/job/job.json"
  blob "$1.application" "$2/frozen/formal_application.json"
  blob "$1.frozen_roots" "$2/frozen/frozen_roots.json"
}
trio v2 $X/code cl417-mx-s20261007-v2
trio v1 $V1/code cl417-mx-s20261007-v1
trio s2 $C2 formal-s20261007-v1
blob v2.run_record "$RR"
blob s2.run_record "$R2R"
blob v2.events "$RD/run_events.jsonl"
blob s2.events "$R2D/run_events.jsonl"
blob seal "$H/ctl/SEAL_mx_inputs.sha256"
blob v2.start_gpu "$X/code/job/start_gpu.txt"
headblob v2.lineage "$(find $X/runtime -maxdepth 2 -name RUN_LINEAGE.jsonl)" 1
headblob v2.jobout "$X/code/job/job.out" 4
echo "COLLECT_END|$(date -Iseconds)"
'''
SH = SH.replace('__PATHS__', ' '.join("'%s'" % p for p in paths)).replace('__UROOT__', c['unitraj_root']).replace('__INTERP__', c['interpreter_path'])
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f:
    f.write(SH)
print('bound_paths', len(paths))
print(hashlib.sha256(SH.encode('utf-8')).hexdigest(), sys.argv[1])
