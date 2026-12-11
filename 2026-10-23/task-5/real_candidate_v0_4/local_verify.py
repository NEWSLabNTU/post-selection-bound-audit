"""One local suite recorder; Popen audit denies any SSH/network process."""
import ast
import hashlib
import json
import locale
from pathlib import Path
import subprocess
import sys
import time
import unittest

ROOT=Path(__file__).resolve().parent


def main():
    output=ROOT/sys.argv[1]
    if output.exists():raise FileExistsError('retain earlier local evidence')
    output.mkdir()
    before={p.relative_to(ROOT).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in ROOT.rglob('*')
            if p.is_file() and output not in p.parents and 'local_evidence' not in str(p)}
    external=[]
    def audit(event,args):
        if event=='subprocess.Popen':
            executable,argv=args[0],args[1]
            # On Windows audit executable is None and argv is the quoted command string.
            if executable:program=str(executable)
            elif isinstance(argv,str):
                program=argv.split('"',2)[1] if argv.startswith('"') else argv.split(' ',1)[0]
            else:program=str(argv[0])
            name=Path(program).name.lower()
            external.append({'event':event,'executable':executable,'argv':argv,'classified_program':program})
            if name not in ('python.exe','python39.exe','python','ssh-keygen','ssh-keygen.exe'):
                raise PermissionError('local-only audit denied external executable '+program)
        if event=='socket.connect':raise PermissionError('network forbidden during local verification')
    sys.addaudithook(audit)
    started=time.time_ns()
    for p in ROOT.rglob('*.py'):
        if output not in p.parents:compile(p.read_bytes(),str(p),'exec')
    with (output/'stdout.txt').open('w',encoding='utf-8') as out,(output/'stderr.txt').open('w',encoding='utf-8') as err:
        oldout,olderr=sys.stdout,sys.stderr;sys.stdout,sys.stderr=out,err
        try:
            suite=unittest.defaultTestLoader.discover(str(ROOT),pattern='tests_*.py')
            result=unittest.TextTestRunner(stream=err,verbosity=2).run(suite)
        finally:sys.stdout,sys.stderr=oldout,olderr
    after={n:hashlib.sha256((ROOT/n).read_bytes()).hexdigest() for n in before}
    record={'started_ns':started,'finished_ns':time.time_ns(),'python':sys.version,'executable':sys.executable,
        'preferred_encoding':locale.getpreferredencoding(False),'tests':result.testsRun,'failures':len(result.failures),
        'errors':len(result.errors),'skipped':result.skipped,'external_calls':external,
        'before_sha256':before,'after_sha256':after,'unchanged':before==after,
        'exit_code':0 if result.wasSuccessful() and before==after else 1,
        'native_linux_science_ssh_executed':False,'not_production_or_comparison_acceptance':True}
    for n in ('stdout.txt','stderr.txt'):record[n+'_sha256']=hashlib.sha256((output/n).read_bytes()).hexdigest()
    (output/'RESULT.json').write_text(json.dumps(record,ensure_ascii=True,indent=2),encoding='ascii')
    print(json.dumps({k:v for k,v in record.items() if k not in ('before_sha256','after_sha256','external_calls')}))
    return record['exit_code']

if __name__=='__main__':raise SystemExit(main())
