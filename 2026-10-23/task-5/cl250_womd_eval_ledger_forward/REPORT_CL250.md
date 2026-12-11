# CL250 WOMD 正式評估輸入與帳本前向

**階段 A 完成，B0 因等待超過六小時而停止。** 241 的 B0 等待程序於 2026-11-18 00:39:26（UTC+08:00）啟動，於 06:39:37.856793 寫入 `STOP_phase_b` 後退出。當時 20261006 完成 99/100 個 epoch，尚無終態；20261007 已通過 B0 核對；第三顆已啟動。以下階段 A 數字皆為超集。登記的第 21–50 幀自車有效位檢查留待後續派發。

## 綁定與階段 A

- 主派發、補充 01–02、登記凍結版與補充 01–03、CL196 最終報告、CL197 主派發、附錄與最終報告的 SHA-256 均吻合。完整值與兩顆 241 實際設定的路徑及 SHA-256 見 `RUNTIME_BINDINGS.json`。
- A1 重算分片選取，與登記的 20 個序號一致。241 清單 `SHA256SUMS_RAW_EVAL.txt` 的 SHA-256 為 `995706ef6eac575565f8d33a76c5b8efca4c21e9eed4a895b3095a99ed6e341e`。20 個原始分片逐一重算 SHA-256，20/20 通過。建立 `formal_v1/` 前，評估根目錄只見原始資料目錄。
- A2 以 `env_stage0_py39_plan2` 的 Python 3.9.23 轉換 20 片，共 5,867 場景，失敗 0。原始分片 5,313,869,896 B，轉換產物 4,119,691,181 個邏輯位元組，用時 423.64 秒。CL196 三支原腳本在本機和 241 的 SHA-256 均與 CL196 清單一致。
- A3 產生 5,867 個超集窗口。`RandomState(20261114)` 抽查 200 個，原生 CPU `collate_fn` 張量形狀 `[1, 15, 21, 39]`，槽位、歷史位置和有效遮罩 200/200 通過。逐列核對兩個 JSONL 的欄位、場景 ID 唯一性與 `superset_index` 順序。
- A4–A5 原生輸入用時 1,553.81 秒。排除 `find_true_segments` 空遮罩 `IndexError` 共 9 個，低於超集上限 58。排除後 5,858 個窗口。CausalAgents 按 `scenario_id` 聯結，排除前 5,850 個有標註，排除後 5,841 個有標註。完整的 9 筆異常紀錄保留在 241。

| A6 每顆種子的超集動作 | 數量 |
|---|---:|
| 原生 | 5,858 |
| 刪除 | 77,678 |
| 替換 | 2,344,300 |
| 順序對照 | 77,678 |
| 合計 | 2,505,514 |

按 CL197 沿用的探路速率（1,688,922 動作／1,515.6 秒），每顆估算用時 2,248.39 秒（37.47 分鐘）。

| A7（十進位 GB） | `full` | `xy30` |
|---|---:|---:|
| 每顆帳本估算（含完整 S0 一份及容器開銷） | 18.586254654 | 4.154494014 |
| R（可用空間 − 3 × 每顆估算 − 10 GB） | 44.358071366 | 87.653353286 |

A7 量測可用 110.116835328 GB，`formal_v1` 占 8.681742336 GB，依門檻凍結為 `xy30`。`INPUT_SUMMARY.json`、`STORAGE_POLICY.json` 及逐鍵差異檔均已按遠端 `DONE_inputs_shared` 核對 SHA-256。

## 追加磁碟查核（2026-11-18 00:36:22 UTC+08:00）

- `formal_v1/` 的 `du -sB1` 為 8,681,754,624 B。輸入快取為 4,502,355,968 B，索引已有 5,858 個完整窗口。按 5,867 個窗口外推，總快取為 4,509,273,211 B。
- 開工前 183,110,160,384 B 至 00:21:41 的 115,369,668,608 B 淨減 67,740,491,776 B。00:21:41 本任務目錄的 `du` 為 7,913,111,552 B，餘 59,827,380,224 B 的淨變化無法歸因於本任務目錄。兩者是同時點的檔案系統可用量和本任務配置塊量。
- 00:36:22 可用 112,558,780,416 B。外推快取完成後可用 112,551,863,173 B，按排除前動作數保守估算 `xy30` 每顆 4,164,184,809 B，投影 R 為 90,059,308,746 B。當時輸入已完成，未達暫停或重做條件。

