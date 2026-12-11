#!/usr/bin/env python3
"""CL831: send the pinned S1 pass-line consultation packet to one reviewer model (Fable) in a single call, with no tools.

Derived from T5\\cl665_mtr_reproducibility_packet_r4\\send_packet_cl665_r2.py (a8c56803...) by replacing the packet, pin, review
and script names and this header; nothing else differs. r2: packet r2, its pin and review file name only. Original revision note follows. It differed from send_packet_cl665.py in the output cap (64000 in place of 32000), in this
paragraph, in the file name in the usage lines and in the self-test figure, and in nothing else. Reason: the cap covers
thinking and answer together; T5\\cl252_external_view_round14\\response_fable52 records a call at 32000 that ended with
stop_reason max_tokens and its rerun at 64000 that used 39,779 output tokens.

usage: python send_packet_cl831_r2.py check | selftest | send | send-stream

check        verifies the packet digest, the pre-send review verdict, the spend reserve and that no output of an
             earlier send exists; builds the request body and prints its digest. Sends nothing, writes nothing.
selftest     runs the reservation and the save path on a stand-in response inside a temporary folder and prints
             observed against expected. Sends nothing and writes nothing beside this file.
send         the checks of `check`, then ONE request without streaming (urllib).
send-stream  the checks of `check`, then ONE request with streaming through the anthropic SDK. This is the request form
             recorded as having worked, at this same cap, in T5\\cl638_feasibility_survey_fable\\SEND_CL638_FABLE_r2.py
             (lines 22, 49, 61-62). No call without streaming is on record at this cap.

The two send modes differ in transport and in nothing else; the executor picks one before sending. Either mode creates
fable.reserved first (exclusive create), then writes fable_response.json and fable_response.md beside this file. A send
is refused when any of the three exists, so a second request cannot follow a first one, whatever the first one's fate.
The answer is the text of the reply; the model is given no tools.

Reserve (printed by every mode), the bound used by the earlier review helper with the new output cap:
    reserve_usd = (packet_bytes + 8192) * 8e-6 + MAX_TOKENS * 40e-6
8e-6 and 40e-6 are the list prices per input and per output token (8 and 40 USD per million tokens); counting every
packet byte as one input token, plus 8192 for framing, overstates the input; the output term is the full allowance.
"""
import hashlib, json, os, sys, tempfile
from pathlib import Path

here = Path(__file__).resolve().parent
PACKET = here / "CONSULTATION_S1_PASS_LINE_MTR_REFERENCE_BACKWARD_r2.md"
PIN = "ed77390391844ea6c4fbef1e3b6134c018721edf86fb1526198d6a2cd8318c25"
REVIEW = here / "PRE_SEND_REVIEW_CL831_r2.md"
MODEL = "claude-fable-5-2"
MAX_TOKENS = 64000
CAP_USD = 4.0
USD_PER_INPUT_TOKEN = 8e-6
USD_PER_OUTPUT_TOKEN = 40e-6
TIMEOUT_S = 1800
OUT_NAMES = ("fable.reserved", "fable_response.json", "fable_response.md")


def reserve_usd(n_bytes):
    return (n_bytes + 8192) * USD_PER_INPUT_TOKEN + MAX_TOKENS * USD_PER_OUTPUT_TOKEN


def answer_text(obj):
    return "\n".join(b["text"] for b in obj["content"] if b["type"] == "text")


def reserve(folder, amount):
    with (folder / OUT_NAMES[0]).open("x") as fp:  # exclusive: fails if a reservation exists
        fp.write(repr(amount))


def save(folder, raw_json_bytes):
    (folder / OUT_NAMES[1]).write_bytes(raw_json_bytes)
    obj = json.loads(raw_json_bytes)
    (folder / OUT_NAMES[2]).write_bytes(answer_text(obj).encode("utf-8"))
    return obj


