"""Verification of a release file by the formal entry's own gate (wmo_gate.verify_release, frozen v4), before the start.
Reads the release, the signature record and the registered release (paths and digests only); no label.
usage (env.sh loaded): python -B verify_release.py V4_DIR RELEASE RELEASE_SHA CONFIG_SHA RUN_ROOT START_LINE_SHA"""
import sys
sys.path.insert(0, sys.argv[1])
import wmo_common as U  # noqa: E402
import wmo_gate as G  # noqa: E402
try:
    r = G.verify_release(*sys.argv[2:7])
except U.Refused as e:
    print('RELEASE REFUSED:', e)
    sys.exit(3)
print('RELEASE ACCEPTED, locators', len(r._locators))
