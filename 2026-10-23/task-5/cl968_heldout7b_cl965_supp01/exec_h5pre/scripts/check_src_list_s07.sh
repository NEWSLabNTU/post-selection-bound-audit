#!/bin/bash
# CL968 supplement 07: compare round 18's source-tree list digest (241, sorted with LC_ALL=C) with CL133's
# evidence/step2/src_sha256.txt re-sorted in C order by path (the CL133 file was written in another sort order).
# usage: bash check_src_list_s07.sh <src_sha256.txt> <r18 console>
set -u
F=$1; R=$2
echo "CL133 list: lines $(wc -l < "$F"); sha256 as stored $(sha256sum < "$F" | cut -c1-64)"
echo "CL133 list re-sorted (LC_ALL=C sort -k2): sha256 $(LC_ALL=C sort -k2 "$F" | sha256sum | cut -c1-64)"
echo "round 18: $(grep '^src lines' "$R")"
A=$(LC_ALL=C sort -k2 "$F" | sha256sum | cut -c1-64); B=$(grep '^src lines' "$R" | awk '{print $5}')
[ "$A" = "$B" ] && echo "SRC LIST VERDICT: SAME" || echo "SRC LIST VERDICT: DIFFERENT"
