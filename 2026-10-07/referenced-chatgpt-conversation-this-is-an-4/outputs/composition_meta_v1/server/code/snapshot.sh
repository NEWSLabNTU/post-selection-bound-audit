#!/bin/bash
# composition_meta_v1: file list + size + mtime snapshot of the pre-existing directories this round reads.
# Never lists data_expansion_audit_v1/new_data/sealed_confirmation.
# usage: snapshot.sh <out.tsv>
set -e
B=/root/autodl-tmp
{
  find $B/data_size_learning_curve_v1 -printf '%p\t%s\t%T@\n'
  find $B/data_expansion_audit_v1 -path $B/data_expansion_audit_v1/new_data/sealed_confirmation -prune -o -printf '%p\t%s\t%T@\n'
  for d in h_inventory_v1 h_precount_v1 h_precount_v2 time_source_audit_v1 neighbor_split_audit_v1; do find $B/$d -printf '%p\t%s\t%T@\n'; done
  for f in $B/confirmation_assets_v1/projects/skillformer/Wayformer/utils.py $B/selector_selection_conditioned_v1/direct_wayformer/Wayformer/utils.py; do find $f -printf '%p\t%s\t%T@\n'; done
} | LC_ALL=C sort > "$1"
wc -l "$1"
