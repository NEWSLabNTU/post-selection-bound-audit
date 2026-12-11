"""Compare revision 11 draft bytes to governing inputs without executing any drafted command."""
import copy
import difflib
import hashlib
import json
import re
from pathlib import Path

D=Path(__file__).resolve().parent
B=D.parent
T=B.parent
OLD=B/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_09_R1_DRAFT.md'
NEW=B/'RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md'
C=B/'amendment04_revision11_candidate'
C9=B/'amendment04_revision09_candidate_r1'
D9=B/'amendment04_revision09_cl540_prelaunch'
S=D/'SOURCE_REVIEW_CANDIDATE_REV11.json'
S9=D9/'SOURCE_REVIEW_CANDIDATE_REV09_R1.json'
B3=T/'cl817_cl286_release_b3_p6/SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md'
G821=T/'cl821_cl286_gate_cl819_review/GATE_CL821_CL819_REVIEW.md'
TAB=B/'amendment04_revision10_cl822_tables'
DIS=T/'cl842_cl286_release_procedure_rev11/DISPATCH_CL286_RELEASE_PROCEDURE_REV11.md'
SUP=DIS.parent/'s1/SUPPLEMENT_CL842_S1_AUTHORITY_FILES_r2.md'
ROWS=re.compile(r'^\| `([^\n`]+)` \| `([a-f0-9]{64})` \|$',re.M)
REPORT={}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def text(p):return p.read_bytes().decode('utf-8')
def load(p):return json.loads(p.read_bytes())
def insist(ok,why):
    if not ok:raise AssertionError(why)

def inputs():
    for p,want in [(DIS,'562c60b57b4411cfa07153a82666db620f6928954c28fba181742f61ab06367f'),(SUP,'b0c10d26171c99bf4cf66979773fb0bf12a396813c418033e64ff2e1c7af935e')]:
        rc=text(p.with_name('CLAIMS_'+p.stem+'.txt'))
        insist(sha(p)==want and want in rc and rc.strip().endswith('RESULT: PASS'),p.name)
    for p,want in [(OLD,'880332177c1c29cf82dad426b1245116b253f1e4107dc7a2489c757863edaec0'),(S9,'8d704638b13f2a8b2e6fad85ba0535a06c55c06481ef794f8b126663f9ebd8cc'),(B3,'00f81fdd52926f4ae7f6d82eb8369e6c1318c15966947553f2d3c5669613b15f'),(G821,'28711e9355b7d9a1b9b6062ef0d6cff0e8713b6ee909517982834fba604884bc'),(TAB/'check_tables.py','45db1b66d3d4c55b3e5532e4e65c772fb7378e1ef4bae8a73708140ee471bb64'),(TAB/'stdout.txt','4beaaa7b0fb0c967b0228c87cda0d62b94b02d578e4bd23161fa55a04d6d7a57')]:
        insist(sha(p)==want,p.name)

def mapping():
    return [(str(S9),str(S)),(D9.name,D.name),(S9.name,S.name),(C9.name,C.name),
            ('amendment04_release_reviewed_rev09','amendment04_release_reviewed_rev11'),
            ('amendment04_release_verify_rev09','amendment04_release_verify_rev11'),
            ('RELEASE_APPROVAL_REV09_R1.json','RELEASE_APPROVAL_REV11.json'),
            (sha(S9),sha(S)),(load(S9)['deployed_sources']['amendment04/cl286_truth.py'],sha(C/'amendment04/cl286_truth.py'))]

def apply_map(line,pairs):
    for old,new in pairs:line=line.replace(old,new)
    return line

