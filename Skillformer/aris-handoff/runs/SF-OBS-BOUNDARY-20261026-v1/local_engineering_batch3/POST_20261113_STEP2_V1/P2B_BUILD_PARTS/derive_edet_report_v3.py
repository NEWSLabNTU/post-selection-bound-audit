"""Derive edet_report_v3.py from the frozen edet_report_v2.py (asserted replacements). PACKAGE2B_DESIGN_ADDENDUM_V3.md
sections 5 and 7: roster v2 (plan schema skillformer_e_plan_v3), stage v20's batch schemas (skillformer_stage2_batch_v3
and _result_v3), report schema v3; the release rule (a)-(c) is unchanged.
usage: python -I -B derive_edet_report_v3.py <edet_report_v2.py> <out edet_report_v3.py>
"""
import hashlib
import sys
from pathlib import Path

V2 = "3f4d458282cb859ef2a1d42fe7e477ebf0d3d6e11c0841cb92e525891bc2ae4f"
src, dst = Path(sys.argv[1]), Path(sys.argv[2])
raw = src.read_bytes()
assert hashlib.sha256(raw).hexdigest() == V2, "not the frozen edet_report_v2"
t = raw.decode("utf-8")
assert "\r\n" not in t


def swap(old, new, count=1):
    global t
    assert t.count(old) == count, (t.count(old), old[:100])
    t = t.replace(old, new)


swap('# -*- coding: utf-8 -*-\n"""', '''# -*- coding: utf-8 -*-
"""E-det determinism report, version 3 (package 2b, 2026-11-14; PACKAGE2B_DESIGN_ADDENDUM_V3.md sections 5 and 7,
design PASS CODEX_REVIEW_ATTEMPT20). Derived from the frozen edet_report_v2 (3f4d4582...) by
P2B_BUILD_PARTS/derive_edet_report_v3.py. Changes: imports e_roster_v2 (plan schema skillformer_e_plan_v3); reads stage
v20's batch spec and result schemas (skillformer_stage2_batch_v3, skillformer_stage2_batch_result_v3); report schema
skillformer_edet_determinism_report_v3. The release rule is unchanged. The release decides only the lane count:
whether Q2 may proceed at all is edet_triple_state_v1's COMPLETE_VALID (design section 5), never this report alone.

v2 text follows.

''')
swap("import e_roster_v1 as roster\n", "import e_roster_v2 as roster\n")
swap('SCHEMA = "skillformer_edet_determinism_report_v2"', 'SCHEMA = "skillformer_edet_determinism_report_v3"')
swap('SPEC_SCHEMA = "skillformer_stage2_batch_v2"', 'SPEC_SCHEMA = "skillformer_stage2_batch_v3"')
swap('RESULT_SCHEMA = "skillformer_stage2_batch_result_v2"', 'RESULT_SCHEMA = "skillformer_stage2_batch_result_v3"')
swap('"not an E plan v2")', '"not an E plan v3")')
# Code review round 1 (CODEX_REVIEW_ATTEMPT21) B1: the solo and pair batches have their own task roots and bundles, so
# the generator's q_lock.path and model_sources paths differ between them although the bytes are identical. Equivalence
# is now relocation-aware: those two fields are compared by content (file name and SHA-256) after checking that every
# path is exactly where its own batch puts it (model sources in the batch's module_root, the lock as <task root>/
# q_lock.json); the provenance's model_sources must equal its own request's. Everything else is compared exactly.
swap('''whether Q2 may proceed at all is edet_triple_state_v1's COMPLETE_VALID (design section 5), never this report alone.
''', '''whether Q2 may proceed at all is edet_triple_state_v1's COMPLETE_VALID (design section 5), never this report alone.
Code review round 1 B1 (relocation): the solo and pair batches have their own task roots and bundles, so the generated
q_lock.path and model_sources paths differ although their bytes are identical. Stage 3 therefore compares those two
fields by content ({file name, SHA-256}) after checking that each path is exactly where its own batch places it (model
sources directly in the batch spec's module_root; the lock at <the batch's task root>/q_lock.json, the task root being
the folder of the run's request file); a provenance's model_sources must equal its own request's. A changed model
source, lock or training configuration still differs; every other request field is compared exactly.
''')
swap("import hashlib\nimport math\n", "import copy\nimport hashlib\nimport math\nimport posixpath\n")
swap('''    roles, windows, admissions = {}, {}, {}
    for name, (spec, result) in (("single", single[0]), ("pair", pair[0])):''',
     '''    roles, windows, admissions, places = {}, {}, {}, {}
    for name, (spec, result) in (("single", single[0]), ("pair", pair[0])):''')
