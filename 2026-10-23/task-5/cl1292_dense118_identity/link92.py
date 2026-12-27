"""Offline only. Original administrative receipts plus the immutable metadata query. No model imports."""
import csv,hashlib,json,re,shlex
from collections import Counter
from pathlib import Path
here=Path(__file__).resolve().parent
pins={
 "4": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_main118\\code\\main_job.sh",
  "0854e94803d1f47e2fb4ce50a56b2c6bc7337b6cd2f32242b970068274e9344a"
 ],
 "5": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\n0_ledger_r4.py",
  "b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461"
 ],
 "6": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_main118\\code\\check_main.py",
  "3ac3820c3f8d94136c2b8984cb02696235d619e4a619b190c863e7784a4e2463"
 ],
 "7": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_main118\\scripts\\arm118_main_03.sh",
  "83cd370299138542890c71e04d4efdafe15709463d7eba2101102ec709167c42"
 ],
 "8": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1147_118_abd\\ref_s7\\entry\\shared_actions.py",
  "36419fc0410243d129e1d4e4256e21ac088d70d78f62f9b28cf83f298ec7ab1a"
 ],
 "9": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_after06\\outputs\\INVENTORY_06.csv",
  "c9cad9aedd4f9ad8313085ace9a708230434ae3a9b4e855f43b4a3c202320d43"
 ],
 "10": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_after06\\outputs\\INVENTORY_07.csv",
  "adc38b2e0d5ca4db70aacc0609f9487f2b160c8bd50938e28eb1af93fd92387e"
 ],
 "11": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_after06\\outputs\\INVENTORY_08.csv",
  "cf7a9fec9ba2b1b39c801f7d35a04697043f8291ec7cc4ed5ec31d8fa7ec131b"
 ],
 "12": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\inv06_20261214212612",
  "058ec3d2cf69be84e5111c2b6f94f33724d39b4f6537a994c09731ae6f5e628c"
 ],
 "13": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\inv07_20261214222512",
  "844f5a4b69c3df7481157889a8ea1b700047bf07b249194a032f8d25ba22015a"
 ],
 "14": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\inv08_20261215024120",
  "2cb84590c8f8af44c966eaa1f7c89f79d813bffdc942943b39d09a25d04b7563"
 ],
 "15": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1175_armed_main_03",
  "0bc3a09ccc7f8d7fa756e628c3cecfea07b1e3053ae18c8b14e848df8c3d7b02"
 ],
 "16": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\codex118_20261215024109",
  "0c39f51bd149314962a2d4192df424db2c04c92a07844aa2f6a0da68da079b28"
 ],
 "17": [
  "cl1280_environment_evidence\\DENSE_CL1280_SHARDS.tsv",
  "4b9ff5eef15784f62e342de5e2afc97d74fe551b0b137e1644fb29c3602ca6cf"
 ],
 "18": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_n1zero118\\FACTS_CL1077_01.txt",
  "49dd181c491c4b709a654acc26ff48d87d4c486ac94d6293b6e05d966e5f4db7"
 ],
 "22": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\tools\\n0_118.py",
  "f20d38c3846d5eb7c5b3a27b1f4f9f5c422d9228380288d723290e6a34a88d58"
 ],
 "24": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1148_collect_01",
  "fe3095a87c84708de70ff88c52092cf266e15825c79c22b3f25a3a39384174a2"
 ],
 "25": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1148_ctrain\\code_07\\full_job.sh",
  "6ca64401d9fb117364a20cff4a09dc8696800901f77fa4bc8f743aacf2ca45cc"
 ],
 "26": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1148_ctrain\\code\\forward_train.py",
  "87a9f35515f90d329f48018acefa498823dbee174941bfb44decfb4079989810"
 ],
 "27": [
  "cl1292_dense118_identity\\identity118_92_r2.sh",
  "e0d5f36f426f00f16f0d2b231e3b63c9312a043689ba1f2c14c5673a49479d89"
 ],
 "30": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1292_118_identity01",
  "69fec20536cd7396b13787b0c87da40c33979eca86241632d7476b72ec8400a5"
 ],
 "31": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\cl1148_ctrain\\PLAN_DIGESTS_CL1148_04.txt",
  "d493920a4194c6c72c6682698a7258e46cd7bdf212c5ccf96e880e62983aec8d"
 ]
}
lines={}
for i,(p,h) in pins.items():
    v=(here.parent/p).read_bytes()
    assert hashlib.sha256(v).hexdigest()==h,(i,p)
    lines[int(i)]=v.decode('utf-8-sig').splitlines()
def sha(i):return pins[str(i)][1]
def name(i):return Path(pins[str(i)][0]).name
def val(text,k):
    return re.search(r'(?:^|;\s*|\s+)'+k+r'=([^; ]+)',text)[1]
script=lines[4]
const={k:val(script[j-1],k) for k,j in [('PY',8),('J',7),('Z',7),('D',8),('N',9),('LIMIT',11),('ENTRY',11)]}
assert const['ENTRY']==sha(5)
def dictline(s,prefix):
    assert s.startswith(prefix+' ')
    return json.loads(s[len(prefix)+1:])
record=lines[30]
assert record[0].endswith(sha(22)) and record[2].endswith(sha(27)) and record[-1].endswith('EXIT 0')
job=dictline(record[5],'JOB')
assert job['job_pid']==int(lines[15][16].split()[-1])
assert dictline(record[42],'COMPLETE')['count']==36
logrows={dictline(x,'LINK')['name']:(i,dictline(x,'LINK')) for i,x in enumerate(record,1) if x.startswith('LINK ')}
assert len(logrows)==36
for k in (4,5,6):
    assert job['code']['code/'+name(k)]==sha(k)
