"""Waits until a file has a line that matches, at most N seconds. Usage: wait_line.py <file> <regex> <seconds>"""
import re, sys, time
from pathlib import Path
t = time.time()
while time.time() - t < float(sys.argv[3]):
    m = re.search(sys.argv[2], Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace'), re.M)
    if m: print('FOUND', m.group(0)[:200], round(time.time() - t)); sys.exit(0)
    time.sleep(5)
print('NOT_YET'); sys.exit(1)
