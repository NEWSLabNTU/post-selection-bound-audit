"""Exercise the v7 task-child check with the server wording and older cases."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "POST_20261106_SHARED_GPU_V1"))
import a4_action_remote_v7 as remote

BASE = (b"/env/lib/python3.9/site-packages/torch/nn/modules/transformer.py:505: UserWarning: "
        b"The PyTorch API of nested tensors is in prototype stage and will change in the near future.")
ADVICE = (b" We recommend specifying layout=torch.jagged when constructing a nested tensor, as this layout "
          b"receives active development, has better operator coverage, and works with torch.compile.")
TAIL = b" (Triggered internally at /pytorch/aten/src/ATen/NestedTensorImpl.cpp:178.)"
SOURCE = b"  output = torch._nested_tensor_from_mask("


def warning(first):
    return first + b"\n" + SOURCE + b"\n"


def main():
    evidence = HERE / "test-evidence" / "E2_SERVER_WARNING_V1"
    evidence.mkdir(parents=True)
    cases = (
        ("server_verbatim_body", warning(BASE + ADVICE + TAIL), 0, True),
        ("prior_with_tail", warning(BASE + TAIL), 0, True),
        ("prior_without_tail", warning(BASE), 0, True),
        ("prior_two_pairs", warning(BASE + TAIL) * 2, 0, True),
        ("prior_wrong_cpp", warning(BASE + TAIL.replace(b"NestedTensorImpl.cpp", b"Other.cpp")), 0, False),
        ("prior_text_after_tail", warning(BASE + TAIL + b" extra"), 0, False),
        ("prior_extra_line", warning(BASE + TAIL) + b"extra\n", 0, False),
        ("prior_three_pairs", warning(BASE + TAIL) * 3, 0, False),
        ("prior_double_trigger", warning(BASE + TAIL + TAIL), 0, False),
        ("server_mutated_advice", warning(BASE + ADVICE.replace(b"jagged", b"strided") + TAIL), 0, False),
        ("server_exit_2", warning(BASE + ADVICE + TAIL), 2, False),
    )
    rows = []
    for name, raw, code, passed in cases:
        folder = evidence / name
        folder.mkdir()
        path = folder / "stderr.bin"
        path.write_bytes(raw)
        try:
            actual = remote.check_task_child(folder, code, [])
        except ValueError as exc:
            assert not passed and "remote task stderr or bounded child failure" in str(exc)
            result = "REFUSED"
        else:
            assert passed and actual == raw
            result = "PASS"
        assert path.read_bytes() == raw
        rows.append({"case": name, "child_exit": code, "result": result,
                     "stderr_sha256": hashlib.sha256(raw).hexdigest()})
    (evidence / "SUMMARY.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(rows))


if __name__ == "__main__":
    main()
