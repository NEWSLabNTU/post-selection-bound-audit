"""Package the metadata-only cache fix; preserve all prior result ZIPs."""
import ast
import hashlib
import json
from pathlib import Path
import zipfile

workspace = Path(__file__).resolve().parents[1]
package = workspace / "outputs" / "confirmation_audit_v1"
audit_path = Path("C:/Users/12254/Downloads/confirmation_audit_v1_1.json")
output_zip = workspace / "outputs" / "confirmation_audit_v1_2.zip"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


for path in package.rglob("*.py"):
    ast.parse(path.read_text(encoding="utf-8"), filename=str(path), feature_version=(3, 9))

# Pin the two unchanged digests recorded in the v1.1 PACKAGE_SHA256.json.
assert sha(package / "confirmation_protocol.json") == "91084d2b150fc71ee26dcfa0aba53ff33e6c18bece36155b9ff1051b2e0aa0c4"
assert sha(package / "CONFIRMATION_DESIGN.md") == "35177d0fe59102ea314c1436d9e7f2522b64627c66290d47a58eed7d5de888de"

report = json.loads(audit_path.read_text(encoding="utf-8-sig"))
comparisons = {
    asset["id"]: asset["pilot_identity_comparisons"]
    for asset in report["model_assets"]
}
for rows in comparisons.values():
    assert rows
    for row in rows:
        assert row["checkpoint_equal"] and row["explicit_z_stats_equal"]
        assert row.get("vae_equal", True)
        assert all(source["matches"] for source in row["source_file_comparisons"])

save(package / "CURRENT_AUDIT_REVIEW.json", {
    "source_audit_filename": audit_path.name,
    "source_audit_sha256": sha(audit_path),
    "source_tool_version": report["summary"]["tool_version"],
    "source_summary": report["summary"],
    "all_pilot_asset_and_source_comparisons_equal": True,
    "cache_issues": [{"path": cache["path"], "status": cache["status"],
                      "sha256": cache.get("sha256"), "error": cache.get("error")}
                     for cache in report["current_caches"] if cache["status"] != "read"],
    "interpretation": {
        "source_inventory_has_no_new_recordings": True,
        "cache_errors_prove_corruption": False,
        "fix_has_been_tested_on_real_user_map_caches_here": False,
        "scientific_protocol_changed": False,
        "new_user_confirmation": "All three frozen models and the VAE were trained only on nuplan-mini.",
        "exact_historical_sample_manifests_recovered": False,
        "next_work": "Read the two missing cache metadata sets and acquire non-mini database logs."
    }
})

save(package / "VALIDATION.json", {
    "status": "passed",
    "behavioral_tests": 20,
    "python39_ast_compatibility": "passed",
    "tool_version": "1.2",
    "scientific_protocol_and_design_byte_identical_to_v1_1": True,
    "real_user_checkpoint_header_evidence": "Uploaded v1.1 audit; not independently executed on this host",
    "real_user_new_validation_caches_decoded_here": False,
    "scope": "Synthetic SQLite, NumPy and map-bearing pickle tests; actual new cache decoding needs local user run",
    "changes": [
        "Replace exactly NuPlanMap and GPKGMapsDB objects with inert local placeholders",
        "Preserve token and trajectory metadata and input file hashes",
        "Record discarded map types; reject every other unsupported native global",
        "Record direct human confirmation that all models and VAE used mini-only training",
        "Pin the v2 checkpoint hash confirmed in uploaded v1.1 audit"
    ]
})

files = sorted(path for path in package.rglob("*") if path.is_file()
               and "__pycache__" not in path.parts and path.suffix != ".pyc"
               and path.name != "PACKAGE_SHA256.json")
save(package / "PACKAGE_SHA256.json", {
    path.relative_to(package).as_posix(): sha(path) for path in files
})
files.append(package / "PACKAGE_SHA256.json")
with zipfile.ZipFile(output_zip, "w", compression=zipfile.ZIP_DEFLATED) as archive:
    for path in sorted(files):
        archive.write(path, path.relative_to(package.parent).as_posix())
with zipfile.ZipFile(output_zip) as archive:
    assert archive.testzip() is None
    records = json.loads(archive.read("confirmation_audit_v1/PACKAGE_SHA256.json"))
    for name, digest in records.items():
        assert hashlib.sha256(archive.read("confirmation_audit_v1/" + name)).hexdigest() == digest
print(json.dumps({"zip": str(output_zip), "KiB": round(output_zip.stat().st_size / 1024, 1),
                  "sha256": sha(output_zip), "python39_ast": "passed",
                  "unchanged_design_and_protocol": True}, ensure_ascii=False, indent=2))
