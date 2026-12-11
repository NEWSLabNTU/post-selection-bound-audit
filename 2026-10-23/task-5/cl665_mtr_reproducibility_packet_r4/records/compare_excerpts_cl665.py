#!/usr/bin/env python3
"""CL665 executor check (pre-send review): compare section 8 of the packet with the source files. Read-only on sources.

usage: compare_excerpts_cl665.py <packet.md> <T5 root> <out.txt> [selftest]

What is compared
  F blocks  every "- L<n> | text" line against line n of the file named in the block's "source" line.
            Both sides: trailing whitespace removed. Packet side: marks [C35]..[C46] removed (the assembler's marks,
            dispatch claims C16/C17). No other mark is removed. Also the block header: first 16 hex of the file's
            sha256 and file_lines.
  M1, M3    every "- models/mtr/<file> L<n> | text" line against line n of that file, both sides stripped at both ends
            (the builder prints scan hits without indentation). The hit list is also rebuilt from the files with the
            pattern printed in the packet and the two (file, line) sets are compared; totals are recomputed.
  M2        every "- <file> L<n> | in kernel K" line: line n contains atomicAdd and K is the nearest __global__ void
            above it; the list and the per-file counts are rebuilt and compared.
  M4        NOT compared (git state of two clones; the Beyond Accuracy clone is outside the executor's reading list).
selftest  runs the same comparison on in-memory copies of the packet with one single change each and prints what was
          reported; nothing is written beside <out.txt>.
Every row prints observed and expected. Exit 1 on any difference. Refuses to overwrite <out.txt>.
"""
import hashlib, os, re, sys

UT = "cl649_three_model_tech_survey/repos/UniTraj/unitraj/"
MARK = re.compile(r"\[C(?:3[5-9]|4[0-6])\]")
EXPECTED_MARKED_LINES = 12  # dispatch claims C16 and C17
EXT = (".py", ".cu", ".cpp", ".h")
FN = re.compile(r"__global__\s+void\s+(\w+)")
CLS = re.compile(r"^class\s+\w+\((?:torch\.autograd\.)?Function\)")


