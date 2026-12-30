from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[21]
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "710": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "1211": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ],
 "1575": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/kit_o.py",
  "d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b"
 ],
 "5245": [
  "cl_mainline_coord_resume_20261226/takeover/ND_SCOPE_29Q7.md",
  "b6fd7a19c62a1907dc66bf99680482bcb2526cedee9689249b05e88ddea778fe"
 ],
 "5246": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_SCOPE_29Q7.txt",
  "8530a4117b5500d4c098e38b74d740cef889477ea6c436649ef68e15eaeb90e6"
 ],
 "5249": [
  "cl_mainline_coord_resume_20261226/takeover/ND_BOOK_29Q7.md",
  "ce1508f4891cdc741e46d3f03c46a1dc489725e7f3782c6bfe372b2989bc1d6a"
 ],
 "5250": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_BOOK_29Q7.txt",
  "896be7444a970417dd073fc45a89e3b101b1e5f12c0f6d5b12c75aa8654415e6"
 ],
 "5261": [
  "cl_mainline_coord_resume_20261226/takeover/ND_TWO_BYTES_29Q7.md",
  "70b613aa07fa3ff39f68102b1f68d9b0d23225ddef08d8e6929a04ec4ace2156"
 ],
 "5262": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ND_TWO_BYTES_29Q7.txt",
  "b42696868548f590e88d0c93a72e0ced583cda7561a59e19ec9fba7774edc274"
 ],
 "5265": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/review7.py",
  "fde0a8997ae9929d591ce6bc34cec0d740f55698850b3a0c866d84d47f476649"
 ],
 "5268": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/step_q7/records/notice7.json",
  "6e09d2c8bd3ee258506734975262881961f00b8335935e4f8db24cdad7eaa114"
 ],
 "7752": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/issue_q5.py",
  "36c249d946c1d5710e572c4040bfadf715681f2fd7836f434b11337853906c67"
 ],
 "7761": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_q5/HANDOFF_P12_29Q5_r2.md",
  "58d01c3386593274cf0e7520c1daf9f08d413215b4aceef161e13abeec00cdc4"
 ],
 "7786": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/port5.py",
  "66f57fd63db29b51bb6a69ab07a2469a66cced54eba1a1f4f712488f7a029252"
 ],
 "7787": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/PORT5.txt",
  "d86252cbd7c43123447b287eed9fd2fe4bf850a2d3b7a367fbc8f712f1412629"
 ],
 "7892": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/step_q3/step_q4/step_q5/step_q6/records/ordinary_q6.tsv",
  "1581c9a5015e3d4c0f38f6cecb8492b79c13ee42ae4854b4b397fdd93ece9b30"
 ],
 "7912": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_book_29q5_12866_live.py",
  "49a69a6997a6510f2b97de9d6b79e258b749fcc73b43cd7b689144a54b7d5181"
 ],
 "7913": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_frame_29q5_12866_live.py",
  "b042deb6b47693f6dc2bd57f9a9c117fb792d071099b62dcdd73f09dd4f5c858"
 ],
 "7914": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_issue_q5_12866_live.py",
  "fefc34f63562242858abf8cf6e98c805e47381b56e180b032759c2e1653b3aa2"
 ],
 "7918": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_29q06.py",
  "c93c8f061e5488e0473416001ff2848e360eb47bb1a7ac65217d630372e442cb"
 ],
 "7919": [
  "cl_mainline_coord_resume_20261226/takeover/records/nd_resource_29q06.json",
  "55685ed698f0c730d34e686b2babcd3aa4b21fdffa63633bc07dd4a0723e118b"
 ],
 "7925": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n2/load_n2.py",
  "fdd117e91071bbfc735b24e1cab6ecb16c506d70cc242fd9abc74d655bf4edd7"
 ],
 "7926": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/preflight/SOFTWARE.tsv",
  "8fd6955efcbfcf06b48fab843cfd7e573ed0fe2263f9e378ed80937e6eec2790"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import ast,sys,inspect,json,traceback
from datetime import datetime
from types import ModuleType
from getpass import getpass
from pathlib import PurePosixPath

