"""Gate test 1: inner quotes are plain in claim lines; plain-line-end copy of reading 1; the release file taken out of the console so that its digest is bound."""
import hashlib, re
from pathlib import Path
D = Path(__file__).resolve().parents[1]
con = re.sub(rb'\r*\n', b'\n', (D / 'records/OBSERVE_SEG1X_console.txt').read_bytes())
a = con.index(b'{\n "card"'); b = con.index(b'\n}\n', a) + 2
hits = [x for x in (con[a:b], con[a:b] + b'\n') if hashlib.sha256(x).hexdigest() == '31429a339c74a81c50b648ff48cc02fd06c95e8e80c3a91ed6aa7701424f7a5f']
assert len(hits) == 1, 'the console copy does not have the recorded digest'
(D / 'records/RELEASE_P7_S06_LATER_from_241.json').write_bytes(hits[0])
(D / 'records/READING1_LATER_S06_241_LF.txt').write_bytes(re.sub(rb'\r*\n', b'\n', (D / 'records/READING1_LATER_S06_241.txt').read_bytes()))
p = D / 'drafts/B28R2_draft.md'
t = p.read_bytes().decode().replace('\\"', '"')
for x, y in (('f7a5f [C16] |', 'f7a5f [C16][C48] |'), ('The PC only fetches the log.', 'The PC fetches the log.'), ('READING1_LATER_S06_241.txt', 'READING1_LATER_S06_241_LF.txt'),
             ('N01 | nocode', 'C48 | sha | @P\\records\\RELEASE_P7_S06_LATER_from_241.json | @SHA\nN01 | nocode')):
    assert t.count(x) == 1, x
    t = t.replace(x, y)
p.write_bytes(t.encode())
e = D / 'scripts/expand_b28r2.py'
s = e.read_bytes().decode(); assert s.count('READING1_LATER_S06_241.txt') == 1
e.write_bytes(s.replace('READING1_LATER_S06_241.txt', 'READING1_LATER_S06_241_LF.txt').encode())