def preflight():
    raw = PACKET.read_bytes()
    got = hashlib.sha256(raw).hexdigest()
    print(f"packet sha256 observed {got} expected {PIN}")
    assert got == PIN, "packet digest differs from the pinned one"
    review = REVIEW.read_text(encoding="utf-8")
    verdicts = [l.strip() for l in review.splitlines() if l.strip().startswith("VERDICT:")]
    print(f"verdict lines observed {verdicts} expected ['VERDICT: CLEAN']")
    assert verdicts == ["VERDICT: CLEAN"], "the pre-send review verdict is not a single CLEAN line"
    r = reserve_usd(len(raw))
    print(f"packet_bytes={len(raw)} max_tokens={MAX_TOKENS} reserve_usd=({len(raw)}+8192)*{USD_PER_INPUT_TOKEN}+{MAX_TOKENS}*{USD_PER_OUTPUT_TOKEN}={r:.4f} cap_usd={CAP_USD}")
    assert r <= CAP_USD, "reserve above the cap"
    existing = [n for n in OUT_NAMES if (here / n).exists()]
    print(f"outputs of an earlier send observed {existing} expected []")
    assert not existing, "an output of an earlier send exists"
    body = {"model": MODEL, "max_tokens": MAX_TOKENS, "messages": [{"role": "user", "content": raw.decode("utf-8")}]}
    data = json.dumps(body).encode()
    print(f"request body bytes={len(data)} sha256={hashlib.sha256(data).hexdigest()} keys={sorted(body)}")
    return r, body, data


def api_key():
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
            return winreg.QueryValueEx(k, "ANTHROPIC_API_KEY")[0]
    except Exception:
        return os.environ["ANTHROPIC_API_KEY"]


def selftest():
    bad = 0

    def row(name, observed, expected):
        nonlocal bad
        ok = observed == expected
        bad += not ok
        print(f"{'OK  ' if ok else 'DIFF'} {name}: observed {observed!r} expected {expected!r}")

    stand_in = {"model": "stand-in", "stop_reason": "end_turn", "usage": {},
                "content": [{"type": "thinking", "thinking": "not part of the answer"},
                            {"type": "text", "text": "first block"}, {"type": "text", "text": "second 中文 block"}]}
    raw = json.dumps(stand_in, ensure_ascii=False).encode("utf-8")
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        reserve(d, 1.5)
        row("reservation file content", (d / OUT_NAMES[0]).read_text(), "1.5")
        try:
            reserve(d, 1.5)
            second = "created"
        except FileExistsError:
            second = "refused"
        row("second reservation in the same folder", second, "refused")
        save(d, raw)
        row("saved json bytes equal the response bytes", (d / OUT_NAMES[1]).read_bytes() == raw, True)
        row("saved md", (d / OUT_NAMES[2]).read_bytes().decode("utf-8"), "first block\nsecond 中文 block")
    row("reserve for 154456 bytes", round(reserve_usd(154456), 6), 3.861184)
    print(f"SELFTEST rows_different={bad}")
    sys.exit(1 if bad else 0)


def main():
    action = sys.argv[1] if len(sys.argv) > 1 else ""
    assert action in ("check", "selftest", "send", "send-stream"), __doc__
    if action == "selftest":
        selftest()
    r, body, data = preflight()
    if action == "check":
        print("CHECK_OK nothing sent")
        return
    key = api_key()
    if action == "send-stream":
        import anthropic  # imported before the reservation, so a missing package stops here
        client = anthropic.Anthropic(api_key=key, max_retries=0, timeout=TIMEOUT_S)
    else:
        import urllib.request
        req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=data,
                                     headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    reserve(here, r)
    try:
        if action == "send-stream":
            with client.messages.stream(**body) as s:
                msg = s.get_final_message()
            raw_json = json.dumps(msg.model_dump(mode="json"), ensure_ascii=False).encode("utf-8")
        else:
            with urllib.request.urlopen(req, timeout=TIMEOUT_S) as resp:
                raw_json = resp.read()
    except BaseException as e:
        (here / "fable_error.txt").write_text(repr(e), encoding="utf-8")
        print("REQUEST_FAILED after the reservation; nothing is sent again:", repr(e)[:300])
        raise
    obj = save(here, raw_json)
    print("SENT", action, obj.get("model"), obj.get("stop_reason"), obj.get("usage"))


if __name__ == "__main__":
    main()