def pin(i):return ref[str(i)][1]
def get(i):
    p=T/ref[str(i)][0]
    b=p.read_bytes()
    ck('release '+str(i),hashlib.sha256(b).hexdigest(),pin(i))
    return b

def mod(i):
    m=ModuleType('local_'+str(i))
    m.__file__=str(T/ref[str(i)][0])
    exec(compile(data[i],m.__file__,'exec',dont_inherit=True),vars(m))
    return m

def reject(name,reason,fn):
    try:fn()
    except ValueError as exc:ck('rejected '+name,str(exc),reason)
    else:ck('rejected '+name,'accepted',reason)

def literal(i,key):
    node,=[n.value for n in ast.parse(data[i]).body if isinstance(n,ast.Assign) and
           any(getattr(a,'id',None)==key for a in n.targets)]
    return ast.literal_eval(node)

def calls(fn):
    base,=[n for n in ast.parse(data[5265]).body if isinstance(n,ast.FunctionDef) and n.name==fn]
    return [n for n in ast.walk(base) if isinstance(n,ast.Call)]
def locate(fn,target):
    m,=[n for n in calls(fn) if ast.unparse(n.func)==target]
    return m
def binds(fn,target,real):
    call=locate(fn,target)
    sig=inspect.signature(real)
    args=sig.bind(*call.args,**{k.arg:k.value for k in call.keywords})
    ck('call parameters '+target,tuple(args.arguments),tuple(sig.parameters))
    return {k:ast.unparse(v) for k,v in args.arguments.items()}
def routing(arg):
    if arg['Q']!='O' or arg['original_sizes']!='sizes':raise ValueError('route')
def echo_guard(node):
    if ast.unparse(node.args[0])!='quote' or ast.unparse(node.args[1])!='echo':
        raise ValueError('echo-source')

