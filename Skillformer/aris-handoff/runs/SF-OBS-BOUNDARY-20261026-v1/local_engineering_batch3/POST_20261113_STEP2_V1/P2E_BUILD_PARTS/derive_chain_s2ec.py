# -*- coding: utf-8 -*-
"""Derive chain s2ec (batch E under amendment v6.3; package 2e) from the frozen chain s2e (P2B_FROZEN_SHAS_20261115.txt)
by asserted replacements. PACKAGE2E_RUNCAP_DESIGN_V2.md section 3.2 (design PASS CODEX_REVIEW_ATTEMPT40).
- common v26c: the v6.3 cap rule (segment from the pinned prepare config, every request cross-checked through e_row)
  replaces the single `seconds <= RUN_SECONDS_MAX` check in task_config; prepare_step2_v2c from P2E;
- gate v26c, runner v26c, accept v17c, accept_evidence v2c, executor v16c (EXECUTION_V16C), bindings_s2_v2c: name swaps
  in the code body only (each predecessor docstring is kept verbatim under a new header);
- a4_detached_supervisor_v17.py and a4_detached_remote_v18.py: byte-identical copies (SHA asserted before and after),
  so every HERE-relative lookup (bundle_files, chain_pins, runner SOURCES) and the acceptor imports resolve inside
  CHAIN_S2EC with unchanged server bytes and names (round 1 B2).
Chain s2e stays frozen.
usage: python -I -B derive_chain_s2ec.py <CHAIN_S2E folder> <CHAIN_S2EC folder (new)>
"""
import hashlib
import re
import sys
from pathlib import Path

SRC = {
    "a4_action_common_v26.py": "700b4a600e02adcc42f5d9301971921cabaea2a977e1c3e60c0b04f601c7a1d2",
    "a4_action_gate_v26.py": "934b606ba93c9d235c7a346b8582b29d4357a8fae4be978d05ffb8846852d89f",
    "a4_action_runner_v26.py": "8a0a96ef16bd5a6cb90f7c11be61fa02d7631c7d1756c3a5388c42f4a01703c3",
    "a4_detached_accept_v17.py": "62e2b29cf70d4a8a3c8f5aff712f9cbf8550d8615555b3ea4521bdf8fa4e870c",
    "accept_evidence_v2.py": "6abff84637605ea522fadec4fdf8bd983feb7be6c7e4fe6f312f76d0a819757f",
    "execute_delegated_action_v16.py": "4ed248385edd912ea4e71b73c2e3ad2ccee3d7f90cba1c6eef02d2a742e2800b",
    "bindings_s2_v2.py": "f3d8f9370db3b9a2e44a4a62c32562b4fbb2b9c4eea08db656a48c48bee5fdee",
}
COPIES = {"a4_detached_supervisor_v17.py": "9246cd36ef08db501fa67869c94882bc5f9ec11d32d2a7d4b77d163af4cc3b9c",
          "a4_detached_remote_v18.py": "a0f8f2344a75301a25886250714a39c22bda8e9ae0bd05a7e7c696ff6df96c71"}
RENAME = {"a4_action_common_v26": "a4_action_common_v26c", "a4_action_gate_v26": "a4_action_gate_v26c",
          "a4_action_runner_v26": "a4_action_runner_v26c", "a4_detached_accept_v17": "a4_detached_accept_v17c",
          "accept_evidence_v2": "accept_evidence_v2c", "execute_delegated_action_v16": "execute_delegated_action_v16c",
          "bindings_s2_v2": "bindings_s2_v2c", "prepare_step2_v2": "prepare_step2_v2c", "EXECUTION_V16": "EXECUTION_V16C"}
