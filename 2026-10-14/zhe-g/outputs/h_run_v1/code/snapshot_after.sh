#!/bin/bash
# h_run_v1 step 8: after-snapshots of every existing directory that was read or imported from, and comparison
# with the before-snapshots (same commands, same sort). Metadata only: type, size, mtime, path.
set -u
R=/root/autodl-tmp/h_run_v1; B=/root/autodl-tmp; T="$(printf '\t')"; A=$R/snapshots/after; O=$R/snapshots/compare.txt
mkdir "$A" || exit 2
snap(){ find "$1" -printf "%y\t%s\t%T@\t%p\n" | LC_ALL=C sort -t "$T" -k4 > "$A/$2.tsv"; }
snap1(){ find "$1" -maxdepth 1 -printf "%y\t%s\t%T@\t%p\n" | LC_ALL=C sort -t "$T" -k4 > "$A/$2.depth1.tsv"; if [ -d "$1/__pycache__" ]; then find "$1/__pycache__" -printf "%y\t%s\t%T@\t%p\n" | LC_ALL=C sort -t "$T" -k4 >> "$A/$2.depth1.tsv"; fi; }
for d in data_size_learning_curve_v1 h_precount_v1 h_precount_v2 h_inventory_v1 lc_supplement_v1 swap_gap_diagnostic_v1; do snap $B/$d $d; done
snap $B/selector_selection_conditioned_v1/dev_vendor selector_selection_conditioned_v1__dev_vendor
snap $B/selector_selection_conditioned_v1/direct_wayformer selector_selection_conditioned_v1__direct_wayformer
snap $B/confirmation_assets_v1/projects/skillformer confirmation_assets_v1__projects__skillformer
snap $B/confirmation_assets_v1/nuplan-devkit confirmation_assets_v1__nuplan-devkit
snap $B/new_log_seed_workspace_v1/received/checkpoints new_log_seed_workspace_v1__received__checkpoints
snap $B/envs envs
snap1 $B/selector_selection_conditioned_v1 selector_selection_conditioned_v1
snap1 $B/selector_listwise_v1 selector_listwise_v1
snap1 $B/confirmation_experiment_v1 confirmation_experiment_v1
snap1 $B/confirmation_experiment_v1/confirmation_experiment_v1 confirmation_experiment_v1__pkg
snap1 $B/selector_risk_veto_v1/vendor selector_risk_veto_v1__vendor
stat -c "%F\t%s\t%Y\t%n" $B/data_expansion_audit_v1 $B/data_expansion_audit_v1/NEW_DATA_PARTITION.json > $A/data_expansion_audit_v1.stat.tsv
stat -c "%F\t%s\t%Y\t%n" $B/local_source_scope_audit_v3 $B/local_source_scope_audit_v3/SOURCE_SCOPE_AUDIT.json $B/power_capacity_audit_v1 $B/power_capacity_audit_v1/development_anchors.csv > $A/registration_guard_files.stat.tsv
{
  echo "# before/after snapshot comparison, UTC $(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "# columns: name, entries before, entries after, differing lines (diff), __pycache__/.pyc entries before, after"
  total=0
  for f in $R/snapshots/before/*.tsv; do
    n=$(basename "$f"); g="$A/$n"
    if [ ! -f "$g" ]; then echo "$n MISSING AFTER"; total=$((total+1)); continue; fi
    nd=$(diff "$f" "$g" | grep -c '^[<>]')
    echo "$n	$(wc -l < "$f")	$(wc -l < "$g")	$nd	$(grep -c -E '__pycache__|\.pyc$' "$f")	$(grep -c -E '__pycache__|\.pyc$' "$g")"
    if [ "$nd" -ne 0 ]; then diff "$f" "$g" | grep '^[<>]' | head -40; fi
    total=$((total+nd))
  done
  echo "TOTAL_DIFFERING_LINES	$total"
} > "$O"
cat "$O"
