"""Destructive-command scan of every script deployed or run for CL1135."""
import glob
import re
pat = re.compile(r'\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|mv|dd|truncate)\b|\brm\b|rmdir|unlink|os\.remove|shutil|--delete')
n = hits = 0
for f in sorted(glob.glob('code/*') + glob.glob('remote/*.sh') + ['stage/' + x for x in ('launch_rehearsal.sh', 'launch_rehearsal_high_gate.sh', 'make_release_rehearsal.py')]):
    n += 1
    for i, l in enumerate(open(f, encoding='utf-8'), 1):
        l = re.sub(r"echo '?[A-Za-z0-9+/=]{200,}'?", 'echo <base64>', l)
        if pat.search(l):
            hits += 1
            print(f, i, l.strip()[:160])
print('files scanned', n, 'hits', hits)