idx={(z['seed'],z['shard']):(n,z) for n,z in enumerate(csv.DictReader(lines[17],delimiter='\t'),2)}
gaps=[]; link=[]
for j in range(3):
    seed=str(20261006+j)
    col=9+j; old=12+j
    ilines=lines[old]
    inv=list(csv.DictReader(lines[col]))
    assert len(inv)==12
    for q,z in enumerate(inv):
        sh='s%02d'%q
        path=Path(z['path'])
        attempt=path.parent.name
        assert attempt==seed+'_'+sh+'_'+job['session']+'_a1'
        num,x=logrows[attempt]
        n,y=idx[(seed,sh)]
        ix=[i for i,t in enumerate(ilines) if ' SHARD_CHECK '+attempt+' rc=0' in t]
        assert len(ix)==1
        k=ix[0]
        end=ilines.index('}',k+1)
        c=json.loads('\n'.join(ilines[k+1:end+1]))
        head=x['header']
        assert Path(c['run'])==path.parent and path.name=='main_0.sqlite'
        assert c['file_sha256']==z['file_sha256']==x['stored_db_sha']==y['file_sha256']
        assert c['file_bytes']==int(z['file_bytes'])==int(y['file_bytes'])
        assert x['rows_sha']==c['rows_sha256']==y['rows_sha256']
        assert x['nwin']==c['windows']==int(y['windows'])==c['s0_bitwise_equal']
        assert x['nact']==c['rows']==int(y['actions']) and c['exit']==0 and not any(c[u] for u in ('identity_failed','keys_failed','values_failed','s0_not_equal'))
        assert sha(6)==x['checker']==c['script_sha256']==y['checker_sha256']
        assert head['n0_sha256']==sha(5) and head['action_code_sha256']==sha(8)
        assert head['action_table_sha256'] in '\n'.join(lines[5])
        assert head['checkpoint']==val(script[29+j],'ck').replace('$D',const['D'])
        assert head['checkpoint_sha256']==val(script[29+j],'weight')
        assert head['batch']=='one item per model call'
        assert x['card']==job['cards'][x['slot']]==val(script[9],'GPU'+str(x['slot']))
        assert x['result_line']==x['log_lines']==1 and not any(x['hits'].values()) and not x['aux_names']
        assert not any(re.search('version|device|runtime|torch|pid|tf32|precision',z0,re.I) for z0 in x['meta_keys']+x['receipt_keys'])
        args={**const,'g':x['card'],'seed':seed,'ck':head['checkpoint'],'o':path.parent.as_posix(),'w':const['Z']+'/shards/'+sh+'.txt','dev':'cuda:0'}
        cmd=re.sub(r'\$([a-zA-Z0-9_]+)',lambda m:args[m[1]],script[38].strip())
        argv=shlex.split(cmd.split(' > ')[0])
        assert argv[-1]=='cuda:0' and argv[1].endswith(x['card'])
        ev=f"{name(30)}:{num} | {name(col)}:{q+2} | {name(old)}:{k+1}-{end+1} | {name(17)}:{n}"
        jl='/'.join(str(x[f]) for f in ['start_line','exit_line','check_line'])
        gaps.append(dict(seed=seed,shard=sh,attempt=attempt,host=job['host'],windows=x['nwin'],actions=x['nact'],matching_header_and_receipt='yes',joblog_start_rc_check=jl,scheduled_slot=x['slot'],CUDA_VISIBLE_DEVICES=x['card'],logical='cuda:0',batch=head['batch'],stored_xy_and_score=head['xy_dtype']+' / '+head['scores_dtype'],worker_pid='unrecorded',actual_argv='unrecorded (reconstructed separately)',actual_loaded_python_torch_numpy_cuda_cudnn='unrecorded',effective_precision_TF32_determinism='unrecorded',process_device_attestation='unrecorded (assigned UUID only)',evidence=ev))
        link.append(dict(attempt=attempt,job_pid=job['job_pid'],job_log_sha256=job['job_log_sha'],start=x['ts_start'],rc0=x['ts_end'],check0=x['ts_check'],done=x['done'],run=path.parent.as_posix(),sqlite_sha256_prior=z['file_sha256'],rows_sha256_prior=x['rows_sha'],header_normalized_sha256=x['meta_sha'],receipt_sha256=x['receipt_sha'],result_log_sha256=x['log_sha'],worker_log_line=x['result_line'],checkpoint_sha256=head['checkpoint_sha256'],input_table_sha256=head['action_table_sha256'],n0_sha256=head['n0_sha256'],actions_sha256=head['action_code_sha256'],checker_sha256=x['checker'],main_job_sha256=sha(4),reconstructed_only=json.dumps(argv,separators=(',',':')),source_command='main_job.sh:7-11,27,30-32,36-42,52-58; n0_ledger_r4.py:384-400,417-429,523-525',evidence=ev))
for seed in sorted({x['seed'] for x in gaps}):
    a=[z for z in gaps if z['seed']==seed]
    print(seed,len(a),Counter(z['scheduled_slot'] for z in a),sum(z['windows'] for z in a),sum(z['actions'] for z in a),min(z['start'] for z in link if z['attempt'].startswith(seed)),max(z['done'] for z in link if z['attempt'].startswith(seed)))
assert len(gaps)==len(link)==36
for fname,rows in [('GAPS_CL1292.tsv',gaps),('LINKS_CL1292.tsv',link)]:
    with (here/fname).open('x',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,rows[0].keys(),delimiter='\t',lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
