"""Audit only the retained tool inventory and completed first S1 invocation."""
import hashlib
import json
from pathlib import Path
import re

here = Path(__file__).resolve().parent
inventory = json.loads((here / "records/turn_scope_through_3020.json").read_text(encoding="utf-8-sig"))
starts = [item for item in inventory["shell_items"] if " -Invocation 1 -ExpectedPriorReceipts 0 " in item["command"]]
remote_like = re.compile(r"(?im)(?:^|[;&|][ \t]*)[ \t]*(?:ssh\b|scp\b|sftp\b|"
                         r"Stop-Process\b|Start-Process\b|taskkill\b|kill\b|pkill\b|Remove-Item\b|rm\b)")
hits = [(item["id"], match.group(0)) for item in inventory["shell_items"]
        for match in remote_like.finditer(item["command"])]
raw = (here / "send_s1_once.ps1").read_bytes()
source = raw.decode("utf-8")
wrapper_calls = re.findall(r"(?m)^python -B \$wrapper .*--timeout 3000$", source)
ledger = json.loads((here / "records/invocation_0001/meta.json").read_text(encoding="utf-8-sig"))
observed = {
    "shell_launches_invocation_1": len(starts), "other_state_or_remote_hits": hits,
    "direct_fixed_wrapper_calls_in_invocation_source": len(wrapper_calls), "receipt": ledger["n"],
    "request_sha256": ledger["request_sha256"], "source_sha256": hashlib.sha256(raw).hexdigest(),
    "truncated_commands": sum(item["command_truncated"] for item in inventory["shell_items"]),
}
expected = {
    "shell_launches_invocation_1": 1, "other_state_or_remote_hits": [],
    "direct_fixed_wrapper_calls_in_invocation_source": 1, "receipt": 3020,
    "request_sha256": "b90a447ee9423950f56d1559e846156ca139d208bafcb87b54e38ebd71667393",
    "source_sha256": "639934a32eb88db06d9c56db50d269fe3a52e37b8a12624c050d67077c1e727f",
    "truncated_commands": 0,
}
print(json.dumps({"source": inventory["source"], "covered_shell_items": len(inventory["shell_items"]),
                  "observed": observed, "expected": expected,
                  "later_operations": "This audit, report checks and local waits are outside this fixed snapshot."}, indent=2))
print("RESULT: PASS" if observed == expected else "RESULT: REFUSE")
raise SystemExit(0 if observed == expected else 1)
