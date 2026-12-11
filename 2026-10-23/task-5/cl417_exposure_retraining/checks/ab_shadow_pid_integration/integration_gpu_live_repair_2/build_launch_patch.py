"""Create the two versioned launch files without changing original roles."""
from difflib import unified_diff
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
CHECKS = HERE.parent.parent
INNER = CHECKS / "ab_shared_gpu_bindings/shadow/start_shared.py"
BRIDGE = HERE.parent / "integration_site_r3/start_shadow_r3.py"
INNER_OLD = "ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310"
BRIDGE_OLD = "7156a53f660213495e6df93c22108cdc637ba7be7ca326266ab8cd2c8d34b034"
HELPER_SHA = "bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a"
LOADER = '''
COMMON_SHA = 'bfdb75c8f517bf6d371ec7c48d1753787e2b5af1c2b544d3c9bcb95ca39b594a'


def load_shared_common():
    """Load only the exact sibling bytes under isolated Python."""
    helper = Path(__file__).resolve().with_name("shared_common.py")
    if helper.resolve(strict=True) != helper or not helper.is_file():
        raise ValueError("canonical shared helper required")
    with helper.open("rb") as handle:
        raw = handle.read(16 * 1024 + 1)
    if hashlib.sha256(raw).hexdigest() != COMMON_SHA:
        raise ValueError("shared helper bytes differ")
    namespace = {"__file__": str(helper), "__name__": "_cl417_bound_shared_common"}
    exec(compile(raw, str(helper), "exec"), namespace)
    return namespace
'''.lstrip()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def load(path, expected):
    data = path.read_bytes()
    if sha(data) != expected:
        raise ValueError(f"bound source differs: {path}")
    return data


def replace_once(raw, old, new):
    if raw.count(old) != 1:
        raise ValueError(f"source anchor count differs: {old[:80]!r}")
    return raw.replace(old, new, 1)


def launch_bytes():
    inner = load(INNER, INNER_OLD)
    bridge = load(BRIDGE, BRIDGE_OLD)
    inner_new = replace_once(inner, b"import datetime as dt\n", b"import datetime as dt\nimport hashlib\nimport json\n")
    inner_new = replace_once(inner_new, b"from shared_common import approved_lock, confined, digest, exact_bytes, write_new\n",
                             LOADER.encode())
    inner_new = replace_once(inner_new, b"def main():\n",
                             b'def main():\n    common = load_shared_common()\n'
                             b'    approved_lock, confined, digest, exact_bytes, write_new = (\n'
                             b'        common[key] for key in ("approved_lock", "confined", "digest", "exact_bytes", "write_new")\n'
                             b'    )\n')
    bridge_new = replace_once(bridge, INNER_OLD.encode(), sha(inner_new).encode())
    return inner, bridge, inner_new, bridge_new


def main():
    inner, bridge, inner_new, bridge_new = launch_bytes()
    for name, old, new in (("start_shared.py", inner, inner_new), ("start_shadow_r3.py", bridge, bridge_new)):
        path = HERE / name
        with path.open("xb") as stream:
            stream.write(new)
        delta = "".join(unified_diff(old.decode().splitlines(keepends=True), new.decode().splitlines(keepends=True),
                                     fromfile=name + ".static-original", tofile=name + ".live-r4"))
        (HERE / (name + ".diff")).write_bytes(delta.encode())
        print(f"{name} original={sha(old)} candidate={sha(new)}")


if __name__ == "__main__":
    main()
