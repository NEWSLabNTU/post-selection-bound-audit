"""K-only per-parent receipt -> manifest -> INPUT_SPEC stream (unchanged v1)."""
import hashlib
import json
from pathlib import Path


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read_pin(pin, cap=8 << 20):
    path = Path(pin["path"])
    require(path.is_absolute() and path.is_file() and not path.is_symlink()
            and path.stat().st_size <= cap,
            "catalog/receipt/manifest path/cap differs")
    raw = path.read_bytes()
    require(len(raw) <= cap
            and hashlib.sha256(raw).hexdigest() == pin["sha256"],
            "catalog/receipt/manifest SHA differs")
    return raw


def iter_parents(data, hashes, *, role, check, counter, max_records):
    from formal_data_boundary_v5 import validate_frozen_roles, validate_tools
    from formal_data_store_v5 import read_manifest, load_group, INPUT_SPEC
    from formal_data_load_v5 import _validated_rows, FUTURE_VALIDITY

    request, policy = (json.loads(data[key]) for key in ("request", "policy"))
    require(role in {"D0", "A"}, "K catalog role differs")
    auth = policy.get("input_only_K", {})
    require(auth.get("authorized") is True
            and auth.get("roles") == ["D0", "A"]
            and auth.get("request_sha256") == hashes["request"]
            and auth.get("control_sha256") == {
                key: hashes[key] for key in ("freeze", "parents", "contract")
            }, "K catalog not authorized")
    frozen = validate_frozen_roles(data, hashes)
    validate_tools(request, auth)
    artifact = request["data_artifacts"][role]["inputs"]
    expected = sorted(parent for parent, assigned in frozen.items()
                      if assigned == role)
    require(artifact["parent_logs"] == expected and expected,
            "K catalog must cover complete frozen role")
    catalog = json.loads(read_pin({
        key: artifact[key] for key in ("path", "sha256")
    }))
    require(catalog["schema"] == "skillformer_k_role_catalog_v1"
            and catalog["role"] == role
            and catalog["contract_id"] == "SF-OBS-BOUNDARY-20261026-v1"
            and [entry["parent_log"] for entry in catalog["parents"]] == expected,
            "K catalog parent coverage differs")
    seen_dirs = set()
    for item in catalog["parents"]:
        check()
        parent = item["parent_log"]
        receipt = json.loads(read_pin(item["accepted_receipt"]))
        require(receipt.get("schema") == "skillformer_parent_engineering_receipt_v2"
                and receipt.get("contract_id") == catalog["contract_id"]
                and receipt.get("role") == role
                and receipt.get("parent_log") == parent
                and receipt.get("status") == "ENGINEERING_ACCEPTED"
                and receipt.get("numeric_arrays_read_by_receipt") is False,
                "K accepted receipt identity differs")
        role_dir = Path(receipt["role_output_dir"])
        require(role_dir.is_absolute() and role_dir.is_dir()
                and not role_dir.is_symlink() and role_dir.name == role
                and str(role_dir.resolve()) not in seen_dirs,
                "per-parent role_dir differs")
        seen_dirs.add(str(role_dir.resolve()))
        manifest_pin = receipt["manifests"]["inputs"]
        require(Path(manifest_pin["path"]) == role_dir / "inputs_manifest.json",
                "receipt manifest path differs")
        manifest = read_manifest(read_pin(manifest_pin), "inputs", role, hashes,
                                 [parent], request["code_sha256"])
        require(manifest["future_validity"] == FUTURE_VALIDITY[role]
                and len(manifest["parents"]) == 1
                and manifest["record_count"] == receipt["records"],
                "per-parent manifest provenance/count differs")
        entry = manifest["parents"][0]
        count = entry["records"]
        require(type(count) is int and count >= 0
                and counter[0] + count <= max_records,
                "K total record cap exceeded before arrays")
        group = role_dir / entry["directory"]
        numeric = {}
        for row in receipt["numeric_artifacts"]:
            key = str(Path(row["path"]).resolve())
            require(key not in numeric, "receipt artifact duplicated")
            numeric[key] = row
        require(set(entry["files"]) == set(INPUT_SPEC), "K INPUT_SPEC differs")
        for name, expected_sha in entry["files"].items():
            path = group / (name + ".npy")
            evidence = numeric.get(str(path.resolve()), {})
            require(evidence.get("content_sha256_from_manifest") == expected_sha
                    and path.is_file() and not path.is_symlink()
                    and evidence.get("size_bytes") == path.stat().st_size,
                    "input array not bound to receipt")
        arrays, _ = load_group(group, entry["files"], "inputs", mmap=False)
        require(len(arrays["record_id"]) == count,
                "K manifest/group count differs")
        counter[0] += count
        rows = _validated_rows(arrays, parent)
        check()
        yield parent, rows
