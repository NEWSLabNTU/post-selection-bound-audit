# -*- coding: utf-8 -*-
"""Derive chain s2ej (amendment v6.4: the 64,800 s cap; package 2j) from the frozen chain s2ei
(P2I_FROZEN_SHAS_20261117.txt), the frozen P2E/prepare_step2_v2c.py (P2E_FROZEN_SHAS_20261116.txt) and the frozen
P2I/finish_proven_withdraw_v1i.py, by asserted replacements. PACKAGE2J_V64_CAP_DESIGN_V3.md section 3 (design PASS
CODEX_REVIEW_ATTEMPT64; amendment v6.4 V2 e4c19638..., confirmed by the user 2026-11-19 "确认 v6.4 e4c19638e528").
Functional edits:
- prepare v2d (P2J/prepare_step2_v2d.py): CONFIG_SCHEMA skillformer_step2e_prepare_config_v2; config key `v64` instead of
  `v63`; V64 constants (e4c19638..., 64,800 s); cap_rule's U-length branch needs exactly 64,800 s and the v64 pin and
  returns "V64"; the `v64` shape check; nothing else;
- common v26j: P2J on the path (first after HERE); V64 constants instead of V63; v64_cap_rule (the structure of
  v63_cap_rule, config key `v64`, 64,800 s) replaces v63_cap_rule and its call; CHAIN_FILES names prepare_step2_v2d and
  finish_proven_withdraw_v1j in P2J; prepared() imports prepare_step2_v2d (token swap); name swaps otherwise;
- bindings v2j: imports prepare_step2_v2d (token swap; design V2 NB2); name swaps otherwise.
Name swaps only: gate v26j, runner v26j, accept v17j, accept_evidence v2j, executor v16j (from v16i; records under
EXECUTION_V16J), P2J/finish_proven_withdraw_v1j.py (from v1i: CHAIN_S2EI -> CHAIN_S2EJ, common/runner v26i -> v26j).
Byte copies, not renamed (design V2 NB3): a4_detached_supervisor_v17i.py and a4_detached_remote_v18i.py.
Provenance comments (# v26c, # v26i ...) stay as they are. Chain s2ei and P2E stay frozen. After writing, the sweep is
re-run on the derived chain: no CHAIN_FILES member outside CHAIN_S2EJ may name an s2ei module or prepare_step2_v2c in
code, and CHAIN_FILES names prepare_step2_v2d and finish_proven_withdraw_v1j in P2J.
usage: python -I -B derive_chain_s2ej.py <STEP2 folder> (writes STEP2/CHAIN_S2EJ, P2J/prepare_step2_v2d.py and
       P2J/finish_proven_withdraw_v1j.py; none may exist)
"""
import hashlib
import re
import shutil
import sys
from pathlib import Path

SRC = {  # (source path relative to STEP2, frozen SHA-256, output path relative to STEP2)
    "common": ("CHAIN_S2EI/a4_action_common_v26i.py", "e7b1d27d68ce66673edc60f3b2b499a65647fa3ef96a87cfa8ac33475562bf51",
               "CHAIN_S2EJ/a4_action_common_v26j.py"),
    "gate": ("CHAIN_S2EI/a4_action_gate_v26i.py", "d8498e212a5e48109be857e43ab7a8c300456731137b0154a799e43330b626b4",
             "CHAIN_S2EJ/a4_action_gate_v26j.py"),
    "runner": ("CHAIN_S2EI/a4_action_runner_v26i.py", "e14bdb21bbf7819b74b3f9114424fe5afdccff3c295d165973bed25a62d93233",
               "CHAIN_S2EJ/a4_action_runner_v26j.py"),
    "accept": ("CHAIN_S2EI/a4_detached_accept_v17i.py", "501d95ac7782040bedc8b0c59e60b0151f0573f132ed1a26bfd072080dacbce0",
               "CHAIN_S2EJ/a4_detached_accept_v17j.py"),
    "evidence": ("CHAIN_S2EI/accept_evidence_v2i.py", "1907534288c27db533ae46ed38090a34eea58be9d415a66faade7766a19a3247",
                 "CHAIN_S2EJ/accept_evidence_v2j.py"),
    "executor": ("CHAIN_S2EI/execute_delegated_action_v16i.py",
                 "cb39eb936cf5bee837a160677c77070619a302c5da4396d012f27595d9c2af2a",
                 "CHAIN_S2EJ/execute_delegated_action_v16j.py"),
    "bindings": ("CHAIN_S2EI/bindings_s2_v2i.py", "f4afa672748a2ff6e00ff60fc4481d3845eac08a524639b08a9d1d972bb78473",
                 "CHAIN_S2EJ/bindings_s2_v2j.py"),
    "finisher": ("P2I/finish_proven_withdraw_v1i.py", "fb7cef102a729b66e873c66d221909a938e82fe9d46627bf853436fbc4811175",
                 "P2J/finish_proven_withdraw_v1j.py"),
    "prepare": ("P2E/prepare_step2_v2c.py", "c8f59fa1c814a8d4eb5262e72436cb9814acd28307c5d0e1c22daf5fcab5ee7f",
                "P2J/prepare_step2_v2d.py"),
}
COPIES = {  # byte copies, same names (design V2 NB3)
    "CHAIN_S2EI/a4_detached_supervisor_v17i.py": "c0840cc86f65ae1d04e9cf74efd6a575fd5c2fedd81a425f3c4448298beb92be",
    "CHAIN_S2EI/a4_detached_remote_v18i.py": "43823bb34e432e04f2628553f94438d216bc9c8c5284be299e4e51513bac0c17",
}
RENAME = {"a4_action_common_v26i": "a4_action_common_v26j", "a4_action_gate_v26i": "a4_action_gate_v26j",
          "a4_action_runner_v26i": "a4_action_runner_v26j", "a4_detached_accept_v17i": "a4_detached_accept_v17j",
          "accept_evidence_v2i": "accept_evidence_v2j", "execute_delegated_action_v16i": "execute_delegated_action_v16j",
          "bindings_s2_v2i": "bindings_s2_v2j", "EXECUTION_V16I": "EXECUTION_V16J",
          "finish_proven_withdraw_v1i": "finish_proven_withdraw_v1j", "CHAIN_S2EI": "CHAIN_S2EJ",
          "prepare_step2_v2c": "prepare_step2_v2d"}
