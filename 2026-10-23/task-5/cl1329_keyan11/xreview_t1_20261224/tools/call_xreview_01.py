"""NDPNet T1 final candidates: ONE cross-family review call to gpt-6.3-astra (coordinator ruling 12-24 13:14, item 3).

usage: call_xreview_01.py --dry  <packet sha256>     check the packet, print digests and a size estimate; send nothing
       call_xreview_01.py --mock <packet sha256> DIR run the real send/save path against canned replies, into DIR
       call_xreview_01.py --send <packet sha256>     the one real call

Derived from call_consult_r2.py (61b08dd9), GPT part only. The user message is the packet file's text, byte for byte;
no system prompt, nothing else. Effort 'max', output cap 128000, background response polled by id, so a network drop
while waiting neither loses nor repeats the call. Resend: at most one, byte-identical body, only when sending failed on
the network, HTTP 408/409/429/5xx, or the API reported status 'failed'. Trouble while polling is never answered with a
resend. Key: OPENAI_API_KEY from the environment (process, else the user environment); never printed or written.
"""
import hashlib, http.client, io, json, os, re, sys, time, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone

sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', line_buffering=True)
HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)
PACKET = os.path.join(TASK, 'PACKET_XREVIEW_T1_20261224_02.md')
MODEL, URL, EFFORT, MAX_OUT = 'gpt-6.3-astra', 'https://api.openai.com/v1/responses', 'max', 128000
TIMEOUT_S, RESEND_WAIT_S, POLL_S, POLL_FAILS = 1800, 60, 15, 240
OUT = dict(outdir='response_gpt', text='RESPONSE_GPT_XREVIEW_T1.md', raw='RAW_RESPONSE_GPT_XREVIEW_T1.json',
           record='REQUEST_RECORD_GPT_XREVIEW_T1.json')
TZ8 = timezone(timedelta(hours=8))


class CallFailed(Exception):
    def __init__(self, text, resend_ok, http_status=None):
        super().__init__(text)
        self.text, self.resend_ok, self.http_status = redact(text), resend_ok, http_status


def sha(b):
    return hashlib.sha256(b).hexdigest()


def now8():
    return datetime.now(TZ8).isoformat(timespec='seconds')


def redact(s):
    return re.sub(r'sk-[A-Za-z0-9_*.\-]+', 'sk-REDACTED', str(s))[:2000]


def write_excl(path, data):
    with open(path, 'xb') as f:
        f.write(data)


def build_message(want):
    b = open(PACKET, 'rb').read()
    if sha(b) != want:
        sys.exit('STOP packet digest observed %s expected %s' % (sha(b), want))
    return b, b.decode('utf-8')


def get_key():
    val = os.environ.get('OPENAI_API_KEY')
    if not val:
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment') as h:
                val = winreg.QueryValueEx(h, 'OPENAI_API_KEY')[0]
        except OSError:
            val = None
    if not val:
        sys.exit('STOP: OPENAI_API_KEY not in the environment')
    return val


def attempt(message, key, opener=None, wait=True):
    body = json.dumps({'model': MODEL, 'input': message, 'reasoning': {'effort': EFFORT},
                       'max_output_tokens': MAX_OUT, 'background': True}, ensure_ascii=False).encode('utf-8')
    op = opener or urllib.request.urlopen
    auth = {'Authorization': 'Bearer ' + key}
    try:
        with op(urllib.request.Request(URL, data=body, method='POST',
                                       headers=dict(auth, **{'Content-Type': 'application/json'})), timeout=TIMEOUT_S) as r:
            final = json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise CallFailed('HTTP %s %s' % (e.code, e.read().decode('utf-8', 'replace')),
                         e.code in (408, 409, 429) or e.code >= 500, e.code)
    except (OSError, http.client.HTTPException, ValueError) as e:
        raise CallFailed('%s: %s' % (type(e).__name__, e), True)
    rid = final.get('id')
    print('%s accepted: id %s status %s' % (now8(), rid, final.get('status')))
    fails, polls, poll_errors = 0, 0, []
    while final.get('status') in ('queued', 'in_progress'):
        if wait:
            time.sleep(POLL_S)
        polls += 1
        try:
            with op(urllib.request.Request(URL + '/' + rid, headers=auth), timeout=120) as r:
                final, fails = json.loads(r.read()), 0
        except (OSError, http.client.HTTPException, ValueError) as e:  # HTTPError is an OSError
            fails += 1
            poll_errors.append('%s %s' % (now8(), redact(e)[:200]))
            print('poll %d failed (%d in a row): %s' % (polls, fails, poll_errors[-1]))
            if fails >= POLL_FAILS:
                raise CallFailed('polling failed %d times in a row; response id %s may still finish; not resent'
                                 % (fails, rid), False)
    if final.get('status') not in ('completed', 'incomplete'):
        raise CallFailed('status %s: %s (id %s)' % (final.get('status'), json.dumps(final.get('error')), rid),
                         final.get('status') == 'failed', 200)
    msgs = [o for o in final.get('output') or [] if o.get('type') == 'message']
    text = ''.join(c.get('text', '') for o in msgs for c in o.get('content') or [] if c.get('type') == 'output_text')
    return dict(text=text, raw=json.dumps(final, ensure_ascii=False, indent=2).encode('utf-8'), body=body,
                finish=final.get('status'), model=final.get('model'), id=rid, usage=final.get('usage'),
                extra={'output_item_types': [o.get('type') for o in final.get('output') or []],
                       'message_items': len(msgs), 'incomplete_details': final.get('incomplete_details'),
                       'reasoning_returned': final.get('reasoning'), 'polls': polls, 'poll_errors': poll_errors})


