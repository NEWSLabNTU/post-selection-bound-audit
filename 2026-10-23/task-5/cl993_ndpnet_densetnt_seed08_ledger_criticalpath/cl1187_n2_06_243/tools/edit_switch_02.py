"""switch_n2_06.sh after test 01: an N1 job that is complete (its last session ended with 0) counts as good, as one that is at work. The first version is kept as outputs/switch_n2_06_test01.sh."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]; p = H / 'code/switch_n2_06.sh'; a = p.read_bytes().decode(); (H / 'outputs/switch_n2_06_test01.sh').open('xb').write(a.encode())
for x, y in (('good() { [ -e "$1" ]', 'n1_ok() { n1_alive || [ "$(n1_rc)" = 0 ]; }  # at work, or every shard of all seeds done\ngood() { [ -e "$1" ]'), ('[ "$r" = 0 ] && n1_alive || end 61', '[ "$r" = 0 ] && n1_ok || end 61'), ('\nn1_alive || n1_again "N2 complete"; end 0 "N2 of $SEED complete, the N1 job is at work again"', '\nn1_ok || n1_again "N2 complete"; end 0 "N2 of $SEED complete, the N1 job is at work again or complete"')):
    assert a.count(x) == 1, x; a = a.replace(x, y)
p.write_bytes(a.encode())
