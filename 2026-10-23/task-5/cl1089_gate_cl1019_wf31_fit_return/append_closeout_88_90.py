# Append the closing entries for access-record entries 88-90 (CL1019, Wayformer nuPlan fit).
# Owner's approval: 2026-12-13 13:39:19, "同意追加 88–90" (relayed by the server, verified tag).
# Append only. Refuses unless the record is exactly the bytes left by append_closeout_91.py.
# Layout follows the existing precedent "## 第 85–87 条（续，CL1015，结束记录）": one header, one JSON line per entry.
import hashlib
import json
import sys

T5 = r"D:\Codex\2026-10-23\task-5"
LOG = T5 + r"\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md"
DRAFT = T5 + r"\wayformer_posttraining_ports\policy31\cl1019_fit\DRAFT_ACCESS_CLOSEOUT_88_90_CL1019.json"
EXP_LOG_SHA = "7c312766d5185cddc78f933b2ed985cd31dfc6cea9bc1fb91847544d36fb8c4f"
EXP_LOG_LEN = 404435
EXP_DRAFT_SHA = "e283b9a8adc99cb39881a743cb657b7f111ae365c8a4421033d9d136af49ba5e"
HEADER = "## 第 88–90 条（续，CL1019，结束记录）"
GATE = "GATE_CL1089_CL1019_WF31_FIT_RETURN.md da924411e752ec6fc84077cc0d48d5a7968c9cf1a880570c141368c3702b0575"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main():
    before = open(LOG, "rb").read()
    print("LOG before len %d expected %d sha %s expected %s" % (len(before), EXP_LOG_LEN, sha(before), EXP_LOG_SHA))
    if len(before) != EXP_LOG_LEN or sha(before) != EXP_LOG_SHA:
        print("REFUSE: record is not the expected bytes; nothing written")
        return 2
    if HEADER.encode("utf-8") in before or b"\r" in before:
        print("REFUSE: closing header already present or CR bytes; nothing written")
        return 2
    draft_bytes = open(DRAFT, "rb").read()
    print("DRAFT sha %s expected %s" % (sha(draft_bytes), EXP_DRAFT_SHA))
    if sha(draft_bytes) != EXP_DRAFT_SHA:
        print("REFUSE: draft digest differs; nothing written")
        return 2
    items = json.loads(draft_bytes.decode("utf-8"))
    if [x.get("number") for x in items] != [88, 89, 90]:
        print("REFUSE: draft numbers unexpected; nothing written")
        return 2
    lines = []
    for obj in items:
        r = obj["reservation"]
        seg = before[r["byte_offset"]:r["byte_offset"] + r["byte_count"]]
        ok = sha(seg) == r["record_sha256"]
        print("RESERVATION %d offset %d count %d sha %s expected %s %s" % (
            obj["number"], r["byte_offset"], r["byte_count"], sha(seg), r["record_sha256"], "MATCH" if ok else "MISMATCH"))
        if not ok or obj.get("open_count") != 1 or obj.get("draft_only") is not True or obj.get("returncode") != 0:
            print("REFUSE: entry %r does not match the record or has unexpected fields; nothing written" % obj.get("number"))
            return 2
        del obj["draft_only"]
        obj["executor_draft_sha256"] = EXP_DRAFT_SHA
        obj["appended_by"] = "coordinator session, gate record " + GATE
        obj["owner_approval"] = "2026-12-13 13:39:19 owner agreed to append the closing entries for 88-90"
        line = json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(", ", ": "))
        if "\n" in line:
            print("REFUSE: entry is not one line; nothing written")
            return 2
        lines.append(line)
    add = ("\n" + HEADER + "\n" + "\n".join(lines) + "\n").encode("utf-8")
    with open(LOG, "ab") as f:
        f.write(add)
    after = open(LOG, "rb").read()
    ok_prefix = after[:len(before)] == before
    ok_tail = after[len(before):] == add
    print("APPENDED bytes %d" % len(add))
    print("LOG after len %d sha %s prefix_unchanged %s tail_equals_entry %s" % (len(after), sha(after), ok_prefix, ok_tail))
    for line in lines:
        print("ENTRY " + line)
    return 0 if (ok_prefix and ok_tail and len(after) == len(before) + len(add)) else 3


if __name__ == "__main__":
    sys.exit(main())
