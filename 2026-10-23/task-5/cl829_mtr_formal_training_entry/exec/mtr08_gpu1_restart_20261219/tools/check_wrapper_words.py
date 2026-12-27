"""Would the 142 connection wrapper refuse these scripts?  Uses the wrapper's own two patterns; also a script that must be refused.  usage: python -B check_wrapper_words.py WRAPPER.py SCRIPT..."""
import re
import sys
src = open(sys.argv[1], encoding='utf-8').read()
env = {'re': re}
for name in ('DENY', 'RM'):
    exec(re.search(r'^%s = .*$' % name, src, re.M).group(0), env)
bad = 0
for p in sys.argv[2:]:
    t = open(p, encoding='utf-8').read()
    hit = [m.group(0) for m in env['DENY'].finditer(t)] + env['RM'].findall(t)
    bad += bool(hit)
    print('WOULD_REFUSE' if hit else 'ACCEPTED', p, hit[:3])
probe = 'nvidia-smi\npk' + 'ill -f x\n'
print('PROBE_REFUSED' if env['DENY'].search(probe) else 'PROBE_ACCEPTED')
sys.exit(1 if bad or not env['DENY'].search(probe) else 0)
