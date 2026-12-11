"""Rebind the approved synthetic bundle and package the same real entry for two CPU scopes."""
import ast
import copy
import gzip
import hashlib
import io
import json
from pathlib import Path
from build_readback_pid1_v3 import derive as derive_readback
import pickle

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[3]
PREV = HERE.parent / "integration_gpu_live_repair_2"
STATIC = HERE.parent / "integration_gpu_job_signoff/CL417_AB_GPU_CPU_STATIC_STAGE_241_r2.sh"
ORIGINAL = "cl417-ab-rehearsal-20261125-exit-r1"
FOREGROUND = "cl417-ab-rehearsal-20261125-exit-f4"
LIVE = "cl417-ab-rehearsal-20261125-exit-r4"
PREFIX = "/home/thsxw/cl417_exposure/ab_shadow/"
STATIC_NAME = "CL417_241_FOREGROUND_CPU_NSS_EXIT_F4_v1.sh"
LIVE_NAME = "CL417_241_CPU_NSS_LIVE_PREP_R4_v1.sh"
READ_NAME = "CL417_241_CPU_NSS_LIVE_READBACK_R4_v1.sh"
STAGE_MARK = b"<<'CL417_CPU_STATIC_PY'\n"
LIVE_MARK = b"<<'CL417_CPU_LIVE_PY'\n"
END = b"CL417_CPU_LIVE_PY\n"
BASIS_NAME = "FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md"
SIGNOFF = "staged/deploy/"
SOURCE_INDEX = "fixtures/cl417-ab-pure-synthetic/train/file_list.pkl"
ARM_INDEX = "inputs/cache/cl417-ab-pure-synthetic/train/file_list.pkl"
H5_NAME = "fixtures/cl417-ab-pure-synthetic/train/0.h5"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def encode(obj):
    return (json.dumps(obj, ensure_ascii=True, sort_keys=True, separators=(",", ":")) + "\n").encode()


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def pin(path, wanted):
    raw = path.read_bytes()
    require(sha(raw) == wanted, "input changed: " + str(path))
    return raw


def swap(raw, old, new):
    require(raw.count(old) == 1, "expected exactly one anchor: " + repr(old[:100]))
    return raw.replace(old, new, 1)


def read_original():
    static = pin(STATIC, "f2b0f65ec0f794b6fc69f5a95fd49aa3de7f512962bb85511287d2a520a7eca3")
    prior = pin(PREV / "CL417_AB_241_CPU_LIVE_PREP_r4c.sh",
                "d7654a4bf2010da7d74a1c1bf6978d03f012b01db1d2ae3becf23480a571182d")
    base = json.loads(pin(PREV / "FROZEN_LIVE_SCOPE_REPAIR_R4C.json",
                          "fb15838256f7cb7aac734bc47d1b8d21832b8fe16d46b686d286439376e12bbe"))
    body = static.split(STAGE_MARK, 1)[1].rsplit(b"CL417_CPU_STATIC_PY\n", 1)[0]
    encoded, inventory, plan = ast.literal_eval(ast.parse(body).body[1].value)
    flat = gzip.decompress(bytes.fromhex(encoded))
    files, cursor = {}, 0
    for role, row in inventory.items():
        end = cursor + row["bytes"]
        files[role] = flat[cursor:end]
        require(sha(files[role]) == row["sha256"], "old role bytes differ: " + role)
        cursor = end
    require(len(files) == 42 and len(flat) == cursor == 13052405, "old bundle differs")
    start = body.index(b"import gzip\n")
    stage_source = body[start:body.rindex(b'if __name__ == "__main__":')].decode()
    live_source = pin(PREV / "live_cpu_scope_241_r4c.py",
                      "322b57db99c2b2b13ecb07b4fe4d051725fc04c5d1b7953c832b12aa28083517").decode()
    pack = {name: pin(PREV / name, base["policy"]["candidate_files"][name])
            for name in ("start_shared.py", "start_shadow_r3.py")}
    # Interpret the launch predecessor as a historical input, not as current scope evidence.
    return files, plan, stage_source, live_source, base["policy"], pack, prior.split(LIVE_MARK, 1)[0]


class PlainIndex(pickle.Unpickler):
    def find_class(self, module, name):
        raise ValueError("synthetic index must be plain data")


