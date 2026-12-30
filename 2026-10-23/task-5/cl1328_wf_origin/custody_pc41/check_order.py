"""PC only. The original transport is text only, never imported or called."""
from pathlib import Path
import re,hashlib,ast,difflib,json
D=Path(__file__).resolve().parent
T=Path("D:/Codex/2026-10-23/task-5")
A=T/'cl_mainline_coord_resume_20261226/takeover'
S=D.parent/'evidence_link_pc_1228/once28'
name='ORDER_WF241_CUSTODY_PC41_AM28'
def eq(k,w,g):
    print(k,'expected',w,'observed',g,file=f,flush=True)
    if type(w)!=type(g) or w!=g:raise SystemExit(2)
def pin(k,p,h):
    b=p.read_bytes()
    eq(k+' PC bytes',True,p.resolve(strict=True)==p and hashlib.sha256(b).hexdigest()==h)
    return b.decode('utf8')
with (D/'records/order.txt').open('x',encoding='utf8',newline='\n') as f:
    eq("local PC only",D,T/'cl1328_wf_origin/custody_pc41')
    order='c19e2d8614b68016a928aa4b2251f9d2c016cba8671f71370c19320b96694945'
    md=pin('order',A/(name+'.md'),order)
    r=pin('receipt',A/('CLAIMS_'+name+'.txt'),'5efa8b75885b2b1495d26bc5b6f2bf34ae53a0f37503d671d98cdd2c7d0b79c2').splitlines()
    eq('order in receipt',True,r[1]=='draft sha256 after fill: '+order)
    eq('last line','RESULT: PASS',r[-1])
    rows=re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([0-9a-f]{64})\s*$',md,re.M)
    eq('claim count',12,len(rows))
    eq('receipt matches',12,sum(r.count(f'{k} sha {T/p} expected {v} | observed {v} | MATCH')==1 for k,p,v in rows))
    refs={k:pin(k,T/p,v) for k,p,v in rows if k!='C27'}
    eq('PC originals, C27 by receipt only',11,len(refs))
    eq('assignment',True,'工程、排期、资源和验收你代批' in refs['C13'])
    eq('scope',True,json.loads(refs['C3081'])['source']['answer']=='同意，仅补这些现成汇总')
    eq('prior PC gate','RESULT: PASS',refs['C162'].splitlines()[-1])
    eq('prior limit',True,'原岗和本次用途可对应' in refs['C161'] and '成员当前存在性未查' in refs['C161'])
    eq('one dedicated namespace replaces shared path only',True,all(x in md for x in ('代替前单要求固定共享绝对位置的部分','WF241_EXISTING_AM28_C','不占真实号','另写最小监督适配候选')))
    eq('same byte limitation',True,'原字节无接管该组句柄的接口' in refs['C161'])
    pin('old handle primitives',D.parent/'custody_probe39/handles39.py','83de860919f605cba382efde34023ad2701f870db68de5f3d6f1c6f621f2db8a')
    pin('old receiver definitions',S/'pc_receipt.py','0cf4a85196fafa0435d27a66555fb334903d9c78400192fc679fab6b017c8728')
    pin('old validator definitions',S/'summary_once.sh','914e950288653fcffca53d339e81da14183b7797ece54088eb64e53c4ca08cee')
    raw=refs['C1925'].replace('\r\n','\n')
    w=raw.splitlines(keepends=True)
    eq('exact length',63,len(w))
    # This is a review diff only. The approved prefix functions are bound to the
    # child image by the originating independent parent, never resolved by import.
    out=w[:32]+["        data = bound_request41(a); text = data.decode('utf-8', 'replace'); remote = 'bash --noprofile --norc -s'\n"]+w[33:39]+["    n = admit41(a, data)\n"]+w[43:52]+["    deposit41(meta, so, se)\n"]+w[58:61]+["if __name__ == '__main__':\n","    preload41()\n","    sys.exit(main())\n"]
    src=''.join(out)
    ast.parse(src)
    eq('unchanged host and deny rules',True,''.join(w[8:32]) in src and ''.join(w[33:39]) in src)
    eq('unchanged communication, deadline, meta',True,''.join(w[43:52]) in src and src.count('subprocess.run(')==1)
    eq('ordinary log, re-open, echo absent',True,all(x not in src for x in ('LOG.mkdir','a.script).read_bytes','LOG.iterdir','write_text(','write_bytes(','open(LOG','sys.stdout.write','sys.stderr.write')))
    eq('new main launch fence',True,src.count('preload41()')==1 and src.count('admit41(')==1)
    with (D/'WRAPPER41.diff.txt').open('x',encoding='utf8',newline='\n') as g:
        g.writelines(difflib.unified_diff(w,out,fromfile='original/ssh_log.py',tofile='review/supervised41.py',n=2))
    print('Only a textual diff. No wrapper or channel executed. Shared instance and historical limits unchanged.',file=f)