def p1(body):
    snap=load(S)
    for old,new in mapping():
        if old not in text(OLD):continue
        for line in body.splitlines():
            if old in line and ('历史' not in line and '来由' not in line):
                raise AssertionError('obsolete active identity: '+old)
    for label,rel,field in [('Builder','release_revision01.py','builder_script_sha256'),('Independent verifier','verify_release_revision01.py','verifier_script_sha256')]:
        path=C/'amendment04/tests'/rel
        insist(label+': '+str(path)+'; SHA-256 '+sha(path) in body and snap[field]==sha(path),label)
    insist('Source snapshot: '+str(S)+'; SHA-256 '+sha(S) in body,'snapshot identity')
    insist('Candidate task root: '+str(C) in body and snap['candidate_task_root']==str(C),'candidate root')
    for f in ('p8_startup_versions_driver.py','p8_startup_versions_query.py'):
        insist(str(D/f) in body and sha(D/f)==sha(D9/f) and sha(D/f) in body,'P8 identity '+f)
    for dest in (C/'amendment04_release_reviewed_rev11',C/'amendment04_release_verify_rev11'):
        insist(str(dest) in body and not dest.exists(),'output or extract root '+str(dest))
    expected=[l for l in text(OLD).splitlines() if l.startswith(('& ', '/mnt/','$ReviewedRelease =','$VerifiedTree =','require(release ==','require(tree =='))]
    for line in expected:
        insist(apply_map(line,mapping()) in body,'changed command/supply path: '+line[:70])

def p2(body):
    old=ROWS.findall(text(OLD));cur=ROWS.findall(body)
    historical=dict(old);new=dict(cur)
    manifest={}
    for line in text(C/'CANDIDATE_SHA256SUMS_RELEASE.txt').splitlines():
        dg,rel=line.split(None,1)
        manifest[rel.strip().replace('\\','/')]=dg
    eligible={k:v for k,v in manifest.items() if k.startswith(('amendment04/','amendment04_authority/')) and '/tests/' not in k and '/__pycache__/' not in k and not k.endswith(('/manifest.json','.pyc'))}
    insist(len(cur)==len(new)==len(old)==16,'unique 16 rows')
    insist([k for k,v in cur]==[k for k,v in old],'same order of named rows')
    insist(historical==load(S9)['deployed_sources'] and new==load(S)['deployed_sources']==eligible,'table/inventory/snapshot')
    insist([k for k in new if new[k]!=historical[k]]==['amendment04/cl286_truth.py'],'single content change')
    for k,v in new.items():insist(sha(C/k)==v and sha(C9/k)==historical[k],k)
    return new

def b3_block():
    source=text(B3)
    return source[source.index('## 1 '):source.index('## 4 ')].rstrip('\n')

def p4(body):
    insist(body.count(b3_block())==1,'B3 §§1–3 verbatim, once')
    insist('从真值启动至第 15 次应答，其他任务不得向同一正式日志追加' not in body,'obsolete B3')
    insist(B3.name in body and '以下原文中的编号引用与章节号均指该补充' in body,'B3 citation namespace')
    lo=body.index('未来另行获准后，下列条文')
    hi=body.index('以下沿用发行、校验和安装纪律',lo)
    bullets=[line for line in body[lo:hi].splitlines() if line.strip().startswith('- ')]
    expected=[
        ['构建','独立核对','python -B','不加 `-O`','PYTHONOPTIMIZE','未设置','实际命令行','实测读数','构建记录','第 5a 节'],
        ['中途失败','保留半截输出目录及原始输出','先写明处置','新的输出目录','不覆盖或复用','不读取任何标签',G821.name,'S3'],
        ['每次真值启动和接续前','只读','本机 D 盘','剩余字节','达到','desktop.free_bytes',f"{load(C/'amendment04/config.json')['desktop']['free_bytes']:,}",'正式预检按同一下限','cl286_preflight.py'],
        ['每次真值启动后','在 241 只读','本次真值进程','实际的 I/O 调度类别与级别','观测时间',G821.name,'S1'],
        ['真值启动前','在 241 只读','同一表格检查',TAB.name+'/check_tables.py',sha(TAB/'check_tables.py'),'三颗种子','各项观察与判据','stdout.txt',sha(TAB/'stdout.txt'),'逐项相同','差异停报','M3']]
    insist(len(bullets)==5,'five supplemental operations')
    for line,terms in zip(bullets,expected):
        for term in terms:insist(term in line,'missing prerequisite '+str(term))
    return bullets

