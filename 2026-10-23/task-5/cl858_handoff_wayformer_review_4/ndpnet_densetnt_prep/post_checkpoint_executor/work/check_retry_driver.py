import difflib,json
from pathlib import Path
w=Path(__file__).parent
a=(w/'resume_upload_118.py').read_text();b=(w/'resume_upload_118_vpn_retry.py').read_text()
assert b==a.replace('records/resume_upload_118.txt','records/resume_upload_118_vpn_retry.txt')
(w/'records/vpn_retry_driver.diff').write_text(''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='bound driver',tofile='new receipt driver')))
print('DRIVER_CHANGE expected=receipt filename only observed=receipt filename only')
