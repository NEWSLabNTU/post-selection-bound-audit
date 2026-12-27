# Replay of the fork's total r4 (owner ruling relayed 12-23: "下载不到 ... 再让分叉会话重放修改，用 59af1cde… 和 0adf4998… 两个摘要核对").
# Start from r3 bytes, apply the fork's Edit calls on ..._r4.md in transcript order (only those whose tool result
# says the update succeeded), check the pre-fill digest, fill {{NOW}} with the gate's recorded time, check the filled
# digest. Write the two output files only if both digests match; never overwrite anything.
import hashlib, json, pathlib, sys

T5 = pathlib.Path(r'D:\Codex\2026-10-23\task-5')
R3 = T5 / 'cl1329_keyan11' / 'REPORT_TOTAL_KEYAN11_20261222_r3.md'
R3_SHA = 'dc95bb6d766498343c29ddfc97f4461d855ea4c0bef5bfab86d4b60a5ea7aa43'
TRANSCRIPT = pathlib.Path(r'C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\7e1ace82-c6a9-4507-a0df-0b44902ec038.jsonl')
TARGET_NAME = 'report_total_keyan11_20261222_r4.md'
PREFILL_SHA = '59af1cde12dcf124570113e1218d02aabb7ebee7b09b94a44a8906fa5288c53b'
FILLED_SHA = '0adf4998ff10ab00af08b932125f36d03ddc7fd825f4253e9df43c03b1c706e8'
FILL_TIME = '2026-12-22 21:50'
OUT = T5 / 'cl1329_keyan11' / 'REPORT_TOTAL_KEYAN11_20261222_r4_fork_copy.md'
OUT_PRE = T5 / 'cl1329_keyan11' / 'REPORT_TOTAL_KEYAN11_20261222_r4_fork_copy.prefill.txt'


def sha(b):
    return hashlib.sha256(b).hexdigest()


def stop(msg):
    print('STOP:', msg)
    print('RESULT: STOP')
    sys.exit(1)


base = R3.read_bytes()
if sha(base) != R3_SHA:
    stop('r3 digest differs: %s' % sha(base))

uses, results, order = {}, {}, []
with TRANSCRIPT.open('r', encoding='utf-8') as fh:
    for raw in fh:
        try:
            rec = json.loads(raw)
        except ValueError:
            continue
        msg = rec.get('message') or {}
        content = msg.get('content')
        if not isinstance(content, list):
            continue
        for part in content:
            if not isinstance(part, dict):
                continue
            if part.get('type') == 'tool_use' and part.get('name') == 'Edit':
                inp = part.get('input') or {}
                fp = str(inp.get('file_path', '')).replace('/', '\\').lower()
                if fp.endswith('\\cl1329_keyan11\\' + TARGET_NAME):
                    tid = part.get('id')
                    if tid not in uses:
                        uses[tid] = inp
                        order.append(tid)
            elif part.get('type') == 'tool_result':
                tid = part.get('tool_use_id')
                c = part.get('content')
                if isinstance(c, list):
                    c = ''.join(x.get('text', '') for x in c if isinstance(x, dict))
                results.setdefault(tid, str(c))

text = base.decode('utf-8')
applied = 0
for n, tid in enumerate(order, 1):
    inp = uses[tid]
    res = results.get(tid, '')
    ok = 'has been updated successfully' in res
    if not ok:
        print('skip %02d %s (tool result not a success: %r)' % (n, tid, res[:80]))
        continue
    old, new = inp['old_string'], inp['new_string']
    if inp.get('replace_all'):
        stop('edit %d uses replace_all, not expected' % n)
    k = text.count(old)
    if k != 1:
        stop('edit %d (%s): old_string occurs %d times' % (n, tid, k))
    text = text.replace(old, new, 1)
    applied += 1
    print('apply %02d %s ok' % (n, tid))

pre = text.encode('utf-8')
print('edits found %d, applied %d' % (len(order), applied))
print('prefill sha256 %s' % sha(pre))
if sha(pre) != PREFILL_SHA:
    stop('prefill digest differs from %s' % PREFILL_SHA)
if text.count('{{NOW}}') != 1:
    stop('{{NOW}} occurs %d times' % text.count('{{NOW}}'))
filled = text.replace('{{NOW}}', FILL_TIME, 1).encode('utf-8')
print('filled sha256 %s' % sha(filled))
if sha(filled) != FILLED_SHA:
    stop('filled digest differs from %s' % FILLED_SHA)
with OUT_PRE.open('xb') as fh:
    fh.write(pre)
with OUT.open('xb') as fh:
    fh.write(filled)
print('wrote %s %s' % (OUT_PRE, sha(OUT_PRE.read_bytes())))
print('wrote %s %s' % (OUT, sha(OUT.read_bytes())))
print('RESULT: PASS')