def invariant_line(number,line,pairs):
    line=apply_map(line,pairs)
    if number==1:return line.replace('CL540','CL842').replace('修订 09 r1','修订 11')
    if number==3:return line.replace('修订 08 发行程序及其路径勘误稿','修订 09 r1 发行程序草稿')
    if number==18:return line.replace('修订 09 r1','修订 11')
    if number in (20,72):return line.replace('CL535 / CL540 修订 09 r1','CL838 / CL842 修订 11')
    if number==22:return line.replace('候选相对修订 08','历史与来由：修订 09 r1 候选相对修订 08').replace('正式 config.json','修订 11 相对修订 09 r1 的发行源码成员仅 cl286_truth.py 的摘要不同。正式 config.json')
    return line

def p3(body,rows,delta):
    # Apply the submitted patch as data and map old coordinates to their required revised text.
    # This simultaneously checks classification, hunk coverage, raw new/deleted ranges and untouched spans.
    baseline=text(OLD).splitlines(keepends=True)
    current=body.splitlines(keepends=True)
    insist(body.endswith('\n') and '\r' not in body,'line encoding or endings changed')
    it=iter(delta.splitlines(keepends=True))
    insist(next(it)=='--- '+OLD.name+'\n' and next(it)=='+++ '+NEW.name+'\n','diff file headers')
    oi=ni=0
    pairs=mapping()
    all_old=[];all_new=[]
    for number,row in enumerate(rows,1):
        a,b,c,e=[row[k] for k in ('old_start0','old_end0','new_start0','new_end0')]
        insist(row['number']==number and 0<=oi<=a<=b<=len(baseline) and 0<=ni<=c<=e<=len(current),'hunk coordinates')
        def fmt(start,stop):
            size=stop-start
            return str(start+1) if size==1 else str(start+(size>0))+','+str(size)
        hdr='@@ -'+fmt(a,b)+' +'+fmt(c,e)+' @@'
        insist(row['header']==hdr and next(it)==hdr+'\n','hunk header')
        insist(baseline[oi:a]==current[ni:c],'unlisted changes outside hunk')
        old_lines=baseline[a:b];new_lines=current[c:e]
        insist(all(next(it)=='-'+l for l in old_lines) and all(next(it)=='+'+l for l in new_lines),'diff bytes')
        if (a,b)==(28,29):
            insist(row['property']==4 and len(new_lines)>1 and b3_block() in ''.join(new_lines),'B3 hunk')
            exact=''.join(new_lines).split(b3_block())
            insist(len(exact)==2 and exact[1].strip()=='' and len(exact[0].strip().splitlines())==1 and B3.name in exact[0],'B3 adjacent text')
        elif (a,b)==(31,31):
            insist(row['property']==4 and [l for l in ''.join(new_lines).splitlines() if l.startswith('- ')]==p4(body),'additional requirements hunk')
            other=[l for l in ''.join(new_lines).splitlines() if l and not l.startswith('- ')]
            insist(other==['未来另行获准后，下列条文适用于对应步骤：'],'unrelated inserted text')
        else:
            insist(row['property']==1,'unassignable hunk property')
            expected=[invariant_line(i,ln,pairs) for i,ln in enumerate(old_lines,a+1)]
            insist(new_lines==expected and old_lines!=new_lines,'non-identity change in inherited text at '+str(a+1))
        all_old.extend(range(a,b));all_new.extend(range(c,e))
        oi=b;ni=e
    insist(next(it,None) is None,'extra change omitted from classification')
    insist(baseline[oi:]==current[ni:],'unreported remainder')
    # Edits omitted from both draft and classification cannot disappear silently.
    for n,orig in enumerate(baseline,1):
        if invariant_line(n,orig,pairs)!=orig:insist(n-1 in all_old,'required identity substitution omitted '+str(n))
    return len(rows)

