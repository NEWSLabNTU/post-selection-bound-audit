"""Only administrative text, in-memory source contrasts and a new empty work folder."""
from pathlib import Path
from contextlib import ExitStack
from types import SimpleNamespace
from hashlib import sha256
import sys, re, ast, traceback

D = Path(__file__).resolve().parent
T = Path('D:/Codex/2026-10-23/task-5')
REFS = [
 [
  "cl_mainline_coord_resume_20261226/takeover/AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.md",
  "2173305f373f695e0f54a9685136ed38abace126abee1765c4664a7a9e3d861e"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_PC_RECEIPT_AND_SOURCE_NEXT_28C.txt",
  "19c31ecf9b932a93f9d22aa526828b3e520fab196d71b10a20b14f890e1ba7d6"
 ],
 [
  "cl1328_wf_origin/aux_parent_map28/HANDOFF_A23_PC41_PARENT_MAP28.md",
  "e72aa7260d61f122e971da94a74c243f13359d4b291d7bb40feb349f59b0f4c4"
 ],
 [
  "cl1328_wf_origin/aux_parent_map28/CLAIMS_HANDOFF_A23_PC41_PARENT_MAP28.txt",
  "6158e2d73ae509ae70828d965a5d3843d9dd4712c66f87db263ed553b8cd2e40"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/WF_PC41_ENGINEERING_RECEIPT_NEXT_28.md",
  "e25def3a53751ebc46db575b5b0734614cb265a13e1b70ee074901df384766f9"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_WF_PC41_ENGINEERING_RECEIPT_NEXT_28.txt",
  "27b4e2f2220d264c5a0a929ef31b1a49bad6390edc98e978cf2a782eec367cdb"
 ],
 [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_wfsummary28.json",
  "765f2a1ecf5b89f8205ea831f60e6abdd94a7730c1b02e1bf9a25dbf27287292"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_WF241_CUSTODY_PC41_AM28.md",
  "c19e2d8614b68016a928aa4b2251f9d2c016cba8671f71370c19320b96694945"
 ],
 [
  "cl1328_wf_origin/custody_pc41/HANDOFF_WF241_PC41_AM28_r2.md",
  "eee77fd32509dac80cfd5e96c02a89165523c90c6d420a6ac3cf16ed387cfe6b"
 ],
 [
  "cl1328_wf_origin/custody_pc41/CLAIMS_HANDOFF_WF241_PC41_AM28_r2.txt",
  "aa9e8aa4e56eafc5c3aed345c15a7525e7a359284b47c6b4fbb7a53d80d1a987"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/READ_WF241_EXISTING_SUMMARY_CONDITIONAL_20261228.md",
  "84b01d5b141ff3ddd7228d8bf1c467a9b4da8276bcb042d45f74134dfb8535e4"
 ],
 [
  "cl1328_wf_origin/evidence_link_pc_1228/once28/HANDOFF_WF241_IDENTITY_AM28_r2.md",
  "c10d19e711a6991cc620424ad839c605bf6c5f36f2f4e8b26258a418286c19f8"
 ],
 [
  "cl1328_wf_origin/custody_probe39/handles39.py",
  "83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a"
 ],
 [
  "cl1328_wf_origin/custody_pc41/writer41.py",
  "110596605aed98af645e90671f31422aae8b930ebf6654277a2cbd25a2e1b363"
 ],
 [
  "cl1328_wf_origin/custody_pc41/supervisor41_final.py",
  "990f687a81f9fbbb6d2c494005bf95a753b112c7f27f5d5e67e4b39e40249703"
 ],
 [
  "cl1328_wf_origin/custody_pc41/parent41_final.py",
  "57a26a0a966338d0f80cdfefe77e057d58d69f7bd0925c6936cde723490e1070"
 ],
 [
  "cl1328_wf_origin/custody_pc41/sample41_final.py",
  "901b248edda504a22969e97362f6f89fc2ad6e1e8bfd48988f6c35b33f2688b3"
 ],
 [
  "cl1328_wf_origin/custody_pc41/audit41.py",
  "34fdbf9342623ff5378caef875a963ed01e8550acdd905a1d3c34a3cdceb949c"
 ],
 [
  "cl1328_wf_origin/custody_pc41/records/audit.txt",
  "9540afb9aa5826f4115bde3c9dbe8c00ce7fa6efd12a5f18b06c38ae264f2b1d"
 ],
 [
  "cl1328_wf_origin/evidence_link_pc_1228/once28/pc_receipt.py",
  "0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728"
 ],
 [
  "cl1328_wf_origin/evidence_link_pc_1228/once28/custody38/flow38.py",
  "26003a729b45261aca6fe35d0ff8bdf56d1fae5dfe14635c61fb8f9dd3e0f607"
 ],
 [
  "cl1328_wf_origin/grant28.py",
  "78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb"
 ],
 [
  "cl1328_wf_origin/custody_pc40/HANDOFF_WF241_PC40_AM28.md",
  "1ce2016dee7ffc25bf6fbffe4f8d33732ebaf7d9782a2c32a4ff4935cca6728a"
 ],
 [
  "cl1328_wf_origin/aux_parent_direct28/custody28.py",
  "affe56e774b1148f2c4cc1ef657bf7a9c04337a9f93318fe0ec15edc3ba9214c"
 ],
 [
  "cl1328_wf_origin/aux_parent_direct28/direct28.py",
  "0c03c48a7d8286dfa0a253976787eca8eb199bfafaf85187f242b0b23bbb5d6e"
 ],
 [
  "cl1328_wf_origin/aux_parent_direct28/PRECHECK_DELTA.txt",
  "42bec352abc5862ce22221fd0d43ceb292f0f9dd28e49c29b367a6e59ac7a333"
 ],
 [
  "cl1328_wf_origin/aux_parent_direct28/direct28_final.py",
  "2f33162562674ff46400d0df35fc34b05b4550f24f6c1cfe5ce5b3eecfa4a273"
 ]
]
data = {}


