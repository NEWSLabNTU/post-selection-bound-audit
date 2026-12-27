# build_try.sh <number>: fill, build, columns, gate a trial of the delivery
cd /d/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt; P=C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe; W=first_read_two_kept
$P -B -X utf8 scratch_1224/cand/fill_two_kept.py scratch_1224/cand/body_two_kept.md scratch_1224/cand $W/records/PROGRAMS_OLD_NEW_20261225_r2.txt scratch_1224/cand/filled_two.md
cd $W && $P -B -X utf8 make_walk42.py ../scratch_1224/cand/filled_two.md ../scratch_1224/cand/try/DELIVERY_try$1.md && $P -B -X utf8 ../scratch_1224/walk/columns.py ../scratch_1224/cand/try/DELIVERY_try$1.md | tail -1
sha256sum ../scratch_1224/cand/try/DELIVERY_try$1.md
