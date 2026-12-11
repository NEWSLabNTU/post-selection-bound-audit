"""FABLE_THREE: send PACKET_FABLE_THREE_CL417_SECOND_PAIR_DECISION_r3.md (title .. before the claims block) to Fable once.
Derived from the previously executed CL839 sender: new packet binding/output names, explicit Taipei clock, and response-model verification. No retries or truncation added.

Usage:
  python -I send_packet_cl839.py <packet> <out_dir> --send          one real call (no retries)
  python -I send_packet_cl839.py <packet> <out_dir> --mock <case>   rehearsal with a fake client
Mock cases: ok, refusal, max_tokens, error.
Writes into <out_dir> (must not already contain any FABLE_THREE output; files opened with mode 'x'):
  REQUEST_FABLE_THREE.txt (exact user-message bytes), REQUEST_FABLE_THREE.params.json, RESPONSE_FABLE_THREE.md (answer text),
  RESPONSE_FABLE_THREE.raw.json (full message dump), META_FABLE_THREE.json (digests, usage, timing, stop reason).
Model claude-fable-5-2, max_tokens 64000, streaming, thinking/effort omitted (API defaults: adaptive, high),
no system prompt, no fallbacks (a fallback model would not be Fable), max_retries 0.
"""
import hashlib
import json
import sys
import time
import datetime
from pathlib import Path

PACKET_SHA = "7ec90e0904149344a99f00fc322ec1ec8a5b5c747a82eec4653c825e6e2b05cb"
MODEL = "claude-fable-5-2"
MAX_TOKENS = 64000
FENCE = b"```claims"


def sha(b):
    return hashlib.sha256(b).hexdigest()


def extract(packet: Path):
    raw = packet.read_bytes()
    if sha(raw) != PACKET_SHA:
        raise SystemExit(f"STOP packet digest {sha(raw)} != {PACKET_SHA}")
    if raw.startswith(b"\xef\xbb\xbf"):
        raise SystemExit("STOP packet has a BOM")
    lines = raw.splitlines(keepends=True)
    idx = [i for i, ln in enumerate(lines) if ln.startswith(FENCE)]
    if len(idx) != 1:
        raise SystemExit(f"STOP expected one claims fence, found {len(idx)}")
    if not lines[0].startswith(b"# "):
        raise SystemExit("STOP first line is not the title")
    body = b"".join(lines[: idx[0]])
    return raw, body, (b"\r\n" in raw)


def api_key():
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
        v, _ = winreg.QueryValueEx(k, "ANTHROPIC_API_KEY")
    return v


def write_x(path: Path, data: bytes):
    with path.open("xb") as f:
        f.write(data)


def run(client, packet: Path, out: Path, mode: str):
    raw, body, crlf = extract(packet)
    text = body.decode("utf-8")
    out.mkdir(parents=True, exist_ok=True)
    params = dict(model=MODEL, max_tokens=MAX_TOKENS,
                  messages=[{"role": "user", "content": text}])
    write_x(out / "REQUEST_FABLE_THREE.txt", body)
    write_x(out / "REQUEST_FABLE_THREE.params.json",
            json.dumps(params, ensure_ascii=False, indent=1).encode("utf-8"))
    meta = dict(mode=mode, model=MODEL, max_tokens=MAX_TOKENS, packet_sha256=sha(raw),
                request_body_sha256=sha(body), request_body_bytes=len(body), packet_crlf=crlf,
                params_sha256=sha((out / "REQUEST_FABLE_THREE.params.json").read_bytes()),
                thinking="omitted (default adaptive)", effort="omitted (default high)",
                system=None, fallbacks=None, max_retries=0,
                started_local=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec="seconds"))
    t0 = time.time()
    try:
        with client.messages.stream(**params) as stream:
            msg = stream.get_final_message()
    except Exception as e:  # record and stop; no retry
        meta.update(elapsed_s=round(time.time() - t0, 1), error_type=type(e).__name__, error=str(e)[:2000],
                    result="ERROR")
        write_x(out / "META_FABLE_THREE.json", json.dumps(meta, ensure_ascii=False, indent=1).encode("utf-8"))
        print("RESULT ERROR", type(e).__name__, str(e)[:300])
        return 3
    elapsed = round(time.time() - t0, 1)
    dump = msg.model_dump(mode="json") if hasattr(msg, "model_dump") else msg
    write_x(out / "RESPONSE_FABLE_THREE.raw.json", json.dumps(dump, ensure_ascii=False, indent=1).encode("utf-8"))
    answer = "".join(b.get("text", "") for b in dump["content"] if b.get("type") == "text")
    write_x(out / "RESPONSE_FABLE_THREE.md", answer.encode("utf-8"))
    kinds = {}
    for b in dump["content"]:
        kinds[b.get("type")] = kinds.get(b.get("type"), 0) + 1
    meta.update(elapsed_s=elapsed, message_id=dump.get("id"), response_model=dump.get("model"),
                stop_reason=dump.get("stop_reason"), stop_details=dump.get("stop_details"),
                usage=dump.get("usage"), content_block_types=kinds,
                answer_chars=len(answer), answer_words_whitespace=len(answer.split()),
                response_md_sha256=sha(answer.encode("utf-8")),
                response_raw_sha256=sha((out / "RESPONSE_FABLE_THREE.raw.json").read_bytes()),
                result="OK" if dump.get("stop_reason") == "end_turn" and dump.get("model") == MODEL and answer.strip() else "INCOMPLETE")
    write_x(out / "META_FABLE_THREE.json", json.dumps(meta, ensure_ascii=False, indent=1).encode("utf-8"))
    print("RESULT", meta["result"], "stop", meta["stop_reason"], "elapsed", elapsed, "usage", json.dumps(meta["usage"]))
    return 0 if meta["result"] == "OK" else 4


class _FakeStream:
    def __init__(self, case, params):
        self.case, self.params = case, params

    def __enter__(self):
        if self.case == "error":
            raise RuntimeError("fake 529 overloaded")
        return self

    def __exit__(self, *a):
        return False

    def get_final_message(self):
        stop = {"ok": "end_turn", "refusal": "refusal", "max_tokens": "max_tokens"}[self.case]
        content = [{"type": "thinking", "thinking": "", "signature": "sig"}]
        if self.case != "max_tokens":
            content.append({"type": "text", "text": "" if self.case == "refusal" else "fake answer 回答"})
        return {"id": "msg_fake", "model": MODEL, "stop_reason": stop,
                "stop_details": {"type": "refusal", "category": None} if stop == "refusal" else None,
                "usage": {"input_tokens": 1, "output_tokens": 2}, "content": content}


class FakeClient:
    def __init__(self, case):
        self.case, self.calls = case, []
        self.messages = self

    def stream(self, **params):
        self.calls.append(params)
        return _FakeStream(self.case, params)


def main():
    packet, out, flag = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
    sys.stdout.reconfigure(encoding="utf-8")
    if flag == "--mock":
        fake = FakeClient(sys.argv[4])
        rc = run(fake, packet, out, f"mock:{sys.argv[4]}")
        print("MOCK_CALLS", len(fake.calls), "KEYS", sorted(fake.calls[0]) if fake.calls else None)
        sys.exit(rc)
    if flag == "--send":
        import anthropic
        client = anthropic.Anthropic(api_key=api_key(), max_retries=0, timeout=1800.0)
        sys.exit(run(client, packet, out, f"send:anthropic {anthropic.__version__}"))
    raise SystemExit("unknown flag")


if __name__ == "__main__":
    main()
