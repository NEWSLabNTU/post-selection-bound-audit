import importlib.util, json, pathlib, tempfile

p=pathlib.Path(__file__).with_name("boundary_stop_watcher.py")
s=importlib.util.spec_from_file_location("watcher",p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
with tempfile.TemporaryDirectory() as d:
    root=pathlib.Path(d);runtime=root/"runtime/gate_s_full_v0_1";writer=root/"data/scenarionet/nuplan_train_dev_v2_full_v0_1"
    (writer/".staging").mkdir(parents=True);(writer/"published/r120").mkdir(parents=True);runtime.mkdir(parents=True)
    (writer/"published/r120/recording_manifest.json").write_text("{}")
    (writer/"budget_state.json").write_text(json.dumps({"published":{"r120":{}},"reservations":{}}))
    complete={"event":"recording_complete","ordinal":120,"recording_id":"r120"}
    (runtime/"run_events.jsonl").write_text(json.dumps(complete)+"\n")
    clean,checks,count,staging,tail=m.clean_boundary(root,complete)
    assert clean and count==1 and not staging and all(checks.values())
    (runtime/"run_events.jsonl").write_text(json.dumps(complete)+"\n"+json.dumps({"event":"recording_start","ordinal":121,"recording_id":"r121"})+"\n")
    clean,checks,*_=m.clean_boundary(root,complete);assert not clean and not checks["tail_is_target_complete"]
    (runtime/"run_events.jsonl").write_text(json.dumps(complete)+"\n")
    (writer/"budget_state.json").write_text(json.dumps({"published":{"r120":{}},"reservations":{"x":{"recording_id":"r121"}}}))
    clean,checks,*_=m.clean_boundary(root,complete);assert not clean and not checks["reservations_empty"]
print("3 boundary-state cases passed")
