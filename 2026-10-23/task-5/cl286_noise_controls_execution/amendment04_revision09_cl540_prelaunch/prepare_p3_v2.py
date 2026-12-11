"""Pre-execution review fix: place original assertion collector on fixture path.

prepare_p3.py has not been executed. Its upload omitted the collector imported
by p3_remote_entry. This new preparation script adds exactly that unchanged
file; all role/deadline/order/89 assertion expectations remain the same.
"""
from pathlib import Path
C=Path(__file__).resolve().parent
source=(C/'prepare_p3.py').read_text(encoding='utf-8')
old="members['production_config.json']=(code/'config.json').read_bytes()"
new=old+"\nmembers['test_sources/cl286_constructed.py']=(code/'cl286_constructed.py').read_bytes()"
assert source.count(old)==1
source=source.replace(old,new)
compile(source,str(C/'prepare_p3.py'),'exec')
exec(compile(source,str(C/'prepare_p3.py'),'exec'),dict(__name__='__main__',__file__=str(C/'prepare_p3.py')))
