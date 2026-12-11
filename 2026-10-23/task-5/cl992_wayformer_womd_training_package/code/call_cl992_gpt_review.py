"""CL992: one-time cross-family final review of the Wayformer WOMD training package and design page by gpt-6.2-astra, reasoning high.
usage: python -I -B call_cl992_gpt_review.py --t5 <T5 root> [--dry]
Builds the message from the instruction file plus attachments A-G (each SHA-256 checked, CR stripped, line-numbered; no claims block sent)
and writes review/MESSAGE_CL992_GPT_REVIEW.txt. Without --dry it POSTs once to https://api.openai.com/v1/responses (urllib, non-streaming)
and writes review/response_gpt62astra/{raw_response.json, RESPONSE_CL992_GPT62ASTRA.md, META.json}.
Refuses to send when raw_response.json already exists (one review, owner's words: 不反复). The key is read from HKCU\\Environment OPENAI_API_KEY and never printed.
"""
import argparse, datetime, hashlib, json, os, sys, time, urllib.error, urllib.request

PKG = 'cl992_wayformer_womd_training_package'
INSTRUCTION = PKG + '/review/INSTRUCTION_CL992_GPT_REVIEW.md'
ATTACHMENTS = [
    ('A', '训练签字包正文', PKG + '/WAYFORMER_WOMD_TRAINING_PACKAGE_20261206.md',
     'd1ba5fd7b6811cbfe4b7970324ae0c38fdeb449d74ecaa5925b451772dd75730', [(1, 186)]),
    ('B', '设计页正文', PKG + '/DESIGN_WAYFORMER_WOMD_20261206.md',
     '255a3da2d7e17e812e251a51bdaecfe4db1eab31466edf75bd1d1970d18e5922', [(1, 52)]),
    ('C', 'Wayformer WOMD 复现模块 v0.4 草稿摘录', 'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md',
     '4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e', [(1, 14), (86, 96), (139, 143)]),
    ('D', 'WOMD 训练登记 v1.0 冻结版全文', 'cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md',
     '9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313', None),
    ('E', '补充 01 全文', 'cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md',
     '735c1fd06deb0c280341adcc107d0575034612b3c2362c182e1582264d767a35', None),
    ('E', '补充 02 全文', 'cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md',
     '14700b929c4d56a0ad8d5f6ec70c2766bb41ef46b14068c2b30bbd969d8af549', None),
    ('E', '补充 03 全文', 'cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_03.md',
     '5a09a5079681fa7b561fdfb0a127f0f600fd1686a4ee1c31473c1ef66fc53d16', None),
    ('F', 'Wayformer nuPlan 正式训练设置裁定记录全文', 'cl471_wayformer_training/RULINGS_2026-11-21_2026_wayformer_training_settings.md',
     'f1b63f39245348f4ff5dbac9c038768732d0f2d2fdb8946f60b3821a03603505', None),
    ('G', '本次要求原文', PKG + '/records/OWNER_MESSAGE_2026-12-06.txt',
     'd7bffb033260fc9b22b6c37a4c88555127c08d52921361f041811044162c53c9', [(13, 18)]),
]
MODEL = 'gpt-6.2-astra'
EFFORT = 'high'
MAX_OUT = 64000
URL = 'https://api.openai.com/v1/responses'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def build(t5):
    parts = []
    ib = open(os.path.join(t5, INSTRUCTION), 'rb').read()
    parts.append(ib.decode('utf-8').replace('\r', '').rstrip('\n'))
    sent = []
    for label, title, rel, digest, ranges in ATTACHMENTS:
        b = open(os.path.join(t5, rel), 'rb').read()
        got = sha(b)
        if got != digest:
            raise SystemExit('DIGEST MISMATCH %s %s expected %s got %s' % (label, rel, digest, got))
        lines = b.decode('utf-8').replace('\r', '').split('\n')
        if lines and lines[-1] == '':
            lines = lines[:-1]
        rr = ranges or [(1, len(lines))]
        body = []
        for lo, hi in rr:
            if hi > len(lines):
                raise SystemExit('RANGE PAST END %s %d > %d' % (rel, hi, len(lines)))
            for n in range(lo, hi + 1):
                if lines[n - 1].startswith('```claims'):
                    raise SystemExit('CLAIMS BLOCK INSIDE RANGE %s line %d' % (rel, n))
                body.append('%4d| %s' % (n, lines[n - 1]))
            if (lo, hi) != rr[-1]:
                body.append('   …（以下跳过若干行）')
        rtxt = '、'.join('%d–%d' % r for r in rr)
        head = '===== 附件 %s：%s，%s，第 %s 行（共 %d 行），SHA-256 %s =====' % (
            label, title, os.path.basename(rel), rtxt, len(lines), digest)
        parts.append(head + '\n' + '\n'.join(body))
        sent.append({'label': label, 'file': rel, 'sha256': digest, 'lines': rtxt, 'total_lines': len(lines)})
    msg = '\n\n'.join(parts) + '\n'
    return msg, sha(ib), sent


