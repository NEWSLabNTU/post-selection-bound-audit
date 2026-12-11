"""CL310 round 22: one Fable 5.2 call per DISPATCH_FABLE52_API_ROUND22.md.

Key is read from HKCU\\Environment\\ANTHROPIC_API_KEY and never printed or written.
"""
import hashlib
import json
import os
import sys
import time
import traceback
import winreg
from datetime import datetime, timezone

import anthropic

BASE = r"D:\Codex\2026-10-23\task-5\cl310_external_view_round22"
PACKET = os.path.join(BASE, "PACKET_ROUND22_v1.md")
PACKET_SHA = "c5e07d9ea84e61587feeee0c3e56d4dbc140f898d419cfcb11e99b26bad04ee6"
OUT = os.path.join(BASE, "response_fable52")
MODEL = "claude-fable-5-2"
MAX_TOKENS = 64000
LEAD = ("Please answer the two questions of the following packet, in order, in the format "
        "of its section 5. Commit to one choice per question. The packet contains no "
        "preference of the authors; reason from the facts.")


def get_key():
    with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as k:
        val, _ = winreg.QueryValueEx(k, "ANTHROPIC_API_KEY")
    if not val:
        raise SystemExit("ANTHROPIC_API_KEY not set in HKCU\\Environment")
    return val


def main():
    raw = open(PACKET, "rb").read()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != PACKET_SHA:
        raise SystemExit(f"packet SHA mismatch: {sha}")
    packet_text = raw.decode("utf-8")
    user_text = LEAD + "\n\n" + packet_text
    user_sha = hashlib.sha256(user_text.encode("utf-8")).hexdigest()

    os.makedirs(OUT, exist_ok=True)
    client = anthropic.Anthropic(api_key=get_key(), max_retries=0, timeout=3600.0)

    attempts = []
    msg = None
    for attempt in (1, 2):  # brief: retry once on error
        t0 = time.time()
        start_iso = datetime.now(timezone.utc).isoformat()
        try:
            with client.messages.stream(
                model=MODEL,
                max_tokens=MAX_TOKENS,
                messages=[{"role": "user", "content": user_text}],
            ) as stream:
                msg = stream.get_final_message()
            attempts.append({"attempt": attempt, "start_utc": start_iso,
                             "end_utc": datetime.now(timezone.utc).isoformat(),
                             "duration_s": round(time.time() - t0, 3), "error": None})
            break
        except Exception as e:  # noqa: BLE001
            err = f"{type(e).__name__}: {e}"
            attempts.append({"attempt": attempt, "start_utc": start_iso,
                             "end_utc": datetime.now(timezone.utc).isoformat(),
                             "duration_s": round(time.time() - t0, 3), "error": err})
            print(f"attempt {attempt} failed: {err}", flush=True)
            traceback.print_exc()
    if msg is None:
        with open(os.path.join(OUT, "ERROR_ATTEMPTS.json"), "w", encoding="utf-8") as f:
            json.dump(attempts, f, indent=2)
        raise SystemExit("both attempts failed")

    text = "".join(b.text for b in msg.content if b.type == "text")
    block_types = [b.type for b in msg.content]

    with open(os.path.join(OUT, "raw_response.json"), "w", encoding="utf-8", newline="\n") as f:
        f.write(msg.model_dump_json(indent=2))
    if text:
        with open(os.path.join(OUT, "RESPONSE_ROUND22.md"), "w", encoding="utf-8", newline="") as f:
            f.write(text)

    usage = msg.usage.model_dump() if msg.usage else {}
    meta = {
        "model_requested": MODEL,
        "model_returned": msg.model,
        "message_id": msg.id,
        "stop_reason": msg.stop_reason,
        "stop_details": json.loads(msg.model_dump_json()).get("stop_details"),
        "usage": usage,
        "content_block_types": block_types,
        "answer_chars": len(text),
        "answer_words": len(text.split()),
        "request": {
            "max_tokens": MAX_TOKENS,
            "streaming": True,
            "system_prompt": None,
            "tools": None,
            "temperature": "default (not sent)",
            "thinking": "not sent (model default)",
            "packet_sha256": sha,
            "user_message_sha256_utf8": user_sha,
            "user_message_chars": len(user_text),
        },
        "attempts": attempts,
        "request_time_utc": attempts[-1]["start_utc"],
        "duration_s": attempts[-1]["duration_s"],
        "sdk": f"anthropic-python {anthropic.__version__}",
        "python": sys.version.split()[0],
    }
    with open(os.path.join(OUT, "META.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(meta, f, indent=2, ensure_ascii=False, default=str)

    print(json.dumps({k: meta[k] for k in ("model_returned", "stop_reason", "usage",
                                            "answer_words", "duration_s")}, default=str))


if __name__ == "__main__":
    main()
