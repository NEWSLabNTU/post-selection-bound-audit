"""CL689 acceptance rehearsal on COPIES of send_packet_cl689.py, CHECK MODE ONLY (the copy exits before reading the API key or
opening any connection). The real script is never run here, and 'send' is never passed.

Cases (each in its own new folder under records/rehearsal_gates/):
  R0  copy + packet + review with one "VERDICT: CLEAN" line                      -> must pass (CHECK_OK nothing sent)
  R1  as R0 but one byte of the packet copy changed                            -> must refuse (packet digest)
  R2a no review file                                                           -> must refuse
  R2b review = the real PRE_SEND_REVIEW_CL689.md (VERDICT: REVISE)              -> must refuse (verdict)
  R2c review with two "VERDICT: CLEAN" lines                                   -> must refuse (verdict)
  R3  as R0 plus an existing fable.reserved                                    -> must refuse (earlier output)
  R4  saved-text property: check_saved_text() on a synthetic response JSON + md -> equal must pass; md with one char changed
      must fail. (Exercised on synthetic data only: no real response exists, nothing was sent.)
usage: python -I -B rehearse_send_gates_cl689.py <new output file>
"""
import hashlib
import json
import pathlib
import shutil
import subprocess
import sys

sys.stdout.reconfigure(errors='backslashreplace')
HERE = pathlib.Path(__file__).resolve().parent
TASK = HERE.parent
SCRIPT, PACKET, REVIEW = TASK/'send_packet_cl689.py', TASK/'PACKET_DIRECTION_READING_r2.md', TASK/'PRE_SEND_REVIEW_CL689.md'
SCRIPT_SHA = '39dd9364ce5863d9a7884731be8eec51eab70beeed54264042ea8af2adde975e'
BASE = HERE/'rehearsal_gates'
out = pathlib.Path(sys.argv[1])
if out.exists() or BASE.exists():
    print('STOP: output or rehearsal folder exists')
    sys.exit(2)
assert hashlib.sha256(SCRIPT.read_bytes()).hexdigest() == SCRIPT_SHA
BASE.mkdir()
lines, verdicts = [], []


def emit(text):
    lines.append(text)
    print(text)


def case(name, packet_bytes, review_text, extra=None):
    folder = BASE/name
    folder.mkdir()
    shutil.copyfile(SCRIPT, folder/'send_packet_cl689.py')
    assert hashlib.sha256((folder/'send_packet_cl689.py').read_bytes()).hexdigest() == SCRIPT_SHA
    (folder/'PACKET_DIRECTION_READING_r2.md').write_bytes(packet_bytes)
    if review_text is not None:
        (folder/'PRE_SEND_REVIEW_CL689.md').write_text(review_text, encoding='utf-8')
    for fname in (extra or []):
        (folder/fname).write_text('rehearsal placeholder\n', encoding='utf-8')
    p = subprocess.run([sys.executable, '-I', '-B', str(folder/'send_packet_cl689.py'), 'check'],
                       capture_output=True, text=True, encoding='utf-8', errors='backslashreplace', cwd=str(folder))
    last = (p.stdout.strip().splitlines() or [''])[-1]
    err = (p.stderr.strip().splitlines() or [''])[-1]
    return p.returncode, last, err


def expect(name, observed, expected):
    ok = observed == expected
    verdicts.append(ok)
    emit('EXPECT %s | observed %s | expected %s | %s' % (name, observed, expected, 'MET' if ok else 'NOT MET'))


packet = PACKET.read_bytes()
clean = '# rehearsal review\n\nVERDICT: CLEAN\n'
rc, last, err = case('R0_clean', packet, clean)
emit('R0 rc %d stdout %r stderr %r' % (rc, last, err))
expect('R0 passes', (rc, last), (0, 'CHECK_OK nothing sent'))
changed = bytearray(packet)
changed[100] = changed[100] ^ 0x01
rc, last, err = case('R1_packet_byte', bytes(changed), clean)
emit('R1 rc %d stderr %r' % (rc, err))
expect('R1 refuses on packet digest', (rc != 0, 'packet digest differs from the pinned one' in err), (True, True))
rc, last, err = case('R2a_no_review', packet, None)
emit('R2a rc %d stderr %r' % (rc, err))
expect('R2a refuses without review', (rc != 0, 'FileNotFoundError' in err), (True, True))
rc, last, err = case('R2b_real_review', packet, REVIEW.read_text(encoding='utf-8'))
emit('R2b rc %d stderr %r' % (rc, err))
expect('R2b refuses on the real REVISE review', (rc != 0, "pre-send review verdict is ['VERDICT: REVISE']" in err), (True, True))
rc, last, err = case('R2c_two_clean', packet, clean + 'VERDICT: CLEAN\n')
emit('R2c rc %d stderr %r' % (rc, err))
expect('R2c refuses on two verdict lines', (rc != 0, 'pre-send review verdict is' in err), (True, True))
rc, last, err = case('R3_earlier_output', packet, clean, extra=['fable.reserved'])
emit('R3 rc %d stderr %r' % (rc, err))
expect('R3 refuses with an earlier output', (rc != 0, 'an output of an earlier send exists' in err), (True, True))


def check_saved_text(response_json, saved_md):
    obj = json.loads(response_json.read_bytes())
    return saved_md.read_bytes() == '\n'.join(b['text'] for b in obj['content'] if b['type'] == 'text').encode('utf-8')


folder = BASE/'R4_saved_text'
folder.mkdir()
synthetic = dict(content=[dict(type='thinking', thinking='', signature='x'), dict(type='text', text='第一段 answer'),
                          dict(type='text', text='second block')], model='synthetic', stop_reason='end_turn')
(folder/'fable_response.json').write_text(json.dumps(synthetic, ensure_ascii=False), encoding='utf-8')
(folder/'fable_response.md').write_bytes('第一段 answer\nsecond block'.encode('utf-8'))
(folder/'fable_response_changed.md').write_bytes('第一段 answer\nsecond blocK'.encode('utf-8'))
expect('R4 equal text passes', check_saved_text(folder/'fable_response.json', folder/'fable_response.md'), True)
expect('R4 changed text fails', check_saved_text(folder/'fable_response.json', folder/'fable_response_changed.md'), False)
emit('ALL EXPECTATIONS MET: %s (%d); real send_packet_cl689.py not run; no API key read; nothing sent' % (all(verdicts), len(verdicts)))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
