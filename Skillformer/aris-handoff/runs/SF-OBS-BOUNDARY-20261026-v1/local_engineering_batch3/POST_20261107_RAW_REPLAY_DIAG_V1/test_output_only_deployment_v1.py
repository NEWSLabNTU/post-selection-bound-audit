"""Run output_only preflight and the real v15 gate and runner on policy copies."""
from __future__ import annotations

import ast
import copy
import json
import subprocess
import sys
import time
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import a4_action_common_v15 as c
import a4_action_gate_v15 as gate
import a4_action_runner_v15 as runner
import a4_detached_remote_v9 as remote
import a4_detached_supervisor_v8 as supervisor
import test_raw_rerun_bundle_v1 as baseline
from a4_action_wire_v3 import canonical, digest
from prepare_output_only_deployment_v1 import OUT, pin, save

fixtures = baseline.fixtures
template = baseline.template
READY = "READY_FOR_SEPARATE_USER_APPROVAL"
RAW_READBACK = HERE / "RAW_RERUN_READBACK_BINDING_V1/READBACK_FINAL_V1.json"


class Case(baseline.Case):
    def exercise(self, response, *, expected=0):
        sizes = []

        def injected(argv, **kwargs):
            assert kwargs["shell"] is False and argv[-1] == runner.command(self.plan)
            assert self.policy != c.LIVE_POLICY
            self.calls.append(argv)

            def inspect(payload):
                parsed = ast.parse(payload)
                sizes.append(len(payload))
                if self.plan["action"] == "upload":
                    assert b"a4_remote_stage_v11.py" in payload and c.PREREG_SHA.encode() in payload
                    return
                cfg = json.loads(ast.literal_eval(parsed.body[-1].exc.args[0].args[0].args[0]))
                assert cfg["plan_sha256"] == self.plan_pin["sha256"]
                assert cfg["entry"] == self.plan["entry"] and cfg["gpu_memory_cap_mib"] == 7168
                assert b"a4_detached_supervisor_v8.py" in payload
                if self.plan["action"] == "task-launch":
                    request = json.loads(remote.base.package(cfg)["training_request.json"])
                    assert cfg["stage"] == "output_only" and cfg["transport_seconds"] == 300
                    assert request["training"]["head"] == "output_only_frozen_D"
                    assert request["training"]["updates"] == 19200 and request["not_confirmatory"] is True
                else:
                    assert cfg["return_bytes"] == 64 << 20
                    assert "package_b64" not in cfg and "role_roots" not in cfg

            wire = response(self,c.read_policy(self.policy)[0])
            return fixtures.legacy.FakePopen(wire,b"",0,inspect)

        assert runner.main(self.args,popen=injected) == expected
        assert len(self.calls) == len(sizes) == 1
        opened = self.root / "open.json"
        assert self.action("close","--open-audit",str(opened),"--open-audit-sha256",c.sha(opened),
                           "--execution-started","yes") == 0
        assert self.action("record-result") == 0
        row = c.read_policy(self.policy)[0][self.plan["entry"]]
        assert row["execution_forbidden"] is True and row["hold_released_by_gate"] is False
        return row,sizes[0]


