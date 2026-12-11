"""Print metadata for the known second scope event in the original scan snapshot."""

import json
from pathlib import Path
import sys


SNAPSHOT_BYTES = 2953430
SELECTOR = "Each row identifies|quantity table contains|propriate diagnostic for|Count excluded scenes|129"


def main(path):
    n = 0
    with path.open("rb") as source:
        while source.tell() < SNAPSHOT_BYTES:
            raw = source.readline(SNAPSHOT_BYTES - source.tell())
            if not raw:
                break
            n += 1
            row = json.loads(raw)
            if row.get("type") != "response_item":
                continue
            payload = row.get("payload", {})
            if payload.get("type") not in ("custom_tool_call", "function_call"):
                continue
            call = payload.get("input", payload.get("arguments", ""))
            if not isinstance(call, str) or "tools.exec_command(" not in call or SELECTOR not in call:
                continue
            print(f"transcript_line={n} tool={payload.get('name')} kind={payload.get('type')}")
            print(f"original_anchor_present={'^' + SELECTOR in call}")
            print(f"unanchored_selector_present={SELECTOR in call}")
            print(f"search_invocation_present={'rg -n ' in call}")
        print(f"snapshot_bytes_observed={source.tell()} expected={SNAPSHOT_BYTES}")


if __name__ == "__main__":
    main(Path(sys.argv[1]))
