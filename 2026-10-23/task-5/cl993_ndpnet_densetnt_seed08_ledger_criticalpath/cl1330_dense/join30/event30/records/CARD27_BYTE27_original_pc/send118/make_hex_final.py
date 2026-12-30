from pathlib import Path
import difflib
x=Path(__file__).resolve().parent
def save(name,s):
    with (x/name).open('xb') as f:f.write(s.encode('utf-8'))
for key in ('step0','readback'):
    old=(x/(key+'.py')).read_text('utf8')
    a=(x/(key+'_hex.py')).read_text('utf8')
    b=a.replace('step0_hex.txt','step0_hex2.txt').replace('step0_hex.post','step0_hex2.post').replace('readback_hex.py','readback_hex2.py')
    b=b.replace("for field,ext,expected in zip(('script','plan'),('.py','.plan'),tokens.groups(),strict=True):","for index,(field,ext) in enumerate((('script','.py'),('plan','.plan')),1):\n            expected=tokens.group(index)")
    name=key+'_hex2.py'
    save(name,b)
    save(key+'_hex2.plan',(x/(key+'_hex.plan')).read_text('utf8').replace('step0_hex.txt','step0_hex2.txt').replace('step0_hex.post','step0_hex2.post')+'\n'+(x/'records/hex_editorial.txt').read_text('utf8'))
    save('records/'+name+'.diff',''.join(difflib.unified_diff(old.splitlines(True),b.splitlines(True),fromfile=key+'.py',tofile=name)))
    save('records/'+name+'.editorial',''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=key+'_hex.py',tofile=name)))