# expected token counts in each file's code body (after its module docstring), from the frozen bytes
COUNTS = {
    "common": {"a4_action_common_v26i": 1, "a4_action_gate_v26i": 1, "a4_action_runner_v26i": 1,
               "a4_detached_accept_v17i": 1, "accept_evidence_v2i": 1, "execute_delegated_action_v16i": 1,
               "finish_proven_withdraw_v1i": 2, "prepare_step2_v2c": 3},
    "gate": {"a4_action_common_v26i": 1, "a4_action_runner_v26i": 2, "a4_detached_accept_v17i": 1,
             "accept_evidence_v2i": 1, "finish_proven_withdraw_v1i": 1},
    "runner": {"a4_action_common_v26i": 1, "a4_detached_accept_v17i": 1, "accept_evidence_v2i": 1},
    "accept": {"a4_action_common_v26i": 1},
    "evidence": {"a4_action_common_v26i": 1},
    "executor": {"a4_action_common_v26i": 1, "a4_action_gate_v26i": 1, "a4_action_runner_v26i": 1, "EXECUTION_V16I": 1},
    "bindings": {"a4_action_common_v26i": 1, "prepare_step2_v2c": 1},
    "finisher": {"a4_action_common_v26i": 1, "a4_action_runner_v26i": 1, "CHAIN_S2EI": 1},
    "prepare": {},
}
V64_SHA = "e4c19638e528c9c02d7b4c923705caeb5015265f41f1aec309efc60d92b37440"
WHAT_SWAP = ("chain s2ej names in the code body (common/gate/runner v26j, accept v17j, accept_evidence v2j, bindings v2j, "
             "executor v16j, finisher v1j, prepare_step2_v2d); supervisor v17i and remote v18i are byte copies under "
             "their own names; provenance comments unchanged; nothing else.")
WHAT = {
    "common": ("P2J on the path; V64_EXCERPT_SHA256 (e4c19638...) and V64_SECONDS = 64,800 replace the V63 constants; "
               "v64_cap_rule (the v63_cap_rule structure with config key `v64` and exactly 64,800 s for U-length "
               "non-E-det batches) replaces v63_cap_rule and its call; CHAIN_FILES names prepare_step2_v2d and "
               "finish_proven_withdraw_v1j in P2J; " + WHAT_SWAP),
    "bindings": "imports prepare_step2_v2d (design V2 NB2); " + WHAT_SWAP,
    "finisher": ("the chain path CHAIN_S2EI -> CHAIN_S2EJ and the common/runner v26i -> v26j imports; the docstring "
                 "below still names the modules it was written for; nothing else."),
    "executor": "derived from the frozen v16i (package 2g sshd fix kept); " + WHAT_SWAP,
    "prepare": ("CONFIG_SCHEMA skillformer_step2e_prepare_config_v2; config key `v64` (null or the pin {path, sha256} "
                "of the confirmed amendment v6.4 V2 text, e4c19638...) instead of `v63`, so a v2c config is refused "
                "by the key-set and schema checks; V64_EXCERPT_SHA256 and V64_SECONDS = 64,800 replace the V63 "
                "constants; cap_rule's 38,400-update non-E-det branch needs exactly 64,800 s with the v64 pin and "
                "returns \"V64\"; the E-det and general branches keep <= 21,600 s and require no v64 pin; nothing "
                "else. The v2c text below describes the v6.3 rule this replaces."),
}
HEADER = ('{new} (chain s2ej: amendment v6.4 cap; package 2j, 2026-11-19; PACKAGE2J_V64_CAP_DESIGN_V3.md section 3, '
          'design PASS CODEX_REVIEW_ATTEMPT64).\nDerived from the frozen {old} ({sha8}...) by '
          'P2J_BUILD_PARTS/derive_chain_s2ej.py.\nChanges: {what}\nPredecessor text follows.\n\n')