def read_lines(p):  # the same split as the builder and commit_gate.py
    return open(p, "rb").read().decode("utf-8", "replace").replace("\r\n", "\n").split("\n")


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def compare(pk, t5, log):
    """pk: packet lines. Returns (n_diff, list of diff locations)."""
    diffs = []
    cache = {}

    def src(rel):
        if rel not in cache:
            cache[rel] = read_lines(os.path.join(t5, *rel.split("/")))
        return cache[rel]

    def row(ok, where, observed, expected):
        if not ok:
            diffs.append(where)
        log(f"{'OK  ' if ok else 'DIFF'} {where}: observed {observed!r} expected {expected!r}")

    start = [i for i, l in enumerate(pk) if l.startswith("## 8 ")]
    end = [i for i, l in enumerate(pk) if l == "```claims"]
    row(len(start) == 1 and len(end) == 1, "section 8 bounds", (len(start), len(end)), (1, 1))
    if diffs:
        return diffs
    block = cur = None
    per_block = {}
    marked = 0
    unparsed = []
    pattern = None
    m1_listed, m2_listed, m3_listed = [], [], []
    totals = {}
    m4_lines = 0
    for i in range(start[0] + 1, end[0]):
        l = pk[i]
        if not l.strip():
            continue
        mb = re.match(r"\*\*([FM]\d+) ", l)
        if mb:
            block, cur = mb.group(1), None
            per_block[block] = [0, 0]
            continue
        ms = re.match(r"source `T5/(.+?)` sha256 ([0-9a-f]{16}) file_lines=(\d+)$", l)
        if ms and block and block[0] == "F":
            cur = ms.group(1)
            p = os.path.join(t5, *cur.split("/"))
            L = src(cur)
            total = len(L) - (1 if L and L[-1] == "" else 0)
            row(sha(p)[:16] == ms.group(2), f"{block} header sha16", ms.group(2), sha(p)[:16])
            row(total == int(ms.group(3)), f"{block} header file_lines", int(ms.group(3)), total)
            continue
        m1 = re.match(r"- L(\d+) \| (.*)$", l)
        if m1 and cur and block[0] == "F":
            n, text = int(m1.group(1)), m1.group(2)
            if MARK.search(text):
                marked += 1
                text = MARK.sub("", text)
            L = src(cur)
            exp = L[n - 1].rstrip() if 1 <= n <= len(L) else None
            per_block[block][0] += 1
            if text.rstrip() == exp:
                per_block[block][1] += 1
            else:
                row(False, f"{block} L{n}", text.rstrip(), exp)
            continue
        m2 = re.match(r"- (models/mtr/\S+) L(\d+) \| (.*)$", l)
        if m2 and block in ("M1", "M2", "M3"):
            rel, n, text = m2.group(1), int(m2.group(2)), m2.group(3)
            L = src(UT + rel)
            s = L[n - 1] if 1 <= n <= len(L) else ""
            per_block[block][0] += 1
            if block == "M2":
                kern = "(none)"
                for x in L[:n]:
                    mk = FN.search(x)
                    if mk:
                        kern = mk.group(1)
                ok = "atomicAdd" in s and text == f"in kernel {kern}"
                m2_listed.append((rel, n))
                exp = f"in kernel {kern}" if "atomicAdd" in s else "(source line has no atomicAdd)"
            else:
                ok = text.strip() == s.strip()
                (m1_listed if block == "M1" else m3_listed).append((rel, n))
                exp = s.strip()
            if ok:
                per_block[block][1] += 1
            else:
                row(False, f"{block} {rel} L{n}", text, exp)
            continue
        if block == "M1" and l.startswith("pattern: `") and l.endswith("`"):
            pattern = l[len("pattern: `"):-1]
            continue
        mt = re.match(r"- (M1 total|M3 total|M2 count): (.*)$", l)
        if mt and block in ("M1", "M2", "M3"):
            totals.setdefault(mt.group(1), []).append(mt.group(2))
            continue
        if block == "M4" and l.startswith("- "):
            m4_lines += 1
            continue
        unparsed.append((i + 1, l[:80]))
    for b in sorted(per_block, key=lambda x: (x[0], int(x[1:]))):
        n, same = per_block[b]
        if b != "M4":
            row(n == same, f"{b} lines same as source", same, n)
    row(not unparsed, "unparsed lines in section 8", unparsed, [])
    row(marked == EXPECTED_MARKED_LINES, "excerpt lines carrying a mark C35..C46", marked, EXPECTED_MARKED_LINES)

    # rebuild the scans
    root = os.path.join(t5, *(UT + "models/mtr").split("/"))
    files = []
    for d, _, fs in sorted(os.walk(root)):
        for f in sorted(fs):
            if f.endswith(EXT):
                files.append(os.path.join(d, f))
    rel_ut = lambda p: os.path.relpath(p, os.path.join(t5, *UT.split("/"))).replace(os.sep, "/")
    row(pattern is not None, "M1 pattern line found", pattern is not None, True)
    if pattern is not None:
        KW = re.compile(pattern)
        mine = []
        for p in files:
            for i, line in enumerate(read_lines(p), 1):
                if KW.search(line) and not line.strip().startswith(("#", "//")):
                    mine.append((rel_ut(p), i))
        row(sorted(set(m1_listed)) == sorted(set(mine)), "M1 hit set (file, line): listed minus rebuilt / rebuilt minus listed",
            (sorted(set(m1_listed) - set(mine)), sorted(set(mine) - set(m1_listed))), ([], []))
        row(totals.get("M1 total") == [f"files_scanned={len(files)} hit_lines={len(mine)}"], "M1 total line",
            totals.get("M1 total"), [f"files_scanned={len(files)} hit_lines={len(mine)}"])
    mine2, per_file = [], {}
    for p in [x for x in files if x.endswith(".cu")]:
        per_file[rel_ut(p)] = 0
        for i, line in enumerate(read_lines(p), 1):
            if "atomicAdd" in line and not line.strip().startswith("//"):
                per_file[rel_ut(p)] += 1
                mine2.append((rel_ut(p), i))
    row(sorted(m2_listed) == sorted(mine2), "M2 atomicAdd line set: listed minus rebuilt / rebuilt minus listed",
        (sorted(set(m2_listed) - set(mine2)), sorted(set(mine2) - set(m2_listed))), ([], []))
    exp_counts = [f"{k} atomicAdd_lines={per_file[k]}" for k in sorted(per_file)]
    row(totals.get("M2 count") == exp_counts, "M2 count lines", totals.get("M2 count"), exp_counts)
    mine3, n_det, n_drop, drop_files = [], 0, 0, set()
    for p in files:
        for i, line in enumerate(read_lines(p), 1):
            if CLS.search(line):
                mine3.append((rel_ut(p), i))
            if re.search(r"deterministic", line, re.I):
                n_det += 1
                mine3.append((rel_ut(p), i))
            if re.search(r"dropout", line, re.I):
                n_drop += 1
                drop_files.add(rel_ut(p))
    row(sorted(m3_listed) == sorted(mine3), "M3 listed lines: listed minus rebuilt / rebuilt minus listed",
        (sorted(set(m3_listed) - set(mine3)), sorted(set(mine3) - set(m3_listed))), ([], []))
    exp3 = [f"files_scanned={len(files)} lines_with_deterministic={n_det} lines_with_dropout={n_drop} in_files={len(drop_files)}"]
    row(totals.get("M3 total") == exp3, "M3 total line", totals.get("M3 total"), exp3)
    log(f"NOT COMPARED: M4 lines={m4_lines} (git HEADs, blob ids, yaml diff)")
    log(f"SCOPE: F excerpt lines compared={sum(v[0] for k, v in per_block.items() if k[0] == 'F')} in {sum(1 for k in per_block if k[0] == 'F')} blocks; "
        f"M1 lines={per_block.get('M1', [0])[0]} M2 lines={per_block.get('M2', [0])[0]} M3 lines={per_block.get('M3', [0])[0]}; source files opened={len(cache)}")
    return diffs


