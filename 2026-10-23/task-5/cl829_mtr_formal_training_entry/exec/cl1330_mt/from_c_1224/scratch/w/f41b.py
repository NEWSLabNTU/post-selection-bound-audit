from pathlib import Path
p = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent/records/final41.sh')
t = p.read_text('utf-8')
for a, b in (
 ('one unit20 "$Q/records/unit20.py" "$Q/code" "$S/final23/unit"', 'one unit23 "$Q/records/unit23.py" "$Q/code" "$S/final23/unit23"'),
 ('timeout 400 "$P" -B -s -X utf8 "$@" > "$out" 2>&1; echo "$(basename "$out") exit $? |', 'timeout 400 "$P" -B -s -X utf8 "$@" > "$out" 2>&1; rc=$?; echo "$(basename "$out") exit $rc |'),
 ('[ "$1" = h ] && one direct41 "$Q/rehearsal/direct41.py" "$V" "$(ls -d $V/plain_*/root | sort | tail -1)" "$S/final23/direct"', '# the root = the one run41 plain of stream b made\n[ "$1" = h ] && one direct41 "$Q/rehearsal/direct41.py" "$V/varied_ppp" "$2" "$S/final23/direct_$$"'),
 ("(h after b)", "(h <root of the plain run> after b)"),
):
    assert t.count(a) == 1, (t.count(a), a[:60])
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