def check():
    global data
    data={int(k):get(int(k)) for k in ref}
    for i,j in [(5245,5246),(5249,5250),(5261,5262)]:
        pair(T/ref[str(i)][0],pin(i),pin(j))
    V,K,I,Port=map(mod,(5265,1575,7914,7786))
    ck('current turn',json.loads(data[5268])['tid'],'01a2c276-ef22-70c3-b2a1-3db80f1161a1')
    print('R71 Source: coordinator forwarded original holder confirmation on ND_TWO_BYTES_29Q7 in this turn. Manual intake of two approved software counts only. No release files or authenticated epoch supplied.',flush=True)
    ck('release aliases',(pin(7925),pin(7926)),(pin(710),pin(1211)))
    names=V.NAMES
    ck('two roles',names,('reference_n.py','landing_pin.py'))
    ck('holder order',V.ORDER,'ND_TWO_BYTES_29Q7')
    slots=K.slots(data[7926])
    bound=K.originals(data[7925])
    ck('lock role coverage',set(bound)==set(names) and all(K.pin(h) for h in bound.values()),True)
    for n,leaf in zip((48,50),names):
        row=data[7926].decode('ascii').splitlines()[n-1].split('\t')
        ck('role '+str(n),(row[0],PurePosixPath(row[2]).name,slots[leaf]==row[2]),('private',leaf,True))
    print('READY_FOR_APPROVED_LENGTHS',flush=True)
    words=getpass(prompt='').strip().split()
    ck('two positive decimal counts',len(words)==2 and all(s.isascii() and s.isdigit() and int(s)>0 for s in words),True)
    # Lengths remain in memory. Role order is exactly the two clauses of the notice.
    rows={name:(int(s),True) for name,s in zip(names,words)}
    sizes=V._lengths(names,bound,rows)
    partial={slots[n]:(bound[n],sizes[n]) for n in names}
    ck('original_sizes projects two held locks by role',len(partial)==2 and all(
        partial[slots[n]]==(bound[n],int(words[i])) for i,n in enumerate(names)),True)
    for n in names:
        negative={**rows,n:(rows[n][0],False)}
        reject('unconfirmed '+n,'release-confirmation',lambda:V._lengths(names,bound,negative))
    print('R72 Public registration only. No live frame import or ledger execution.')
    ck('scope digest',V.EVIDENCE,pin(5245))
    ck('resource digest',V.PUBLIC,pin(7919))
    ck('binder',(literal(7913,'BOOK_PIN'),I.PINS['B']),(pin(7912),pin(7912)))
    prior=literal(7752,'PINS')
    ck('only live book changed',I.PINS==dict(prior,B=pin(7912)),True)
    ck('frame issuer shared',any(isinstance(x,ast.Assign) and ast.unparse(x.value)=='F.B'
        for x in ast.parse(data[7918]).body),True)
    wire=data[7919]
    original=json.loads(wire)
    quote=dict(original,row=tuple(original['row']))
    ck('registered order',V.ATTEMPT,'P12_ND_29Q06')
    ck('registered row',quote['row'],('NDPNet',86400,32<<30,1798556861737118148,
        int(datetime.fromisoformat('2026-12-30T00:30:00+08:00').timestamp())*10**9))
    ck('admission',(V.ADMITTED_NS,quote['admitted_ns']),
        (int(datetime.fromisoformat('2026-12-29T23:42:00+08:00').timestamp())*10**9,)*2)
    ck('last and expiration',(quote['last_check_ns'],quote['expires_ns']),(quote['row'][4]-1,quote['row'][4]+86400*10**9))
    resources=quote['resources']
    ck('CPU tasks memory write nodes',(quote['cpu'],resources['tasks'],resources['allocated_bytes'],
       resources['scratch'],resources['inodes']),(23,8,32<<30,192<<20,384))
    ck('exact comparison',V.compare_public(I,wire,quote),None)
    reject('row list','reservation',lambda:V.compare_public(I,wire,original))
    changed={**quote,'resources':{**resources,'commitments':resources['commitments'][::-1]}}
    reject('commitment order','reservation',lambda:V.compare_public(I,wire,changed))
    print('R73 Static calls into the actual pinned functions, no authentic business input.')
    opening=binds('open_registered','I.open_plan',I.open_plan)
    ck('open arguments',opening,dict(B='B',frame='frame',attempt='ATTEMPT',admitted_ns='ADMITTED_NS',evidence='EVIDENCE',additional='()'))
    ck('uses F.B',sum(isinstance(n,ast.Assign) and ast.unparse(n.value)=='F.B' for n in ast.walk(ast.parse(data[5265]))),2)
    binds('before_signature','I.row_scope',I.row_scope)
    current=binds('before_signature','R.current',Port.current)
    signing=binds('before_signature','R.presign',Port.presign)
    ck('check time and terms',(current['terms'],current['last_check_ns']),('scope','now'))
    ck('real role and lengths',routing(signing),None)
    reject('issuer as owner','route',lambda:routing({**signing,'Q':'I'}))
    ck('sole presign after current',locate('before_signature','R.current').lineno<locate('before_signature','R.presign').lineno,True)
    ck('sizes from evidence',locate('before_signature','source_sizes').lineno<locate('before_signature','R.current').lineno,True)
    ck('no input from candidate',set(inspect.signature(V.before_signature).parameters).isdisjoint(
       ('proposed','candidate','pair','original_sizes','derived','caps','decision','choice','issuer_pin')),True)
    print('R74 Genuine echo call boundary only; no debit or echo simulated.')
    binds('check_echo','I.check_terms',I.check_terms)
    s=locate('check_echo','I.same')
    ck('separate echo arguments',echo_guard(s),None)
    s.args[1]=ast.Name(id='quote',ctx=ast.Load())
    reject('public self comparison','echo-source',lambda:echo_guard(s))
    print('Scope: ordinary code, existing public reservation, forwarded two-role length confirmation. No epoch, protected software, private bytes, actual installation maps, release or signature. No access to a station.')
    print('RESULT: PASS')

if __name__=='__main__':
    with (R/'verify7.txt').open('x',encoding='utf8') as rec:
        sys.stdout=rec
        try:check()
        except BaseException:
            traceback.print_exc(file=rec)
            raise SystemExit(1)
        finally:sys.stdout=sys.__stdout__
