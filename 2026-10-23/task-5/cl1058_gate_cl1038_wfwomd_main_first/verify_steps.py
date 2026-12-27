"""CL1058 coordinator check: what each generated step script of CL1038 carries.

Usage: python -B -X utf8 verify_steps.py P6_P7_DIR
For each step script: file digest; the tar packed inside (member names and digests); whether the
packed card_step.py equals code/cl1038/card_step.py; whether the packed STEP.json equals the STEP_*.json
beside the script; whether the digest in the tmux command equals the packed STEP.json; whether the
SUMS block names the same digests; lines that rename, remove, kill or signal; the STEP.json content.
Reads local files only.
"""
import hashlib
import io
import json
import re
import sys
import tarfile
from pathlib import Path

PAIRS = [("release_cl1038/s07_EXAMPLE/step_1_pause_241.sh", "STEP_1_PAUSE.json"),
         ("release_cl1038/s07_EXAMPLE/step_2_start_241.sh", "STEP_2_START.json"),
         ("release_cl1038/s07_EXAMPLE/step_3_resume_241.sh", "STEP_3_RESUME.json"),
         ("release_cl1038/hold_after5/step_hold_241.sh", "STEP_HOLD.json"),
         ("release_cl1038/hold_after5/step_let_go_241.sh", "STEP_LET_GO.json")]


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main(root):
    root = Path(root)
    prog = (root / "code/cl1038/card_step.py").read_bytes()
    print("CARD_STEP", sha(prog))
    bad = 0
    for rel, cfgname in PAIRS:
        path = root / rel
        raw = path.read_bytes()
        text = raw.decode("utf-8")
        print("")
        print("SCRIPT", rel, sha(raw), "bytes", len(raw), "CR", raw.count(b"\r"))
        hexes = re.findall(r"bytes\.fromhex\('([0-9a-f]+)'\)", text)
        print("  hex_blocks", len(hexes))
        members = {}
        for h in hexes:
            with tarfile.open(fileobj=io.BytesIO(bytes.fromhex(h))) as tar:
                for m in tar.getmembers():
                    members[m.name] = tar.extractfile(m).read()
        for n in sorted(members):
            print("  MEMBER %s %s" % (sha(members[n]), n))
        sums = dict((b, a) for a, b in re.findall(r"^([0-9a-f]{64})  (\S+)$", text, re.M))
        same_sums = all(sums.get(n) == sha(members[n]) for n in members) and set(sums) == set(members)
        beside = (path.parent / cfgname).read_bytes()
        cmd = re.search(r"card_step\.py \S+/STEP\.json ([0-9a-f]{64})", text)
        checks = [("packed card_step equals code/cl1038/card_step.py", members.get("card_step.py") == prog),
                  ("packed STEP.json equals " + cfgname, members.get("STEP.json") == beside),
                  ("tmux command digest equals packed STEP.json", bool(cmd) and cmd.group(1) == sha(members.get("STEP.json", b""))),
                  ("SUMS block names every member with its digest", same_sums)]
        for name, good in checks:
            bad += not good
            print("  CHECK %-52s %s" % (name, "PASS" if good else "FAIL"))
        for i, line in enumerate(text.split("\n"), 1):
            if len(line) < 400 and re.search(r"\b(rm|mv|kill|pkill|truncate|rmdir|unlink|chmod|chown)\b|>\s*/", line):
                print("  FLAGGED_LINE %d: %s" % (i, line))
        for i, line in enumerate(text.split("\n"), 1):
            if len(line) < 400:
                print("  L%d: %s" % (i, line))
            else:
                print("  L%d: <%d chars> %s ..." % (i, len(line), line[:60]))
        print("  STEP_JSON", json.dumps(json.loads(members["STEP.json"]), sort_keys=True))
    print("")
    print("RESULT %s failed_checks %d" % ("PASS" if not bad else "FAIL", bad))


if __name__ == "__main__":
    main(sys.argv[1])