# expected token counts in each file's code body (after its module docstring), from the frozen bytes
COUNTS = {
    "a4_action_common_v26.py": {"a4_action_common_v26": 1, "a4_action_gate_v26": 1, "a4_action_runner_v26": 1,
                                "a4_detached_accept_v17": 1, "accept_evidence_v2": 1,
                                "execute_delegated_action_v16": 1, "prepare_step2_v2": 3},
    "a4_action_gate_v26.py": {"a4_action_common_v26": 1, "a4_action_runner_v26": 2, "a4_detached_accept_v17": 1,
                              "accept_evidence_v2": 1},
    "a4_action_runner_v26.py": {"a4_action_common_v26": 1, "a4_detached_accept_v17": 1, "accept_evidence_v2": 1},
    "a4_detached_accept_v17.py": {"a4_action_common_v26": 1},
    "accept_evidence_v2.py": {"a4_action_common_v26": 1},
    "execute_delegated_action_v16.py": {"a4_action_common_v26": 1, "a4_action_gate_v26": 1, "a4_action_runner_v26": 1,
                                        "EXECUTION_V16": 1},
    "bindings_s2_v2.py": {"a4_action_common_v26": 1, "prepare_step2_v2": 1},
}
OUTNAME = {name: RENAME[name[:-3]] + ".py" for name in SRC}
HEADER = ('{new} (chain s2ec: batch E under amendment v6.3; package 2e, 2026-11-16; PACKAGE2E_RUNCAP_DESIGN_V2.md '
          'section 3.2, design PASS CODEX_REVIEW_ATTEMPT40).\nDerived from the frozen {old} ({sha8}..., chain s2e, frozen) '
          'by P2E_BUILD_PARTS/derive_chain_s2ec.py.\nChanges: {what}\nPredecessor text follows.\n\n')
WHAT_SWAP = ("chain s2ec names in the code body (common/gate/runner v26c, accept v17c, accept_evidence_v2c, executor "
             "v16c, bindings_s2_v2c, prepare_step2_v2c); supervisor v17 and remote v18 unchanged (byte-identical "
             "copies beside this file); nothing else.")

src_dir, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
assert not out_dir.exists(), "the output folder exists already"


def load(name, expected):
    raw = (src_dir / name).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == expected, "not the frozen " + name
    assert b"\r\n" not in raw
    return raw


def split_doc(text):
    start = text.index('"""')
    end = text.index('"""', start + 3) + 3
    return text[:start], text[start:end], text[end:]


def token_swap(body, name):
    for old, n in COUNTS[name].items():
        pattern = re.compile(r"\b" + re.escape(old) + r"(?![0-9A-Za-z])")
        found = len(pattern.findall(body))
        assert found == n, (name, old, found, n)
        body = pattern.sub(RENAME[old], body)
    for old in RENAME:  # nothing else left to rename
        if old not in COUNTS[name]:
            assert not re.search(r"\b" + re.escape(old) + r"(?![0-9A-Za-z])", body), (name, old)
    return body


def swap(text, old, new):
    assert text.count(old) == 1, (text.count(old), old[:90])
    return text.replace(old, new)


