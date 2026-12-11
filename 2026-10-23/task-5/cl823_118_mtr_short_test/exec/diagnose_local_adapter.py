import json

from remote_io import HERE, RECORDS, sha, transport


adapter = transport()
actual = HERE / "preflight_118.py"
resolved_by_cl820_helper = adapter.HERE / actual.name
print(json.dumps({"requested_probe": str(actual), "requested_sha256": sha(actual),
                  "old_helper_resolved": str(resolved_by_cl820_helper),
                  "old_helper_sha256": sha(resolved_by_cl820_helper),
                  "ssh_record_exists": (RECORDS / "preflight_118_ssh.txt").exists()}))
