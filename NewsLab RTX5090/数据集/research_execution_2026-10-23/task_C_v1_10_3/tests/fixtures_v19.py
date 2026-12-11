"""Local real v1.2 RPC + subprocess entry tests; no SDK, no server, no deletion."""
import copy
import json
import os
import pickle
import shutil
import subprocess
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
os.environ.update({"CUDA_VISIBLE_DEVICES": "", "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1"})
import production_entry as converter
from cross_stage_ledger import LedgerConfig, LedgerScheduler, _TCPServer, _RPCHandler
from ledger_client import LedgerClient
from native_h5_ledger_adapter import LedgerBackedWriterSession
from index_payloads import INDEX_FILES, INDEX_POLICY, IndexRejected, index_reservation
from index_publisher import write_reserved_index, resolve_validated_index


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as h:
        json.dump(value, h, sort_keys=True, indent=2); h.write("\n")


def binding(path):
    return {"path": str(path.resolve()), "sha256": converter.sha256_file(path)}


class Server:
    def __init__(self, root):
        self.root = root.resolve(); self.root.mkdir(parents=True)
        self.server = _TCPServer(("127.0.0.1", 0), _RPCHandler)
        self.endpoint = {"kind": "tcp", "host": "127.0.0.1", "port": self.server.server_address[1]}
        self.path = self.root / "config.json"
        raw = {"schema": "cross-stage-budget-config-v1", "project_root": str(self.root),
            "ledger_path": str(self.root / "ledger.sqlite3"), "reserve_free_bytes": 4000000000000,
            "budgets": {s: {"cap_bytes": cap, "fixed_overhead_bytes": 4294967296} for s, cap in
                [("scenes",900000000000),("autobot_h5",1100000000000),("wayformer_h5",2250000000000)]},
            "legacy_committed": [], "endpoint": self.endpoint, "allocation_quantum_bytes":4096,
            "per_artifact_allocation_margin_bytes":65536}
        write(self.path, raw); self.cfg = LedgerConfig.load(self.path)
        ready, errors = threading.Event(), []
        def serve():
            try:
                scheduler = LedgerScheduler(self.cfg, disk_free=lambda _: 6000000000000,
                    process_refs=lambda root, ignore: [])  # Windows synthetic process fence ONLY.
                self.server.scheduler = scheduler; ready.set()
                try: self.server.serve_forever(poll_interval=0.01)
                finally: scheduler.close()
            except BaseException as exc: errors.append(repr(exc)); ready.set()
        self.thread = threading.Thread(target=serve); self.thread.start()
        assert ready.wait(10) and not errors, errors
        self.client = LedgerClient(self.endpoint)
    def stop(self):
        self.server.shutdown(); self.thread.join(10); self.server.server_close()
        assert not self.thread.is_alive()


def cli(script, *args):
    run = subprocess.run([sys.executable, "-B", str(script), *map(str,args)], capture_output=True, text=True, timeout=45)
    stream = run.stdout if run.stdout.strip() else run.stderr
    row = next((line for line in stream.splitlines() if line.startswith('{"')), None)
    assert row is not None, (run.returncode, run.stdout, run.stderr)
    return run.returncode, json.loads(row)


def normal_fixture(server, max_index):
    root = server.root
    (root / "db").mkdir(); (root / "maps").mkdir()
    rows=[]
    for rid,ts in [("A",100),("B",200),("A",300)]:
        rows.append({"recording_id":rid,"actual_anchor_timestamp_us":ts,"actual_anchor_token":f"a{ts}",
          "start_token":f"s{ts}","start_timestamp_us":ts-20,"end_timestamp_us":ts+60,"member_path":rid+".db",
          "map_version":"synthetic","expected_timestamps_sha256":"a"*64,"expected_tokens_sha256":"b"*64,
          "eligible_vehicle_track_ids_json":'["ego"]'})
    rows_path=root/"rows.json"; write(rows_path,rows)
    ids=root/"ids.json";write(ids,[[r["recording_id"],r["actual_anchor_timestamp_us"]] for r in rows])
    plan_path=root/"plan.json";write(plan_path,{"authorization":{"production":False,"continuation":False},
        "batches":[{"batch_id":"test-batch","identities":binding(ids)}]})
    recordings=[]
    for n,rid in enumerate(["A","B"]):
        rp=root/f"rec-{n}.json";write(rp,[r for r in rows if r["recording_id"]==rid])
        recordings.append({"recording_id":rid,"list":binding(rp),"task_id":f"recording-{n}","component":"synthetic",
                           "initial_logical_bytes":1048576,"maximum_logical_bytes":1048576})
    spec={"schema":"task-c-recording-dispatch-v1","batch_id":"test-batch","split":"train","mode":"ISOLATION",
      "isolation_root":str(root),"plan_sha256":binding(plan_path)["sha256"],"execution":{"workers":1,"internal_threads":1,"gpu":False},
      "ledger_config":binding(server.path),"output_root":str(root/"batch"),
      "code_sha256":{p.name:converter.sha256_file(p) for p in (ROOT/"code").glob("*.py")},
      "batch_list":binding(rows_path),"recordings":recordings,
      "index":{"task_id":"original-index","component":"synthetic","allocation_policy":INDEX_POLICY,"maximum_reservation_bytes":max_index},
      "dbroot":str(root/"db"),"map_root":str(root/"maps")}
    sp=root/"dispatch.json";write(sp,spec)
    request={"batch_id":"test-batch","plan_path":str(plan_path),"plan_sha256":binding(plan_path)["sha256"],
      "dispatch_spec_path":str(sp),"dispatch_spec_sha256":binding(sp)["sha256"],"config_path":str(server.path),
      "endpoint":server.endpoint,"output_root":spec["output_root"],
      "admission":{"state":"ADMITTED","next_batch_id":"test-batch","plan_sha256":binding(plan_path)["sha256"]}}
    rp=root/"request.json";write(rp,request)
    return rp,sp,plan_path