## 逐鍵設定差異

兩顆 241 訓練設定解析後只差 `exp_name` 與 `seed`。兩者的 `max_num_agents=15`、`past_len=21`、`future_len=60`、`remove_outliers=False` 與 CL197 一致。評估設定將 `only_train_on_ego` 由 `False` 設為 `True`，設定 20 個評估資料根的 `train_data_path`、`val_data_path`、`max_data_num` 與 `starting_frame`（皆 0），並寫入本任務 `cache_path` 和 `exp_name`。共用評估設定沿用 20261006 的 `seed`。兩顆各鍵的完整前後值見 `CONFIG_DIFF_CL250.json`。

## 未來真值取用與欄位檢查

- 原生快取的 5,858 個保留窗口皆通過未來段零值斷言。`window_candidates_cl250.py` 第 118–131 行在反序列化後清零物件和時間戳的未來段，動態信號只保留歷史；`prepare_inputs_cl250.py` 第 94–98 行斷言原生未來狀態與遮罩為零。寫出的快取只存選列的歷史和地圖輸入欄位。
- 241 的三次輸入程序共反序列化 11,934 次。轉換另轉存及回讀 5,867 個完整場景檔。評分取用 0 次，依主派發第 3 節定義的未來真值取用 0 次。原始程序紀錄見 `WOMD_EVAL_TRUTH_ACCESS_LOG.md`。
- `raw_identity.jsonl` 最終欄位為 `converted_file`、`scenario_id`、`sdc_current_valid`、`sdc_history_valid_count`、`sdc_id`、`sdc_type`、`timestamps`、`track_id_counts`、`track_ids`。`timestamps` 只取長度。
- `windows.jsonl` 最終欄位為 `L`、`N`、`context`、`context_occupancy`、`outside`、`scenario_id`、`sdc_id`、`superset_index`。`context` 和 `outside` 的項目欄位為 `current_distance`、`current_valid`、`history_valid_frames`、`object_type`、`rank`、`sorting_distance`、`track_id`。
- `convert_shards_stage0.py` 原第 54 行的 `duration_seconds` 和第 57 行的 `sdc_score_valid` 已在 CL250 副本刪除。窗口副本移除原第 127 行的 `sdc_score_valid` 條件，保留當前幀有效位篩選。兩者已由補充 01–02 核准。三支 CL196 腳本的完整前後差異見附錄。
- 前向進程採用 CL197 綁定的 CL131 `model_adapter.py`。第 34–43 行組裝 `ego_in`、`agents_in`、`roads`，第 52–59 行呼叫 `_forward`。B1–B3 的運行核對待 B0 通過後產生。

## 階段 B

B0 程序 PID 1435981 已退出。依主派發 B0 的六小時等待上限，於 06:39:37.856793 寫入 `STOP_phase_b`，類型 `TimeoutError`，原因為 `B0 wait exceeded six hours`。停止標記 SHA-256 為 `f94525516c175b6bff0f1954f8217506256a3a8d8db7ca3c5ac41dc6ec88ae9a`。

| B0 項目 | 最終核對 |
|---|---|
| 20261006 | `terminal.json` 尚不存在；checkpoint_complete 99 條，最後 epoch 99；仍在訓練 |
| 20261007 | `completed_finished`；checkpoint_complete 恰 100 條，最後 epoch 100；console 中 out of memory、Traceback、nan、killed 計數均為 0 |
| 20261008 | `launch.json` 存在，job 和 entry 程序已啟動 |
| 選卡 | 等待期間有滿足 8 GiB 門檻的卡；條件整體未通過，尚未選定或占用 GPU |

