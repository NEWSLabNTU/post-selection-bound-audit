# 本机静态调用契约原文

范围：只读 D v0.48 已取回 sources、CL v0.50 package，以及 E v0.10 SOURCE_REVIEW。没有 import 原生库、没有执行 SDK/预处理/forward，没有下载上游版本。下列源码 hash 与 CL50 plan 登记相同；外部服务器现状未查询。

## 已知调用与明确缺项

- BaseDataset.load_data 按 data_path 的 cnt 取 config['starting_frame'][cnt]；之后 preprocess 使用 self.starting_frame。真实构造器调用 load_data。
- CL50 SceneView 用 __new__ 绕过构造器，直接赋 self.starting_frame=int(config['starting_frame'][0])。CL50 两份冻结 read_config 的 starting_frame 均为整数 0。以下原文并列，不修改，也未执行验证。
- 原生 collate_fn 对能 stack 的项执行 np.stack→torch.from_numpy，异常时保留列表；center_objects_type 另转回 numpy。比较器捕获的正是该返回 batch；不是所有字段都为 tensor。
- BaseModel.training_step/validation_step/predict 在本类方法内直接把收到的 batch 传给 forward。两模型 forward 内有 gather/transpose/cat 等输入组装，属于 forward 内部；本轮只引用原文，不搬出实现。
- 在本次列出的 BaseModel、AutoBot、Wayformer 文件中没有 test_step、transfer_batch_to_device、on_before_batch_transfer 或 on_after_batch_transfer 的定义。这不等于 Lightning 不做设备/精度变换。
- 已知 D48 sources 只包含 datasets/models 及辅助源码；CL50 package 是比较调用方；E v0.10 SOURCE_REVIEW 是读取补丁登记，不是 Trainer 源码。未找到与已部署版本精确绑定的训练/validation/test 顶层调用脚本、DataLoader/Trainer配置、安装的 pytorch_lightning precision/strategy/batch-transfer 实现。因此 collate 到 Lightning step 之前的设备/类型/精度/结构处理、实际 test 调用链均未知。不得据此认定“无任何变换”，也不因没有运行 forward 就裁定捕获点正确或错误。

## 原文摘录

### D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py

字节：52269；SHA256：c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3

```text
28:     def __init__(self, config=None, is_validation=False):
29:         if is_validation:
30:             self.data_path = config['val_data_path']
31:         else:
32:             self.data_path = config['train_data_path']
33:         self.is_validation = is_validation
34:         self.config = config
35:         self.data_loaded_memory = []
36:         self.file_cache = {}
37:         self.load_data()
38: 
39:     def load_data(self):
40:         self.data_loaded = {}
41:         if self.is_validation:
42:             print('Loading validation data...')
43:         else:
44:             print('Loading training data...')
45: 
46:         for cnt, data_path in enumerate(self.data_path):
47:             phase, dataset_name = data_path.split('/')[-2],data_path.split('/')[-1]
48:             self.cache_path = os.path.join(self.config['cache_path'], dataset_name, phase)
49: 
50:             data_usage_this_dataset = self.config['max_data_num'][cnt]
51:             self.starting_frame = self.config['starting_frame'][cnt]
52:             if self.config['use_cache'] or is_ddp():
155: 
156:         traffic_lights = scenario['dynamic_map_states']
157:         tracks = scenario['tracks']
158:         map_feat = scenario['map_features']
159: 
160:         past_length = self.config['past_len']
161:         future_length = self.config['future_len']
162:         total_steps = past_length + future_length
163:         starting_fame = self.starting_frame
164:         ending_fame = starting_fame + total_steps
165:         trajectory_sample_interval = self.config['trajectory_sample_interval']
166:         frequency_mask = generate_mask(past_length - 1, total_steps, trajectory_sample_interval)
167: 
168:         track_infos = {
169:             'object_id': [],  # {0: unset, 1: vehicle, 2: pedestrian, 3: cyclist, 4: others}
472:     def collate_fn(self, data_list):
473:         batch_list = []
474:         for batch in data_list:
475:             batch_list.append(batch)
476: 
477:         batch_size = len(batch_list)
478:         key_to_list = {}
479:         for key in batch_list[0].keys():
480:             key_to_list[key] = [batch_list[bs_idx][key] for bs_idx in range(batch_size)]
481: 
482:         input_dict = {}
483:         for key, val_list in key_to_list.items():
484:             # if val_list is str:
485:             try:
486:                 input_dict[key] = torch.from_numpy(np.stack(val_list, axis=0))
487:             except:
488:                 input_dict[key] = val_list
489: 
490:         input_dict['center_objects_type'] = input_dict['center_objects_type'].numpy()
491: 
492:         batch_dict = {'batch_size': batch_size, 'input_dict': input_dict, 'batch_sample_count': batch_size}
493:         return batch_dict
494: 
495:     def __len__(self):
496:         return len(self.data_loaded_keys)
497: 
498:     @lru_cache(maxsize=None)
499:     def _get_file(self, file_path):
500:         return h5py.File(file_path, 'r')
501: 
502:     def __getitem__(self, idx):
503:         file_key = self.data_loaded_keys[idx]
504:         file_info = self.data_loaded[file_key]
505:         file_path = file_info['h5_path']
506: 
507:         if file_path not in self.file_cache:
508:             self.file_cache[file_path] = self._get_file(file_path)
509: 
510:         group = self.file_cache[file_path][file_key]
511:         record = {k: group[k][()].decode('utf-8') if group[k].dtype.type == np.bytes_ else group[k][()] for k in group.keys()}
512: 
513:         return record
```

