# the diffs named in the delivery; run once the programs are final
F=D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields
cd $F || exit 9
mk() { [ -e "$3" ] && { echo "$3 exists"; return; }; diff -u "$1" "$2" > "$3"; wc -l "$3"; }
mk staged_r3.py staged_r10.py DIFF_staged_r10_from_r3.diff
mk staged_r9.py staged_r10.py DIFF_staged_r10_from_r9.diff
mk orig/staged.py staged_r10.py DIFF_staged_r10_from_original.diff
mk endpoint36.py endpoint40.py DIFF_endpoint40_from_36.diff
mk mtr_sink31.py mtr_sink40.py DIFF_mtr_sink40_from_31.diff
