"""Append the SUPP03 section 3 digests (补记二) to the shared WOMD access log, once (research 11, 2026-12-24).
Reads the digests from the ssh record of acc_digests_01.sh (acc_digests_01_call01.txt, ssh_log #11375), never typed by
hand.  Checks the log's current SHA-256 and trailing newline first, refuses if the note's heading is already present,
appends UTF-8 text with LF line ends in append mode, fsyncs, and prints the old and new digests and byte counts.  The time
in the heading comes from the clock at append time.  No server contact here; no label or record content opened.
usage: python -I -B append_access_digests_02.py"""
import datetime
import hashlib
import os
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOG = Path(r'D:\Codex\2026-10-23\task-5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md')
BEFORE = '14a2f523f0b24bace8c59dc4779d85942c7cfe92e0175780922a7f4cd855a3d2'
REC = HERE / 'acc_digests_01_call01.txt'
SCRIPT = HERE / 'acc_digests_01.sh'
MARK = '## 补记二：Wayformer、DenseTNT 首读访问记录件的摘要'
sha = lambda b: hashlib.sha256(b).hexdigest()


def main():
    raw = LOG.read_bytes()
    assert sha(raw) == BEFORE, 'log changed since 12-23 23:43'
    assert raw.endswith(b'\n')
    assert MARK.encode('utf-8') not in raw, 'already appended'
    rec = REC.read_bytes()
    text = rec.decode('utf-8').replace('\r\n', '\n')   # run01: the record has CRLF line ends (wrapper stdout on the PC)
    assert '[ssh_log] #11375 host=10.4.42.241 rc=0' in text
    when = re.search(r'^DIGESTS (\S+ \S+) \+0800$', text, re.M).group(1)
    wf, dt, dirs = [], [], []
    for m in re.finditer(r'^SHA ([0-9a-f]{64}) (\d+) (\S+) (\S+) \+0800 (\S+)$', text, re.M):
        d, size, day, clock, path = m.groups()
        row = '   - `%s`，%s，%s 字节，%s %s' % (path, d, size, day, clock[:8])
        (wf if path.startswith('/home/thsxw/WF-MAIN-CL1313-a01/') else dt).append(row)
    for m in re.finditer(r'^DIR \S+ \S+ \+0800 (\S+) entries=(\d+)$', text, re.M):
        dirs.append((m.group(1), int(m.group(2))))
    assert len(wf) == 16 and len(dt) == 14 and len(dirs) == 14, (len(wf), len(dt), len(dirs))
    assert all(n == 0 for _, n in dirs)
    assert not re.search(r'^(ABSENT|NOTFILE) ', text, re.M)
    now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds')
    body = '\n'.join([
        '',
        '%s（科研（11），%s）' % (MARK, now),
        '',
        '这是补记，不是一次新的访问。依据：`T5\\cl1338_ndp_t1_prep\\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md`'
        '（43ab8a2106f828dadf7733f2f73371e5fbb983df1113f9a01ea4834ae63fb3d0）第三节，“只取摘要，不打开内容”。'
        '%s 在 241 上用只读脚本 `T5\\cl1329_keyan11\\access_log_supp\\acc_digests_01.sh`（%s）对上一条补记点名的文件逐个取 SHA-256、'
        '大小和修改时间，没有显示任何文件内容（ssh 记录 #11375，本机记录 `acc_digests_01_call01.txt`，%s）。' % (
            when, sha(SCRIPT.read_bytes()), sha(rec)),
        '',
        '1. **Wayformer WOMD 首读（WF-MAIN-CL1313-a01）**，每颗五件，加整轮的 internal.json，共 16 件，都在：',
        *wf,
        '',
        '2. **DenseTNT WOMD T1 首读（DenseTNT_CL1330_T1）**，`reader-journal/` 一层共 14 件记录，每件带一个同名的空 `.done` 目录'
        '（14 个，里面都没有文件）。上一条补记只点了 reserve、closed 和 complete；这个目录里还有 accepted-<颗>、begin、primary、'
        'reader 和 supplement，一并取了摘要。同一根目录下的受理日志 `journal/` 没有取。',
        *dt,
        '',
    ]) + '\n'
    data = body.encode('utf-8')
    assert b'\r' not in data
    with open(LOG, 'ab') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    after = LOG.read_bytes()
    assert after == raw + data
    print('before', BEFORE, len(raw))
    print('after', sha(after), len(after))
    print('appended', len(data), 'bytes at', now)


main()
