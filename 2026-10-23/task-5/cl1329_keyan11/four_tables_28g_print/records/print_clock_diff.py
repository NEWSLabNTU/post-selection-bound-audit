from pathlib import Path
import difflib,hashlib
D=Path(__file__).resolve().parent
def read(name,sha):
    b=(D/name).read_bytes()
    v=hashlib.sha256(b).hexdigest()
    print(name,'observed',v,'expected',sha)
    if v!=sha:raise SystemExit(1)
    return b.decode('utf-8-sig').splitlines(keepends=True)
before='print_once_scan.py'
after='print_once_scan_r2.py'
a=read(before,'c5d5962e0e1d96c950785a7511567a1aafb30a3bdbcb7c6f50ad0e43d40949ad')
b=read(after,'7346b6072660fcc039daeba77b3bae2a2176b09180aba3ac70907bd289374e11')
print(''.join(difflib.unified_diff(a,b,before,after)),end='')
