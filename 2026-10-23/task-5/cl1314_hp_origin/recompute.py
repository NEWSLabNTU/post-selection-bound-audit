"""Read the PC administrative exit and source only. Never invoke the caller."""
import ast,json,sys,zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from custody import verify,need,D,ROOT,sha,RUN,BASIS,HOST
import ram
def main():
    versions,h,wrapper=verify()
    def read(s):return json.loads((D/(RUN+s)).read_bytes())
    before=read('.once.json')
    seen=read('.exit.json')
    need(sha((D/(RUN+'.exit.json')).read_bytes())=='4bddea4bfef7c05f218d85f6e6065c092368b984f1e9a2e3663fca541701636a')
    need(before['basis']==seen['basis']==BASIS and before['request_sha256']==h)
    need(before['caller_sha256']==sha((D/'m_once.py').read_bytes()))
    need(before['run']==seen['run']==RUN and before['retry'] is seen['retry'] is False)
    need(seen['status']=='MATCH' and seen['exit']==seen['wrapper_exit']==0 and seen['ssh']==9652)
    log=wrapper.parent/'ssh_log'/('9652_'+HOST)
    meta=json.loads((log/'meta.json').read_bytes())
    need(meta['request_sha256']==h and meta['rc']==0 and meta['host']==HOST and meta['n']==9652)
    need((log/'request.txt').read_text()==(D/'only_m.sh').read_text())
    need(meta['start']==seen['start'] and meta['end']==seen['end'])
    out=(log/'stdout.txt').read_bytes()
    need(sha(out)==meta['stdout_sha256'] and sha(b'')==meta['stderr_sha256']==sha((log/'stderr.txt').read_bytes()))
    M=seen['maximum_bytes']
    need(out==('MATCH 4817 4817 4817 %d\n'%M).encode())
    counts={int(k):v for k,v in seen['counts'].items()}
    archive=ROOT/'cl1312_hp_origin/code_only.zip'
    need(sha(archive.read_bytes())=='2a7e65198b7bb6b6eece12975200458573bececc3bdfd43ecdae77cb242d7ce5')
    with zipfile.ZipFile(archive) as z:
        pins=ast.literal_eval(ast.parse(z.read('cl1307_hp_heldout/pins.py')).body[1].value)
        approved={s:(r['ledger_header_sha256'],r['ledger_index_sha256']) for s,r in pins.items()}
        need(b'np.savez(buf, side_json' in z.read('cl131/ledger.py'))
        need(b'np.argmax(probs, axis=-1).astype(np.int16)' in z.read('cl131/model_adapter.py'))
        need(b'diff = (cur[act_p]' in z.read('cl1005_core.py'))
    # Verified aggregate, no claim to a current content hash.
    p=ram.from_existing_evidence(M,counts,versions,approved)
    n=p['owner_rows']
    one=ram.ARRAYS+n*(8+240+480+480)
    partial=3*one+2*M
    obs=(ROOT/'cl_mainline_next_after1313_20261216/OBS_AFTER_CL1313.txt').read_text(encoding='utf-8-sig').splitlines()
    net=int(obs[45].split()[-1])
    need(net==101906427904 and p['selected_plus_two']<=partial)
    print('Original accounting only, no new observation. All sizes in B.')
    print('Aggregate',sum(counts.values()),'M',M,'floor(M/7233)',n,'2M',2*M)
    print('Selected one CPU',one,'three simultaneous',3*one,'plus two buffers',partial)
    print('23:41 available',net,'base',ram.BASE,'partial inclusive',ram.BASE+partial)
    print('Remaining before greater-than adjustment',net-ram.BASE-partial,'strict additional maximum',net-ram.BASE-partial-1)
    print('Grid refinement for comparison only',p)
    # Confirm old action-grid bound independently by maximizing over previous and current.
    need(max(728*i+480*min(p['active_rows'],ram.TWO-i) for i in range(29,p['active_rows']+1,14))
         ==p['selected_one']-ram.ARRAYS)
    # Arithmetic on distinct source payloads. Not a full peak and not a
    # claim these phases coincide. Exclude anything already budgeted.
    print('Extra stream copy if materialized',M,'ledger side_json bytes per source copy <=',p['max_side_json'])
    print('Two hex strings per row, raw hexdigits <=',128*n,'one joined string <=',64*n)
    print('Three int64 action columns per child <=',24*n,'one int64 result <=',8*n)
    print('Per-child one D or diff array <=',480*n,'one norm grid <=',240*n,'one bool mask <=',n)
    print('A1 S+N6 outputs and gates plus chosen and masked int64 arrays per seed',ram.W*(2*60*8+2+2*8))
    print('Conditional feed copy plus equal tag payload plus two batch outputs',2*8380416+2*924672)
    free=int(obs[41].split(',')[2].split()[0])
    need(free==21860 and all('MiB' in r for r in obs[42:44]) and 'total' in obs[44])
    print('23:41 GPU0 free snapshot',free*2**20,'compute PIDs 2, not released')
    for invalid in (None,False,0,-1,1.0,''):
        try:ram.profile(invalid)
        except ValueError:pass
        else:raise ValueError('invalid quantity accepted')
    try:ram.from_existing_evidence(M,{},versions,approved)
    except ValueError:pass
    else:raise ValueError('missing coverage accepted')
    print('PASS PC arithmetic and receipt checks. No full peak, no admission.')
if __name__=='__main__':main()
