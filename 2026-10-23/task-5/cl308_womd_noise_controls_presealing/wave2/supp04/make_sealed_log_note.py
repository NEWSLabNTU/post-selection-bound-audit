"""Supplement 04 decision 2: the sentence for REPORT_CL308_WAVE2.md on the sealed call log.

Reads only; writes one new file.  Fixed before the run; any difference -> exit 1, nothing written:
  1 the dispatch has the digest given with it (argument);
  2 the wave-1 checksum list names the log once, with the digest of the as-sealed copy;
  3 the present log starts with the as-sealed bytes;
  4 the sealed line count is the one the dispatch states;
  5 the appended line count is the one the dispatch states;
  6 every appended call is a wave-2 call: its script is in wave2/ssh, or its name contains `_w2`.
"""
import datetime
import hashlib
import json
import pathlib
import re
import sys

W = pathlib.Path(__file__).resolve().parent.parent
D = W.parent
SUP = D.parent / 'cl495_gates_1702' / 'PROMPT_CL308_W2_SUPPLEMENT_04.md'
SEALS = D / 'SHA256SUMS_CL308_WAVE1_RESUME4.txt'
REL = 'wave1/records/ssh_calls.jsonl'


def h(b):
    return hashlib.sha256(b).hexdigest()


sup = SUP.read_bytes()
said = sup.decode('utf-8')
copy = (W / 'records' / 'ssh_calls_wave1_as_sealed.jsonl').read_bytes()
now_bytes = (D / REL).read_bytes()
listed = [(i, x[:64]) for i, x in enumerate(SEALS.read_text(encoding='utf-8').splitlines(), 1) if x[66:] == REL]
prefix = now_bytes.startswith(copy)
added = [json.loads(x) for x in now_bytes[len(copy):].decode('utf-8').splitlines()] if prefix else []
n0, n1 = len(copy.decode('utf-8').splitlines()), len(now_bytes.decode('utf-8').splitlines())
for c in added:
    print('appended', c.get('ssh_log_n'), c['script'], c['local_utc_before'])
checks = [('1 dispatch digest', h(sup) == sys.argv[1]),
          ('2 seal list names the as-sealed bytes', len(listed) == 1 and listed[0][1] == h(copy)),
          ('3 as-sealed bytes are the prefix', prefix),
          ('4 sealed line count as stated', n0 == int(re.search(r'前 (\d+) 行', said).group(1))),
          ('5 appended line count as stated', n1 - n0 == len(added) == int(re.search(r'追加了 (\d+) 行', said).group(1))),
          ('6 every appended call is wave 2',
           all((W / 'ssh' / c['script']).is_file() or '_w2' in c['script'] for c in added))]
for name, ok in checks:
    print('PASS' if ok else 'DIFFERENT', name)
if not all(ok for _, ok in checks):
    print('STOP: nothing written')
    sys.exit(1)

line = ('`%s` 封存后追加了 %d 行第二波调用（封存时 %d 行，`%s`；现为 %d 行，`%s`）；封存版本见 '
        '`wave2/records/ssh_calls_wave1_as_sealed.jsonl`。' % (REL, len(added), n0, h(copy), n1, h(now_bytes)))
body = '''# 供 REPORT_CL308_WAVE2.md 原样收入的一句说明（已封存的 SSH 调用日志）

写于 %s（+08:00，脚本读时钟）。依据补充 04（`%s`）第 2 项。

%s

核对范围：6 项，全部相同。封存摘要与 `SHA256SUMS_CL308_WAVE1_RESUME4.txt` 第 %d 行相同；前缀按字节比较；追加的每一行只核了脚本归属与行数，没有核对各次调用的 SSH 日志内容。原始输出：`wave2/records/S04_LOG_NOTE_CHECK_OUTPUT.txt`。没有恢复或改动该日志。
''' % (datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S'), h(sup), line, listed[0][0])
out = W / 'records' / 'REPORT_NOTE_SEALED_SSH_LOG.md'
with open(out, 'xb') as f:
    f.write(body.encode('utf-8'))
print('written', h(body.encode('utf-8')))
print(line)
