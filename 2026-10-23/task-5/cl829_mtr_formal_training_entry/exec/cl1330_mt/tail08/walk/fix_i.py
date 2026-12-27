from pathlib import Path
W=Path(__file__).resolve().parent
p=W/'cases_ocert.py';s=p.read_text(encoding='utf-8')
def once(a,b):
    global s;assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
once("        if during:extra=during(c,s,g)\n","""        if during:
            try:extra=during(c,s,g)
            except Exception as e:
                import traceback;extra=dict(bad_harness=traceback.format_exc()[-700:]);(CODE[s]/'COMMON_STOP').write_bytes(b'x')
""")
once("not [v for k,v in extra.items() if k.startswith('bad')]","not any(v for k,v in extra.items() if k.startswith('bad'))")
once("sender_case('sender: 08 number was never sent','07',lambda c:c.away(CODE['08']))","g7=R.grant('07');sender_case('sender: 08 number was never sent','07',lambda c:c.away(CODE['08']),g7)")
once("only=('07',);g8=R.grant('08');rc,out,err=R.issue('08',g8);report('08 number first',state('08')==DONE,got=state('08'),err=err[-300:])",
"""only=('07',);g8=R.grant('08');err=''
    if not CODE['08'].exists():rc,out,err=R.issue('08',g8)
    report('08 number first',state('08')==DONE,got=state('08'),err=err[-300:])""")
once("    c=Change()\n    try:\n        change(c)\n        try:rc","    if pick not in name:return\n    c=Change()\n    try:\n        change(c)\n        try:rc")
p.write_bytes(s.encode());print('ok')