### D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\autobot_dataset.py

字节：182；SHA256：620f04d3a80dbb66d6c17bd49f2ec09a80d3c735a2034c20392e14e7b8084a41

```text
1: from .base_dataset import BaseDataset
2: 
3: 
4: class AutoBotDataset(BaseDataset):
5: 
6:     def __init__(self, config=None, is_validation=False):
7:         super().__init__(config, is_validation)
```

### D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\wayformer_dataset.py

字节：184；SHA256：d2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490

```text
1: from .base_dataset import BaseDataset
2: 
3: 
4: class WayformerDataset(BaseDataset):
5: 
6:     def __init__(self, config=None, is_validation=False):
7:         super().__init__(config, is_validation)
```

### D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_48_streaming_feasibility\sources\unitraj\models\base_model\base_model.py

字节：24146；SHA256：86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65

```text
1: import json
2: 
3: import numpy as np
4: import pytorch_lightning as pl
5: import torch
6: import wandb
7: 
8: import unitraj.datasets.common_utils as common_utils
9: import unitraj.utils.visualization as visualization
10: 
11: 
12: class BaseModel(pl.LightningModule):
13: 
14:     def __init__(self, config):
15:         super().__init__()
16:         self.config = config
39:     def forward(self, batch):
40:         """
41:         Forward pass for the model
42:         :param batch: input batch
43:         :return: prediction: {
44:                 'predicted_probability': (batch_size,modes)),
45:                 'predicted_trajectory': (batch_size,modes, future_len, 2)
46:                 }
47:                 loss (with gradient)
48:         """
49:         raise NotImplementedError
50: 
51:     def training_step(self, batch, batch_idx):
52:         prediction, loss = self.forward(batch)
53:         self.log_info(batch, batch_idx, prediction, status='train')
54:         return loss
55: 
56:     def validation_step(self, batch, batch_idx):
57:         prediction, loss = self.forward(batch)
58:         self.compute_official_evaluation(batch, prediction)
59:         self.log_info(batch, batch_idx, prediction, status='val')
60:         return loss
61: 
62:     def predict(self, batch):
63:         prediction, loss = self.forward(batch)
64:         return prediction
```

### D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_48_streaming_feasibility\sources\unitraj\models\autobot\autobot.py

字节：24180；SHA256：ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431

```text
352:     def forward(self, batch):
353:         model_input = {}
354:         inputs = batch['input_dict']
355:         agents_in, agents_mask, roads = inputs['obj_trajs'], inputs['obj_trajs_mask'], inputs['map_polylines']
356:         ego_in = torch.gather(agents_in, 1, inputs['track_index_to_predict'].view(-1, 1, 1, 1).repeat(1, 1,
357:                                                                                                       *agents_in.shape[
358:                                                                                                        -2:])).squeeze(1)
359:         ego_mask = torch.gather(agents_mask, 1, inputs['track_index_to_predict'].view(-1, 1, 1).repeat(1, 1,
360:                                                                                                        agents_mask.shape[
361:                                                                                                            -1])).squeeze(
362:             1)
363:         agents_in = torch.cat([agents_in[..., :2], agents_mask.unsqueeze(-1)], dim=-1)
364:         agents_in = agents_in.transpose(1, 2)
365:         ego_in = torch.cat([ego_in[..., :2], ego_mask.unsqueeze(-1)], dim=-1)
366:         roads = torch.cat([inputs['map_polylines'][..., :2], inputs['map_polylines_mask'].unsqueeze(-1)], dim=-1)
367:         model_input['ego_in'] = ego_in
368:         model_input['agents_in'] = agents_in
369:         model_input['roads'] = roads
370:         output = self._forward(model_input)
371:         loss = self.get_loss(batch, output)
372:         # if self.training:
373:         #     loss = self.get_loss(batch, output)
374:         # else:
375:         #     loss = 0
376: 
377:         return output, loss
378: 
```

