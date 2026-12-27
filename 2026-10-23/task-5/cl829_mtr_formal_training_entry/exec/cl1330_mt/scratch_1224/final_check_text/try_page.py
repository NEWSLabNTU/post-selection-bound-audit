# runs the unchanged text of make_page42.py with copies in this scratch folder, so that nothing outside is written
import sys,shutil
from pathlib import Path
Q=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final')
S=Path(__file__).resolve().parent/'page'
S.mkdir(exist_ok=False)
shutil.copy(Q/'DRAFT_DELIVERY_20261224.md',S/'DELIVERY.md');shutil.copy(Q/'WATCH_MTR_WOMD_FIRST_READ_20261224.md',S/'WATCH.md')
for n in ('DELIVERY','WATCH'): (S/('CLAIMS_%s.txt'%n)).write_text('RESULT: PASS made up for this try\n','utf-8')
shutil.copytree(Q/'dress/receipts_4',S/'receipts_4')
sys.argv=['x',str(S/'DELIVERY.md'),str(S/'WATCH.md'),str(Q/'RELEASE_DRAFT_MTR_WOMD_20261224.json'),str(S/'receipts_4'),str(S/'PAGE.md')]
exec(compile((Q/'make_page42.py').read_text('utf-8'),'make_page42.py','exec'),{'__file__':str(Q/'make_page42.py'),'__name__':'__main__'})
