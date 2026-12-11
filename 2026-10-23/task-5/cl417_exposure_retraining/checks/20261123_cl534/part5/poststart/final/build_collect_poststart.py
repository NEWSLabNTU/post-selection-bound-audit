"""SPEC_PART5 A.1: build the read-only collector for the check after M_Y's launch.  It compares nothing.

Derived from build_collect_31.py.  `my` is the collector to be sent after the launch.  `mx-shape` is the same text with M_X v2's directory,
run id and seal substituted; it exists only to run the same commands on real files, and verify_poststart.py refuses its output (ARM line).

The bound paths come from the seed-2 payload as delivered (56daae53...), never from an arm's own payload.  The 16 .pyc paths come from the
saved v31 record (3a0fcd82...).  Nothing outside /home/thsxw/cl417_exposure is listed or searched: those files are named one by one.
No SHA-256 of cl417_lib.py is pinned: only names are taken from it, and each must equal the one typed here or held by the seed-2 payload.

Line formats (v31's where they exist; the last field of a line may hold '|'):
  HOST|hostname|date|btime|clk_tck        INTERP|path        CARD|index|bus|uuid|driver        ARM|arm root|run id
  WATCH|present or absent|pid or -|alive, gone, no_pid, unreadable or absent
  JOB|pid or -|alive, gone, unreadable or absent              ENTRY|pid
  PROC|pid|owner|ppid|start ticks|nice|exe|argv with tabs     ENV_READ|pid|read or unreadable    ENV|pid|KEY=value
  OPENH5|pid|dev:inode|path               ENT, WENT, PENT|type|relative path (deploy, watch4, prestart)
  FILE|sha|size|mtime|ctime|mode|path     LINK|target|link ctime|size|mtime|ctime|dev:inode|path
  PYC|sha|ctime|path                      PYC_CODE|count or absent        RUNS|arm records|seed-2 record present (1 or 0)
  STEPS|rows, absent or unreadable        MANIFEST|run or frozen|sha|lines|sha of the sorted lines
  BLOB, HEAD|tag|sha|base64               ABSENT|what|absent or unreadable|path        COLLECT_END|date
What is absent: dir, file, pyc, proc, entry, workers, link_target, blob:TAG, manifest:NAME, and event:mx.seeded (the file is there,
the event is not).  A failed read or search is printed as unreadable, not as absent.

Priority: the SHA of named and listed files, the line counts, and the sort run at nice 19; the small blobs and stat at the caller's.

usage: python -I -B build_collect_poststart.py OUT_SH (my|mx-shape)"""
import hashlib, json, os, re, sys, types

sys.dont_write_bytecode = True
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
T5 = 'D:/Codex/2026-10-23/task-5/'
C = T5 + 'cl417_exposure_retraining/'
LIB = C + 'checks/20261122_cl526/cl417_lib.py'
S2P = T5 + 'cl128_seed2_launch_241/formal_241_corun/out/formal-s20261007-v1/job_payload.00000000_04_00.0.json'
S2P_SHA = '56daae5355d35f654032bd525fec45e1247ad3375f4d8d443ca917303945693e'
V31 = C + 'checks/20261122_supp09_s3/records/v31/collected.txt'
V31_SHA = '3a0fcd8210b4231d8f6aced157558d8509c267dd6606b3c69bf46e89195a7fc8'
SSH_LOG = T5 + 'cl131_post_seed2_tools/phase_b/ssh_log.py'
SSH_LOG_SHA8 = 'a921bbcc'  # SPEC_PART5 section 4
MY_ID, MX_ID = 'cl417-my-s20261007-v1', 'cl417-mx-s20261007-v2'
SMOKE_IDS = ('cl417-my-smokeb2-s20261007-v1', 'cl417-my-smokeb3-s20261007-v1')

