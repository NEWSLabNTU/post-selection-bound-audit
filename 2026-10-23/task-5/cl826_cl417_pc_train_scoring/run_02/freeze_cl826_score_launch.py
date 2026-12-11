"""Bind the successful P2 receipt and the single 241 scoring request."""

import argparse
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re

import cl826_bound as B
from freeze_cl826_deployment_r2 import PREAMBLE, R241, R243, OLD241, PY241, PACKAGE241, BOOT, write


RUN = Path(__file__).resolve().parent


def from_capture(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    reply = re.fullmatch(r"\[ssh_log\] #(\d+) host=10[.]4[.]42[.]243 rc=0", lines[-1])
    B.need(reply is not None and any(re.fullmatch(r"CAPTURE_EXIT 0 pid=3241979", line) for line in lines),
           "capture has no matched successful exit")
    result = [json.loads(line.split(" ", 1)[1]) for line in lines if line.startswith("P2_PASS ")]
    B.need(len(result) == 1 and result[0]["windows"] == 12940 and result[0]["route_sha256"] == B.ROUTE_SHA,
           "capture result does not bind the route and window count")
    raw = {}
    for line in lines:
        match = re.fullmatch(rf"([a-f0-9]{{64}})  {R243}/capture/(history[.]pass[.]json|targets[.]pass[.]json|training_targets[.]zip)", line)
        if match:
            raw[match[2]] = match[1]
    B.need(len(raw) == 3 and raw["targets.pass.json"] == result[0]["receipt_sha256"] and
           raw["training_targets.zip"] == result[0]["sha256"], "source file digests do not match the terminal receipt")
    return int(reply[1]), result[0], raw


def script(raw):
    shell = PREAMBLE + f"root='{R241}'\npy='{PY241}'\nboot='{BOOT}'\n"
    shell += f"package='{PACKAGE241}'\nsource='{OLD241}'\n"
    shell += f"targets_sha='{raw['training_targets.zip']}'\nreceipt_sha='{raw['targets.pass.json']}'\nhistory_sha='{raw['history.pass.json']}'\n"
    shell += r'''
(cd "$root" && sha256sum --check INPUTS.sha256)
grep -q '^P1_PREFLIGHT_PASS ' "$root/records/p1.stdout.txt"
grep -q '^CL826_SCORE_SYNTHETIC_PASS ' "$root/records/score_synthetic.stdout.txt"
printf '%s  %s\n' "$targets_sha" "$root/incoming/training_targets.zip" "$receipt_sha" "$root/incoming/targets.pass.json" "$history_sha" "$root/incoming/history.pass.json" | sha256sum --check
[[ ! -e "$root/score" && ! -L "$root/score" ]]
mkdir -m 700 "$root/score_control"
set -o noclobber
cat > "$root/score_control/worker.sh" <<'CL826_SCORE_WORKER'
set -uo pipefail
root=$1
py=$2
boot=$3
package=$4
source=$5
targets_sha=$6
receipt_sha=$7
history_sha=$8
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONUNBUFFERED=1
export TMPDIR="$root/score_control"
umask 077
date --iso-8601=seconds
printf 'SCORE_WORKER_START pid=%s boot=%s\n' "$$" "$(cat /proc/sys/kernel/random/boot_id)"
nice -n 12 "$py" -I -B -u -c "$boot" "$root/code/cl826_score_train.py" score \
  --package "$package" --source "$source" --output "$root/score" --incoming "$root/incoming" \
  --targets-sha256 "$targets_sha" --receipt-sha256 "$receipt_sha" --history-sha256 "$history_sha" \
  --partition-size 128 --workers 8
rc=$?
printf 'EXIT %s %s\n' "$rc" "$(date --iso-8601=seconds)"
printf '%s\n' "$rc" > "$root/score_control/exit_code"
exit "$rc"
CL826_SCORE_WORKER
bash -n "$root/score_control/worker.sh"
nohup setsid bash "$root/score_control/worker.sh" "$root" "$py" "$boot" "$package" "$source" "$targets_sha" "$receipt_sha" "$history_sha" </dev/null \
  > "$root/score_control/stdout.txt" 2> "$root/score_control/stderr.txt" &
printf '%s\n' "$!" > "$root/score_control/spawn.pid"
printf 'CL826_SCORE_REQUESTED root=%s pid=%s\n' "$root" "$!"
'''
    return shell


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capture_receipt", type=Path)
    args = parser.parse_args()
    no, result, raw = from_capture(args.capture_receipt)
    out = RUN / "launch_241_cl826_score_once.sh"
    write(out, script(raw))
    payload = dict(capture_terminal_receipt=no, capture_terminal_stdout_sha256=B.digest(args.capture_receipt),
                   transfer_files=raw, target_bytes=result["bytes"], request_sha256=B.digest(out),
                   frozen_taipei=datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"))
    B.save_json(RUN / "records/score_launch_pins.json", payload)
    print(json.dumps(payload, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
