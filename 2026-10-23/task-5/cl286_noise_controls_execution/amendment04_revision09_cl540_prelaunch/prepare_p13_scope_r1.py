"""Add the known revision06 STATUS report's root before the first P13 query.

The original preparation only matched REPORT filenames; revision06's retained
document is STATUS_CL286_AMENDMENT_04_REVISION_06_20261121_0440.md. No P13 server
query has been executed. Preserve the first prepared query and driver.
"""
from pathlib import Path
import ast,hashlib,json,re
C=Path(__file__).resolve().parent;R=C/'records';B=C.parent
old=C/'p13_remote_query.py';prefix,body=old.read_text(encoding='utf-8').split('\n',1);roots=ast.literal_eval(prefix.split('=',1)[1])
status=B/'STATUS_CL286_AMENDMENT_04_REVISION_06_20261121_0440.md';found=sorted(set(re.findall(r'/home/thsxw/cl131/cl286_rehearsal241_[0-9]+',status.read_text(encoding='utf-8'))));newroots=sorted(set(roots)|set(found))
query=C/'p13_remote_query_r1.py'
with query.open('x',encoding='utf-8',newline='\n') as f:f.write('ROOTS='+repr(newroots)+'\n'+body)
driver=(C/'run_p13_query.py').read_text(encoding='utf-8');assert driver.count("C/'p13_remote_query.py'")==2
with (C/'run_p13_query_r1.py').open('x',encoding='utf-8',newline='\n') as f:f.write(driver.replace("C/'p13_remote_query.py'","C/'p13_remote_query_r1.py'"))
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
with (R/'P13_SCOPE_R1_PREPARATION.json').open('x',encoding='utf-8') as f:json.dump(dict(reason=__doc__,old_roots=roots,new_roots=newroots,source=str(status),source_sha256=sha(status),old_query_sha256=sha(old),new_query_sha256=sha(query)),f,indent=2)
print(json.dumps(dict(roots=newroots,server_queries_so_far=0)))