def preflight(root,launch,policy):
    root.mkdir()
    spec,request,_ = c.task_config(launch)
    projection = c.json_pin(launch["payload"]["files"]["task_policy.json"])
    bundle = launch["payload"]["bundle"]
    spec.update(module_root=str((OUT / "bundle").resolve()),output_dir=str(root / "no_training"))
    spec["plan"] = bundle["files"]["phase_plan.json"]
    spec["controls"].update({key:bundle["files"][name] for key,name in c.BUNDLE_CONTROLS.items()})
    request.update(output_dir=spec["output_dir"],
                   model_sources={key:bundle["files"][name] for key,name in c.BUNDLE_MODELS.items()})
    codec_link = launch["payload"]["codec_task"]
    codec_plan = c.json_pin(policy[codec_link["entry"]]["plan"])
    returned = c.SHARED / "A4_ACTIONS" / codec_link["entry"] / "ATTEMPT1/RETURNED"
    codec = request["codec"]
    codec.update(path=str(returned / "checkpoint.pt"),provenance_path=str(returned / "provenance.json"),
                 completion_path=str(returned / "completion.json"))
    spec["predecessor"] = {"codec_plan":codec_plan["payload"]["bundle"]["files"]["phase_plan.json"],
                           "codec_producer_request":codec_plan["payload"]["files"]["training_request.json"],
                           "codec_completion":pin(returned / "completion.json",codec["completion_sha256"])}
    spec["controls"]["request"] = save(root / "request.json",request)
    projection["calibration_pilot"]["request_sha256"] = spec["controls"]["request"]["sha256"]
    spec["controls"]["policy"] = save(root / "policy.json",projection)

    def execute(item,stage,expected):
        args = [sys.executable,"-I","-B",str(OUT / "bundle/a4_remote_stage_v11.py"),stage,
                "--spec",item["path"],"--spec-sha256",item["sha256"],"--preflight-only"]
        done = subprocess.run(args,capture_output=True,timeout=30)
        assert done.returncode == expected,done.stderr
        assert not Path(spec["output_dir"]).exists()
        return json.loads(done.stdout) if done.stdout else done.stderr.decode().strip()

    item = save(root / "spec.json",spec)
    result = execute(item,"output_only",0)
    assert result == {"status":"A4_PREFLIGHT_ONLY_NO_EXECUTION","stage":"output_only",
                      "arrays_read":False,"gpu_used":False}
    wrong_stage = execute(item,"raw",2)
    assert "invalid choice" in wrong_stage
    wrong_codec = copy.deepcopy(spec)
    wrong_request = copy.deepcopy(request)
    wrong_request["codec"]["sha256"] = "0"*64
    wrong_codec["controls"]["request"] = save(root / "wrong_codec_request.json",wrong_request)
    projection["calibration_pilot"]["request_sha256"] = wrong_codec["controls"]["request"]["sha256"]
    wrong_codec["controls"]["policy"] = save(root / "wrong_codec_policy.json",projection)
    refusal = execute(save(root / "wrong_codec_spec.json",wrong_codec),"output_only",2)
    assert "codec" in refusal.lower(),refusal
    return dict(real_stage_v11=result,raw_stage_refused=True,wrong_codec_refused=refusal)


def synthetic_raw_terminal(policy,phase_sha,*,complete):
    result = {"outcome":"COMPLETE","diagnostic_observation":False,"eligible_for_u":True,
              "stage":"raw","phase_plan_sha256":phase_sha} if complete else {
                  "outcome":"FAILED","diagnostic_observation":False}
    summary_sha = digest(canonical({"fixture_only":True,"result":result}))
    row = policy[c.raw_action.RAW_TASK]
    row.update(remote_occupancy="RELEASED",
               terminal_by_readback={"readback_entry":c.raw_action.RAW_READBACK,
                                     "summary_sha256":summary_sha,**result})
    policy[c.raw_action.RAW_READBACK] = {"status":"READBACK_PASS","completed_action":"task-readback",
        "execution_forbidden":True,"plan":pin(RAW_READBACK),"result_summary_sha256":summary_sha,
        "readback_result":result}
    return canonical(policy)