SH = r'''# CL417 post-start collector (SPEC_PART5 A.1). Read-only: creates, changes and signals nothing. Output is facts only.
nvidia-smi --query-gpu=index,pci.bus_id,uuid,driver_version --format=csv,noheader < /dev/null
export LC_ALL=C
set -u
H=/home/thsxw/cl417_exposure
W=$H/ctl/watch4
X=$H/mx_r2
A=$H/__ARM__
RID=__RID__
SEAL=$H/ctl/__SEAL__
MYRUN=__MYRUN__
CODE=$A/code
PRE=$A/prestart
C2=/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007
S2ID=formal-s20261007-v1
R2D=/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1/runs/32f9d9371c094e85893cb4d83f001c13
PY=__INTERP__

pf() { sed 's/^.*) //' "/proc/$1/stat" 2>/dev/null | cut -d' ' -f"$2"; }

pid_in() {  # file; prints the PID it holds
  local v=
  read -r v 2>/dev/null < "$1"
  case "$v" in ''|0*|*[!0-9]*) return 1;; esac
  echo "$v"
}

has_arg() {  # pid, text: a process of this account with that exact argv element
  local a
  [ -O "/proc/$1" ] || return 1
  while IFS= read -r -d '' a; do
    if [ "$a" = "$2" ]; then return 0; fi
  done 2>/dev/null < "/proc/$1/cmdline"
  return 1
}

proc() {  # pid: environment first, so that a worker that ends meanwhile is absent, not unreadable
  local e r o d t i
  if e=$(tr '\0' '\n' 2>/dev/null < "/proc/$1/environ") && [ -n "$e" ]; then r=read; else r=unreadable; e=; fi
  if ! o=$(stat -c %U "/proc/$1" 2>/dev/null); then echo "ABSENT|proc|absent|/proc/$1"; return 0; fi
  echo "PROC|$1|$o|$(pf "$1" 2)|$(pf "$1" 20)|$(pf "$1" 17)|$(readlink "/proc/$1/exe")|$(tr '\0\n' '\t ' 2>/dev/null < "/proc/$1/cmdline")"
  echo "ENV_READ|$1|$r"
  printf '%s\n' "$e" | grep -E '^(CUDA_VISIBLE_DEVICES|CUDA_DEVICE_ORDER|PYTHONHASHSEED|CUBLAS_WORKSPACE_CONFIG|PYTHONPATH|ATEN_CPU_CAPABILITY|MKL_CBWR)=' | sed "s/^/ENV|$1|/"
  for d in "/proc/$1/fd/"*; do
    t=$(readlink "$d" 2>/dev/null)
    case "$t" in
      *.h5|*".h5 (deleted)") if i=$(stat -L -c '%d:%i' "$d" 2>/dev/null); then echo "OPENH5|$1|$i|$t"; fi;;
    esac
  done
}

workers() {  # entry pid: its children; pgrep gives 1 for none, more for a failed search
  local ks k rc
  ks=$(pgrep -P "$1"); rc=$?
  if [ "$rc" -gt 1 ]; then echo "ABSENT|workers|unreadable|/proc/$1"; return 0; fi
  if [ -z "$ks" ]; then echo "ABSENT|workers|absent|/proc/$1"; return 0; fi
  for k in $ks; do proc "$k"; done
}

miss() {  # a named path that is not there
  if [ ! -e "$1" ]; then echo "ABSENT|file|absent|$1"; fi
}

one() {
  local s m
  if [ ! -e "$1" ]; then echo "ABSENT|file|absent|$1"; return 0; fi
  if ! s=$(nice -n 19 sha256sum 2>/dev/null < "$1"); then echo "ABSENT|file|unreadable|$1"; return 0; fi
  if ! m=$(stat -L -c '%s|%.9Y|%.9Z|%a' "$1" 2>/dev/null); then echo "ABSENT|file|unreadable|$1"; return 0; fi
  echo "FILE|${s:0:64}|$m|$1"
}

pyc() {
  local s c
  if [ ! -e "$1" ]; then echo "ABSENT|pyc|absent|$1"; return 0; fi
  if ! s=$(nice -n 19 sha256sum 2>/dev/null < "$1"); then echo "ABSENT|pyc|unreadable|$1"; return 0; fi
  if ! c=$(stat -c %.9Z "$1" 2>/dev/null); then echo "ABSENT|pyc|unreadable|$1"; return 0; fi
  echo "PYC|${s:0:64}|$c|$1"
}

list_tree() {  # tag, directory under H
  if [ -d "$2" ]; then find "$2" -mindepth 1 -printf "$1|%y|%P\n"; else echo "ABSENT|dir|absent|$2"; fi
}

files_in() {  # directory under H
  local f
  if [ -d "$1" ]; then find "$1" -type f | while IFS= read -r f; do one "$f"; done; fi
}

blob() {  # tag, file: read once, so that a file that grows cannot look damaged
  local b s
  if [ ! -e "$2" ]; then echo "ABSENT|blob:$1|absent|$2"; return 0; fi
  if ! b=$(base64 -w0 "$2" 2>/dev/null); then echo "ABSENT|blob:$1|unreadable|$2"; return 0; fi
  s=$(printf '%s' "$b" | base64 -d | sha256sum)
  echo "BLOB|$1|${s:0:64}|$b"
}

headblob() {  # tag, file, lines
  local b s
  if [ ! -e "$2" ]; then echo "ABSENT|blob:$1|absent|$2"; return 0; fi
  if ! b=$(head -n "$3" "$2" 2>/dev/null | base64 -w0; exit "${PIPESTATUS[0]}"); then echo "ABSENT|blob:$1|unreadable|$2"; return 0; fi
  s=$(printf '%s' "$b" | base64 -d | sha256sum)
  echo "HEAD|$1|${s:0:64}|$b"
}

seeded() {  # tag, events file: the first seeded event; grep gives 1 for none, more for a failed read
  local b s rc
  if [ ! -e "$2" ]; then echo "ABSENT|blob:$1|absent|$2"; return 0; fi
  b=$(grep -m1 -E '"kind": ?"seeded"' "$2" 2>/dev/null | base64 -w0; exit "${PIPESTATUS[0]}"); rc=$?
  if [ "$rc" -gt 1 ]; then echo "ABSENT|blob:$1|unreadable|$2"; return 0; fi
  if [ "$rc" -eq 1 ]; then echo "ABSENT|event:$1|absent|$2"; return 0; fi
  s=$(printf '%s' "$b" | base64 -d | sha256sum)
  echo "HEAD|$1|${s:0:64}|$b"
}

manifest() {  # name, file: sort may not write (no temporary file can be made in /proc/self)
  local s n o
  if [ ! -e "$2" ]; then echo "ABSENT|manifest:$1|absent|$2"; return 0; fi
  if ! s=$(nice -n 19 sha256sum 2>/dev/null < "$2"); then echo "ABSENT|manifest:$1|unreadable|$2"; return 0; fi
  if ! n=$(nice -n 19 wc -l 2>/dev/null < "$2"); then echo "ABSENT|manifest:$1|unreadable|$2"; return 0; fi
  if o=$(nice -n 19 sort --parallel=2 -S 700M -T /proc/self "$2" | nice -n 19 sha256sum; exit "${PIPESTATUS[0]}"); then o=${o:0:64}; else o=sort_failed; fi
  echo "MANIFEST|$1|${s:0:64}|$n|$o"
}

main() {
  local f n r l t c v
  echo "HOST|$(hostname)|$(date -Iseconds)|$(sed -n 's/^btime //p' /proc/stat)|$(getconf CLK_TCK)"
  echo "INTERP|$(readlink -f "$PY")"
  nvidia-smi --query-gpu=index,pci.bus_id,uuid,driver_version --format=csv,noheader | sed 's/^/CARD|/; s/, /|/g'
  echo "ARM|$A|$RID"

  # watcher: liveness before the saved state, so that a watcher that ends after 'launched' is not seen as dead before it
  local wd=absent wp=- ws=absent
  if [ -e "$W" ]; then
    wd=present; ws=no_pid
    if [ -e "$W/watch.pid" ]; then
      if v=$(pid_in "$W/watch.pid"); then
        wp=$v
        if has_arg "$v" "$W/watch_241_v4.py"; then ws=alive; else ws=gone; fi
      else
        ws=unreadable
      fi
    fi
  fi
  echo "WATCH|$wd|$wp|$ws"
  blob state "$W/state.json"
  blob watch.log "$W/watch.log"
  blob watch.err "$W/watch.err"
  blob watch.pid "$W/watch.pid"
  blob watch.start_out "$W/start_$MYRUN.out"
  for f in "$W"/ALERT*; do
    if [ -e "$f" ] || [ -L "$f" ]; then blob "watch.alert.${f##*/}" "$f"; fi
  done
  list_tree WENT "$W"
  files_in "$W"
  for n in watch_241_v4.py cpu_probe.py SCRIPT_SHA256.json __SCRIPT_RELS__ watch.pid watch.out watch.err watch.log state.json; do miss "$W/$n"; done

  # the job, the entry (its child), the loader workers (the entry's children); no PID is fixed here
  local jp=- js=absent found=0 es=absent kids rc
  if [ -e "$CODE/job/job.pid" ]; then
    if v=$(pid_in "$CODE/job/job.pid"); then
      jp=$v
      if has_arg "$v" "$CODE/job_formal_local.py"; then js=alive; else js=gone; fi
    else
      js=unreadable
    fi
  fi
  echo "JOB|$jp|$js"
  if [ "$js" = alive ]; then
    proc "$jp"
    kids=$(pgrep -P "$jp"); rc=$?
    if [ "$rc" -gt 1 ]; then es=unreadable; fi
    for c in $kids; do
      has_arg "$c" "$CODE/train_entry.py" || continue
      found=1
      echo "ENTRY|$c"
      proc "$c"
      workers "$c"
    done
  fi
  if [ "$found" = 0 ]; then
    echo "ABSENT|entry|$es|$CODE/train_entry.py"
    echo "ABSENT|workers|$es|$CODE/train_entry.py"
  fi
  blob job.pid "$CODE/job/job.pid"
  blob terminal "$CODE/job/terminal.json"

  # M_X now
  blob mx.terminal "$X/code/job/terminal.json"
  local xe=
  if [ -d "$X/runtime" ]; then xe=$(find "$X/runtime" -mindepth 4 -maxdepth 4 -name run_events.jsonl | head -n 1); fi
  if [ -z "$xe" ]; then xe="$X/runtime/*/runs/*/run_events.jsonl"; fi
  seeded mx.seeded "$xe"

  # the arm
  list_tree ENT "$CODE"
  if [ -d "$CODE" ]; then find "$CODE" -type f ! -name job.out | while IFS= read -r f; do one "$f"; done; fi
  for n in __ENTRY__ job_formal_local.py frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md frozen/formal_application.json frozen/frozen_h_manifest.jsonl frozen/frozen_roots.json job/job.json job/job_payload.json job/job.pid job/start_gpu.txt job/job.out job/job.err "configs/$RID.json" "logs/$RID.stdout" "logs/$RID.stderr"; do miss "$CODE/$n"; done
  if [ -d "$CODE" ]; then echo "PYC_CODE|$(find "$CODE" -name '*.pyc' | wc -l)"; else echo "PYC_CODE|absent"; fi
  list_tree PENT "$PRE"
  files_in "$PRE"
  for n in cpu_probe.txt cpu_probe.err rebuild.out rebuild.err rebuild/nocuda/initial_model_state.pt rebuild/nocuda/param_sha.json; do miss "$PRE/$n"; done
  files_in "$A/inputs"
  if [ -d "$A/inputs" ]; then
    find "$A/inputs" -type l | while IFS= read -r l; do
      if t=$(stat -L -c '%s|%Y|%.9Z|%d:%i' "$l" 2>/dev/null); then
        echo "LINK|$(readlink "$l")|$(stat -c %.9Z "$l")|$t|$l"
      else
        echo "ABSENT|link_target|absent|$l"
      fi
    done
  else
    echo "ABSENT|dir|absent|$A/inputs"
  fi
  for r in __ROOTS__; do
    miss "$A/inputs/data/h5_trainorder/$r/file_list.pkl"
    miss "$A/inputs/data/h5_trainorder/$r/0.h5"
  done
  miss "$A/inputs/frozen/frozen_h_manifest.jsonl"
  one "$SEAL"

  # seed 2, the bound paths and the bytecode, by name
  for n in __ENTRY__ job_formal_local.py job/job_payload.json job/job.json frozen/formal_application.json frozen/frozen_roots.json "configs/$S2ID.json"; do one "$C2/$n"; done
  for f in __PATHS__; do one "$f"; done
  for f in __PYC_PATHS__; do pyc "$f"; done

  # the run
  local count=0 rr= rd s2n=0
  if [ -d "$A/runtime" ]; then
    while IFS= read -r f; do
      count=$((count + 1))
      if [ -z "$rr" ]; then rr=$f; fi
    done < <(find "$A/runtime" -mindepth 4 -maxdepth 4 -name run_record.json)
  fi
  if [ -n "$rr" ]; then rd=${rr%/*}; else rd="$A/runtime/$RID/runs/*"; rr="$rd/run_record.json"; fi
  if [ -f "$R2D/run_record.json" ]; then s2n=1; fi
  echo "RUNS|$count|$s2n"
  f="$rd/step_log_rank0.jsonl"
  if [ ! -e "$f" ]; then
    echo "STEPS|absent"
    echo "ABSENT|file|absent|$f"
  elif n=$(nice -n 19 wc -l 2>/dev/null < "$f"); then
    echo "STEPS|$n"
  else
    echo "STEPS|unreadable"
    echo "ABSENT|file|unreadable|$f"
  fi

  blob config "$CODE/configs/$RID.json"
  blob payload "$CODE/job/job_payload.json"
  blob job "$CODE/job/job.json"
  blob application "$CODE/frozen/formal_application.json"
  blob frozen_roots "$CODE/frozen/frozen_roots.json"
  blob run_record "$rr"
  blob events "$rd/run_events.jsonl"
  blob seal "$SEAL"
  blob start_gpu "$CODE/job/start_gpu.txt"
  blob cpu_probe "$PRE/cpu_probe.txt"
  blob rebuild_out "$PRE/rebuild.out"
  headblob lineage "$A/runtime/$RID/RUN_LINEAGE.jsonl" 1
  headblob jobout "$CODE/job/job.out" 4
  blob s2.config "$C2/configs/$S2ID.json"
  blob s2.run_record "$R2D/run_record.json"
  blob s2.events "$R2D/run_events.jsonl"

  manifest run "$rd/sample_manifest.jsonl"
  manifest frozen "$CODE/frozen/frozen_h_manifest.jsonl"
  echo "COLLECT_END|$(date -Iseconds)"
}

main < /dev/null
'''


