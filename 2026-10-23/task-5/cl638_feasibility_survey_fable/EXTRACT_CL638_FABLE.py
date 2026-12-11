"""CL638-F: SEND_CL638_FABLE.py saved the raw response, then crashed on write_text(newline=) (old Python).
This writes the answer text and meta from the saved RESPONSE_CL638_FABLE_RAW.json; no API call."""
import hashlib, json
from pathlib import Path
OUT = Path(r"D:\Codex\2026-10-23\task-5\cl638_feasibility_survey_fable")
raw = json.loads((OUT / "RESPONSE_CL638_FABLE_RAW.json").read_text(encoding="utf-8"))
req = json.loads((OUT / "REQUEST_CL638_FABLE.json").read_text(encoding="utf-8"))
ans = "".join(b["text"] for b in raw["content"] if b["type"] == "text")
with open(OUT / "ANSWER_CL638_FABLE.md", "w", encoding="utf-8", newline="") as f:
    f.write(ans)
names = [l.split("===== FILE: ")[1].split(" =====")[0] for l in req["messages"][0]["content"].split("\n") if l.startswith("===== FILE: ")]
meta = {"attempts": 1, "attached": names, "stop_reason": raw["stop_reason"], "usage": raw["usage"],
        "answer_words": len(ans.split()), "note": "send script crashed after saving response; answer extracted by this script"}
(OUT / "META_CL638_FABLE.json").write_text(json.dumps(meta, indent=1), encoding="utf-8")
print(json.dumps(meta, indent=1))
