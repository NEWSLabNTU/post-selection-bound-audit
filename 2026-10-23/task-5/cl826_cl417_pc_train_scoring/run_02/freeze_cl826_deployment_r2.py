"""Freeze CL826 deployment and capture requests from exact local files."""

import base64
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import textwrap


RUN = Path(__file__).resolve().parent
T5 = RUN.parents[1]
B = T5 / "cl770_cl417_eval_implementation/cl770_resume_01/b_eval"
H = T5 / "cl100_f3_scorer"
PLAN = RUN / "ACCEPTANCE_CL826_SCORING_R2.md"
R241 = "/home/thsxw/cl417_exposure/cl826_pc_train_scoring_20261201_02_r2"
R243 = "/home/thsxw/cl826_pc_train_scoring_20261201_02"
OLD241 = "/home/thsxw/cl417_exposure/cl799_train_20261130_01"
OLD243 = "/home/thsxw/cl799_train_cache_20261130_01"
W243 = "/mnt/disk1/thsxw/cl417_exposure/cl799_train_20261130_01/windows.csv"
PY241 = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
PY243 = "/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python"
PACKAGE241 = "/home/thsxw/cl131/formal_s20261007/code"
PACKAGE243 = OLD243 + "/tool_package"
P6 = RUN / "records/p6/p6_results.json"
BOOT = "import pathlib,runpy,sys; p=sys.argv.pop(1); sys.path.insert(0,str(pathlib.Path(p).parent)); runpy.run_path(p,run_name=\"__main__\")"
PREAMBLE = """#!/usr/bin/env bash
set -euo pipefail
nvidia-smi --query-gpu=index,pci.bus_id,uuid,memory.free --format=csv,noheader,nounits
umask 077
"""


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write(path, text):
    with path.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(text)


def attachment(local, remote, marker):
    data = local.read_bytes()
    blob = "\n".join(textwrap.wrap(base64.b64encode(data).decode("ascii"), 88))
    shell = f'base64 --decode > "$root/{remote}" <<\'{marker}\'\n{blob}\n{marker}\n'
    return shell, f"{digest(data)}  {remote}"


def stage(site, root, python, assets, checks):
    shell = PREAMBLE + f"root='{root}'\npy='{python}'\nboot='{BOOT}'\n"
    shell += '[[ ! -e "$root" && ! -L "$root" ]]\nmkdir -m 700 "$root"\nmkdir -m 700 "$root/code" "$root/records"\n'
    if site == "241":
        shell += 'mkdir -m 700 "$root/code/scorer" "$root/incoming"\n'
    shell += 'set -o noclobber\n'
    manifest = []
    for i, (src, dst, expected) in enumerate(assets):
        body = src.read_bytes()
        if expected is not None and digest(body) != expected:
            raise ValueError(f"input for stage differs: {src}")
        append, line = attachment(src, dst, f"CL826_PAYLOAD_{i}")
        shell += append
        manifest.append(line)
    shell += 'cat > "$root/INPUTS.sha256" <<\'CL826_INPUTS\'\n' + "\n".join(manifest) + "\nCL826_INPUTS\n"
    shell += '(cd "$root" && sha256sum --check INPUTS.sha256)\n'
    shell += "export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUNBUFFERED=1\n"
    shell += checks
    shell += f'printf "CL826_STAGE_{site}_PASS root=%s\\n" "$root"\n'
    return shell


def read_capture_request():
    shell = PREAMBLE + f"root='{R243}'\npy='{PY243}'\nboot='{BOOT}'\n"
    shell += f"package='{PACKAGE243}'\ncache='{OLD243}/cache'\nwindows='{W243}'\n"
    shell += '''
(cd "$root" && sha256sum --check INPUTS.sha256)
grep -q '^P2_SYNTHETIC_PASS ' "$root/records/p2_synthetic.stdout.txt"
mkdir -m 700 "$root/capture_control"
set -o noclobber
cat > "$root/capture_control/worker.sh" <<'CL826_CAPTURE_WORKER'
set -uo pipefail
root=$1
py=$2
boot=$3
package=$4
cache=$5
windows=$6
export CUDA_VISIBLE_DEVICES= OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONUNBUFFERED=1
export TMPDIR="$root/capture_control"
umask 077
date --iso-8601=seconds
printf 'CAPTURE_START pid=%s boot=%s\n' "$$" "$(cat /proc/sys/kernel/random/boot_id)"
nice -n 12 "$py" -I -B -u -c "$boot" "$root/code/cl826_capture_targets.py" capture \
  --package "$package" --cache "$cache" --windows "$windows" --output "$root/capture"
rc=$?
printf 'EXIT %s %s\n' "$rc" "$(date --iso-8601=seconds)"
printf '%s\n' "$rc" > "$root/capture_control/exit_code"
exit "$rc"
CL826_CAPTURE_WORKER
bash -n "$root/capture_control/worker.sh"
nohup setsid bash "$root/capture_control/worker.sh" "$root" "$py" "$boot" "$package" "$cache" "$windows" </dev/null \
  > "$root/capture_control/stdout.txt" 2> "$root/capture_control/stderr.txt" &
printf '%s\n' "$!" > "$root/capture_control/spawn.pid"
printf 'CL826_CAPTURE_REQUESTED root=%s pid=%s\n' "$root" "$!"
'''
    return shell


