from pathlib import Path
p = Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/tools31/plan8.py')
t = p.read_text('utf-8')
def sub(old, new):
    global t
    assert t.count(old) == 1, old
    t = t.replace(old, new)
sub("the unchanged pair; `run_refuse38.py` 3c: seeds with small cells almost everywhere, few neighbours, one passing seed, no C |",
    "the unchanged pair; `run_refuse38.py` 3c: seeds with small cells almost everywhere, few neighbours, one passing seed, no C; `many_*`: 170 windows, where the registered table writes `至少150窗口` |")
sub("(kinds of windows that `made35.py` never had).", "(kinds of windows that `made35.py` never had, and 170 windows instead of 25: `many_*`).")
sub("remove faults of the tests themselves;", "remove faults of the tests themselves (a variable name used twice; `SHAPES38.txt` did not know a word that needs 150 windows);")
p.write_text(t, 'utf-8')