def check(label, expected, observed):
    print(label, 'expected', expected, 'observed', observed, file=f, flush=True)
    if type(observed) is not type(expected) or expected != observed:
        raise ValueError(label)


def docs():
    check('location and isolated PC', True, D == T/'cl1328_wf_origin/aux_parent_direct28'
          and sys.platform == 'win32' and bool(sys.flags.isolated and sys.dont_write_bytecode))
    for i, (p, pin) in enumerate(REFS, 1):
        path = T / p
        b = path.read_bytes()
        check('C%d administrative/source digest' % i, pin, sha256(b).hexdigest())
        data[i] = b.decode('utf-8-sig')
    for i, n in ((1, 47), (3, 48), (5, 14)):
        rows = data[i+1].splitlines()
        pins = [s.split(' | ') for s in data[i].splitlines()
                if re.match(r'^C[0-9]+ \| ', s)]
        check('C%d adjacent draft' % i, 'draft sha256 after fill: ' + REFS[i-1][1], rows[1])
        check('C%d adjacent end' % i, 'RESULT: PASS', rows[-1])
        check('C%d references count' % i, n, len(pins))
        for k, kind, loc, pin in pins:
            # Receipt text only for the table and all non-operator materials.
            canon = str(T / loc[3:])
            want = f'{k} {kind} {canon} expected {pin} | observed {pin} | MATCH'
            check('C%d text only %s' % (i,k), 1, rows.count(want))
    check('prior engineering delegation', True, '工程、排期、资源和验收你代批' in data[8])
    check('prior scope exclusion and administrative holder', True,
          '排除 base.T3' in data[13] and '本会话是原 241 操作和持件岗' in data[25])
    check('this duty alone', True, '原岗负责本用途独享根、独立保管及当次调用绑定' in data[1])
    check('first refusal retained in receipt', True, '首稿标题缺引证' in data[5])


def module(label, text):
    ns = dict(__name__=label, __file__=str(Path(__file__).resolve()))
    exec(compile(text, '<' + label + '>', 'exec'), ns)
    return SimpleNamespace(**ns)


def literals(src):
    return {s.targets[0].id: s.value.value for s in ast.parse(src).body
            if isinstance(s, ast.Assign) and isinstance(s.value, ast.Constant)
            and isinstance(s.targets[0], ast.Name)}


def ordered(src, parts):
    i = 0
    for p in parts:
        n = src.find(p, i)
        if n < 0:
            return False
        i = n + len(p)
    return True


