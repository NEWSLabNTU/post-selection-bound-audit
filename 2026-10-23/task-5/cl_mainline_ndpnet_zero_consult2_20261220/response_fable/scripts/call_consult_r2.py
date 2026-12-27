"""NDPNet zero-criterion consult, second round: relay one fixed message to ONE model per run (dispatch 3897a7cb).

usage: call_consult_r2.py fable|gpt --dry          build the request, print digests, send nothing, write nothing
       call_consult_r2.py fable|gpt --mock DIR     run the real send/save path against canned replies, into DIR
       call_consult_r2.py fable|gpt --send         the one real call

Derived from round one's call_consult.py (1e032c9b). User message, parts separated by exactly one blank line:
  opening (extracted from the digest-checked dispatch) / round-two packet / header line 1 + round-one packet /
  header line 2 + round-one Fable answer / header line 3 + round-one GPT answer.
  A header line is followed directly by its text (alternative reading, not used: a blank line there too).
No system prompt, nothing else. Effort: the highest level each API accepts ('max'); output cap: each model's limit (128000).
GPT runs as a background response that is polled by id, so a network drop while waiting neither loses nor repeats the call.
Resend: at most one, byte-identical body, only when sending failed on the network, HTTP 408/409/429/5xx, a broken stream,
or the API reported status 'failed'. Trouble while polling is never answered with a resend.
Keys: ANTHROPIC_API_KEY / OPENAI_API_KEY from the environment (process, else the user environment); never printed or
written; error texts are redacted.
"""
import hashlib, http.client, json, os, re, sys, time, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone

for _k in ('ANTHROPIC_BASE_URL', 'ANTHROPIC_AUTH_TOKEN', 'ANTHROPIC_CUSTOM_HEADERS', 'ANTHROPIC_PROFILE'):
    os.environ.pop(_k, None)  # this process only: the host app's own settings must not steer the call
import anthropic
import httpx

sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace', line_buffering=True)
HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(os.path.dirname(HERE))
R1 = os.path.join(os.path.dirname(TASK), 'cl_mainline_ndpnet_zero_consult_20261219')
DISPATCH = os.path.join(TASK, 'DISPATCH_API_R2_NDPNET_ZERO_CRITERION_20261220.md')
DISPATCH_SHA = '3897a7cb181f627d278727992758606b8193132874830e3f46127fd8d5f59227'
PARTS = [  # C01-C04 of the dispatch, in message order
    (os.path.join(TASK, 'PACKET_R2_NDPNET_ZERO_CRITERION_20261220.md'),
     'e8b26ef22c010c9fb22e954eb52c0e919769a7a4e72c139e83ce1ab8c9e18568'),
    (os.path.join(R1, 'PACKET_NDPNET_ZERO_CRITERION_20261219.md'),
     'd3f75bedef788f274f3d1245ae46f8b4fc86516a0ce182161f9da8b0aa64134f'),
    (os.path.join(R1, 'response_fable', 'RESPONSE_FABLE.md'),
     '4b09e7c617b7855ad6d04d9a0c8b781c31310174a7cc3d5c0d56117ad28ae559'),
    (os.path.join(R1, 'response_gpt63astra', 'RESPONSE_GPT63ASTRA.md'),
     '0f3600c30ca526729f722bc2b472f5730c36243eaf14cd3821fbb000ea2656fb'),
]
EFFORT, MAX_OUT, TIMEOUT_S, RESEND_WAIT_S, POLL_S, POLL_FAILS = 'max', 128000, 1800, 60, 15, 240
CFG = {
    'fable': dict(model='claude-fable-5-2', key='ANTHROPIC_API_KEY', url='https://api.anthropic.com',
                  outdir='response_fable', text='RESPONSE_FABLE_R2.md', raw='RAW_MESSAGE_FABLE_R2.json',
                  record='REQUEST_RECORD_FABLE_R2.json', ok='end_turn'),
    'gpt': dict(model='gpt-6.3-astra', key='OPENAI_API_KEY', url='https://api.openai.com/v1/responses',
                outdir='response_gpt', text='RESPONSE_GPT_R2.md', raw='RAW_RESPONSE_GPT_R2.json',
                record='REQUEST_RECORD_GPT_R2.json', ok='completed'),
}
TZ8 = timezone(timedelta(hours=8))


class CallFailed(Exception):
    def __init__(self, text, resend_ok, http_status=None, partial=''):
        super().__init__(text)
        self.text, self.resend_ok, self.http_status, self.partial = redact(text), resend_ok, http_status, partial


