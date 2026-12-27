#!/usr/bin/env bash
# Generates zero_n2_s06.py, noise_s06.py, noise_driver_s06.sh and the same for 08 from the seed-07 programs that ran on
# 12-12 (zero_n2_s07_133.py 8457db5a, noise_s07_133.py, noise_driver_r5.sh c27dca0e) by exact replacement of the seed's
# bindings only; every replacement must hit the stated number of times, and the diffs are printed for the record.
set -eu
T="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/mtr_133_gap_20261211/tools"; cd "$(dirname "$0")"
test "$(sha256sum < "$T/zero_n2_s07_133.py" | cut -d' ' -f1)" = 8457db5acce6e4bf2bc462c9af9ced00e10db458081036771d39665fe8779115
test "$(sha256sum < "$T/noise_driver_r5.sh" | cut -d' ' -f1)" = c27dca0eb68d1e2d4e6e87dd366ce69d3d2a00698f8f4c4e7954b88518e2bfe6
rep() { # file old new count
  c=$(grep -oF -- "$2" "$1" | wc -l); [ "$c" = "$4" ] || { echo "GEN_REFUSED $1: '$2' found $c times, expected $4"; exit 3; }
  awk -v o="$2" -v n="$3" '{r=""; s=$0; while ((i=index(s,o))>0) {r=r substr(s,1,i-1) n; s=substr(s,i+length(o))} print r s}' "$1" > "$1.new"; mv "$1.new" "$1"; }
make_seed() { # seed attempt run_sha ckpt_sha ckpt_name
  s=$1; z=zero_n2_s$s.py; n=noise_s$s.py; d=noise_driver_s$s.sh
  cp "$T/zero_n2_s07_133.py" $z; cp "$T/noise_s07_133.py" $n; cp "$T/noise_driver_r5.sh" $d
  rep $z 'b.SEED = 20261007' "b.SEED = 202610$s" 1
  rep $z 'cl829-mtr-womd-s20261007-a0008' "cl829-mtr-womd-s202610$s-$2" 1
  rep $z 'b.REGISTERED_IDENTITY = "cl829-mtr-womd-s20261007"' "b.REGISTERED_IDENTITY = \"cl829-mtr-womd-s202610$s\"" 1
  rep $z d9edd545fd9221aefc9dddcf1c26357ffecdb98706e9e92a9f910c15d998a56a "$3" 1
  rep $z 3886714c215205d82df8a4b611b4bb0212388291361c0106c95ad605ecb0513f "$4" 1
  rep $z 'epoch=040-bc707b8aed7014791.ckpt.replica' "$5" 1
  rep $z config_s07_a0008.json "config_s${s}_$2.json" 2
  rep $z 'for seed 07 on 133, compared bit for bit with the seed-07 formal ledger (139)' "for seed $s, compared bit for bit with the seed-$s formal ledger" 1
  rep $n zero_n2_s07_133 "zero_n2_s$s" 1
  rep $d PYTHONHASHSEED=20261007 "PYTHONHASHSEED=202610$s" 1
  rep $d tools/noise_s07_133.py "tools/noise_s$s.py" 2
  for p in "$T/zero_n2_s07_133.py $z" "$T/noise_s07_133.py $n" "$T/noise_driver_r5.sh $d"; do set -- $p; echo "== $2"; diff "$1" "$2" || true; done
  bash -n $d; }
make_seed 06 a0016 efdd98f83af87e7253b69a13630ef39fe98d30afc99f5137bb6b4b13d6fb9548 37d9a05ed8f5405be951cd0afd3c4fdd3b0aee9eb7f7b412c3d86d9562b487b9 'epoch=040-bc48603ed12b14ec1.ckpt.replica'
make_seed 08 a0004 b89c43346325a79f3722abbe6c8c5701104aea4a18188d5a80c0ff1f6c5bef5b 372280801a46eed81cde5e510be8a49da1ec0ef8799114e4146cd62e699751f6 'epoch=040-bc75ecbce4eb34e50.ckpt.replica'
echo GEN_SEEDS_OK; sha256sum zero_n2_s0*.py noise_s0*.py noise_driver_s0*.sh
