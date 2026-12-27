"""Offline. Derives the two certificate packages from the two approved order packages, edit by edit, and writes the full diff.
Each edit must match its original text exactly once; the original folders are read only."""
import hashlib,difflib,sys
from pathlib import Path
H=Path(__file__).resolve().parent
M=H.parents[1]
FROM={'08':(M/'order139s08','706acea7bb8b78dfe5e88e65be14470fce2a6d13d3127281bfd794832e4a9f55'),
      '07':(M/'order139s07','a870969ad2033aa715b7e4b8d2035ffbc340bd6c072553270508158f01f73079')}
OLDNAME={'08':'MT_CL1330_ORDER_HIGH_S08_08','07':'MT_CL1330_ORDER_HIGH_S07_07'}
DROP={'08':['current08.py'],'07':['current08.py','peer07.py']}
def sha(b):return hashlib.sha256(b).hexdigest()
def once(text,old,new):
    assert text.count(old)==1,(text.count(old),old[:90])
    return text.replace(old,new)
def supervisor(s,t):
    name='S'+s
    t=once(t,'"""One reserved directory per seed. No polling, deletion or restart."""',
        '"""Order certificate only, one new number after 08B. The formal order arm of the old number is reused unchanged.\nOne reserved directory. No deletion or restart."""')
    t=once(t,f"def dest(s):return HOME/('MT_CL1330_ORDER_HIGH_{name}_'+s)",
        f"def dest(s):return HOME/('MT_CL1330_ORDER_CERT_'+s)\nSEED='{s}'\nOTHER='{'07' if s=='08' else '08'}'\nFORMAL=HOME/'{OLDNAME[s]}'/'formal'\n"
        "GRANT={'attempt','seed','verdict','package','from_ns','until_ns','k6_active','other_ram_bytes','other_gpu_mib',\n"
        "       'ruling','supplement','authority','old_hold'"+(",'delegated'}" if s=='08' else ",'peer_package','peer_grant'}"))
    pins=('ruling','supplement','authority','old_hold')+(() if s=='08' else ('peer_package','peer_grant'))
    check=f"    need(all(type(g[k]) is str and re.fullmatch('[0-9a-f]{{64}}',g[k]) for k in {pins!r}))\n    read(D/'RULING',g['ruling'])\n"
    if s=='08':
        t=once(t,"    need(g['attempt']=='ORDER139S08' and g['delegated']==","    need(set(g)==GRANT and g['attempt']=='ORDERCERT139_08' and g['delegated']==")
        t=once(t,"    read(D/'DELEGATED_139_08.txt',g['delegated'])\n    need(len(g)==11 and g['from_ns']==1797784341835774059 and g['until_ns']==1798473540000000000\n         and g['c_live_until_ns']==1797811200000000000)\n",
            "    read(D/'DELEGATED_139_08.txt',g['delegated'])\n"+check+"    need(g['from_ns']==1797784341835774059 and g['until_ns']==1798473540000000000)\n")
    else:
        t=once(t,"    need(g['attempt']=='ORDER139S07')\n    for kind in ('request','owner'):\n        read(D/('RECOVERY_'+kind.upper()),g['recovery_'+kind])\n    need(g['recovery_request']!=g['recovery_owner'])\n    need(len(g)==13 and type(g['during_c']) is bool and g['from_ns']==1797784341835774059 and g['until_ns']==1798473540000000000\n         and g['c_live_until_ns']==1797811200000000000)\n",
            "    need(set(g)==GRANT and g['attempt']=='ORDERCERT139_07')\n"+check+"    need(g['from_ns']==1797784341835774059 and g['until_ns']==1798473540000000000)\n")
    t=once(t,"def previous():\n    # This failed parent is immutable. Never accept its previous WAIT as eligibility.\n",
        "def previous(g):\n    # This failed parent is immutable. Never accept its previous WAIT as eligibility.\n")
    t=once(t,"        need(not os.path.lexists(HOME/('MT_CL1330_ORDER_HIGH_'+name)))\n",
        "        need(not os.path.lexists(HOME/('MT_CL1330_ORDER_HIGH_'+name)))\n"
        "    import retired,concurrent139\n"
        "    # The other old program must have ended too. Then 08 C, as accepted by 08B, before anything is reserved.\n"
        "    retired.ended(OTHER);formal=retired.unused(SEED,g['old_hold'])\n"
        "    concurrent139.main08('certificate',g)\n"
        "    return formal\n")
    t=once(t,"    for old in ('MT_CL1330_ORDER_HIGH_07','MT_CL1330_ORDER_HIGH_07_code'):\n",
        "    for old in ('MT_CL1330_ORDER_HIGH_07','MT_CL1330_ORDER_HIGH_07_code','MT_CL1330_ORDER_HIGH_S08_08','MT_CL1330_ORDER_HIGH_S08_08_code',\n"
        "                'MT_CL1330_ORDER_HIGH_S07_07','MT_CL1330_ORDER_HIGH_S07_07_code'):\n")
    t=once(t,"    else:folders.extend([HOME/PREV['07'][0],HOME/'MT139-CL1311-08-a01'])\n",
        "    else:\n        folders.append(HOME/PREV['07'][0])\n        import accepted08\n        accepted08.marks()   # 08 C: its one known stop mark by digest, no other mark, no common stop\n")
    t=once(t,"def main08(role):\n    import concurrent139\n    return concurrent139.main08(role)\n",
        "def main08(role,g):\n    import concurrent139\n    return concurrent139.main08(role,g)\n")
    t=once(t,"    previous()\n    base=dest(s)\n","    formal=previous(g)\n    base=dest(s)\n")
    t=once(t,"for role in ('formal','certificate'):","for role in ('certificate',):")
    t=once(t,"            if role=='certificate':\n                need(closed['formal']['stages'][-1]['rc']==0 and read(base/'formal/CLOSED')==enc(closed['formal']))\n",
        "            need(formal['stages'][-1]['rc']==0 and read(FORMAL/'CLOSED')==enc(formal))\n")
    t=once(t,"            previous();guard(s,g);physical(s)\n","            need(previous(g)==formal);guard(s,g);physical(s)\n")
    t=once(t,"        previous()\n        publish(base/'CLOSED',dict(grant=pin,arms=closed,seed=s,release=False))\n",
        "        need(previous(g)==formal)\n        publish(base/'CLOSED',dict(grant=pin,formal_closed=sha(enc(formal)),arms=closed,seed=s,release=False))\n")
    if s=='07':
        t=once(t,"    import peer07\n    mode=peer07.status()\n    if mode=='released' or (g['during_c'] and mode=='between'):\n        reservation,extra,state,permitted=cc.prepare(s,role,g,already)\n        permitted=permitted and peer07.eligible(g,state)\n    else:\n        reservation,extra,state,permitted=24*G,24576,'waiting_s08',False\n",
            "    import peer08\n    mode=peer08.status(g)\n    if mode in ('released','judged'):\n        reservation,extra,state,permitted=cc.prepare(s,role,g,already)\n    else:\n        reservation,extra,state,permitted=24*G,24576,mode,False\n")
        t=once(t,"        # A live C must stay in production and S08 O_CERT cannot already be starting.\n        proof['ready']=peer07.eligible(g,state) and cc.state()==state\n        proof['s08']=mode\n",
            "        proof['ready']=peer08.status(g)==mode\n        proof['s08']=mode\n")
        t=once(t,"            import concurrent139 as cc,peer07\n            need(peer07.eligible(g,proof['c_phase']) and cc.state()==proof['c_phase'])\n",
            "            import peer08\n            need(peer08.status(g)==proof['s08'])\n")
    return t