def static():
    final = data[29]
    check('pre-plan exact draft replacement', True, final == data[27]
          .replace("typ == 'sha'", "typ == 'exec'")
          .replace('need(operator == api.OP and', 'need(operator in (None, api.OP) and')
          .replace("account='thsxw', operator=operator,", "account='thsxw', operator=api.OP,"))
    direct, prev = literals(final), literals(data[17])
    check('source and handoff references', True, all(direct[k] == REFS[i-1][1] for k,i in
          [('ORDER',13),('DIRECTIVE',1),('SUPPORT',26),('SUPERVISOR',17),('PARENT',18)]))
    check('purpose / NT / writer / reader', True, all(prev[k] == REFS[i-1][1] for k,i in
          [('PURPOSE',9),('NT',15),('WRITER',16),('READER',22)]))
    check('same original role and chain', True, (prev['OP'],prev['CHAIN']) ==
          (literals(data[24])['OP'],literals(data[24])['RUN']))
    check('existing static composition line 58 only', True,
          data[21].splitlines()[57].endswith(' ' + direct['IMAGE']))
    check('original fixed namespace', 'WF241_EXISTING_AM28_C', prev['NS'])
    ref = [x.split(' | ') for x in data[13].splitlines() if x.startswith('C3213 | ')]
    check('reference without program or location disclosure', True, len(ref)==1 and
          ref[0][1]=='exec' and ref[0][2].startswith('T5\\') and ref[0][3] == prev['REQ'])
    check('prior direct call name', True, 'def from_original(parent,api):' in data[18])
    check('retained verifier and bit rule', True, 'def inspect_once(' in data[22] and
          "any(row[0]=='VALUE' for row in rows)" in data[23] and
          "any(row[0] == 'VALUE' for row in rows)" in final)
    for i in (26,29):
        compile(data[i], 'candidate', 'exec')
        tree = ast.parse(data[i])
        check('C%d no active entry' % i, 0, sum(isinstance(x, (ast.Expr,ast.If,ast.With))
              and not (isinstance(x,ast.Expr) and isinstance(x.value,ast.Constant)) for x in tree.body))
    check('order of supervisor handoff', True, ordered(data[17], ["v.save('binding.json'",
          "v.save('request.txt'", 'issuer.spend(', 'p.communicate(', 'result=conclude(',
          "v.save('verdict.json'", 'issuer.close_once(']))
    # Contrasts alter only text in memory. No second attempt, substitute issuer or execution.
    for label, src, sequence, old, new in [
        ('independent roots of trust',final,["type(_TRUST) is tuple", 'd.fixed, leaf, d.window = authorities(',
          'd.root, d.root_id = helper.fresh(', 'base.from_original(d, api)'], 'type(_TRUST) is tuple','True'),
        ('C3213 kind',final,["typ == 'exec'", 'pin == api.REQ'], "typ == 'exec'", "typ == 'sha'"),
        ('separate expected side',final,['a.wire(dict(self.fixed,','a.wire(dict(json.loads(self.entry)',
          'need(actual == self.expected)'], 'a.wire(dict(self.fixed,','a.wire(dict(json.loads(self.entry),'),
        ('prior protected spend',final,["self.used_id = self.mark('spent'", "self.state = 'spent'",
          'return True'], "self.mark('spent'", "self.mark('other'"),
        ('exits and handoff',final,["self.events[2:] == (0, 0)", 'self.helper.after_vault(',
          "self.closed_id = self.mark('closed'", 'd.complete()', "d.state = 'finished'",
          'return VERDICT, d.events, d.validated'], '(0, 0)', '(0, 1)'),
        ('metadata only',data[26],["rc = nt.create(nt.ref(h), 0x00120080", 'io.information == 1',
          'bind(nt, h.value, sid, expected, directory)'], '0x00120080, nt.ref(obj)', '0x00120081, nt.ref(obj)')]:
        check('text only ' + label + ' single change', 1, src.count(old))
        check('text only ' + label, (True,False), (ordered(src, sequence),
              ordered(src.replace(old,new,1), sequence)))


class Closing(ExitStack):
    def callback(self, fn, h):
        def close_checked():
            check('close new handle', True, bool(fn(h)))
        return super().callback(close_checked)


def proof():
    # Exact hash-checked definitions only. No invocation of PC41 supervise() or receipt logic.
    api = module('definitions', data[17])
    nt = api.native(data[15].encode('utf8'))
    helper = module('new_protection', data[26])
    with ExitStack() as top:
        token, sid, label = nt.my_user(top)
        parent = nt.open_root(str(D),0x001200A4,3,None,3,0x02200000,None)
        check('new admin workspace handle', True, parent not in (None, nt.H(-1).value))
        top.callback(nt.close, parent)
        check('workspace directory without redirect', 16, nt.info(parent).attributes & 0x410)
        leaf = 'empty_local_work_only'
        with Closing() as first:
            h, key = helper.fresh(nt, parent, sid, label, leaf, True, first)
            check('created empty work directory owner-only ACE, protected, volume, kind, no redirect or handle inheritance',
                  True, helper.bind(nt,h,sid,key) == key)
        with Closing() as post:
            again = helper.metadata(nt,parent,sid,leaf,True,key,post)
            check('after close metadata same owner/ACL and object', True, helper.bind(nt,again,sid,key) == key)
            # Observe each field of the existing verified tuple in RAM. No alteration to any object.
            check('identity comparison sensitivity only', (True,False),
                  (api.ident(nt,again) == key, api.ident(nt,again) == (key[0],key[1],key[2]^1)))
    print('Scope ends at empty work directory. No private identity, service, offer, issuance or transport tested.',file=f)


with (D/'records'/'check28.txt').open('x',encoding='utf8') as f:
    try:
        docs()
        static()
        proof()
        print('PASS ADMINISTRATIVE ONLY',file=f)
    except BaseException:
        traceback.print_exc(file=f)
        raise
