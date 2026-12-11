"""7b cross-family final review: ONE call to the OpenAI Responses API (dispatch 779f842b).

Sends review_packet/INSTRUCTIONS_7B_FINAL_REVIEW.md as `instructions` and
review_packet/PACKET_7B_FINAL_REVIEW.md as `input`, both read as file bytes and
digest-checked first. Model gpt-6.2-astra (dispatch C07). reasoning.effort = high
was chosen by the owner in chat (the dispatch does not set it); max_output_tokens
is not set. The API key is read only from the environment variable OPENAI_API_KEY
and is never printed or written.

Modes:
  --dry            build and check the request, print sizes and digests, send nothing, write nothing
  --mock DIR       run the save path on a synthetic response into DIR (must be empty or absent), send nothing
  --send           send once (one identical retry only on a network error with no HTTP response)

Outputs of --send (all in this script's folder, created with exclusive mode, never overwritten):
  REVIEW_7B_APPROVAL_PACKAGE_GPT.md  reply text exactly as returned
  GPT_RECEIPT_7B.json                model, response id, status, digests, usage, local times (UTC+08:00)
  GPT_RAW_RESPONSE_7B.json           the HTTP response body exactly as returned (or the error body)
"""
import hashlib, http.client, json, os, socket, sys, time, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone

try:
    sys.stdout.reconfigure(errors='backslashreplace')
except Exception:
    pass

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(HERE)
PACKET = os.path.join(PKG, 'review_packet', 'PACKET_7B_FINAL_REVIEW.md')
INSTR = os.path.join(PKG, 'review_packet', 'INSTRUCTIONS_7B_FINAL_REVIEW.md')
PACKET_SHA = 'b35d37845d79f2eaf1f494d29d155c0e775944043a0057a36f8796f3a27a8259'  # dispatch C05
INSTR_SHA = '77094bd7005e7e418393078e45c16a7899d4caa0b7dfbb7d0aa7f0fc8246b9e2'   # dispatch C06
DISPATCH_SHA = '779f842bba460ad6d2226909a6faa50003bb2dc3d29cd26de4ac0f8d953f06f2'
MODEL = 'gpt-6.2-astra'
EFFORT = 'high'
EFFORT_SOURCE = 'owner in chat, 2026-12-06 ~22:37 UTC+08:00 (dispatch does not set reasoning effort)'
URL = 'https://api.openai.com/v1/responses'
TIMEOUT_S = 3600
OUT_REVIEW = 'REVIEW_7B_APPROVAL_PACKAGE_GPT.md'
OUT_RECEIPT = 'GPT_RECEIPT_7B.json'
OUT_RAW = 'GPT_RAW_RESPONSE_7B.json'
TZ8 = timezone(timedelta(hours=8))


def sha(b):
    return hashlib.sha256(b).hexdigest()


def now8():
    return datetime.now(TZ8).isoformat(timespec='seconds')


def load():
    pb = open(PACKET, 'rb').read()
    ib = open(INSTR, 'rb').read()
    if sha(pb) != PACKET_SHA:
        sys.exit('STOP packet digest mismatch: %s' % sha(pb))
    if sha(ib) != INSTR_SHA:
        sys.exit('STOP instructions digest mismatch: %s' % sha(ib))
    # strict UTF-8; both files start without a BOM, so the text is the bytes as-is
    return pb, ib, pb.decode('utf-8'), ib.decode('utf-8')


def build_body(instr_text, packet_text):
    body = {'model': MODEL, 'instructions': instr_text, 'input': packet_text,
            'reasoning': {'effort': EFFORT}}
    return json.dumps(body, ensure_ascii=False).encode('utf-8')


def extract_reply(resp):
    """Concatenate output_text parts of message items in order. Returns (text, n_messages, n_parts)."""
    msgs = [it for it in (resp.get('output') or []) if it.get('type') == 'message']
    texts = []
    n_parts = 0
    for m in msgs:
        parts = [c.get('text', '') for c in (m.get('content') or []) if c.get('type') == 'output_text']
        n_parts += len(parts)
        texts.append(''.join(parts))
    return '\n\n'.join(texts), len(msgs), n_parts


