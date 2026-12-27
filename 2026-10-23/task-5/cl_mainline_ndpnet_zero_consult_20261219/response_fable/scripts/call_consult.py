"""NDPNet zero-criterion consult: relay the packet, unchanged, to ONE model per run (dispatch e303d32b).

usage: call_consult.py fable|gpt --dry          build the request, print digests, send nothing, write nothing
       call_consult.py fable|gpt --mock DIR     run the real send/save path against canned replies, into DIR
       call_consult.py fable|gpt --send         the one real call

User message = fixed opening (extracted from the digest-checked dispatch) + one blank line + packet bytes as UTF-8.
No system prompt, nothing else. Owner in chat 2026-12-19: effort high and output cap 60000 tokens for both models;
the second call (GPT-6.3 Astra) is the owner's addition to the dispatch.
Retry: at most one, byte-identical body, only for network errors, HTTP 408/409/429/5xx or a broken stream.
Other HTTP errors (bad key, bad request) stop at once. Keys: ANTHROPIC_API_KEY / OPENAI_API_KEY from the environment
(process, else the user environment); never printed or written; error texts are redacted.
"""
import hashlib, http.client, json, os, re, sys, time, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone

for _k in ('ANTHROPIC_BASE_URL', 'ANTHROPIC_AUTH_TOKEN', 'ANTHROPIC_CUSTOM_HEADERS', 'ANTHROPIC_PROFILE'):
    os.environ.pop(_k, None)  # this process only: the host app's own settings must not steer the call
import anthropic
import httpx

sys.stdout.reconfigure(encoding='utf-8', errors='backslashreplace')
HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(os.path.dirname(HERE))
DISPATCH = os.path.join(TASK, 'DISPATCH_FABLE_NDPNET_ZERO_CRITERION_20261219.md')
PACKET = os.path.join(TASK, 'PACKET_NDPNET_ZERO_CRITERION_20261219.md')
DISPATCH_SHA = 'e303d32baa087c20d0780375e6f655da2a1ac7e2457b18222cd12efc33d2ac32'
PACKET_SHA = 'd3f75bedef788f274f3d1245ae46f8b4fc86516a0ce182161f9da8b0aa64134f'
EFFORT, MAX_OUT, TIMEOUT_S, RETRY_WAIT_S = 'high', 60000, 1800, 60
CFG = {
    'fable': dict(model='claude-fable-5-2', key='ANTHROPIC_API_KEY', url='https://api.anthropic.com',
                  outdir='response_fable', text='RESPONSE_FABLE.md', raw='RAW_MESSAGE_FABLE.json', ok='end_turn'),
    'gpt': dict(model='gpt-6.3-astra', key='OPENAI_API_KEY', url='https://api.openai.com/v1/responses',
                outdir='response_gpt63astra', text='RESPONSE_GPT63ASTRA.md', raw='RAW_RESPONSE_GPT63ASTRA.json',
                ok='completed'),
}
RECORD = 'REQUEST_RECORD.json'
TZ8 = timezone(timedelta(hours=8))


class CallFailed(Exception):
    def __init__(self, text, retryable, http_status=None, partial=''):
        super().__init__(text)
        self.text, self.retryable, self.http_status, self.partial = redact(text), retryable, http_status, partial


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
    d, p = open(DISPATCH, 'rb').read(), open(PACKET, 'rb').read()
    if sha(d) != DISPATCH_SHA or sha(p) != PACKET_SHA:
        sys.exit('STOP digest mismatch: dispatch %s packet %s' % (sha(d), sha(p)))
    found = re.findall(r'固定的开场白，逐字如下：`([^`\n]+)`', d.decode('utf-8'))
    if len(found) != 1:
        sys.exit('STOP: opening paragraph found %d times, expected 1' % len(found))
    return found[0], p, found[0] + '\n\n' + p.decode('utf-8')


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

def attempt_fable(cfg, message, key, transport=None):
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


