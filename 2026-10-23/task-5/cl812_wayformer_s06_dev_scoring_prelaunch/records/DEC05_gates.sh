set -eu
d=/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006/certificate_r7_a02
ls "$d/compare"
ls "$d/ledger" | head -15
for f in /tmp3/thsxw_wf/cl807/r4_scopefix_a03/records/production_{RANK,B10}.json "$d/access_check.json"; do basename "$f"; base64 -w0 "$f"; echo; done
