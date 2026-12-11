# -*- coding: utf-8 -*-
"""Write a rerun-chain review package as one prompt file for a review the user relays to Codex (no network).

User, 2026-11-13T00:13Z: "如果需要复审的话由我发给codex". The prompt is the same text send_rerun_review_v1.py sends
(ARIS experiment-bridge Phase 2.5 verbatim, the same file blocks and redaction, the same context slot), so a relayed
review sees exactly what an API review would. Writes a new exclusive CODEX_REVIEW_ATTEMPT<k>/ with INPUT.txt and
REQUEST_RECORD.json (every file and its SHA-256); the reviewer writes RESPONSE_TEXT.md there. Nothing is sent.
usage: python -I -B relay_review_input_v1.py <package folder>
"""
from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import send_rerun_review_v1 as api  # noqa: E402  (template, block builder and hash only; main() is not called)


def main(argv):
    if len(argv) != 1:
        raise SystemExit(__doc__)
    package = HERE / argv[0]
    spec = json.loads((package / "PACKAGE.json").read_bytes())
    manifest = {}
    text = api.PHASE_25.format(plan=api.block(spec["plan"], manifest), method=api.block(spec["method"], manifest),
                               implementation=api.block(spec["implementation"], manifest), context=spec["context"])
    attempt = 1
    while (HERE / ("CODEX_REVIEW_ATTEMPT%d" % attempt)).exists():
        attempt += 1
    out = HERE / ("CODEX_REVIEW_ATTEMPT%d" % attempt)
    out.mkdir()
    record = {"reviewer": "Codex, relayed by the user (model as Codex reports it in its reply)",
              "reviewer_family": "cross-family (OpenAI Codex), relayed by the user",
              "prompt": "ARIS experiment-bridge Phase 2.5 verbatim, template slots filled", "package": argv[0],
              "input_characters": len(text), "input_sha256": api.sha(text.encode("utf-8")), "files": manifest,
              "created_at_utc": datetime.now(timezone.utc).isoformat()}
    with (out / "INPUT.txt").open("xb") as handle:
        handle.write(text.encode("utf-8"))
    with (out / "REQUEST_RECORD.json").open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(record, indent=1, sort_keys=True) + "\n")
    print(json.dumps({"attempt": str(out), "input_sha256": record["input_sha256"], "files": len(manifest),
                      "input_characters": len(text)}, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