def index(raw):
    handle = io.BytesIO(raw)
    value = PlainIndex(handle).load()
    require(isinstance(value, dict) and not handle.read(1), "unexpected index shape or trailer")
    return value


def static_variant(old_roles, old_plan, name):
    new = {}
    renamed_watch = "control/watcher/scripts/00000000_04_00.0/" + ORIGINAL + "/start_241.sh"
    mutable = {SOURCE_INDEX, ARM_INDEX, "control/watcher/SCRIPT_SHA256.json",
               SIGNOFF + "frozen/formal_application.json", SIGNOFF + "frozen/frozen_roots.json",
               SIGNOFF + "frozen/" + BASIS_NAME, SIGNOFF + "job/job_payload.json"}
    old, replacement = ORIGINAL.encode(), name.encode()
    for path, raw in old_roles.items():
        changed = old in raw and path != H5_NAME
        require(not changed or path in mutable, "unexpected root binding in " + path)
        new[path.replace(ORIGINAL, name)] = raw.replace(old, replacement) if changed else raw
    for path, want_h5 in ((SOURCE_INDEX, H5_NAME), (ARM_INDEX, "inputs/cache/cl417-ab-pure-synthetic/train/0.h5")):
        original, now = index(old_roles[path]), index(new[path])
        require(len(now) == 512 and list(now) == list(original), "index membership/order diverges")
        for key, row in now.items():
            expected = dict(original[key], h5_path=PREFIX + name + "/" + want_h5)
            require(row == expected, "synthetic data index changed outside H5 alias")
    require(new[H5_NAME] == old_roles[H5_NAME], "source H5 changed")
    member = "frozen/frozen_h_manifest.jsonl"
    require(new["inputs/" + member] == new[SIGNOFF + member] == old_roles[SIGNOFF + member],
            "member bytes changed")
    basis_key = SIGNOFF + "frozen/" + BASIS_NAME
    new[basis_key] += ("\n本文件由 DISPATCH_CL417_RESUME_TO_MX_V3.md 授权重绑影子路径。"
                       "原合成成员和 H5 保持原字节。两份索引只重绑同一 H5 的目录路径，"
                       "新索引摘要由派发验收清单绑定。\n").encode()
    roots_key = SIGNOFF + "frozen/frozen_roots.json"
    roots = json.loads(new[roots_key])
    root = roots["roots"][0]
    root["file_list_sha256"] = sha(new[ARM_INDEX])
    root["acceptance"]["basis"]["sha256"] = sha(new[basis_key])
    new[roots_key] = encode(roots)
    payload_key, job_key = SIGNOFF + "job/job_payload.json", SIGNOFF + "job/job.json"
    payload = json.loads(new[payload_key])
    job = json.loads(new[job_key])
    job["job_payload_sha256"] = sha(new[payload_key])
    job["frozen_sha"] = {key: sha(new[SIGNOFF + "frozen/" + key]) for key in job["frozen_sha"]}
    new[job_key] = encode(job)
    plan = json.loads(encode(old_plan).replace(old, replacement))
    plan["files"] = {key: sha(new[SIGNOFF + key]) for key in plan["files"]}
    for row in plan["input_roots"]:
        row.update(source_list_sha256=sha(new[SOURCE_INDEX]), arm_list_sha256=sha(new[ARM_INDEX]))
    require(payload["common"]["seed"] == payload["common"]["data_order_seed"] == 20261007
            and payload["common"]["learning_rate"] == 0.00075 and payload["batch"] == 128
            and payload["samples"] == 512 and payload["common"]["load_num_workers"] == 4
            and payload["decisions"]["run_wait_s"] == 1740 and payload["wait"]["limit"] == 60
            and payload["runs"][0]["reservation"] == 4294967296
            and payload["runs"][0]["id"] == name and payload["parent"] is None,
            "job decisions differ")
    require(new[renamed_watch.replace(ORIGINAL, name)] == old_roles[renamed_watch],
            "watcher start code changed")
    role_table = {p: {"bytes": len(raw), "sha256": sha(raw)} for p, raw in sorted(new.items())}
    return new, role_table, plan


