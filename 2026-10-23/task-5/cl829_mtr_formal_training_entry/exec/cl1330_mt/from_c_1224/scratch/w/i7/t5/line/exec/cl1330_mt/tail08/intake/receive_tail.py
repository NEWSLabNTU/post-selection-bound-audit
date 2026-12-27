"""PC side, offline. Checks a received administrative stream against what was sent, and prints the few numbers to report.
Nothing here opens a ledger, a shard, a label or a connection.
  receive_tail.py 08b  TAG OUT_SHA STATUS_SHA LISTING TICKET_SHA
  receive_tail.py cert SEED TAG OUT_SHA STATUS_SHA GRANT_PATH GRANT_SHA
The two SHA values of the stream are the ones the transport printed when the stream arrived."""
import sys,json,hashlib,re,types
from pathlib import Path
D=Path(__file__).resolve().parent;T=D.parent;M=T.parent;T5=M.parents[2]
CONTACT=M/'link08prod'
PARSER=(T5/'cl1330_keyan10/mt/primary30/order_return.py','940fe799a2123d842283c1b213ebdaa90d85fed1e2dd2d1e50f3985640cbf00f')
TOTALS=dict(windows=32,actions=273,windows_without_context_object=0,actions_equal_to_the_native_input=32)
OLD={'08':'9f2f3d56f59a4a9b612ecb2a98c6db26ecfdf3d2bb9ba56bc81d9e6dcc00d035','07':'3266b6f67f062201cbef744e2fb3fb2a69055bd8c090e77db6da945adb8c911d'}
def need(ok,why='received stream'):
    if not ok:raise ValueError(why)
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def hexa(h):return type(h) is str and re.fullmatch('[0-9a-f]{64}',h) is not None
def read(p,pin):
    b=Path(p).read_bytes();need(sha(b)==pin,'digest of '+Path(p).name);return b
def module(path,pin=None):
    b=read(path,pin) if pin else Path(path).read_bytes();m=types.ModuleType(Path(path).stem);m.__file__=str(path);exec(compile(b,str(path),'exec'),m.__dict__);return m
def stream(tag,sent,out,status):
    """What came back belongs to exactly the command that was sent. The collector ends with 1 when the number it asks about was stopped."""
    f=lambda ext:CONTACT/(tag+'.'+ext)
    begin,end,rc=json.loads(read(f('status'),status))
    need(begin<=end and rc in (0,1) and f('err').read_bytes()==b'','transport')
    need(f('cmd').read_bytes()==b'bash --noprofile --norc -s' and f('input.sha256').read_bytes()==sha(sent).encode(),'command')
    return read(f('out'),out),rc
STAMP=r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d[+-]\d\d:\d\d'
def between(raw,rc=0):
    lines=[l for l in raw.decode('utf-8').splitlines() if l]
    need(len(lines)>=2 and re.fullmatch(STAMP,lines[0]) and bool(re.fullmatch(STAMP,lines[-1]))==(rc==0),'time lines')
    return lines[0],lines[1:-1] if rc==0 else lines[1:]
def receive08b(raw,ticket,check):
    at,lines=between(raw);need(len(lines)==1);z=json.loads(lines[0]);need(enc(z).decode()==lines[0]+'\n','one line')
    if z['state']!='SEALED':return dict(at=at,**{k:v for k,v in z.items()})
    need(sha(enc(z['supplement']))==z['sha']);s=check(z['supplement'],ticket)
    return dict(at=at,state='SEALED',error_bytes=z['error_bytes'],supplement_sha=z['sha'],authority=s['authority'],windows=s['census']['windows'],actions=s['census']['actions'],hold_N4=s['census']['hold_N4'],
        winner_changes=s['summary']['winner_changes'],order_changes=s['summary']['order_changes'],set_changes=s['summary']['set_changes'],
        above_1mm={k:s['summary'][k][3] for k in ('winner','ordered','all64')},peak_mm={k:s['summary'][k][1] for k in ('winner','ordered','all64')},
        original_exit=s['original']['exit'],original_mark_as_sealed=s['original']['hold_sha'],cause=s['original']['cause'],scientific_release=s['scientific_release'])
