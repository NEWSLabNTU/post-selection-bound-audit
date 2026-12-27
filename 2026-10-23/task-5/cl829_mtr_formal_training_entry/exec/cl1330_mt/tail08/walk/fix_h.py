from pathlib import Path
W=Path(__file__).resolve().parent
p=W/'cases_ocert.py';s=p.read_text(encoding='utf-8')
def once(a,b):
    global s;assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b)
once("host_case('little card memory, then enough','08',card(free=20000),DONE,during=release_card)","host_case('card one MiB short, then exactly enough','08',card(free=12287),DONE,during=release_card)")
once("lambda z:z.update(free=40000));return","lambda z:z.update(free=12288));return")
once("host_case('common stop while waiting','08',card(free=20000)","host_case('common stop while waiting','08',card(free=12287)")
once("card(free=20000,ahead=","card(free=12287,ahead=")
once("rootname,group=sys.argv[1:3]\n","rootname,group=sys.argv[1:3];pick=sys.argv[3] if len(sys.argv)>3 else ''\n")
once('''    before={str(p):K.tree(p) for p in (RUN8,OLD['08'],OLD['07'],SUP.parent)};c=Change();extra={}\n''','''    if pick not in name:return
    before={str(p):K.tree(p) for p in (RUN8,OLD['08'],OLD['07'],SUP.parent)};c=Change();extra={}\n''')
once("    q=root/'done_order'/f'{group}{n:02}';q.mkdir(parents=True)\n","    q=root/'done_order'/f'{group}{n:02}_{time.time_ns()}';q.mkdir(parents=True)\n")
p.write_bytes(s.encode());print('ok')
