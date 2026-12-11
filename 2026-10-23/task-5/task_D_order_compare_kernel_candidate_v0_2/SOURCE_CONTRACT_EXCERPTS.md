## D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py
SHA256 c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3

```text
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
53:                 file_list = self.get_data_list(data_usage_this_dataset)
54:             else:
55:                 if os.path.exists(self.cache_path) and self.config.get('overwrite_cache', False) is False:
56:                     print('Warning: cache path {} already exists, skip '.format(self.cache_path))
57:                     file_list = self.get_data_list(data_usage_this_dataset)
58:                 else:
59: 
60:                     _, summary_list, mapping = read_dataset_summary(data_path)
61: 
62:                     if os.path.exists(self.cache_path):
63:                         shutil.rmtree(self.cache_path)
64:                     os.makedirs(self.cache_path, exist_ok=True)
65:                     process_num = int(self.config.get('load_data_workers', 0))
```

```text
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
170:             'object_type': [],
171:             'trajs': []
172:         }
173: 
174:         for k, v in tracks.items():
175: 
176:             state = v['state']
177:             for key, value in state.items():
178:                 if len(value.shape) == 1:
179:                     state[key] = np.expand_dims(value, axis=-1)
180:             all_state = [state['position'], state['length'], state['width'], state['height'], state['heading'],
```

```text
470:         return output
471: 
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
514: 
515:     def close_files(self):
```

## D:\Codex\NewsLab RTX5090\数据集\research_execution_2026-10-23\task_D_v0_48_streaming_feasibility\sources\unitraj\models\base_model\base_model.py
SHA256 86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65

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
17: 
18:         self.pred_dicts = []
19: 
20:         if config.get('eval_nuscenes', False):
21:             self.init_nuscenes()
22: 
23:     def init_nuscenes(self):
24:         if self.config.get('eval_nuscenes', False):
25:             from nuscenes import NuScenes
26: 
27:             from nuscenes.eval.prediction.config import PredictionConfig
28: 
29:             from nuscenes.prediction import PredictHelper
30:             nusc = NuScenes(version='v1.0-trainval', dataroot=self.config['nuscenes_dataroot'])
31: 
32:             # Prediction helper and configs:
33:             self.helper = PredictHelper(nusc)
34: 
35:             with open('models/base_model/nuscenes_config.json', 'r') as f:
36:                 pred_config = json.load(f)
37:             self.pred_config5 = PredictionConfig.deserialize(pred_config, self.helper)
38: 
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
65: 
66: 
67:     def on_validation_epoch_end(self):
68:         if self.config.get('eval_waymo', False):
69:             metric_results, result_format_str = self.compute_metrics_waymo(self.pred_dicts)
70:             print(metric_results)
71:             print(result_format_str)
72: 
73:         elif self.config.get('eval_nuscenes', False):
74:             import os
75:             os.makedirs('submission', exist_ok=True)
```

## Missing exact consumer path
Known source directory inventory is SOURCE_BINDINGS.json. No matching project Trainer/DataLoader entry or deployed Lightning distribution sources are present in that bound set. Exact package/version is UNKNOWN; no upstream substitute was used.
Required existing material: actual entry/config (accelerator, devices, precision, DataLoader settings); matching installed Lightning loop/strategy/precision/batch-transfer hooks before step/forward. Filenames cannot be invented until distribution/version is known.
BaseModel direct self.forward(batch) is not proof of intervening identity transfer. Dataset capture therefore remains below requested final endpoint.