OLD_RULE_CALL = '    v63_cap_rule(prep["config"], spec, requests)  # v26c\n'
NEW_RULE_CALL = '    v64_cap_rule(prep["config"], spec, requests)  # v26j\n'
OLD_RULE_START = "def v63_cap_rule(config_pin, spec, requests):\n"
RULE_END = "\n\n\ndef plan_rows(spec, requests):\n"
NEW_RULE = '''def v64_cap_rule(config_pin, spec, requests):
    """v26j (amendment v6.4 V2, e4c19638...; package 2j design V3 section 3): the structure of v26c's amendment v6.3 cap rule with
    the v6.4 cap. The batch's segment comes from the pinned prepare config (the spec has no segment field); every
    request is cross-checked through e_row (make_e_plan_v1.segment_rows): its row belongs to that segment and trains
    the request's updates. Then: an E-det segment keeps at most 21,600 s and no v64 pin; a non-E-det segment whose rows
    all train U_LENGTH runs at exactly 64,800 s with the confirmed v6.4 text pinned; any other batch keeps at most
    21,600 s and no pin. Mixed update counts refuse."""
    import e_roster_v2 as roster
    config = json_pin(config_pin, canonical_required=False)
    segment, v64 = config.get("segment"), config.get("v64")
    rids = [run["run_id"] for run in spec["runs"]]
    require(rids and set(rids) == set(requests), "the spec and the requests name different runs")
    updates = set()
    for rid in rids:
        request = requests[rid]
        seg_i, row = e_row(rid, request["training"]["updates"])
        require(seg_i == segment and row["updates"] == request["training"]["updates"],
                "run %s is not a row of the configured segment with these updates" % rid)
        seconds = request["limits"]["seconds"]
        require(type(seconds) is int and seconds > 0, "run limits.seconds is not a positive int")
        updates.add(row["updates"])
    require(len(updates) == 1, "a batch mixes update counts")
    (count,) = updates
    seconds = {requests[rid]["limits"]["seconds"] for rid in rids}
    if segment in roster.EDET_SEGMENTS:
        require(count == roster.EDET_UPDATES and max(seconds) <= RUN_SECONDS_MAX and v64 is None,
                "an E-det batch keeps at most 21,600 s and carries no v64 pin")
    elif count == U_LENGTH:
        require(seconds == {V64_SECONDS} and isinstance(v64, dict) and v64.get("sha256") == V64_EXCERPT_SHA256
                and digest(read_pin(v64)) == V64_EXCERPT_SHA256,
                "a 38,400-update batch-E batch runs at exactly 64,800 s with the confirmed v6.4 text pinned")
    else:
        require(max(seconds) <= RUN_SECONDS_MAX and v64 is None,
                "a batch outside amendment v6.4 keeps at most 21,600 s and carries no v64 pin")'''

