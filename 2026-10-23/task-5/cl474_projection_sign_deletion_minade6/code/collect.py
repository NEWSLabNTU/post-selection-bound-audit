"""Fetch a fixed list of aggregate outputs, check hashes, and append the exact access entries once."""
import hashlib
import io
from pathlib import Path
import shlex
import tarfile

from remote_job import ROOT, WORK, remote

OUTPUTS = ["REPORT_CL474.md", "RESULTS_CL474.json", "DEV_TRUTH_ACCESS_CL474.md", "preflight.json"]
for stage in ("counts", "degenerate", "dry", "real"):
    OUTPUTS.extend(stage + suffix for suffix in (".rc", ".time", ".log"))
OUTPUTS.extend(["stages.log"])
SOURCE = ["code/" + name for name in ("check_stored_anchor.py", "cl474_core.py", "cl474_run.py", "preflight.py",
                                      "config.json", "degenerate.py", "report.py", "run_stages.sh",
                                      "remote_job.py", "collect.py")]


def append_access(entries):
    target = ROOT.parent / "cl149_seed2_usability_gate" / "DEV_TRUTH_ACCESS_LOG.md"
    with target.open("a+b") as f:
        f.seek(0)
        current = f.read()
        if entries in current:
            return
        if "## CL474　删除动作与六模式最小误差（开发集真值访问）".encode() in current:
            raise RuntimeError("Existing CL474 entry differs")
        f.write(entries)
    if entries not in target.read_bytes():
        raise RuntimeError("Access-log append could not be verified")


def main():
    files = OUTPUTS + SOURCE + ["anchor_check.log", "REPORT_CL474_PRE_SUPP01.md"]
    old_report = ROOT / "REPORT_CL474_PRE_SUPP01.md"
    if not old_report.exists():
        old_report.write_bytes((ROOT / "REPORT_CL474.md").read_bytes())
    names = shlex.join(files)
    parent = str(Path(WORK).parent).replace("\\", "/")
    # Both hosts retain the initial stopped-run report.
    remote(f"cd {parent} && cp -n REPORT_CL474.md REPORT_CL474_PRE_SUPP01.md && "
           + " && ".join(f"cp {shlex.quote(WORK + '/' + n)} {shlex.quote(n)}" for n in OUTPUTS + SOURCE
                         if n != "code/check_stored_anchor.py")
           + f" && sha256sum {names} > SHA256SUMS_CL474.txt")
    packet = remote(f"cd {parent} && tar -cf - SHA256SUMS_CL474.txt " + shlex.join(OUTPUTS), capture=True).stdout
    with tarfile.open(fileobj=io.BytesIO(packet)) as tar:
        manifest = tar.extractfile("SHA256SUMS_CL474.txt").read()
        want = {name: digest for digest, name in (line.split("  ", 1) for line in manifest.decode().splitlines())}
        assert set(want) == set(files)
        for name in files:
            value = tar.extractfile(name).read() if name in OUTPUTS else (ROOT / name).read_bytes()
            if hashlib.sha256(value).hexdigest() != want[name]:
                raise RuntimeError("SHA mismatch: " + name)
            if name in OUTPUTS:
                (ROOT / name).write_bytes(value)
    (ROOT / "SHA256SUMS_CL474.txt").write_bytes(manifest)
    append_access((ROOT / "DEV_TRUTH_ACCESS_CL474.md").read_bytes())
    print("Verified", len(want), "files; exact access-log block verified.")


if __name__ == "__main__":
    main()
