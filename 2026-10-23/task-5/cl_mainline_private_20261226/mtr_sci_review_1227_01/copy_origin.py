from pathlib import Path
from difflib import unified_diff
print('Diagnosis of reviewer reference copy only, no change to evidence, scope or scientific criteria.')
for p,n in [('cl_mainline_private_20261226/mtr_sci_review_1227_01/records/intake.txt',32),('cl_mainline_private_20261226/speed_response_20261227/records/inputs.txt',30),('cl_mainline_private_20261226/speed_response_20261227/SPEED_POLICY_REVIEW_20261227.md',95)]:
    print(p,n,Path(p).read_text('utf-8-sig').splitlines()[n-1])
a=Path('cl_mainline_private_20261226/mtr_sci_review_1227_01/intake.py').read_text('utf-8-sig')
key='OWNER_COMPARATOR_SECOND_USE_BOARD_0044_20261226.txt'
typed=a.split(key+'","')[1].split('"')[0]
pinned=Path('cl_mainline_private_20261226/speed_response_20261227/SPEED_POLICY_REVIEW_20261227.md').read_text('utf-8-sig').splitlines()[94].split(' | ')[-1].strip()
print('own transcription only, bytes in hex copy',len(typed),repr(typed),'prior original reference',len(pinned),repr(pinned))
print('sole proposed script diff in full')
print(''.join(unified_diff(a.splitlines(True),a.replace(typed,pinned).splitlines(True),fromfile='intake.py',tofile='intake_r2.py',n=0)))