def adapted(source, name):
    source = source.replace(ORIGINAL, name)
    swaps = (
        ('("--ro-bind", "/proc", "/proc", "--dev"', '("--bind", "/proc", "/proc", "--dev"'),
        ('def on_host_prepare(policy, payloads):', 'def on_host_prepare(policy, payloads, foreground_only=False):'),
        ('    os.execv(BWRAP, bwrap_argv(legacy, sha(prep_raw)))',
         '    argv = bwrap_argv(legacy, sha(prep_raw))\n'
         '    if foreground_only:\n        return foreground(argv, policy, sha(prep_raw))\n'
         '    os.execv(BWRAP, argv)'),
        ('def on_host_probe(policy):', 'def on_host_probe(policy, lock_candidate=True):'),
        ('    live = broker["snapshot"](pid1["pid"], ready["boot_id"], UID, owned=True)',
         '    live = broker["snapshot"](pid1["pid"], ready["boot_id"], UID, owned=True)\n'
         '    wrapper = broker["snapshot"](live["parent"], ready["boot_id"], UID, owned=True) if live else None'),
        ('    require(controller and live and witness and live["ticks"]',
         '    require(controller and live and witness and wrapper and wrapper["parent"] == controller["pid"] and live["ticks"]'),
        ('    lock = propose_site_lock(policy, ready, sha(ready_raw), report)',
         '    if not lock_candidate:\n'
         '        return {"boot_id": ready["boot_id"], "host_witness": witness, "controller": controller,\n'
         '                "namespace_wrapper": wrapper, "private_pid1": live, "probe": report}\n'
         '    lock = propose_site_lock(policy, ready, sha(ready_raw), report)'),
        ('        print(json.dumps(inside_inspect(args.prepare_sha256), sort_keys=True))',
         '        print(json.dumps(read_proc_cpu_evidence(args.prepare_sha256), sort_keys=True))'),
        ('if __name__ == "__main__":\n    main()', ''),
    )
    for old, new in swaps:
        source = swap(source, old, new)
    addon = (HERE / "foreground_additions.pyfrag").read_text(encoding="utf-8")
    source = swap(source, '"/usr", "/etc/ld.so.cache", "/etc/passwd", "/etc/group", "/etc/nsswitch.conf",',
                  '"/usr", "/etc/ld.so.cache",')
    source = swap(source, '    for src in SYS_PATHS:',
                  '    for name in ("passwd", "group", "nsswitch.conf"):\n'
                  '        cmd.extend(("--ro-bind", str(VERSION / name), "/etc/" + name))\n'
                  '    for src in SYS_PATHS:')
    source = swap(source, '    VERSION.mkdir(mode=0o700)',
                  '    nss = host_nss_records()\n    VERSION.mkdir(mode=0o700)\n'
                  '    for name, raw in nss.items():\n        write_new(VERSION / name, raw)')
    source = swap(source, '    report = projection_evidence()\n    emit("OUTER_PROJECTION", report)',
                  '    report = projection_evidence()\n    report["nss"] = verify_nss()\n    emit("OUTER_PROJECTION", report)')
    source = swap(source, '    report = projection_evidence()\n    ns =',
                  '    report = projection_evidence()\n    report["nss"] = verify_nss()\n    report["adjacent_stack"] = verify_adjacent_stack()\n    ns =')
    extra = (HERE / "nss_scope_additions_v2.pyfrag").read_text(encoding="utf-8")
    stack = (HERE / "nss_adjacent_nvml_diagnostic.pyfrag").read_text(encoding="utf-8")
    return source + "\noriginal_inspect = inside_inspect\n" + addon + "\n" + extra + "\n" + stack + "\n"


