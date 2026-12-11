#!/bin/bash
# follow-up 1: same listing as snapshot.sh, written to NEW files (the earlier pre/post snapshots are not overwritten). $1 = pre|post
[ "$(hostname)" = autodl-container-cf62499659-e84c6e05 ] || { echo WRONG_HOST; exit 97; }
O=/root/autodl-tmp/autobot_prep_v1/snapshots; cd /root/autodl-tmp
[ -e $O/host48329_fu1_$1.tsv ] && { echo EXISTS; exit 1; }
nice -n 19 find autobot_cert_v1 neighbor_split_audit_v1 time_source_audit_v1 local_source_scope_audit_v3 data_expansion_audit_v1 wf_risk_cd_gpu_v3/inputs/maps -path data_expansion_audit_v1/new_data -prune -o \( -type f -o -type d -o -type l \) -printf "%p\t%y\t%s\t%T@\n" 2>/dev/null | LC_ALL=C sort > $O/host48329_fu1_$1.tsv
nice -n 19 find /root/miniconda3/envs/autobot_v1 -maxdepth 4 -printf "%p\t%y\t%s\t%T@\n" 2>/dev/null | LC_ALL=C sort > $O/host48329_env_fu1_$1.tsv
# the prep round's own earlier outputs (must stay byte-identical through the follow-up) and the smoke cache
(cd /root/autodl-tmp/autobot_prep_v1 && nice -n 19 find impl tests smoke compat item1 item2 item3 item5 logs/running_before.txt PROMPT.txt snapshot.sh -type f -not -path 'smoke/runs*' -print0 | LC_ALL=C sort -z | xargs -0 nice -n 19 sha256sum) > $O/prep_own_sha256_fu1_$1.txt
(cd /root/autodl-tmp/autobot_prep_v1 && nice -n 19 find smoke/runs smoke/runs_attempt1 smoke/runs_attempt2 item4 -type f -printf "%p\t%s\t%T@\n" | LC_ALL=C sort) > $O/prep_own_listing_fu1_$1.tsv
wc -l $O/*fu1_$1*
