"""Prepare a minimal launcher/manifest draft without writing to the original package."""
import difflib
import hashlib
import json
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent / "cl770_recovery_target_prep_01"
ENV = "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128"
PYTHON = ENV + "/bin/python3.10"
HISTORICAL_PYTHON = "181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8"
PREVIOUS_LAUNCHER = "17cf24b8512f53c5733b05ce4c8cdf6ceec087f9904d796de50637c9fa983306"
PREVIOUS_MANIFEST = "1ba8b93c0da00256d79c5a287e2a311758d62c7f8ee4bb9ff72ed74f1618ab31"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def verify(condition, observed, expected):
    print(f"observed={observed!r} expected={expected!r}", flush=True)
    if not condition:
        raise SystemExit(2)


def put(path, raw):
    with (HERE / path).open("xb") as stream:
        stream.write(raw)


def main():
    probe = json.loads(Path(sys.argv[1]).read_bytes())
    python_sha = HISTORICAL_PYTHON
    if probe["status"] == "pass":
        rows = probe["phases"]
        python_sha = rows[1]["python_sha256"]
        verify(len(rows) == 2 and rows[0]["python_sha256"] == python_sha and rows[1]["python"] == PYTHON,
               (rows[1]["python"], python_sha), "exact project interpreter and identical SHA in both views")
    verify(re.fullmatch("[0-9a-f]{64}", python_sha) is not None, python_sha, "SHA-256 for exact candidate")
    upstream = (ORIGINAL / "run_generated_target.sh").read_bytes()
    manifest = (ORIGINAL / "TARGET_PACKAGE.sha256").read_bytes()
    verify(sha(upstream) == PREVIOUS_LAUNCHER, sha(upstream), PREVIOUS_LAUNCHER)
    verify(sha(manifest) == PREVIOUS_MANIFEST, sha(manifest), PREVIOUS_MANIFEST)
    old = upstream.decode("utf-8")
    prefix = '[[ $env_root =~ ^/(usr|opt|home)/[A-Za-z0-9_.-]+(/[A-Za-z0-9_.-]+)*$ ]]'
    canonical = '[[ $python == "$env_root/"* && $(realpath -e -- "$python") == "$python" && -x $python ]]'
    verify(old.count(prefix) == old.count(canonical) == 1, (old.count(prefix), old.count(canonical)),
           "one existing environment guard and one canonical interpreter guard")
    new = old.replace(prefix, f'project_env={ENV}\n' + prefix.replace('[[ ', '[[ $env_root == "$project_env" || ', 1))
    insertion = ('\nif [[ $env_root == "$project_env" ]]; then\n'
                 '    [[ $python == "$project_env/bin/python3.10" ]]\n'
                 '    read -r project_python_sha _ < <(sha256sum -- "$python")\n'
                 f'    [[ $project_python_sha == {python_sha} ]]\nfi')
    new = new.replace(canonical, canonical + insertion)
    verify(new.replace(canonical + insertion, canonical).replace(
        f'project_env={ENV}\n' + prefix.replace('[[ ', '[[ $env_root == "$project_env" || ', 1), prefix) == old,
        "outside the two environment-admission edits", "all launcher bytes unchanged")
    updated = new.encode("utf-8")
    entries = manifest.decode("ascii").splitlines()
    verify(len(entries) == 72, len(entries), 72)
    updated_entries = []
    for entry in entries:
        wanted, member = entry.split("  ")
        actual = sha((ORIGINAL / member).read_bytes())
        verify(actual == wanted, f"{actual} {member}", wanted)
        updated_entries.append(f"{sha(updated) if member == 'run_generated_target.sh' else wanted}  {member}")
    changed = [a.split("  ", 1)[1] for a, b in zip(entries, updated_entries) if a != b]
    verify(changed == ["run_generated_target.sh"], changed, ["run_generated_target.sh"])
    diff = "".join(difflib.unified_diff(old.splitlines(keepends=True), new.splitlines(keepends=True),
                                       fromfile="accepted/run_generated_target.sh", tofile="draft/run_generated_target.sh"))
    updated_manifest = ("\n".join(updated_entries) + "\n").encode("ascii")
    put("run_generated_target.sh", updated)
    put("TARGET_PACKAGE_ENV_FIX_01.sha256", updated_manifest)
    put("launcher_environment_01.diff", diff.encode("utf-8"))
    print(json.dumps({"launcher_sha256": sha(updated), "manifest_sha256": sha(updated_manifest),
                      "diff_sha256": sha(diff.encode("utf-8")), "members": 72, "unchanged": 71,
                      "python_sha256": python_sha, "source": "live" if probe["status"] == "pass" else "historical_draft",
                      "status": "draft_for_review"}))


if __name__ == "__main__":
    main()
