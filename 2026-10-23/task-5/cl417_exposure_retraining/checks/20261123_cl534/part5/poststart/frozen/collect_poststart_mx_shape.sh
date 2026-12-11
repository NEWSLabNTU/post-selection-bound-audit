# CL417 post-start collector (SPEC_PART5 A.1). Read-only: creates, changes and signals nothing. Output is facts only.
nvidia-smi --query-gpu=index,pci.bus_id,uuid,driver_version --format=csv,noheader < /dev/null
export LC_ALL=C
set -u
H=/home/thsxw/cl417_exposure
W=$H/ctl/watch4
X=$H/mx_r2
A=$H/mx_r2
RID=cl417-mx-s20261007-v2
SEAL=$H/ctl/SEAL_mx_inputs.sha256
MYRUN=cl417-my-s20261007-v1
CODE=$A/code
PRE=$A/prestart
C2=/home/thsxw/unitraj_formal/code/task_CL125_formal_s20261007
S2ID=formal-s20261007-v1
R2D=/home/thsxw/unitraj_formal/runtime/task_CL125_formal_s20261007/formal-s20261007-v1/runs/32f9d9371c094e85893cb4d83f001c13
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python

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
  for n in watch_241_v4.py cpu_probe.py SCRIPT_SHA256.json 'scripts/00000000_04_00.0/cl417-my-s20261007-v1/start_241.sh' 'scripts/00000000_04_00.0/cl417-my-smokeb2-s20261007-v1/start_241.sh' 'scripts/00000000_04_00.0/cl417-my-smokeb3-s20261007-v1/start_241.sh' watch.pid watch.out watch.err watch.log state.json; do miss "$W/$n"; done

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
  for n in entry_budget.py entry_checkpoint.py entry_config.py entry_determinism.py entry_env.py entry_launcher.py entry_ledger.py entry_lr_adapter.py entry_samples.py entry_stop.py entry_verification.py lineage_check.py train_entry.py job_formal_local.py frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md frozen/formal_application.json frozen/frozen_h_manifest.jsonl frozen/frozen_roots.json job/job.json job/job_payload.json job/job.pid job/start_gpu.txt job/job.out job/job.err "configs/$RID.json" "logs/$RID.stdout" "logs/$RID.stderr"; do miss "$CODE/$n"; done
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
  for r in 'train-s02-batch-0001-autobot-full' 'train-s02-batch-0002-autobot-full' 'train-s02-batch-0003-autobot-full-r2' 'train-s02-batch-0004-autobot-full' 'train-s02-batch-0005-autobot-full' 'train-s02-batch-0006-autobot-full-r2' 'train-s02-batch-0007-autobot-full' 'train-s02-batch-0008-autobot-full' 'train-s02-batch-0009-autobot-full' 'train-s02-batch-0010-autobot-full' 'train-s02-batch-0011-autobot-full' 'train-s02-batch-0012-autobot-full' 'train-s02-batch-0013-autobot-full' 'train-s02-batch-0014-autobot-full' 'train-s02-batch-0015-autobot-full' 'train-s02-batch-0016-autobot-full' 'train-s02-batch-0017-autobot-full' 'train-s02-batch-0018-autobot-full' 'train-s02-batch-0019-autobot-full' 'train-s02-batch-0020-autobot-full'; do
    miss "$A/inputs/data/h5_trainorder/$r/file_list.pkl"
    miss "$A/inputs/data/h5_trainorder/$r/0.h5"
  done
  miss "$A/inputs/frozen/frozen_h_manifest.jsonl"
  one "$SEAL"

  # seed 2, the bound paths and the bytecode, by name
  for n in entry_budget.py entry_checkpoint.py entry_config.py entry_determinism.py entry_env.py entry_launcher.py entry_ledger.py entry_lr_adapter.py entry_samples.py entry_stop.py entry_verification.py lineage_check.py train_entry.py job_formal_local.py job/job_payload.json job/job.json frozen/formal_application.json frozen/frozen_roots.json "configs/$S2ID.json"; do one "$C2/$n"; done
  for f in '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/__editable__.metadrive_simulator-0.4.3.pth' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/__editable__.scenarionet-0.0.1.pth' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/_cuda_bindings_redirector.pth' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/distutils-precedence.pth' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/__init__.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/connector.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/plugins/io/torch_io.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/plugins/precision/precision.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/utilities/data.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/utilities/seed.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/callbacks/model_checkpoint.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/plugins/precision/precision.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/strategies/single_device.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/strategies/strategy.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/trainer/connectors/accelerator_connector.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/trainer/connectors/callback_connector.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/trainer/connectors/checkpoint_connector.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/utilities/data.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/torch/optim/adam.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/torch/optim/lr_scheduler.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/torch/serialization.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/torch/utils/data/distributed.py' '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/torch/utils/data/sampler.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/method/autobot.yaml' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__init__.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/autobot_dataset.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/common_utils.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/types.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/__init__.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/autobot/__init__.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/autobot/autobot.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/__init__.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/base_model.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/train.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/utils/__init__.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/utils/utils.py' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/utils/visualization.py' '/mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/__init__.py' '/mnt/evo/thsxw/unitraj_av2_v1/repos/ScenarioNet/scenarionet/__init__.py'; do one "$f"; done
  for f in '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__pycache__/EMP_dataset.cpython-310.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__pycache__/MTR_dataset.cpython-310.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__pycache__/SMART_dataset.cpython-310.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__pycache__/__init__.cpython-310.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__pycache__/autobot_dataset.cpython-310.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__pycache__/autobot_dataset.cpython-39.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__pycache__/base_dataset.cpython-310.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__pycache__/base_dataset.cpython-39.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__pycache__/common_utils.cpython-310.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__pycache__/fmae_dataset.cpython-310.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__pycache__/types.cpython-310.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/__pycache__/wayformer_dataset.cpython-310.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/autobot/__pycache__/__init__.cpython-310.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/autobot/__pycache__/autobot.cpython-310.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/__pycache__/__init__.cpython-310.pyc' '/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/__pycache__/base_model.cpython-310.pyc'; do pyc "$f"; done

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