20261007 最後 checkpoint 路徑為 `/home/thsxw/womd_training/cl213/restart_v2/womd-s20261007-v2/runtime/womd-s20261007-v2/checkpoints/epoch=100-b5e9a8c4932ad491c.ckpt`，實測 SHA-256 `980bb3dc41051df222b9a5234807eb039e18cac84e6d9aecc5d87e169f7cb67d`，與 lineage 記載一致。lineage SHA-256 為 `bbd8a046e5e9f66c7bd4df4c910ee09c4fb614aff32583e14e95a1ef01aa94d0`。

B1 的模型重複前向、B2、B3 均未啟動，前向用時 0 秒，斷點續跑 0 次，兩顆帳本均無 INDEX。階段 A 的原生逐位一致、槽位與寫回檢查已完成，仍需在恢復後執行完整 B1。此輪已按停止條件結束，沒有自行重新啟動 B0。

最終證據收集時 `/mnt/evo` 可用 363,742,142,464 B。VPN 中斷造成兩次只讀 SSH 逾時，使用者重連後確認 B0 持續運行，未重啟或重做輸入。

## 241 部署的程式

`convert_shards_cl250.py`、`window_candidates_cl250.py`、`verify_native_tensors_cl250.py`、`run_a2_a3.sh`、`prepare_inputs_cl250.py`、`input_exclusion.py`、`count_annotation_coverage.py`、`summarize_a6_a7.py`、`run_a4_a7.sh`、`forward_cl250.py`、`run_b_cl250.py`。部署時均核對 SHA。前向總控包括 B0、核對和帳本步驟。

完整路徑與大小清單保留於 241 `/mnt/evo/thsxw/womd_eval/formal_v1/ARTIFACT_INVENTORY.jsonl`，記錄清單建立前的 17,725 個檔案。清單 SHA-256 為 `f1a37efc375f4facaea631baf34d038999460e529153737647350289cf9952eb`。停止後對已部署 Python 的 import 與呼叫作 AST 檢查，對 shell 腳本作同名檢查，`ego_scorer`、`score_window`、`cl152_desc`、`cl172_analysis`、`wrap_cl168`、`wrap_cl176` 的呼叫或匯入為 0。部署程式 SHA 和停止證據見 `FINAL_EVIDENCE_CL250.json`，本機交付雜湊見 `SHA256SUMS_CL250.txt`。

本次沒有刪除檔案或壓縮重做快取。追加查核得到的保守投影 R 高於 70 GB，且輸入已完成。所有新本機產物均在 CL250 目錄，241 新寫入均在 `formal_v1/`。訓練目錄僅讀取。

## 附錄　三支 CL196 副本完整差異

