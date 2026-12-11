"""Bind the projected GPU ordinal without changing the host or scientific target."""
import gzip
import json

import build_nss_r4_requests_v1 as previous
from build_nss_r4_requests_v1 import HERE, ORIGINAL, PREFIX, SIGNOFF, encode, require, sha, swap


FOREGROUND = "cl417-ab-rehearsal-20261125-exit-f5"
LIVE = "cl417-ab-rehearsal-20261125-exit-r5"
FOREGROUND_WIRE = "CL417_241_FOREGROUND_CPU_EXIT_F5.sh"
LIVE_WIRE = "CL417_241_CPU_LIVE_PREP_R5.sh"
READ_WIRE = "CL417_241_CPU_LIVE_READBACK_R5.sh"
MANIFEST = "FROZEN_CL417_SHADOW_ORDINAL_R5.json"
GPU = "GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581"
BUS = "00000000:04:00.0"


def patch(files, role, changes):
    source = files[role].decode()
    for old, new in changes:
        source = swap(source, old, new)
    files[role] = source.encode()


def rebind_routes(files, deployment, identity):
    script = f"00000000_04_00.0/{identity}/start_241.sh"
    start = "control/watcher/scripts/" + script
    patch(files, start, (
        ("idx=1; want=00000000:04:00.0", f"idx=0; want={BUS}; want_uuid={GPU}"),
        ("bus=$(nvidia-smi --id=$idx --query-gpu=pci.bus_id --format=csv,noheader < /dev/null | tr -d ' ')",
         "card=$(nvidia-smi --query-gpu=index,pci.bus_id,uuid --format=csv,noheader < /dev/null) || exit 3\n"
         'if [ "$card" != "$idx, $want, $want_uuid" ]; then echo "STOP: unexpected projected GPU: $card"; exit 3; fi\n'
         'bus="$want"'),
        ('gpu$idx bus=$bus used_mib=', 'host_gpu=1 shadow_ordinal=$idx bus=$bus uuid=$want_uuid used_mib='),
    ))
    files["control/watcher/SCRIPT_SHA256.json"] = encode({script: sha(files[start])})
    patch(files, "control/watcher/watch_shared.py", (
        ("CARDS = {'00000000:04:00.0': 1}  # supplement 06: GPU1 only",
         f"CARDS = {{'{BUS}': 0}}  # only host GPU1 is projected\nCARD_UUID = '{GPU}'"),
        ("    for line in smi(['--query-gpu=index,pci.bus_id,memory.used,memory.total', '--format=csv,noheader,nounits']).splitlines():\n"
         "        p = [x.strip() for x in line.split(',')]\n"
         "        if len(p) == 4 and p[1] in CARDS:\n"
         "            out[p[1]] = {'index': int(p[0]), 'used': int(p[2]), 'total': int(p[3]), 'own': [], 'others': [], 'mps': 0}",
         "    raw_cards = smi(['--query-gpu=index,pci.bus_id,uuid,memory.used,memory.total', '--format=csv,noheader,nounits'])\n"
         "    rows = [[item.strip() for item in line.split(',')] for line in raw_cards.splitlines()]\n"
         "    if len(rows) != 1 or len(rows[0]) != 5 or rows[0][:3] != [str(CARDS[BUS]), BUS, CARD_UUID]:\n"
         "        return out\n"
         "    _, _, _, used, total = rows[0]\n"
         "    if not used.isdecimal() or not total.isdecimal():\n"
         "        return out\n"
         "    out[BUS] = {'index': CARDS[BUS], 'used': int(used), 'total': int(total), 'own': [], 'others': [], 'mps': 0}"),
    ))
    patch(files, "control/identity_broker.py", (
        ("'--format=csv,noheader', '-i', '1')", "'--format=csv,noheader')"),
        ("if card.strip() != '1, 00000000:04:00.0, ' + GPU:",
         "if card.strip() != '0, 00000000:04:00.0, ' + GPU:"),
        ("'host GPU index does not name the same UUID/BDF'",
         "'the broker mount must project only host GPU1 as private ordinal 0'"),
        (r"r'^\|\s+1\s+\S+", r"r'^\|\s+0\s+\S+"),
    ))
    patch(files, SIGNOFF + "job_formal_local.py", (
        ("        if len(rows) != 1:\n            raise CardMismatch('%d cards with index %r' % (len(rows), target['index']))",
         "        if len(cards) != 1 or len(rows) != 1:\n"
         "            raise CardMismatch('the private device view must contain only the bound ordinal')"),
        ("        if card['bus_id'].lower() != target['bus_id'] or card['name'] != target['name']:",
         "        if (card['bus_id'].lower(), card['name'], card['uuid']) != (target['bus_id'], target['name'], target['uuid']):"),
    ))
    patch(files, "control/observe_shared_r2.py", (
        ('"approved_gpu_index": lock["site"]["gpu_index"], "approved_gpu_bdf": lock["site"]["gpu_bdf"],',
         '"approved_gpu_index": lock["site"]["gpu_index"],\n'
         '               "shadow_gpu_ordinal": lock["site"]["shadow_gpu_ordinal"],\n'
         '               "approved_gpu_bdf": lock["site"]["gpu_bdf"],'),
    ))
    patch(files, "control/check_shared_r2.py", (
        ('"approved_gpu_index", "approved_gpu_uuid")',
         '"approved_gpu_index", "approved_gpu_uuid", "shadow_gpu_ordinal")'),
        ('    selected = [row for row in boards if row[0] == str(capture["approved_gpu_index"])]',
         '    want("signed host and isolated ordinals",\n'
         '         [capture["approved_gpu_index"], capture["shadow_gpu_ordinal"]], [1, 0])\n'
         '    selected = [row for row in boards if row[0] == str(capture["approved_gpu_index"])]'),
        ('    want("candidate index token retained", entry["visible"].get("CUDA_VISIBLE_DEVICES"),\n'
         '         str(capture["approved_gpu_index"]))',
         '    want("isolated candidate ordinal retained", entry["visible"].get("CUDA_VISIBLE_DEVICES"),\n'
         '         str(capture["shadow_gpu_ordinal"]))'),
    ))

    payload_key = SIGNOFF + "job/job_payload.json"
    payload = json.loads(files[payload_key])
    target = payload["gpu_target"]
    env = payload["runs"][0]["env"]
    require((target["index"], target["visible"], target["bus_id"], env["CUDA_VISIBLE_DEVICES"]) ==
            (1, "1", BUS, "1") and "uuid" not in target, "predecessor host index binding differs")
    target.update(index=0, visible="0", uuid=GPU)
    env["CUDA_VISIBLE_DEVICES"] = "0"
    files[payload_key] = encode(payload)
    job_key = SIGNOFF + "job/job.json"
    job = json.loads(files[job_key])
    job["job_payload_sha256"] = sha(files[payload_key])
    files[job_key] = encode(job)
    pin_key = "control/code_pins.json"
    pins = json.loads(files[pin_key])
    pins["job_formal_local.py"] = sha(files[SIGNOFF + "job_formal_local.py"])
    files[pin_key] = encode(pins)
    deployment["files"] = {role: sha(files[SIGNOFF + role]) for role in deployment["files"]}


