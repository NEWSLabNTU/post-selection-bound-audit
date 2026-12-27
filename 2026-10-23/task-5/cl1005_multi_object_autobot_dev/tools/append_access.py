"""Append one event of the CL1005 entry to T5\\cl149_seed2_usability_gate\\DEV_TRUTH_ACCESS_LOG.md (append only).
usage: append_access.py open NUMBER EXTRA_JSON | close NUMBER EXTRA_JSON
'open' adds the heading '## 第 N 条（CL1005，multi_object_autobot_exploratory）' and a reserved_before_open line; it
refuses unless N is one above the largest entry number in the file.  'close' adds the closed line under the same entry
and refuses unless N is the last entry.  Prints the file SHA-256 before and after; verifies the old bytes are a prefix."""
import datetime
import hashlib
import json
import re
import sys

LOG = r'D:\Codex\2026-10-23\task-5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md'
PURPOSE = 'multi_object_autobot_exploratory'
TASK = 'CL1005 AutoBot multi-object supplementary analysis (dev, exploratory; owner released the 11-18 dev closure 12-11)'


def main():
    ev, num = sys.argv[1], int(sys.argv[2])
    with open(sys.argv[3], encoding='utf-8') as f:
        extra = json.load(f)
    old = open(LOG, 'rb').read()
    text = old.decode('utf-8')
    nums = [int(x) for x in re.findall(r'^## 第 (\d+) 条', text, flags=re.M)]
    last = max(nums)
    if ev == 'open' and num != last + 1:
        raise SystemExit('next number is %d, not %d' % (last + 1, num))
    if ev == 'close' and num != last:
        if num not in nums or num > last:
            raise SystemExit('entry %d not found' % num)
        ev = 'close_late'
    rec = {'event': 'reserved_before_open' if ev == 'open' else 'closed', 'number': num, 'purpose': PURPOSE, 'split': 'dev',
           'task': TASK, 'timestamp': datetime.datetime.now().astimezone().isoformat()}
    rec.update(extra)
    add = ''
    if not text.endswith('\n'):
        add += '\n'
    if ev == 'open':
        add += '\n## 第 %d 条（CL1005，%s）\n' % (num, PURPOSE)
    if ev == 'close_late':
        later = sorted(x for x in nums if x > num)
        add += '\n## 第 %d 条（续，CL1005，结束记录；第 %d–%d 条为他线在本条开启之后追加）\n' % (num, later[0], later[-1])
    add += json.dumps(rec, ensure_ascii=False, sort_keys=True) + '\n'
    with open(LOG, 'ab') as f:
        f.write(add.encode('utf-8'))
    new = open(LOG, 'rb').read()
    if not new.startswith(old):
        raise SystemExit('append check failed')
    print('before', hashlib.sha256(old).hexdigest())
    print('after ', hashlib.sha256(new).hexdigest())
    print(add)


if __name__ == '__main__':
    main()
