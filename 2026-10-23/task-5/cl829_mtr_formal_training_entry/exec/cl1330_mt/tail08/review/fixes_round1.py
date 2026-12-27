"""Applies the accepted findings of the first readers. Sources: b08_r3 (from b08_r2), ocert_src_r4 (from ocert_src_r3), intake/receive_tail.py."""
from pathlib import Path
T=Path(__file__).resolve().parents[1]
def edit(p,*pairs):
    s=p.read_text(encoding='utf-8')
    for a,b in pairs:
        assert s.count(a)==1,(p.name,s.count(a),a[:90]);s=s.replace(a,b)
    compile(s,p.name,'exec');p.write_bytes(s.encode())
# ---- 08B
edit(T/'b08_r3/classify08.py',
("def gone(pid,tick):","""def plain(p):
    \"\"\"The conditions of read(), without opening the file.\"\"\"
    s=p.lstat()
    return stat.S_ISREG(s.st_mode) and s.st_uid==UID and s.st_nlink==1 and not s.st_mode&0o022 and p.resolve(strict=True)==p
def unfit():
    \"\"\"08B has one start. Anything it would refuse to open, or that changed after the stop, is named before that start is used.\"\"\"
    paths=json.loads(read(TOP/'START.json',START))['site']['plan']['paths'];audit=Path(paths['audit'])
    files=[TOP/n for n in ('release.json','START.json','formal.json','certificate.json')]+[BASE/'reserved/issue08.once',BASE/'reserved/received',audit/'comparison.json',audit/'census08.json']
    files+=[TOP/(s+'.'+e) for s in STAGES for e in ('exit','pid','task','done','log')]
    files+=[Path(paths[k])/r/n for k,r in (('hot','formal'),('cold','certificate')) for n in ('RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json','RUNTIME_END.json')]
    limit=(TOP/'HOLD').lstat().st_ctime_ns
    bad=[p.name for p in files if not has(p) or not plain(p) or p.lstat().st_ctime_ns>limit]
    each=list(os.scandir(audit/'diagnostics'));n=json.loads(read(TOP/'certificate.json'))['counts'][0]
    if len(each)!=n:bad.append('diagnostics %d'%len(each))
    for e in each:
        s=e.stat(follow_symlinks=False)
        if not (stat.S_ISREG(s.st_mode) and s.st_uid==UID and s.st_nlink==1 and not s.st_mode&0o022 and s.st_ctime_ns<=limit):bad.append(e.name)
    return bad[:5]
def gone(pid,tick):"""),
("    return row('RESOURCE_MARGIN','last_check_only')\n","""    # The same line stops a resource ticket that has run out; that is not the approved row.
    if (TOP/'HOLD').lstat().st_mtime_ns>=json.loads(read(BASE/'reserved/received'))['resource']['schedule']['expires_ns']:return row('CARD_OTHER','resource_ticket_expired')
    bad=unfit()
    if bad:return row('UNCLEAR','files '+' '.join(bad))
    return row('RESOURCE_MARGIN','last_check_only')
"""))
edit(T/'b08_r3/wire08b.py',
("build    LISTING TICKET PIN RULING REVIEW REQUEST   offline, prints the digest of the exact bytes to send\n","build    LISTING TICKET PIN RULING REVIEW REQUEST CLASSIFIED   offline, prints the digest of the exact bytes to send;\n         CLASSIFIED is the saved output of classify\n"),
("NAME='MT_CL1330_08B'\n","""NAME='MT_CL1330_08B'
RUN='MT139-CL1311-08-a01'
KEYS={'attempt','run','scope','verdict','request','ruling','implementation','independent_review','classified','original'}
"""),
("def packet(approved,ticket,pin,ruling,review,request):\n","""def original():
    \"\"\"The three pinned originals, taken from the classifier that will run.\"\"\"
    text=(D/'classify08.py').read_text(encoding='utf-8')
    start,=re.findall(r"^START='([0-9a-f]{64})'$",text,re.M);parent,=re.findall(r'^PARENT,PARENT_TICK=(\\d+),',text,re.M)
    return dict(START=start,HOLD=sha(enc(dict(category='ValueError',parent=int(parent)))),EXIT=sha(b'1\\n'))
def classified(raw):
    \"\"\"The one line of a saved classification, as the ticket must name it.\"\"\"
    line,=[l for l in raw.splitlines(True) if l.startswith(b'{')]
    z=json.loads(line);need(enc(z)==line and z['row']=='RESOURCE_MARGIN' and z['run']==RUN)
    return sha(line)
def packet(approved,ticket,pin,ruling,review,request,seen):
"""),
("    need(a['ruling']==sha(ruling) and","""    # Everything the program on the host would refuse is refused here, where it costs nothing.
    need(set(a)==KEYS and a['run']==RUN and a['scope']=='08B_SUPPLEMENT_ONLY' and a['original']==original() and a['classified']==classified(seen))
    need(len({a[k] for k in ('request','ruling','implementation','independent_review')})==4)
    need(a['ruling']==sha(ruling) and"""),
("exec </dev/null >receipt 2>errors\n","# Standard input stays on the terminal: tmux ends a session whose program has left the terminal completely.\nexec >receipt 2>errors\n"),
("\"$PWD/entry08.py\" {approved} {pin}\n\"\"\"","\"$PWD/entry08.py\" {approved} {pin} </dev/null\n\"\"\""),
("        approved,ticket,pin,ruling,review,request=args\n","        approved,ticket,pin,ruling,review,request,seen=args\n"),
("for p in (ruling,review,request)))","for p in (ruling,review,request,seen)))"))
# ---- order certificates
b=T/'ocert_src_r4/build.py'
edit(b,
("('ocert'+s+'_r3')","('ocert'+s+'_r4')"),
("    # Owner ruling 2026-12-22 item 4: 8,192 MiB per certificate. Folder space for two programs in every case.\n","    # Owner ruling 2026-12-22 item 4: 8,192 MiB per certificate. Folder space as before; doubled only when there must be room for two.\n"),
("st.f_bavail*st.f_frsize>=16*G and\\n           st.f_favail>=24000 and ","st.f_bavail*st.f_frsize>=(16 if extra else 8)*G and\\n           st.f_favail>=(24000 if extra else 12000) and "),
("        f\"test \\\"$(cat {n}/EXIT)\\\" = 1\\ntest ! -e {n}/certificate\\ntest ! -L {n}/certificate\\n\"+\n        '')",
 "        ''.join(f\"test \\\"$(cat {o}/EXIT)\\\" = 1\\ntest \\\"$(cat {o}_code/EXIT)\\\" = 1\\ntest ! -e {o}/certificate\\ntest ! -L {o}/certificate\\n\" for o in (n,OLDNAME['07' if s=='08' else '08'])))"),
("    other='MT_CL1330_ORDER_HIGH_08 MT","    # The new folder lies one level deeper than the approved one; the transport stays where it is.\n    t=once(t,\"L=D.parent/'link08prod'\\n\",\"L=D.parents[1]/'link08prod'\\n\")\n    other='MT_CL1330_ORDER_HIGH_08 MT"),
("    need(len(g)==14 and g['k6_active'] is False and \")\n","    need(set(g)=={'attempt','seed','verdict','package','from_ns','until_ns','k6_active','other_ram_bytes','other_gpu_mib','ruling','old_hold','supplement','authority','delegated'})\\n    need(all(re.fullmatch('[0-9a-f]{64}',g[k]) for k in ('ruling','old_hold','supplement','authority')) and g['k6_active'] is False and \")\n"),
("    need(len(g)==12 and g['attempt']=='ORDERCERT139_07' and type(g['s08_expected']) is bool and g['k6_active'] is False and \")\n","    need(set(g)=={'attempt','seed','verdict','package','from_ns','until_ns','k6_active','other_ram_bytes','other_gpu_mib','ruling','old_hold','s08_expected'})\\n    need(all(re.fullmatch('[0-9a-f]{64}',g[k]) for k in ('ruling','old_hold')) and g['attempt']=='ORDERCERT139_07' and type(g['s08_expected']) is bool and g['k6_active'] is False and \")\n"))
edit(T/'ocert_src_r4/retired.py',
("    need(set(h)=={'phase','error','ns'} and h['phase']=='certificate_admission' and h['error']=='ValueError')\n","    # Why the last question failed does not matter; that it was the waiting phase does. The exact mark is bound by its digest.\n    need(set(h)=={'phase','error','ns'} and h['phase']=='certificate_admission')\n"))
edit(T/'ocert_src_r4/share.py',
("import os,json\n","import os,json,time\n"),("from supervisor import need,read,HOME,dest\n","from supervisor import need,read,HOME,dest\nimport retired\n"),
("    if not has(arm/'START'):return 'waiting'\n","""    if not has(arm/'START'):
        # A delivery that broke off leaves a folder in which nothing runs and nothing can be started again.
        return 'waiting' if time.time()-code.lstat().st_mtime<600 or retired.running(code) else 'ended'
"""))
(T/'ocert_src_r4/README.txt').write_text('''Source of ocert08_r4 and ocert07_r4; supersedes ocert_src_r3 (packages ec846c85 and 05a27e12, never sent).
Changes after the first independent readers: the sender finds the transport program; both installers check both old numbers before they
make a folder; the sender checks the complete key set; disk limits as in the approved packages unless two programs must fit;
the reason of the old stop is bound by its digest only; a broken-off delivery of the other number counts as ended.
''',encoding='utf-8',newline='\n')
# ---- PC intake
edit(T/'intake/receive_tail.py',
("        need(w.listing()==listing,'package')","        need(sha(w.listing())==listing,'package')"),
("w=module(T/'b08_r2/wire08b.py')","w=module(T/'b08_r3/wire08b.py')"),
("src=w.verified(T/'b08_r2/receive08b.py',sha((T/'b08_r2/receive08b.py').read_bytes()))","src=(T/'b08_r3/receive08b.py').read_bytes()"),
("module(T/'b08_r2/receive08b.py').check","module(T/'b08_r3/receive08b.py').check"),
("('ocert'+seed+'_r3')","('ocert'+seed+'_r4')"),
("peak_mm={k:s['summary'][k][1]*1000 for k","peak_mm={k:s['summary'][k][1] for k"),
("original_exit=s['original']['exit'],original_mark_kept=True,","original_exit=s['original']['exit'],original_mark_as_sealed=s['original']['hold_sha'],"),
("    elif chain!='None':r.update(state='STOPPED_BEFORE_RESERVATION')\n","""    elif chain=='0':need(False,'ended while it was read; collect again')
    elif chain!='None':r.update(state='STOPPED_WITHOUT_RECORD' if seen else 'STOPPED_BEFORE_RESERVATION')
"""))
print('ok')