def source_for(source, identity):
    body = previous.adapted(source, identity)
    body = swap(body, '"gpu_uuid": GPU, "gpu_bdf": BUS},',
                '"gpu_uuid": GPU, "gpu_bdf": BUS, "gpu_index": 1, "shadow_gpu_ordinal": 0},')
    body = body[:body.index("def verify_adjacent_stack():")]
    checks = (HERE / "nss_adjacent_nvml_diagnostic.pyfrag").read_text(encoding="utf-8")
    checks = checks[:checks.index("    # Read-only NVML identity")]
    return body + checks + '''    # The first external command on the host separately requires physical index 1.
    program = ["/usr/bin/nvidia-smi", "--query-gpu=index,pci.bus_id,uuid", "--format=csv,noheader"]
    evidence = {}
    for label, query in (("projected_view", program), ("by_uuid", program + ["-i", GPU])):
        response = subprocess.run(query, capture_output=True, text=True, timeout=5, check=False)
        evidence[label] = {"rc": response.returncode, "stdout": response.stdout, "stderr": response.stderr}
    require(all(row["rc"] == 0 and row["stdout"].strip() == f"0, {BUS}, {GPU}" and not row["stderr"]
                for row in evidence.values()), "private NVML identity differs: " + json.dumps(evidence, sort_keys=True))
    require(payload["gpu_target"]["index"] == 0 and payload["gpu_target"]["visible"] == "0"
            and payload["gpu_target"]["uuid"] == GPU and payload["gpu_target"]["bus_id"] == BUS
            and payload["runs"][0]["env"]["CUDA_VISIBLE_DEVICES"] == "0",
            "shadow payload does not bind the projected GPU")
    return {"interpreter": PY, "site_pth": hooks, "candidate_sources": verified,
            "host_precheck_index": 1, "shadow_ordinal": 0, "private_nvml_raw": evidence}
'''


