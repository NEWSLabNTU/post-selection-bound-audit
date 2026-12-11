"""Rebind the proven handoff and watcher-release consumer to the R6 deployment."""
import ast
import json

from build_shadow_ordinal_r5 import BUS, GPU, HERE, sha, swap
from build_shadow_observation_r6 import LIVE, LIVE_WIRE, MANIFEST


TEMPLATE = "site_handoff_consumer_r6_template.py"
RENDERER = "freeze_reviewed_handoff_request_r6.py"
TEST = "verify_handoff_synthetic_r6.py"


def make():
    manifest = json.loads((HERE / MANIFEST).read_bytes())
    inventory = manifest["variants"]["live"]["role_inventory"]
    consumer = (HERE / "site_handoff_consumer_r3_template.py").read_text(encoding="utf-8")
    consumer = swap(consumer, "cl417-ab-rehearsal-20261125-exit-r3", LIVE)
    for role, old in (
        ("control/identity_broker.py", "4e1edbb50d6890cd31ba6db403dddf6b592590da412b94a152121ae7e563aae1"),
        ("control/host_evidence.py", "1dd935cd3d9e3f6b39d5e5957551bf25f59c4bfe6849be1e7da28bf2ab4ff6da"),
    ):
        consumer = swap(consumer, old, inventory[role]["sha256"])
    consumer = swap(consumer, '         "scope identity differs")',
                    '         "scope identity differs")\n'
                    '    site = lock["site"]\n'
                    '    need((site["gpu_index"], site["shadow_gpu_ordinal"], site["gpu_bdf"], site["gpu_uuid"]) ==\n'
                    f'         (1, 0, "{BUS}", "{GPU}"), "bound physical GPU differs")\n'
                    '    mounts = site["observation_mount_namespaces"]\n'
                    '    need(set(mounts) == {"host", "projected"} and len(set(mounts.values())) == 2\n'
                    '         and all(re.fullmatch(r"mnt:\\[[0-9]+\\]", ns) for ns in mounts.values()),\n'
                    '         "bound observer namespaces differ")')
    freezer = (HERE / "freeze_reviewed_handoff_request_r3_v2.py").read_text(encoding="utf-8")
    freezer = swap(freezer, "from build_nss_r3_requests_v3 import LIVE_MARK, END, LIVE_NAME, sha",
                   "from build_nss_r4_requests_v1 import LIVE_MARK, END, sha\n"
                   "from build_shadow_observation_r6 import LIVE_WIRE as LIVE_NAME")
    freezer = swap(freezer, 'TEMPLATE_NAME = "site_handoff_consumer_r3_template.py"', f'TEMPLATE_NAME = "{TEMPLATE}"')
    test = (HERE / "verify_handoff_synthetic_r3.py").read_text(encoding="utf-8")
    test = swap(test, "site_handoff_consumer_r3_template.py", TEMPLATE)
    test = swap(test, '                       "attempt_id": root.name, "canonical_shadow_root": str(root),',
                '                       "attempt_id": root.name, "canonical_shadow_root": str(root),\n'
                '                       "site": {"gpu_index": 1, "shadow_gpu_ordinal": 0,\n'
                f'                                "gpu_bdf": "{BUS}", "gpu_uuid": "{GPU}",\n'
                '                                "observation_mount_namespaces": {"host": "mnt:[80]", "projected": "mnt:[81]"}},')
    for name, output in ((TEMPLATE, consumer), (RENDERER, freezer), (TEST, test)):
        body = output.encode()
        compile(ast.parse(body), name, "exec")
        with (HERE / name).open("xb") as stream:
            stream.write(body)
        print(name, sha(body), len(body))


if __name__ == "__main__":
    make()
