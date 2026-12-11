"""Approved staging only: transfer ten named non-data files in one SSH session."""
import ast, datetime, hashlib, io, json, pathlib, re, shlex, subprocess, tarfile

here = pathlib.Path(__file__).resolve().parent
approval = here.parents[4] / "cl997_heldout7b_approval_package" / "APPROVAL_RECORD_7B_SIGNED.md"
manifest = here / "PRODUCTION_PC_AUDIT_MANIFEST_UNSIGNED.txt"
entry = here / "join_entry.PC_AUDIT_UNSIGNED.py"
approved = "14ecc30ad46600b984a77e89b26554b3bd3d8b1878e371c6709e08e9adb04e8a"
manifest_sha = "1864e7286f2e214a3f7b008b9d4da2638159113b0e9d6f6e9fa598fd07c411d2"

def sha(b):
    return hashlib.sha256(b).hexdigest()

files = {"APPROVAL_RECORD_7B_SIGNED.md": approval.read_bytes(), "CODE_SHA256.txt": manifest.read_bytes()}
if sha(files["APPROVAL_RECORD_7B_SIGNED.md"]) != approved or sha(files["CODE_SHA256.txt"]) != manifest_sha:
    raise SystemExit("Local approved bytes differ")
sources = {
    "join_entry.py": entry,
    "run_join_preserving_audit_pipe_UNSIGNED.py": here / "run_join_preserving_audit_pipe_UNSIGNED.py",
    "pc_audit_relay_candidate.py": here / "pc_audit_relay_candidate.py",
    "ho7b_join_reader.py": here.parents[1] / "code" / "ho7b_join_reader.py",
}
for name in ("join_labels.py", "join_registered.py", "join_stats.py", "join_supp.py"):
    sources[name] = here.parent / "code" / name
for row in files["CODE_SHA256.txt"].decode().splitlines():
    expected, name = row.split()
    data = sources[name].read_bytes()
    if sha(data) != expected:
        raise SystemExit("Local staged code differs: " + name)
    files["code/" + name] = data
assert len(files) == 10

archive = io.BytesIO()
with tarfile.open(fileobj=archive, mode="w") as dest:
    for name, data in files.items():
        item = tarfile.TarInfo(name)
        item.size, item.mode = len(data), 0o600
        dest.addfile(item, io.BytesIO(data))

root = "/home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209"
checks = [f'''set -eu
umask 077
mkdir -m 700 {root}
cd {root}
tar -xf -
printf '%s\\n' '{manifest_sha}  CODE_SHA256.txt' '{approved}  APPROVAL_RECORD_7B_SIGNED.md' | sha256sum -c -
(cd code && sha256sum -c ../CODE_SHA256.txt)
test ! -e private_once
test ! -e REAL_BINDING_PC_AUDIT.json
test ! -e LABEL_JOIN_RELEASE_7B.md
printf '%s\\n' STAGED_10_OK_NO_LAUNCH
date -Is
''']
roots = {
    "CODE_R3": "/home/thsxw/cl999_ho7b_decision/code_r3",
    "BOUND": "/home/thsxw/cl999_glue_rehearsal/join_build/bound",
    "INPUTS": "/home/thsxw/cl999_ho7b_decision/code_g1/inputs",
}
for node in ast.parse(entry.read_text(encoding="utf-8")).body:
    if not isinstance(node, ast.Assign) or len(node.targets) != 1 or not isinstance(node.targets[0], ast.Name):
        continue
    group = node.targets[0].id
    if group not in roots:
        continue
    rows = []
    for rel, digest in ast.literal_eval(node.value).items():
        if not re.fullmatch(r"[0-9a-f]{64}", digest) or not re.fullmatch(r"[A-Za-z0-9_./-]+", rel) or ".." in pathlib.PurePosixPath(rel).parts or pathlib.PurePosixPath(rel).suffix not in {".py", ".json", ".md", ".txt"}:
            raise SystemExit("Unexpected dependency name, no SSH")
        rows.append(shlex.quote(digest + "  " + rel))
    checks.append("(cd " + roots[group] + " && printf '%s\\n' " + " ".join(rows) +
                  " | sha256sum -c -)\nprintf '%s\\n' " + group + "_OK_" + str(len(rows)))
checks.append("date -Is")
now = lambda: datetime.datetime.now().astimezone().isoformat(timespec="seconds")
start = now()
p = subprocess.run(["ssh", "-T", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
                    "-o", "ConnectTimeout=15", "-o", "ServerAliveInterval=15",
                    "-o", "ServerAliveCountMax=4", "thsxw@10.4.42.241", "\n".join(checks)],
                    input=archive.getvalue(), capture_output=True, timeout=90)
receipt = {"start": start, "end": now(), "exit": p.returncode,
           "stdout": p.stdout.decode("utf-8", errors="replace"), "stderr": p.stderr.decode("utf-8", errors="replace")}
with (here / "STAGING_ONLY_241_READBACK_20261209.json").open("x", encoding="utf-8") as f:
    json.dump(receipt, f, indent=2)
print(json.dumps(receipt, indent=2))
raise SystemExit(p.returncode)
