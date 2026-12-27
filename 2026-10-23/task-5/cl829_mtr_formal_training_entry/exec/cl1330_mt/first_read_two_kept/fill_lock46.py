"""The two fields of the science lock of the release of the first read of MTR WOMD, out of the correction paper once its text is fixed: its path on 241 and its digest. Nothing else is
touched, and nothing here releases a read: the four fields of the owner's ruling stay open and are filled by fill_ruling44.py out of the candidate this writes, which the ruling has to name.
Three things are asked of the text: that it says MTR WOMD, that it names the program list of this candidate by its whole digest, and that it names the candidate given by digest or file name.
What it rules is for a person to read. Whoever signs it later must leave its bytes alone; another byte is another digest, and the release check refuses it.
Usage: -B -X utf8 fill_lock46.py <candidate> <its sha256> <correction paper> <its sha256 out of the order> <new candidate.json>"""
import os
import re
import sys
from hashlib import sha256
from pathlib import Path, PurePosixPath

sys.dont_write_bytecode = True                            # a __pycache__ in code/ would be refused by the release check
sys.path.insert(0, str(Path(__file__).resolve().parent / 'code'))
import release41 as r
from store41 import digest, need, read_json, wire

H = lambda p: sha256(Path(p).read_bytes()).hexdigest()
source, pin, paper, told, out = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), sys.argv[4], Path(sys.argv[5])
d = read_json(source, pin)
need(digest(told) and H(paper) == told, 'paper')
need(re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]*', paper.name) and r.OPEN not in paper.name, 'name_of_the_paper')
need(paper.name in os.listdir(paper.parent), 'name_of_the_paper_in_another_case')         # 241 tells the cases apart, this PC does not
signed = [PurePosixPath(d['registration'][k]['path']) for k in ('page', 'signature')]
need(paper.name not in [p.name for p in signed], 'name_of_another_signed_file')
need(d['science_lock'] == dict(path=r.OPEN, sha256=r.OPEN), 'science_lock_not_open')
need([d['valid_from_ns'], d['expires_ns'], d['owner_ruling']] == [r.OPEN, r.OPEN, dict(path=r.OPEN, sha256=r.OPEN)], 'fields_not_open')
text, programs = paper.read_text('utf-8'), sha256(wire(d['code'])).hexdigest()
need('MTR WOMD' in text, 'paper_does_not_say_MTR_WOMD')
need(programs in text, 'paper_does_not_name_this_program_list')
need(pin in text or source.name in text, 'paper_does_not_name_this_candidate')
need(r.OPEN not in text, 'paper_with_an_open_field')
d['science_lock'] = dict(path=str(signed[0].parent / paper.name), sha256=told)
with open(out, 'xb') as f:
    f.write(wire(d))
print('science lock', d['science_lock'])
print('program list', programs)
print('candidate', H(out), 'from', pin, '| still open: the path and digest of the ruling, the two times')
