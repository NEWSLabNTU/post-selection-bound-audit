"""Recover compact CL826 originals from logged evidence exports."""

import argparse
import base64
import gzip
import hashlib
import json
from pathlib import Path, PurePosixPath
import re


RUN = Path(__file__).resolve().parent


def verify(raw, expected):
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError("exported bytes do not match receipt")


def save_one(site, target, meta, lines):
    name = PurePosixPath(meta["name"])
    if name.is_absolute() or any(part in {".", ".."} for part in name.parts):
        raise ValueError("unexpected export name")
    compressed = base64.b64decode("".join(lines), validate=True)
    verify(compressed, meta["compressed_sha256"])
    raw = gzip.decompress(compressed)
    verify(raw, meta["sha256"])
    if len(raw) != meta["bytes"]:
        raise ValueError("exported length differs")
    path = target.joinpath(*name.parts)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as stream:
        stream.write(raw)
    print(f"CL826_LOCAL_ORIGINAL {site}/{name} bytes={len(raw)} sha256={meta['sha256']}")


def collect(site, receipt_path, target):
    current, data = None, []
    count = 0
    action_files = []
    with receipt_path.open(encoding="utf-8") as stream:
        for line in stream:
            if line.startswith("CL826_PRODUCT "):
                if current is not None:
                    raise ValueError("missing end of prior file")
                current = json.loads(line.split(" ", 1)[1])
                if current["site"] != site:
                    raise ValueError("wrong export host")
            elif line.startswith("CL826_BYTES "):
                if current is None:
                    raise ValueError("unbound export bytes")
                data.append(line.split(" ", 1)[1].strip())
            elif line.startswith("CL826_END "):
                if current is None or line.split(" ", 1)[1].strip() != current["name"]:
                    raise ValueError("wrong export end")
                save_one(site, target, current, data)
                current, data = None, []
                count += 1
            elif line.startswith("CL826_ACTION_ORIGINAL "):
                action_files.append(json.loads(line.split(" ", 1)[1]))
            elif line.startswith("[ssh_log] "):
                match = re.fullmatch(rf"\[ssh_log\] #(\d+) host=10[.]4[.]42[.]{site} rc=0", line.strip())
                if match is None:
                    raise ValueError("invalid SSH export receipt")
                number = int(match[1])
    wanted = 18 if site == "241" else 8
    if current is not None or count != wanted or len(action_files) != (2 if site == "241" else 0):
        raise ValueError("export coverage differs")
    return dict(files=count, receipt=number, actions=action_files)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--receipt-241", type=Path, required=True)
    cli.add_argument("--receipt-243", type=Path, required=True)
    args = cli.parse_args()
    out = RUN / "terminal_products"
    out.mkdir()
    result = {site: collect(site, path, out / site)
              for site, path in (("241", args.receipt_241), ("243", args.receipt_243))}
    manifest = json.loads((out / "241/score/OUTPUTS.json").read_bytes())
    for name, value in manifest.items():
        path = out / "241/score" / name
        if not path.is_file():
            candidates = [row for row in result["241"]["actions"] if row["path"].endswith("/" + name)]
            if len(candidates) != 1 or candidates[0]["sha256"] != value["sha256"] or candidates[0]["bytes"] != value["bytes"]:
                raise ValueError("original action receipt differs")
        else:
            verify(path.read_bytes(), value["sha256"])
            if path.stat().st_size != value["bytes"]:
                raise ValueError("output file size differs")
    with (out / "originals_receipt.json").open("x", encoding="utf-8", newline="\n") as stream:
        json.dump(result, stream, sort_keys=True, indent=2)
        stream.write("\n")
    print("CL826_ORIGINALS_PASS", json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