def p5(body):
    for needle in ['本次只写草稿和源码候选清单','不批准、不执行发行构建、冻结、v3、安装、部署、正式预检或真值阶段','未来另行获准之后使用','未给定就不得执行','APPROVAL_SHA_FROM_DISPATCH','后续派发给出','truth 必须另行派发']:
        insist(needle in body,'lost prospective gate: '+needle)
    for name in ['RELEASE_APPROVAL_REV11.json','amendment04_release_reviewed_rev11','amendment04_release_verify_rev11','amendment04_deploy.tar','CODE_FREEZE_CL286_AMENDMENT_04.md','BINDINGS_CL286_TRUTH_v3.json']:
        insist(not (C/name).exists(),'candidate-level action artifact already exists '+name)

def main():
    inputs()
    body=text(NEW)
    rows=load(D/'DRAFT_R11_HUNKS.json')
    delta=text(D/'DRAFT_R11_FULL.diff')
    for key,fn in [('P1',lambda:p1(body)),('P2',lambda:p2(body)),('P3',lambda:p3(body,rows,delta)),('P4',lambda:p4(body)),('P5',lambda:p5(body))]:
        value=fn()
        print(json.dumps(dict(case=key,observed=value,expected='all independent assertions hold',passed=True),ensure_ascii=True),flush=True)
    def negative(case,fn):
        try:fn()
        except (AssertionError,KeyError,StopIteration) as exc:
            print(json.dumps(dict(case=case,observed='rejected',reason=str(exc),expected='rejected',passed=True),ensure_ascii=True),flush=True)
        else:raise AssertionError('false acceptance '+case)
    negative('P1 old candidate in active line',lambda:p1(body.replace('Candidate task root: '+str(C),'Candidate task root: '+str(C9),1)))
    k='amendment04/cl286_controller.py';dg=sha(C/k);alter=('f' if dg[0]!='f' else '0')+dg[1:]
    negative('P2 one altered hash digit',lambda:p2(body.replace('| `'+k+'` | `'+dg,'| `'+k+'` | `'+alter,1)))
    wrong=copy.deepcopy(rows);wrong[0]['property']=3
    negative('P3 unassignable classification',lambda:p3(body,wrong,delta))
    negative('P3 recovery behavior altered',lambda:p3(body.replace('journal.update(phase=\'restoring\'','journal.update(phase=\'restored\'',1),rows,delta))
    negative('P4 terminate condition omitted',lambda:p4(body.replace('控制端返回 0；','控制端已返回；',1)))
    negative('P5 authorization gate removed',lambda:p5(body.replace('未给定就不得执行','未给定也能执行',1)))
    shared=sorted(set(dict(ROWS.findall(text(OLD))).values()) & set(dict(ROWS.findall(body)).values()))
    oldonly=sorted({old for old,_ in mapping() if old in body})
    mentions=[dict(line=i,text=line) for i,line in enumerate(body.splitlines(),1) if re.search(r'修订 09|_REV09',line)]
    print(json.dumps(dict(case='historical references',obsolete_active_paths_or_hashes=oldonly,predecessor_names_or_citations=mentions,shared_unchanged_member_digests=shared,shared_build_and_verifier_digests=[sha(C/'amendment04/tests'/f) for f in ('release_revision01.py','verify_release_revision01.py')],shared_p8_digests=[sha(D/f) for f in ('p8_startup_versions_driver.py','p8_startup_versions_query.py')],note='The CL817 governing document has REV09 in its unchanged source filename. The P8 program identities intentionally carry over.'),ensure_ascii=True))
    print(json.dumps(dict(result='PASS',properties=5,negative_cases=6,draft_sha256=sha(NEW),snapshot_sha256=sha(S),diff_sha256=sha(D/'DRAFT_R11_FULL.diff'),hunks_sha256=sha(D/'DRAFT_R11_HUNKS.json'))))
if __name__=='__main__':main()
