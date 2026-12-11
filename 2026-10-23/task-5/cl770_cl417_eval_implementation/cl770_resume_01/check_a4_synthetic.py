"""Preflight the exact A4 batch check using fabricated exposure rows."""
import hashlib
import json
from pathlib import Path


def load_check():
    request = Path(__file__).with_name("read_241_a4_sequence.sh")
    raw = request.read_bytes()
    text = raw.decode("utf-8").replace("\r\n", "\n")
    body = text.split("<<'CL770_A4'\n", 1)[1].split("\npinned(URI", 1)[0]
    namespace = {}
    exec(compile(body, str(request), "exec"), namespace)
    print(f"A4_REQUEST_SHA256 {hashlib.sha256(raw).hexdigest()}")
    return namespace["check_batches"]


def rows_for_test():
    records = []
    for step, indices in enumerate(([0, 1, 2], [3, 4], [0, 1, 2], [3, 4])):
        records.append(dict(epoch=step // 2 + 1, batch_idx=step % 2, rank=0,
                            global_step=step, indices=indices))
    return records


def encode(rows):
    return [(json.dumps(row) + "\n").encode() for row in rows]


def rejects(check, rows, evidence):
    try:
        check(encode(rows), 5, 3, 2)
    except ValueError as error:
        assert evidence in str(error), error
        print(f"EXPECTED_REJECTION {error}")
    else:
        raise AssertionError(f"missing rejection: {evidence}")


if __name__ == "__main__":
    check = load_check()
    rows = rows_for_test()
    encoded = encode(rows)
    assert check(encoded, 5, 3, 2) == (4, 10, hashlib.sha256(b"".join(encoded)).hexdigest())
    print("POSITIVE PASS 4 batches and 10 samples")
    for field, value, evidence in (
        ("indices", [4, 3], "exposure sample order differs at line 2"),
        ("rank", 1, "exposure placement differs at line 2"),
        ("global_step", 3, "exposure placement differs at line 2"),
    ):
        changed = rows_for_test()
        changed[1][field] = value
        rejects(check, changed, evidence)
    rejects(check, rows[:-1], "exposure coverage incomplete")
