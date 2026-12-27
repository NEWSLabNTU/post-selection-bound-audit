from pathlib import Path
W=Path(__file__).resolve().parent;T=W.parent
def edit(p,pairs):
    s=p.read_text(encoding='utf-8')
    for a,b in pairs:
        assert s.count(a)==1,(p.name,s.count(a),a[:90]);s=s.replace(a,b)
    p.write_bytes(s.encode())
edit(T/'b08_r2/classify08.py',[
("def expected(source):\n    return TITLE+'\\n'+''.join(f'  File \"{CODE/n}\", line {l}, in {f}\\n    {source[n][l-1].strip()}\\n' for n,l,f in FRAMES)+ERROR+'\\n'\n",
"""def expected(source,main):
    \"\"\"The launcher starts code/caller.py by its relative name; the interpreter may show it that way or in full.\"\"\"
    return TITLE+'\\n'+''.join(f'  File \"{main if n=="caller.py" else CODE/n}\", line {l}, in {f}\\n    {source[n][l-1].strip()}\\n' for n,l,f in FRAMES)+ERROR+'\\n'
"""),
("    if text[text.index(TITLE):]!=expected(source):","    if text[text.index(TITLE):] not in [expected(source,m) for m in (CODE/'caller.py','code/caller.py')]:")])
edit(W/'pack08b.py',[("B08=TAIL/'b08'","B08=TAIL/'b08_r2'")])
edit(W/'pack_ocert.py',[("src=TAIL/('ocert'+s);","src=TAIL/('ocert'+s+'_r2');"),("sys.path.insert(0,str(TAIL/'ocert_src'))\n","")])
edit(W/'site/posix_on_pc.py',[
("os.stat=lambda p,*a,**k:wrap(p,real['stat'](p,*a,**k))\n",
"""PROCDIR=os.path.normcase(os.path.normpath(os.path.join(R,'proc')))
def alive(pid):
    import ctypes
    k=ctypes.WinDLL('kernel32');h=k.OpenProcess(0x1000,False,pid)
    if not h:return False
    code=ctypes.c_ulong();k.GetExitCodeProcess(h,ctypes.byref(code));k.CloseHandle(h);return code.value==259
def _stat(p,*a,**k):
    try:return wrap(p,real['stat'](p,*a,**k))
    except FileNotFoundError:
        # A process folder of /proc, for the one question whether that process still exists.
        d,n=os.path.split(os.path.normcase(os.path.normpath(str(p))))
        if d==PROCDIR and n.isdigit() and alive(int(n)):return wrap(d,real['stat'](d))
        raise
os.stat=_stat
"""),
("    name=args[0].rsplit('/',1)[-1];h=host()\n","""    name=args[0].rsplit('/',1)[-1];h=host()
    for s in ('07','08') if h.get('dynamic') else ():
        # Each certificate that computes takes what 08 C was measured to take.
        d=os.path.join(R,'h','MT_CL1330_ORDER_CERT_'+s,'certificate')
        if os.path.exists(os.path.join(d,'HOST_CHECK_RECEIPT.json')) and not os.path.exists(os.path.join(d,'produce.exit')):h['free']-=6444
""")])
edit(W/'run_ocert.py',[("H=root/'h';sup=(H/'MT139-CL1311-08-a01.CL1330_08B/SUPPLEMENT').read_bytes()\n","H=root/'h';SUPPLEMENT=H/'MT139-CL1311-08-a01.CL1330_08B/SUPPLEMENT'\n"),
("other_ram_bytes=0,other_gpu_mib=0,ruling=sha(RULING),supplement=sha(sup),authority=json.loads(sup)['authority'],old_hold=sha((old/'HOLD').read_bytes()))\n",
 "other_ram_bytes=0,other_gpu_mib=0,ruling=sha(RULING),old_hold=sha((old/'HOLD').read_bytes()))\n"),
("    if s=='08':g['delegated']='99b858a540cd844dd75b61ed31eb9501efb3dea8036fb4dbfef15e3db3746562'\n    else:\n        c=H/'MT_CL1330_ORDER_CERT_08_code';g.update(peer_package=sha((c/'FILES').read_bytes()),peer_grant=sha((c/'grant.json').read_bytes()))\n",
 "    if s=='08':\n        sup=SUPPLEMENT.read_bytes();g.update(supplement=sha(sup),authority=json.loads(sup)['authority'],delegated='99b858a540cd844dd75b61ed31eb9501efb3dea8036fb4dbfef15e3db3746562')\n    else:g['s08_expected']=SUPPLEMENT.exists()\n")])
s=(W/'ocert_one.sh').read_text()
(W/'ocert_one.sh').write_bytes(s.replace('# Test only. ocert_one.sh NAME :','# Test only. ocert_one.sh NAME [no08b] :').replace('''&& "$P" -B run08b.py $S/$1 >''','''&& [ "$2" = no08b ] || "$P" -B run08b.py $S/$1 >''').encode())
print('ok')