```diff
--- cl196_womd_probe_stage0\convert_shards_stage0.py
+++ cl250_womd_eval_ledger_forward\convert_shards_cl250.py
@@ -20,8 +20,9 @@
 from scenarionet.converter.waymo.utils import preprocess_waymo_scenarios, convert_waymo_scenario
 from metadrive.scenario import ScenarioDescription as SD
 
-ROOT = Path('/mnt/evo/thsxw/womd_probe')
-SHARDS = [4,11,27,28,30,46,50,51,54,82,86,92,102,104,114,115,116,121,140,147]
+ROOT = Path('/mnt/evo/thsxw/womd_eval/formal_v1')
+RAW = ROOT.parent / 'raw/validation'
+SHARDS = [0,3,5,16,19,26,40,49,53,57,71,74,78,81,98,124,128,133,135,143]
 STATE_FIELDS = {'position','length','width','height','heading','velocity','valid'}
 
 def sha(path):
@@ -31,7 +32,7 @@
     return h.hexdigest()
 
 def convert_shard(number):
-    raw=ROOT/'raw/validation'/('uncompressed_scenario_validation_validation.tfrecord-%05d-of-00150'%number)
+    raw=RAW/('validation.tfrecord-%05d-of-00150'%number)
     out=ROOT/'converted'/('%05d'%number)
     out.mkdir(parents=True, exist_ok=False)
     started=time.monotonic()
@@ -51,10 +52,8 @@
                 sdc_id=str(sdc.id)
                 identity=dict(scenario_id=sid,sdc_id=sdc_id,sdc_type=int(sdc.object_type),
                     timestamps=len(scenario.timestamps_seconds),
-                    duration_seconds=(scenario.timestamps_seconds[-1]-scenario.timestamps_seconds[0]) if len(scenario.timestamps_seconds)>1 else None,
                     track_ids=ids,track_id_counts=dict(id_counts),
                     sdc_current_valid=(len(sdc.states)>20 and bool(sdc.states[20].valid)),
-                    sdc_score_valid=(len(sdc.states)>50 and all(s.valid for s in sdc.states[21:51])),
                     sdc_history_valid_count=sum(s.valid for s in sdc.states[:21]))
                 if len(id_counts)!=len(ids):
                     raise ValueError('duplicate_raw_track_ids_conversion_would_overwrite')
@@ -103,7 +102,7 @@
     tf.config.set_visible_devices([], 'GPU')
     assert not tf.config.list_physical_devices('GPU')
     if args.batch=='rest':
-        first=json.loads((ROOT/'converted/00004/conversion_stats.json').read_text())
+        first=json.loads((ROOT/'converted'/('%05d'%SHARDS[0])/'conversion_stats.json').read_text())
         assert not first['stop'] and first['converted']>0
     for number in SHARDS[:1] if args.batch=='first' else SHARDS[1:]:
         convert_shard(number)
--- cl196_womd_probe_stage0\window_candidates_stage0_v2.py
+++ cl250_womd_eval_ledger_forward\window_candidates_cl250.py
@@ -3,7 +3,9 @@
 No model imports, no postprocess difficulty, and no future coordinate analysis.
 Run with the already existing UniTraj Python, read-only, CPU only.
 """
+import atexit
 import collections
+import datetime
 import copy
 import hashlib
 import importlib
@@ -17,7 +19,7 @@
 
 os.environ['CUDA_VISIBLE_DEVICES']=''
 os.environ['PYTHONDONTWRITEBYTECODE']='1'
-ROOT=Path('/mnt/evo/thsxw/womd_probe')
+ROOT=Path('/mnt/evo/thsxw/womd_eval/formal_v1')
 UR=Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
 sys.path.insert(0,str(UR))
 # CL133's established read-only source path supplies MetaDrive to this runtime.
@@ -96,7 +98,41 @@
             sorting_distance=float(distance[index]),history_valid_frames=int(masks[index].sum())))
     return objects,kept_ids,order,relative,masks
 
+_deserialized_scenarios = 0
+
+
+def record_input_access(file_set):
+    def append(kind, **counts):
+        row = dict(kind=kind, time=datetime.datetime.now().astimezone().isoformat(),
+                   pid=os.getpid(), file_set=file_set,
+                   purpose='生成输入；反序列化后立即清除未来帧', **counts)
+        with (ROOT/'INPUT_PROCESS_ACCESS.jsonl').open('a', encoding='utf-8') as log:
+            log.write(json.dumps(row, ensure_ascii=False)+'\n')
+            log.flush()
+            os.fsync(log.fileno())
+
+    append('start')
+    atexit.register(lambda: append('end', deserialized_scenarios=_deserialized_scenarios))
+
+
+def load_scene(path):
+    global _deserialized_scenarios
+    with open(path, 'rb') as stream:
+        scenario = pickle.load(stream)
+        _deserialized_scenarios += 1
+        for track in scenario['tracks'].values():
+            for state in track['state'].values():
+                state[21:] = 0
+        for signal in scenario['dynamic_map_states'].values():
+            for key, state in signal['state'].items():
+                signal['state'][key] = state[:21]
+        timestamps = scenario['metadata']['ts']
+        timestamps[21:] = [0] * max(0, len(timestamps) - 21)
+    return scenario
+
+
 def main():
+    record_input_access(str(ROOT/'converted/*/raw_identity.jsonl') + ' referenced converted_file (superset)')
     out=ROOT/'stage0'
     out.mkdir(exist_ok=False)
     conf=OmegaConf.load(UR/'unitraj/configs/config.yaml')
@@ -124,7 +160,6 @@
                 raise RuntimeError('STOP: duplicate scenario ID across fixed shards')
             seen.add(row['scenario_id'])
             if not row['sdc_current_valid']: exclusions['sdc_invalid_frame20']+=1;continue
-            if not row['sdc_score_valid']: exclusions['sdc_invalid_or_missing_frames21_50']+=1;continue
             if row['sdc_type']!=1: raise RuntimeError('STOP: SDC type is not VEHICLE; cannot assume native type configuration')
             identities.append(row)
     assert len(identities)>=200
@@ -134,24 +169,17 @@
     checked=[]
     with (out/'windows.jsonl').open('x') as windows:
         for index,identity in enumerate(identities):
-            with open(identity['converted_file'],'rb') as f: scenario=pickle.load(f)
+            scenario=load_scene(identity['converted_file'])
             assert scenario['metadata']['sdc_id']==identity['sdc_id']
             assert list(scenario['tracks'])==identity['track_ids']
             objects,kept_ids,order,relative,masks=get_candidates(scenario)
             n=len(objects)
             n_hist[n]+=1
             for k in trunc: trunc[k][max(n-k,0)]+=1
-            row=dict(scenario_id=identity['scenario_id'],sdc_id=identity['sdc_id'],N=n,
+            row=dict(scenario_id=identity['scenario_id'],superset_index=index,sdc_id=identity['sdc_id'],N=n,
                 context_occupancy=min(n,14),L=max(n-14,0),context=objects[:14],outside=objects[14:])
             windows.write(json.dumps(row)+'\n')
             if index in sample:
-                # Replace future coordinates, dimensions, velocity, heading and masks with zero.
-                # The real eligibility check has already used only raw SDC valid bits.
-                for track in scenario['tracks'].values():
-                    for state in track['state'].values(): state[21:]=0
-                for signal in scenario['dynamic_map_states'].values():
-                    for key,state in signal['state'].items():
-                        signal['state'][key]=state[:21]
                 internal=dataset.preprocess(scenario)
                 outputs=dataset.process(internal)
                 assert len(outputs)==1
--- cl196_womd_probe_stage0\verify_native_tensors_stage0.py
+++ cl250_womd_eval_ledger_forward\verify_native_tensors_cl250.py
@@ -1,9 +1,9 @@
 """Finish the same fixed 200-window check through native collate_fn torch tensors."""
 import json
-import pickle
-from pathlib import Path
-from window_candidates_stage0_v2 import ROOT,UR,Stage0Dataset,get_candidates,OmegaConf,np,torch
+from window_candidates_cl250 import (ROOT,UR,Stage0Dataset,get_candidates,OmegaConf,np,torch,
+                                    load_scene,record_input_access)
 
+record_input_access(str(ROOT/'converted/*/raw_identity.jsonl') + ' referenced converted_file (200-window sample)')
 sample=json.loads((ROOT/'stage0/crosscheck_200.json').read_text())
 assert len(sample)==200 and all(r['match'] for r in sample)
 sample_ids={r['scenario_id'] for r in sample}
@@ -29,12 +29,8 @@
 details=[]
 for item in sample:
     sid=item['scenario_id']
-    with open(paths[sid],'rb') as f: scenario=pickle.load(f)
+    scenario=load_scene(paths[sid])
     objects,kept_ids,order,relative,masks=get_candidates(scenario)
-    for track in scenario['tracks'].values():
-        for state in track['state'].values(): state[21:]=0
-    for signal in scenario['dynamic_map_states'].values():
-        for key,state in signal['state'].items(): signal['state'][key]=state[:21]
     outputs=dataset.process(dataset.preprocess(scenario))
     native=dataset.collate_fn(outputs)['input_dict']
     ids=[kept_ids[j] for j in dataset.actual_sort[:15]]
```