files = {}
for name, expected in SRC.items():
    text = load(name, expected).decode("utf-8")
    pre, doc, body = split_doc(text)
    body = token_swap(body, name)
    what = WHAT_SWAP
    if name == "a4_action_common_v26.py":
        what = ("the amendment v6.3 cap rule (v63_cap_rule) replaces the single `seconds <= RUN_SECONDS_MAX` check in "
                "task_config: segment from the pinned prepare config, every request cross-checked through e_row, then "
                "exactly 36,000 s with the confirmed v6.3 text for 38,400-update non-E-det batches and at most 21,600 s "
                "without the pin otherwise; prepare_step2_v2c from P2E (P2E first on the path); " + WHAT_SWAP)
        body = swap(body, 'P2B = STEP2 / "P2B"\n', 'P2B = STEP2 / "P2B"\nP2E = STEP2 / "P2E"  # v26c\n')
        body = swap(body, 'sys.path[:0] = [str(HERE), str(P2B), str(STEP2), str(SITE241), str(P1), str(DIAG)]',
                    'sys.path[:0] = [str(HERE), str(P2E), str(P2B), str(STEP2), str(SITE241), str(P1), str(DIAG)]')
        body = swap(body, '"prepare_step2_v2c.py": P2B,', '"prepare_step2_v2c.py": P2E,')
        body = swap(body, "RUN_SECONDS_MAX = 6 * 3600  # user, 2026-11-09: a run's hard cap at most 6 h\n",
                    "RUN_SECONDS_MAX = 6 * 3600  # user, 2026-11-09: a run's hard cap at most 6 h (v6.3: E-det and "
                    "non-U-length batches)\n"
                    'V63_EXCERPT_SHA256 = "092461d79bdca9bed85d44cc26a9422186fd16365e3191d1d9ffab27abf2099f"  # v26c\n'
                    "V63_SECONDS = 36000  # v26c: T_E (amendment v6.3 section 2 item 2)\n"
                    "U_LENGTH = 38400  # v26c: the confirmed U; v6.3 covers rows of exactly this many updates\n")
        body = swap(body, '''        require(requests[rid]["limits"]["seconds"] <= RUN_SECONDS_MAX
                and requests[rid]["limits"]["output_bytes"] == RUN_OUTPUT_BYTES''',
                    '''        require(requests[rid]["limits"]["output_bytes"] == RUN_OUTPUT_BYTES''')
        body = swap(body, '''        instant(auths[rid]["expires_at"])
    return spec, requests, auths
''', '''        instant(auths[rid]["expires_at"])
    v63_cap_rule(prep["config"], spec, requests)  # v26c
    return spec, requests, auths


def v63_cap_rule(config_pin, spec, requests):
    """v26c (amendment v6.3 V2; design V2 section 3.2, round 1 B1): the batch's segment comes from the pinned prepare
    config (the spec has no segment field); every request is cross-checked through e_row (make_e_plan_v1.segment_rows):
    its row belongs to that segment and trains the request's updates. Then: an E-det segment keeps at most 21,600 s and
    no v63 pin; a non-E-det segment whose rows all train U_LENGTH runs at exactly 36,000 s with the confirmed v6.3 text
    pinned; any other batch keeps at most 21,600 s and no pin. Mixed update counts refuse."""
    import e_roster_v2 as roster
    config = json_pin(config_pin, canonical_required=False)
    segment, v63 = config.get("segment"), config.get("v63")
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
        require(count == roster.EDET_UPDATES and max(seconds) <= RUN_SECONDS_MAX and v63 is None,
                "an E-det batch keeps at most 21,600 s and carries no v63 pin")
    elif count == U_LENGTH:
        require(seconds == {V63_SECONDS} and isinstance(v63, dict) and v63.get("sha256") == V63_EXCERPT_SHA256
                and digest(read_pin(v63)) == V63_EXCERPT_SHA256,
                "a 38,400-update batch-E batch runs at exactly 36,000 s with the confirmed v6.3 text pinned")
    else:
        require(max(seconds) <= RUN_SECONDS_MAX and v63 is None,
                "a batch outside amendment v6.3 keeps at most 21,600 s and carries no v63 pin")
''')
    header = HEADER.format(new=OUTNAME[name][:-3], old=name[:-3], sha8=expected[:8], what=what)
    assert doc.startswith('"""')
    files[OUTNAME[name]] = (pre + '"""' + header + doc[3:] + body).encode("utf-8")

out_dir.mkdir()
for name, raw in files.items():
    (out_dir / name).write_bytes(raw)
for name, expected in COPIES.items():
    raw = load(name, expected)
    (out_dir / name).write_bytes(raw)
    assert hashlib.sha256((out_dir / name).read_bytes()).hexdigest() == expected, "copy differs: " + name
for name in sorted(list(files) + list(COPIES)):
    print(name, hashlib.sha256((out_dir / name).read_bytes()).hexdigest())
