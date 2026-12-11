"""Carry the R5 device binding through the automatic and independent observers."""
import build_shadow_ordinal_r5 as r5
from build_shadow_ordinal_r5 import sha, swap


FOREGROUND = "cl417-ab-rehearsal-20261125-exit-f6"
LIVE = "cl417-ab-rehearsal-20261125-exit-r6"
FOREGROUND_WIRE = "CL417_241_FOREGROUND_CPU_EXIT_F6.sh"
LIVE_WIRE = "CL417_241_CPU_LIVE_PREP_R6.sh"
READ_WIRE = "CL417_241_CPU_LIVE_READBACK_R6.sh"
MANIFEST = "FROZEN_CL417_SHADOW_ORDINAL_R6.json"


def routes(files, deploy, identity):
    original_observer = sha(files["control/observe_shared_r2.py"])
    rebind_r5(files, deploy, identity)
    observer = "control/observe_shared_r2.py"
    r5.patch(files, observer, (
        ('    if min(args.job_pid, args.entry_pid) < 2:',
         '    mount_ns = os.readlink("/proc/self/ns/mnt")\n'
         '    approved_mnt = lock["site"]["observation_mount_namespaces"]\n'
         '    modes = [name for name, ns in approved_mnt.items() if ns == mount_ns]\n'
         '    if set(approved_mnt) != {"host", "projected"} or len(modes) != 1:\n'
         '        raise ValueError("observer mount is neither the signed host nor the signed projected view")\n'
         '    gpu_view = modes[0]\n'
         '    if min(args.job_pid, args.entry_pid) < 2:'),
        ('"shadow_gpu_ordinal": lock["site"]["shadow_gpu_ordinal"],',
         '"shadow_gpu_ordinal": lock["site"]["shadow_gpu_ordinal"],\n'
         '               "capture_gpu_view": gpu_view, "capture_mount_namespace": mount_ns,\n'
         '               "approved_observation_mount_namespaces": approved_mnt,'),
    ))
    r5.patch(files, "control/check_shared_r2.py", (
        ('"approved_gpu_index", "approved_gpu_uuid", "shadow_gpu_ordinal")',
         '"approved_gpu_index", "approved_gpu_uuid", "shadow_gpu_ordinal", "capture_gpu_view",\n'
         '                                      "capture_mount_namespace", "approved_observation_mount_namespaces")'),
        ('    selected = [row for row in boards if row[0] == str(capture["approved_gpu_index"])]\n'
         '    if not selected:\n'
         '        return {"status": "UNKNOWN", "missing": ["approved index NVML board row"], "checks": observed}',
         '    selected = select_observed_board(capture, boards, want)\n'
         '    if not selected:\n'
         '        return {"status": "UNKNOWN", "missing": ["bound NVML board row"], "checks": observed}'),
        ('def check(capture):',
         '''def select_observed_board(capture, boards, want):
    namespaces = capture["approved_observation_mount_namespaces"]
    view = capture["capture_gpu_view"]
    if (set(namespaces) != {"host", "projected"} or len(set(namespaces.values())) != 2
            or view not in namespaces or capture["capture_mount_namespace"] != namespaces[view]):
        raise ValueError("unbound NVML observation mount")
    field = "approved_gpu_index" if view == "host" else "shadow_gpu_ordinal"
    if view == "projected":
        want("projected NVML view contains only the signed physical card", len(boards), 1)
    return [row for row in boards if row[0] == str(capture[field])]


def check(capture):'''),
    ))
    host_evidence = "control/host_evidence.py"
    r5.patch(files, host_evidence, (
        (f"OBSERVER_SHA = '{original_observer}'", f"OBSERVER_SHA = '{sha(files[observer])}'"),
        ("    if (lock['site']['nvidia_smi'], lock['site']['gpu_uuid']) != ('/usr/bin/nvidia-smi', GPU):",
         "    if (lock['site']['nvidia_smi'], lock['site']['gpu_uuid'], lock['site']['gpu_index'],\n"
         "            lock['site']['shadow_gpu_ordinal']) != ('/usr/bin/nvidia-smi', GPU, 1, 0):"),
    ))


def sources(source, identity):
    body = source_r5(source, identity)
    body = swap(body, '    env = {"PATH": "/usr/bin:/bin", "LC_ALL": "C", "HOME": str(ROOT),',
                '    observation_mounts = {\n'
                '        "host": os.readlink("/proc/self/ns/mnt"),\n'
                '        "projected": os.readlink(f"/proc/{ready[\'host_witness_pid\']}/ns/mnt"),\n'
                '    }\n'
                '    require(len(set(observation_mounts.values())) == 2, "host and projected observer mounts coincide")\n'
                '    env = {"PATH": "/usr/bin:/bin", "LC_ALL": "C", "HOME": str(ROOT),')
    return swap(body, '"gpu_index": 1, "shadow_gpu_ordinal": 0},',
                '"gpu_index": 1, "shadow_gpu_ordinal": 0,\n'
                '                     "observation_mount_namespaces": observation_mounts},')


rebind_r5 = r5.rebind_routes
source_r5 = r5.source_for


def main():
    r5.FOREGROUND, r5.LIVE = FOREGROUND, LIVE
    r5.FOREGROUND_WIRE, r5.LIVE_WIRE, r5.READ_WIRE = FOREGROUND_WIRE, LIVE_WIRE, READ_WIRE
    r5.MANIFEST = MANIFEST
    r5.rebind_routes, r5.source_for = routes, sources
    r5.main()


if __name__ == "__main__":
    main()