def wrapped(head, source, base, run, stage_wire=None):
    if run:
        head = swap(head, b"exec python3 ", b"exec /usr/bin/timeout 90s python3 ")
    if stage_wire is None:
        body = source + "\nif __name__ == '__main__':\n    on_host_probe(bind_policy(BASE_POLICY))\n"
        given = "BASE_POLICY = " + repr(base) + "\n"
    else:
        staging, manifest, code, bundle = stage_wire
        # Limit line length of the compressed transfer without changing its bytes.
        blocks = "(\n" + "".join("    " + repr(staging[i:i+100]) + "\n"
                                 for i in range(0, len(staging), 100)) + ")"
        given = ("BASE_POLICY = " + repr(base) + "\nSTAGE_BLOB = " + blocks + "\n"
                 "STAGE_CODE = " + repr(code) + "\nCANDIDATE = " + repr(bundle) + "\n")
        body = (source + "\nif __name__ == '__main__':\n"
                "    # Verify host prerequisites before creating a permanent scoped directory.\n"
                "    system_layout()\n"
                "    host_nss_records()\n"
                "    ns = {'__name__': '_cl417_static_stage'}\n"
                "    exec(compile(STAGE_CODE, '<exact-static-stage>', 'exec'), ns)\n"
                "    ns['stage'](STAGE_BLOB, BASE_POLICY['static_inventory'], BASE_POLICY['deployment'])\n"
                "    BASE_POLICY['deployment']['input_roots'][0]['mtime_seconds'] = None\n"
                f"    on_host_prepare(bind_policy(BASE_POLICY), CANDIDATE, foreground_only={run!r})\n")
    return head + LIVE_MARK + (given + body + "\n").encode() + END


def main():
    old_roles, old_plan, stage, live, policy, pinned_launch, head = read_original()
    variants = {}
    for name, foreground in ((FOREGROUND, True), (LIVE, False)):
        files, inventory, deployment = static_variant(old_roles, old_plan, name)
        actual_source = adapted(live, name)
        remote_source = (actual_source + "\nif __name__ == '__main__':\n    main()\n").encode()
        pack = {**pinned_launch, "live_cpu_scope_241.py": remote_source}
        base = json.loads(encode(policy).replace(ORIGINAL.encode(), name.encode()))
        base["candidate_files"] = {path: sha(data) for path, data in pack.items()}
        base["prepare_scope"]["prepare_seconds"] = 55 if foreground else 810
        base["original_roles"] = {path: inventory[path] for path in base["original_roles"]}
        base["launch_bundle"] = {path: inventory[path]["sha256"] for path in base["launch_bundle"]
                                 if path != "control/deploy_inputs.json"}
        box = {"policy": base, "static_inventory": inventory, "deployment": deployment}
        compressed = gzip.compress(b"".join(files[path] for path in inventory), mtime=0).hex()
        encoded_roles = {path: gzip.compress(blob, mtime=0).hex() for path, blob in pack.items()}
        request = wrapped(head, actual_source, box, foreground,
                          (compressed, deployment, stage.replace(ORIGINAL, name), encoded_roles))
        scripts = {STATIC_NAME if foreground else LIVE_NAME: request}
        if not foreground:
            old_wire = wrapped(head, actual_source, box, False)
            prefix, here = old_wire.split(LIVE_MARK, 1)
            host, child = derive_readback(here.rsplit(END, 1)[0].decode())
            scripts[READ_NAME] = prefix + LIVE_MARK + (host + "\nPROBE_CHILD = " + repr(child) +
                "\nif __name__ == '__main__':\n    on_host_probe(bind_policy(BASE_POLICY))\n").encode() + END
        for filename, raw in scripts.items():
            with (HERE / filename).open("xb") as stream:
                stream.write(raw)
        summary = {"root": PREFIX + name, "prepare_scope_sha256": sha(encode(base["prepare_scope"])),
                   "role_inventory": inventory, "exact_remote_code_sha256": sha(remote_source),
                   "requests": {filename: {"sha256": sha(raw), "bytes": len(raw)} for filename, raw in scripts.items()},
                   "uses_same_entry_and_isolation_as_foreground": True}
        variants["foreground" if foreground else "live"] = summary
    result = {"dispatch_sha256": "642d77a77722eafc73a7335e71811ddffc2c8a10242e194c64f3290611e8df31",
              "host": "10.4.42.241", "variants": variants,
              "timeouts_seconds": {"foreground_ssh": 115, "live_ssh": 3540, "live_readback_ssh": 45},
              "live_authority": "PENDING_EXACT_SIGNOFF"}
    (HERE / "FROZEN_CL417_NSS_R4_REQUESTS_v1.json").write_bytes(encode(result))
    print(json.dumps({key: val["requests"] for key, val in variants.items()}, sort_keys=True))


if __name__ == "__main__":
    main()