def sha(b):
    return hashlib.sha256(b).hexdigest()


def now8():
    return datetime.now(TZ8).isoformat(timespec='seconds')


def redact(s):
    return re.sub(r'sk-[A-Za-z0-9_*.\-]+', 'sk-REDACTED', str(s))[:2000]


def write_excl(path, data):
    with open(path, 'xb') as f:
        f.write(data)


def build_message():
    d = open(DISPATCH, 'rb').read()
    blobs = [open(p, 'rb').read() for p, _ in PARTS]
    got, want = [sha(d)] + [sha(b) for b in blobs], [DISPATCH_SHA] + [s for _, s in PARTS]
    if got != want:
        sys.exit('STOP digest mismatch: observed %s expected %s' % (got, want))
    text = d.decode('utf-8')
    opening = re.findall(r'固定的开场白，逐字如下：`([^`\n]+)`', text)
    heads = re.findall(r'单独一行 `(===== 附件[^`\n]+ =====)`', text)
    if len(opening) != 1 or len(heads) != 3:
        sys.exit('STOP: opening found %d times (expected 1), header lines %d (expected 3)' % (len(opening), len(heads)))
    t = [b.decode('utf-8') for b in blobs]
    sections = [opening[0], t[0]] + [h + '\n' + x for h, x in zip(heads, t[1:])]
    message = ''
    for i, s in enumerate(sections):
        message += s
        if i < len(sections) - 1:  # exactly one blank line between parts
            message += '\n' if s.endswith('\n') else '\n\n'
    return opening[0], heads, blobs, message


def get_key(name):
    val = os.environ.get(name)
    if not val:
        import winreg
        try:
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment') as h:
                val = winreg.QueryValueEx(h, name)[0]
        except OSError:
            val = None
    if not val:
        sys.exit('STOP: %s not in the environment' % name)
    return val


# ---- one attempt per provider: returns dict(text, raw, body, finish, model, id, usage, extra) or raises CallFailed

def attempt_fable(cfg, message, key, transport=None, wait=True):
    bodies, parts = [], []
    hc = anthropic.DefaultHttpxClient(event_hooks={'request': [lambda r: bodies.append(r.read())]},
                                      **({'transport': transport} if transport else {}))
    client = anthropic.Anthropic(api_key=key, base_url=cfg['url'], max_retries=0, http_client=hc,
                                 timeout=httpx.Timeout(TIMEOUT_S, connect=30.0))
    try:
        with client.messages.stream(model=cfg['model'], max_tokens=MAX_OUT, output_config={'effort': EFFORT},
                                    messages=[{'role': 'user', 'content': message}]) as stream:
            for t in stream.text_stream:
                parts.append(t)
            m = stream.get_final_message()
    except anthropic.APIStatusError as e:
        s = e.status_code
        raise CallFailed('HTTP %s %s' % (s, e), s in (200, 408, 409, 429) or s >= 500, s, ''.join(parts))
    except (anthropic.APIConnectionError, httpx.HTTPError) as e:
        raise CallFailed('%s: %s' % (type(e).__name__, e), True, None, ''.join(parts))
    finally:
        client.close()
    text = ''.join(b.text for b in m.content if b.type == 'text')
    return dict(text=text, raw=m.to_json().encode('utf-8'), body=bodies[-1], finish=m.stop_reason, model=m.model,
                id=m.id, usage=json.loads(m.usage.to_json()),
                extra={'content_block_types': [b.type for b in m.content],
                       'stop_details': json.loads(m.to_json()).get('stop_details')})


