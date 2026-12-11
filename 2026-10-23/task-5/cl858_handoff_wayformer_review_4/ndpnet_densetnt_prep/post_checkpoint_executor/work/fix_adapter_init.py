from pathlib import Path
import difflib
w=Path(__file__).parent
old=(w/'predict_ledger.py').read_text()
new=old.replace("features=SingleSceneFeatures(str(args.output/'feature_runtime'),split='test',num_historical_steps=21,num_future_steps=60)","features=None  # load_scenario installs native map protobuf classes before feature initialization")
needle="scene=load_scenario(raw,(HERE/'scenario_descriptor_set.pb').read_bytes())"
new=new.replace(needle,needle+"\n                if features is None:features=SingleSceneFeatures(str(args.output/'feature_runtime'),split='test',num_historical_steps=21,num_future_steps=60)")
(w/'predict_ledger_r2.py').write_text(new)
(w/'records/adapter_r2.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile='predict_ledger.py',tofile='predict_ledger_r2.py')))
(w/'records/adapter_r2_reason.txt').write_text('First CPU rehearsal stopped before graph construction: native map_pb2 is the import-time object placeholder. The original load_scenario function installs native protobuf classes. Move SingleSceneFeatures initialization after that call, preserving all scientific comparisons, checkpoint handling, four action checks and expected shapes. The first output and script are retained; r2 uses new output directories. No label access or GPU inference occurred.\n')
