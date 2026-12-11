"""CL720 r2 acceptance rehearsal on COPIES of send_packet_cl720_r2_stream.py: gates in CHECK MODE ONLY and the stream parser by importing a
copy (R5, R6). No connection is opened, no key is read, the real script is never run, 'send' is never passed.
Each case builds BASE/<case>/cl720_planted_zero_seeds_consultation/ (script copy, packet, review, records/) and
BASE/<case>/cl703_planted_signal_consultation/PACKET_PLANTED_SIGNAL_r7.md, because the script reads r7 at
here.parent/'cl703_planted_signal_consultation'.
This round's real review PRE_SEND_REVIEW_CL720_r2.md is CLEAN: R0b checks that a copy of it passes. R2b uses a copy of the
previous round's REVISE review PRE_SEND_REVIEW_CL720.md (copied under the r2 review name) and must be refused. R1b: one byte of the
r7 copy changed must be refused.
Derived from records/rehearse_stream_cl720.py (53130489): script, packet and review names changed; R2b source = previous round's
REVISE review; R0b added back.
usage: python -I -B rehearse_stream_cl720_r2.py <new output file>
"""
import hashlib
import importlib.util
import json
import pathlib
import shutil
import subprocess
import sys

sys.stdout.reconfigure(errors='backslashreplace')
HERE = pathlib.Path(__file__).resolve().parent
TASK = HERE.parent
T5 = TASK.parent
SCRIPT = TASK/'send_packet_cl720_r2_stream.py'
PACKET = TASK/'PACKET_ZERO_LEVEL_SEEDS_r2.md'
R7 = T5/'cl703_planted_signal_consultation'/'PACKET_PLANTED_SIGNAL_r7.md'
REAL_REVIEW = TASK/'PRE_SEND_REVIEW_CL720_r2.md'
OLD_REVIEW = TASK/'PRE_SEND_REVIEW_CL720.md'
BASE = HERE/'rehearsal_stream'
out = pathlib.Path(sys.argv[1])
if out.exists() or BASE.exists():
    print('STOP: output or rehearsal folder exists')
    sys.exit(2)
SCRIPT_SHA = hashlib.sha256(SCRIPT.read_bytes()).hexdigest()
BASE.mkdir()
lines, verdicts = [], []


def emit(text):
    lines.append(text)
    print(text)


def expect(name, observed, expected):
    ok = observed == expected
    verdicts.append(ok)
    emit('EXPECT %s | observed %s | expected %s | %s' % (name, observed, expected, 'MET' if ok else 'NOT MET'))


def case(name, packet_bytes, r7_bytes, review_text, extra=()):
    task = BASE/name/TASK.name
    (task/'records').mkdir(parents=True)
    (BASE/name/R7.parent.name).mkdir()
    shutil.copyfile(SCRIPT, task/SCRIPT.name)
    assert hashlib.sha256((task/SCRIPT.name).read_bytes()).hexdigest() == SCRIPT_SHA
    (task/PACKET.name).write_bytes(packet_bytes)
    (BASE/name/R7.parent.name/R7.name).write_bytes(r7_bytes)
    if review_text is not None:
        (task/REAL_REVIEW.name).write_text(review_text, encoding='utf-8')
    for rel in extra:
        (task/rel).write_text('rehearsal placeholder\n', encoding='utf-8')
    p = subprocess.run([sys.executable, '-I', '-B', str(task/SCRIPT.name), 'check'], capture_output=True, text=True,
                       encoding='utf-8', errors='backslashreplace', cwd=str(task))
    return p.returncode, (p.stdout.strip().splitlines() or [''])[-1], (p.stderr.strip().splitlines() or [''])[-1]


def flip(data, at):
    b = bytearray(data)
    b[at] ^= 0x01
    return bytes(b)


