"""Verify exact wire bytes with a private-proc positive and single-field negatives."""
import ast
import json
from pathlib import Path
import runpy
import subprocess

from build_nss_r3_requests_v2 import FOREGROUND, LIVE, LIVE_MARK, END, sha

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[3]
MANIFEST = HERE / "FROZEN_CL417_NSS_R3_REQUESTS_v2.json"
BASH = "C:/Program Files/Git/bin/bash.exe"
INDEX = T5 / "cl131_post_seed2_tools/phase_b/ssh_log/index.jsonl"


def check(name, actual, expected):
    print(json.dumps({"check": name, "observed": actual, "expected": expected}, sort_keys=True), flush=True)
    if actual != expected:
        raise ValueError(name)


def main():
    manifest = json.loads(MANIFEST.read_bytes())
    wrapper_path = T5 / "cl131_post_seed2_tools/phase_b/ssh_log.py"
    check("wrapper SHA", sha(wrapper_path.read_bytes()),
          "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2")
    rules = runpy.run_path(str(wrapper_path))
    launches = {}
    for mode, variant in manifest["variants"].items():
        identity = FOREGROUND if mode == "foreground" else LIVE
        for filename, frozen in variant["requests"].items():
            path = HERE / filename
            raw = path.read_bytes()
            check("exact request " + filename, [sha(raw), len(raw)], [frozen["sha256"], frozen["bytes"]])
            check("wrapper admission " + filename,
                  bool(rules["DENY"].search(raw.decode()) or rules["RM"].search(raw.decode())), False)
            head, wire = raw.split(LIVE_MARK, 1)
            text = wire.rsplit(END, 1)[0]
            body = ast.parse(text)
            compile(body, filename, "exec")
            bindings = ast.literal_eval(body.body[0].value)
            check("scoped root and role table " + filename,
                  [bindings["policy"]["prepare_scope"]["attempt_id"], bindings["static_inventory"]],
                  [identity, variant["role_inventory"]])
            check("read-only GPU identity is first external command " + filename,
                  next(row for row in head.decode().splitlines() if "$(" in row),
                  "gpu=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader -i 1)")
            check("foreground remote timeout " + filename, b"/usr/bin/timeout 90s" in head, mode == "foreground")
            done = subprocess.run([BASH, "--noprofile", "--norc", "-n", str(path)],
                                  capture_output=True, timeout=15)
            check("Bash syntax " + filename, [done.returncode, done.stderr.decode()], [0, ""])
            env = {"__name__": "_cl417_offline_gate", "__file__": "<stdin>"}
            exec(compile(body, filename, "exec"), env)
            argv = env["bwrap_argv"]({x: "usr" + x for x in ("/bin", "/sbin", "/lib", "/lib64")}, "a" * 64)
            option = env["nss_records"]("thsxw", 1000090, 1000001, "sandboxgroup", "/fixture")
            check("projected NSS files " + filename,
                  [sorted(option), option["passwd"].decode(), argv[argv.index("/etc/passwd")-2]],
                  [["group", "nsswitch.conf", "passwd"], "thsxw:x:1000090:1000001:CL417 shadow:/fixture:/bin/bash\n", "--ro-bind"])
            check("bounded adjacent tests " + filename,
                  [b'def verify_adjacent_stack' in text, b'report["adjacent_stack"] = verify_adjacent_stack()' in text],
                  [True, True])
            check("only trusted outer scope has host proc mapping " + filename,
                  [argv[argv.index("/proc")-1], argv.count("/proc"),
                   sum(word == "--bind" for word in argv)], ["--bind", 2, 2])
            check("CPU private proc requires exact FD-linked fs type, UID map and host PID hidden " + filename,
                  ["read_proc_cpu_evidence" in env, b'fs_type == "proc"' in text, b'uid_map == [str(UID), str(UID), "1"]' in text,
                   b'not os.path.lexists("/proc/" + str(first_pid))' in text],
                  [True, True, True, True])
            mounts = [line for line in ("9 1 0:1 / /proc ro - proc proc ro",
                                       "14 9 0:2 / /proc rw - proc proc rw")]
            check("effective proc row follows the opened FD " + filename,
                  env["mount_row"](mounts, ["14"])["id"], "14")
            if mode == "foreground" or filename.endswith("PREP_R3_v2.sh"):
                kernel_actions = {node.name: ast.unparse(node).replace(identity, "<identity>")
                                  for node in body.body if isinstance(node, ast.FunctionDef)
                                  and node.name in ("bwrap_argv", "inside_enter", "read_proc_cpu_evidence",
                                                    "inside_inspect", "on_host_prepare", "on_host_probe")}
                launches[mode] = {key: sha(value.encode()) for key, value in kernel_actions.items()}
    check("foreground and live use the same real kernel paths", launches["foreground"], launches["live"])
    exact = next(iter(manifest["variants"]["foreground"]["requests"].values()))["sha256"]
    rows = [json.loads(raw) for raw in INDEX.read_text(encoding="utf-8").splitlines()]
    check("prior foreground sends in exact local wrapper index",
          [row["n"] for row in rows if row.get("request_sha256") == exact], [])
    slot = INDEX.parent / f'{max(row["n"] for row in rows)+1:04d}_10.4.42.241'
    check("next 241 log slot is not occupied", slot.exists(), False)


if __name__ == "__main__":
    main()