def write_excl(path, data):
    with open(path, 'xb') as f:
        f.write(data)


def save(outdir, raw, http_status, meta):
    """raw = response body bytes (may be None on a pure network failure)."""
    receipt = dict(meta)
    receipt['http_status'] = http_status
    review_sha = None
    if raw is not None:
        write_excl(os.path.join(outdir, OUT_RAW), raw)
        receipt['raw_response_file'] = OUT_RAW
        receipt['raw_response_sha256'] = sha(raw)
        receipt['raw_response_bytes'] = len(raw)
        try:
            resp = json.loads(raw.decode('utf-8'))
        except Exception as e:
            resp = None
            receipt['parse_error'] = repr(e)
        if isinstance(resp, dict) and http_status == 200:
            text, n_msg, n_parts = extract_reply(resp)
            tb = text.encode('utf-8')
            write_excl(os.path.join(outdir, OUT_REVIEW), tb)
            review_sha = sha(tb)
            receipt.update({
                'model_returned': resp.get('model'),
                'response_id': resp.get('id'),
                'status': resp.get('status'),
                'incomplete_details': resp.get('incomplete_details'),
                'error': resp.get('error'),
                'reasoning_returned': resp.get('reasoning'),
                'max_output_tokens_returned': resp.get('max_output_tokens'),
                'usage': resp.get('usage'),
                'reply_file': OUT_REVIEW,
                'reply_sha256': review_sha,
                'reply_bytes': len(tb),
                'reply_chars': len(text),
                'reply_message_items': n_msg,
                'reply_output_text_parts': n_parts,
                'reply_join_note': 'output_text parts joined with no separator; message items (if more than one) joined with a blank line',
            })
        elif isinstance(resp, dict):
            receipt['status'] = 'http_error'
            receipt['error'] = resp.get('error')
    else:
        receipt['status'] = 'no_response'
    rb = (json.dumps(receipt, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    write_excl(os.path.join(outdir, OUT_RECEIPT), rb)
    return receipt, sha(rb), review_sha


def base_meta(pb, ib, body):
    return {
        'dispatch_sha256': DISPATCH_SHA,
        'script_sha256': sha(open(os.path.abspath(__file__), 'rb').read()),
        'endpoint': URL,
        'model_requested': MODEL,
        'reasoning_effort_requested': EFFORT,
        'reasoning_effort_source': EFFORT_SOURCE,
        'max_output_tokens_requested': None,
        'request_fields': ['model', 'instructions', 'input', 'reasoning'],
        'packet_file': 'T5\\cl997_heldout7b_approval_package\\review_packet\\PACKET_7B_FINAL_REVIEW.md',
        'packet_sha256': sha(pb), 'packet_bytes': len(pb),
        'instructions_file': 'T5\\cl997_heldout7b_approval_package\\review_packet\\INSTRUCTIONS_7B_FINAL_REVIEW.md',
        'instructions_sha256': sha(ib), 'instructions_bytes': len(ib),
        'request_body_sha256': sha(body), 'request_body_bytes': len(body),
    }


def send_once(body, key):
    req = urllib.request.Request(URL, data=body, method='POST', headers={
        'Content-Type': 'application/json', 'Authorization': 'Bearer ' + key})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT_S) as r:
            return r.status, r.read(), None
    except urllib.error.HTTPError as e:
        try:
            return e.code, e.read(), None
        except Exception:
            return e.code, b'', None  # an HTTP status came back: no retry; empty body is saved as is
    except (urllib.error.URLError, socket.timeout, ConnectionError, TimeoutError, OSError,
            http.client.HTTPException) as e:
        return None, None, '%s: %s' % (type(e).__name__, str(e)[:300])


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else ''
    pb, ib, pt, it = load()
    body = build_body(it, pt)
    print('packet', len(pb), 'bytes sha256', sha(pb))
    print('instructions', len(ib), 'bytes sha256', sha(ib))
    print('request body', len(body), 'bytes sha256', sha(body), 'fields', list(json.loads(body).keys()))
    print('model', MODEL, 'effort', EFFORT, 'max_output_tokens not set', 'timeout', TIMEOUT_S, 's')
    print('script sha256', sha(open(os.path.abspath(__file__), 'rb').read()))
    print('OPENAI_API_KEY present:', bool(os.environ.get('OPENAI_API_KEY')))
    if mode == '--dry':
        print('DRY: nothing sent, nothing written')
        return
    if mode == '--mock':
        outdir = sys.argv[2]
        if os.path.exists(outdir) and os.listdir(outdir):
            sys.exit('STOP mock dir not empty')
        os.makedirs(outdir, exist_ok=True)
        fake = {'id': 'resp_MOCK', 'object': 'response', 'model': MODEL + '-mock', 'status': 'incomplete',
                'incomplete_details': {'reason': 'max_output_tokens'}, 'error': None,
                'reasoning': {'effort': EFFORT}, 'max_output_tokens': None,
                'output': [{'type': 'reasoning', 'summary': []},
                           {'type': 'message', 'role': 'assistant', 'content': [
                               {'type': 'output_text', 'text': '总判断：测试\n1. 第 3 项 MUST', 'annotations': []},
                               {'type': 'output_text', 'text': '（续）', 'annotations': []}]}],
                'usage': {'input_tokens': 1, 'output_tokens': 2, 'output_tokens_details': {'reasoning_tokens': 1}, 'total_tokens': 3}}
        raw = json.dumps(fake, ensure_ascii=False).encode('utf-8')
        meta = base_meta(pb, ib, body)
        meta.update({'mock': True, 'attempts': [], 'local_time_request_start': now8(), 'local_time_response_end': now8()})
        rec, rsha, vsha = save(outdir, raw, 200, meta)
        print('MOCK saved; status', rec.get('status'), 'reply sha', vsha, 'receipt sha', rsha)
        err_dir = os.path.join(outdir, 'http_error')
        os.makedirs(err_dir)
        rec2, _, _ = save(err_dir, b'{"error": {"message": "mock 400", "type": "invalid_request_error"}}', 400, base_meta(pb, ib, body))
        print('MOCK http error path; status', rec2.get('status'), 'files', sorted(os.listdir(err_dir)))
        net_dir = os.path.join(outdir, 'no_response')
        os.makedirs(net_dir)
        rec3, _, _ = save(net_dir, None, None, base_meta(pb, ib, body))
        print('MOCK no-response path; status', rec3.get('status'), 'files', sorted(os.listdir(net_dir)))
        return
    if mode != '--send':
        sys.exit('usage: call_review.py --dry | --mock DIR | --send')
    for name in (OUT_REVIEW, OUT_RECEIPT, OUT_RAW):
        if os.path.exists(os.path.join(HERE, name)):
            sys.exit('STOP output already exists: %s' % name)
    key = os.environ.get('OPENAI_API_KEY')
    if not key:
        sys.exit('STOP OPENAI_API_KEY not in environment')
    meta = base_meta(pb, ib, body)
    meta['attempts'] = []
    meta['local_time_request_start'] = now8()
    t0 = time.time()
    status, raw, neterr = None, None, None
    for attempt in (1, 2):
        a0 = now8()
        status, raw, neterr = send_once(body, key)
        meta['attempts'].append({'attempt': attempt, 'start': a0, 'end': now8(), 'http_status': status, 'network_error': neterr})
        print('attempt', attempt, 'http', status, 'network_error', neterr)
        if neterr is None:
            break
    key = None
    meta['local_time_response_end'] = now8()
    meta['elapsed_s'] = round(time.time() - t0, 1)
    rec, rsha, vsha = save(HERE, raw, status, meta)
    print('saved receipt sha256', rsha)
    print('status', rec.get('status'), 'response_id', rec.get('response_id'), 'model', rec.get('model_returned'))
    print('reply sha256', vsha, 'usage', json.dumps(rec.get('usage')))
    if rec.get('status') != 'completed':
        print('NOT COMPLETED: stop and report (no resend)')
        sys.exit(3)


if __name__ == '__main__':
    main()
