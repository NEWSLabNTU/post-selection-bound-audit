"""Puts the outcome of rehearsal 04 into drafts/B38_draft.md; every old text must occur exactly once."""
from pathlib import Path
D = Path(__file__).resolve().parents[1]
f = D / 'drafts/B38_draft.md'
t = f.read_text(encoding='utf-8')
for old, new in [
    ('Runs: 01 ended 52 of 53 [C33]; 02, 03 and 04 passed in full [C34][C35][C36]. The one failure in 01 was mine:',
     'Runs: 01 ended 52 of 53 [C33], 02 and 03 passed in full [C34][C35], 04 ended 6 of 9 [C60] and passed when checked again after its chain had ended [C36].\n\n'
     '- **The three failures in 04 were my wait limit.** The release file went back at 22:45:24 [C61]. My driver then waited 400 s and ran its checks, with 5 of seed 06\'s stand-in segments still to come [C62]; these have 30 s of run and 15 s of gap each. The chain went on by itself and ended at 22:53:43 [C63]. I applied the same check code, same digest, to the finished output: 7 of 7, no program left [C36][C64]. The 65-minute hold had passed in the run itself [C24]. I did not repeat the 65 minutes; say so if you want that.\n'
     '- **The one failure in 01 was mine:**'),
    ('From the end of a seed 06 segment to the start of seed 07\'s segment 1, @GAP1 s passed in run 04; from there to segment 2 @GAP2 s, and back to the chain @GAP3 s [C40].',
     'Idle time of the card in run 04, with production intervals: about 30 s from the start of step 2 to seed 07\'s segment 1 [C65][C66], 38.3 s from there to segment 2 [C40], 23.1 s back to seed 06\'s zero gates [C67]. The real segments also need time to load, which the stand-ins do not.'),
    ('Nothing of the rehearsals is left running [C34][C35][C36].', 'Nothing of the rehearsals is left running [C68].'),
    ('C36 | line | @R4 | @LINE:RESULT PASS | contains "RESULT PASS"', 'C36 | line | @R5 | @LINE:RECHECK PASS | contains "RECHECK PASS 7/7"'),
    ('C40 | sha | @REC\\GAPS_CL1038_04.txt | @SHA', 'C40 | line | @R5 | @LINE:GAP s07_reference_xy30 ends | contains "38.3 s"'),
    ('N01 | nocode |',
     'C60 | line | @R4 | @LINE:RESULT FAIL | contains "RESULT FAIL 6/9"\n'
     'C61 | line | @R4 | @LINE:"kind": "moved_back" | contains "2026-12-12T22:45:24.891"\n'
     'C62 | line | @R4 | @LINE:CHECK l_M2 | contains "segments started: [0, 1, 2, 3, 4, 5, 6]"\n'
     'C63 | line | @R5 | @LINE:EVENT {"kind": "done" | contains "2026-12-12T22:53:43"\n'
     'C64 | sha | @P\\scripts\\recheck_long_241.sh | @SHA\n'
     'C65 | line | @R4 | @LINE:"step": "start" | contains "2026-12-12T22:43:09.175"\n'
     'C66 | line | @R4 | @LINE:"name": "s07_reference_xy30" | contains ""start": 1797086619.4151547"\n'
     'C67 | line | @R5 | @LINE:GAP s07_full_actions ends | contains "23.1 s"\n'
     'C68 | line | @R5 | @LINE:CHECK z_no_program_left | contains "PASS []"\n'
     'N01 | nocode |'),
]:
    assert t.count(old) == 1, (t.count(old), old[:60])
    t = t.replace(old, new)
assert '@GAP' not in t
f.write_bytes(t.encode('utf-8'))
e = D / 'scripts/expand_b38.py'
s = e.read_text(encoding='utf-8')
a = ".replace('@REC', P + r'\\records')"
assert s.count(a) == 1
e.write_bytes((s.replace(a, ".replace('@R5', P + r'\\records\\RECHECK_LONG_241.txt')" + a)).encode('utf-8'))
print('patched')
