#!/bin/bash
# CL992-S3 phase B preparation, 142 read-only probe 2: copies of the bound UniTraj dataset files, the two YAML files and
# the s20261008 baseline config, for the S6 key-set derivation and the P5 producer rehearsal on the PC.
# Reads: /home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch (seven named files), /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json.
# Writes nothing.
set -u
export LC_ALL=C
date '+%F %T %z'
R=/home/thsxw/cl464/src/UniTraj_dea7c744_worker_patch
F="unitraj/datasets/base_dataset.py unitraj/datasets/wayformer_dataset.py unitraj/datasets/common_utils.py unitraj/datasets/types.py unitraj/configs/config.yaml unitraj/configs/method/wayformer.yaml"
( cd "$R" && sha256sum $F && ls -la unitraj/datasets | grep -Eiv 'truth|sealed|confirmation|judgement' )
sha256sum /tmp3/thsxw_wf/formal_v3_2/configs/formal-s20261008-v1.json
echo "=== tar.b64 begin"
tar -cf - -C "$R" $F -C /tmp3/thsxw_wf/formal_v3_2/configs formal-s20261008-v1.json | base64 -w 0
echo
echo "=== tar.b64 end"
date '+%F %T %z'
