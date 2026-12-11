"""Prepare CL512's new assembler/template without changing any prior file."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, sys, traceback

C = Path(__file__).resolve().parent
R = C / 'records'
TEMPLATE_EDITS = [
    (
        '\u672c\u6587\u4ef6\u66ff\u4ee3\u5148\u524d\u4e24\u4efd\u505c\u6b62\u62a5\u544a\u4f5c\u4e3a\u5f53\u524d\u9a8c\u6536\u7ed3\u8bba\uff0c\u65e7\u62a5\u544a\u539f\u6837\u4fdd\u7559\uff1aREPORT_CL286_AMENDMENT_04_REVISION_07.md\uff08600b3bc9\u2026\uff09\u548c REPORT_CL286_AMENDMENT_04_REVISION_07_CL510_STOP.md\uff084bf89301\u2026\uff09\u3002',
        '\u672c\u6587\u4ef6\u66ff\u4ee3\u5148\u524d\u4e09\u4efd\u505c\u6b62\u62a5\u544a\u4f5c\u4e3a\u5f53\u524d\u9a8c\u6536\u7ed3\u8bba\uff0c\u65e7\u62a5\u544a\u539f\u6837\u4fdd\u7559\uff1aREPORT_CL286_AMENDMENT_04_REVISION_07.md\uff08600b3bc9\u2026\uff09\u3001REPORT_CL286_AMENDMENT_04_REVISION_07_CL510_STOP.md\uff084bf89301\u2026\uff09\u548c REPORT_CL286_AMENDMENT_04_REVISION_07_CL511_FINALIZATION_STOP.md\uff087e76edec\u2026\uff09\u3002'
    ),
    (
        '\n{{ENGINEERING_IDENTITIES}}\n',
        '\n- \u7b2c\u4e00\u6b21\u62a5\u544a\u7ec4\u88c5\u5728 finalize_report.py:107 \u7684\u5168\u6587\u5360\u4f4d\u7b26\u65ad\u8a00\u5931\u8d25\uff0c\u9996\u6b21\u8f93\u51fa final_delivery.* \u539f\u6837\u4fdd\u7559\u3002CL512 \u5ba1\u67e5\u65b9\u4f9d\u636e\u6a21\u677f\u3001\u5757\u540d\u53ca\u626b\u63cf\u8bb0\u5f55\u63a8\u65ad\uff1aTOOL_SCAN \u539f\u6837\u5d4c\u5165\u4e86\u5305\u542b\u5360\u4f4d\u7b26\u7684\u5de5\u5177\u8c03\u7528\uff0c\u5168\u6587\u68c0\u67e5\u8bef\u628a\u9644\u5f55\u5b57\u9762\u6587\u672c\u5f53\u4f5c\u672a\u586b\u6a21\u677f\u3002CL512 \u6279\u51c6\u53ea\u4fee\u7ec4\u88c5\uff1a\u66ff\u6362\u524d\u68c0\u67e5\u6a21\u677f\u540d\u79f0\u96c6\u5408\u548c\u5404\u4e00\u6b21\u51fa\u73b0\uff0c\u5355\u6b21\u56de\u8c03\u66ff\u6362\uff0c\u518d\u786e\u8ba4\u5404\u5757\u539f\u6587\u5b58\u5728\uff1b\u5168\u90e8\u5185\u5bb9\u5148\u7b97\u540e\u5199\u3002\u65e7\u811a\u672c\u3001\u65e7\u6a21\u677f\u3001\u4e09\u4efd\u5df2\u5199\u8bb0\u5f55\u548c\u505c\u6b62\u62a5\u544a\u5747\u4fdd\u7559\uff0c\u672a\u8fde\u63a5\u670d\u52a1\u5668\u6216\u91cd\u8dd1\u6f14\u7ec3\u3002\n\n{{ENGINEERING_IDENTITIES}}\n'
    ),
    (
        '\u7834\u574f\u6027\u547d\u4ee4\u626b\u63cf\u8303\u56f4\u548c\u6240\u6709\u8bcd\u9762\u547d\u4e2d\u7684\u539f\u59cb\u5de5\u5177\u8c03\u7528\uff1a',
        'CL512 \u65b0\u626b\u63cf\u4e3a records/FINAL_TOOL_CALL_SCAN_CL512.json \u548c records/FINAL_TOOL_CALLS_RAW_CL512.jsonl\uff1a\u8d77\u70b9\u6cbf\u7528 CL510 \u7684\u540c\u4e00\u5224\u5b9a\u4f9d\u636e\uff0c\u7ec8\u70b9\u4e3a\u672c\u6b21\u7ec4\u88c5\u8fd0\u884c\u8bfb\u53d6\u5230\u7684\u4f1a\u8bdd\u5b8c\u6574\u884c\u8fb9\u754c\uff1b\u5177\u4f53\u65f6\u95f4\u3001\u5b57\u8282\u8303\u56f4\u53ca\u6458\u8981\u89c1\u4e0b\u6587\u3002\u539f CL511 \u4e24\u4efd\u626b\u63cf\u539f\u6837\u4fdd\u7559\u3002\u4ee5\u4e0b\u9644\u65b0\u626b\u63cf\u8303\u56f4\u548c\u6240\u6709\u8bcd\u9762\u547d\u4e2d\u7684\u539f\u59cb\u5de5\u5177\u8c03\u7528\uff1a'
    ),
    (
        '\n{{CHECK_RECORDS}}\n',
        '\n\u8bc1\u636e\u8868\u65b0\u589e\u65e7\u626b\u63cf FINAL_TOOL_CALL_SCAN_CL511.json\u3001FINAL_TOOL_CALLS_RAW_CL511.jsonl\u3001final_delivery.before.json\u3001final_delivery.after.json\u3001final_delivery.stdout.txt\u3001final_delivery.stderr.txt\u3001v1 \u811a\u672c\u548c v1 \u6a21\u677f\u7684 SHA\uff0c\u4ee5\u53ca v1/v2 \u6a21\u677f\u5dee\u5f02\u6587\u4ef6\u7684 SHA\u3002\n\n{{CHECK_RECORDS}}\n'
    )
]

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def apply_template_edits(original):
    result = original
    for old, new in TEMPLATE_EDITS:
        if result.count(old) != 1:
            raise RuntimeError('Template edit anchor is not unique: ' + repr(old))
        result = result.replace(old, new, 1)
    return result

def replace_once(source, old, new):
    if source.count(old) != 1:
        raise RuntimeError('Source anchor is not unique: ' + repr(old[:120]))
    return source.replace(old, new, 1)

TAIL = r'''
template_v1_bytes=(C/'FINAL_REPORT_TEMPLATE.md').read_bytes()
template_v2_bytes=(C/'FINAL_REPORT_TEMPLATE_v2.md').read_bytes()
template_v1=template_v1_bytes.decode('utf-8')
template=template_v2_bytes.decode('utf-8')
expected_template=apply_template_edits(template_v1)
assert template_v2_bytes==expected_template.encode('utf-8'), 'CL512: template differs outside four approved edits'
template_diff=''.join(difflib.unified_diff(template_v1.splitlines(keepends=True),template.splitlines(keepends=True),fromfile='FINAL_REPORT_TEMPLATE.md',tofile='FINAL_REPORT_TEMPLATE_v2.md'))
template_diff_bytes=template_diff.encode('utf-8')
diff_path=R/'FINAL_REPORT_TEMPLATE_v1_v2.diff'
extra_paths=[
    R/'FINAL_TOOL_CALL_SCAN_CL511.json',R/'FINAL_TOOL_CALLS_RAW_CL511.jsonl',
    R/'final_delivery.before.json',R/'final_delivery.after.json',
    R/'final_delivery.stdout.txt',R/'final_delivery.stderr.txt',
    C/'finalize_report.py',C/'FINAL_REPORT_TEMPLATE.md',
    C/'finalize_report_v2.py',C/'FINAL_REPORT_TEMPLATE_v2.md',
    C/'prepare_report_v2.py',C/'run_final_delivery_v2.py',
    R/'CL512_PREPARATION.before.json',R/'CL512_PREPARATION.after.json',
    R/'final_delivery_v2.before.json',
    T/'REPORT_CL286_AMENDMENT_04_REVISION_07.md',
    T/'REPORT_CL286_AMENDMENT_04_REVISION_07_CL510_STOP.md',
    T/'REPORT_CL286_AMENDMENT_04_REVISION_07_CL511_FINALIZATION_STOP.md'
]
extra_rows=[(str(path),sha(path)) for path in extra_paths]
extra_rows.append((str(diff_path),hashlib.sha256(template_diff_bytes).hexdigest()))
blocks['CHECK_RECORDS']+='\n\nCL512 preserved evidence and template change:\n\n'+table(['Evidence','SHA-256'],extra_rows)
placeholder_pattern=re.compile(r'\{\{([A-Z_]+)\}\}')
counts=Counter(placeholder_pattern.findall(template))
assert set(counts)==set(blocks), dict(template_names=sorted(counts),block_names=sorted(blocks))
assert all(count==1 for count in counts.values()), dict(counts)
report_text=placeholder_pattern.sub(lambda match: blocks[match.group(1)],template)
block_presence={key: value in report_text for key,value in blocks.items()}
assert all(block_presence.values()), block_presence
# Do not scan interpolated evidence for placeholder spellings.
# They must remain literal in raw tool-call evidence.
prior_manifest=json.loads((R/'FINALIZATION_STOP_MANIFEST.json').read_bytes())
preserved={}
for name,expected in prior_manifest['evidence'].items():
    actual=sha(name)
    assert actual==expected, dict(path=name,expected=expected,actual=actual)
    preserved[name]=actual
assert sha(prior_manifest['report'])==prior_manifest['sha256']
preserved[prior_manifest['report']]=prior_manifest['sha256']
ruling=T.parent/'cl512_cl286_report_assembly_ruling/RULING_CL286_REPORT_ASSEMBLY.md'
assert sha(ruling)=='7c4bd0e20e54f9f9edfa46ebbf4a52e2e2938a1ea9836cb1a5a23c9931157c94'
proof=dict(template_names=sorted(counts),block_names=sorted(blocks),template_occurrences=dict(counts),block_text_preserved=block_presence,approved_template_edits=len(TEMPLATE_EDITS),template_v1_sha256=hashlib.sha256(template_v1_bytes).hexdigest(),template_v2_sha256=hashlib.sha256(template_v2_bytes).hexdigest(),template_diff_sha256=hashlib.sha256(template_diff_bytes).hexdigest(),attach_operations_equal=True,preserved_files=preserved,ruling_sha256=sha(ruling),old_run_unchanged=True,server_connections=0)
report=T/'REPORT_CL286_AMENDMENT_04_REVISION_07_FINAL_20261122.md'
manifest_path=R/'FINAL_DELIVERY_MANIFEST.json'
def json_bytes(value):
    return json.dumps(value,ensure_ascii=True,indent=2).encode('utf-8')
artifacts={
    R/'FINAL_TOOL_CALL_SCAN_CL512.json':json_bytes(scan),
    R/'FINAL_TOOL_CALLS_RAW_CL512.jsonl':''.join(json.dumps(call,ensure_ascii=True)+'\n' for call in calls).encode('utf-8'),
    diff_path:template_diff_bytes,
    R/'FINAL_ASSEMBLY_CL512_CHECKS.json':json_bytes(proof),
    report:report_text.encode('utf-8')
}
record_digests={p.name:sha(p) for p in sorted(R.iterdir()) if p.is_file() and p.name not in ('final_delivery_v2.stdout.txt','final_delivery_v2.stderr.txt')}
record_digests.update({p.name:hashlib.sha256(data).hexdigest() for p,data in artifacts.items() if p.parent==R})
manifest=dict(report=str(report),sha256=hashlib.sha256(artifacts[report]).hexdigest(),records=record_digests,assembler=str(Path(__file__)),assembler_sha256=sha(__file__),template=str(C/'FINAL_REPORT_TEMPLATE_v2.md'),template_sha256=proof['template_v2_sha256'],ruling=str(ruling),ruling_sha256=sha(ruling),completed_final_runs=1,required_final_runs=1,no_freeze_or_deployment=True,server_connections=0,run_record_before=str(R/'final_delivery_v2.before.json'),run_record_after=str(R/'final_delivery_v2.after.json'),run_record_after_note='The unchanged enclosing record_run.py writes its after record once this assembler exits. The local launcher prints both final record hashes after the runner returns.')
artifacts[manifest_path]=json_bytes(manifest)
# Every block, scan, report, diff, proof and manifest is prepared before any output.
for path in artifacts:
    assert not path.exists(), 'Output already exists: '+str(path)
print(json.dumps(dict(stage='all_prewrite_checks_passed',placeholder_names=len(counts),block_texts_preserved=len(block_presence),template_edits=len(TEMPLATE_EDITS),preserved_file_count=len(preserved),attach_operations_equal=True,output_files=len(artifacts))),flush=True)
for path,data in artifacts.items():
    with path.open('xb') as stream:
        stream.write(data)
print(json.dumps(dict(report=str(report),sha256=sha(report),manifest=str(manifest_path),manifest_sha256=sha(manifest_path),completed_final_runs=1,required_final_runs=1,scanned_tool_calls=len(calls),scan_matches=len(matches),all_required_checks_passed=True)))
'''

LAUNCHER = r'''"""Run CL512 local report assembly and return final receipt hashes."""
from pathlib import Path
import hashlib,json,subprocess,sys
C=Path(__file__).resolve().parent
R=C/'records'
rc=subprocess.run([sys.executable,'-B',str(C/'record_run.py'),'final_delivery_v2',str(C/'finalize_report_v2.py')],cwd=str(C)).returncode
if rc:
    raise SystemExit(rc)
paths=[R/'final_delivery_v2.before.json',R/'final_delivery_v2.after.json',R/'FINAL_DELIVERY_MANIFEST.json']
print(json.dumps(dict(delivery_records=[dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in paths])))
'''

def prepare():
    before_path=R/'CL512_PREPARATION.before.json'
    after_path=R/'CL512_PREPARATION.after.json'
    old_manifest=json.loads((R/'FINALIZATION_STOP_MANIFEST.json').read_bytes())
    protected_paths=[Path(name) for name in old_manifest['evidence']]
    protected_paths.append(Path(old_manifest['report']))
    before=dict(script=str(Path(__file__)),script_sha256=sha(__file__),at=datetime.now(timezone.utc).isoformat(),protected={str(p):sha(p) for p in protected_paths})
    with before_path.open('x',encoding='utf-8') as stream:
        json.dump(before,stream,indent=2)
    rc=1
    error=None
    outputs={}
    try:
        old=(C/'finalize_report.py').read_text(encoding='utf-8')
        source=replace_once(old,'"""Assemble completed validation and CL510-authorized tool scan; no workload action."""','"""CL512 local-only assembler; checks all content in memory before new output."""')
        source=replace_once(source,'import re\n','import re,difflib\nfrom collections import Counter\nfrom prepare_report_v2 import TEMPLATE_EDITS,apply_template_edits\n')
        source=replace_once(source,"save(R/'FINAL_ATTACH_OPERATIONS.json',dict(session=final_session['path'],operations=operations,job=job,exit=exit_record))","computed_attach=dict(session=final_session['path'],operations=operations,job=job,exit=exit_record)\nsaved_attach=json.loads((R/'FINAL_ATTACH_OPERATIONS.json').read_bytes())\nassert computed_attach==saved_attach, 'CL512: saved attach operations differ'")
        source=replace_once(source,"'cl511_cl286_local_inventory_ruling/RULING_CL286_LOCAL_PROCESS_INVENTORY.md'):","'cl511_cl286_local_inventory_ruling/RULING_CL286_LOCAL_PROCESS_INVENTORY.md','cl512_cl286_report_assembly_ruling/RULING_CL286_REPORT_ASSEMBLY.md'):")
        source=replace_once(source,". Its enclosing runner records final_delivery.before.json / final_delivery.after.json after report creation; no candidate execution follows.",". Its enclosing runner records final_delivery_v2.before.json before execution and final_delivery_v2.after.json after report creation; no candidate execution follows.")
        source=replace_once(source,"matches=[]\nfor call in calls:","patterns['CL512 report-script creation or invocation']=r'prepare_report_v2\\.py|run_final_delivery_v2\\.py|finalize_report_v2\\.py'\nmatches=[]\nfor call in calls:")
        source=replace_once(source,"This final delivery invocation is included. Only new report/records are written after the captured prefix, with no later tools planned.","CL512 scan ends at the captured complete-line prefix during this assembly invocation. Exact end time and byte length are reported. The local launcher only finishes the runner and prints delivery record hashes afterward; no server connection or later tools are planned.")
        source=replace_once(source,"save(R/'FINAL_TOOL_CALL_SCAN_CL511.json',scan)\nwith (R/'FINAL_TOOL_CALLS_RAW_CL511.jsonl').open('x',encoding='utf-8') as stream:\n    for call in calls:stream.write(json.dumps(call,ensure_ascii=True)+'\\n')\n","")
        anchor="template=(C/'FINAL_REPORT_TEMPLATE.md').read_text(encoding='utf-8')\n"
        if source.count(anchor)!=1:
            raise RuntimeError('Assembler tail anchor is not unique')
        source=source.split(anchor,1)[0]+TAIL.lstrip('\n')
        original=(C/'FINAL_REPORT_TEMPLATE.md').read_bytes().decode('utf-8')
        template=apply_template_edits(original)
        outputs={
            C/'finalize_report_v2.py':source.encode('ascii'),
            C/'FINAL_REPORT_TEMPLATE_v2.md':template.encode('utf-8'),
            C/'run_final_delivery_v2.py':LAUNCHER.encode('ascii')
        }
        compile(source,str(C/'finalize_report_v2.py'),'exec')
        compile(LAUNCHER,str(C/'run_final_delivery_v2.py'),'exec')
        for path in outputs:
            if path.exists():
                raise RuntimeError('Output already exists: '+str(path))
        for path,data in outputs.items():
            with path.open('xb') as stream:
                stream.write(data)
        rc=0
    except BaseException as exc:
        error=repr(exc)
        raise
    finally:
        protected_after={str(p):sha(p) for p in protected_paths}
        after=dict(at=datetime.now(timezone.utc).isoformat(),rc=rc,error=error,script_sha256=sha(__file__),script_unchanged=sha(__file__)==before['script_sha256'],protected_unchanged=protected_after==before['protected'],protected=protected_after,outputs={str(p):sha(p) for p in outputs if p.exists()})
        with after_path.open('x',encoding='utf-8') as stream:
            json.dump(after,stream,indent=2)
        print(json.dumps(after))
        if not after['script_unchanged'] or not after['protected_unchanged']:
            raise RuntimeError('Preparation changed a protected file')
    print(json.dumps(dict(prepared=[str(p) for p in outputs],script_sha256=sha(__file__),template_edits=len(TEMPLATE_EDITS))))

if __name__=='__main__':
    with (R/'CL512_PREPARATION.stdout.txt').open('x',encoding='utf-8') as output,(R/'CL512_PREPARATION.stderr.txt').open('x',encoding='utf-8') as errors:
        old_out,old_err=sys.stdout,sys.stderr
        sys.stdout,sys.stderr=output,errors
        try:
            prepare()
        except BaseException:
            traceback.print_exc()
            raise SystemExit(1)
        finally:
            sys.stdout,sys.stderr=old_out,old_err
    print(json.dumps(dict(prepared=True,records=str(R),script_sha256=sha(__file__))))

