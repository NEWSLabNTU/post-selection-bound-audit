"""Record the CL237 baseline from exact paths and the original SSH receipts."""
import hashlib
import json
from pathlib import Path
import stat
import subprocess


HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
CL237 = T5 / "cl237_checkpoint_backup"
LOG = T5 / "cl131_post_seed2_tools/phase_b/ssh_log"
MIRROR = CL237 / "verify/checkpoint_backup_2026-11-17"
ROOT_243 = "/mnt/disk1/thsxw/unitraj_av2_v1/backup/nuplan_formal_ckpt_2026-11-17"
SUMS_SHA = "9321b734a1670f9a879ae1ced8cd4cfaeefa8367e45d4b148f53a0b4050b886f"
COMMIT = "f2b679ed3f02756910564e49206bff9c7afa3c44"
CHECKPOINTS = {
    "20261006": ("epoch=100-b067089d59cd14d7d.ckpt", 18228455, 66734, 288),
    "20261007": ("epoch=100-b32f9d9371c094e85.ckpt", 18228455, 66934, 291),
    "20261008": ("epoch=100-b64f61b32ff894cdf.ckpt", 18228519, 66934, 292),
}


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def sha(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def receipt(number):
    folder = LOG / f"{number:04d}_10.4.42.243"
    meta = json.loads((folder / "meta.json").read_bytes())
    out = folder / "stdout.txt"
    require(meta["n"] == number and meta["rc"] == 0 and meta["host"] == "10.4.42.243", f"receipt {number} status")
    require(sha(out) == meta["stdout_sha256"] and sha(folder / "stderr.txt") == meta["stderr_sha256"],
            f"receipt {number} bytes")
    return out.read_text(encoding="utf-8"), {"path": str(out), "sha256": meta["stdout_sha256"], "sample": meta["end"]}


def main():
    sums = CL237 / "staging/SHA256SUMS.txt"
    require(sha(sums) == sha(MIRROR / "SHA256SUMS.txt") == SUMS_SHA, "checksum manifest differs")
    expected = {name: digest for digest, name in (line.split("  ", 1) for line in sums.read_text().splitlines())}
    sizes = {"README.md": 1091}
    for seed, (checkpoint, ckpt_bytes, lineage_bytes, _) in CHECKPOINTS.items():
        sizes[f"s{seed}/{checkpoint}"] = ckpt_bytes
        sizes[f"s{seed}/RUN_LINEAGE.jsonl"] = lineage_bytes
    require(expected.keys() == sizes.keys(), "CL237 final-file set differs")
    require(subprocess.check_output(["git", "--no-optional-locks", "-C", str(CL237 / "verify"),
                                     "rev-parse", "HEAD"], text=True).strip() == COMMIT, "mirror commit differs")
    ro, ro_receipt = receipt(293)
    require("RO_OK" in ro and "writable entries remaining: 0" in ro and ro.splitlines()[-1] == "7",
            "243 permissions or final-file count differs")
    finals, chains = [], []
    for rel, digest in expected.items():
        copies = []
        for place in (CL237 / "staging", MIRROR):
            path = place / rel
            info = path.stat()
            require(info.st_size == sizes[rel] and sha(path) == digest, f"local copy mismatch: {rel}")
            copies.append({"path": str(path), "mode": oct(stat.S_IMODE(info.st_mode))})
        finals.append({"path_243": f"{ROOT_243}/{rel}", "copies_live_hashed": copies,
                       "bytes": sizes[rel], "sha256": digest})
    for seed, (checkpoint, _, _, number) in CHECKPOINTS.items():
        chain_path = CL237 / f"staging/s{seed}/RUN_LINEAGE.jsonl"
        lines = [json.loads(line) for line in chain_path.read_bytes().splitlines()]
        rows = [row for row in lines if row["kind"] == "checkpoint_complete"]
        require(len(lines) == 101 and [row["epoch"] for row in rows] == list(range(1, 101)), f"lineage {seed} coverage")
        require(Path(rows[-1]["checkpoint_path"]).name == checkpoint and
                rows[-1]["checkpoint_sha256"] == expected[f"s{seed}/{checkpoint}"], f"lineage {seed} final")
        out, proof = receipt(number)
        require(out.splitlines()[1:] == ["nfiles=100", "100", "sha_check_rc=0", "SIZES_OK"],
                f"lineage {seed} 243 receipt")
        files = [{"name": Path(row["checkpoint_path"]).name, "epoch": row["epoch"],
                  "sha256": row["checkpoint_sha256"], "bytes": row["publication"]["logical_bytes"]} for row in rows]
        require(len({row["name"] for row in files}) == 100, f"lineage {seed} names not unique")
        chains.append({"seed": seed, "path_243": f"{ROOT_243}/s{seed}/checkpoints_all", "files": files,
                       "historical_sha_and_sizes_receipt": proof})
    print(json.dumps({"status": "CL237 baseline verified", "sums_sha256": SUMS_SHA, "mirror_commit": COMMIT,
                      "historical_243_final_and_read_only_receipt": ro_receipt,
                      "finals": finals, "chains": chains}, indent=2))


if __name__ == "__main__":
    main()
