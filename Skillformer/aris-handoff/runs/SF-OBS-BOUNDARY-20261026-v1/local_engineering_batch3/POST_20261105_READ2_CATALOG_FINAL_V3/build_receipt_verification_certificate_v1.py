"""Create compact, derived evidence for the receipts pinned by a read2 catalog."""
import argparse
import hashlib
import json
import sys
from pathlib import Path


CONTRACT = "SF-OBS-BOUNDARY-20261026-v1"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def canon(value):
    return (json.dumps(value, sort_keys=True, ensure_ascii=True,
                       separators=(",", ":")) + "\n").encode()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--catalog", required=True)
    parser.add_argument("--catalog-sha256", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    try:
        catalog_path = Path(args.catalog)
        output_path = Path(args.out)
        require(catalog_path.is_absolute() and catalog_path.is_file()
                and not catalog_path.is_symlink(), "catalog path differs")
        require(output_path.is_absolute() and not output_path.exists(),
                "output must be a new absolute path")
        catalog_raw = catalog_path.read_bytes()
        require(sha(catalog_raw) == args.catalog_sha256,
                "catalog SHA differs")
        catalog = json.loads(catalog_raw)
        rows = []
        for pin in catalog["receipts"]:
            path = Path(pin["path"])
            require(path.is_absolute() and path.is_file() and not path.is_symlink()
                    and path.suffix == ".json" and path.stat().st_size <= 4 << 20,
                    "receipt path/cap differs")
            raw = path.read_bytes()
            actual_sha = sha(raw)
            require(actual_sha == pin["sha256"], "receipt SHA differs")
            receipt = json.loads(raw)
            require(receipt.get("schema") == "skillformer_parent_engineering_receipt_v2"
                    and receipt.get("contract_id") == CONTRACT
                    and receipt.get("status") == "ENGINEERING_ACCEPTED"
                    and receipt.get("role") == pin["role"]
                    and receipt.get("parent_log") == pin["parent_log"]
                    and receipt.get("numeric_arrays_read_by_receipt") is False,
                    "receipt identity/status differs")
            rows.append({
                "role": pin["role"],
                "parent_log": pin["parent_log"],
                "path": str(path),
                "catalog_sha256": pin["sha256"],
                "observed_sha256": actual_sha,
                "bytes": len(raw),
                "schema": receipt["schema"],
                "status": receipt["status"],
                "contract_id": receipt["contract_id"],
                "numeric_arrays_read_by_receipt": False,
            })
        rows.sort(key=lambda row: (row["role"], row["parent_log"]))
        require(len(rows) == 352
                and len({(row["role"], row["parent_log"]) for row in rows}) == 352,
                "receipt cardinality differs")
        counts = {role: sum(row["role"] == role for row in rows)
                  for role in ("D0", "V0", "A")}
        require(counts == {"D0": 174, "V0": 133, "A": 45},
                "receipt role counts differ")
        result = {
            "schema": "skillformer_read2_receipt_verification_certificate_v1",
            "status": "LOCAL_DERIVED_EVIDENCE_NOT_EXECUTION_AUTHORIZATION",
            "catalog": {"path": str(catalog_path), "sha256": sha(catalog_raw)},
            "counts": counts,
            "receipt_count": len(rows),
            "receipt_total_bytes": sum(row["bytes"] for row in rows),
            "numeric_arrays_read": False,
            "server_connected": False,
            "rows": rows,
        }
        output_path.write_bytes(canon(result))
        print(json.dumps({"status": result["status"], "counts": counts,
                          "receipt_total_bytes": result["receipt_total_bytes"]},
                         sort_keys=True))
        return 0
    except (OSError, ValueError, KeyError, TypeError, json.JSONDecodeError) as exc:
        print(str(exc), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
