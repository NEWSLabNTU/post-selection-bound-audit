"""Replay the reviewer's saved counterexample code into a new synthetic root.

This is a baseline observation, not a new acceptance criterion.  The recorded
registered expectations and the original wrong observations are both retained.
"""
import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
T5 = ROOT.parents[1]
SOURCE = T5 / "cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_impl/audit_delivery.py"
EXPECTED = "0a594bd37e80f3dec7e1d3967f9a763b01cbf0f13992076d6b232804f7cab742"


def main():
    actual = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    assert actual == EXPECTED, (actual, EXPECTED)
    text = SOURCE.read_text(encoding="utf-8")
    header = text[:text.index("def provenance():")]
    body = text[text.index("def counterexamples():"):text.index("def main():")]
    # Only the output location changes; all old code and registered expectations
    # are unchanged.  Original reviewer logs are never opened for writing.
    header = header.replace("HERE = Path(__file__).resolve().parent\nT5 = HERE.parents[2]",
                            "HERE = Path(__file__).resolve().parents[1] / 'records/baseline_reproduction_01'\n"
                            "T5 = Path(__file__).resolve().parents[3]")
    namespace = {"__file__": str(Path(__file__).resolve()), "__name__": "baseline_reproduction"}
    exec(compile(header + body, str(SOURCE), "exec"), namespace)
    namespace["HERE"].mkdir()
    namespace["counterexamples"]()
    print("BASELINE_REPRODUCTION_SAVED", actual)


if __name__ == "__main__":
    main()
