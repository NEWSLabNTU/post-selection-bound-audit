from pathlib import Path
M = Path(__file__).resolve().parents[2]
p = M / 'first_read_two_kept/records/build_r3.sh'
t = p.read_text('utf-8')
old = "$P $W/records/shift.py first_read_s_donor/code $W/code > $O/records/LINES_OLD_NEW_20261225.txt\n"
assert t.count(old) == 1
head = "Where the lines of the version delivered on 2026-12-25 13:24 (first_read_s_donor/code) stand in the program of this delivery (first_read_two_kept/code): first line - last line, shift. Lines not in a range were changed. Made by records/shift.py."
p.write_text(t.replace(old, "(echo '%s'; $P $W/records/shift.py first_read_s_donor/code $W/code) > $O/records/LINES_OLD_NEW_20261225.txt\n" % head), 'utf-8', newline='\n')
c = M / 'scratch_1224/cand/r6/sec_chain.md'
c.write_text('用的是 13:24 那一版程序，进度在第五节末尾。它还没走完，更正件里先写“06、07 已走完，08 与合并另报”，或者等我补报那一句再定稿。它走通与否不改清单摘要，除非查出程序有错。\n', 'utf-8', newline='\n')
