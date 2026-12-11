#!/usr/bin/env python3
"""CL720 r2: send_packet_cl720_stream.py (1a5b9232) with the packet name, its pinned digest, the review file name and the usage line changed for packet r2; nothing else.

Earlier header: CL720 variant of send_packet_cl713_stream.py (5df3de0b): the user message is the supplement packet followed by the
earlier packet r7, each pinned by digest; names of the packet, review file and usage changed; nothing else.

Original header: CL689 r4, streaming variant of send_packet_cl689_r4.py (62ea749a), saved under a new name per supplement 01 section 2.

Reason: the original sends one non-streaming request with a 900 s timeout; earlier calls to this model took up to ~560 s and
returned up to ~53k output tokens, so a long answer or an idle connection dropped by the network could spend the single call with
no answer (REPORT_CL689_PRESEND.md section 5). Here the request streams; the read timeout (600 s) applies between bytes, not to
the whole call, and the raw event stream is written to disk as it arrives.

Unchanged properties: same packet and pinned digest; same review file and the same "exactly one VERDICT: CLEAN" rule; same model,
max_tokens, output_config, reserve formula and cap; no tools; refuses when any output of an earlier send exists, so at most one
call; the answer file is the text blocks joined by newlines, exactly as the original wrote it from the response JSON.
Outputs beside this file: fable.reserved, fable_response.json (the message rebuilt from the stream in the non-streaming shape),
fable_response.md; plus records/fable_stream_raw.sse (raw bytes of the stream).
usage: send_packet_cl720_r2_stream.py check | send
"""
import hashlib, json, sys, urllib.request
from pathlib import Path

here = Path(__file__).resolve().parent
PACKET = here / "PACKET_ZERO_LEVEL_SEEDS_r2.md"
PIN = "e31dd951def828d88217918f76b4703eda73cb6ad2e77ea053e537da3260efbd"
PACKET_R7 = here.parent / "cl703_planted_signal_consultation" / "PACKET_PLANTED_SIGNAL_r7.md"
PIN_R7 = "370026df03168abafa80c4ec28bdbd2db6a45dd48020e7a124c04246bb5be329"
JOIN = b"\n\n===== EARLIER PACKET r7 (unchanged, to be read with the supplement above) =====\n\n"
REVIEW = here / "PRE_SEND_REVIEW_CL720_r2.md"
MAX_TOKENS = 64000
CAP_USD = 4.0
OUTS = [here / "fable.reserved", here / "fable_response.json", here / "fable_response.md", here / "records" / "fable_stream_raw.sse"]


def gates():
    raw = PACKET.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == PIN, "packet digest differs from the pinned one"
    raw7 = PACKET_R7.read_bytes()
    assert hashlib.sha256(raw7).hexdigest() == PIN_R7, "packet r7 digest differs from the pinned one"
    raw = raw + JOIN + raw7
    review = REVIEW.read_text(encoding="utf-8")
    verdicts = [l.strip() for l in review.splitlines() if l.strip().startswith("VERDICT:")]
    assert verdicts == ["VERDICT: CLEAN"], f"pre-send review verdict is {verdicts}"
    # same conservative bound as the original: bytes as input tokens plus framing, full output allowance
    reserve = (len(raw) + 8192) * 8e-6 + MAX_TOKENS * 40e-6
    print(f"packet_bytes={len(raw)} reserve_usd={reserve:.4f} cap_usd={CAP_USD}")
    assert reserve <= CAP_USD
    assert not any(p.exists() for p in OUTS), "an output of an earlier send exists"
    return raw, reserve


def assemble(events):
    """Rebuild the non-streaming message from parsed SSE events [(event, data_dict), ...]."""
    message, blocks = None, {}
    for event, data in events:
        kind = data.get("type", event)
        if kind == "message_start":
            message = dict(data["message"])
            message["content"] = []
        elif kind == "content_block_start":
            blocks[data["index"]] = dict(data["content_block"])
        elif kind == "content_block_delta":
            delta, block = data["delta"], blocks[data["index"]]
            if delta["type"] == "text_delta":
                block["text"] = block.get("text", "") + delta["text"]
            elif delta["type"] == "thinking_delta":
                block["thinking"] = block.get("thinking", "") + delta["thinking"]
            elif delta["type"] == "signature_delta":
                block["signature"] = block.get("signature", "") + delta["signature"]
            else:
                block.setdefault("unhandled_deltas", []).append(delta)
        elif kind == "message_delta":
            message.update({k: v for k, v in data.get("delta", {}).items()})
            message["usage"] = dict(message.get("usage", {}), **data.get("usage", {}))
        elif kind == "error":
            raise RuntimeError("stream error event: %s" % json.dumps(data))
    message["content"] = [blocks[i] for i in sorted(blocks)]
    return message


def parse_sse(lines):
    """lines: iterable of decoded lines without newline. Returns [(event, data_dict), ...] (pings kept)."""
    events, name, data = [], None, []
    for line in lines:
        if line == "":
            if data:
                events.append((name, json.loads("\n".join(data))))
            name, data = None, []
        elif line.startswith("event:"):
            name = line[6:].strip()
        elif line.startswith("data:"):
            data.append(line[5:].lstrip())
    if data:
        events.append((name, json.loads("\n".join(data))))
    return events


def answer_text(message):
    return "\n".join(b["text"] for b in message["content"] if b["type"] == "text")


def main(action):
    assert action in ("check", "send")
    raw, reserve = gates()
    if action == "check":
        print("CHECK_OK nothing sent"); return
    import winreg
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as registry:
        key = winreg.QueryValueEx(registry, "ANTHROPIC_API_KEY")[0]
    body = json.dumps(dict(model="claude-fable-5-2", max_tokens=MAX_TOKENS, output_config={"effort": "high"}, stream=True,
                           messages=[{"role": "user", "content": raw.decode("utf-8")}])).encode()
    req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=body,
                                 headers={"x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    OUTS[3].parent.mkdir(exist_ok=True)
    with OUTS[0].open("x") as fp:
        fp.write(str(reserve))
    lines = []
    with OUTS[3].open("xb") as rawfile, urllib.request.urlopen(req, timeout=600) as resp:
        while True:
            chunk = resp.readline()
            if not chunk:
                break
            rawfile.write(chunk)
            rawfile.flush()
            lines.append(chunk.decode("utf-8").rstrip("\r\n"))
    message = assemble(parse_sse(lines))
    OUTS[1].write_bytes(json.dumps(message, ensure_ascii=False).encode("utf-8"))
    OUTS[2].write_bytes(answer_text(message).encode("utf-8"))
    print(message["model"], message.get("stop_reason"), message.get("usage"))


if __name__ == "__main__":
    main(sys.argv[1])