def receive_cert(raw,rc,seed,grant,pin,compare):
    g=json.loads(grant);need(sha(grant)==pin and enc(g)==grant and g['seed']==seed and g['attempt']=='ORDERCERT139_'+seed,'grant')
    at,lines=between(raw,rc);r=dict(at=at,seed=seed,state=None);seen={}
    head=re.fullmatch(r'CHAIN (None|\d+) EXIT (None|\d+) controller_bytes (\d+)',lines[0]);need(head,'first line')
    chain,ended=head[1],head[2];need((rc==1)==(ended not in ('None','0')),'end of the collector');r.update(chain_exit=chain,exit=ended,controller_bytes=int(head[3]))
    def body(h,text):
        z=json.loads(text);need(enc(z).decode()==text+'\n' and sha(enc(z))==h,'record bytes');return z
    for line in lines[1:]:
        k,rest=line.split(' ',1);need(k not in seen or k=='certificate','twice '+k)
        if k in ('HOLD','DEFERRED'):seen[k]=json.loads(rest)
        elif k=='WAIT':seen[k]=json.loads(rest)
        elif k=='certificate':
            kind,h,text=rest.split(' ',2);need(kind in ('START','CLOSED','LIB_STOP','NSS') and kind not in seen)
            seen[kind]=(h,text) if kind in ('LIB_STOP','NSS') else (h,body(h,text))
        elif k=='HOST_CHECK_RECEIPT.json':
            h,v=rest.split();need(hexa(h) and v=='pass','host check');seen[k]=h
        elif k in ('PRODUCED','produce.exit','verify.exit'):h,text=rest.split(' ',1);seen[k]=(h,body(h,text))
        elif k=='CERT':seen[k]=json.loads(rest)
        elif k=='PAIR_CLOSED':need(hexa(rest));seen[k]=rest
        else:need(False,'unknown line '+k)
    if 'START' in seen:
        z=seen['START'][1];p=z['proof']
        need(z['role']=='certificate' and z['grant']==pin and z['seed']==seed and g['from_ns']<=z['ns']<g['until_ns'] and p['ready'] is True,'start')
        need(p['free']>=8192*p['room_for'] and p['room_for'] in (1,2),'card room at the start')
        r['start']=dict(ns=z['ns'],free_mib=p['free'],net_bytes=p['net'],room_for=p['room_for'],other=p['other'])
    if ended=='0':
        need(chain=='0' and set(seen)>={'START','HOST_CHECK_RECEIPT.json','PRODUCED','produce.exit','verify.exit','CLOSED','CERT','PAIR_CLOSED'} and not {'HOLD','DEFERRED','LIB_STOP'}&set(seen),'complete')
        z=seen['CLOSED'][1]
        need(z['role']=='certificate' and z['release'] is False and z['start']==seen['START'][0] and z['host']==seen['HOST_CHECK_RECEIPT.json'],'links')
        need(z['totals']==TOTALS,'totals');need(seen['PRODUCED'][1]==dict(windows=TOTALS['windows'],actions=TOTALS['actions'],host=z['host']),'produced')
        need(z['stages']==[seen[x][1] for x in ('produce.exit','verify.exit')] and [x['rc'] for x in z['stages']]==[0,0],'stages')
        need(set(z['pins'])=={'RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json'} and all(map(hexa,z['pins'].values())),'pins')
        # 07 only: the name-service library differs from the one its main ledgers loaded, and that was proved again.
        need(('NSS' in seen)==(seed=='07')==('nss' in z),'library record')
        if seed=='07':need(seen['NSS'][0] in ('mapped_validated','unmapped_source_validated') and seen['NSS'][1]==z['nss'],'library record');r['nss']=seen['NSS'][0]
        c=seen['CERT'];need(c==dict(seed=seed,grant=pin,formal_closed=OLD[seed],arms=dict(certificate=z),release=False) and sha(enc(c))==seen['PAIR_CLOSED'],'closing')
        r.update(state='CLOSED',closed=seen['PAIR_CLOSED'],certificate_closed=seen['CLOSED'][0],formal_closed=OLD[seed],order_actions=z['totals']['actions'],matched_32=compare(z['tail'],True))
    elif 'HOLD' in seen:need(ended=='1' or chain=='1','stop');r.update(state='HELD',phase=seen['HOLD']['phase'],error=seen['HOLD']['error'],lib_stop=seen.get('LIB_STOP'))
    elif 'DEFERRED' in seen:r.update(state='DEFERRED',detail=seen['DEFERRED'])
    elif chain=='0':need(False,'ended while it was read; collect again')
    elif chain!='None':r.update(state='STOPPED_WITHOUT_RECORD' if seen else 'STOPPED_BEFORE_RESERVATION')
    else:r['state']='COMPUTING' if 'START' in seen else 'WAITING'
    if r['state'] in ('WAITING','DEFERRED') and 'WAIT' in seen:
        p=seen['WAIT']['proof'];r['last_wait']={k:p.get(k) for k in ('time_ns','free','net','other','room_for')}
    return r
def main(kind,*a):
    if kind=='08b':
        tag,out,status,listing,ticket=a;w=module(T/'b08_r3/wire08b.py')
        need(sha(w.listing())==listing,'package');src=(T/'b08_r3/receive08b.py').read_bytes()
        raw,rc=stream('tail08b_collect_'+tag,w.ask(src,listing,ticket),out,status);need(rc==0,'collector')
        return receive08b(raw,ticket,module(T/'b08_r3/receive08b.py').check)
    need(kind=='cert');seed,tag,out,status,path,pin=a;need(seed in OLD)
    P=T/('ocert'+seed+'_r4');grant=read(path,pin);package=json.loads(grant)['package']
    pins=dict(reversed(l.split('  ')) for l in read(P/'FILES',package).decode().splitlines())
    sent=f"set -eu\ndate -Is\n/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/i7/bin/python3 -IBS - {seed} {package} {pin} <<'END'\n".encode()+read(P/'collect.py',pins['collect.py'])+b"\nEND\ndate -Is\n"
    raw,rc=stream('ordercert'+seed+'_collect'+seed+'_'+tag,sent,out,status)
    return receive_cert(raw,rc,seed,grant,pin,module(*PARSER).compare)
if __name__=='__main__':print(json.dumps(main(*sys.argv[1:]),sort_keys=True,indent=1))
