from pathlib import Path
p = Path(__file__).with_name('plan10.py')
t = p.read_text('utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, (t.count(a), a[:80])
    t = t.replace(a, b)
sub("Driver: `drive40.py`, outputs `records/r10/`.", "Drivers: `drive40.py`, then `drive_big40.py`; outputs `records/r10/`.")
sub("A line that starts with `!!` in `SUMMARY.txt`\ndid not", "A line that starts with `!!` in `SUMMARY.txt`\nor `SUMMARY_BIG.txt` did not")
sub("The driver was tried in a scratch folder", "The drivers were tried in a scratch folder")
sub("| 5, 6, 8, 10 |", "| 27 | The acceptance does not refuse right files, and `finish()` works, at the real number of windows | `run_big40.py`: three seeds of 5,858 windows with a made-up fit; the projection fails once and is finished from a second pass; each seed, then the joint folder, is accepted. One seed of 300 windows with menus as large as the real ones | the refusals are those of rows 9 to 26, on 25 windows | the window counts of report CL667; time and memory are printed, not judged |\n| 5, 6, 8, 10 |")
p.write_text(t, 'utf-8', newline='\n')
