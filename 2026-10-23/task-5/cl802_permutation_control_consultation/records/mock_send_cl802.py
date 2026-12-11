#!/usr/bin/env python3
"""CL802 rehearsal only: run a COPY of send_packet_cl802.py in 'send' mode with a fake winreg and a fake urlopen.
Nothing leaves the machine and no real key is read. Writes captured_request.json beside the copy.
usage: python -I -B mock_send_cl802.py <copy_of_send_script>"""
import io, json, runpy, sys, types
from pathlib import Path
import urllib.request

script = Path(sys.argv[1]).resolve()
FAKE_KEY = "fake-key-for-rehearsal-0000"
fake = types.ModuleType("winreg")
fake.HKEY_CURRENT_USER = object()


class _Key:
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


fake.OpenKey = lambda root, sub: _Key()
fake.QueryValueEx = lambda key, name: (FAKE_KEY, 1) if name == "ANTHROPIC_API_KEY" else (_ for _ in ()).throw(KeyError(name))
sys.modules["winreg"] = fake
CANNED = {"id": "msg_rehearsal", "type": "message", "role": "assistant", "model": "claude-fable-5-2",
          "stop_reason": "end_turn", "usage": {"input_tokens": 1, "output_tokens": 2},
          "content": [{"type": "thinking", "thinking": "", "signature": "sig"},
                      {"type": "text", "text": "Rehearsal answer, part one — ünïcode 置换."},
                      {"type": "text", "text": "Part two.\nLast line."}]}


class _Resp(io.BytesIO):
    def __enter__(self):
        return self

    def __exit__(self, *a):
        return False


def fake_urlopen(req, timeout=None):
    (script.parent / "captured_request.json").write_text(json.dumps(dict(
        url=req.full_url, method=req.get_method(), timeout=timeout,
        headers={k.lower(): v for k, v in req.header_items()}, body=json.loads(req.data))), encoding="utf-8")
    return _Resp(json.dumps(CANNED).encode("utf-8"))


urllib.request.urlopen = fake_urlopen
sys.argv = [str(script), "send"]
runpy.run_path(str(script), run_name="__main__")
