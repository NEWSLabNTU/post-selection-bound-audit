"""Exercise the production Windows receipt appender on a disposable synthetic journal."""
import test_support
import hashlib
import json
from pathlib import Path
import tempfile

import cl286_controller as controller

task = Path(__file__).resolve().parents[2]
checks = []
def compare(name, actual, expected):
    checks.append(dict(case="windows journal", name=name, actual=actual, expected=expected, ok=actual == expected))
    assert actual == expected, name

def sha(data):
    return hashlib.sha256(data).hexdigest()

with tempfile.TemporaryDirectory(dir=task / "amendment04_work") as tmp:
    journal = Path(tmp) / "synthetic-journal.txt"
    previous = "## 第 8 条（合成测试）\n".encode()
    journal.write_bytes(previous)
    roles = ["A1","A2","A3"] + [role + str(i) for i in range(1,7) for role in ("B","C")]
    for number, role in enumerate(roles, 9):
        receipt = dict(role=role, freeze_sha256="f"*64, seed="synthetic", opens=1, closes=1)
        ack = controller.append_receipt(journal, receipt)
        current = journal.read_bytes()
        compare(role+" prefix preserved",current.startswith(previous),True)
        compare(role+" receipt SHA chain and number",[ack["before_sha256"],ack["after_sha256"],ack["number"]],[sha(previous),sha(current),number])
        compare(role+" parsed journal number",controller.last_number(current),number)
        previous = current
    try:
        controller.append_receipt(journal, receipt)
    except ValueError as exc:
        compare("duplicate rejected","duplicate access receipt" in str(exc),True)
    else:
        raise AssertionError("duplicate accepted")
    compare("duplicate left journal intact",sha(journal.read_bytes()),sha(previous))
print(json.dumps(dict(passed=True, checks=checks, exceptions=[]), ensure_ascii=True))