def attempt_gpt(cfg, message, key, opener=None):
    body = json.dumps({'model': cfg['model'], 'input': message, 'reasoning': {'effort': EFFORT},
                       'max_output_tokens': MAX_OUT, 'stream': True}, ensure_ascii=False).encode('utf-8')
    req = urllib.request.Request(cfg['url'], data=body, method='POST', headers={
        'Content-Type': 'application/json', 'Accept': 'text/event-stream', 'Authorization': 'Bearer ' + key})
    final, parts = None, []
    try:
        with (opener or urllib.request.urlopen)(req, timeout=TIMEOUT_S) as r:
            for line in r:
                if not line.startswith(b'data:'):
                    continue
                data = line[5:].strip()
                if data == b'[DONE]':
                    break
                ev = json.loads(data)
                if ev.get('type') == 'response.output_text.delta':
                    parts.append(ev.get('delta', ''))
                elif ev.get('type') in ('response.completed', 'response.incomplete', 'response.failed'):
                    final = ev['response']
                elif ev.get('type') == 'error':
                    raise CallFailed('stream error event: %s' % json.dumps(ev), True, 200, ''.join(parts))
    except urllib.error.HTTPError as e:
        raise CallFailed('HTTP %s %s' % (e.code, e.read().decode('utf-8', 'replace')),
                         e.code in (408, 409, 429) or e.code >= 500, e.code)
    except (OSError, http.client.HTTPException, ValueError) as e:
        raise CallFailed('%s: %s' % (type(e).__name__, e), True, None, ''.join(parts))
    if final is None:
        raise CallFailed('stream ended without a final response event', True, 200, ''.join(parts))
    if final.get('status') == 'failed':
        raise CallFailed('response.failed: %s' % json.dumps(final.get('error')), True, 200, ''.join(parts))
    msgs = [o for o in final.get('output') or [] if o.get('type') == 'message']
    text = ''.join(c.get('text', '') for o in msgs for c in o.get('content') or [] if c.get('type') == 'output_text')
    return dict(text=text, raw=json.dumps(final, ensure_ascii=False, indent=2).encode('utf-8'), body=body,
                finish=final.get('status'), model=final.get('model'), id=final.get('id'), usage=final.get('usage'),
                extra={'output_item_types': [o.get('type') for o in final.get('output') or []],
                       'message_items': len(msgs), 'incomplete_details': final.get('incomplete_details'),
                       'reasoning_returned': final.get('reasoning')})


def run(which, outdir, key, fake=None, wait=RETRY_WAIT_S):
    """Send (or mock), save, return exit code: 0 normal end, 3 answer not ended normally, 4 no answer."""
    cfg = CFG[which]
    opening, packet, message = build_message()
    os.makedirs(outdir, exist_ok=True)
    for n in (cfg['text'], RECORD, cfg['raw']):
        if os.path.exists(os.path.join(outdir, n)):
            sys.exit('STOP: output already exists: %s' % n)
    rec = {
        'provider': which, 'model_requested': cfg['model'], 'endpoint': cfg['url'],
        'parameters': {'effort': EFFORT, 'max_output_tokens': MAX_OUT, 'stream': True,
                       'temperature/top_p/top_k': 'not sent (API default)', 'system_prompt': 'none',
                       'thinking': 'not sent (API default)' if which == 'fable' else 'n/a'},
        'parameters_source': 'effort and output cap: owner in chat 2026-12-19'
                             + ('' if which == 'fable' else '; this whole call is the owner\'s addition to the dispatch'),
        'dispatch_sha256': DISPATCH_SHA, 'packet_sha256': sha(packet), 'packet_bytes': len(packet),
        'opening_sha256': sha(opening.encode('utf-8')), 'user_message_sha256': sha(message.encode('utf-8')),
        'user_message_bytes': len(message.encode('utf-8')),
        'script_sha256': sha(open(os.path.abspath(__file__), 'rb').read()), 'attempts': [],
        'request_start': now8(),
    }
    if fake:
        rec['mock'] = True
    res, t0 = None, time.time()
    for n in (1, 2):
        a = {'attempt': n, 'start': now8()}
        rec['attempts'].append(a)
        try:
            res = (attempt_fable if which == 'fable' else attempt_gpt)(cfg, message, key, fake)
            a.update(end=now8(), result='response received')
            break
        except CallFailed as e:
            a.update(end=now8(), result='failed', http_status=e.http_status, error=e.text, retryable=e.retryable)
            print('attempt %d failed (http %s, retryable %s): %s' % (n, e.http_status, e.retryable, e.text[:300]))
            if e.partial:
                pn = 'PARTIAL_attempt%d.txt' % n
                write_excl(os.path.join(outdir, pn), e.partial.encode('utf-8'))
                a['partial_text_file'] = pn
            if not e.retryable or n == 2:
                break
            time.sleep(wait)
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
    write_excl(os.path.join(outdir, RECORD), rb)
    print('%s: finish %s | model %s | usage %s' % (which, rec.get('finish_reason'), rec.get('model_returned'),
                                                  json.dumps(rec.get('usage'))))
    print('request body sha256 %s | message in body matches: %s' % (rec.get('request_body_sha256'),
                                                                   rec.get('user_message_in_body_matches')))
    print('response sha256 %s (%s chars) | record sha256 %s' % (rec.get('response_sha256'),
                                                                rec.get('response_chars'), sha(rb)))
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
        if scenario == 'retry' and len(calls) == 1:
            return httpx.Response(529, json={'type': 'error', 'error': {'type': 'overloaded_error', 'message': 'mock'}})
        return httpx.Response(200, headers={'content-type': 'text/event-stream'},
                              content=sse('max_tokens' if scenario == 'truncated' else 'end_turn'))
    return httpx.MockTransport(handler), calls


