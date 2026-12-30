from pathlib import Path
import hashlib,json,re,sys,ast
work=Path(__file__).resolve().parent
prev=work.parent
T=Path.cwd()
def sha(b):
    return hashlib.sha256(b).hexdigest()
def ck(label,actual,expected):
    print(label,'observed=',actual,'expected=',expected,flush=True)
    if actual!=expected:
        raise SystemExit(2)
def pinned(p,expected):
    b=p.read_bytes()
    ck(p.name,sha(b),expected)
    return b
import difflib
name='DENSE_LINKS_1228'
new=name+'_r2.md'
old=pinned(work/(name+'.md'),'fbcfd7c54c85ce1f6405ca69072fa4f9fe4cb81a58847b89c69d107cbafc01e3').decode('utf8')
evidence=pinned(work/'REQUEST_ADMIN28.txt','4eab36211ec56800d9e50b68ae46229caa836c50c6542a0aca3c61fc0b06846c').decode('utf8')
additional=[
  "C4401 | sha | T5\\cl_mainline_coord_resume_20261226\\takeover\\DENSE_RECEIPT_DOC_ONLY_20261228.md | 2f5eb651fd60f3f75276fcafb06f7759afd73334534d96f1feac45ab0ebc7cd6",
  "C4402 | sha | T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DENSE_RECEIPT_DOC_ONLY_20261228.txt | 0e9fe0d7da35c0f8bb0fd681b28148558b79bbaa6c57dc273f049276227aaeb2",
  "C4403 | sha | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\doc_only_scope.py | eee62eac88588b7f9a1142cc4ece4b08b41c38899b7b543e91b812db4acb8193",
  "C4404 | sha | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\doc_only_scope.plan | c92d3141ecc5934d407e0010f1af33b9a4d8cf83769e48a3639fed694688b49c",
  "C4405 | sha | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\records\\doc_only_scope.pre | 7d8c7771aa5acfa2ba3cbbcfb1229a792340375a0d99ef133704c97b67e1b924",
  "C4406 | sha | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\records\\doc_only_scope.post | fd8e2ce51d68725da27caf21a04d269bc43d115de7c95df9bfab21317abaaef9",
  "C4407 | sha | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\doc_compare.py | fdc7ebd060de0084bce340952dfa45b86f0e61f8c46bd1c75a83c408c7b2b87e",
  "C4408 | sha | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\doc_compare.plan | fdb7d2ad62770cba4d3efd925dce345ce325b6a7d273cc6ae5f8cd5b292fddb0",
  "C4409 | sha | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\records\\doc_compare.pre | c12c31b148fffe5cc276e75db29613c0254acf25dd94cb00c9c2379310fcc37b",
  "C4410 | sha | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\records\\doc_compare.post | 607221541a29cd8d6f6043629d3e0dffd7229395f546e247ba2f73adc752e8dc",
  "C4411 | sha | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\DENSE_LINKS_1228.md | fbcfd7c54c85ce1f6405ca69072fa4f9fe4cb81a58847b89c69d107cbafc01e3",
  "C4412 | sha | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\CLAIMS_DENSE_LINKS_1228.txt | 804453c3ad8b724b4e6533db3fb00b4017ccb670b629a819ae90b4c628bed733",
  "C4413 | sha | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\evidence_link_pc_1228\\audit_28_01\\records\\gate28.log | 29c075cfc3a21e332d05afba40aad276871b7060d6cdd546ab092c9748ff9793",
  "C4414 | sha | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1330_dense\\join30\\event30\\records\\PC28_build_links\\ACK28_once.sh | 72acf611b21181e43c17f640969d9d8654d98bb58e6a7581c6729bbcac52d628"
]
text,claimblock=old.split('```claims\n')
lines=text.splitlines()
needle=evidence.splitlines()[7].split()[-1]
ck('claim has the assigned exact length digest',additional[-1].split(' | ')[-1],needle)
ck('claim agrees with the initial candidate',needle in lines[23],True)
for k in (12,13,14):
    lines[k-1]=lines[k-1].removesuffix(' |')+' [C4219][C4218] |'
lines[23]=lines[23].replace('字节，SHA-256','字节，按 [C4224] 第 8 行核原件 [C4414][C4410]，SHA-256')
for k,n in zip(range(48,56),(4012,4013,4014,4015,4205,4206,4207,4208)):
    lines[k-1]+=' [C'+str(n)+']'
ck('prior rows changed',[i+1 for i,(x,y) in enumerate(zip(text.splitlines(),lines)) if x!=y],[12,13,14,24,48,49,50,51,52,53,54,55])
fresh='\n'.join(lines).rstrip()+'\n\n'+"""本次仅按文证补正单另名交付。第零步核原单及旁证十四项。原候选为已经排他留存的单链接普通文件，按原字节复核，未再构造。原三份本机行政证据沿用，原域三颗确认体尚未实核。统筹对请求文件只核摘要，不转出内部绑定。未领现场、未核销。[C4401][C4402][C4403][C4404][C4405][C4406][C4407][C4408][C4409][C4410][C4414]
SUPERSEDED-OK DENSE_LINKS_1228.md 首次被拒的原稿只作缺项定位及差异依据 [C4411][C4412][C4413]。
SUPERSEDED-OK CLAIMS_DENSE_LINKS_1228.txt 首次拒绝回执仅作原十二条提示的依据 [C4412][C4413]。
"""
final=fresh+'\n```claims\n'+claimblock.rsplit('```',1)[0].rstrip()+'\n'+'\n'.join(additional)+'\n```\n'
diff=''.join(difflib.unified_diff(old.splitlines(True),final.splitlines(True),fromfile=name+'.md',tofile=new))
with (work/'records'/'doc_only.diff').open('xb') as f:f.write(diff.encode('utf8'))
with (work/new).open('xb') as f:f.write(final.encode('utf8'))
print('diff',sha(diff.encode()))
print('r2',sha(final.encode()))
