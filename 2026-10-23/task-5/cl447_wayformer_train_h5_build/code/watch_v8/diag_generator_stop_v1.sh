#!/usr/bin/env bash
# CL447 watch v8: raw values behind the generator's refusal.  Judges nothing; changes nothing.  Run in the cl447 directory.
echo "## lines of the source that hold the guarded string"
grep -n -F 'records/watch_v8/pins.sha256' code/watch_v8/test_release_v3.py
echo "## the files the generator would have written"
for f in check_receipts_v2.py check_start_v5.py steps_v8_v2.sh release_v8_v3.py RUNBOOK_v3.md test_release_v4.py; do
  if [ -e "code/watch_v8/$f" ]; then echo "present $f"; else echo "absent $f"; fi
done
echo "## SHA-256"
sha256sum code/watch_v8/make_package_v3.py code/watch_v8/test_release_v3.py