def stop(why):
    print('STOP: %s' % why)
    sys.exit(3)


def bound(path, want):
    with open(path, 'rb') as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if not got.startswith(want):
        stop('%s is %s, not %s' % (path, got, want))
    print('input', got, path.replace(T5, ''))
    return data


def from_source(name, path, data):
    m = types.ModuleType(name)
    m.__file__ = path
    exec(compile(data, path, 'exec'), m.__dict__)
    return m


def main():
    if len(sys.argv) != 3 or sys.argv[2] not in ('my', 'mx-shape'):
        print('usage: python -I -B build_collect_poststart.py OUT_SH (my|mx-shape)')
        return 2
    out, mode = sys.argv[1:]
    if os.path.exists(out):
        stop('%s exists' % out)
    with open(LIB, 'rb') as f:
        lib = f.read()
    print('input', hashlib.sha256(lib).hexdigest(), LIB.replace(T5, ''), '(no pinned SHA; names only, each compared)')
    L = from_source('cl417_lib', LIB, lib)
    ssh = from_source('cl417_ssh_rules', SSH_LOG, bound(SSH_LOG, SSH_LOG_SHA8))  # defines the rules; main() is not called

    payload = json.loads(bound(S2P, S2P_SHA).decode('utf-8'))
    c = payload['common']
    if (L.MY_ID, L.MX_ID, tuple(L.SMOKE_IDS)) != (MY_ID, MX_ID, SMOKE_IDS):
        stop('run ids in cl417_lib.py')
    entry = sorted(L.ENTRY_FILES)
    if len(set(entry)) != 13 or len(entry) != 13 or not set(entry) <= set(c['entry_code_sha256']):
        stop('entry file names in cl417_lib.py and the seed-2 payload')

    purelib = c['site_pth_bindings']['purelib'] + '/'
    paths = [e['real_path'] for e in c['approved_environment_exceptions']] + [c['method_yaml']['path'], c['upstream_config_yaml']['path']]
    paths += [purelib + n for n in c['site_pth_bindings']['files']]
    paths += [c['unitraj_root'] + '/' + r for r in c['bound_source_sha256']]
    paths += [purelib + r for r in c['bound_import_sha256']]
    paths = sorted(set(paths))
    pycs = sorted(ln.split('|')[3] for ln in bound(V31, V31_SHA).decode('utf-8', 'replace').splitlines() if ln.startswith('PYC|'))
    if len(pycs) != 16 or len(set(pycs)) != 16:
        stop('%d pyc paths in the saved v31 record, not 16' % len(pycs))
    roots = [r['root_id'] for r in payload['roots']]
    if len(roots) != 20:
        stop('%d roots, not 20' % len(roots))
    for p in paths + pycs + roots + entry + [c['interpreter_path']]:
        if re.search(r"['\s|]", p):
            stop('a path cannot be quoted: %r' % p)

    arm, rid, seal = {'my': ('my_r2', MY_ID, 'SEAL_my_inputs.sha256'), 'mx-shape': ('mx_r2', MX_ID, 'SEAL_mx_inputs.sha256')}[mode]
    quote = lambda items: ' '.join("'%s'" % p for p in items)
    values = {'ARM': arm, 'RID': rid, 'SEAL': seal,  # the only three that differ between the two modes
              'MYRUN': MY_ID, 'INTERP': c['interpreter_path'], 'ENTRY': ' '.join(entry), 'ROOTS': quote(roots),
              'SCRIPT_RELS': quote('scripts/00000000_04_00.0/%s/start_241.sh' % r for r in (MY_ID,) + SMOKE_IDS),
              'PATHS': quote(paths), 'PYC_PATHS': quote(pycs)}
    token = re.compile('__(%s)__' % '|'.join(sorted(values, key=len, reverse=True)))
    used = set(token.findall(SH))
    if used != set(values):
        stop('template tokens %s' % sorted(used ^ set(values)))
    text = token.sub(lambda m: values[m.group(1)], SH)  # one pass: a value is never substituted again

    if '<<' in text:
        stop('a here-document or here-string')
    if '\r' in text or not all(ord(ch) < 128 for ch in text):
        stop('not plain ASCII with LF')
    if ssh.DENY.search(text):
        stop('ssh_log would refuse: %r' % ssh.DENY.search(text).group(0))
    if ssh.RM.findall(text):
        stop('ssh_log rule RM hits: %r' % ssh.RM.findall(text))
    data = text.encode('ascii')
    with open(out, 'xb') as f:
        f.write(data)
    print('mode', mode, 'bound_paths', len(paths), 'pyc_paths', len(pycs), 'roots', len(roots))
    print(hashlib.sha256(data).hexdigest(), out)
    return 0


if __name__ == '__main__':
    sys.exit(main())