def run(outdir, key, want, fake=None):
    """Send (or mock), save, return exit code: 0 normal end, 3 answer not ended normally, 4 no answer."""
    pb, message = build_message(want)
    os.makedirs(outdir, exist_ok=True)
    for n in (OUT['text'], OUT['record'], OUT['raw']):
        if os.path.exists(os.path.join(outdir, n)):
            sys.exit('STOP: output already exists: %s' % n)
    rec = {'model_requested': MODEL, 'endpoint': URL,
           'parameters': {'effort': EFFORT, 'max_output_tokens': MAX_OUT, 'transport': 'background, polled by id',
                          'temperature/top_p': 'not sent (API default)', 'system_prompt': 'none'},
           'parameters_source': 'same as the 12-20 round-two consult: highest effort, 128000 output cap',
           'packet': os.path.basename(PACKET), 'packet_sha256': sha(pb), 'packet_bytes': len(pb),
           'user_message_is_packet_text': True,
           'script_sha256': sha(open(os.path.abspath(__file__), 'rb').read()), 'attempts': [], 'request_start': now8()}
    if fake:
        rec['mock'] = True
    res, t0 = None, time.time()
    for n in (1, 2):
        a = {'attempt': n, 'start': now8()}
        rec['attempts'].append(a)
        try:
            res = attempt(message, key, fake, wait=not fake)
            a.update(end=now8(), result='response received')
            break
        except CallFailed as e:
            a.update(end=now8(), result='failed', http_status=e.http_status, error=e.text, resend_allowed=e.resend_ok)
            print('attempt %d failed (http %s, resend allowed %s): %s' % (n, e.http_status, e.resend_ok, e.text[:300]))
            if not e.resend_ok or n == 2:
                break
            time.sleep(0 if fake else RESEND_WAIT_S)
    rec.update(request_end=now8(), elapsed_s=round(time.time() - t0, 1))
    code = 4
    if res:
        tb = res['text'].encode('utf-8')
        write_excl(os.path.join(outdir, OUT['text']), tb)
        write_excl(os.path.join(outdir, OUT['raw']), res['raw'])
        sent = json.loads(res['body'])
        rec.update(request_body_sha256=sha(res['body']), request_body_bytes=len(res['body']),
                   request_body_fields=sorted(sent), user_message_in_body_matches=(sent['input'] == message),
                   model_returned=res['model'], response_id=res['id'], finish_reason=res['finish'],
                   finished_normally=(res['finish'] == 'completed'), usage=res['usage'], **res['extra'])
        rec.update(response_file=OUT['text'], response_sha256=sha(tb), response_bytes=len(tb),
                   response_chars=len(res['text']), raw_file=OUT['raw'], raw_sha256=sha(res['raw']))
        code = 0 if rec['finished_normally'] and tb else 3
    rb = (json.dumps(rec, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    write_excl(os.path.join(outdir, OUT['record']), rb)
    print('finish %s | model %s | reasoning returned %s | usage %s' % (
        rec.get('finish_reason'), rec.get('model_returned'), json.dumps(rec.get('reasoning_returned')),
        json.dumps(rec.get('usage'))))
    print('packet sha256 %s | request body sha256 %s | message in body matches: %s' % (
        rec['packet_sha256'], rec.get('request_body_sha256'), rec.get('user_message_in_body_matches')))
    print('response sha256 %s (%s chars) | record sha256 %s | exit %d' % (
        rec.get('response_sha256'), rec.get('response_chars'), sha(rb), code))
    return code


def mock_opener(scenario):
    calls, polls = [], []

    def opener(req, timeout):
        def reply(status, **kw):
            return io.BytesIO(json.dumps(dict({'id': 'resp_MOCK', 'model': 'mock-model', 'status': status}, **kw)).encode())
        if req.data is not None:
            calls.append(req.data)
            if scenario == 'bad_request':
                raise urllib.error.HTTPError(req.full_url, 400, 'Bad Request', {}, io.BytesIO(b'{"error":{"message":"mock sk-abc123"}}'))
            if scenario == 'resend' and len(calls) == 1:
                raise urllib.error.URLError('mock connection reset')
            return reply('queued')
        polls.append(req.full_url)
        if scenario == 'poll_dead' or (scenario == 'poll_drop' and len(polls) in (2, 3)):
            raise urllib.error.URLError('mock network down')
        if len(polls) < 5:
            return reply('in_progress')
        cut = scenario == 'truncated'
        return reply('incomplete' if cut else 'completed',
                     incomplete_details={'reason': 'max_output_tokens'} if cut else None, reasoning={'effort': EFFORT},
                     output=[{'type': 'reasoning'}, {'type': 'message', 'content': [{'type': 'output_text', 'text': '发现 1：模拟\n'}]}],
                     usage={'input_tokens': 1, 'output_tokens': 9})
    return opener, calls


def mock(base, want):
    global POLL_FAILS
    POLL_FAILS = 4  # the dead-poll case ends after 4 failures instead of 240; nothing else changes
    expected = {'normal': (0, 1), 'truncated': (3, 1), 'resend': (0, 2), 'bad_request': (4, 1),
                'poll_drop': (0, 1), 'poll_dead': (4, 1)}
    bad = total = 0
    for sc, (ecode, ecalls) in expected.items():
        out = os.path.join(base, sc)
        fake, calls = mock_opener(sc)
        code = run(out, 'mock-key', want, fake)
        rec_text = open(os.path.join(out, OUT['record']), encoding='utf-8').read()
        rec = json.loads(rec_text)
        checks = [('exit code', code, ecode), ('sends made', len(calls), ecalls),
                  ('identical bodies', len(set(calls)), 1), ('key text in record', 'sk-abc123' in rec_text, False)]
        if ecode != 4:
            checks += [('message in body matches', rec['user_message_in_body_matches'], True),
                       ('reply text', open(os.path.join(out, OUT['text']), encoding='utf-8', newline='').read(), '发现 1：模拟\n')]
        for name, obs, exp in checks:
            total += 1
            bad += obs != exp
            print('  [%s] %s: observed %r expected %r %s' % (sc, name, obs, exp, 'OK' if obs == exp else 'FAIL'))
    print('MOCK: checks %d, failures %d' % (total, bad))
    return 1 if bad else 0


def main():
    mode, want = (sys.argv + ['', ''])[1:3]
    if mode not in ('--dry', '--mock', '--send') or not re.fullmatch('[0-9a-f]{64}', want):
        sys.exit(__doc__)
    if mode == '--mock':
        return mock(sys.argv[3], want)
    pb, message = build_message(want)
    ascii_n = sum(1 for ch in message if ord(ch) < 128)
    print('script sha256 %s' % sha(open(os.path.abspath(__file__), 'rb').read()))
    print('packet %s bytes %d sha256 %s | chars %d ascii %d other %d | rough token estimate %d' % (
        os.path.basename(PACKET), len(pb), sha(pb), len(message), ascii_n, len(message) - ascii_n,
        round(ascii_n / 3.5 + (len(message) - ascii_n) * 1.2)))
    key = get_key()
    print('model %s effort %s max output %d | key present: %s' % (MODEL, EFFORT, MAX_OUT, bool(key)))
    if mode == '--dry':
        print('DRY: nothing sent, nothing written')
        return 0
    return run(os.path.join(TASK, OUT['outdir']), key, want)


if __name__ == '__main__':
    sys.exit(main())