def main():
    if json.loads(P6.read_bytes())["status"] != "P6_PASS":
        raise ValueError("P6 receipt does not pass")
    common = [
        (PLAN, "ACCEPTANCE_CL826_SCORING.md", None),
        (P6, "records/p6_results.json", None),
        (RUN / "cl826_bound.py", "code/cl826_bound.py", "6f8a12846128126c8d524462da394fb0a5887c7d010b4019a2cd333bf1305c11"),
        (RUN / "cl826_capture_targets_r2.py", "code/cl826_capture_targets.py", "1f96093eb077104213ef4239fa96103febc2ba12ab35d6224abd8d724e3de5d4"),
    ]
    score = [
        (RUN / "cl826_score_train_r2.py", "code/cl826_score_train.py", "f49c0f9882a88958cc208716b02de469215782c972e87fe4a4183f5da7b1ace5"),
        (RUN / "cl826_score_selftest.py", "code/cl826_score_selftest.py", "40db17473c2c3c7f0e729dcf5fe213971a426520c552d92efdebb7563e3e920e"),
        (B / "metrics.py", "code/metrics.py", "98ee4f8f029aa2a451be0ddc4fece1442c09d9c23b49883dd0bc4f4c655562e4"),
        (B / "d5.py", "code/d5.py", "acaa60645b0fdd740daf49e351d5a66aacf7c1a4cc370f110eecc2d569e78268"),
        (B / "d5_reports.py", "code/d5_reports.py", "d37092dd8ee84b79ccd0d09c055fe702952acf068d08dbeee32dd1f7862f1907"),
        (RUN.parent / "run_01/verify_cl826_p6.py", "code/verify_cl826_p6.py",
         "dd4254b2dbdf231866248324a4e3622f85830a3bcdcb6c136456519913fe48f4"),
        (H / "ego_scorer.py", "code/scorer/ego_scorer.py", "2c422b8302c84369941da6d15eb42ccc5c90c3ce3c6a28035719e65a931c7bb5"),
        (H / "reference_predictors.py", "code/scorer/reference_predictors.py",
         "c742eae5f289b9b1df5e3c86caf8b3394b40837e5aae932980cc60ef7dc6d9bb"),
    ]
    c241 = (
        f'"$py" -I -B -u -c "$boot" "$root/code/cl826_score_train.py" preflight --package "{PACKAGE241}" --source "{OLD241}"'
        ' > "$root/records/p1.stdout.txt" 2> "$root/records/p1.stderr.txt"\n'
        'tail -n 5 "$root/records/p1.stdout.txt"\n'
        f'"$py" -I -B -u -c "$boot" "$root/code/cl826_score_selftest.py" --package "{PACKAGE241}" --output "$root/selftest"'
        ' > "$root/records/score_synthetic.stdout.txt" 2> "$root/records/score_synthetic.stderr.txt"\n'
        'tail -n 7 "$root/records/score_synthetic.stdout.txt"\n'
    )
    c243 = (
        f'printf "%s  %s\\n" "6de96732d762231529439c25d2c31cde2eb6efc346da99f69db1d867190f8479" "{W243}" | sha256sum --check\n'
        f'"$py" -I -B -u -c "$boot" "$root/code/cl826_capture_targets.py" synthetic --package "{PACKAGE243}"'
        ' --output "$root/selftest" > "$root/records/p2_synthetic.stdout.txt" 2> "$root/records/p2_synthetic.stderr.txt"\n'
        'tail -n 6 "$root/records/p2_synthetic.stdout.txt"\n'
    )
    tasks = {
        "stage_241_cl826_r2.sh": stage("241", R241, PY241, common + score, c241),
        "stage_243_cl826_r2.sh": stage("243", R243, PY243, common, c243),
        "launch_243_cl826_capture_once_r2.sh": read_capture_request(),
    }
    binds = {"plan_sha256": digest(PLAN.read_bytes()), "p6_result_sha256": digest(P6.read_bytes()),
             "frozen_taipei": datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds"), "requests": {}}
    for name, shell in tasks.items():
        out = RUN / name
        write(out, shell)
        binds["requests"][name] = digest(out.read_bytes())
    write(RUN / "records/score_pre_run_pins_r2.json", json.dumps(binds, indent=2, sort_keys=True) + "\n")
    print(json.dumps(binds, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
