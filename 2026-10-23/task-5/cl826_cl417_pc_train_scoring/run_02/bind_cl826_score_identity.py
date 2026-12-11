"""Bind the first CL826 scoring launch, the matching exit and the preserved output."""

import argparse
import json
from pathlib import Path
import re

import cl826_bound as B


RUN = Path(__file__).resolve().parent
T5 = RUN.parents[1]
ROOT = "/home/thsxw/cl417_exposure/cl826_pc_train_scoring_20261201_02_r2"
LOGS = T5 / "cl131_post_seed2_tools/phase_b/ssh_log"


def envelope(path):
    lines = path.read_text(encoding="utf-8").splitlines()
    tag = re.fullmatch(r"\[ssh_log\] #(\d+) host=10[.]4[.]42[.]241 rc=0", lines[-1])
    B.need(tag is not None, "241 wrapper did not succeed")
    num = int(tag[1])
    raw = LOGS / f"{num:04d}_10.4.42.241"
    meta = B.read_json(raw / "meta.json")
    B.pin(raw / "stdout.txt", meta["stdout_sha256"])
    B.pin(raw / "stderr.txt", meta["stderr_sha256"])
    B.need(meta["rc"] == 0 and meta["n"] == num, "wrapper metadata mismatch")
    return lines, num, meta


def exact_line(lines, pattern):
    matches = [match for line in lines if (match := re.fullmatch(pattern, line))]
    B.need(len(matches) == 1, f"missing or multiple lines: {pattern}")
    return matches[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--start", type=Path, required=True)
    parser.add_argument("--terminal", type=Path, required=True)
    args = parser.parse_args()
    start, started_no, started = envelope(args.start)
    lines, ended_no, ended = envelope(args.terminal)
    pid = int(exact_line(start, rf"CL826_SCORE_REQUESTED root={ROOT} pid=(\d+)")[1])
    exact_line(lines, rf"SCORE_EXIT 0 pid={pid}")
    out = RUN / "terminal_products/241"
    raw = (out / "score_control/stdout.txt").read_text().splitlines()
    worker = exact_line(raw, rf"SCORE_WORKER_START pid={pid} boot=([a-z0-9-]+)")
    exact_line(raw, r"EXIT 0 .+")
    final = [json.loads(line.split(" ", 1)[1]) for line in raw if line.startswith("CL826_READOUT ")]
    B.need(len(final) == 1, "score output disposition is ambiguous")
    B.pin(out / "score/READOUT.json", final[0]["readout_sha256"])
    B.pin(out / "score/OUTPUTS.json", final[0]["outputs_sha256"])
    pins = B.read_json(RUN / "records/score_launch_pins.json")
    B.need(started["request_sha256"] == pins["request_sha256"], "launched score did not bind the frozen request")
    output = dict(pid=pid, boot_id=worker[1], receipt=started_no, terminal_receipt=ended_no,
                  requested_taipei=started["start"], terminal_taipei=ended["start"],
                  start_stdout_sha256=started["stdout_sha256"], terminal_stdout_sha256=ended["stdout_sha256"],
                  readout_sha256=final[0]["readout_sha256"], outputs_sha256=final[0]["outputs_sha256"],
                  process_rc=0)
    B.save_json(RUN / "records/score_launch_identity.json", output)
    B.log("CL826_IDENTITY_PASS", **output)


if __name__ == "__main__":
    main()