def main():
    live = c.LIVE_POLICY.read_bytes()
    prereg = (c.LIVE_POLICY.parent / "preregistration.json").read_bytes()
    work = HERE / "test-evidence" / f"O{time.time_ns():x}"
    work.mkdir()
    policy = json.loads(live)
    manifest = c.json_pin(pin(OUT / "MANIFEST_V1.json"))
    drafts = {action:c.json_pin(item) for action,item in manifest["plans"].items()}
    for plan in drafts.values():
        assert plan["status"] == "DRAFT"
        c.validate_plan(plan,ready=False)

    with patch.multiple(baseline,c=c,gate=gate,runner=runner,remote=remote,sup=supervisor), \
            patch.object(template,"c",c), \
            patch.multiple(fixtures,c=c,runner=runner,remote=remote,sup=supervisor):
        launch = baseline.ready_task(work / "test_only_controls",drafts["launch"])
        pre = preflight(work / "preflight",launch,policy)
        upload = dict(drafts["upload"],status=READY)
        blocked = Case(work / "blocked_raw_active",live,upload)
        blocked.open_local(expected=2)
        assert not blocked.calls
        phase_sha = manifest["bundle"]["files"]["phase_plan.json"]["sha256"]
        eligible = synthetic_raw_terminal(copy.deepcopy(policy),phase_sha,complete=True)
        up = Case(work / "upload",eligible,upload)
        up.open_local()
        uploaded,up_bytes = up.exercise(baseline.upload_result)
        assert uploaded["status"] == "PASS" and uploaded["file_sha256"] == c.file_shas(upload["payload"]["files"])
        raw_failed = synthetic_raw_terminal(json.loads(up.policy.read_bytes()),phase_sha,complete=False)
        blocked_launch = Case(work / "blocked_raw_failed",raw_failed,launch)
        blocked_launch.open_local(expected=2)
        assert not blocked_launch.calls

        original_receipt = fixtures.launch_receipt
        def stage_receipt(plan,sha,marker):
            return dict(original_receipt(plan,sha,marker),stage=plan["payload"]["stage"])

        original_completion = baseline.completion_fixture
        def stage_completion(case):
            task,files,checks = original_completion(case)
            prov = json.loads(files["provenance.json"])
            prov["result"]["head"] = "output_only_frozen_D"
            files["provenance.json"] = canonical(prov)
            completion = json.loads(files["completion.json"])
            completion["provenance_sha256"] = digest(files["provenance.json"])
            files["completion.json"] = canonical(completion)
            task["details"].update(provenance_sha256=completion["provenance_sha256"],
                                   completion_sha256=digest(files["completion.json"]),
                                   artifact_bytes=sum(len(raw) for name,raw in files.items() if name != "completion.json"))
            return task,files,checks

        with patch.object(fixtures,"launch_receipt",stage_receipt):
            task = Case(work / "launch",up.policy.read_bytes(),launch)
            task.open_local()
            launched,launch_bytes = task.exercise(fixtures.launch_result)
            assert launched["status"] == launched["remote_occupancy"] == "LAUNCHED"
            readback = copy.deepcopy(drafts["readback"])
            readback["status"] = READY
            readback["payload"].update(target_plan=task.plan_pin,target_plan_sha256=task.plan_pin["sha256"])
            negative = Case(work / "wrong_head_readback",task.policy.read_bytes(),readback)
            negative.open_local()
            rejected,_ = negative.exercise(lambda case,p:baseline.completed(case,p,task),expected=2)
            assert rejected["status"] == "READBACK_FAILED"
            assert c.read_policy(negative.policy)[0][c.OUTPUT_TASK]["remote_occupancy"] == "LAUNCHED"
            with patch.object(baseline,"completion_fixture",stage_completion):
                baseline.supervisor_finish(work / "supervisor_finish",task)
                rb = Case(work / "r",task.policy.read_bytes(),readback)
                rb.open_local()
                accepted,rb_bytes = rb.exercise(lambda case,p:baseline.completed(case,p,task))
                assert accepted["readback_result"]["outcome"] == "COMPLETE"
                assert accepted["readback_result"]["stage"] == "output_only"
                assert rb.action("reconcile") == 0
                assert c.read_policy(rb.policy)[0][c.OUTPUT_TASK]["remote_occupancy"] == "RELEASED"
    assert c.LIVE_POLICY.read_bytes() == live
    assert (c.LIVE_POLICY.parent / "preregistration.json").read_bytes() == prereg
    assert all(c.json_pin(item)["status"] == "DRAFT" for item in manifest["plans"].values())
    result = dict(status="PASS_LOCAL_ONLY",preflight=pre,ssh_popen_injected=4,real_ssh_invocations=0,
                  policy_copies_only=True,synthetic_raw_terminal_in_policy_copies_only=True,
                  active_raw_blocks_upload=True,failed_raw_blocks_launch=True,wrong_head_readback_refused=True,
                  supervisor_and_output_only_terminal_accept=True,output_only_drafts_unchanged=True,
                  payload_bytes={"upload":up_bytes,"launch":launch_bytes,"readback":rb_bytes},
                  live_policy_sha256=digest(live),preregistration_sha256=digest(prereg))
    print(json.dumps(save(work / "RESULTS.json",result)))
    print(json.dumps(result))


if __name__ == "__main__":
    main()

