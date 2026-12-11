#!/bin/bash
# Decode the three base64 blocks in records/f1_243_console.txt into originals/<name> and check each against the sha256
# the server printed on its FILE line. usage: bash decode_f1.sh <exec_build dir>
set -u
E=$1; C=$E/records/f1_243_console.txt; O=$E/originals
mkdir -p "$O"
for n in enumerate_dev_anchors.py task_B_config.json build_c_bound_lists.py; do
  want=$(awk -v n="$n" '$1=="==" && $2=="FILE" && $3==n {print $5}' "$C")
  awk -v n="$n" '$1=="==" && $2=="FILE" {on=($3==n); next} on && $0=="-- BEGIN BASE64" {b=1; next} on && $0=="-- END BASE64" {b=0; on=0} b {print}' "$C" | base64 -d > "$O/$n"
  got=$(sha256sum "$O/$n" | cut -c1-64)
  [ "$got" = "$want" ] && echo "DECODE $n: sha MATCH $got" || echo "DECODE $n: sha MISMATCH got $got want $want"
done
