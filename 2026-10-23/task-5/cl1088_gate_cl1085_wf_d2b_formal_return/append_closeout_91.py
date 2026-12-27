# Append the closing entry for access-record entry 91 (CL1085, Wayformer nuPlan D2-B).
# Owner's approval: 2026-12-13 13:25:32, "同意追加第 91 条" (relayed by the server, verified tag).
# Append only. Refuses unless the record is exactly the bytes left by make_release_inputs.py.
import hashlib
import json
import sys

T5 = r"D:\Codex\2026-10-23\task-5"
LOG = T5 + r"\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md"
DRAFT = T5 + r"\wayformer_posttraining_ports\policy31\cl1085_d2b_formal\DRAFT_ACCESS_CLOSEOUT_91_CL1085.json"
EXP_LOG_SHA = "0bafe307a7472d2c5ac0d824af6076de7c4dfbe34089a5fd5a8ac4090cda4848"
EXP_LOG_LEN = 402427
EXP_DRAFT_SHA = "df1a693e17d128026935a9f3e347afa4e23a73b87f44dcc697c476eb0f4253ad"
HEADER = "## 第 91 条（续，CL1085，结束记录）"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    before = open(LOG, "rb").read()
    print("LOG before len %d expected %d sha %s expected %s" % (len(before), EXP_LOG_LEN, sha(before), EXP_LOG_SHA))
    if len(before) != EXP_LOG_LEN or sha(before) != EXP_LOG_SHA:
        print("REFUSE: record is not the expected bytes; nothing written")
        return 2
    if HEADER.encode("utf-8") in before:
        print("REFUSE: closing header already present; nothing written")
        return 2
    if b"\r" in before:
        print("REFUSE: record has CR bytes; nothing written")
        return 2
    draft_bytes = open(DRAFT, "rb").read()
    print("DRAFT sha %s expected %s" % (sha(draft_bytes), EXP_DRAFT_SHA))
    if sha(draft_bytes) != EXP_DRAFT_SHA:
        print("REFUSE: draft digest differs; nothing written")
        return 2
    obj = json.loads(draft_bytes.decode("utf-8"))
    if obj.get("number") != 91 or obj.get("open_count") != 1 or obj.get("draft_only") is not True:
        print("REFUSE: draft fields unexpected; nothing written")
        return 2
    del obj["draft_only"]
    obj["executor_draft_sha256"] = EXP_DRAFT_SHA
    obj["appended_by"] = "coordinator session, gate record GATE_CL1088_CL1085_WF_D2B_FORMAL_RETURN_r2.md 861b091d9b14bee443084f8e6086897b6270ad7cb9daa9716c13caf6a5fc5847"
    obj["owner_approval"] = "2026-12-13 13:25:32 owner agreed to append the closing entry for 91"
    line = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(", ", ": "))
    if "\n" in line:
        print("REFUSE: entry is not one line; nothing written")
        return 2
    add = ("\n" + HEADER + "\n" + line + "\n").encode("utf-8")
    with open(LOG, "ab") as f:
        f.write(add)
    after = open(LOG, "rb").read()
    ok_prefix = after[:len(before)] == before
    ok_tail = after[len(before):] == add
    print("APPENDED bytes %d" % len(add))
    print("LOG after len %d sha %s prefix_unchanged %s tail_equals_entry %s" % (len(after), sha(after), ok_prefix, ok_tail))
    print("ENTRY " + line)
    return 0 if (ok_prefix and ok_tail and len(after) == len(before) + len(add)) else 3


if __name__ == "__main__":
    sys.exit(main())