def attempt_gpt(cfg, message, key, opener=None, wait=True, effort=None, max_out=None):
    body = json.dumps({'model': cfg['model'], 'input': message, 'reasoning': {'effort': effort or EFFORT},
                       'max_output_tokens': max_out or MAX_OUT, 'background': True}, ensure_ascii=False).encode('utf-8')
    op = opener or urllib.request.urlopen
    auth = {'Authorization': 'Bearer ' + key}
    try:
        with op(urllib.request.Request(cfg['url'], data=body, method='POST',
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
            with op(urllib.request.Request(cfg['url'] + '/' + rid, headers=auth), timeout=120) as r:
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


def run(which, outdir, key, fake=None):
    """Send (or mock), save, return exit code: 0 normal end, 3 answer not ended normally, 4 no answer."""
    cfg = CFG[which]
    opening, heads, blobs, message = build_message()
    mb = message.encode('utf-8')
    os.makedirs(outdir, exist_ok=True)
    for n in (cfg['text'], cfg['record'], cfg['raw']):
        if os.path.exists(os.path.join(outdir, n)):
            sys.exit('STOP: output already exists: %s' % n)
    rec = {
        'provider': which, 'model_requested': cfg['model'], 'endpoint': cfg['url'],
        'parameters': {'effort': EFFORT, 'max_output_tokens': MAX_OUT,
                       'transport': 'stream' if which == 'fable' else 'background, polled by id',
                       'temperature/top_p/top_k': 'not sent (API default)', 'system_prompt': 'none',
                       'thinking': 'not sent (API default)' if which == 'fable' else 'n/a'},
        'parameters_source': 'dispatch, how-to-send item 5: highest effort the API allows, output cap large enough',
        'dispatch_sha256': DISPATCH_SHA,
        'parts': [{'file': os.path.relpath(p, os.path.dirname(TASK)), 'sha256': sha(b), 'bytes': len(b)}
                  for (p, _), b in zip(PARTS, blobs)],
        'opening_sha256': sha(opening.encode('utf-8')), 'header_lines': heads,
        'user_message_sha256': sha(mb), 'user_message_bytes': len(mb),
        'script_sha256': sha(open(os.path.abspath(__file__), 'rb').read()), 'attempts': [], 'request_start': now8(),
    }
    if fake:
        rec['mock'] = True
    res, t0 = None, time.time()
    for n in (1, 2):
        a = {'attempt': n, 'start': now8()}
        rec['attempts'].append(a)
        try:
            res = (attempt_fable if which == 'fable' else attempt_gpt)(cfg, message, key, fake, wait=not fake)
            a.update(end=now8(), result='response received')
            break
        except CallFailed as e:
            a.update(end=now8(), result='failed', http_status=e.http_status, error=e.text, resend_allowed=e.resend_ok)
            print('attempt %d failed (http %s, resend allowed %s): %s' % (n, e.http_status, e.resend_ok, e.text[:300]))
            if e.partial:
                pn = 'PARTIAL_attempt%d.txt' % n
                write_excl(os.path.join(outdir, pn), e.partial.encode('utf-8'))
                a['partial_text_file'] = pn
            if not e.resend_ok or n == 2:
                break
            time.sleep(0 if fake else RESEND_WAIT_S)
    rec.update(request_end=now8(), elapsed_s=round(time.time() - t0, 1))
    code = 4
    if res:
        tb = res['text'].encode('utf-8')
        write_excl(os.path.join(outdir, cfg['text']), tb)
        write_excl(os.path.join(outdir, cfg['raw']), res['raw'])
        sent = json.loads(res['body'])
        content = sent['messages'][0]['content'] if which == 'fable' else sent['input']
        rec.update(request_body_sha256=sha(res['body']), request_body_bytes=len(res['body']),
                   request_body_fields=sorted(sent), user_message_in_body_matches=(content == message),
                   model_returned=res['model'], response_id=res['id'], finish_reason=res['finish'],
                   finished_normally=(res['finish'] == cfg['ok']), usage=res['usage'], **res['extra'])
        rec.update(response_file=cfg['text'], response_sha256=sha(tb), response_bytes=len(tb),
                   response_chars=len(res['text']), raw_file=cfg['raw'], raw_sha256=sha(res['raw']))
        code = 0 if rec['finished_normally'] and tb else 3
    rb = (json.dumps(rec, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    write_excl(os.path.join(outdir, cfg['record']), rb)
    print('%s: finish %s | model %s | reasoning setting returned %s | usage %s' % (
        which, rec.get('finish_reason'), rec.get('model_returned'), json.dumps(rec.get('reasoning_returned')),
        json.dumps(rec.get('usage'))))
    print('user message sha256 %s | request body sha256 %s | message in body matches: %s' % (
        rec['user_message_sha256'], rec.get('request_body_sha256'), rec.get('user_message_in_body_matches')))
    print('response sha256 %s (%s chars) | record sha256 %s | exit %d' % (
        rec.get('response_sha256'), rec.get('response_chars'), sha(rb), code))
    return code


# ---- canned replies for --mock (same send and save code as --send)

def mock_fable(scenario):
    calls = []

    def sse(stop):
        evs = [('message_start', {'message': {'id': 'msg_MOCK', 'type': 'message', 'role': 'assistant', 'content': [],
                                              'model': 'mock-model', 'stop_reason': None, 'stop_sequence': None,
                                              'usage': {'input_tokens': 1, 'output_tokens': 1}}}),
               ('content_block_start', {'index': 0, 'content_block': {'type': 'thinking', 'thinking': '', 'signature': ''}}),
               ('content_block_stop', {'index': 0}),
               ('content_block_start', {'index': 1, 'content_block': {'type': 'text', 'text': ''}}),
               ('content_block_delta', {'index': 1, 'delta': {'type': 'text_delta', 'text': '第 1 题：'}}),
               ('content_block_delta', {'index': 1, 'delta': {'type': 'text_delta', 'text': '模拟\n'}}),
               ('content_block_stop', {'index': 1}),
               ('message_delta', {'delta': {'stop_reason': stop, 'stop_sequence': None}, 'usage': {'output_tokens': 9}}),
               ('message_stop', {})]
        return ''.join('event: %s\ndata: %s\n\n' % (t, json.dumps(dict(d, type=t))) for t, d in evs).encode()

    def handler(request):
        calls.append(request.read())
        if scenario == 'bad_request':
            return httpx.Response(400, json={'type': 'error', 'error': {'type': 'invalid_request_error', 'message': 'mock sk-abc123'}})
        if scenario == 'resend' and len(calls) == 1:
            return httpx.Response(529, json={'type': 'error', 'error': {'type': 'overloaded_error', 'message': 'mock'}})
        return httpx.Response(200, headers={'content-type': 'text/event-stream'},
                              content=sse('max_tokens' if scenario == 'truncated' else 'end_turn'))
    return httpx.MockTransport(handler), calls


def mock_gpt(scenario):
    import io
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
                     output=[{'type': 'reasoning'}, {'type': 'message', 'content': [{'type': 'output_text', 'text': '第 1 题：模拟\n'}]}],
                     usage={'input_tokens': 1, 'output_tokens': 9})
    return opener, calls


def mock(which, base):
    expected = {'normal': (0, 1), 'truncated': (3, 1), 'resend': (0, 2), 'bad_request': (4, 1)}
    if which == 'gpt':
        expected.update(poll_drop=(0, 1), poll_dead=(4, 1))
    bad = total = 0
    for sc, (ecode, ecalls) in expected.items():
        out = os.path.join(base, which, sc)
        fake, calls = (mock_fable if which == 'fable' else mock_gpt)(sc)
        code = run(which, out, 'mock-key', fake)
        rec_text = open(os.path.join(out, CFG[which]['record']), encoding='utf-8').read()
        rec = json.loads(rec_text)
        checks = [('exit code', code, ecode), ('sends made', len(calls), ecalls),
                  ('identical bodies', len(set(calls)), 1), ('key text in record', 'sk-abc123' in rec_text, False)]
        if ecode != 4:
            checks += [('message in body matches', rec['user_message_in_body_matches'], True),
                       ('reply text', open(os.path.join(out, CFG[which]['text']), encoding='utf-8', newline='').read(), '第 1 题：模拟\n')]
        for name, obs, exp in checks:
            total += 1
            bad += obs != exp
            print('  [%s/%s] %s: observed %r expected %r %s' % (which, sc, name, obs, exp, 'OK' if obs == exp else 'FAIL'))
    print('MOCK %s: checks %d, failures %d' % (which, total, bad))
    return 1 if bad else 0


def main():
    which, mode = (sys.argv + ['', ''])[1:3]
    if which not in CFG or mode not in ('--dry', '--mock', '--send'):
        sys.exit(__doc__)
    if mode == '--mock':
        return mock(which, sys.argv[3])
    opening, heads, blobs, message = build_message()
    mb = message.encode('utf-8')
    print('script sha256 %s' % sha(open(os.path.abspath(__file__), 'rb').read()))
    print('opening: %s' % opening)
    print('header lines: %s' % heads)
    print('message %d bytes sha256 %s' % (len(mb), sha(mb)))
    key = get_key(CFG[which]['key'])
    print('model %s effort %s max output %d | key present: %s | anthropic SDK %s' % (
        CFG[which]['model'], EFFORT, MAX_OUT, bool(key), anthropic.__version__))
    if mode == '--dry':
        print('DRY: nothing sent, nothing written')
        return 0
    return run(which, os.path.join(TASK, CFG[which]['outdir']), key)


if __name__ == '__main__':
    sys.exit(main())
