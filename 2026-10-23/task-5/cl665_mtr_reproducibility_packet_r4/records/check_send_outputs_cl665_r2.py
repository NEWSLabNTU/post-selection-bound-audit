#!/usr/bin/env python3
"""CL665 supplement 01, executor checks on what send_packet_cl665_r2.py printed and saved. Read-only on its inputs.
Differs from check_send_outputs_cl665.py (kept as it is) in: the expected cap, 64000 (supplement 01, change 2, claim
C03); and two rows in mode reply for the supplement's stop conditions (stop_reason max_tokens; empty answer text).

usage: check_send_outputs_cl665_r2.py shape <stored output of mode check> <out.txt>
       check_send_outputs_cl665_r2.py reply <folder holding fable_response.json and fable_response.md> <out.txt>
       check_send_outputs_cl665_r2.py selftest <out.txt>
Every row prints observed and expected. Exit 1 on a difference. Refuses to overwrite <out.txt>.
"""
import json, re, sys, tempfile
from pathlib import Path

EXPECT_KEYS = "['max_tokens', 'messages', 'model']"
EXPECT_MAX = "64000"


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
    ok2 = obj.get("stop_reason") != "max_tokens"
    ok3 = len(joined.strip()) > 0
    log(f"{'OK  ' if ok else 'DIFF'} saved md equals the joined text blocks: observed {ok} expected True (md bytes {len(md)}, joined bytes {len(joined)})")
    log(f"{'OK  ' if ok2 else 'DIFF'} stop_reason is not max_tokens: observed {obj.get('stop_reason')!r} expected anything but 'max_tokens'")
    log(f"{'OK  ' if ok3 else 'DIFF'} answer text is not empty: observed bytes {len(joined)} expected more than 0")
    log(f"INFO block types {[b['type'] for b in obj['content']]} model {obj.get('model')!r}")
    log(f"INFO usage {obj.get('usage')}")
    log(f"INFO answer text: whitespace-separated words {len(joined.decode('utf-8').split())}")
    return ok and ok2 and ok3


def selftest(log):
    bad = 0

    def case(name, got, want):
        nonlocal bad
        bad += got != want
        log(f"{'OK  ' if got == want else 'DIFF'} selftest {name}: observed pass={got} expected pass={want}")

    good = "packet_bytes=154456 max_tokens=64000 reserve_usd=x cap_usd=4.0\nrequest body bytes=1 sha256=" + "a" * 64 + " keys=['max_tokens', 'messages', 'model']\n"
    q = []
    case("shape, stand-in as the script prints it", shape(good, q.append), True)
    case("shape, keys with tools added", shape(good.replace("'model']", "'model', 'tools']"), q.append), False)
    case("shape, max_tokens 32000", shape(good.replace("max_tokens=64000", "max_tokens=32000"), q.append), False)

    def obj(stop, texts):
        return {"model": "stand-in", "stop_reason": stop, "usage": {}, "content": [{"type": "thinking", "thinking": ""}] + [{"type": "text", "text": t} for t in texts]}

    with tempfile.TemporaryDirectory() as d:
        d = Path(d)

        def put(o, md):
            (d / "fable_response.json").write_bytes(json.dumps(o, ensure_ascii=False).encode("utf-8"))
            (d / "fable_response.md").write_bytes(md.encode("utf-8"))

        put(obj("end_turn", ["first", "second 中文"]), "first\nsecond 中文")
        case("reply, md equal to the joined blocks", reply(d, q.append), True)
        put(obj("end_turn", ["first", "second 中文"]), "first\nsecond 中丈")
        case("reply, one character of the md changed", reply(d, q.append), False)
        put(obj("end_turn", ["first", "second 中文"]), "first second 中文")
        case("reply, blocks joined by a space", reply(d, q.append), False)
        put(obj("max_tokens", ["first", "second 中文"]), "first\nsecond 中文")
        case("reply, stop_reason max_tokens", reply(d, q.append), False)
        put(obj("end_turn", []), "")
        case("reply, no text block", reply(d, q.append), False)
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