### D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_48_streaming_feasibility\sources\unitraj\models\wayformer\wayformer.py

字节：12986；SHA256：98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873

```text
160:     def forward(self, batch):
161:         model_input = {}
162:         inputs = batch['input_dict']
163:         agents_in, agents_mask, roads = inputs['obj_trajs'], inputs['obj_trajs_mask'], inputs['map_polylines']
164:         ego_in = torch.gather(agents_in, 1, inputs['track_index_to_predict'].view(-1, 1, 1, 1).repeat(1, 1,
165:                                                                                                       *agents_in.shape[
166:                                                                                                        -2:])).squeeze(1)
167:         ego_mask = torch.gather(agents_mask, 1, inputs['track_index_to_predict'].view(-1, 1, 1).repeat(1, 1,
168:                                                                                                        agents_mask.shape[
169:                                                                                                            -1])).squeeze(
170:             1)
171:         agents_in = torch.cat([agents_in, agents_mask.unsqueeze(-1)], dim=-1)
172:         agents_in = agents_in.transpose(1, 2)
173:         ego_in = torch.cat([ego_in, ego_mask.unsqueeze(-1)], dim=-1)
174:         roads = torch.cat([inputs['map_polylines'], inputs['map_polylines_mask'].unsqueeze(-1)], dim=-1)
175:         model_input['ego_in'] = ego_in
176:         model_input['agents_in'] = agents_in
177:         model_input['roads'] = roads
178:         output = self._forward(model_input)
179: 
180:         ground_truth = torch.cat([inputs['center_gt_trajs'][..., :2], inputs['center_gt_trajs_mask'].unsqueeze(-1)],
181:                                  dim=-1)
182:         loss = self.criterion(output, ground_truth, inputs['center_gt_final_valid_idx'])
183:         output['dataset_name'] = inputs['dataset_name']
184:         output['predicted_probability'] = F.softmax(output['predicted_probability'], dim=-1)
185:         return output, loss
186: 
187:     def configure_optimizers(self):
188:         optimizer = optim.AdamW(self.parameters(), lr=self.config['learning_rate'], eps=0.0001)
```

### D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_CL_v0_50_memory_compare_resume\package\native_memory.py

字节：5416；SHA256：941865b690cb28dc5f13fac4ad35d39b5e69faef87426d6e8c1bd7fe0b9cb41a

```text
53: class SceneView:
54:     def __init__(self,model,config,scene_path,scenario_id):
55:         self.buffer=BoundedBuffer();self.handle=None
56:         cls={'autobot':AutoBotDataset,'wayformer':WayformerDataset}[model]
57:         self.dataset=cls.__new__(cls)
58:         ds=self.dataset;ds.config=OmegaConf.create(config);ds.is_validation=False
59:         ds.starting_frame=int(config['starting_frame'][0]);ds.file_cache={};ds.data_loaded_memory=[]
60:         ds.cache_path='__memory_native_cache__'
61:         self.h5_path=os.path.join(ds.cache_path,'0.h5')
62:         p=Path(scene_path)
63:         chunk=pickle.dumps((str(p.parent),{p.name:'.'},[p.name],'nuplan_v1.1'),protocol=pickle.HIGHEST_PROTOCOL)
64:         old_open=native.__dict__.get('open',None);old_h5=native.h5py
93:         if not self.files: raise RuntimeError('native preprocessing returned no targets')
94:         self.buffer.seek(0);self.handle=REAL_H5(self.buffer,'r',driver='fileobj')
95:         ds.file_cache[self.h5_path]=self.handle
96:         ds.data_loaded=self.files;ds.data_loaded_keys=list(self.files)
97:         self.index={};self.native_order=[];self.key_orders={}
98:         for i,key in enumerate(ds.data_loaded_keys):
99:             record=ds[i]
100:             sid,tid=record['scenario_id'],record['center_objects_id']
101:             if not isinstance(sid,str) or not isinstance(tid,str) or sid!=scenario_id:
102:                 raise RuntimeError('native internal scenario/target identity mismatch')
103:             if tid in self.index: raise RuntimeError('duplicate native target identity')
104:             self.index[tid]=i;self.native_order.append(tid);self.key_orders[tid]=list(self.handle[key].keys())
105:         self.filter_calls=filter_calls
106:     def get(self,tid):
107:         rec=self.dataset[self.index[tid]]
108:         return rec,self.dataset.collate_fn([rec])
109:     def close(self):
110:         if self.handle is not None:self.handle.close()
111:         self.dataset.file_cache.clear();self.buffer.close()
```

