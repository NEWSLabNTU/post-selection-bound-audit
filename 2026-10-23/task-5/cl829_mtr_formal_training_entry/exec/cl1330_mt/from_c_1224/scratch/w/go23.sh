Q="D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent"
F="$Q/records/final41.sh"
( bash "$F" a ) & ( bash "$F" b; bash "$F" h ) & ( bash "$F" c; bash "$F" e ) & ( bash "$F" f; bash "$F" g; bash "$F" d ) & wait; date
