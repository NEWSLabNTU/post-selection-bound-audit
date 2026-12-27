"""Destructive-command scan of every script of this round.  Excluded: this file, which holds the word list."""
import glob
import re
pat = re.compile(r'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|dd|truncate)\b|\brm\b|rmdir|unlink|os\.remove|shutil\.(rmtree|move)|--delete')
mv = re.compile(r'\bmv\b')
n = hits = moves = 0
for f in sorted(glob.glob('src/*') + glob.glob('stage/*') + glob.glob('remote/*.sh') + glob.glob('check/*.py')):
    f = f.replace('\\', '/')
    if f == 'check/scan_destructive.py':
        continue
    n += 1
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        l = re.sub(r"echo '?[A-Za-z0-9+/=]{200,}'?", 'echo <base64>', l)
        if pat.search(l):
            hits += 1
            print('HIT', f, i, l.strip()[:160])
        if mv.search(l):
            moves += 1
            print('MOVE', f, i, l.strip()[:160])
print('files scanned', n, 'hits', hits, 'moves', moves)
