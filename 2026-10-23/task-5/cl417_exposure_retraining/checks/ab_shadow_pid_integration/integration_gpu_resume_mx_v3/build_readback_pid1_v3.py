"""Derive one exact readback of the existing R2 live scope."""
import ast
from difflib import unified_diff
import json
from pathlib import Path
import runpy
import sys

from build_resume_requests_v2 import LIVE_MARK, END, READ_NAME, sha

HERE = Path(__file__).resolve().parent
OUT = "CL417_241_CPU_LIVE_READBACK_R2_PID1_v3.sh"
OLD = "dae0786432ac1e653bbeda28277cca2ba6556cf3d8aa63fc80a564a084a28215"
WRAPPER = HERE.parents[3] / "cl131_post_seed2_tools/phase_b/ssh_log.py"
MAIN = "\nif __name__ == '__main__':\n    on_host_probe(bind_policy(BASE_POLICY))\n"
CHECK = '''    observer_cgroup = Path("/proc/self/cgroup").read_text()
    cg = Path("/proc/1/cgroup").read_text()
    pid1_ticks = int(Path("/proc/1/stat").read_text().rsplit(") ", 1)[1].split()[19])
    inside_boot = Path("/proc/sys/kernel/random/boot_id").read_text().strip()
    require(cg == ready["cgroup_record"] and pid1_ticks == ready["pid1_birth"]["ticks"]
            and inside_boot == ready["boot_id"], "private PID 1 cgroup, boot or birth differs")'''
BRIDGE = '''    scoped = runpy.run_path(str(ROOT / "control/shadow_proc.py"))
    class InspectingBridge(scoped["Bridge"]):
        def ask(self, request):
            reply = super().ask(request)
            if request == {"op": "hello"}:
                self.hello = reply["peer"]
            return reply
    bridge = InspectingBridge(ROOT)
    need_peer = bridge.hello
    require(need_peer["cgroup"] == observer_cgroup and need_peer["boot"] == inside_boot
            and need_peer["namespace"] == ns["pid"] and need_peer["nspid"][-1] == os.getpid(),
            "broker peer does not bind to the independent observer")'''


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"anchor missing or ambiguous: {old[:85]}")
    return source.replace(old, new, 1)


def derive(text):
    old, end = text.rsplit(MAIN.strip(), 1)
    assert not end.strip()
    source = replace_once(old,
                          '    cg = Path("/proc/self/cgroup").read_text()\n'
                          '    require(cg == ready["cgroup_record"], "private cgroup differs")', CHECK)
    source = replace_once(source, '    bridge = runpy.run_path(str(ROOT / "control/shadow_proc.py"))["Bridge"](ROOT)', BRIDGE)
    source = replace_once(source, '    report.update(uid=UID, namespaces=ns, cgroup=cg, self_pid=pid, gate=[gate.st_dev, gate.st_ino])',
                          '    report.update(uid=UID, namespaces=ns, cgroup=cg, self_pid=pid, gate=[gate.st_dev, gate.st_ino],\n'
                          '                  pid1_cgroup=cg, pid1_ticks=pid1_ticks, boot_id=inside_boot,\n'
                          '                  observer_cgroup=observer_cgroup, observer_broker_peer=need_peer)')
    child = source + "\nif __name__ == '__main__':\n    main()\n"
    compile(child, "<exact-probe-child>", "exec")
    source = replace_once(source, 'PY, "-I", "-B", "-S", str(VERSION / "live_cpu_scope_241.py"), "inspect", sha(data)]',
                          'PY, "-I", "-B", "-S", "-", "inspect", sha(data)]')
    source = replace_once(source, '    done = subprocess.run(argv, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=15)',
                          '    done = subprocess.run(argv, input=PROBE_CHILD, capture_output=True, text=True, timeout=15)')
    source = replace_once(source, '    require(report["namespaces"] == ready["live_namespaces"] and report["cgroup"] == ready["cgroup_record"]',
                          '    require(report["namespaces"] == ready["live_namespaces"]\n'
                          '            and report["pid1_cgroup"] == live["cgroup"] == ready["cgroup_record"]\n'
                          '            and report["boot_id"] == live["boot"] == ready["boot_id"]\n'
                          '            and report["pid1_ticks"] == live["ticks"] == ready["pid1_birth"]["ticks"]')
    return source, child


def main():
    parent = (HERE / READ_NAME).read_bytes()
    assert sha(parent) == OLD
    head, wire = parent.split(LIVE_MARK, 1)
    prior = wire.rsplit(END, 1)[0].decode()
    host, child = derive(prior)
    program = (host + "\nPROBE_CHILD = " + repr(child) + "\n" + MAIN).encode()
    body = compile(ast.parse(program), OUT, "exec")
    del body
    wire = head + LIVE_MARK + program + END
    rules = runpy.run_path(str(WRAPPER))
    assert not (rules["DENY"].search(wire.decode()) or rules["RM"].search(wire.decode()))
    delta = "".join(unified_diff(prior.splitlines(keepends=True), (host + MAIN).splitlines(keepends=True),
                                 fromfile=READ_NAME, tofile=OUT))
    for name, content in ((OUT, wire), ("readback_pid1_v3.diff", delta.encode()),
                          ("readback_pid1_child_v3.py", child.encode())):
        with (HERE / name).open("xb") as stream:
            stream.write(content)
    print(json.dumps({"readback_sha256": sha(wire), "bytes": len(wire), "old": OLD, "child_sha256": sha(child.encode()),
                      "operation": "one independent readback only"}, sort_keys=True))


if __name__ == "__main__":
    main()