COMMON_EDITS = [
    ('P2I = STEP2 / "P2I"  # v26i\n', 'P2I = STEP2 / "P2I"  # v26i\nP2J = STEP2 / "P2J"  # v26j\n'),
    ('sys.path[:0] = [str(HERE), str(P2I), ', 'sys.path[:0] = [str(HERE), str(P2J), str(P2I), '),
    ('V63_EXCERPT_SHA256 = "092461d79bdca9bed85d44cc26a9422186fd16365e3191d1d9ffab27abf2099f"  # v26c\n'
     'V63_SECONDS = 36000  # v26c: T_E (amendment v6.3 section 2 item 2)\n',
     'V64_EXCERPT_SHA256 = "%s"  # v26j: amendment v6.4 V2\n'
     'V64_SECONDS = 64800  # v26j: the v6.4 per-run cap for U-length non-E-det rows (amendment v6.4 V2)\n' % V64_SHA),
    ('"finish_proven_withdraw_v1j.py": P2I, ', '"finish_proven_withdraw_v1j.py": P2J, '),
    ('"prepare_step2_v2d.py": P2E,', '"prepare_step2_v2d.py": P2J,'),
    (OLD_RULE_CALL, NEW_RULE_CALL),
]
PREPARE_EDITS = [
    ('CONFIG_SCHEMA = "skillformer_step2e_prepare_config_v1"\n',
     'CONFIG_SCHEMA = "skillformer_step2e_prepare_config_v2"  # v2d: v2c configs (key v63) are refused\n'),
    ('"rulings", "joint_decision", "edet_inputs", "q1c_proceed", "v63"})  # v2c\n',
     '"rulings", "joint_decision", "edet_inputs", "q1c_proceed", "v64"})  # v2d\n'),
    ('V63_EXCERPT_SHA256 = "092461d79bdca9bed85d44cc26a9422186fd16365e3191d1d9ffab27abf2099f"  # v2c: amendment v6.3 V2\n'
     'V63_SECONDS = 36000  # v2c: T_E (amendment v6.3 section 2 item 2)\n',
     'V64_EXCERPT_SHA256 = "%s"  # v2d: amendment v6.4 V2\n'
     'V64_SECONDS = 64800  # v2d: the v6.4 per-run cap for U-length non-E-det rows\n' % V64_SHA),
    ('    require(config["v63"] is None or (isinstance(config["v63"], dict) and set(config["v63"]) == {"path", "sha256"}),\n'
     '            "v63 pin differs")  # v2c\n',
     '    require(config["v64"] is None or (isinstance(config["v64"], dict) and set(config["v64"]) == {"path", "sha256"}),\n'
     '            "v64 pin differs")  # v2d\n'),
    ('    """v2c (amendment v6.3, both directions; design V2 section 3.1). Returns the rule branch applied."""\n',
     '    """v2d (amendment v6.4 V2, both directions; package 2j design V3 section 3). Returns the rule branch applied."""\n'),
    ('        require(count == roster.EDET_UPDATES and seconds <= GENERAL_SECONDS_MAX and config["v63"] is None,\n'
     '                "an E-det batch keeps at most 21,600 s and carries no v63 pin")\n',
     '        require(count == roster.EDET_UPDATES and seconds <= GENERAL_SECONDS_MAX and config["v64"] is None,\n'
     '                "an E-det batch keeps at most 21,600 s and carries no v64 pin")\n'),
    ('        require(seconds == V63_SECONDS and config["v63"] is not None,\n'
     '                "a 38,400-update batch-E batch runs at exactly 36,000 s with the confirmed v6.3 text pinned")\n'
     '        require(sha(_read_pinned(config["v63"], "amendment v6.3")) == V63_EXCERPT_SHA256,\n'
     '                "the v63 pin is not the confirmed amendment v6.3 V2 text")\n'
     '        return "V63"\n',
     '        require(seconds == V64_SECONDS and config["v64"] is not None,\n'
     '                "a 38,400-update batch-E batch runs at exactly 64,800 s with the confirmed v6.4 text pinned")\n'
     '        require(sha(_read_pinned(config["v64"], "amendment v6.4")) == V64_EXCERPT_SHA256,\n'
     '                "the v64 pin is not the confirmed amendment v6.4 V2 text")\n'
     '        return "V64"\n'),
    ('    require(seconds <= GENERAL_SECONDS_MAX and config["v63"] is None,\n'
     '            "a batch outside amendment v6.3 keeps at most 21,600 s and carries no v63 pin")\n',
     '    require(seconds <= GENERAL_SECONDS_MAX and config["v64"] is None,\n'
     '            "a batch outside amendment v6.4 keeps at most 21,600 s and carries no v64 pin")\n'),
]
TOKEN = r"\b{}(?![0-9A-Za-z])"
OLD_NAMES = list(RENAME)  # s2ei modules and prepare v2c: none may remain in code anywhere in the derived closure
LEGACY = ("v63", "V63")  # none may remain in the code of common v26j or prepare v2d


def split_doc(text):
    start = text.index('"""')
    end = text.index('"""', start + 3) + 3
    return text[:start], text[start:end], text[end:]


def token_swap(body, key):
    for old, n in COUNTS[key].items():
        pattern = re.compile(TOKEN.format(re.escape(old)))
        found = len(pattern.findall(body))
        assert found == n, (key, old, found, n)
        body = pattern.sub(RENAME[old], body)
    for old in RENAME:
        if old not in COUNTS[key]:
            assert not re.search(TOKEN.format(re.escape(old)), body), (key, old)
    return body


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:90])
    return text.replace(old, new)