def worker(s,t):
    t=once(t,"def links(s,role):\n","def links(s,role,grant):\n")
    t=once(t,"        a,receipt=S.main08(role)\n","        a,receipt=S.main08(role,grant)\n")
    t=once(t,"exception='07B' if s=='07' else None,","exception='07B' if s=='07' else '08B',")
    t=once(t,"def produce(s,role,stage,inputs,check):\n    check()\n","def produce(s,role,stage,inputs,check,grant):\n    check()\n")
    t=once(t,"    ticket=links(s,role)\n","    ticket=links(s,role,grant)\n")
    t=once(t,"o.formal_order(stage.parent/'formal/ledger',b.SEED)","o.formal_order(S.FORMAL/'ledger',b.SEED)")
    t=once(t,"def verify(s,role,stage,inputs,check):\n","def verify(s,role,stage,inputs,check,grant):\n")
    t=once(t,"Q.verify_twin(V,inputs,d,stage.parent/'formal/ledger',s,ref,fields)","Q.verify_twin(V,inputs,d,S.FORMAL/'ledger',s,ref,fields)")
    t=once(t,"    ticket=S.authenticate(s,pin)\n","    need(role=='certificate')\n    ticket=S.authenticate(s,pin)\n")
    return once(t,"[phase](s,role,stage,inputs,check)","[phase](s,role,stage,inputs,check,ticket)")
