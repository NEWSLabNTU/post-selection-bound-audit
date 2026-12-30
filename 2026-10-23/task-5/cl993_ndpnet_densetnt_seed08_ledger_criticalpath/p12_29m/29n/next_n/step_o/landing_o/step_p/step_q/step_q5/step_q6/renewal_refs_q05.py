"""Static references for time renewal. Does not load any operational module."""
from pathlib import Path
from hashlib import sha256
import sys, re, datetime, json, ast
D=Path(__file__).resolve().parent
T=D.parents[9]
A=T/'cl_mainline_coord_resume_20261226/takeover'
def ok(k,v,w):
    print(k,'observed',v,'expected',w)
    if type(v)!=type(w) or v!=w:raise ValueError(k)
def get(k,p,h):
    b=p.read_bytes()
    ok(k,p.resolve(strict=True)==p and sha256(b).hexdigest()==h,True)
    return b.decode('utf-8-sig')
def contains(tag,src,num,words):
    ok(tag+' '+str(num),all(v in src.splitlines()[num-1] for v in words),True)
def main():
    get('static script',Path(__file__),sys.argv[1])
    get('plan',D/'RENEW_SCOPE_Q05.txt','84a5cc8870eb69eb71990c76be4b762195cfd9c3fe756854955b7155436ada74')
    get('original status method',D/'status_clock_q05.py','8b6ea8ab045f9f62979be2ad305bf327c9b0723de27397c8da86fb0923919380')
    status=(D/'records/status_clock_q05.post').read_text('utf-8')
    ok('status already established no second attempt','unused no attempt' in status and status.endswith('unchanged=True'),True)
    grant='56bbe259862225c2af0586274c520480995871da36b3bda67b0c83f7eb9f4a81'
    r=get('r4 proof',A/'CLAIMS_DT_BUSINESS_29Q05_r4.txt','926a4e6d7600ec179f852aba16d20135056c20248257323ea13a9b213e2ea448').splitlines()
    ok('source context',r[-1]=='RESULT: PASS' and r[1]=='draft sha256 after fill: '+grant,True)
    order=get('original r4',A/'DT_BUSINESS_29Q05_r4.md',grant)
    names={"C7954":["cl_mainline_coord_resume_20261226/takeover/records/dt_book_29q8.py","f0322169d09e19d1cd4c4432b06192707d0a89eb8684eef501fa6b39049d61f9"],"C7955":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/landing_o/step_p/port_q8.py","8d3c79241d334358b87d994eb7d3d3f03c8d8003cdad45cd10b168a1f1a3d139"],"C7956":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/landing_o/step_p/step_q/binding_q8.py","062ab6f6b91791099605eaf5d7d51416f565203a0ff98714f6f07cdd9ef467ce"],"C7957":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/landing_o/step_p/step_q/dt_terms_q8.py","bf33820a3a8e6c56cd1ce00259ce53e2bf21f92c6bb81646ea93634049672d89"],"C7847":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/ready2/dense_ready.py","cba350aa2065ecce7f98959060cc5327ba404f2df44df843cd33a0123142df61"],"C7849":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/ready2/startup_room.py","9910c11d33c8d260e1e59616caa3d04285370a224a427cf430e4286dcbf903ae"],"C7852":["cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py","83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"],"C7856":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/variant/launch_dense.py","e3fac5d95f6f2668a9a95e81ea9fffb8513e900ae2c8b7d5d552045eeffc1d28"]}
    texts={k:get(k,T/key,h) for k,(key,h) in names.items()}
    tools={'operate_biz8.py':'61e9082f34339f758fe43cddf97bb25038f76779769c314bc8310e10810ea00f',
           'scope_biz8.py':'1588981567e7818f152a6e195ef9bc6497c8e459ee970625cabc0a4c6df64260',
           'notice_biz8.py':'ea011492c423bd2f47c31b9f6364a7ce42f93d0a198882df00654f8454d95e36',
           'PLAN_BIZ8.txt':'8e6c3060b07c739eee5158231629aaae47341312bbc7b1c339b6899f1d26a373',
           'records/commands_biz8.json':'5751ddcb494de4e1ef6102465d9efd7759a2c86b4507520863165e59f183e147'}
    originals={f:get(f,D/f,h) for f,h in tools.items()}
    caller=originals['operate_biz8.py']
    ok('caller and notice bind expired grant',all(grant in originals[n] for n in ('notice_biz8.py','operate_biz8.py')),True)
    ok('original book linked',names['C7954'][1] in caller,True)
    slot=next(x for x in order.splitlines() if x.startswith('DT29Q5_SLOT ')).split()
    ok('original index, foreground',slot[5:7],['2','172800'])
    ok('old order expired',datetime.datetime.now(datetime.timezone.utc)>=datetime.datetime.fromisoformat(slot[8]),True)
    ok('old caller time bound',all(d[:19] in caller for d in slot[7:9]),True)
    book=texts['C7954']
    contains('authority',book,33,[slot[7]])
    contains('authority',book,34,[slot[8]])
    contains('coverage',book,35,['end-1','end+86400*10**9'])
    contains('generation key',book,73,['stamp,admit,end,22,8,32*G'])
    contains('reservation ref',book,74,['CELL,22,gen'])
    contains('generation debits',book,147,['deployment_bound=True','observer_bound=True'])
    contains('projection',book,127,['admit<=now<end'])
    contains('control',book,183,['grant=grant','generation=gen','cpu=22','admitted_ns=admit'])
    contains('coverage gate',texts['C7852'],110,['last_check_ns+WALL<=o.expires_ns'])
    contains('worker gate',texts['C7856'],106,['now+WALL<='])
    contains('current names',texts['C7955'],20,['DT_CONTROL_ACCESS_Q5_r3.md'])
    contains('current names',texts['C7955'],21,['CLAIMS_DT_CONTROL_ACCESS_Q5_r3.txt'])
    contains('control signing',caller,116,['book.for_holder(GRANT)'])
    contains('prior installation',caller,145,['bind_signed_install'])
    contains('foreground',caller,197,['a.on_shift(**args)'])
    reservation=next(n for n in ast.parse(book).body if isinstance(n,ast.FunctionDef) and n.name=='reservation')
    keys=[n.arg for n in next(n for n in reservation.body if isinstance(n,ast.Return)).value.keywords]
    ok('original echo schema',keys,'row ref generation placement cpu admitted_ns last_check_ns expires_ns resources'.split())
    contains('reservation',book,37,['64*M,64'])
    contains('plan',book,146,['other_bytes=32*M','other_inodes=32'])
    contains('free node check',book,123,['free_inodes=128'])
    contains('pre-write margin',texts['C7849'],24,['avail-inodes-1'])
    contains('worker margin',texts['C7849'],25,['avail-inodes-3-other_inodes'])
    contains('caller cost',caller,141,['42995712,42'])
    print('Historical commitment: CPU 22, tasks 8, 1 numerical thread, GPU disabled, memory 32 GiB, wall 86400 seconds.')
    print('Same charge if renewed: unit 4096, 64 MiB / 64 nodes including 32 MiB / 32 nodes. Free-node check 128. Original margins +63/+29.')
    print('Refresh time, same keeper key, actual current capacity, generation, ref, reservation and signed pair. Regenerate the new control and request in the keeper domain after release.')
    print('This record verifies prior PC state and source links. It is not an admission or a new capacity reading.')
    scan=json.loads(get('command ledger',D/'records/pc_scope_q05.json','e76a9cac0340abcfab32787ffee316346e7cace02dbf9378965fc590938d15ac'))
    mask=re.compile(r'(?i)\b(?:rm|del|erase|remove-item|move-item|rename-item|copy-item|sudo|ssh|taskkill|kill|chmod|chown|format-volume|shutdown|reboot)\b')
    print('local Codex source records',len(scan['commands']),'literal matches',[(i,m.group()) for i,c in scan['commands'] for m in mask.finditer(c)])
    print('extra records: this source, ledger and ordinary pre/post created exclusively. No SSH or remote command.')
try:main()
except BaseException as e:
    print('STOP',type(e).__name__)
    raise SystemExit(1)