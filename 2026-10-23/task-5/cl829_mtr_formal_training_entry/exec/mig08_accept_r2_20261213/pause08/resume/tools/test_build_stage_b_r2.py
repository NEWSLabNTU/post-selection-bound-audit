"""supersedes test_build_stage_b.py: the builder r3, and its start line (tmux, input on the terminal).
R8 of CL1103: the start script cannot be written without the release and both of the owner's sentences.  Local; writes only NEW_DIR; its documents are
stand-ins, so nothing it writes may be sent.  usage: python -B test_build_stage_b_r2.py NEW_DIR GIT_BASH"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

RS, work, bash = Path(__file__).resolve().parents[1], Path(sys.argv[1]).resolve(), sys.argv[2]
work.mkdir()
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
program, facts = sha(RS / 'tools/resume_after_stop_142.py'), sha(RS / 'facts/FACTS_S08_R3.json')
ok = []


def case(name, want, doc='stand-in %s %s' % (program, facts), result='RESULT: PASS', drop=None, swap=None, other=False):
    d = work / name
    d.mkdir()
    (d / 'doc.md').write_text(doc, encoding='utf-8')
    h = sha(d / 'doc.md')
    (d / 'receipt.txt').write_text('%s\n%s\n' % (h, result), encoding='utf-8')
    words = {}
    for n in ('card_returned', 'restart_basis'):
        (d / (n + '.md')).write_text("stand-in record: it's 甲乙", encoding='utf-8')
        words[n] = {'words': "it's 甲乙", 'said_at': 'x', 'record': str(d / (n + '.md')), 'record_sha256': sha(d / (n + '.md'))}
    if drop:
        del words[drop]
    if swap:
        words[swap]['words'] = '丙'
    (d / 'words.json').write_text(json.dumps(words), encoding='utf-8')
    r = subprocess.run([sys.executable, '-B', str(RS / 'tools/build_stage_b_r3.py'), str(d / 'doc.md'), '0' * 64 if other else h, str(d / 'receipt.txt'), str(d / 'words.json'), str(d / 'out.sh')],
                       capture_output=True)
    said, made = (r.stdout + r.stderr).decode('utf-8', 'replace').strip(), (d / 'out.sh').is_file()
    if want:
        good = made and subprocess.run([bash, '-n', str(d / 'out.sh')]).returncode == 0
        run = subprocess.run([bash, '-c', next(x for x in (d / 'out.sh').read_text(encoding='utf-8').splitlines() if x.startswith('printf ')).split(' > ')[0]], capture_output=True) if made else None
        body = json.loads(run.stdout.decode('utf-8')) if run else {}
        text = (d / 'out.sh').read_text(encoding='utf-8')
        good = good and text.count('tmux new-session -d -s $S "exec /usr/bin/python3') == 1 and 'setsid' not in text and '/dev/null &' not in text
        good = good and body['owner_words']['card_returned']['words'] == "it's 甲乙" and hashlib.sha256(run.stdout).hexdigest() in (d / 'out.sh').read_text(encoding='utf-8')
    else:
        good = not made and r.returncode != 0 and said.startswith('REFUSED')
    print('%s  %-28s %s' % ('PASS' if good else 'FAIL', name, said[-160:]))
    ok.append(good)


case('complete', True)
case('no_card_returned', False, drop='card_returned')
case('no_restart_basis', False, drop='restart_basis')
case('words_not_in_record', False, swap='card_returned')
case('receipt_not_pass', False, result='RESULT: FAIL')
case('other_release_digest', False, other=True)
case('release_names_no_facts', False, doc='stand-in %s' % program)
print('RESULT: %s (%d rows)' % ('PASS' if all(ok) else 'FAIL', len(ok)))
sys.exit(not all(ok))