def concurrent(s,t):
    mark='\ndef runtime(s,run,t,stage'
    assert t.count(mark)==1
    return (H/'concurrent_top.py').read_text(encoding='utf-8')+t[t.index(mark)+1:]
def nss(s,t):
    t=once(t,"from supervisor import need,sha,enc,publish,read\n","from supervisor import need,sha,enc,publish,read,FORMAL\n")
    return once(t,"        parent=stage.parent/'formal'\n","        parent=FORMAL\n")
def collect(s,t):
    n=OLDNAME[s]
    t=once(t,f"b=Path('/home/thsxw')/('MT_CL1330_ORDER_HIGH_S{s}_'+s)\nd=b.with_name('{n}_code')\n",
        f"b=Path('/home/thsxw')/('MT_CL1330_ORDER_CERT_'+s)\nd=b.with_name('MT_CL1330_ORDER_CERT_{s}_code')\nformal=Path('/home/thsxw/{n}/formal/CLOSED')\n")
    t=once(t,"for role in ('formal','certificate'):","for role in ('certificate',):")
    return once(t,"    need(len(arms)==2 and json.loads(raw)==dict(seed=s,grant=pin,arms=arms,release=False))\n",
        "    need(len(arms)==1 and json.loads(raw)==dict(seed=s,grant=pin,formal_closed=sha(read(formal)),arms=arms,release=False))\n    print('CERT',raw.decode())\n")
def install(s,t):
    n=OLDNAME[s];root=f'MT_CL1330_ORDER_CERT_{s}'
    t=once(t,f"    root='{n}'\n",f"    root='{root}'\n    need(ruling.strip() and g['ruling']==sha(ruling))\n    files['RULING']=ruling\n")
    if s=='08':
        t=once(t,"def make(s,approved,raw,pin):","def make(s,approved,raw,pin,ruling):")
        gone=['MT_CL1330_ORDER_HIGH_08','MT_CL1330_ORDER_HIGH_08_code']
    else:
        t=once(t,"def make(s,approved,raw,pin,request,owner):","def make(s,approved,raw,pin,ruling):")
        t=once(t,"    need(g['attempt']=='ORDER139S07' and request.strip() and owner.strip() and request!=owner)\n    need(g['recovery_request']==sha(request) and g['recovery_owner']==sha(owner))\n    files['RECOVERY_REQUEST']=request\n    files['RECOVERY_OWNER']=owner\n",
            "    need(g['attempt']=='ORDERCERT139_07')\n")
        gone=['MT_CL1330_ORDER_HIGH_R3_08','MT_CL1330_ORDER_HIGH_R3_08_code']
    t=once(t,''.join(f"test ! {f} {x}\n" for x in gone for f in ('-e','-L')),
        "test ! -e {root}_code\ntest ! -L {root}_code\n"
        "test -f MT139-CL1311-08-a01.CL1330_08B/SUPPLEMENT\n"
        f"test \"$(cat {n}/EXIT)\" = 1\ntest ! -e {n}/certificate\ntest ! -L {n}/certificate\n"+
        ('' if s=='08' else "test -d MT_CL1330_ORDER_CERT_08_code\n"))
    # The unused command line of the original installer would not carry the ruling.
    cut=t.index("if __name__=='__main__':")
    return t[:cut].rstrip('\n')+'\n'
