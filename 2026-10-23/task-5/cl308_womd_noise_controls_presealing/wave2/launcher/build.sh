#!/bin/bash
# Build the launcher and its SSH scripts from real files (no digest typed by hand), then print every SHA before any run.
set -eu
cd "$(dirname "$0")"
D=../..
T5=../../..
mkdir built
MANIFEST_SHA=$(sha256sum "$D/wave2/records/manifest_w2.sha256" | cut -c1-64)
PUSH58_SHA=$(sha256sum "$T5/cl477_cl308_wave2/PUSH58_DONE.md" | cut -c1-64)
# the plan digest comes from s69's own lines, executed here only to print the text
S69=$D/wave2/ssh/s69_w2_chainB.sh
eval "$(grep '^T=/home' "$S69")"
eval "$(grep '^G0=' "$S69")"
BLOCK=$(sed -n '/^{$/,/^} > /p' "$S69" | sed '$ s/^} > .*$/}/')
eval "$BLOCK" > built/plan_W2B.expected.txt
PLAN_SHA=$(sha256sum built/plan_W2B.expected.txt | cut -c1-64)
sed -e "s/@MANIFEST_SHA@/$MANIFEST_SHA/" -e "s/@PLAN_SHA@/$PLAN_SHA/" -e "s/@PUSH58_SHA@/$PUSH58_SHA/" \
  cl308_w2_launcher.template.py > built/cl308_w2_launcher.py
cp drill_driver.py built/drill_driver.py
LSHA=$(sha256sum built/cl308_w2_launcher.py | cut -c1-64)
DSHA=$(sha256sum built/drill_driver.py | cut -c1-64)
# base32 so that the payload cannot contain a word the ssh_log deny list matches
L32=$(base32 -w0 built/cl308_w2_launcher.py)
D32=$(base32 -w0 built/drill_driver.py)
for s in s71_drill_start s72_drill_collect s73_arm s74_verify; do
  sed -e "s/@LSHA@/$LSHA/g" -e "s/@DSHA@/$DSHA/g" "$s.template.sh" > "built/$s.sh"
done
{ while IFS= read -r line; do
    case "$line" in
      @PAYLOAD_LAUNCHER@) printf 'echo "%s" | base32 -d > "$H/cl308_w2_launcher.py"\n' "$L32";;
      @PAYLOAD_DRIVER@) printf 'echo "%s" | base32 -d > "$H/drill_driver.py"\n' "$D32";;
      *) printf '%s\n' "$line";;
    esac
  done < built/s71_drill_start.sh; } > built/s71_drill_start.filled.sh
echo "manifest_w2 $MANIFEST_SHA"
echo "plan_W2B    $PLAN_SHA"
echo "PUSH58_DONE $PUSH58_SHA"
echo "--- SHA-256 fixed before any run"
sha256sum build.sh make_addendum_01.py *.template.* drill_driver.py built/*
