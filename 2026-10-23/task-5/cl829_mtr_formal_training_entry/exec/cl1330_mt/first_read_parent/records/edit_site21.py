"""The kit also holds programs41.py; the start script prints which programs it runs; the interface note follows the numbered states."""
from pathlib import Path
Q = Path(__file__).resolve().parents[1]


def change(name, *pairs):
    t = (Q / name).read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (name, t.count(a), a)
        t = t.replace(a, b)
    (Q / name).write_text(t, 'utf-8', newline='\n')


change('site241/pack.py', ("'run41.py', 'direct41.py')", "'run41.py', 'direct41.py', 'programs41.py')"))
change('site241/s12_start_a03.sh', ("now\nnice -n 19 $P -B -s rehearsal/run_generated41.py $B 60 6 check", "now\n$P -B -s rehearsal/programs41.py > probe/programs.txt; head -1 probe/programs.txt\nnice -n 19 $P -B -s rehearsal/run_generated41.py $B 60 6 check"))
change('INTERFACE.md',
       ("STATE_<seed>.json when all records are written; HANDED_<seed>.json when the seed is accepted;",
        "STATE_<seed>_<k>.json when the stage is over, after every finish() and\n      before every acceptance, the last one counts; HANDED_<seed>.json when the seed is accepted;"),
       ("      STATE without HANDED: the parent starts `seed41 ... close`, which accepts and hands over and has no label source.",
        "      STATE without HANDED: the parent starts `seed41 ... close`, which accepts and hands over and has no label source. Where the acceptance refuses or\n"
        "      something is open, it takes root/orders/ORDER_<seed>_close.json = {seed, hold: digest of the last STATE, action: accept, by}.\n"
        "      STATE, HANDED, PRELABEL and JOINT are written under <name>.new_<k> and renamed (common41.whole): a name that is there is whole."))
print('ok')
