"""Freeze a later authority-bound shadow transport. This program does not send it."""
import argparse
import ast
import json
from pathlib import Path
import runpy

from build_nss_r4_requests_v1 import LIVE_MARK, END, sha
from build_shadow_observation_r6 import LIVE_WIRE as LIVE_NAME

HERE = Path(__file__).resolve().parent
TEMPLATE_NAME = "site_handoff_consumer_r6_template.py"
ACTIONS = {"handoff": "LAB_AB_ONE_ATTEMPT", "release": "LAB_AB_WATCHER_RELEASE",
           "watcher-identity": "LAB_AB_READBACK", "observe": "LAB_AB_READBACK",
           "independent-readback": "LAB_AB_READBACK"}


def load(path, expected):
    raw = path.read_bytes()
    if sha(raw) != expected:
        raise ValueError(f"{path.name}: claimed bytes differ")
    return raw


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=tuple(ACTIONS))
    parser.add_argument("--binding", type=Path, required=True)
    parser.add_argument("--binding-sha256", required=True)
    parser.add_argument("--authority", type=Path, required=True)
    parser.add_argument("--authority-sha256", required=True)
    parser.add_argument("--authority-claims", type=Path, required=True)
    parser.add_argument("--template-sha256", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    data = json.loads(load(args.binding, args.binding_sha256))
    if "authority_dispatch_sha256" in data:
        raise ValueError("the authority digest is attached after the binding is approved")
    authority = load(args.authority, args.authority_sha256).decode("utf-8")
    receipt = args.authority_claims.read_text("utf-8").strip().splitlines()
    if (not receipt or receipt[-1] != "RESULT: PASS"
            or f'draft sha256 after fill: {args.authority_sha256}' not in receipt
            or args.binding_sha256 not in authority):
        raise ValueError("later exact dispatch lacks PASS or does not name this binding")
    if data["authorized_action"] != ACTIONS[args.mode]:
        raise ValueError("requested operation differs from its authority")
    data["authority_dispatch_sha256"] = args.authority_sha256
    template = load(HERE / TEMPLATE_NAME, args.template_sha256)
    head = (HERE / LIVE_NAME).read_bytes().split(LIVE_MARK, 1)[0]
    wire = (f"CMD = {args.mode!r}\nREQUEST = {data!r}\n").encode() + template + b"\n"
    compile(ast.parse(wire), str(args.output), "exec")
    request = head + LIVE_MARK + wire + END
    wrapper = runpy.run_path(str(HERE.parents[3] / "cl131_post_seed2_tools/phase_b/ssh_log.py"))
    text = request.decode()
    if wrapper["DENY"].search(text) or wrapper["RM"].search(text):
        raise ValueError("original wrapper would refuse this exact request")
    if args.output.resolve().parent != HERE or args.output.suffix != ".sh":
        raise ValueError("write the frozen transport only to the current candidate directory")
    with args.output.open("xb") as stream:
        stream.write(request)
    print(json.dumps({"state": "FROZEN_ONLY", "file": str(args.output),
                      "request_sha256": sha(request), "bytes": len(request)}))


if __name__ == "__main__":
    main()
