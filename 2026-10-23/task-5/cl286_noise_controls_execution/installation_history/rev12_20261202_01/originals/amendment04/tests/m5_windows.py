"""Native Windows disposable-journal completeness and read-only power-query tests."""
import test_support as TS
import copy
import hashlib
import json
from pathlib import Path
import tempfile
import cl286_controller as C
from cl286_preflight import desktop_checks

checks=[]
def eq(name,got,want):
    checks.append(dict(case='Windows full M5',name=name,actual=got,expected=want,ok=got==want))
    assert got==want,name
cfg=json.loads((TS.HERE/'config.json').read_text(encoding='utf-8'))
with tempfile.TemporaryDirectory(dir=TS.TASK/'amendment04_work') as d:
    root=Path(d);journal=root/'journal.txt';journal.write_text('## 第 80 条（合成测试）\n',encoding='utf-8')
    base=dict(role='A1',seed='20261006',epsilon=None,epsilon_index=None,freeze_sha256='f'*64,
              freeze_path='/fixture/CODE_FREEZE_CL286_AMENDMENT_04.md',freeze_signed_at='2026-01-01T00:00:00+08:00',
              driver_path='/fixture/cl286_truth.py',driver_sha256='d'*64,split='synthetic',h5_path='/fixture/MEMORY_ONLY',
              cache='/fixture/cache',unlock='/fixture/unlock.json',unlock_sha256='e'*64,truth_gate=dict(split='synthetic',purpose='scoring'),
              expected_h5_sha256='a'*64,observed_h5_sha256='a'*64,inputs={'/fixture/ledger/LEDGER.jsonl':'b'*64},
              source_sha256='c'*64,authorities=cfg['access_authorities'],purpose='scoring',planned_windows=7,opens=1,
              gets=7,unique_windows=7,closes=1,status='completed',start='2026-01-01T00:01:00+08:00',end='2026-01-01T00:02:00+08:00',
              clock='synthetic server fixture UTC+08:00',products={},product_disposition='no files')
    for role,failed in [('A1',False),('B1',False),('C1',True)]:
        r=copy.deepcopy(base);r['role']=role
        if role[0]!='A':
            r.update(epsilon=.01,epsilon_index=0,products={'/fixture/partial/table.csv':'0'*64},
                     product_disposition='部分产物保留非正式，不使用' if failed else '完整待对账')
        if failed:r.update(status='stopped',gets=5,unique_windows=4,error='fixture interrupted after attempted fifth window')
        before=journal.read_bytes();ack=C.append_receipt(journal,r);added=journal.read_bytes()[len(before):].decode()
        for label in ('范围','用途','解锁用途 scoring','依据','读取路径','H5Truth','unlock','check_split 返回',
                      'H5 期望 SHA-256','实测','本角色输入路径与 SHA','读取对象','计划打开 1 次','尝试 get',
                      '成功唯一窗口','产物','产物处置','开始','结束','服务器时钟并注明时区','状态','错误',
                      '其余数据集未访问','追加时汇总尚未查看','JSON 回执原文'):
            eq(role+' contains '+label,label in added,True)
        for authority in r['authorities']:
            for field in ('name','path','sha256','signed_at'):
                eq(role+' authority '+authority['name']+' '+field,authority[field] in added,True)
        for field in ('driver_path','driver_sha256','h5_path','cache','unlock','unlock_sha256','source_sha256',
                      'freeze_path','freeze_sha256','freeze_signed_at','start','end','clock','status'):
            eq(role+' value '+field,str(r[field]) in added,True)
        raw=json.loads(added.split('JSON 回执原文：\n')[1]);eq(role+' raw receipt unchanged',raw,r)
        eq(role+' correct attempted count',f"尝试 get {r['gets']} 次" in added,True)
        eq(role+' successful unique count',f"成功唯一窗口 {r['unique_windows']}" in added,True)
        eq(role+' hash chain',ack['after_sha256'],hashlib.sha256(journal.read_bytes()).hexdigest())
        if role=='A1':eq('A no product files','约简标量接续文件保存在绑定 DATA/continuation；WORK 只含路径与摘要元数据' in added,True)
        else:
            eq(role+' amplitude and index','ε = 0.01 m，幅度序号 0' in added,True)
            eq(role+' full product identity',r['products']['/fixture/partial/table.csv'] in added,True)
        if failed:eq('failure disposition/error',[r['error'] in added,r['product_disposition'] in added],[True,True])
    before=journal.read_bytes();inspected=C.inspect_journal(journal)
    eq('exclusive read leaves log bytes unchanged',journal.read_bytes(),before)
    eq('exclusive read returns current number',inspected['last'],83)
    report=root/'report.md';report.write_text('synthetic\n')
    eq('success initial append',C.append_success(report,b'synthetic success'),True)
    eq('success duplicate append',C.append_success(report,b'synthetic success'),False)
    pf=root/'preflight_runs'/'fixture';pf.mkdir(parents=True)
    power=desktop_checks(dict(free_bytes=0,desktop=dict(free_bytes=0)),pf,journal,report)
    eq('Windows power queries read-only',[x['rc'] for x in power['j']],[0,0])
    eq('power not changed',power['power_changed'],False)
    reconnect=root/'reconnect_journal.txt';reconnect.write_text('## 第 4 条（合成测试）\n',encoding='utf-8')
    first=C.append_receipt(reconnect,base,idempotent=True);before=reconnect.read_bytes()
    eq('Windows reconnect returns original acknowledgement',C.append_receipt(reconnect,base,idempotent=True),first)
    eq('Windows reconnect never appends twice',reconnect.read_bytes(),before)
    try:C.append_receipt(reconnect,dict(base,gets=6),idempotent=True)
    except ValueError as exc:eq('Windows conflicting key rejected','different authoritative content' in str(exc),True)
    else:raise AssertionError('Windows conflicting key accepted')
    eq('Windows conflict preserves journal bytes',reconnect.read_bytes(),before)
# Byte comparisons above are recorded as SHA strings for portable JSON evidence.
for row in checks:
    for key in ('actual','expected'):
        if isinstance(row[key],bytes):row[key]=hashlib.sha256(row[key]).hexdigest()
print(json.dumps(dict(passed=True,checks=checks,exceptions=[]),ensure_ascii=True))
