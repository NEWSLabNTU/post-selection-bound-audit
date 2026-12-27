"""Append the NDPNet WOMD T1 rejoin note (补记三) to the shared WOMD access log, once (research 11, 2026-12-25).
Order: owner ruling 2026-12-25 10:24 (T5\\cl1329_keyan11\\ORDER_OWNER_T1_REJOIN_20261225.md, 35f3bb4e...): "访问日志照
建议件第四节第 3 条的措辞记"; the wording is copied verbatim from the recommendation
T5\\cl_mainline_ndp_t1_fault_20261225\\RECOMMENDATION_NDP_T1_CL176_STOP_20261225.md (9b416fa3...) line 61, checked here
against that file's bytes.  Run only after the formal rejoin finished (its journal digests are passed in, copied from
the stage-2 output on 241).
Checks the log's current SHA-256 and trailing newline first, refuses if the heading is already present, appends UTF-8
text with LF line ends in append mode, fsyncs, reads back, and prints the old and new digests and byte counts.
The time in the heading comes from the clock at append time.  No server contact; no label opened.
usage: python -I -B append_rejoin_note_03.py <log sha256 before> <rejoin root> <journal/primary sha256>
       <journal/complete sha256> <stage-2 ssh record number>"""
import datetime
import hashlib
import os
import re
import sys
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
LOG = T5 / 'cl250_womd_eval_ledger_forward' / 'WOMD_EVAL_TRUTH_ACCESS_LOG.md'
REC = T5 / 'cl_mainline_ndp_t1_fault_20261225' / 'RECOMMENDATION_NDP_T1_CL176_STOP_20261225.md'
REC_SHA = '9b416fa305e6d2c3504e18e87166b735f48daae349970dd976e008c3526beb4b'
ORDER = T5 / 'cl1329_keyan11' / 'ORDER_OWNER_T1_REJOIN_20261225.md'
ORDER_SHA = '35f3bb4ea9636071ff722e7f4e86a18838a919439d0dbe3f90371875cd2bc80a'
WORDING = ('三颗已读，各一次。合并在扩展部分因 CL176 零并列闸停下，主表未在首读进程写出。经负责人批准，在旁目录由盘上三颗'
           '私表重算合并，未再读真值。')
MARK = '## 补记三：NDPNet WOMD T1 首读的合并在旁目录补做'

BODY = """
{mark}（科研（11），{now}）

这是补记，不是一次新的访问。措辞照负责人 12-25 10:24 的批示（`T5\\cl1329_keyan11\\ORDER_OWNER_T1_REJOIN_20261225.md`，{order_sha}），用建议件第四节第 3 条原文（`T5\\cl_mainline_ndp_t1_fault_20261225\\RECOMMENDATION_NDP_T1_CL176_STOP_20261225.md`，{rec_sha}，第 61 行）：

{wording}

- 首读根目录（只读，未写）：`/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01`。
- 补做合并的旁目录：`{root}`；`journal/primary` {primary}，`journal/complete` {complete}；241 调用记录 #{ssh}。
"""


def sha(b):
    return hashlib.sha256(b).hexdigest()


def main(before, root, primary, complete, ssh):
    need = lambda c, m: None if c else (_ for _ in ()).throw(SystemExit('HOLD ' + m))
    need(re.fullmatch('/home/thsxw/cl1330_ndp_t1_NDPNet-CL1330-T1-a01_rejoin_r[0-9]{2}', root) is not None, 'root')
    need(all(re.fullmatch('[0-9a-f]{64}', x) for x in (before, primary, complete)) and ssh.isdigit(), 'arguments')
    rec = REC.read_bytes()
    need(sha(rec) == REC_SHA, 'recommendation digest')
    line61 = rec.decode('utf-8').splitlines()[60]
    need(('“' + WORDING + '”') in line61, 'wording differs from recommendation line 61')
    need(sha(ORDER.read_bytes()) == ORDER_SHA, 'order digest')
    raw = LOG.read_bytes()
    need(sha(raw) == before, 'log digest %s, expected %s' % (sha(raw), before))
    need(raw.endswith(b'\n') and not raw.endswith(b'\r\n'), 'log does not end with a single LF')
    need(MARK.encode('utf-8') not in raw, 'note already present')
    now = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    add = BODY.format(mark=MARK, now=now, order_sha=ORDER_SHA, rec_sha=REC_SHA, wording=WORDING, root=root,
                      primary=primary, complete=complete, ssh=ssh).encode('utf-8')
    need(b'\r' not in add, 'CR in note')
    with LOG.open('ab') as fd:
        fd.write(add)
        fd.flush()
        os.fsync(fd.fileno())
    after = LOG.read_bytes()
    need(after == raw + add, 'readback differs')
    print('time', now)
    print('before', before, len(raw))
    print('added_bytes', len(add), sha(add))
    print('after', sha(after), len(after))


if __name__ == '__main__':
    if len(sys.argv) != 6:
        raise SystemExit('usage')
    main(*sys.argv[1:])