def read_key():
    try:
        import winreg
        with winreg.OpenKey(winreg.HKEY_CURRENT_USER, 'Environment') as k:
            v, _ = winreg.QueryValueEx(k, 'OPENAI_API_KEY')
            if v:
                return v
    except OSError:
        pass
    v = os.environ.get('OPENAI_API_KEY')
    if not v:
        raise SystemExit('NO KEY: HKCU Environment OPENAI_API_KEY not found')
    return v


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--t5', required=True)
    ap.add_argument('--dry', action='store_true')
    a = ap.parse_args()
    rev = os.path.join(a.t5, PKG, 'review')
    out = os.path.join(rev, 'response_gpt62astra')
    msg, instr_sha, sent = build(a.t5)
    mb = msg.encode('utf-8')
    mpath = os.path.join(rev, 'MESSAGE_CL992_GPT_REVIEW.txt')
    if os.path.exists(mpath) and sha(open(mpath, 'rb').read()) != sha(mb):
        raise SystemExit('MESSAGE FILE EXISTS WITH DIFFERENT BYTES: ' + mpath)
    open(mpath, 'wb').write(mb)
    print('message', mpath, 'sha256', sha(mb), 'chars', len(msg), 'bytes', len(mb))
    print('instruction sha256', instr_sha)
    for s in sent:
        print('attached', s['label'], s['file'], s['lines'], 'of', s['total_lines'], s['sha256'][:8])
    if a.dry:
        print('DRY: not sent')
        return
    os.makedirs(out, exist_ok=True)
    raw_path = os.path.join(out, 'raw_response.json')
    if os.path.exists(raw_path):
        raise SystemExit('REFUSED: a response already exists (one review only): ' + raw_path)
    body = json.dumps({'model': MODEL, 'input': msg, 'reasoning': {'effort': EFFORT},
                       'max_output_tokens': MAX_OUT}).encode('utf-8')
    req = urllib.request.Request(URL, data=body, method='POST', headers={
        'Authorization': 'Bearer ' + read_key(), 'Content-Type': 'application/json'})
    start = datetime.datetime.now().astimezone()
    t0 = time.time()
    attempt = {'attempt': 1, 'start': start.isoformat(timespec='seconds')}
    try:
        with urllib.request.urlopen(req, timeout=1800) as r:
            raw = r.read()
        attempt.update(seconds=round(time.time() - t0, 1), ok=True)
    except urllib.error.HTTPError as e:
        raw = e.read()
        attempt.update(seconds=round(time.time() - t0, 1), ok=False, http_status=e.code)
        open(os.path.join(out, 'error_response.json'), 'wb').write(raw)
        open(os.path.join(out, 'META_ERROR.json'), 'w', encoding='utf-8').write(json.dumps(attempt, ensure_ascii=False, indent=2))
        raise SystemExit('HTTP ERROR %d; body saved to error_response.json' % e.code)
    open(raw_path, 'wb').write(raw)
    d = json.loads(raw.decode('utf-8'))
    texts, types = [], []
    for item in d.get('output') or []:
        types.append(item.get('type'))
        if item.get('type') == 'message':
            for c in item.get('content') or []:
                if c.get('type') == 'output_text':
                    texts.append(c.get('text', ''))
    answer = '\n\n'.join(texts)
    resp_path = os.path.join(out, 'RESPONSE_CL992_GPT62ASTRA.md')
    open(resp_path, 'w', encoding='utf-8', newline='\n').write(answer + '\n')
    meta = {
        'authority': "owner's request 2026-12-06 (records/OWNER_MESSAGE_2026-12-06.txt line 18): one cross-family final review before signature, not repeated",
        'model_requested': MODEL, 'model_returned': d.get('model'), 'id': d.get('id'), 'status': d.get('status'),
        'incomplete_details': d.get('incomplete_details'), 'usage': d.get('usage'), 'reasoning_effort': EFFORT,
        'max_output_tokens': MAX_OUT, 'api': 'POST /v1/responses, non-streaming', 'system_prompt': None, 'tools': None,
        'temperature': 'default', 'attempts': [attempt], 'instruction': INSTRUCTION, 'instruction_sha256': instr_sha,
        'attachments': sent, 'claims_blocks_sent': False, 'message_sha256': sha(mb), 'message_chars': len(msg),
        'answer_chars': len(answer), 'answer_words_whitespace': len(answer.split()), 'output_item_types': types,
        'raw_response_sha256': sha(raw), 'response_sha256': sha((answer + '\n').encode('utf-8')),
    }
    open(os.path.join(out, 'META.json'), 'w', encoding='utf-8', newline='\n').write(json.dumps(meta, ensure_ascii=False, indent=2) + '\n')
    print('status', d.get('status'), 'model', d.get('model'), 'usage', json.dumps(d.get('usage')))
    print('seconds', attempt['seconds'], 'answer chars', len(answer))
    print('raw sha256', sha(raw))
    print('response', resp_path, 'sha256', meta['response_sha256'])


if __name__ == '__main__':
    main()
