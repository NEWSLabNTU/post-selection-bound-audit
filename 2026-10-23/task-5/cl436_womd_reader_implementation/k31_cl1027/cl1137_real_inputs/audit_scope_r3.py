"""Summarize the export from Codex read_thread, plus this dispatch's own SSH outputs only."""
import sys,json,hashlib,re
from pathlib import Path
here=Path(__file__).resolve().parent
log=Path("cl131_post_seed2_tools/phase_b/ssh_log")
def sha(b):return hashlib.sha256(b).hexdigest()
pattern=re.compile(r'(?i)(?<!\w)(?:rm|del|rd|rmdir|mv|Remove-Item|Move-Item|git\s+(?:push|clean|reset)|sudo|kill|killall|pkill|shutdown|reboot|systemctl|format-volume|Stop-Process|unlink|rmtree|deploy)(?!\w)')
rec=here/'records'
session=sys.argv[1]
hits=[]
for i,row in enumerate((rec/('calls_'+session+'.jsonl')).read_text('utf8').splitlines(),1):
    x=json.loads(row)
    cmd=x.get('cmd','')
    if pattern.search(cmd):hits.append((i,pattern.findall(cmd)))
    print('PC',i,x['who'],x['role'],x.get('rc'),x['id'])
print('scan PC raw matches',hits)
def remote(root,num,host):
    base=root/('%04d_10.4.42.%d'%(num,host))
    m=json.loads((base/'meta.json').read_bytes())
    out=(base/'stdout.txt').read_bytes()
    err=(base/'stderr.txt').read_bytes()
    assert sha(out)==m['stdout_sha256'] and sha(err)==m['stderr_sha256']
    count=0
    danger=[]
    with (base/'request.txt').open('rb') as f:
        for line in f:
            count+=1
            if len(line)>2048 and re.fullmatch(rb'[0-9a-f]+\r?\n',line):continue
            danger.extend(pattern.findall(line.decode('utf8')))
    print('SSH',base,'request 1..',count,'stdout 1..',len(out.splitlines()),'stderr 1..',len(err.splitlines()),'rc',m['rc'],m['start'],m['end'],m['request_sha256'],m['stdout_sha256'],'command hits',danger)
    return m
remote(here/'ssh_log',1,133)
for n in (7389,7391,7396,7397):remote(log,n,241)
print('CL1140 133 via n0_133.py run',Path('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/n0_entry/records/cl1137_descriptors_01.txt'), 'lines',len(Path('cl993_ndpnet_densetnt_seed08_ledger_criticalpath/n0_entry/records/cl1137_descriptors_01.txt').read_bytes().splitlines()))
for arg in sys.argv[2:]:remote(log,int(arg),241)
if session=='all':
    # CL1137: logger collision before SSH. Keep both input records and check segment continuity and request identities.
    old=(rec/'transfer_history.txt').read_text('utf8')
    assert 'FileExistsError' in old and '7428_10.4.42.241' in old
    # 21 initial writes retained as part of .partial02 only. Rebuilt prefix from second series + true suffix.
    failed=old.rsplit('sending ',1)[0]
    rr=(rec/'transfer_history_r2.txt').read_text('utf8')
    suffix=(rec/'transfer_history_r3.txt').read_text('utf8')
    tr=failed+rr+suffix
    actual=0
    for off,count in re.findall(r'part inputs/native_history_stream_v1.tar (\d+) (\d+)',rr):
        assert int(off)==actual+1056964608
        actual+=int(count)
    assert actual==1610612736
    cursor=actual
    for start,size in re.findall(r'part inputs/native_history_stream_v1.tar (\d+) (\d+)',suffix):
        assert cursor==int(start)
        cursor+=int(size)
    print("observed transfer bytes",cursor,"expected 2661324800")
    assert cursor==2661324800
    assert 'arrived inputs/native_history_stream_v1.tar 2661324800 83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794' in tr
    nums=re.findall(r'\[ssh_log\] #([0-9]+) host=10.4.42.241 rc=0',tr)
    req=re.findall(r'(?:history|cont|tail)_[0-9]+\.sh ([0-9a-f]{64})',tr)
    print('transfer blocks',len(nums),'expected 74 including 21 retained only in the incomplete transfer')
    assert len(nums)==len(req)==74
    for n,h in zip(nums,req):
        assert remote(log,int(n),241)['request_sha256']==h
print('Scope: commandExecution and fileChange from this task and two children through the export point. No thought or UI export. Binary transport lines counted, not evaluated. Review Python operations and write targets separately. Audit output, self-check and final gate commands follow this snapshot.')