def wire(s,t):
    n=OLDNAME[s]
    t=once(t,f"mod.deliver('order139s{s}_'+tag","mod.deliver('ordercert"+s+"_'+tag")
    other='MT_CL1330_ORDER_HIGH_08 MT_CL1330_ORDER_HIGH_08_code' if s=='08' else 'MT_CL1330_ORDER_HIGH_R3_08 MT_CL1330_ORDER_HIGH_R3_08_code'
    t=once(t,f"for path in {n} {n}_code {other};do",f"for path in MT_CL1330_ORDER_CERT_{s} MT_CL1330_ORDER_CERT_{s}_code {other};do")
    if s=='08':
        t=once(t,"def packet(package,grant,pin):","def packet(package,grant,pin,ruling):")
        t=once(t,"g['attempt']=='ORDER139S08'","g['attempt']=='ORDERCERT139_08'")
        t=once(t,"    need(len(g)==11 and g['k6_active'] is False and ","    need(len(g)==14 and g['k6_active'] is False and ")
        t=once(t,"    need(g['c_live_until_ns']==1797811200000000000 and g['other_ram_bytes']>=0 and g['other_gpu_mib']>=0)\n    return preflight()+install.make('08',package,grant,pin)\n",
            "    need(g['other_ram_bytes']>=0 and g['other_gpu_mib']>=0)\n    return preflight()+install.make('08',package,grant,pin,ruling)\n")
        t=once(t,"        need(not extra)\n        raw=packet(package,grant,pin)\n        with (D/'dispatch139.sh').open('xb') as f:f.write(raw)\n",
            "        ruling_path,=map(Path,extra)\n        raw=packet(package,grant,pin,verified(ruling_path,json.loads(grant)['ruling']))\n        with (D/'dispatch_cert08.sh').open('xb') as f:f.write(raw)\n")
    else:
        t=once(t,"def packet(package,grant,pin,request,owner):","def packet(package,grant,pin,ruling):")
        t=once(t,"    need(len(g)==13 and type(g['during_c']) is bool and g['k6_active'] is False and ","    need(len(g)==15 and g['attempt']=='ORDERCERT139_07' and g['k6_active'] is False and ")
        t=once(t,"    need(g['c_live_until_ns']==1797811200000000000 and g['other_ram_bytes']>=0 and g['other_gpu_mib']>=0)\n    return preflight()+install.make('07',package,grant,pin,request,owner)\n",
            "    need(g['other_ram_bytes']>=0 and g['other_gpu_mib']>=0)\n    return preflight()+install.make('07',package,grant,pin,ruling)\n"
            "def judged(package,pin,note):\n"
            "    \"\"\"One small file that lets a waiting 07 go on after the mainline has judged the end of 08 to be its own. Nothing else is changed.\"\"\"\n"
            "    v=json.loads(note)\n"
            "    need(set(v)=={'attempt','decision','end','ruling'} and v['attempt']=='ORDERCERT139_08' and v['decision']=='OWN_FAILURE_08_ONLY')\n"
            "    need(all(re.fullmatch('[0-9a-f]{64}',v[k]) for k in ('end','ruling')) and (json.dumps(v,sort_keys=True,separators=(',',':'))+'\\n').encode()==note and note.count(b'\\n')==1)\n"
            "    return f\"\"\"set -eCu\n"
            "umask 077\n"
            "date -Is\n"
            "test \"$(id -u)\" = 1000090\n"
            "test \"$(hostname)\" = newslab-server139\n"
            "cd /home/thsxw/MT_CL1330_ORDER_CERT_07_code\n"
            "test \"$(pwd -P)\" = /home/thsxw/MT_CL1330_ORDER_CERT_07_code\n"
            "test \"$(sha256sum FILES|cut -c1-64)\" = {package}\n"
            "test \"$(sha256sum grant.json|cut -c1-64)\" = {pin}\n"
            "test ! -e EXIT && test ! -e PEER_JUDGED && test ! -L PEER_JUDGED\n"
            "/usr/bin/python3 -IBS - {v['end']} <<'CHECK'\n"
            "import sys\n"
            "sys.path.insert(0,'.')\n"
            "import peer08\n"
            "peer08.need(peer08.end()==sys.argv[1] and (peer08.CODE/'EXIT').read_bytes()!=b'0\\\\n')\n"
            "CHECK\n"
            "printf '%s' '{note.decode()}' > .pending_PEER\n"
            "test \"$(sha256sum .pending_PEER|cut -c1-64)\" = {sha(note)}\n"
            "chmod 400 .pending_PEER\n"
            "ln .pending_PEER PEER_JUDGED\n"
            "sha256sum PEER_JUDGED\n"
            "date -Is\n"
            "\"\"\".encode()\n")
        t=once(t,"        request_path,owner_path=map(Path,extra)\n        g=json.loads(grant)\n        raw=packet(package,grant,pin,verified(request_path,g['recovery_request']),verified(owner_path,g['recovery_owner']))\n        with (D/'dispatch139s07.sh').open('xb') as f:f.write(raw)\n",
            "        ruling_path,=map(Path,extra)\n        raw=packet(package,grant,pin,verified(ruling_path,json.loads(grant)['ruling']))\n        with (D/'dispatch_cert07.sh').open('xb') as f:f.write(raw)\n")
        t=once(t,"    elif action=='collect':\n","    elif action=='judge':\n        note_path,note_pin,ruling_path=extra\n        note=verified(Path(note_path),note_pin)\n        verified(Path(ruling_path),json.loads(note)['ruling'])\n        send('judge',judged(package,pin,note))\n    elif action=='collect':\n")
    return t
