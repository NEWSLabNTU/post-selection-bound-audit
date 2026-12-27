"""drive_s08.py (not used on a server yet): the arming keeps 1 h 30 min between the waiter's limit and the latest end of seed 06; longest pause 45 min. Test: the two edges move by the same margin."""
from pathlib import Path
H = Path(__file__).resolve().parent
def sub(name, pairs):
    t = (H / name).read_bytes().decode()
    for a, b in pairs:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    (H / name).write_bytes(t.encode())
sub("drive_s08.py", [
    ("WORST_S = 32_820 ", "MARGIN_S = 5_400                  # the waiter's limit must lie this much beyond the latest end of seed 06 (the approval asks for later only)\nWORST_S = 32_820 "),
    ("when now + 8 h is later than the latest end of seed 06 as estimated now (latest_end)", "when now + 8 h is at least 1 h 30 min later than the latest end of seed 06 as estimated now (latest_end)"),
    ("    if now + LIMIT_S > last:\n", "    if end or now + LIMIT_S >= last + MARGIN_S:\n"),
    ("min(1800, max(300, int(last - LIMIT_S - now) + 60))", "min(2700, max(300, int(last + MARGIN_S - LIMIT_S - now) + 60))")])
sub("test_drive_pc.py", [
    ("edge = T + D.WORST_S - D.LIMIT_S\na, b = d(edge, order), d(edge + 1, order)", "edge = T + D.WORST_S + D.MARGIN_S - D.LIMIT_S\na, b = d(edge - 1, order), d(edge, order)"),
    ("no segment measured: 1 h 7 min after the start 8 h would end with the latest end (not armed), one second later it is later (armed)", "no segment measured: armed 2 h 37 min after the start, when 8 h reach 1 h 30 min beyond the latest end; one second earlier not"),
    ("edge - T == 4020", "edge - T == 9420"),
    ("a, b = d(int(last) - D.LIMIT_S - 60, *slow), d(int(last) - D.LIMIT_S + 60, *slow)", "a, b = (d(int(last) + D.MARGIN_S - D.LIMIT_S + k, *slow) for k in (-60, 60))")])
