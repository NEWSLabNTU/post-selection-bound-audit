from pathlib import Path
from fix_q import edit,W
edit(W.parent/'intake/receive_tail.py',
("need(kind in ('START','CLOSED','LIB_STOP') and kind not in seen)\n            seen[kind]=(h,text) if kind=='LIB_STOP' else (h,body(h,text))\n",
 "need(kind in ('START','CLOSED','LIB_STOP','NSS') and kind not in seen)\n            seen[kind]=(h,text) if kind in ('LIB_STOP','NSS') else (h,body(h,text))\n"),
("        c=seen['CERT'];need(",
 "        # 07 only: the name-service library differs from the one its main ledgers loaded, and that was proved again.\n"
 "        need(('NSS' in seen)==(seed=='07')==('nss' in z),'library record')\n"
 "        if seed=='07':need(seen['NSS'][0] in ('mapped_validated','unmapped_source_validated') and seen['NSS'][1]==z['nss'],'library record');r['nss']=seen['NSS'][0]\n"
 "        c=seen['CERT'];need("))
print('ok')
