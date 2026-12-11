"""Detached owner records exit; done marker is the last successful write."""
from pathlib import Path
import hashlib,json,os,subprocess,sys,traceback
from p14_prepare_control import ROOT,dump,process
def main():
    job,mode=sys.argv[1:3];folder=ROOT/('prepare_'+job);dump(folder/'worker.json',process(os.getpid()));rc=1;error=None
    try:
        subprocess.run(['ionice','-c2','-n7','-p',str(os.getpid())],check=True)
        target=ROOT/('p14_prepare_remote.py' if mode=='N' else 'cl568_probe_job.py')
        args=[sys.executable,'-B',str(target)]+([] if mode=='N' else [job])
        with (folder/'stdout.txt').open('xb') as out,(folder/'stderr.txt').open('xb') as err:
            child=subprocess.run(args,stdout=out,stderr=err);rc=child.returncode
        if rc!=0:return rc
        infos=[json.loads(line[len('P14_PREPARED '):]) for line in (folder/'stdout.txt').read_text(encoding='utf-8').splitlines() if line.startswith('P14_PREPARED ')]
        if not infos:raise ValueError('successful command produced no prepared archive')
        dump(folder/'result.json',dict(infos=infos));rc=0
    except BaseException as exc:rc=1;error=dict(error=repr(exc),traceback=traceback.format_exc())
    finally:dump(folder/'exit.json',dict(rc=rc,error=error))
    if rc==0:dump(folder/'done.json',dict(result_sha256=hashlib.sha256((folder/'result.json').read_bytes()).hexdigest()))
    return rc
if __name__=='__main__':raise SystemExit(main())