swap('''            roles[run_id] = name
    _require(set(roles) == set(rows), "the two batches do not cover the three rows exactly once")''',
     '''            roles[run_id] = name
            request_path = run.get("request", {}).get("path")
            _require(isinstance(request_path, str) and request_path.startswith("/"),
                     run_id + ": the batch spec pins no absolute request path")
            module_root = spec.get("module_root")
            places[run_id] = {"task_root": posixpath.dirname(request_path),
                              "module_root": module_root if isinstance(module_root, str) else None}
    _require(set(roles) == set(rows), "the two batches do not cover the three rows exactly once")''')
swap('''    return {"single": solo[0], "pair": pair_ids}, windows, admissions''',
     '''    return {"single": solo[0], "pair": pair_ids}, windows, admissions, places''')
swap('''def _same_configuration(evidence):
    ids = sorted(evidence)''', '''def _located(run_id, request, place):
    """The request without its per-run keys, with model_sources and q_lock reduced to their content after their paths
    are checked against the run's own batch layout (review round 1 B1)."""
    out = {k: copy.deepcopy(v) for k, v in request.items() if k not in PER_RUN_REQUEST_KEYS}
    sources = out.get("model_sources")
    if sources is not None:
        _require(isinstance(sources, dict) and all(isinstance(v, dict) and set(v) == {"path", "sha256"}
                                                   and isinstance(v["path"], str) and _hex64(v["sha256"])
                                                   for v in sources.values()),
                 run_id + ": model_sources malformed")
        root = place["module_root"]
        for name, value in sources.items():
            base = posixpath.basename(value["path"])
            _require(root is not None and base and value["path"] == root + "/" + base,
                     run_id + ": model source %s is not in its batch's module_root" % name)
        out["model_sources"] = {name: {"file": posixpath.basename(v["path"]), "sha256": v["sha256"]}
                                for name, v in sources.items()}
    lock = out.get("q_lock")
    if lock is not None:
        _require(isinstance(lock, dict) and set(lock) == {"path", "sha256"} and _hex64(lock["sha256"])
                 and lock["path"] == place["task_root"] + "/q_lock.json",
                 run_id + ": the Q lock is not <its batch's task root>/q_lock.json")
        out["q_lock"] = {"file": "q_lock.json", "sha256": lock["sha256"]}
    return out


def _same_configuration(evidence, places):
    ids = sorted(evidence)''')
swap('''    stripped = [{k: v for k, v in evidence[r]["request"].items() if k not in PER_RUN_REQUEST_KEYS} for r in ids]
    _require(all(item == stripped[0] for item in stripped), "the requests differ outside the per-run keys")
    first = evidence[ids[0]]["provenance"]
    for run_id in ids[1:]:
        other = evidence[run_id]["provenance"]
        for key in PROVENANCE_SAME:
            _require(key in first and other.get(key) == first[key], "the provenances differ on " + key)''',
     '''    stripped = [_located(r, evidence[r]["request"], places[r]) for r in ids]
    _require(all(item == stripped[0] for item in stripped), "the requests differ outside the per-run keys")
    relocated = "model_sources" in evidence[ids[0]]["request"]
    for run_id in ids:
        if relocated:  # the producer copies the request's model sources into the provenance
            _require(evidence[run_id]["provenance"].get("model_sources") == evidence[run_id]["request"]["model_sources"],
                     run_id + ": the provenance's model_sources differ from its request's")
    first = evidence[ids[0]]["provenance"]
    for run_id in ids[1:]:
        other = evidence[run_id]["provenance"]
        for key in PROVENANCE_SAME:
            if key == "model_sources" and relocated:  # equal content already proven through the requests
                continue
            _require(key in first and other.get(key) == first[key], "the provenances differ on " + key)''')
swap('''        roles, windows, admissions = _batch_roles(batches, rows, evidence, plan_sha256, segment)
        _same_configuration(evidence)''', '''        roles, windows, admissions, places = _batch_roles(batches, rows, evidence, plan_sha256, segment)
        _same_configuration(evidence, places)''')
dst.write_bytes(t.encode("utf-8"))
print(hashlib.sha256(t.encode("utf-8")).hexdigest())