def mock_gpt(scenario):
    calls = []

    class Reply(list):
        def __enter__(self):
            return self

        def __exit__(self, *a):
            return False

    def opener(req, timeout):
        calls.append(req.data)
        if scenario == 'bad_request':
            import io
            raise urllib.error.HTTPError(req.full_url, 400, 'Bad Request', {}, io.BytesIO(b'{"error":{"message":"mock sk-abc123"}}'))
        if scenario == 'retry' and len(calls) == 1:
            raise urllib.error.URLError('mock connection reset')
        cut = scenario == 'truncated'
        resp = {'id': 'resp_MOCK', 'model': 'mock-model', 'status': 'incomplete' if cut else 'completed',
                'incomplete_details': {'reason': 'max_output_tokens'} if cut else None, 'reasoning': {'effort': EFFORT},
                'output': [{'type': 'reasoning'}, {'type': 'message', 'content': [{'type': 'output_text', 'text': '第 1 题：模拟\n'}]}],
                'usage': {'input_tokens': 1, 'output_tokens': 9}}
        evs = [{'type': 'response.created'}, {'type': 'response.output_text.delta', 'delta': '第 1 题：'},
               {'type': 'response.incomplete' if cut else 'response.completed', 'response': resp}]
        return Reply(('data: %s\n' % json.dumps(e)).encode() for e in evs)
    return opener, calls


def mock(which, base):
    expected = {'normal': (0, 1), 'truncated': (3, 1), 'retry': (0, 2), 'bad_request': (4, 1)}
    bad = 0
    for sc, (ecode, ecalls) in expected.items():
        out = os.path.join(base, which, sc)
        fake, calls = (mock_fable if which == 'fable' else mock_gpt)(sc)
        code = run(which, out, 'mock-key', fake, wait=0)
        rec_text = open(os.path.join(out, RECORD), encoding='utf-8').read()
        rec = json.loads(rec_text)
        checks = [('exit code', code, ecode), ('calls made', len(calls), ecalls),
                  ('identical bodies', len(set(calls)), 1), ('key text absent from record', 'sk-abc123' in rec_text, False)]
        if ecode != 4:
            checks += [('message in body matches', rec['user_message_in_body_matches'], True),
                       ('reply text', open(os.path.join(out, CFG[which]['text']), encoding='utf-8', newline='').read(), '第 1 题：模拟\n')]
        for name, obs, exp in checks:
            bad += obs != exp
            print('  [%s/%s] %s: observed %r expected %r %s' % (which, sc, name, obs, exp, 'OK' if obs == exp else 'FAIL'))
    print('MOCK %s: failures %d' % (which, bad))
    return 1 if bad else 0


def main():
    which, mode = (sys.argv + ['', ''])[1:3]
    if which not in CFG or mode not in ('--dry', '--mock', '--send'):
        sys.exit(__doc__)
    if mode == '--mock':
        return mock(which, sys.argv[3])
    opening, packet, message = build_message()
    print('script sha256 %s' % sha(open(os.path.abspath(__file__), 'rb').read()))
    print('opening: %s' % opening)
    print('message %d bytes sha256 %s = opening + blank line + packet: %s' % (
        len(message.encode('utf-8')), sha(message.encode('utf-8')),
        message.encode('utf-8') == opening.encode('utf-8') + b'\n\n' + packet))
    key = get_key(CFG[which]['key'])
    print('model %s effort %s max output %d | key present: %s | anthropic SDK %s' % (
        CFG[which]['model'], EFFORT, MAX_OUT, bool(key), anthropic.__version__))
    if mode == '--dry':
        print('DRY: nothing sent, nothing written')
        return 0
    return run(which, os.path.join(TASK, CFG[which]['outdir']), key)


if __name__ == '__main__':
    sys.exit(main())
