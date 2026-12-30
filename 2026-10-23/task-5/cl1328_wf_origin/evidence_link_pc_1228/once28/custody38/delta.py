"""Static review artifact only. No installer. Never import or run the original wrapper."""
from pathlib import Path
import hashlib,difflib,ast
D=Path(__file__).resolve().parent
T=Path('D:/Codex/2026-10-23/task-5')
def h(b):return hashlib.sha256(b).hexdigest()
def need(k,a,b):
    print(k,'expected',a,'observed',b,file=f,flush=True)
    if type(a)!=type(b) or a!=b:raise SystemExit(2)
with (D/'records/delta.txt').open('x',encoding='utf8',newline='\n') as f:
    raw=(T/'cl131_post_seed2_tools/phase_b/ssh_log.py').read_bytes()
    need('base','a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2',h(raw))
    need('storage interface','26003a729b45261aca6fe35d0ff8bdf56d1fae5dfe14635c61fb8f9dd3e0f607',h((D/'flow38.py').read_bytes()))
    base=raw.decode('utf8').replace('\r\n','\n').splitlines(True)
    # Only the restricted transaction of the original wrapper. Other workflows stay on the original.
    branch="""    # REVIEW ONLY. This purpose has no public fallback. No provider supplied.
    if (a.host != '10.4.42.241' or a.timeout != 120 or a.cmd is not None or a.allow_term_own
            or a.script != r'D:\\Codex\\2026-10-23\\task-5\\cl1328_wf_origin\\evidence_link_pc_1228\\once28\\summary_once.sh'
            or hashlib.sha256(data).hexdigest() != '914e950288653fcffca53d339e81da14183b7797ece54088eb64e53c4ca08cee'):
        return 2
    # Original supervisor supplies this verified binding, never via user input or import search.
    flow, store, issued = trusted_original_context_38(LOG)
    box, ids = flow.prepare(store, issued, data)
    n = issued['n']
"""
    end="""    flow.deposit(store, issued, box, ids, meta, so, se)
    return 0
"""
    revised=''.join(base[:39])+branch+''.join(base[43:52])+end+''.join(base[59:])
    need('guards unchanged L1-39',True,revised.startswith(''.join(base[:39])))
    need('original command, timeout and raw meta unchanged L44-52',1,revised.count(''.join(base[43:52])))
    need('no fallback writes/echo',[],[k for k in ('LOG.mkdir','d.mkdir','write_bytes','write_text','sys.stdout.write','sys.stderr.write',"open(LOG / 'index.jsonl'") if k in revised])
    need('one unchanged channel site',1,revised.count('subprocess.run('))
    need('ordering',True,revised.index('flow.prepare(')<revised.index('subprocess.run(')<revised.index('flow.deposit('))
    need('syntax only',True,isinstance(ast.parse(revised),ast.Module))
    diff=''.join(difflib.unified_diff(base,revised.splitlines(True),'original/ssh_log.py','text-only/restricted-transaction/ssh_log.py',n=3))
    b=diff.encode('utf8')
    with (D/'WRAPPER38.diff.txt').open('xb') as out:need('diff bytes',len(b),out.write(b))
    need('diff readback',h(b),h((D/'WRAPPER38.diff.txt').read_bytes()))
    print('No import, call or replacement. trusted_original_context_38 deliberately unbound pending authority and native verification.',file=f)