emit('script under test %s sha256 %s' % (SCRIPT.name, SCRIPT_SHA))
emit('real review copied for R0b: %s sha256 %s' % (REAL_REVIEW.name, hashlib.sha256(REAL_REVIEW.read_bytes()).hexdigest()))
emit('previous review copied for R2b: %s sha256 %s' % (OLD_REVIEW.name, hashlib.sha256(OLD_REVIEW.read_bytes()).hexdigest()))
packet, r7 = PACKET.read_bytes(), R7.read_bytes()
emit('packet sha256 %s | r7 sha256 %s' % (hashlib.sha256(packet).hexdigest(), hashlib.sha256(r7).hexdigest()))
clean = '# rehearsal review\n\nVERDICT: CLEAN\n'
rc, last, err = case('R0_clean', packet, r7, clean)
emit('R0 rc %d stdout %r stderr %r' % (rc, last, err))
expect('R0 passes', (rc, last), (0, 'CHECK_OK nothing sent'))
rc, last, err = case('R0b_real_clean_review', packet, r7, REAL_REVIEW.read_text(encoding='utf-8'))
emit('R0b rc %d stdout %r stderr %r' % (rc, last, err))
expect('R0b passes with the real CLEAN review', (rc, last), (0, 'CHECK_OK nothing sent'))
rc, last, err = case('R1_packet_byte', flip(packet, 100), r7, clean)
emit('R1 rc %d stderr %r' % (rc, err))
expect('R1 refuses on packet digest', (rc != 0, 'packet digest differs from the pinned one' in err), (True, True))
rc, last, err = case('R1b_r7_byte', packet, flip(r7, 100), clean)
emit('R1b rc %d stderr %r' % (rc, err))
expect('R1b refuses on r7 digest', (rc != 0, 'packet r7 digest differs from the pinned one' in err), (True, True))
rc, last, err = case('R2a_no_review', packet, r7, None)
emit('R2a rc %d stderr %r' % (rc, err))
expect('R2a refuses without review', (rc != 0, 'FileNotFoundError' in err), (True, True))
rc, last, err = case('R2b_previous_revise_review', packet, r7, OLD_REVIEW.read_text(encoding='utf-8'))
emit('R2b rc %d stderr %r' % (rc, err))
expect('R2b refuses on the previous REVISE review', (rc != 0, "pre-send review verdict is ['VERDICT: REVISE']" in err), (True, True))
rc, last, err = case('R2c_two_clean', packet, r7, clean + 'VERDICT: CLEAN\n')
emit('R2c rc %d stderr %r' % (rc, err))
expect('R2c refuses on two verdict lines', (rc != 0, 'pre-send review verdict is' in err), (True, True))
rc, last, err = case('R3a_reserved_exists', packet, r7, clean, extra=['fable.reserved'])
emit('R3a rc %d stderr %r' % (rc, err))
expect('R3a refuses with fable.reserved present', (rc != 0, 'an output of an earlier send exists' in err), (True, True))
rc, last, err = case('R3b_raw_stream_exists', packet, r7, clean, extra=['records/fable_stream_raw.sse'])
emit('R3b rc %d stderr %r' % (rc, err))
expect('R3b refuses with the raw stream present', (rc != 0, 'an output of an earlier send exists' in err), (True, True))

# parser tests: import a copy as a module (main is not executed: guarded by __name__)
folder = BASE/'R5_parser'
folder.mkdir()
shutil.copyfile(SCRIPT, folder/SCRIPT.name)
spec = importlib.util.spec_from_file_location('stream_copy', folder/SCRIPT.name)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
ev = lambda name, obj: ['event: %s' % name, 'data: %s' % json.dumps(obj, ensure_ascii=False), '']
sse = []
sse += ev('message_start', dict(type='message_start', message=dict(id='msg_x', type='message', role='assistant', model='m', content=[],
                                                                  stop_reason=None, stop_sequence=None, usage=dict(input_tokens=10, output_tokens=1))))
sse += ev('ping', dict(type='ping'))
sse += ev('content_block_start', dict(type='content_block_start', index=0, content_block=dict(type='thinking', thinking='', signature='')))
sse += ev('content_block_delta', dict(type='content_block_delta', index=0, delta=dict(type='signature_delta', signature='SIG')))
sse += ev('content_block_stop', dict(type='content_block_stop', index=0))
sse += ev('content_block_start', dict(type='content_block_start', index=1, content_block=dict(type='text', text='')))
sse += ev('content_block_delta', dict(type='content_block_delta', index=1, delta=dict(type='text_delta', text='第一段 ')))
sse += ev('content_block_delta', dict(type='content_block_delta', index=1, delta=dict(type='text_delta', text='answer')))
sse += ev('content_block_stop', dict(type='content_block_stop', index=1))
sse += ev('content_block_start', dict(type='content_block_start', index=2, content_block=dict(type='text', text='')))
sse += ev('content_block_delta', dict(type='content_block_delta', index=2, delta=dict(type='text_delta', text='second block')))
sse += ev('content_block_stop', dict(type='content_block_stop', index=2))
sse += ev('message_delta', dict(type='message_delta', delta=dict(stop_reason='end_turn', stop_sequence=None), usage=dict(output_tokens=42)))
sse += ev('message_stop', dict(type='message_stop'))
message = mod.assemble(mod.parse_sse(sse))
expected = dict(id='msg_x', type='message', role='assistant', model='m', stop_reason='end_turn', stop_sequence=None,
                usage=dict(input_tokens=10, output_tokens=42),
                content=[dict(type='thinking', thinking='', signature='SIG'), dict(type='text', text='第一段 answer'), dict(type='text', text='second block')])
expect('R5 rebuilt message equals expected', message, expected)
text = mod.answer_text(message)
expect('R5 answer text is the newline join of text blocks', text, '第一段 answer\nsecond block')
expect('R5 changed answer differs', text == '第一段 answer\nsecond blocK', False)
error_stream = ev('message_start', dict(type='message_start', message=dict(id='m', content=[], usage={}))) + \
    ev('error', dict(type='error', error=dict(type='overloaded_error', message='Overloaded')))
try:
    mod.assemble(mod.parse_sse(error_stream))
    raised = False
except RuntimeError:
    raised = True
expect('R6 error event raises', raised, True)
emit('ALL EXPECTATIONS MET: %s (%d); real script not run; no key read; nothing sent' % (all(verdicts), len(verdicts)))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
