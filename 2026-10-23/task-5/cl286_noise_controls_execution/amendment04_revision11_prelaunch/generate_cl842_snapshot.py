"""Complete the S1 static copy and run the pinned generator's snapshot prefix once."""
import difflib
import hashlib
import json
import sys
from pathlib import Path

prelaunch = Path(__file__).resolve().parent
base = prelaunch.parent
previous = base / "amendment04_revision09_cl540_prelaunch"
previous_root = base / "amendment04_revision09_candidate_r1"
candidate = base / "amendment04_revision11_candidate"
source = previous / "assemble_release09_draft.py"
generator = prelaunch / "assemble_release11_snapshot_copy.py"
old_snapshot = previous / "SOURCE_REVIEW_CANDIDATE_REV09_R1.json"
snapshot = prelaunch / "SOURCE_REVIEW_CANDIDATE_REV11.json"
release_list = candidate / "CANDIDATE_SHA256SUMS_RELEASE.txt"
old_list = candidate / "CANDIDATE_SHA256SUMS_F3.txt"
record = prelaunch / "SNAPSHOT_GENERATION_RECORD.json"
diff = prelaunch / "SNAPSHOT_GENERATOR_FULL.diff"

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def write_new(path, data):
    with path.open("xb") as stream:
        stream.write(data)

def files_under(root):
    return {p.relative_to(root).as_posix(): sha(p) for p in root.rglob("*") if p.is_file()}

build = previous / "records/RELEASE09_DRAFT_BUILD.json"
assert sha(build) == "69dabf117d2299e90a89eb3ea8f08b52f651151fe835a1c4fe4048fcd82ae16f"
build_record = json.loads(build.read_bytes())
assert sha(source) == build_record["script_sha256"] == "ce4e6beb239d3392fb8eac1349023361941de92064e47fb4913f37c7cf65cfe1"
assert sha(old_snapshot) == build_record["snapshot_sha256"] == "8d704638b13f2a8b2e6fad85ba0535a06c55c06481ef794f8b126663f9ebd8cc"
assert sha(old_list) == "a9a80da3e2694ecd623d12e7eed050a5e5130e1f529041914580a2b6c1ef304e"
expected_authority = {
    "CHECK_CL286_TRUTH_STAGE_TRANSPORT.md": "417f8395574206a7ecedd95df8f8791cd4656106d39c2def44999aca8424bc4a",
    "PROMPT_CL286_AMENDMENT_04_DISPATCH.md": "25471634da884fe4c70f0f49064ea132630effa19a4a430a842a41abb9b8d798",
}
src_authority = previous_root / "amendment04_authority"
dst_authority = candidate / "amendment04_authority"
assert files_under(src_authority) == expected_authority
before = files_under(candidate / "amendment04")
listed = {}
for line in old_list.read_text(encoding="utf-8").splitlines():
    digest, name = line.split("  ", 1)
    assert name not in listed
    listed[name] = digest
assert before == listed
for output in (generator, diff, release_list, snapshot, record, dst_authority):
    assert not output.exists(), str(output)

original = source.read_bytes()
prefix, separator, suffix = original.partition(b"old_doc=B/")
assert separator and original.count(separator) == 1
rebindings = {
    b"N=B/'amendment04_revision09_candidate_r1'": b"N=B/'amendment04_revision11_candidate'",
    b"amendment04_revision08_checks/SOURCE_REVIEW_CANDIDATE_REV08.json": b"amendment04_revision09_cl540_prelaunch/SOURCE_REVIEW_CANDIDATE_REV09_R1.json",
    b"snapshot=C/'SOURCE_REVIEW_CANDIDATE_REV09_R1.json'": b"snapshot=C/'SOURCE_REVIEW_CANDIDATE_REV11.json'",
    b"status='revision09 r1 candidate;": b"status='revision11 candidate;",
}
rebound = prefix
for old, new in rebindings.items():
    assert rebound.count(old) == 1
    rebound = rebound.replace(old, new)
rules = lambda data: data.split(b"deployed={}", 1)[1].split(b"snapshot=C/", 1)[0]
assert rules(prefix) == rules(rebound)
compiled = compile(rebound, str(generator), "exec")
updated = rebound + separator + suffix
changes = difflib.diff_bytes(difflib.unified_diff, original.splitlines(True),
                             updated.splitlines(True), source.name.encode(), generator.name.encode())
write_new(diff, b"".join(changes))
write_new(generator, updated)
dst_authority.mkdir()
for name in expected_authority:
    write_new(dst_authority / name, (src_authority / name).read_bytes())
assert files_under(dst_authority) == expected_authority
after = files_under(candidate / "amendment04")
assert before == after
all_files = {"amendment04/" + name: digest for name, digest in after.items()}
all_files.update({"amendment04_authority/" + name: digest for name, digest in files_under(dst_authority).items()})
write_new(release_list, "".join(f"{all_files[name]}  {name}\n" for name in sorted(all_files)).encode())
assert generator.read_bytes().partition(separator)[0] == rebound
exec(compiled, {"__file__": str(generator), "__name__": "__main__"})
new_map = json.loads(snapshot.read_bytes())["deployed_sources"]
old_map = json.loads(old_snapshot.read_bytes())["deployed_sources"]
assert set(old_map) == set(new_map) and len(new_map) == 16
assert all(all_files[name] == digest for name, digest in new_map.items())
assert [key for key in old_map if old_map[key] != new_map[key]] == ["amendment04/cl286_truth.py"]
assert files_under(candidate / "amendment04") == before
assert sha(old_list) == "a9a80da3e2694ecd623d12e7eed050a5e5130e1f529041914580a2b6c1ef304e"
receipt = {
    "command": [sys.executable, "-B", str(Path(__file__).resolve())],
    "generator_execution": "Execute exact prefix of saved copy through snapshot write. Historical procedure-writing suffix retained byte-for-byte, never executed.",
    "status_rebinding": "Version identifier only; status qualifier retained.",
    "rebindings": {old.decode(): new.decode() for old, new in rebindings.items()},
    "hashes": {str(path): sha(path) for path in (Path(__file__), build, source, old_snapshot, old_list, generator, diff, release_list, snapshot)},
    "authority_source_and_copy": expected_authority, "amendment04_pre_and_post": before,
    "all_files": all_files, "release_member_count": len(new_map), "release_members": new_map,
    "changed_release_members": {"amendment04/cl286_truth.py": [old_map["amendment04/cl286_truth.py"], new_map["amendment04/cl286_truth.py"]]},
}
write_new(record, (json.dumps(receipt, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode())
print(snapshot, sha(snapshot))
print(release_list, sha(release_list))
print(record, sha(record))
