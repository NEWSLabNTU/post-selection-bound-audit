"""Read raw Windows versus POSIX path operands, then run the unchanged builder."""
import json
from pathlib import PurePosixPath

import build_live_requests_r4b as build


def main():
    live = build.live
    event = json.loads((build.LOG / "stdout.txt").read_bytes().splitlines()[1])
    field = event["value"]["root"]
    windows = str(live.ROOT)
    posix = live.ROOT.as_posix()
    print(json.dumps({"observed_241_root": field, "local_str": windows, "local_as_posix": posix,
                      "root_before_and_after": [field == windows, field == posix]}, sort_keys=True), flush=True)
    if posix != field:
        raise ValueError("241 root differs even under POSIX path rules")
    live.ROOT = PurePosixPath(posix)
    live.SUP = live.ROOT / "control/supervise_private_scope.py"
    build.main()


if __name__ == "__main__":
    main()
