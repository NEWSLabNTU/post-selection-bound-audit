#!/usr/bin/env bash
set -eu
nvidia-smi
date -Is
base=/home/thsxw/cl788
cd "$base/wayformer_nuplan_policy31_runtime_cl1015"
out="$base/wayformer_nuplan_policy31_formal_20261211_a01"
run="$base/wayformer_nuplan_policy31_convert_cl1015_a01"
test ! -e "$out" && test ! -e "$run"
sha256sum -c <<'SUM'
551b5d0f3d986909dcd280b40556054f8ac37ebdd20693f1bd990da21bad5a9a  CL1012_RUNTIME.tar.gz
d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0  inputs/FORMAL_PROFILE_CANDIDATE.json
cff8604498bb01559b51e817b2278914335e5b619a12c2674a655e51582ca208  inputs/AUTHORITY_CL1015_WF31_CONVERT.json
88fb7a407bebcd7309fea975af03fb2a579032a8417bf617296f5c695a5fa964  inputs/ACCESS_SNAPSHOT_CL1015_CONVERT.bin
SUM
tar --keep-old-files -xzf CL1012_RUNTIME.tar.gz
sha256sum -c <<'SUM'
cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49  RUNTIME_SHA256.txt
cdfc2013ceed5eb3828603926de3958cd6b13aa0c0a24c2af9964cbac8ba2d60  policy31/cl1012_r1/wrap_convert_241_r2.sh
SUM
exec /usr/bin/bash policy31/cl1012_r1/wrap_convert_241_r2.sh \
 --profile "$PWD/inputs/FORMAL_PROFILE_CANDIDATE.json" --profile-sha256 d576452a7cad5de61ebfc5860a0052b1716a1d1ff23ca68f2887d0f72aba1cd0 \
 --authority "$PWD/inputs/AUTHORITY_CL1015_WF31_CONVERT.json" --authority-sha256 cff8604498bb01559b51e817b2278914335e5b619a12c2674a655e51582ca208 \
 --manifest-sha256 cc34e4ca16b3ea9b755c0e984a3ebef39e549cbb876c2f433d938adf18ebef49 \
 --pc-log "$PWD/inputs/ACCESS_SNAPSHOT_CL1015_CONVERT.bin" --log-sha256 88fb7a407bebcd7309fea975af03fb2a579032a8417bf617296f5c695a5fa964 \
 --run-dir "$run"