### D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_CL_v0_50_memory_compare_resume\package\compare_worker.py

字节：13900；SHA256：b1f95026118e0b3909b222b8be9bb18b06999277b8bf42bcbb9d4943dd68d25c

```text
123:                 for pair in pairs:
124:                     if time.monotonic()-req['worker_monotonic_origin']>3600:raise RuntimeError('internal deadline reached between scenes')
125:                     # Fail if trusted source bytes changed since the structure diagnosis.
126:                     for side in ('old','new'):assert sha(pair[side]['path'])==pair[side]['sha256']
127:                     scene_diff=False
128:                     for model in ('autobot','wayformer'):
129:                         config=json.loads((PKG/(model+'_read_config.json')).read_text())
130:                         assert config['load_data_workers']==1 and not config['remove_outliers']
131:                         views=[];t0=time.monotonic();batch_seconds=0
132:                         try:
133:                             for side in ('old','new'):
134:                                 view=SceneView(model,config,pair[side]['path'],pair['scenario_id']);views.append(view)
135:                                 if set(view.index)!=set(pair['targets']) or len(view.index)!=len(pair['targets']):raise RuntimeError('A target identity closure failure')
144:                             # Frozen A identity order defines identical batches of one, not tensor-slot alignment.
145:                             for tid in pair['targets']:
146:                                 bt=time.monotonic();lr,lb=left.get(tid);rr,rb=right.get(tid)
147:                                 dr=compare(lr,rr);db=compare(lb,rb);batch_seconds+=time.monotonic()-bt
148:                                 diff=bool(dr or db);scene_diff|=diff;counts[model]+=1
149:                                 events.write(json.dumps({'kind':'target','model':model,'identity':pair['identity']+[tid],
150:                                     'scenario_id':pair['scenario_id'],'batch_size':1,'old_batch_position':0,'new_batch_position':0,
151:                                     'old_native_target_index':left.index[tid],'new_native_target_index':right.index[tid],
152:                                     'hdf5_keys':[left.key_orders[tid],right.key_orders[tid]],'getitem_differences':dr,
153:                                     'collate_differences':db,'equal':not diff},default=lambda x:int(x) if isinstance(x,np.integer) else str(x))+'\n')
154:                             events.flush();summary.append({'model':model,'identity':pair['identity'],'targets':len(pair['targets']),
155:                                 'preprocess_seconds':[v.seconds for v in views],'getitem_collate_compare_seconds':batch_seconds,'total_seconds':time.monotonic()-t0})
156:                         finally:
157:                             for view in views:view.close()
158:                         shape_check()
159:                     if scene_diff:
160:                         different=True;break  # complete both configurations for this scene; branch 3, no recovery.
161:                 result.update(status='DIFFERENCES_BRANCH_3' if different else 'EXACT_MATCH_ALL',target_pairs=counts,
162:                     expected_target_pairs_per_model=1463,expected_scene_pairs=151,scene_pairs_completed=len(summary)//2,
163:                     h5_buffer_peak_per_side=bufferpeak,h5_buffer_peak_paired=pairedpeak,timing=summary,
164:                     acceptance_released=False if different else True,
165:                     scope='151 pairs only if fully reached; native getitem/collate batch=1, no load_data/Pool/model internal/forward')
```

## 配置原文

CL50 package/autobot_read_config.json：SHA256 c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103。
CL50 package/wayformer_read_config.json：SHA256 48b71851d765b871d8501a55a8fd345ae85f3013861add3c2dd0fda6e75d1a97。
两份均含 `"starting_frame": 0`，load_data_workers=1，remove_outliers=false；分别 max_num_agents=15/32、max_num_roads=256/384、max_points_per_lane=20/30。

## 比较核心不变

CL50 exact_inputs.py SHA a57ce01327af32ee964603c24024d223e7011a94a56a8b31ed050cb79a6fa63e；pairs.json SHA 4257fc06a7eeabd2d42f75abd4c1227bd5b07c2d4dcbcbeac1d24a4364362d31。仅保存这些现有内容绑定，不筛选目标、重排槽位或运行并集。