def main(base):
    if base.exists(): raise RuntimeError("new test output required")
    base.mkdir(parents=True); results=[]
    # Boundary math uses five distinct non-page-aligned lengths, not total rounding.
    payloads={name:b"x"*(4097+i) for i,name in enumerate(INDEX_FILES)}
    size=index_reservation(payloads,maximum_reservation_bytes=1<<20)
    assert size["required_reservation_bytes"]==4096+5*(8192+65536)
    assert size["required_reservation_bytes"] != ((sum(map(len,payloads.values()))+4095)//4096)*4096+65536
    results.append({"case":"per_file_rounding_and_margin","status":"PASS"})
    # Regular path through subprocess CLI, real converter/RPC, synthetic SDK only.
    server=Server(base/"regular")
    try:
        rp,_,_=normal_fixture(server,128<<20)
        code,receipt=cli(ROOT/"tests"/"fixture_dispatch_cli.py","--request",rp)
        assert code==0,receipt
        status=server.client.status(); assert [r["state"] for r in status["reservations"]]==["COMMITTED"]*3
        assert status["reservations"][-1]["reserved_bytes"]==receipt["index_sizing"]["required_reservation_bytes"]
        assert all(not r["extensions"] for r in receipt["recordings"])
        write(server.root/"receipt.json",receipt)
        results.append({"case":"regular_cli_exact_required_grant","status":"PASS","required":receipt["index_sizing"]["required_reservation_bytes"]})
    finally:server.stop()
    # An explicit max too small: recordings remain committed, no index token/HELD.
    source=Server(base/"source")
    try:
        rp,source_spec,source_plan=normal_fixture(source,1)
        code,result=cli(ROOT/"tests"/"fixture_dispatch_cli.py","--request",rp)
        assert code==1 and "INDEX_MAX_BEFORE_RESERVE" in result["error"],result
        failed=result["native_failure"]
        assert [r["state"] for r in source.client.status()["reservations"]]==["COMMITTED"]*2
        assert not (source.root/"batch"/"index").exists()
        failure=source.root/"failure.json";write(failure,failed)
        # Simulate retained v1.8 partial index using this test's own RPC/files only.
        partial=source.root/"batch"/"index"
        old=source.client.reserve(task_id="original-index",stage="scenes",component="old-partial",output_root=str(partial),bytes_requested=1<<20)
        session=LedgerBackedWriterSession(source.client,old["token"],partial)
        session.before_chunk(4096);partial.mkdir();converter._write_guarded(session,partial/"old-partial.json",b'{"synthetic":true}')
        session.hold("synthetic retained old partial")
        source_before=source.client.status()
        results.append({"case":"regular_max_before_reserve_no_index_held","status":"PASS"})
    finally:source.stop()
    snapshot_source=source.root/"ledger.sqlite3"
    snapshot_hash=converter.sha256_file(snapshot_source)
    source_partial_hash=converter.sha256_file(partial/"old-partial.json")

    for name in ("success","index_max_denied","extra_held","wrong_source_amount","old_path","bad_frozen_order"):
        target=Server(base/("index_only_"+name))
        try:
            snapshot=target.root/"source-snapshot.sqlite3";shutil.copyfile(snapshot_source,snapshot)
            request={"schema":"task-c-index-only-v1","mode":"ISOLATION","batch_id":"test-batch",
              "execution":{"workers":1,"internal_threads":1,"gpu":False},"code_sha256":{p.name:converter.sha256_file(p) for p in (ROOT/"code").glob("*.py")},
              "plan":binding(source_plan),"ledger_config":binding(target.path),"endpoint":target.endpoint,
              "isolation_root":str(target.root),"output_root":str(target.root/"new-index"),
              "index":{"task_id":"new-index-only","component":"synthetic","allocation_policy":INDEX_POLICY,"maximum_reservation_bytes":128<<20},
              "admission":{"state":"ADMITTED","next_batch_id":"test-batch","plan_sha256":binding(source_plan)["sha256"]},
              "source":{"plan":binding(source_plan),"dispatch_spec":binding(source_spec),"failure_receipt":binding(failure),"ledger_snapshot":binding(snapshot)}}
            if name=="extra_held":
                held=target.client.reserve(task_id="extra",stage="scenes",component="synthetic",output_root=str(target.root/"extra-root"),bytes_requested=1048576)
                target.client.hold(token=held["token"],actual_written_bytes=0,reason="synthetic extra HELD")
            if name=="wrong_source_amount":
                bad=copy.deepcopy(failed);bad["completed_recordings"][0]["commit"]["committed_bytes"]+=1
                bp=target.root/"bad-failure.json";write(bp,bad);request["source"]["failure_receipt"]=binding(bp)
            if name=="old_path":request["output_root"]=str(partial)
            if name=="bad_frozen_order":
                p=json.loads(source_plan.read_text());ids=json.loads(Path(p["batches"][0]["identities"]["path"]).read_text())
                ip=target.root/"bad-ids.json";write(ip,list(reversed(ids)))
                p["batches"][0]["identities"]=binding(ip);pp=target.root/"bad-plan.json";write(pp,p)
                request["plan"]=binding(pp);request["admission"]["plan_sha256"]=binding(pp)["sha256"]
            req=target.root/"index-request.json";write(req,request)
            if name in ("success", "index_max_denied"):
                code,pre=cli(ROOT/"code"/"index_only_entry.py","--request",req,"--request-sha256",binding(req)["sha256"],"--preflight-only")
                assert code==0,pre
                request["index"]["maximum_reservation_bytes"]=pre["index_sizing"]["required_reservation_bytes"]-(4096 if name=="index_max_denied" else 0)
                req=target.root/"exact-request.json";write(req,request)
            code,result=cli(ROOT/"code"/"index_only_entry.py","--request",req,"--request-sha256",binding(req)["sha256"])
            status=target.client.status()
            if name=="success":
                assert code==0,result
                assert len(status["reservations"])==1 and status["reservations"][0]["state"]=="COMMITTED"
                assert result["new_recording_reservations"]==0
                assert result["committed_bytes"]==status["stages"]["scenes"]["committed_bytes"]
                assert result["referenced_committed_bytes"]==source_before["stages"]["scenes"]["committed_bytes"]
                assert result["index_sizing"]["required_reservation_bytes"]==request["index"]["maximum_reservation_bytes"]
                validation=target.root/"validated-index.json";write(validation,result["index_validation_record"])
                resolved=resolve_validated_index(binding(validation),batch_id="test-batch",plan_sha256=request["plan"]["sha256"])
                newroot=Path(resolved["index_root"])
                summary=pickle.loads((newroot/"dataset_summary.pkl").read_bytes());mapping=pickle.loads((newroot/"dataset_mapping.pkl").read_bytes())
                assert list(summary)==list(mapping)==["scene-100.pkl","scene-200.pkl","scene-300.pkl"]
                for name_,metadata in summary.items():
                    scene=pickle.loads((newroot/mapping[name_]/name_).read_bytes());assert metadata==scene["metadata"]
                try:resolve_validated_index(binding(validation),batch_id="test-batch",plan_sha256=request["plan"]["sha256"],requested_root=partial)
                except IndexRejected:pass
                else:raise AssertionError("old partial locator accepted")
            else:
                assert code!=0,result
                assert len(status["reservations"])==(1 if name=="extra_held" else 0)
                assert not (target.root/"new-index").exists()
            write(target.root/"result.json",result);write(target.root/"status.json",status)
            results.append({"case":"index_only_cli_"+name,"status":"PASS","exit_code":code,"error":result.get("error")})
        finally:target.stop()
    assert converter.sha256_file(snapshot_source)==snapshot_hash
    assert converter.sha256_file(partial/"old-partial.json")==source_partial_hash
    results.append({"case":"source_ledger_and_partial_unchanged","status":"PASS"})
    short=Server(base/"short_grant")
    try:
        token=short.client.reserve(task_id="short",stage="scenes",component="synthetic",output_root=str(short.root/"index"),bytes_requested=size["required_reservation_bytes"]-4096)
        try:write_reserved_index(short.client,token,short.root/"index",payloads,size,short.cfg)
        except IndexRejected as exc:assert str(exc)=="INDEX_GRANT_TOO_SMALL_BEFORE_WRITE"
        else:raise AssertionError("short grant accepted")
        assert not (short.root/"index").exists()
        status=short.client.status();assert status["reservations"][0]["actual_written_bytes"]==0
        results.append({"case":"one_allocation_unit_short_before_write","status":"PASS","existing_test_reservation_state":status["reservations"][0]["state"]})
    finally:short.stop()
    report={"status":"PASS","cases_passed":len(results),"cases":results,"real_v1_2_rpc":True,
      "regular_and_index_only_subprocess_cli":True,"sdk":"SYNTHETIC_ONLY","server_connected":False,
      "production_authorized":False,"continuation_authorized":False,"production_ledger_touched":False,
      "D_actual_CLI_real_batch6_and_micro":"NOT_RUN_BY_C"}
    write(base/"RESULT.json",report);print(json.dumps(report))


if __name__=="__main__":main(Path(sys.argv[1]).resolve())
