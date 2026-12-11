"""Validate an arm's metadata receipts without opening any protected data file."""
import re


HASH = re.compile(r"[0-9a-f]{64}\Z")


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def verify_arm(registered, lineage, cache, ledger, score, store, features, new_slice):
    """All arguments are independently issued metadata dicts containing unsealed digests."""
    identity = (registered["arm"], registered["native_run_id"], registered["checkpoint_sha256"])
    receipts = (lineage, ledger, score, store, new_slice)
    for receipt in receipts:
        require((receipt["arm"], receipt["native_run_id"], receipt["checkpoint_sha256"]) == identity,
                "receipt belongs to a different arm or trained instance")
    require(lineage["epoch"] == 100 and ledger["lineage_sha256"] == lineage["sha256"], "lineage/ledger binding")
    require(ledger["cache_header_sha256"] == cache["header_sha256"] and ledger["cache_index_sha256"] == cache["index_sha256"],
            "cache/ledger binding")
    require(score["ledger_header_sha256"] == store["ledger_header_sha256"] == ledger["header_sha256"],
            "score/store/ledger binding")
    require(score["f3_pass"] is True and score["t6_pass"] is True, "same arm missing F3 or T6 acceptance")
    require(new_slice["units"] == "mm" and new_slice["binding"] == features["binding"], "slice units or feature order")
    require(features["cache_header_sha256"] == cache["header_sha256"], "feature/cache binding")
    sources = {"actions_csv": score["actions_sha256"], "windows_csv": score["windows_sha256"], "store": store["sha256"],
               "cache_header": cache["header_sha256"], "ledger_header": ledger["header_sha256"]}
    require(all(HASH.fullmatch(value) for value in sources.values()) and new_slice["sources"] == sources,
            "slice source digest differs")
    require(ledger["windows"] == score["windows"] == store["windows"] == new_slice["windows"],
            "same-arm window coverage differs")
    return {"arm": identity[0], "status": "pass", "windows": new_slice["windows"], "checked_sources": len(sources)}