EDIT={'supervisor.py':supervisor,'worker.py':worker,'concurrent139.py':concurrent,'nss07.py':nss,'collect.py':collect,'install.py':install,'wire.py':wire}
def build(s,target):
    src,pin=FROM[s]
    names=(src/'FILES').read_bytes();assert sha(names)==pin
    old={}
    for line in names.decode().splitlines():
        h,n=line.split('  ');old[n]=(src/n).read_bytes();assert sha(old[n])==h
    new={n:b for n,b in old.items() if n not in DROP[s]}
    for n,f in EDIT.items():
        if n in new:new[n]=f(s,old[n].decode()).encode()
    for n in ['accepted08.py','retired.py']+(['peer08.py'] if s=='07' else []):new[n]=(H/n).read_bytes()
    for n,b in new.items():
        assert b'\r' not in b,n
        if n.endswith('.py'):compile(b,n,'exec')
    diff=[]
    for n in sorted(set(old)|set(new)):
        a,b=old.get(n,b'').decode('utf-8-sig').splitlines(True),new.get(n,b'').decode('utf-8-sig').splitlines(True)
        diff.extend(difflib.unified_diff(a,b,'before/'+n if n in old else '/dev/null','after/'+n if n in new else '/dev/null'))
    target.mkdir(exist_ok=True)
    for n,b in new.items():(target/n).write_bytes(b)
    listing=''.join(sha(new[n])+'  '+n+'\n' for n in sorted(new)).encode()
    (target/'FILES').write_bytes(listing);(target/'changes.diff').write_bytes(''.join(diff).encode())
    same=sorted(n for n in new if old.get(n)==new[n]);changed=sorted(n for n in new if n in old and old[n]!=new[n]);added=sorted(set(new)-set(old))
    print(s,'package',sha(listing),'files',len(new));print(' unchanged',len(same),*same);print(' changed',len(changed),*changed);print(' added',*added,'| dropped',*DROP[s])
if __name__=='__main__':
    for s in ('08','07'):build(s,M/'tail08'/('ocert'+s))
