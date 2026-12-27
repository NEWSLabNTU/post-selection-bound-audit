"""Before the first run: the harness retries a replace/remove that Windows refuses while the chain has the file open."""
import sys
p = sys.argv[1]
s = open(p, encoding='utf-8', newline='').read()
for old, new, n in (
    ("FIRST = {'epoch': 1,", "def again(call, *args):\n    for _ in range(100):      # Windows refuses to replace or remove a file another process has open for reading\n        try:\n            return call(*args)\n        except PermissionError:\n            time.sleep(0.05)\n    return call(*args)\n\n\nFIRST = {'epoch': 1,", 1),
    ("os.replace(str(tmp), str(self.b / name))", "again(os.replace, str(tmp), str(self.b / name))", 1),
    ("os.replace(str(tmp), str(self.record))", "again(os.replace, str(tmp), str(self.record))", 1),
    ("lambda c: os.remove(str(c.b / 'proc/4242/cmdline'))", "lambda c: again(os.remove, str(c.b / 'proc/4242/cmdline'))", 1)):
    assert s.count(old) == n, (s.count(old), old)
    s = s.replace(old, new)
open(p, 'w', encoding='utf-8', newline='').write(s)
print('patched')