def main():
    packet, t5, out = sys.argv[1:4]
    selftest = len(sys.argv) > 4 and sys.argv[4] == "selftest"
    buf = []
    log = buf.append
    pk = read_lines(packet)
    log(f"packet {os.path.basename(packet)} sha256 {sha(packet)}")
    bad = 0
    if not selftest:
        diffs = compare(pk, t5, log)
        log(f"RESULT differences={len(diffs)} at {diffs}")
        bad = len(diffs)
    else:
        def one(name, find, change, expect_where):
            nonlocal bad
            idx = [i for i, l in enumerate(pk) if find(l)]
            assert idx, name
            mut = list(pk)
            mut[idx[0]] = change(mut[idx[0]])
            quiet = []
            diffs = compare(mut, t5, quiet.append)
            ok = diffs == expect_where
            bad += not ok
            log(f"{'OK  ' if ok else 'DIFF'} selftest {name}: changed packet line {idx[0] + 1}; observed differences {diffs} expected {expect_where}")
            for q in quiet:
                if q.startswith("DIFF"):
                    log("     reported: " + q[:200])

        f01 = lambda l: l.startswith("- L8 | 1. ")
        one("one character changed in excerpt F01 L8", f01, lambda l: l[:-2] + ("X" if l[-2] != "X" else "Y") + l[-1], ["F01 L8", "F01 lines same as source"])
        one("a mark outside C35..C46 put into excerpt F01 L8", f01, lambda l: l.replace("| ", "| [C12]", 1), ["F01 L8", "F01 lines same as source"])
        m1 = lambda l: l.startswith("- models/mtr/MTR.py L179 | ")
        one("one character changed in scan line M1 MTR.py L179", m1, lambda l: l[:-1] + "X", ["M1 models/mtr/MTR.py L179", "M1 lines same as source"])
        one("line number changed in scan line M1 MTR.py L179", m1, lambda l: l.replace("L179", "L178", 1),
            ["M1 models/mtr/MTR.py L178", "M1 lines same as source", "M1 hit set (file, line): listed minus rebuilt / rebuilt minus listed"])
        log(f"SELFTEST cases_not_as_expected={bad}")
    with open(out, "x", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(buf) + "\n")
    sys.stdout.buffer.write(("\n".join(buf) + "\n").encode("utf-8"))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
