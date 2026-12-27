"""parts_1225.md gets CORRECTION from parts_corr.md, with the sentence about the chain given in chain.txt."""
import re, sys
from pathlib import Path
N = Path(__file__).resolve().parent
p = N / 'parts_1225.md'
parts = dict(re.findall(r'^@@(\w+)\n(.*?)(?=^@@|\Z)', p.read_text('utf-8'), re.S | re.M))
c = (N / 'parts_corr.md').read_text('utf-8')
assert c.count('@@CHAIN@@') == 1
parts['CORRECTION'] = c.replace('@@CHAIN@@', Path(sys.argv[1]).read_text('utf-8').strip())
p.write_text(''.join('@@%s\n%s\n' % (k, v.strip('\n')) for k, v in parts.items()), 'utf-8', newline='\n')
print(sorted(parts))
