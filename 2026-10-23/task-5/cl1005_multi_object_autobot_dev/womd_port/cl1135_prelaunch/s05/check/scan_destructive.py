"""Destructive-command scan of every script of this round that was deployed or run (src, stage, remote, check).  Excluded: check files that hold the word list itself."""
import glob
import re
pat = re.compile(r'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|mv|dd|truncate)\b|\brm\b|rmdir|unlink|os\.remove|shutil\.(rmtree|move)|--delete')
n = hits = 0
for f in sorted(glob.glob('src/*') + glob.glob('stage/*') + glob.glob('remote/*.sh') + glob.glob('check/*.py')):
    if f.replace('\\', '/') == 'check/scan_destructive.py':
        continue
    n += 1
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        l = re.sub(r"echo '?[A-Za-z0-9+/=]{200,}'?", 'echo <base64>', l)
        if pat.search(l):
            hits += 1
            print(f, i, l.strip()[:160])
print('files scanned', n, 'hits', hits)
