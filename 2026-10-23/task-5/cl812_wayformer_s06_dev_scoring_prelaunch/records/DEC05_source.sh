set -eu
d=/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_20261006/certificate_r7_a02
ls -1 "$d"
sha256sum "$d/ledger/INDEX.json" "$d/access_check.json" /tmp3/thsxw_wf/cl807/r4_scopefix_a03/records/production_{RANK,B10}.json
du -sb "$d/ledger"
