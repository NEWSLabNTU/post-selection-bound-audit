#!/usr/bin/env python3
"""CL665 executor checks on what send_packet_cl665.py printed and saved. Read-only on its inputs.

usage: check_send_outputs_cl665.py shape <stored output of mode check> <out.txt>
       check_send_outputs_cl665.py reply <folder holding fable_response.json and fable_response.md> <out.txt>
       check_send_outputs_cl665.py selftest <out.txt>
shape     the request body keys are exactly max_tokens, messages, model (so no tools) and max_tokens is 32000
          (dispatch section 3 row 6, claims C05 and C14).
reply     the saved fable_response.md equals the text blocks of fable_response.json joined by a newline (row 5); also
          prints, without judging them, the block types, stop_reason, usage and the size of the answer text.
selftest  both checks on stand-ins: one case that must pass and single-field violations that must fail.
Every row prints observed and expected. Exit 1 on a difference. Refuses to overwrite <out.txt>.
"""
import json, re, sys, tempfile
from pathlib import Path

EXPECT_KEYS = "['max_tokens', 'messages', 'model']"
EXPECT_MAX = "32000"


def shape(text, log):
    keys = re.findall(r"^request body bytes=\d+ sha256=[0-9a-f]{64} keys=(\[.*\])\s*$", text, re.M)
    mx = re.findall(r"^packet_bytes=\d+ max_tokens=(\d+) ", text, re.M)
    ok1, ok2, ok3 = keys == [EXPECT_KEYS], mx == [EXPECT_MAX], not any("tools" in k for k in keys)
    log(f"{'OK  ' if ok1 else 'DIFF'} request body keys: observed {keys} expected {[EXPECT_KEYS]}")
    log(f"{'OK  ' if ok3 else 'DIFF'} 'tools' among the keys: observed {not ok3} expected False")
    log(f"{'OK  ' if ok2 else 'DIFF'} max_tokens: observed {mx} expected {[EXPECT_MAX]}")
    return ok1 and ok2 and ok3


def reply(folder, log):
    raw = (Path(folder) / "fable_response.json").read_bytes()
    md = (Path(folder) / "fable_response.md").read_bytes()
    obj = json.loads(raw)
    joined = "\n".join(b["text"] for b in obj["content"] if b["type"] == "text").encode("utf-8")
    ok = md == joined
    log(f"{'OK  ' if ok else 'DIFF'} saved md equals the joined text blocks: observed {ok} expected True (md bytes {len(md)}, joined bytes {len(joined)})")
    log(f"INFO block types {[b['type'] for b in obj['content']]} stop_reason {obj.get('stop_reason')!r} model {obj.get('model')!r}")
    log(f"INFO usage {obj.get('usage')}")
    log(f"INFO answer text: bytes {len(joined)} whitespace-separated words {len(joined.decode('utf-8').split())}")
    return ok


def selftest(log):
    bad = 0

    def case(name, got, want):
        nonlocal bad
        bad += got != want
        log(f"{'OK  ' if got == want else 'DIFF'} selftest {name}: observed pass={got} expected pass={want}")

    good = "packet_bytes=154456 max_tokens=32000 reserve_usd=x cap_usd=4.0\nrequest body bytes=1 sha256=" + "a" * 64 + " keys=['max_tokens', 'messages', 'model']\n"
    q = []
    case("shape, stand-in as the script prints it", shape(good, q.append), True)
    case("shape, keys with tools added", shape(good.replace("'model']", "'model', 'tools']"), q.append), False)
    case("shape, max_tokens 64000", shape(good.replace("max_tokens=32000", "max_tokens=64000"), q.append), False)
    obj = {"model": "stand-in", "stop_reason": "end_turn", "usage": {}, "content": [
        {"type": "thinking", "thinking": ""}, {"type": "text", "text": "first"}, {"type": "text", "text": "second 中文"}]}
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        (d / "fable_response.json").write_bytes(json.dumps(obj, ensure_ascii=False).encode("utf-8"))
        (d / "fable_response.md").write_bytes("first\nsecond 中文".encode("utf-8"))
        case("reply, md equal to the joined blocks", reply(d, q.append), True)
        (d / "fable_response.md").write_bytes("first\nsecond 中丈".encode("utf-8"))
        case("reply, one character of the md changed", reply(d, q.append), False)
        (d / "fable_response.md").write_bytes("first second 中文".encode("utf-8"))
        case("reply, blocks joined by a space", reply(d, q.append), False)
    log(f"SELFTEST cases_not_as_expected={bad}")
    return bad == 0


def main():
    mode = sys.argv[1]
    buf = []
    if mode == "selftest":
        out = sys.argv[2]
        ok = selftest(buf.append)
    elif mode == "shape":
        out = sys.argv[3]
        ok = shape(open(sys.argv[2], "rb").read().decode("utf-8", "replace").replace("\r\n", "\n"), buf.append)
    else:
        assert mode == "reply"
        out = sys.argv[3]
        ok = reply(sys.argv[2], buf.append)
    with open(out, "x", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(buf) + "\n")
    sys.stdout.buffer.write(("\n".join(buf) + "\n").encode("utf-8"))
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
