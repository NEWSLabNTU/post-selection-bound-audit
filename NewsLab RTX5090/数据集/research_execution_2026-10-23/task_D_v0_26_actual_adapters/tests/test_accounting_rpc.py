"""Local real v1.2 RPC and file commits; disk provider explicitly synthetic."""
import argparse
import json
import sys
import threading
from pathlib import Path


def main():
    p=argparse.ArgumentParser();p.add_argument('--c-code',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True);a=p.parse_args();root=a.output.resolve();root.mkdir()
    sys.path[:0]=[str(Path(__file__).resolve().parents[1]/'code'),str(a.c_code)]
    from cross_stage_ledger import LedgerConfig,LedgerScheduler,_TCPServer,_RPCHandler
    import reservation_semantics_v1 as sizing
    from rpc_accounting import AccountedFiles,RPC
    from bound_io import configure_accounting,write_new,run_captured
    server=_TCPServer(('127.0.0.1',0),_RPCHandler)
    endpoint={'kind':'tcp','host':'127.0.0.1','port':server.server_address[1]}
    cfg={'schema':'cross-stage-budget-config-v1','project_root':str(root),'ledger_path':str(root/'test.sqlite3'),
      'reserve_free_bytes':4000000000000,'budgets':{s:{'cap_bytes':cap,'fixed_overhead_bytes':4294967296}
      for s,cap in [('scenes',900000000000),('autobot_h5',1100000000000),('wayformer_h5',2250000000000)]},'legacy_committed':[],'endpoint':endpoint,
      'allocation_quantum_bytes':4096,'per_artifact_allocation_margin_bytes':65536}
    config=root/'config.json'
    with config.open('x') as f:json.dump(cfg,f)
    ready=threading.Event();errors=[]
    def serve():
        try:
            ledger=LedgerScheduler(LedgerConfig.load(config),disk_free=lambda _:6000000000000)
            server.scheduler=ledger;ready.set()
            try:server.serve_forever(poll_interval=.01)
            finally:ledger.close()
        except BaseException as exc:errors.append(str(exc));ready.set()
    worker=threading.Thread(target=serve);worker.start();assert ready.wait(10)
    if errors:raise RuntimeError(errors)
    try:
        files=root/'evidence';files.mkdir();acct=AccountedFiles(endpoint,files,'a'*64,sizing)
        configure_accounting(acct)
        write_new(files/'input.json',{'test':'actual file RPC charge'})
        code,out,err=run_captured([sys.executable,'-B',str(Path(__file__).with_name('accounting_child.py').resolve())],10,files,'child')
        status=RPC(endpoint).call('status')
        assert code==0 and out in (b'actual child\n',b'actual child\r\n')
        assert all(r['state']=='COMMITTED' for r in status['reservations'])
        before=len(status['reservations']);denied=False
        try:acct.store(files/'too_large',b'x'*(acct.maximum+1))
        except RuntimeError:denied=True
        assert denied and len(RPC(endpoint).call('status')['reservations'])==before
        result={'status':'PASS','real_socket_RPC':True,'actual_control_file_commits':len(acct.receipts),
          'unsettled':0,'committed_bytes':sum(x['committed_bytes'] for x in acct.receipts),
          'disk_provider':'SYNTHETIC_6_TB_NOT_REAL_DF','server_machine_connected':False,
          'byte_limit_before_reserve_rejection':True,'receipts':acct.receipts}
        configure_accounting(None)
        with (root/'RESULT.json').open('x') as f:json.dump(result,f,sort_keys=True,indent=2)
        print(json.dumps({k:v for k,v in result.items() if k!='receipts'}))
    finally:
        server.shutdown();worker.join();server.server_close()


if __name__=='__main__':main()