def main():
    old_roles, old_plan, stage, live, policy, pinned_launch, head = previous.read_original()
    result = {
        "dispatch_sha256": "642d77a77722eafc73a7335e71811ddffc2c8a10242e194c64f3290611e8df31",
        "host": "10.4.42.241",
        "mapping": {"host_index": 1, "shadow_ordinal": 0, "logical_device": "cuda:0", "bdf": BUS, "uuid": GPU},
        "timeouts_seconds": {"foreground_ssh": 115, "live_ssh": 3540, "live_readback_ssh": 45},
        "live_authority": "PENDING_EXACT_SIGNOFF",
        "variants": {},
    }
    for mode, name, request_name in (("foreground", FOREGROUND, FOREGROUND_WIRE), ("live", LIVE, LIVE_WIRE)):
        files, _, deploy = previous.static_variant(old_roles, old_plan, name)
        rebind_routes(files, deploy, name)
        inventory = {path: {"bytes": len(data), "sha256": sha(data)} for path, data in sorted(files.items())}
        source = source_for(live, name)
        remote_source = (source + "\nif __name__ == '__main__':\n    main()\n").encode()
        pack = {**pinned_launch, "live_cpu_scope_241.py": remote_source}
        base = json.loads(encode(policy).replace(ORIGINAL.encode(), name.encode()))
        base["candidate_files"] = {path: sha(data) for path, data in pack.items()}
        base["prepare_scope"]["prepare_seconds"] = 55 if mode == "foreground" else 810
        for table in (base["prepare_scope"]["role_sha256"], base["launch_roles"]):
            for role in table:
                table[role] = sha(pack[role.split("/")[-1]]) if role.split("/")[-1] in pinned_launch else inventory[role]["sha256"]
        base["original_roles"] = {path: inventory[path] for path in base["original_roles"]}
        base["launch_bundle"] = {path: inventory[path]["sha256"] for path in base["launch_bundle"]
                                 if path != "control/deploy_inputs.json"}
        policy_bundle = {"policy": base, "static_inventory": inventory, "deployment": deploy}
        packed = gzip.compress(b"".join(files[path] for path in inventory), mtime=0).hex()
        encoded_programs = {path: gzip.compress(blob, mtime=0).hex() for path, blob in pack.items()}
        request = previous.wrapped(head, source, policy_bundle, mode == "foreground",
                                   (packed, deploy, stage.replace(ORIGINAL, name), encoded_programs))
        requests = {request_name: request}
        if mode == "live":
            wire = previous.wrapped(head, source, policy_bundle, False)
            prefix, child_with_main = wire.split(previous.LIVE_MARK, 1)
            host, child = previous.derive_readback(child_with_main.rsplit(previous.END, 1)[0].decode())
            code = host + "\nPROBE_CHILD = " + repr(child) + "\nif __name__ == '__main__':\n    on_host_probe(bind_policy(BASE_POLICY))\n"
            requests[READ_WIRE] = prefix + previous.LIVE_MARK + code.encode() + previous.END
        for filename, raw in requests.items():
            with (HERE / filename).open("xb") as stream:
                stream.write(raw)
        result["variants"][mode] = {
            "root": PREFIX + name, "role_inventory": inventory,
            "prepare_scope_sha256": sha(encode(base["prepare_scope"])),
            "exact_remote_code_sha256": sha(remote_source),
            "requests": {filename: {"sha256": sha(raw), "bytes": len(raw)} for filename, raw in requests.items()},
        }
    with (HERE / MANIFEST).open("xb") as stream:
        stream.write(encode(result))
    print(json.dumps({mode: row["requests"] for mode, row in result["variants"].items()}, sort_keys=True))


if __name__ == "__main__":
    main()
