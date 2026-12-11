# -*- coding: utf-8 -*-
"""Write the user's U confirmation record (u_approval_check_v2 CONFIRMATION_KEYS), canonical bytes, new file only, then
check it with the REAL u_approval_check_v2 against the compute_u_v4 output and the amendment excerpt. Prints the record
SHA. The user's words are passed verbatim from a UTF-8 file (no retyping).
usage: python -I -B write_u_confirmation.py <compute_u output.json> <user words .txt (UTF-8)> <confirmed_at_utc Z> <out.json (new)>
"""
import hashlib, json, sys
from pathlib import Path
STEP2 = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(STEP2.parent / "POST_20261110_FORMAL_CHAIN_V1"), str(STEP2)]
import s2_paths_v1
s2_paths_v1.setup()
import u_approval_check_v2 as uac
from formal_data_boundary_v3 import canonical

u_path, words_path, at, out = sys.argv[1:5]
u_raw = Path(u_path).read_bytes()
u = json.loads(u_raw)
words = Path(words_path).read_bytes().decode("utf-8")  # kept verbatim (CODEX_REVIEW_ATTEMPT29 NB5); strip() only tests non-emptiness
if not words.strip():
    raise SystemExit("the user words file is empty")
record = {"user_words_verbatim": words, "confirmed_at_utc": at, "compute_u_sha256": hashlib.sha256(u_raw).hexdigest(),
          "selected_candidate": u["selected_candidate"], "U": u["U"]}
raw = canonical(record)
excerpt = (STEP2 / "AMENDMENT_V6_ENTRY_EXCERPT_V2.md").read_bytes()
approval = uac.check_u_approval(u_raw, raw, "Q", u["U"], excerpt)
with open(out, "xb") as handle:
    handle.write(raw)
print(json.dumps({"confirmation": out, "sha256": hashlib.sha256(raw).hexdigest(), "U": approval["U"],
                  "selected_candidate": approval["selected_candidate"]}, ensure_ascii=False))
