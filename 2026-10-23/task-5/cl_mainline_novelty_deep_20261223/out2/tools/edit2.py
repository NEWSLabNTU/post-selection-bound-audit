# -*- coding: utf-8 -*-
import io
p='tools/build_items.py'; s=io.open(p,encoding='utf-8').read()
def sub(a,b):
    global s; assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
sub('''start = min(r["time"] for r in allrec)\n''','''last = ""\n''')
sub('''    c = (r.get("message") or {}).get("content")\n''','''    last = r.get("timestamp") or last; c = (r.get("message") or {}).get("content")\n''')
sub('''q[x["id"]] = (r["timestamp"], x["input"])''','''q[x["id"]] = (last, x["input"])''')
io.open(p,'w',encoding='utf-8',newline='\n').write(s)
