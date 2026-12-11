"""Build tool/bench_241.sh from tool/bench_src/bench_241.sh.in (embeds the two scripts as base64 and the two manifests as gzip+base64).
Deterministic: gzip mtime=0. Checks the inputs' SHA-256 before embedding."""
import base64
import gzip
import hashlib
import pathlib
import textwrap

HERE = pathlib.Path(__file__).resolve().parent
S = HERE / "bench_src"
PINS = {
    "orig_cl123/bench_139.py": "24f257fc6285844921185d117d89a9f39a29b45c49a4887cd47525c1bf98b201",
    "orig_cl123/speed_139.py": "740fb1e7c435fd5ca4d75ecf5a8b8cbfbed462b58e7547b3ff04cb6b80f9f6d6",
    "seed2_s4_manifest.jsonl": "5728b4bcf89553da706a7f347364e90daa7b579e0b4911299d5ec61d00296d96",
    "seed1_s1_139_manifest.jsonl": "1c2aa9ebd9991d8bdc5cea4df556bf4e0914eaa8ae53f98d73d31c986018aae0",
}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def b64(b):
    return "\n".join(textwrap.wrap(base64.b64encode(b).decode(), 76))


def main():
    for rel, want in PINS.items():
        got = sha((S / rel).read_bytes())
        assert got == want, (rel, got, want)
    bench = (S / "bench_241.py").read_bytes()
    speed = (S / "speed_241.py").read_bytes()
    t = (S / "bench_241.sh.in").read_text(encoding="utf-8")
    rep = {
        "@@BENCH_PY_B64@@": b64(bench),
        "@@SPEED_PY_B64@@": b64(speed),
        "@@SEED2_GZ_B64@@": b64(gzip.compress((S / "seed2_s4_manifest.jsonl").read_bytes(), 9, mtime=0)),
        "@@SEED1_GZ_B64@@": b64(gzip.compress((S / "seed1_s1_139_manifest.jsonl").read_bytes(), 9, mtime=0)),
        "@@BENCH_PY_SHA@@": sha(bench),
        "@@SPEED_PY_SHA@@": sha(speed),
    }
    for k, v in rep.items():
        assert t.count(k) == 1, k
        t = t.replace(k, v)
    out = HERE / "bench_241.sh"
    out.write_bytes(t.encode("utf-8"))
    print(out.name, sha(t.encode("utf-8")), len(t))


if __name__ == "__main__":
    main()
