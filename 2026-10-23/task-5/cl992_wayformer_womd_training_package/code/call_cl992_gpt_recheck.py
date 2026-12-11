"""CL992: one-time closing recheck of the Wayformer WOMD training package r2 by gpt-6.2-astra (same channel as the first review), reasoning high.
usage: python -I -B call_cl992_gpt_recheck.py --t5 <T5 root> [--dry]
Builds the message from review/INSTRUCTION_CL992_GPT_RECHECK.md plus attachments A-J (each SHA-256 checked, CR stripped, line-numbered;
no claims block sent) and writes review/MESSAGE_CL992_GPT_RECHECK.txt. Without --dry it POSTs once to https://api.openai.com/v1/responses
(urllib, non-streaming) and writes review/recheck_gpt62astra/{raw_response.json, RESPONSE_CL992_GPT62ASTRA_RECHECK.md, META.json}.
Refuses to send when raw_response.json already exists (owner: 复核后不再送审). The key is read from HKCU\\Environment OPENAI_API_KEY and never printed.
"""
import argparse, datetime, hashlib, json, os, time, urllib.error, urllib.request

PKG = 'cl992_wayformer_womd_training_package'
INSTRUCTION = PKG + '/review/INSTRUCTION_CL992_GPT_RECHECK.md'
REG = 'cl205_womd_training_registration/'
ATTACHMENTS = [
    ('A', '上一轮终审回复全文', PKG + '/review/response_gpt62astra/RESPONSE_CL992_GPT62ASTRA.md',
     '0655f5afdb63faabff3d41ea669b80401880efc522fbf24fce2720e14ab3df59', None),
    ('B', '签字包 r2 正文', PKG + '/WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r2.md',
     '26560c4c5f96ec49659f925914062548bc99ef32f9267dbe4d52b691c26c617a', [(1, 230)]),
    ('C', '设计页 r2 正文', PKG + '/DESIGN_WAYFORMER_WOMD_20261206_r2.md',
     '2619bb9f33a6d32714459705594328f75aae92cbe4f51a90e5d0f531c482bf0d', [(1, 59)]),
    ('D', 'Wayformer WOMD 复现模块 v0.4 草稿摘录', 'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_MODULE_WOMD_v0_4_DRAFT.md',
     '4852c32d18662afedad2ed239222c8554d4812848608aef69893b6063cfdde1e', [(1, 14), (86, 96), (139, 143)]),
    ('E', 'WOMD 训练登记 v1.0 冻结版全文', REG + 'WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md',
     '9dc2f184948b389ab2b994271b0fa02ce5507844fa44ea9599583bf47f4ad313', None),
    ('E', '补充 01 全文', REG + 'WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01.md',
     '735c1fd06deb0c280341adcc107d0575034612b3c2362c182e1582264d767a35', None),
    ('E', '补充 02 全文', REG + 'WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02.md',
     '14700b929c4d56a0ad8d5f6ec70c2766bb41ef46b14068c2b30bbd969d8af549', None),
    ('E', '补充 03 全文', REG + 'WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_03.md',
     '5a09a5079681fa7b561fdfb0a127f0f600fd1686a4ee1c31473c1ef66fc53d16', None),
    ('F', 'Wayformer nuPlan 正式训练设置裁定记录全文', 'cl471_wayformer_training/RULINGS_2026-11-21_2026_wayformer_training_settings.md',
     'f1b63f39245348f4ff5dbac9c038768732d0f2d2fdb8946f60b3821a03603505', None),
    ('G', '11-21 00:49 裁定记录全文', 'cl448_rulings_o4_reader_supplement_blind_fit/RULINGS_2026-11-21_0049_o4_and_womd_module.md',
     '2b6b0194814f12a18696693cd648e102a0168c838f65c5fc992e3289b5a353b3', None),
    ('H', '台账快照摘录（负责人 12-06 原话）', PKG + '/records/LEDGER_SNAPSHOT_20261206.txt',
     '2e085ba486be7b91678a573c53be97e574bd3e3f2201a0a43346ad9f9a400523', [(6989, 6991)]),
    ('I', '本次复核要求原文', PKG + '/records/OWNER_MESSAGE_2026-12-06_2.txt',
     '7dee5816ba8701c6a9df8e8500ca900d4fb4cd03afddb1d43f17f7c29f5f1f6f', [(3, 3)]),
    ('J', 'CL211（AutoBot WOMD 建缓存）报告摘录', 'cl211_womd_train_repilot/REPORT_CL211.md',
     '61e3335ce009fc6a9a02007304d628ab421a2396ae4a339fb3a3493ae921d83c', [(3, 3), (12, 13), (22, 22), (44, 44), (57, 57), (65, 65), (71, 71), (73, 73)]),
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
        for i, (lo, hi) in enumerate(rr):
            if hi > len(lines):
                raise SystemExit('RANGE PAST END %s %d > %d' % (rel, hi, len(lines)))
            for n in range(lo, hi + 1):
                if lines[n - 1].startswith('```claims'):
                    raise SystemExit('CLAIMS BLOCK INSIDE RANGE %s line %d' % (rel, n))
                body.append('%4d| %s' % (n, lines[n - 1]))
            if i < len(rr) - 1:
                body.append('   …（以下跳过若干行）')
        rtxt = '、'.join('%d–%d' % r if r[0] != r[1] else '%d' % r[0] for r in rr)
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
    out = os.path.join(rev, 'recheck_gpt62astra')
    msg, instr_sha, sent = build(a.t5)
    mb = msg.encode('utf-8')
    mpath = os.path.join(rev, 'MESSAGE_CL992_GPT_RECHECK.txt')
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
        raise SystemExit('REFUSED: a response already exists (one recheck only): ' + raw_path)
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
    resp_path = os.path.join(out, 'RESPONSE_CL992_GPT62ASTRA_RECHECK.md')
    open(resp_path, 'w', encoding='utf-8', newline='\n').write(answer + '\n')
    meta = {
        'authority': "owner's request 2026-12-06 (records/OWNER_MESSAGE_2026-12-06_2.txt line 3): one closing recheck before S1 via the original GPT channel, not repeated",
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
