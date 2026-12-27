"""My own helper: turns the first builder text into the second one. Each replacement must match once."""
from pathlib import Path
D=Path(__file__).resolve().parent
s=(D/'build.py').read_text(encoding='utf-8')
def once(a,b):
    global s;assert s.count(a)==1,(s.count(a),a[:100]);s=s.replace(a,b)
def cut(a,b,new):
    global s;assert s.count(a)==1 and s.count(b)>=1,(a[:80],b[:80]);i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
once('''"""Order certificate only, one new number after 08B. The formal order arm of the old number is reused unchanged.\\nOne reserved directory. No deletion or restart."""''',
     '''"""Order certificate only, one new number. The formal order arm of the old number is reused unchanged.\\nOne reserved directory. No deletion or restart."""''')
once("""'other_gpu_mib',\\n"
        "       'ruling','supplement','authority','old_hold'"+(",'delegated'}" if s=='08' else ",'peer_package','peer_grant'}"))
    pins=('ruling','supplement','authority','old_hold')+(() if s=='08' else ('peer_package','peer_grant'))
""","""'other_gpu_mib',\\n"
        "       'ruling','old_hold'"+(",'supplement','authority','delegated'}" if s=='08' else ",'s08_expected'}"))
    pins=('ruling','old_hold')+(('supplement','authority') if s=='08' else ())
""")
once("""need(set(g)==GRANT and g['attempt']=='ORDERCERT139_07')\\n"+check+\"""","""need(set(g)==GRANT and g['attempt']=='ORDERCERT139_07' and type(g['s08_expected']) is bool)\\n"+check+\"""")
once("""        "    import retired,concurrent139\\n"
        "    # The other old program must have ended too. Then 08 C, as accepted by 08B, before anything is reserved.\\n"
        "    retired.ended(OTHER);formal=retired.unused(SEED,g['old_hold'])\\n"
        "    concurrent139.main08('certificate',g)\\n"
        "    return formal\\n")
""","""        "    import retired,concurrent139\\n"
        "    # Both old programs have ended and neither began its certificate. "+("Then 08 C, as accepted by 08B" if s=='08' else "Then the end of 08 C")+", before anything is reserved.\\n"
        "    retired.ended(OTHER);formal=retired.unused(SEED,g['old_hold'])\\n"
        +("    concurrent139.main08('certificate',g)\\n" if s=='08' else "    concurrent139.settled()\\n")+
        "    return formal\\n")
""")
once("""                'MT_CL1330_ORDER_HIGH_S07_07','MT_CL1330_ORDER_HIGH_S07_07_code'):\\n")
""","""                'MT_CL1330_ORDER_HIGH_S07_07','MT_CL1330_ORDER_HIGH_S07_07_code','MT139-CL1311-08-a01','MT139-CL1311-08-a01.CL1330_08B',\\n"
        "                'MT_CL1330_08B','MT_CL1330_ORDER_CERT_08','MT_CL1330_ORDER_CERT_08_code','MT_CL1330_ORDER_CERT_07','MT_CL1330_ORDER_CERT_07_code'):\\n")
""")
once("""        "    else:\\n        folders.append(HOME/PREV['07'][0])\\n        import accepted08\\n        accepted08.marks()   # 08 C: its one known stop mark by digest, no other mark, no common stop\\n")
""","""        "    else:\\n        folders.append(HOME/PREV['07'][0])\\n"+("        import accepted08\\n        accepted08.marks()   # 08 C: its one known stop mark by digest, no other mark, no common stop\\n" if s=='08' else ''))
    # Owner ruling 2026-12-22 item 4: 8,192 MiB per certificate. Folder space for two programs in every case.
    t=once(t,"int(free)>=12288+extra+g['other_gpu_mib'] and st.f_bavail*st.f_frsize>="+("8*G" if s=='08' else "(16 if state=='active' else 8)*G")+" and\\n           st.f_favail>="+("12000" if s=='08' else "(24000 if state=='active' else 12000)")+" and ",
        "int(free)>=8192+extra+g['other_gpu_mib'] and st.f_bavail*st.f_frsize>=16*G and\\n           st.f_favail>=24000 and ")
""")
cut("        t=once(t,\"    import peer07\\n    mode=peer07.status()","    return t\ndef worker(s,t):",
'''        t=once(t,"    import peer07\\n    mode=peer07.status()\\n    if mode=='released' or (g['during_c'] and mode=='between'):\\n        reservation,extra,state,permitted=cc.prepare(s,role,g,already)\\n        permitted=permitted and peer07.eligible(g,state)\\n    else:\\n        reservation,extra,state,permitted=24*G,24576,'waiting_s08',False\\n",
            "    reservation,extra,state,permitted=cc.prepare(s,role,g,already)\\n")
        t=once(t,"    if proof['ready']:\\n        # A live C must stay in production and S08 O_CERT cannot already be starting.\\n        proof['ready']=peer07.eligible(g,state) and cc.state()==state\\n        proof['s08']=mode\\n","")
        t=once(t,"            import concurrent139 as cc,peer07\\n            need(peer07.eligible(g,proof['c_phase']) and cc.state()==proof['c_phase'])\\n","")
''')
once("exception='07B' if s=='07' else '08B',\")","exception='07B' if s=='07' else '08B',\")")
once("(H/'concurrent_top.py').read_text","(H/('top'+s+'.py')).read_text")
once('''        "test -f MT139-CL1311-08-a01.CL1330_08B/SUPPLEMENT\\n"
''','''        +("test -f MT139-CL1311-08-a01.CL1330_08B/SUPPLEMENT\\n" if s=='08' else "test -f MT139-CL1311-08-a01/EXIT\\n")+
''')
once('''        ('' if s=='08' else "test -d MT_CL1330_ORDER_CERT_08_code\\n"))
''',"        '')\n")
once("need(len(g)==15 and g['attempt']=='ORDERCERT139_07' and ","need(len(g)==12 and g['attempt']=='ORDERCERT139_07' and type(g['s08_expected']) is bool and ")
cut('            "def judged(package,pin,note):\\n"','        t=once(t,"        request_path,owner_path=map(Path,extra)','')
once("return preflight()+install.make('07',package,grant,pin,ruling)\\n\"\n","return preflight()+install.make('07',package,grant,pin,ruling)\\n\")\n")
cut("        t=once(t,\"    elif action=='collect':\\n\"","    return t\nEDIT=","")
# The ruling fixes 8,192 MiB; nothing may be added to it quietly.
assert s.count("g['other_ram_bytes']>=0 and g['other_gpu_mib']>=0)\\n    return preflight()")==4
s=s.replace("\"    need(g['other_ram_bytes']>=0 and g['other_gpu_mib']>=0)\\n    return preflight()","\"    need(g['other_ram_bytes']==0 and g['other_gpu_mib']==0)\\n    return preflight()")
once("for n in ['accepted08.py','retired.py']+(['peer08.py'] if s=='07' else []):","for n in ['retired.py','share.py']+(['accepted08.py'] if s=='08' else []):")
once("for s in ('08','07'):build(s,M/'tail08'/('ocert'+s))","for s in ('08','07'):build(s,M/'tail08'/('ocert'+s+'_r2'))")
(D/'build.py').write_bytes(s.encode())
t=(D/'top07.py').read_text(encoding='utf-8')
a="    return {n:sha(read(P/n)) if os.path.lexists(P/n) else None for n in ('EXIT','HOLD','CLOSED.json')} if read(P/'EXIT') else need(False)\n"
assert t.count(a)==1
(D/'top07.py').write_bytes(t.replace(a,"    need(os.path.lexists(P/'EXIT'))\n    # Kept in the start record for disclosure only.\n    return {n:sha(read(P/n)) if os.path.lexists(P/n) else None for n in ('EXIT','HOLD','CLOSED.json')}\n").encode())
print('ok')
