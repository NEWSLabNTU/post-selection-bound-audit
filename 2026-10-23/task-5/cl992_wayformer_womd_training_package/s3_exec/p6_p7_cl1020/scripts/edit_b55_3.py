from pathlib import Path
f=Path(__file__).resolve().parents[1]/'drafts/B55_draft.md'; t=f.read_bytes().decode('utf-8')
def r(a,b):
    global t
    assert t.count(a)==1,a
    t=t.replace(a,b)
r("- @FIVE","""- **Checked against a reading every 5 seconds**, 00:49:53 to 01:39:56 [C52]. Four lows between two highs, the longest 51 s [C53]. A hold of 60 s or more takes none of them for a start [C54]; a hold of 30 s takes one [C55].
- **The card is fuller now than in the long record.** In these 50 minutes it would have held the threshold for 83 seconds in all [N03]; the other user had two processes. If that lasts, segment 1 waits; I report if it has not started two hours after the fit ends, as you asked.
- **The first start has no hold.** The waiter starts after two good readings 15 s apart, so it can start in a low of 51 s and fail. That uses up the first start, not one of the two further ones. I changed nothing there, because its bytes are released.""")
r("N01 | nocode |","""C52 | line | @REC\\FIVE_SECOND.txt | 1 | contains "from 2026-12-13 00:49:53 to 2026-12-13 01:39:56"
C53 | line | @REC\\FIVE_SECOND.txt | @LINE:lows between two highs: | contains "lows between two highs: 4, longest 51.0 s"
C54 | line | @REC\\FIVE_SECOND.txt | @LINE:hold  60 s | contains "0 of 4"
C55 | line | @REC\\FIVE_SECOND.txt | @LINE:hold  30 s | contains "1 of 4"
N01 | nocode |""")
r("N02 | nocode | read from the list of stretches in records\\HOLD_PERIOD.txt","N02 | nocode | read from the list of stretches in records\\HOLD_PERIOD.txt\nN03 | nocode | sum of the four good stretches in records\\FIVE_SECOND.txt: 51 + 11 + 16 + 5")
r("If these 8.5 hours are typical","If the 8.5 hours of the long record are typical")
f.write_bytes(t.encode('utf-8'))
