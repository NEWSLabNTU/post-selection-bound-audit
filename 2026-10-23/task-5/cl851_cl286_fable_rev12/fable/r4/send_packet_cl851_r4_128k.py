"""CL851 r4: send PACKET_CL851_REV12_CAPACITY_r4.md (title .. before the claims block) immediately followed by
APPENDIX_A_CL851_r2.md in full (bytes concatenated, no separator added: the packet head ends in a blank line), to Fable once.
Derived from send_packet_cl839.py (cf10936b); differs in packet digest, appendix append + digest check, output names, docstring.
The appendix is read from the packet's folder.

Usage:
  python -I send_packet_cl851_r4.py <packet> <out_dir> --send          one real call (no retries)
  python -I send_packet_cl851_r4.py <packet> <out_dir> --mock <case>   rehearsal with a fake client
Mock cases: ok, refusal, max_tokens, error.
Writes into <out_dir> (must not already contain any CL851 r4 output; files opened with mode 'x'):
  REQUEST_CL851_r4.txt (exact user-message bytes), REQUEST_CL851_r4.params.json, RESPONSE_CL851_r4.md (answer text),
  RESPONSE_CL851_r4.raw.json (full message dump), META_CL851_r4.json (digests, usage, timing, stop reason).
Model claude-fable-5-2, max_tokens 128000, streaming, thinking/effort omitted (API defaults: adaptive, high),
no system prompt, no fallbacks (a fallback model would not be Fable), max_retries 0.
"""
import hashlib
import json
import sys
import time
from pathlib import Path

PACKET_SHA = "d39614e69665ee70bcd81bebb10d2009f3c2fb587847c451b06c13c86d98bddc"
APPENDIX_NAME = "APPENDIX_A_CL851_r2.md"
APPENDIX_SHA = "dbb896438ae08a09e8153f3634bcece85623e434ff8fd71e5e90b2fbe7136a8f"
MODEL = "claude-fable-5-2"
MAX_TOKENS = 128000  # raised from 64000 (send_packet_cl851_r4.py ab9f0c50): ~50k-token input, 64k output cap risks running out on thinking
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
    head = b"".join(lines[: idx[0]])
    if not head.endswith(b"\n\n"):
        raise SystemExit("STOP packet head does not end in a blank line")
    appendix = (packet.parent / APPENDIX_NAME).read_bytes()
    if sha(appendix) != APPENDIX_SHA:
        raise SystemExit(f"STOP appendix digest {sha(appendix)} != {APPENDIX_SHA}")
    if appendix.startswith(b"\xef\xbb\xbf") or b"\r\n" in appendix:
        raise SystemExit("STOP appendix has a BOM or CRLF")
    body = head + appendix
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
    write_x(out / "REQUEST_CL851_r4.txt", body)
    write_x(out / "REQUEST_CL851_r4.params.json",
            json.dumps(params, ensure_ascii=False, indent=1).encode("utf-8"))
    meta = dict(mode=mode, model=MODEL, max_tokens=MAX_TOKENS, packet_sha256=sha(raw), appendix_sha256=APPENDIX_SHA,
                request_body_sha256=sha(body), request_body_bytes=len(body), packet_crlf=crlf,
                params_sha256=sha((out / "REQUEST_CL851_r4.params.json").read_bytes()),
                thinking="omitted (default adaptive)", effort="omitted (default high)",
                system=None, fallbacks=None, max_retries=0,
                started_local=time.strftime("%Y-%m-%dT%H:%M:%S%z"))
    t0 = time.time()
    try:
        with client.messages.stream(**params) as stream:
            msg = stream.get_final_message()
    except Exception as e:  # record and stop; no retry
        meta.update(elapsed_s=round(time.time() - t0, 1), error_type=type(e).__name__, error=str(e)[:2000],
                    result="ERROR")
        write_x(out / "META_CL851_r4.json", json.dumps(meta, ensure_ascii=False, indent=1).encode("utf-8"))
        print("RESULT ERROR", type(e).__name__, str(e)[:300])
        return 3
    elapsed = round(time.time() - t0, 1)
    dump = msg.model_dump(mode="json") if hasattr(msg, "model_dump") else msg
    write_x(out / "RESPONSE_CL851_r4.raw.json", json.dumps(dump, ensure_ascii=False, indent=1).encode("utf-8"))
    answer = "".join(b.get("text", "") for b in dump["content"] if b.get("type") == "text")
    write_x(out / "RESPONSE_CL851_r4.md", answer.encode("utf-8"))
    kinds = {}
    for b in dump["content"]:
        kinds[b.get("type")] = kinds.get(b.get("type"), 0) + 1
    meta.update(elapsed_s=elapsed, message_id=dump.get("id"), response_model=dump.get("model"),
                stop_reason=dump.get("stop_reason"), stop_details=dump.get("stop_details"),
                usage=dump.get("usage"), content_block_types=kinds,
                answer_chars=len(answer), answer_words_whitespace=len(answer.split()),
                response_md_sha256=sha(answer.encode("utf-8")),
                response_raw_sha256=sha((out / "RESPONSE_CL851_r4.raw.json").read_bytes()),
                result="OK" if dump.get("stop_reason") == "end_turn" and answer.strip() else "INCOMPLETE")
    write_x(out / "META_CL851_r4.json", json.dumps(meta, ensure_ascii=False, indent=1).encode("utf-8"))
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