def code_only(body):
    return "\n".join(line.split("#", 1)[0] for line in body.splitlines())


def code_names(body, names=OLD_NAMES):
    """Names from `names` that remain in code (comments stripped)."""
    code = code_only(body)
    return sorted(m for m in names if re.search(TOKEN.format(re.escape(m)), code))


def replace_rule(body):
    start = body.index(OLD_RULE_START)
    assert body.count(OLD_RULE_START) == 1
    end = body.index(RULE_END, start)
    old = body[start:end]
    assert old.count("v63") == 11 and old.count("V63") == 3, (old.count("v63"), old.count("V63"))
    return body[:start] + NEW_RULE + body[end:]


def main(step2):
    step2 = Path(step2).resolve()
    out = {key: step2 / dst for key, (_, _, dst) in SRC.items()}
    assert not (step2 / "CHAIN_S2EJ").exists() and not any(p.exists() for p in out.values()), "an output exists already"
    files = {}
    for key, (src, expected, dst) in SRC.items():
        raw = (step2 / src).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == expected and b"\r" not in raw, "not the frozen " + src
        pre, doc, body = split_doc(raw.decode("utf-8"))
        body = token_swap(body, key)
        if key == "common":
            for old, new in COMMON_EDITS:
                body = swap(body, old, new)
            body = replace_rule(body)
        if key == "prepare":
            for old, new in PREPARE_EDITS:
                body = swap(body, old, new)
        assert not code_names(body), (key, code_names(body))
        if key in ("common", "prepare"):
            assert not code_names(body, LEGACY), (key, code_names(body, LEGACY))
        header = HEADER.format(new=Path(dst).stem, old=Path(src).stem, sha8=expected[:8], what=WHAT.get(key, WHAT_SWAP))
        files[key] = (pre + '"""' + header + doc[3:] + body).encode("utf-8")
    copies = {}
    for src, expected in COPIES.items():
        raw = (step2 / src).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == expected and b"\r" not in raw, "not the frozen " + src
        assert not code_names(split_doc(raw.decode("utf-8"))[2]), src
        copies[src] = raw
    (step2 / "CHAIN_S2EJ").mkdir()
    (step2 / "P2J").mkdir(exist_ok=True)
    for key, raw in files.items():
        with open(out[key], "xb") as handle:
            handle.write(raw)
    for src, raw in copies.items():
        with open(step2 / "CHAIN_S2EJ" / Path(src).name, "xb") as handle:
            handle.write(raw)
    # the sweep on the derived chain
    sys.path.insert(0, str(step2 / "CHAIN_S2EJ"))
    import a4_action_common_v26j as c
    assert Path(c.CHAIN_FILES["prepare_step2_v2d.py"]).resolve() == (step2 / "P2J").resolve()
    assert Path(c.CHAIN_FILES["finish_proven_withdraw_v1j.py"]).resolve() == (step2 / "P2J").resolve()
    assert "prepare_step2_v2c.py" not in c.CHAIN_FILES and "finish_proven_withdraw_v1i.py" not in c.CHAIN_FILES
    assert c.V64_SECONDS == 64800 and c.V64_EXCERPT_SHA256 == V64_SHA and not hasattr(c, "v63_cap_rule")
    for name, folder in c.CHAIN_FILES.items():
        path = Path(folder) / name
        assert path.is_file(), path
        if Path(folder).resolve() != (step2 / "CHAIN_S2EJ").resolve():
            text = path.read_text(encoding="utf-8")
            body = split_doc(text)[2] if '"""' in text else text
            assert not code_names(body), ("outside member names an s2ei module in code", name, code_names(body))
    import prepare_step2_v2d as prep
    assert Path(prep.__file__).resolve() == out["prepare"].resolve()
    assert prep.CONFIG_SCHEMA == "skillformer_step2e_prepare_config_v2" and "v64" in prep.CONFIG_KEYS
    assert "v63" not in prep.CONFIG_KEYS and prep.V64_SECONDS == 64800 and prep.V64_EXCERPT_SHA256 == V64_SHA
    for key in SRC:
        print(out[key].relative_to(step2), hashlib.sha256(out[key].read_bytes()).hexdigest())
    for src in COPIES:
        dst = step2 / "CHAIN_S2EJ" / Path(src).name
        print(dst.relative_to(step2), hashlib.sha256(dst.read_bytes()).hexdigest(), "(byte copy)")
    print("CHAIN_FILES", sorted(c.CHAIN_FILES))


if __name__ == "__main__":
    main(sys.argv[1])
