"""Entry 2 of the held-out label access log on the PC, in the registered line format (ho_reader.AccessLog), with the record-first order of the WOMD r4 tool.
  ho_access_log.py start READER.py LOG SERVER_TIME RELEASE_SHA256 SEAL_SHA256 RECORD LINE_OUT
  ho_access_log.py end   READER.py LOG START_LINE_SHA256 RECORD POST_EXIT.json FINAL.json         after the label process has ended
  ho_access_log.py end   READER.py LOG START_LINE_SHA256 RECORD --not-started NOT_STARTED.json    no label process was started, shown by the server-side report:
                                                                                                 written as 0 windows, exit 3
LOG has to hold entry 1 complete (start), entry 2 open (end), and nothing else.  RECORD is a new file, written and read back before the log is
touched.  LINE_OUT is the line as the server needs it (RELEASE.start_line).  Exit: 0 written and found once; 3 the log was not touched;
4 the log was touched and is not as it must be: look, do not write again."""
import hashlib
import importlib.util
import json
import os
import re
import sys
from datetime import datetime


def H(b):
    return hashlib.sha256(b).hexdigest()


def no(t):
    print('NOT WRITTEN: ' + t)
    sys.exit(3)


def lines(b):
    return b.replace(b'\r\n', b'\n').split(b'\n')


def put(p, b):
    with open(p, 'xb') as f:
        f.write(b)
        f.flush()
        os.fsync(f.fileno())


def load(path):
    spec = importlib.util.spec_from_file_location('ho_reader', path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main(a):
    if len(a) != {'start': 8, 'end': 7}.get(a[0] if a else '', -1):
        no('arguments')
    what, reader, path = a[0], load(a[1]), a[2]
    if reader.PURPOSE_HELDOUT != '第二次接标签，用于多对象分析及事后单次换入场景分组分析，逐窗逐臂平均误差另签留存':
        no('purpose must cover both analyses and separately authorized retention')
    log = reader.AccessLog(path)
    old = open(path, 'rb').read()
    entries = log._entries()
    nl = b'\r\n' if b'\r\n' in old else b'\n'
    if not old.endswith(b'\n'):
        no('the log ends without a line end')
    if what == 'start':
        _, _, _, server, rel, seal, record, line_out = a
        if entries != ([1], [1]):
            no('the log does not hold exactly the one closed entry')
        if not re.fullmatch(log.TIME, server) or not all(re.fullmatch('[0-9a-f]{64}', x) for x in (rel, seal)) or os.path.lexists(line_out):
            no('server time, a digest, or LINE_OUT exists')
        line = '- 第 2 条前半 | PC 时刻 %s | 241 时刻 %s | 放行单 %s | 读取器 %s | 封存清单 %s | 目的 %s' % (
            datetime.now().astimezone().strftime('%Y-%m-%d %H:%M:%S %z'), server, rel, H(open(a[1], 'rb').read()), seal, reader.PURPOSE_HELDOUT)
        ok, want = log.FIRST.match(line), ([1, 2], [1])
    else:
        _, _, _, start_sha, record, post, final = a
        if entries != ([1, 2], [1]) or H(lines(old)[-2]) != start_sha:
            no('entry 2 is not the open one, or another start line')
        f = json.load(open(final, encoding='utf-8'))
        if post == '--not-started':
            if f['report'] != 'not_started' or f['label_openings'] != 0 or not all(f['items'].values()) or f['run']['shared_log_start_line_sha256'] != start_sha:
                no('the report does not show that this start never happened')
            f = {'windows_read': 0, 'exit_code': 3, 'time': datetime.fromisoformat(f['written']).strftime('%Y-%m-%dT%H:%M:%S%z')}
            p = None
        else:
            p = json.load(open(post, encoding='utf-8'))
        if p and (p['run']['shared_log_start_line_sha256'] != start_sha or p['final_record']['sha256'] != H(open(final, 'rb').read()) or p['4_exit']['raw'] != f['exit_code']):
            no('evidence and final record are not of this start')
        t = datetime.strptime(f['time'], '%Y-%m-%dT%H:%M:%S%z').strftime('%Y-%m-%d %H:%M:%S %z')
        line = '- 第 2 条后半 | 读取窗数 %d | 退出码 %d | 241 时刻 %s' % (f['windows_read'], f['exit_code'], t)
        ok, want = log.SECOND.match(line), ([1, 2], [1, 2])
    if not ok:
        no('line form')
    raw = line.encode('utf-8')
    try:
        put(record, (json.dumps({'kind': what, 'line': line, 'line_sha256': H(raw), 'log_sha256_before': H(old), 'log_bytes_before': len(old)}, ensure_ascii=False, indent=1) + '\n').encode('utf-8'))
        if json.load(open(record, encoding='utf-8'))['line'] != line:
            no('record not read back')
    except OSError as e:
        no('record not made: %s' % type(e).__name__)
    with open(path, 'ab') as g:
        g.write(raw + nl)
        g.flush()
        os.fsync(g.fileno())
    new = open(path, 'rb').read()
    if not new.startswith(old) or lines(new).count(raw) != 1 or log._entries() != want:
        print('THE LOG WAS TOUCHED AND IS NOT AS IT MUST BE: look, do not write again')
        sys.exit(4)
    if what == 'start':
        put(line_out, raw + b'\n')
    print('LINE_SHA256', H(raw))
    print('log sha256 before', H(old), 'after', H(new))


if __name__ == '__main__':
    main(sys.argv[1:])
