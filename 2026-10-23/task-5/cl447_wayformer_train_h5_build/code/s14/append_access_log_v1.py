#!/usr/bin/env python3
"""CL447 supplement 14, constraint 4: append one entry to the dev truth access log, then read it back.
Append only.  Exit 0 only if the earlier bytes are unchanged and the file then holds exactly the appended entry at the
previous end (other sessions may append after it).
argv: <log> <dispatch> <receipt out .json>"""
import datetime
import hashlib
import json
import os
import sys

sys.dont_write_bytecode = True
log, dispatch, out = sys.argv[1:4]
if os.path.exists(out):
    print('receipt exists; an entry was already attempted')
    sys.exit(4)
sha = lambda b: hashlib.sha256(b).hexdigest()
before = open(log, 'rb').read()
nl = b'\r\n' if b'\r\n' in before[-4000:] else b'\n'
now = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
line = ('- %s，任务 CL447 补充 14，"Wayformer 开发集 H5 构建，非读取"，主机 241，开始前登记。'
        '依据：派发 `%s`（`%s`）科学约束第 4 条。范围：建前比较脚本在 AutoBot 开发集 H5 对它自己上的预跑、'
        '241 上一次构建、建后验收；相等比较只输出相同／不同的条数，不输出未来字段的任何数值、分布或摘要统计。'
        % (now, os.path.basename(dispatch), sha(open(dispatch, 'rb').read())))
add = (b'' if before.endswith(b'\n') else nl) + nl + line.encode('utf-8') + nl
with open(log, 'ab') as f:
    f.write(add)
    f.flush()
    os.fsync(f.fileno())
after = open(log, 'rb').read()
ok = after[:len(before)] == before and after[len(before):len(before) + len(add)] == add
rec = {'schema': 'cl447-s14-access-log-v1', 'ok': ok, 'log': log.replace(os.sep, '/'), 'time': now, 'entry': line,
       'bytes_before': len(before), 'bytes_appended': len(add), 'sha256_before': sha(before), 'sha256_after': sha(after),
       'script_sha256': sha(open(__file__, 'rb').read())}
with open(out, 'x', encoding='utf-8', newline='\n') as f:
    f.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False) + '\n')
print('ACCESS_LOG_APPEND', 'OK' if ok else 'FAILED', now)
sys.exit(0 if ok else 1)
