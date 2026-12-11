"""Local controls of the exact isolation/identity predicates copied into the S8 wire probe."""
import ast
import json
from pathlib import Path
from prepared_probe_checks import equal, initial_children, process_disposition

here=Path(__file__).resolve().parent
old=here.parent/'s7_f4_01'
def refused(check,*arguments):
    try:check(*arguments)
    except ValueError as err:
        print('EXPECTED_REFUSAL',str(err));return
    raise AssertionError('bad control passed: '+repr(arguments))

def main():
    expected=json.loads((here/'PREPARED_EXPECTED.json').read_bytes())
    if len(expected['cases'])!=7:raise ValueError('source rows')
    # The producer's actual code path creates these top-level outputs for each fresh case.
    tree=ast.parse((old/'payload/case_archive.py').read_text(encoding='utf8'))
    scripts=next(ast.literal_eval(n.value) for n in tree.body if isinstance(n,ast.Assign) and n.targets[0].id=='CASE_SCRIPTS')
    for row in expected['cases']:
        version=row['version']
        sha=json.loads((old/'payload/PAYLOAD_MANIFEST.json').read_bytes())[version+'/cl286_truth.py']
        equal(row['members']['amendment04/cl286_truth.py'],sha,'case identity')
    first=expected['cases'][0]
    want=first['members']['amendment04/cl286_truth.py']
    refused(equal,want,('1' if want[0]=='0' else '0')+want[1:],'case identity')
    names={n.split('/')[0] for n in first['members']}|set(scripts)|{'inputs','amendment04_deploy.tar','SYNTHETIC_NOT_RESULTS.txt','PREPARED.json','fixture_bindings.json'}
    initial_children('F4a',names)
    refused(initial_children,'F4a',names|{'truth_run_01'})
    equal('pid_absent',process_disposition(123,None,50),'PID missing')
    equal('pid_reused_after_scope_write',process_disposition(123,dict(state='S',started_epoch=60),50),'PID reused')
    refused(process_disposition,123,dict(state='S',started_epoch=49),50)
    print('S8_PREPARED_PREDICATE_CONTROLS_PASS')

if __name__=='__main__':
    main()
