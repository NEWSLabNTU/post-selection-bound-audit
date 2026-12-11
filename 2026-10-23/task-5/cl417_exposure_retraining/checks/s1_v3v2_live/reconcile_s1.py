"""Read signed S1 comparison logs and independently bind the coverage cursor."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONFIG_DIFF = ROOT / "cl417_exposure_retraining/checks/20261123_cl612/records/packages_02/CONFIG_DIFF_LISTS_CL612_r2.json"
CONFIG_DIFF_SHA = "d7532c18f540d9919bd85fd5b146eaf49cb9002690925ccf5c054e3c800f4e1b"
SAMPLE = ROOT / "cl131_post_seed2_tools/phase_b/ssh_log/3019_10.4.42.241/stdout.txt"
SAMPLE_SHA = "7ab4f0d7174ca554c09ec98b906d31b8d72265503a7746ed5cc1c71d7750f6e2"
COMPARATOR_SHA = "b90a447ee9423950f56d1559e846156ca139d208bafcb87b54e38ebd71667393"
JUDGE_SHA = "f7f0c372f88d63c74b432bfdaec25d38f17852ad1bdbc0c5e481318a7d747196"
ALLOWED = "$.cl89_meta.binding_config_sha256"
RUN = {"v3": "cl417-mx-s20261007-v3", "v2": "cl417-mx-s20261007-v2"}
NATIVE = {"v3": "a93dde243a8a4fddbdc3ff9f5bb9387b", "v2": "419f3d89d8a64662975b40c5c7da31c9"}
PAYLOAD = {
    "v2": "6ea5b9af75388eaff3bfc4f3cfbbe484ea955657405d7f18fdea13808a0f16e8",
    "v3": "0222e45b45b7b4171eabe550bd67e3d4eeefb632d48b275071b962ce046d79f4",
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def need(what, result):
    if not result:
        raise ValueError(what)


def read_json(path):
    return json.loads(path.read_bytes().decode("utf-8-sig"))


def config_precondition():
    data = CONFIG_DIFF.read_bytes()
    need("P1 source hash", sha(data) == CONFIG_DIFF_SHA)
    package = json.loads(data)
    p1 = package["P1_v3_vs_v2"]
    classes = Counter(row["class"] for row in p1["rows"])
    script = Counter(row["class"] for row in p1["script_rows"])
    entry = [(row["file"], row["key"]) for row in p1["rows"] if row["class"] == "E"]
    payload = [(row["a"], row["b"]) for row in p1["rows"] if row["key"] == ".job_payload_sha256"]
    passed = (
        (p1["a"], p1["b"]) == (RUN["v2"], RUN["v3"])
        and classes == {"N": 73, "D": 3, "E": 1}
        and script == {"N/D/E": 30, "D": 4, "E": 1}
        and entry == [("job_payload.json", ".common.entry_code_sha256.train_entry.py")]
        and payload == [(PAYLOAD["v2"], PAYLOAD["v3"])]
        and not package["constraint_4"]["differences"]
    )
    return {
        "admitted": passed, "matrix_sha256": CONFIG_DIFF_SHA,
        "configuration_leaf_classes": dict(classes), "start_script_classes": dict(script),
        "entry_digest_field": entry, "bound_launch_payload_digests": PAYLOAD,
        "ruling": "C03 §2, C06 §3.2, C04 item 6. No new config field. "
                  "The entry-code digest is excluded from binding_config_sha256.",
    }


def receipt(folder):
    meta = read_json(folder / "meta.json")
    logged = read_json(folder / "logged_receipt.json")
    judge = read_json(folder / "judge_receipt.json")
    raw = (folder / "stdout.txt").read_bytes()
    stderr = (folder / "stderr.txt").read_bytes()
    jtext = (folder / "judge_stdout.txt").read_bytes()
    need("exact wrapper receipt", meta == logged["receipt"] and meta["host"] == "10.4.42.241"
         and meta["request_sha256"] == COMPARATOR_SHA)
    need("remote raw hashes", (sha(raw), sha(stderr)) == (meta["stdout_sha256"], meta["stderr_sha256"]))
    need("exact judge and output hash", judge["judge_sha256"] == JUDGE_SHA and sha(jtext) == judge["stdout_sha256"])
    verdicts = re.findall(r"(?m)^JUDGE ([A-Z_]+)$", jtext.decode("utf-8-sig").replace("\r\n", "\n"))
    need("judge result matches its exit code", verdicts == [
        {0: "ALL_HOLD", 10: "NOT_ALL_HOLD", 40: "INCOMPLETE"}.get(judge["judge_rc"])])
    return meta, logged["wrapper_return"], raw.decode("utf-8", "replace").splitlines(), jtext, verdicts[0]


def gather(raw):
    published = {side: defaultdict(list) for side in RUN}
    hashes, path_sets, counts, rows, first_diffs = defaultdict(list), {}, {}, {}, {}
    skips, events, errors = [], defaultdict(list), []
    seen_native = []
    for line in raw:
        fields = line.split("|")
        if fields[0] == "A_CKPT" and len(fields) > 7 and RUN.get(fields[1]) == fields[2]:
            epoch, step = int(fields[3].split()[1]), int(fields[4].split()[1])
            published[fields[1]][epoch].append({"exists": fields[7].startswith("observed=exists"),
                                                "global_step": step})
        elif fields[0] == "B_PAIR" and fields[2] == "observed=compared":
            seen_native = [fields[4][2:].rsplit("/", 1)[-1], fields[5][2:].rsplit("/", 1)[-1]]
        elif fields[0] == "B_EVENT":
            events[fields[1]].append(line)
        elif fields[0] == "B_ROWS":
            match = re.search(r"\|K (\d+) .*\|observed=equal rows (\d+) of (\d+)\|", line)
            if match:
                rows[fields[1]] = {"count": int(match[1]), "equal": int(match[2])}
        elif fields[0] == "B_FIRST_DIFF":
            first_diffs[fields[1]] = fields[4].removeprefix("observed=")
            if fields[4] != "observed=none":
                errors.append(line)
        elif fields[0] == "B_CK_SHA":
            hashes[int(fields[3].split()[1])].append({"side": fields[4], "state": fields[-1]})
        elif fields[0] == "B_CK_DIFF_PATHS":
            start = line.index("|observed=") + len("|observed=")
            path_sets[int(fields[3].split()[1])] = json.loads(line[start:].rsplit("|expected=", 1)[0])
        elif fields[0] == "B_CK":
            counts[int(fields[3].split()[1])] = int(fields[4].split()[-1])
        elif fields[0] == "B_CK_SKIP":
            skips.append(line)
    for item in rows:
        rows[item]["first_difference"] = first_diffs.get(item)
    return published, hashes, path_sets, counts, rows, skips, events, errors, seen_native


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("invocation", type=int)
    parser.add_argument("--prior-cursor", type=int, default=0)
    args = parser.parse_args()
    folder = HERE / "records" / f"invocation_{args.invocation:04d}"
    meta, wrapper_status, raw, jtext, verdict = receipt(folder)
    spec = config_precondition()
    sample = SAMPLE.read_bytes()
    need("publication sample hash", sha(sample) == SAMPLE_SHA)
    sample = json.loads(sample.decode().splitlines()[-1])
    pub, hashes, paths, counts, rows, skips, events, errors, native = gather(raw)
    e_results = dict(re.findall(r"(?m)^SUMMARY (E[1-5]) (\S+)", jtext.decode("utf-8-sig")))
    asof = next((line for line in raw if line.startswith("R_BEGIN ")), "")
    elapse = next((float(line.split()[1]) for line in raw if line.startswith("R_END|")
                   for line in [line.split("|")[1]]), None)
    expected_native = [NATIVE["v3"], NATIVE["v2"]]
    observed_host = re.search(r"\bhost=(\S+)", asof)
    host_match = bool(observed_host and observed_host[1] == "newslab-server-241")
    identity_ready = host_match and native == expected_native
    fresh_anchor = datetime.fromisoformat(meta["end"])
    v3_published = sorted(epoch for epoch, values in pub["v3"].items() if len(values) == 1 and values[0]["exists"])
    paired = sorted(e for e in v3_published if len(pub["v2"].get(e, [])) == 1 and pub["v2"][e][0]["exists"])
    must_cover = set(pub["v3"]) | {data[0] for data in sample["epochs_step_exists_digest"] if data[2] and data[3]}
    per_epoch = []
    for epoch in sorted(must_cover | set(v3_published) | set(counts)):
        v3, v2 = pub["v3"].get(epoch, []), pub["v2"].get(epoch, [])
        step = v3[0]["global_step"] if len(v3) == 1 else None
        checks = {item: step is not None and rows.get(item, {}).get("count", -1) >= step
                  and rows[item]["equal"] == rows[item]["count"] and rows[item]["first_difference"] == "none"
                  for item in ("E3", "E4")}
        digests = hashes.get(epoch, [])
        found_paths = paths.get(epoch)
        good_sha = sorted((d["side"], d["state"]) for d in digests) == [("a", "match"), ("b", "match")]
        good_path = found_paths is not None and all(path == ALLOWED for path in found_paths) and counts.get(epoch) == len(found_paths) <= 1
        comparison_good = (len(v3) == len(v2) == 1 and v3[0]["exists"] and v2[0]["exists"]
                           and step == v2[0]["global_step"] and good_sha and good_path and all(checks.values()))
        per_epoch.append({"epoch": epoch, "published_v3": v3, "published_v2": v2, "paired": epoch in paired,
                          "compared": epoch in counts, "E3_E4_cover_epoch": checks, "checkpoint_sha": digests,
                          "checkpoint_difference_count": counts.get(epoch), "checkpoint_paths": found_paths,
                          "evidence_complete": comparison_good})
    covered = {row["epoch"] for row in per_epoch if row["evidence_complete"]}
    cursor = args.prior_cursor
    # The stored judge verdict remains primary. The added checks only gate credit.
    approved = (verdict == "ALL_HOLD" and meta["rc"] == 0 and wrapper_status == 0 and identity_ready
                and spec["admitted"] and not skips and must_cover <= covered
                and all(e_results.get(f"E{index}") == "PASS" for index in range(1, 6)))
    if approved:
        while cursor + 1 in covered:
            cursor += 1
    status = "ALL_HOLD" if approved else ("NOT_ALL_HOLD" if verdict == "NOT_ALL_HOLD" else "INCOMPLETE")
    report = {"invocation": args.invocation, "actual_wrapper_start": meta["start"],
              "actual_wrapper_end": fresh_anchor.isoformat(), "comparer_start": asof,
              "comparison_elapsed_seconds": elapse, "wrapper_local_rc": wrapper_status, "remote_rc": meta["rc"],
              "wrapper_log_number": meta["n"], "raw_stdout_sha256": meta["stdout_sha256"],
              "raw_stderr_sha256": meta["stderr_sha256"], "judge_verdict": verdict,
              "judge_rc": { "ALL_HOLD": 0, "NOT_ALL_HOLD": 10, "INCOMPLETE": 40 }[verdict],
              "judge_summary": e_results, "event_checks": events, "row_checks": rows,
              "published_sample": sample, "production_native_ids": native, "identity_confirmed": identity_ready,
              "published_v3_epochs": v3_published, "paired_epochs": paired, "compared_epochs": sorted(counts),
              "verified_through_epoch": cursor, "prior_verified_through_epoch": args.prior_cursor,
              "unverified_published_epochs": [epoch for epoch in sorted(must_cover) if epoch > cursor],
              "skips": skips, "first_difference_rows": errors, "epochs": per_epoch,
              "allowed_binding_precondition": spec, "status": status}
    with (folder / "coverage.json").open("x", encoding="utf-8", newline="\n") as output:
        json.dump(report, output, ensure_ascii=False, sort_keys=True, indent=2)
        output.write("\n")
    brief = {key: report[key] for key in (
        "status", "wrapper_log_number", "actual_wrapper_start", "actual_wrapper_end", "comparison_elapsed_seconds",
        "remote_rc", "judge_rc", "judge_summary", "row_checks", "published_v3_epochs", "paired_epochs",
        "compared_epochs", "verified_through_epoch", "unverified_published_epochs", "skips")}
    print(json.dumps(brief, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
