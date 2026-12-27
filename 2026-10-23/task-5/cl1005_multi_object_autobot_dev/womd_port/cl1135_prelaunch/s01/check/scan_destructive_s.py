"""Destructive-command scan of every script deployed or run for the second round (s01, s02)."""
import glob
import re
pat = re.compile(r'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|mv|dd|truncate)\b|\brm\b|rmdir|unlink|os\.remove|shutil|--delete')
n = hits = 0
for f in sorted(glob.glob('src/*') + glob.glob('src_r2/*') + glob.glob('stage/*') + glob.glob('stage_r2/*') + glob.glob('remote/*.sh') + glob.glob('*.py')):
    n += 1
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        l = re.sub(r"echo '?[A-Za-z0-9+/=]{200,}'?", 'echo <base64>', l)
        if pat.search(l):
            hits += 1
            print(f, i, l.strip()[:160])
print('files scanned', n, 'hits', hits)
