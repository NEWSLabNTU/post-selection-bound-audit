"""Freeze an M_X-only publication from the independently observed watcher."""
import argparse
import ast
import json

from build_shadow_ordinal_r5 import HERE, require, sha, swap


IDENTITY = "CL417_241_READ_ONLY_FORMAL_WATCHER_IDENTITY.sh"
REQUEST = "CL417_241_FORMAL_MX_RELEASE_ONCE.sh"
MARK = b"<<'CL417_FORMAL_WATCHER_PY'\n"
END = b"CL417_FORMAL_WATCHER_PY\n"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("identity_log", type=int)
    args = parser.parse_args()
    logs = HERE.parents[3] / "cl131_post_seed2_tools/phase_b/ssh_log"
    folder = logs / f"{args.identity_log:04d}_10.4.42.241"
    raw = (folder / "stdout.txt").read_bytes()
    receipt = json.loads((folder / "meta.json").read_bytes())
    source = (HERE / IDENTITY).read_bytes()
    require(receipt["rc"] == 0 and receipt["host"] == "10.4.42.241"
            and receipt["stdout_sha256"] == sha(raw) and receipt["request_sha256"] == sha(source),
            "unbound watcher identity readback")
    host, data = raw.decode().splitlines()
    actual = json.loads(data)
    require(host.startswith("1, 00000000:04:00.0, GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581, ")
            and actual["event"] == "CL417_FORMAL_WATCHER_WAITING_MX" and
            actual["mx_release_present"] is actual["my_release_present"] is False,
            "watcher is outside the reviewed release state")
    require(sha(actual["mx_release_line"].encode()) == actual["mx_release_sha256"], "release bytes differ")
    expected = {k: actual[k] for k in ("boot_id", "watcher", "state_sha256", "watch_log_sha256",
                                       "mx_release_sha256", "mx_release_line")}
    prefix, rest = source.split(MARK, 1)
    program = rest.rsplit(END, 1)[0].decode()
    program = swap(program, 'print(json.dumps(evidence, sort_keys=True), flush=True)', f"""
expected = {expected!r}
assert all(evidence[key] == want for key, want in expected.items()), "signed watcher identity or state changed"
assert sha(release) == expected["mx_release_sha256"]
assert birth(pid) == first and not os.path.lexists(root / "release/my")

import ctypes
import tempfile

directory = root / "release"
target = directory / "mx"
fd, staged = tempfile.mkstemp(prefix=".mx-release-v3-", dir=directory)
with os.fdopen(fd, "wb") as stream:
    stream.write(release)
    stream.flush()
    os.fsync(stream.fileno())
rename = ctypes.CDLL(None, use_errno=True).renameat2
rename.argtypes = (ctypes.c_int, ctypes.c_char_p, ctypes.c_int, ctypes.c_char_p, ctypes.c_uint)
if rename(-100, os.fsencode(staged), -100, os.fsencode(target), 1):
    raise OSError(ctypes.get_errno(), "exclusive publication refused; preserve staged evidence")
dfd = os.open(directory, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
try:
    os.fsync(dfd)
finally:
    os.close(dfd)
assert read(target) == release
print(json.dumps({{"event": "CL417_FORMAL_MX_RELEASE_WRITTEN", "watcher": first,
                  "boot_id": boot, "bytes_sha256": sha(release), "release_line": release.decode(),
                  "my_release_present": os.path.lexists(directory / "my")}},
                 sort_keys=True), flush=True)
""".strip())
    compile(ast.parse(program), REQUEST, "exec")
    wire = prefix + MARK + program.encode() + END
    path = HERE / REQUEST
    with path.open("xb") as stream:
        stream.write(wire)
    print(json.dumps({"state": "FROZEN_PENDING_EXACT_APPROVAL", "file": str(path), "sha256": sha(wire),
                      "identity_log": args.identity_log, "identity_stdout_sha256": sha(raw),
                      "mx_release_sha256": actual["mx_release_sha256"]}, sort_keys=True))


if __name__ == "__main__":
    main()
