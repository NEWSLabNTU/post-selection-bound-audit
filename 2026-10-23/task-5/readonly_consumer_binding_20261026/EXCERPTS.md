## Repository training entry (template; no frozen training plan)
Source: /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/train.py
SHA256: 0deb418f88847c1cddd04e630124f66c94b258787a1009842f6a2ff8d2fa03e3
Lines: 1-72
```text
1: import pytorch_lightning as pl
2: import torch
3: 
4: torch.set_float32_matmul_precision('medium')
5: from pytorch_lightning.loggers import WandbLogger
6: from torch.utils.data import DataLoader
7: from models import build_model
8: from datasets import build_dataset
9: from utils.utils import set_seed, find_latest_checkpoint
10: from pytorch_lightning.callbacks import ModelCheckpoint  # Import ModelCheckpoint
11: import hydra
12: from omegaconf import OmegaConf
13: import os
14: 
15: 
16: @hydra.main(version_base=None, config_path="configs", config_name="config")
17: def train(cfg):
18:     set_seed(cfg.seed)
19:     OmegaConf.set_struct(cfg, False)  # Open the struct
20:     cfg = OmegaConf.merge(cfg, cfg.method)
21: 
22:     model = build_model(cfg)
23: 
24:     train_set = build_dataset(cfg)
25:     val_set = build_dataset(cfg, val=True)
26: 
27:     train_batch_size = max(cfg.method['train_batch_size'] // len(cfg.devices),  1)
28:     eval_batch_size = max(cfg.method['eval_batch_size'] // len(cfg.devices), 1)
29: 
30:     call_backs = []
31: 
32:     checkpoint_callback = ModelCheckpoint(
33:         monitor='val/brier_fde',  # Replace with your validation metric
34:         filename='{epoch}-{val/brier_fde:.2f}',
35:         save_top_k=1,
36:         mode='min',  # 'min' for loss/error, 'max' for accuracy
37:         dirpath=f'./unitraj_ckpt/{cfg.exp_name}'
38:     )
39: 
40:     call_backs.append(checkpoint_callback)
41: 
42:     train_loader = DataLoader(
43:         train_set, batch_size=train_batch_size, num_workers=cfg.load_num_workers, drop_last=False,
44:         collate_fn=train_set.collate_fn)
45: 
46:     val_loader = DataLoader(
47:         val_set, batch_size=eval_batch_size, num_workers=cfg.load_num_workers, shuffle=False, drop_last=False,
48:         collate_fn=train_set.collate_fn)
49: 
50:     trainer = pl.Trainer(
51:         max_epochs=cfg.method.max_epochs,
52:         logger=None if cfg.debug else WandbLogger(project="unitraj", name=cfg.exp_name, id=cfg.exp_name),
53:         devices=1 if cfg.debug else cfg.devices,
54:         gradient_clip_val=cfg.method.grad_clip_norm,
55:         # accumulate_grad_batches=cfg.method.Trainer.accumulate_grad_batches,
56:         accelerator="cpu" if cfg.debug else "gpu",
57:         profiler="simple",
58:         strategy="auto" if cfg.debug else "ddp",
59:         callbacks=call_backs
60:     )
61: 
62:     # automatically resume training
63:     if cfg.ckpt_path is None and not cfg.debug:
64:         # Pattern to match all .ckpt files in the base_path recursively
65:         search_pattern = os.path.join('./unitraj', cfg.exp_name, '**', '*.ckpt')
66:         cfg.ckpt_path = find_latest_checkpoint(search_pattern)
67: 
68:     trainer.fit(model=model, train_dataloaders=train_loader, val_dataloaders=val_loader, ckpt_path=cfg.ckpt_path)
69: 
70: 
71: if __name__ == '__main__':
72:     train()
```

## Repository configuration config.yaml
Source: /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/config.yaml
SHA256: d26a1f3fa61130ccc8af1c6e69730dea730ad329347257bc06dc4325cbbb6b2b
Lines: 1-34
```text
1: # exp setting
2: exp_name: 'test' # name that will be used in wandb
3: ckpt_path: null # checkpoint path, used for evaluation
4: seed: 42 # random seed
5: debug: True # debug mode, will use cpu only
6: devices: [ 0 ] # gpu ids
7: 
8: # data related
9: load_num_workers: 0 # number of workers for loading data
10: train_data_path: [ "data_samples/nuscenes" ] # list of paths to the training data
11: val_data_path: [ "data_samples/nuscenes" ] # list of paths to the validation data
12: cache_path: "./cache"
13: max_data_num: [ null ] # maximum number of data for each training dataset, null means all data
14: starting_frame: [ 0 ] # history trajectory starts at this frame for each training dataset
15: past_len: 21 # history trajectory length, 2.1s
16: future_len: 60 # future trajectory length, 6s
17: object_type: [ 'VEHICLE' ]#, 'PEDESTRIAN', 'CYCLIST'] # object types included in the training set
18: line_type: [ 'lane','stop_sign','road_edge','road_line','crosswalk','speed_bump' ] # line type to be considered in the input
19: masked_attributes: [ 'z_axis', 'size' ] # attributes to be masked in the input
20: trajectory_sample_interval: 1 # sample interval for the trajectory
21: only_train_on_ego: False # only train on AV
22: center_offset_of_map: [ 30.0, 0.0 ] # center offset of the map
23: use_cache: False # use cache for data loading
24: overwrite_cache: False # overwrite existing cache
25: store_data_in_memory: False # store data in memory
26: 
27: # official evaluation
28: nuscenes_dataroot: '/mnt/nas3_rcp_enac_u0900_vita_scratch/datasets/Prediction-Dataset/nuscenes/nuscenes_root'
29: eval_nuscenes: False # whether to evaluate with nuscenes evaluation tool
30: eval_waymo: False # whether to evaluate with waymo evaluation tool
31: eval_argoverse2: False # whether to evaluate with argoverse evaluation tool
32: 
33: defaults:
34:   - method: autobot
```

## Repository configuration method/autobot.yaml
Source: /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/method/autobot.yaml
SHA256: df0d98e9554f4d3b0e923e6f021397a6b6c774e47edfef389af3abd074b4ad82
Lines: 1-36
```text
1: # common
2: model_name: autobot
3: num_modes: 6
4: hidden_size: 128
5: num_encoder_layers: 2
6: num_decoder_layers: 2
7: tx_hidden_size: 384
8: tx_num_heads: 16
9: dropout: 0.1
10: entropy_weight: 40.0
11: kl_weight: 20.0
12: use_FDEADE_aux_loss: True
13: 
14: # train
15: max_epochs: 100 #150 #40
16: learning_rate: 0.00075 # 0.00075 # 1e-3 for lanegcn
17: learning_rate_sched: [ 10, 20, 30, 40, 50 ]
18: optimizer: Adam #According to PyTorch naming
19: scheduler: multistep # plateau, multistep
20: ewc_lambda: 2000
21: train_batch_size: 128 #32 #128
22: eval_batch_size: 256 #32 #128
23: grad_clip_norm: 5
24: 
25: # data related
26: max_num_agents: 15
27: map_range: 100
28: max_num_roads: 256
29: max_points_per_lane: 20 # will be overwritten if manually_split_lane is True
30: # lane split related params
31: manually_split_lane: False # if True, lanes will be split with the same number of points and length, else, lanes will be split with the same number of points but varying length
32: point_sampled_interval: 1 # only used when manually_split_lane is True, the interval of points sampled from the original lane
33: num_points_each_polyline: 20 # only used when manually_split_lane is True, the number of points in each polyline
34: vector_break_dist_thresh: 1.0 # only used when manually_split_lane is True, the distance threshold to break the vector to split the lane
35: 
36: 
```

## Repository configuration method/wayformer.yaml
Source: /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/configs/method/wayformer.yaml
SHA256: eecbb0074d3f350124cc1a65ef099a9e240811d51b2cde0ca6538dd49d214392
Lines: 1-43
```text
1: # common
2: model_name: wayformer
3: 
4: # model
5: use_map_image: False
6: use_map_lanes: True
7: num_modes: 6
8: num_agent_feature: 39
9: num_map_feature: 29
10: hidden_size: 256
11: num_encoder_layers: 2
12: num_decoder_layers: 8
13: tx_hidden_size: 1024
14: tx_num_heads: 4
15: dropout: 0.1
16: entropy_weight: 40.0
17: kl_weight: 20.0
18: use_FDEADE_aux_loss: True
19: num_queries_dec: 64
20: num_queries_enc: 192
21: 
22: # train
23: max_epochs: 150 #150 #40
24: learning_rate: 0.0001 # 0.00075 # 1e-3 for lanegcn
25: learning_rate_sched: [ 10, 20, 30, 40, 50 ]
26: optimizer: AdamW #According to PyTorch naming
27: scheduler: multistep # plateau, multistep
28: ewc_lambda: 2000
29: grad_clip_norm: 5
30: train_batch_size: 128 #32 #128
31: eval_batch_size: 512 #32 #128
32: 
33: # data related
34: max_num_agents: 32
35: map_range: 100
36: max_num_roads: 384
37: max_points_per_lane: 30 # will be overwritten if manually_split_lane is True
38: manually_split_lane: False
39: # lane split related params
40: point_sampled_interval: 1
41: num_points_each_polyline: 20
42: vector_break_dist_thresh: 1.0
43: 
```

## Native starting_frame and directory iteration
Source: /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py
SHA256: c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3
Lines: 39-63
```text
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
```

## BaseDataset.collate_fn
Source: /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py
SHA256: c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3
Lines: 472-493
```text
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
```

## BaseDataset.__getitem__
Source: /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/datasets/base_dataset.py
SHA256: c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3
Lines: 502-513
```text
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

## BaseModel.training_step
Source: /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/base_model.py
SHA256: 86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65
Lines: 51-54
```text
51:     def training_step(self, batch, batch_idx):
52:         prediction, loss = self.forward(batch)
53:         self.log_info(batch, batch_idx, prediction, status='train')
54:         return loss
```

## BaseModel.validation_step
Source: /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/base_model.py
SHA256: 86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65
Lines: 56-60
```text
56:     def validation_step(self, batch, batch_idx):
57:         prediction, loss = self.forward(batch)
58:         self.compute_official_evaluation(batch, prediction)
59:         self.log_info(batch, batch_idx, prediction, status='val')
60:         return loss
```

## BaseModel.predict
Source: /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/base_model/base_model.py
SHA256: 86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65
Lines: 62-64
```text
62:     def predict(self, batch):
63:         prediction, loss = self.forward(batch)
64:         return prediction
```

## AutoBotEgo.forward
Source: /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/autobot/autobot.py
SHA256: ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431
Lines: 352-377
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
```

## Wayformer.forward
Source: /mnt/disk1/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch/unitraj/models/wayformer/wayformer.py
SHA256: 98c0ea8b7ce3e047e4cc6bfe225947e2e435fa9a3dbc4886e03eb0cdaf46f873
Lines: 160-185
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
```

## Training: fetched batch to precision/transfer/step dispatcher
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/loops/training_epoch_loop.py
SHA256: a423e9322af9d165fa4f44346d096616d80fde5da2e46404a4937c0429c4fe41
Lines: 302-355
```text
302:         # =====================================================================
303: 
304:         if using_dataloader_iter := isinstance(data_fetcher, _DataLoaderIterDataFetcher):
305:             dataloader_iter = next(data_fetcher)
306:             # hook's batch_idx and dataloader_idx arguments correctness cannot be guaranteed in this setting
307:             batch = data_fetcher._batch
308:             batch_idx = data_fetcher._batch_idx
309:         else:
310:             dataloader_iter = None
311:             batch, _, __ = next(data_fetcher)
312:             # TODO: we should instead use the batch_idx returned by the fetcher, however, that will require saving the
313:             # fetcher state so that the batch_idx is correct after restarting
314:             batch_idx = self.batch_idx + 1
315:         # Note: `is_last_batch` is not yet determined if data fetcher is a `_DataLoaderIterDataFetcher`
316:         self.batch_progress.is_last_batch = data_fetcher.done
317: 
318:         trainer = self.trainer
319:         if not using_dataloader_iter:
320:             batch = trainer.precision_plugin.convert_input(batch)
321:             batch = trainer.lightning_module._on_before_batch_transfer(batch, dataloader_idx=0)
322:             batch = call._call_strategy_hook(trainer, "batch_to_device", batch, dataloader_idx=0)
323: 
324:         self.batch_progress.increment_ready()
325:         trainer._logger_connector.on_batch_start(batch)
326: 
327:         batch_output: _BATCH_OUTPUTS_TYPE = None  # for mypy
328:         should_skip_rest_of_epoch = False
329: 
330:         if batch is None and not using_dataloader_iter:
331:             self._warning_cache.warn("train_dataloader yielded None. If this was on purpose, ignore this warning...")
332:         else:
333:             # hook
334:             call._call_callback_hooks(trainer, "on_train_batch_start", batch, batch_idx)
335:             response = call._call_lightning_module_hook(trainer, "on_train_batch_start", batch, batch_idx)
336:             call._call_strategy_hook(trainer, "on_train_batch_start", batch, batch_idx)
337:             should_skip_rest_of_epoch = response == -1
338:             # Signal this is the last batch for the current epoch
339:             if should_skip_rest_of_epoch:
340:                 self.batch_progress.increment_by(0, is_last_batch=True)
341:             else:
342:                 self.batch_progress.increment_started()
343: 
344:                 kwargs = (
345:                     self._build_kwargs(OrderedDict(), batch, batch_idx)
346:                     if not using_dataloader_iter
347:                     else OrderedDict(any=dataloader_iter)
348:                 )
349:                 with trainer.profiler.profile("run_training_batch"):
350:                     if trainer.lightning_module.automatic_optimization:
351:                         # in automatic optimization, there can only be one optimizer
352:                         batch_output = self.automatic_optimization.run(trainer.optimizers[0], batch_idx, kwargs)
353:                     else:
354:                         batch_output = self.manual_optimization.run(kwargs)
355: 
```

## Validation/test: precision/transfer/step dispatcher
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/loops/evaluation_loop.py
SHA256: 7be26d472ed4b159dd7ca58a6fe507f6d20a3db2d78a9827cddfb56852b40c79
Lines: 397-442
```text
397:         self, batch: Any, batch_idx: int, dataloader_idx: int, dataloader_iter: Optional[Iterator]
398:     ) -> None:
399:         """Runs the actual evaluation step together with all the necessary bookkeeping and the hooks tied to it.
400: 
401:         Args:
402:             batch: The current batch to run through the step.
403:             batch_idx: The index of the current batch.
404:             dataloader_idx: the index of the dataloader producing the current batch.
405:             dataloader_iter: The iterator if using this step flavor.
406: 
407:         """
408:         trainer = self.trainer
409:         data_fetcher = self._data_fetcher
410:         assert data_fetcher is not None
411: 
412:         if not (using_dataloader_iter := isinstance(data_fetcher, _DataLoaderIterDataFetcher)):
413:             batch = trainer.precision_plugin.convert_input(batch)
414:             batch = trainer.lightning_module._on_before_batch_transfer(batch, dataloader_idx=dataloader_idx)
415:             batch = call._call_strategy_hook(trainer, "batch_to_device", batch, dataloader_idx=dataloader_idx)
416: 
417:         # the `_step` methods don't take a batch_idx when `dataloader_iter` is used, but all other hooks still do,
418:         # so we need different kwargs
419:         hook_kwargs = self._build_kwargs(
420:             batch, batch_idx, dataloader_idx if self._is_sequential and self.num_dataloaders > 1 else None
421:         )
422: 
423:         self.batch_progress.increment_ready()
424: 
425:         trainer._logger_connector.on_batch_start(
426:             batch, dataloader_idx if self._is_sequential and self.num_dataloaders > 1 else None
427:         )
428: 
429:         hook_name = "on_test_batch_start" if trainer.testing else "on_validation_batch_start"
430:         call._call_callback_hooks(trainer, hook_name, *hook_kwargs.values())
431:         call._call_lightning_module_hook(trainer, hook_name, *hook_kwargs.values())
432: 
433:         self.batch_progress.increment_started()
434: 
435:         hook_name = "test_step" if trainer.testing else "validation_step"
436:         step_args = (
437:             self._build_step_args_from_hook_kwargs(hook_kwargs, hook_name)
438:             if not using_dataloader_iter
439:             else (dataloader_iter,)
440:         )
441:         output = call._call_strategy_hook(trainer, hook_name, *step_args)
442: 
```

## _DataFetcher.__next__
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/loops/fetchers.py
SHA256: c13c5a42d564fde68d08c45105112fb03c9366304c3111c446a9b5c9fc4be781
Lines: 57-70
```text
57:     def __next__(self) -> _ITERATOR_RETURN:
58:         assert self.iterator is not None
59:         self._start_profiler()
60:         try:
61:             batch = next(self.iterator)
62:         except StopIteration:
63:             self.done = True
64:             raise
65:         finally:
66:             self._stop_profiler()
67:         self.fetched += 1
68:         if self.length is not None:
69:             self.done = self.fetched >= self.length
70:         return batch
```

## _PrefetchDataFetcher.__next__
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/loops/fetchers.py
SHA256: c13c5a42d564fde68d08c45105112fb03c9366304c3111c446a9b5c9fc4be781
Lines: 121-138
```text
121:     def __next__(self) -> _ITERATOR_RETURN:
122:         if self.batches:
123:             # there are pre-fetched batches already from a previous `prefetching` call.
124:             # consume one
125:             batch = self.batches.pop(0)
126:             try:
127:                 # refill the consumed batch
128:                 self.batches.append(super().__next__())
129:             except StopIteration:
130:                 # no more batches to fetch. we are done only if all pre-fetched batches were returned
131:                 self.done = not self.batches
132:         elif not self.done:
133:             # this will run only when no pre-fetching was done.
134:             batch = super().__next__()
135:         else:
136:             # the iterator is empty
137:             raise StopIteration
138:         return batch
```

## _AutomaticOptimization._training_step
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/loops/optimization/automatic.py
SHA256: fcd2cf0569af834d86a2ef00771087722a5b02b850e92a38e70b628438828d1e
Lines: 307-329
```text
307:     def _training_step(self, kwargs: OrderedDict) -> ClosureResult:
308:         """Performs the actual train step with the tied hooks.
309: 
310:         Args:
311:             kwargs: the kwargs passed down to the hooks.
312: 
313:         Returns:
314:             A ``ClosureResult`` containing the training step output.
315: 
316:         """
317:         trainer = self.trainer
318: 
319:         training_step_output = call._call_strategy_hook(trainer, "training_step", *kwargs.values())
320:         self.trainer.strategy.post_training_step()  # unused hook - call anyway for backward compatibility
321: 
322:         if training_step_output is None and trainer.world_size > 1:
323:             raise RuntimeError(
324:                 "Skipping the `training_step` by returning None in distributed training is not supported."
325:                 " It is recommended that you rewrite your training logic to avoid having to skip the step in the first"
326:                 " place."
327:             )
328: 
329:         return self.output_result_cls.from_training_step_output(training_step_output, trainer.accumulate_grad_batches)
```

## _ManualOptimization.advance
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/loops/optimization/manual.py
SHA256: 3ca07b0ec571ac225034e1d56d71c04e2b29baeb75de1d5784b8fa63edeed1a5
Lines: 105-120
```text
105:     def advance(self, kwargs: OrderedDict) -> None:
106:         """Performs the training step for manual optimization.
107: 
108:         Args:
109:             kwargs: The kwargs passed down to the hooks.
110: 
111:         """
112:         trainer = self.trainer
113: 
114:         # manually capture logged metrics
115:         training_step_output = call._call_strategy_hook(trainer, "training_step", *kwargs.values())
116:         del kwargs  # release the batch from memory
117:         self.trainer.strategy.post_training_step()  # unused hook - call anyway for backward compatibility
118:         result = self.output_result_cls.from_training_step_output(training_step_output)
119: 
120:         self._output = result.asdict()
```

## Strategy.batch_to_device
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/strategies/strategy.py
SHA256: 15878959a9d552a5f15fe9ee0cba7ceac65bbf42ffdeef4bd2b6b42d848c1426
Lines: 263-279
```text
263:     def batch_to_device(self, batch: Any, device: Optional[torch.device] = None, dataloader_idx: int = 0) -> Any:
264:         """Moves the batch to the correct device.
265: 
266:         The returned batch is of the same type as the input batch, just
267:         having all tensors on the correct device.
268: 
269:         Args:
270:             batch: The batch of samples to move to the correct device
271:             device: The target device
272:             dataloader_idx: The index of the dataloader to which the batch belongs.
273: 
274:         """
275:         model = self.lightning_module
276:         device = device or self.root_device
277:         if model is not None:
278:             return model._apply_batch_transfer_handler(batch, device=device, dataloader_idx=dataloader_idx)
279:         return move_data_to_device(batch, device)
```

## Strategy.training_step
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/strategies/strategy.py
SHA256: 15878959a9d552a5f15fe9ee0cba7ceac65bbf42ffdeef4bd2b6b42d848c1426
Lines: 380-391
```text
380:     def training_step(self, *args: Any, **kwargs: Any) -> STEP_OUTPUT:
381:         """The actual training step.
382: 
383:         See :meth:`~pytorch_lightning.core.LightningModule.training_step` for more details
384: 
385:         """
386:         assert self.lightning_module is not None
387:         assert self.model is not None
388:         with self.precision_plugin.train_step_context():
389:             if self.model != self.lightning_module:
390:                 return self._forward_redirection(self.model, self.lightning_module, "training_step", *args, **kwargs)
391:             return self.lightning_module.training_step(*args, **kwargs)
```

## Strategy.validation_step
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/strategies/strategy.py
SHA256: 15878959a9d552a5f15fe9ee0cba7ceac65bbf42ffdeef4bd2b6b42d848c1426
Lines: 401-412
```text
401:     def validation_step(self, *args: Any, **kwargs: Any) -> STEP_OUTPUT:
402:         """The actual validation step.
403: 
404:         See :meth:`~pytorch_lightning.core.LightningModule.validation_step` for more details
405: 
406:         """
407:         assert self.lightning_module is not None
408:         assert self.model is not None
409:         with self.precision_plugin.val_step_context():
410:             if self.model != self.lightning_module:
411:                 return self._forward_redirection(self.model, self.lightning_module, "validation_step", *args, **kwargs)
412:             return self.lightning_module.validation_step(*args, **kwargs)
```

## Strategy.test_step
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/strategies/strategy.py
SHA256: 15878959a9d552a5f15fe9ee0cba7ceac65bbf42ffdeef4bd2b6b42d848c1426
Lines: 414-425
```text
414:     def test_step(self, *args: Any, **kwargs: Any) -> STEP_OUTPUT:
415:         """The actual test step.
416: 
417:         See :meth:`~pytorch_lightning.core.LightningModule.test_step` for more details
418: 
419:         """
420:         assert self.lightning_module is not None
421:         assert self.model is not None
422:         with self.precision_plugin.test_step_context():
423:             if self.model != self.lightning_module:
424:                 return self._forward_redirection(self.model, self.lightning_module, "test_step", *args, **kwargs)
425:             return self.lightning_module.test_step(*args, **kwargs)
```

## _ForwardRedirection.__call__
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/strategies/strategy.py
SHA256: 15878959a9d552a5f15fe9ee0cba7ceac65bbf42ffdeef4bd2b6b42d848c1426
Lines: 609-643
```text
609:     def __call__(
610:         self, wrapper_module: Module, original_module: "pl.LightningModule", method_name: str, *args: Any, **kwargs: Any
611:     ) -> STEP_OUTPUT:
612:         """Reroutes a method call through the `wrapper_module`'s `forward` method.
613: 
614:         Args:
615:             wrapper_module: The module that has `original_module` wrapped.
616:             original_module: The module that was wrapped inside `wrapper_module`.
617:             method_name: The name of the method that should be called on the `original_module` after inputs get
618:                 redirected through the `wrapper_module`'s `forward` method.
619:             *args: The positional arguments to the method `method_name`. They will get passed to a patched
620:                 `forward` method instead.
621:             **kwargs: The keyword arguments to the method `method_name`. They will get passed to a patched
622:                 `forward` method instead.
623: 
624:         """
625:         assert method_name != "forward"
626:         original_forward = original_module.forward
627: 
628:         def wrapped_forward(*_args: Any, **_kwargs: Any) -> Any:
629:             # Unpatch ourselves immediately before calling the method `method_name`
630:             # because itself may want to call the real `forward`
631:             original_module.forward = original_forward  # type: ignore[method-assign]
632:             # Call the actual method e.g. `.training_step(...)`
633:             method = getattr(original_module, method_name)
634:             out = method(*_args, **_kwargs)
635:             self.on_after_inner_forward(wrapper_module, original_module)
636:             return out
637: 
638:         # Patch the original_module's forward so we can redirect the arguments back to the real method
639:         original_module.forward = wrapped_forward  # type: ignore[method-assign]
640: 
641:         wrapper_output = wrapper_module(*args, **kwargs)
642:         self.on_after_outer_forward(wrapper_module, original_module)
643:         return wrapper_output
```

## LightningModule._call_batch_hook
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/core/module.py
SHA256: ba5461af71728704315b9fd5beef370e8cf9335ce70f78b6215e93a3ddaca9ff
Lines: 340-353
```text
340:     def _call_batch_hook(self, hook_name: str, *args: Any) -> Any:
341:         trainer = self._trainer
342:         if trainer:
343:             datahook_selector = trainer._data_connector._datahook_selector
344:             assert datahook_selector is not None
345:             obj = datahook_selector.get_instance(hook_name)
346:             if isinstance(obj, self.__class__):
347:                 trainer_method = call._call_lightning_module_hook
348:             else:
349:                 trainer_method = call._call_lightning_datamodule_hook
350: 
351:             return trainer_method(trainer, hook_name, *args)
352:         hook = getattr(self, hook_name)
353:         return hook(*args)
```

## LightningModule._on_before_batch_transfer
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/core/module.py
SHA256: ba5461af71728704315b9fd5beef370e8cf9335ce70f78b6215e93a3ddaca9ff
Lines: 355-356
```text
355:     def _on_before_batch_transfer(self, batch: Any, dataloader_idx: int = 0) -> Any:
356:         return self._call_batch_hook("on_before_batch_transfer", batch, dataloader_idx)
```

## LightningModule._apply_batch_transfer_handler
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/core/module.py
SHA256: ba5461af71728704315b9fd5beef370e8cf9335ce70f78b6215e93a3ddaca9ff
Lines: 358-364
```text
358:     def _apply_batch_transfer_handler(
359:         self, batch: Any, device: Optional[torch.device] = None, dataloader_idx: int = 0
360:     ) -> Any:
361:         device = device or self.device
362:         batch = self._call_batch_hook("transfer_batch_to_device", batch, device, dataloader_idx)
363:         batch = self._call_batch_hook("on_after_batch_transfer", batch, dataloader_idx)
364:         return batch
```

## DataHooks.transfer_batch_to_device
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/core/hooks.py
SHA256: d0e47324d0b73768d2fdc6fa6f3d4d586a5b5668a8802fe8aa0787c8ac46ba83
Lines: 565-612
```text
565:     def transfer_batch_to_device(self, batch: Any, device: torch.device, dataloader_idx: int) -> Any:
566:         """Override this hook if your :class:`~torch.utils.data.DataLoader` returns tensors wrapped in a custom data
567:         structure.
568: 
569:         The data types listed below (and any arbitrary nesting of them) are supported out of the box:
570: 
571:         - :class:`torch.Tensor` or anything that implements `.to(...)`
572:         - :class:`list`
573:         - :class:`dict`
574:         - :class:`tuple`
575: 
576:         For anything else, you need to define how the data is moved to the target device (CPU, GPU, TPU, ...).
577: 
578:         Note:
579:             This hook should only transfer the data and not modify it, nor should it move the data to
580:             any other device than the one passed in as argument (unless you know what you are doing).
581:             To check the current state of execution of this hook you can use
582:             ``self.trainer.training/testing/validating/predicting`` so that you can
583:             add different logic as per your requirement.
584: 
585:         Args:
586:             batch: A batch of data that needs to be transferred to a new device.
587:             device: The target device as defined in PyTorch.
588:             dataloader_idx: The index of the dataloader to which the batch belongs.
589: 
590:         Returns:
591:             A reference to the data on the new device.
592: 
593:         Example::
594: 
595:             def transfer_batch_to_device(self, batch, device, dataloader_idx):
596:                 if isinstance(batch, CustomBatch):
597:                     # move all tensors in your custom data structure to the device
598:                     batch.samples = batch.samples.to(device)
599:                     batch.targets = batch.targets.to(device)
600:                 elif dataloader_idx == 0:
601:                     # skip device transfer for the first dataloader or anything you wish
602:                     pass
603:                 else:
604:                     batch = super().transfer_batch_to_device(batch, device, dataloader_idx)
605:                 return batch
606: 
607:         See Also:
608:             - :meth:`move_data_to_device`
609:             - :meth:`apply_to_collection`
610: 
611:         """
612:         return move_data_to_device(batch, device)
```

## DataHooks.on_before_batch_transfer
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/core/hooks.py
SHA256: d0e47324d0b73768d2fdc6fa6f3d4d586a5b5668a8802fe8aa0787c8ac46ba83
Lines: 614-640
```text
614:     def on_before_batch_transfer(self, batch: Any, dataloader_idx: int) -> Any:
615:         """Override to alter or apply batch augmentations to your batch before it is transferred to the device.
616: 
617:         Note:
618:             To check the current state of execution of this hook you can use
619:             ``self.trainer.training/testing/validating/predicting`` so that you can
620:             add different logic as per your requirement.
621: 
622:         Args:
623:             batch: A batch of data that needs to be altered or augmented.
624:             dataloader_idx: The index of the dataloader to which the batch belongs.
625: 
626:         Returns:
627:             A batch of data
628: 
629:         Example::
630: 
631:             def on_before_batch_transfer(self, batch, dataloader_idx):
632:                 batch['x'] = transforms(batch['x'])
633:                 return batch
634: 
635:         See Also:
636:             - :meth:`on_after_batch_transfer`
637:             - :meth:`transfer_batch_to_device`
638: 
639:         """
640:         return batch
```

## DataHooks.on_after_batch_transfer
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/core/hooks.py
SHA256: d0e47324d0b73768d2fdc6fa6f3d4d586a5b5668a8802fe8aa0787c8ac46ba83
Lines: 642-668
```text
642:     def on_after_batch_transfer(self, batch: Any, dataloader_idx: int) -> Any:
643:         """Override to alter or apply batch augmentations to your batch after it is transferred to the device.
644: 
645:         Note:
646:             To check the current state of execution of this hook you can use
647:             ``self.trainer.training/testing/validating/predicting`` so that you can
648:             add different logic as per your requirement.
649: 
650:         Args:
651:             batch: A batch of data that needs to be altered or augmented.
652:             dataloader_idx: The index of the dataloader to which the batch belongs.
653: 
654:         Returns:
655:             A batch of data
656: 
657:         Example::
658: 
659:             def on_after_batch_transfer(self, batch, dataloader_idx):
660:                 batch['x'] = gpu_transforms(batch['x'])
661:                 return batch
662: 
663:         See Also:
664:             - :meth:`on_before_batch_transfer`
665:             - :meth:`transfer_batch_to_device`
666: 
667:         """
668:         return batch
```

## _call_lightning_module_hook
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/trainer/call.py
SHA256: 2e2506113cc547277899e3ae47340a88f3cd6e202ea7e1e44435468382eab3ae
Lines: 155-182
```text
155: def _call_lightning_module_hook(
156:     trainer: "pl.Trainer",
157:     hook_name: str,
158:     *args: Any,
159:     pl_module: Optional["pl.LightningModule"] = None,
160:     **kwargs: Any,
161: ) -> Any:
162:     log.debug(f"{trainer.__class__.__name__}: calling lightning module hook: {hook_name}")
163: 
164:     pl_module = pl_module or trainer.lightning_module
165: 
166:     if pl_module is None:
167:         raise TypeError("No `LightningModule` is available to call hooks on.")
168: 
169:     fn = getattr(pl_module, hook_name)
170:     if not callable(fn):
171:         return None
172: 
173:     prev_fx_name = pl_module._current_fx_name
174:     pl_module._current_fx_name = hook_name
175: 
176:     with trainer.profiler.profile(f"[LightningModule]{pl_module.__class__.__name__}.{hook_name}"):
177:         output = fn(*args, **kwargs)
178: 
179:     # restore current_fx when nested context
180:     pl_module._current_fx_name = prev_fx_name
181: 
182:     return output
```

## _call_lightning_datamodule_hook
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/trainer/call.py
SHA256: 2e2506113cc547277899e3ae47340a88f3cd6e202ea7e1e44435468382eab3ae
Lines: 185-200
```text
185: def _call_lightning_datamodule_hook(
186:     trainer: "pl.Trainer",
187:     hook_name: str,
188:     *args: Any,
189:     **kwargs: Any,
190: ) -> Any:
191:     log.debug(f"{trainer.__class__.__name__}: calling lightning datamodule hook: {hook_name}")
192: 
193:     if trainer.datamodule is None:
194:         raise TypeError("No `LightningDataModule` is available to call hooks on.")
195: 
196:     fn = getattr(trainer.datamodule, hook_name)
197:     if callable(fn):
198:         with trainer.profiler.profile(f"[LightningDataModule]{trainer.datamodule.__class__.__name__}.{hook_name}"):
199:             return fn(*args, **kwargs)
200:     return None
```

## _call_strategy_hook
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/trainer/call.py
SHA256: 2e2506113cc547277899e3ae47340a88f3cd6e202ea7e1e44435468382eab3ae
Lines: 312-334
```text
312: def _call_strategy_hook(
313:     trainer: "pl.Trainer",
314:     hook_name: str,
315:     *args: Any,
316:     **kwargs: Any,
317: ) -> Any:
318:     log.debug(f"{trainer.__class__.__name__}: calling strategy hook: {hook_name}")
319: 
320:     pl_module = trainer.lightning_module
321:     prev_fx_name = pl_module._current_fx_name
322:     pl_module._current_fx_name = hook_name
323: 
324:     fn = getattr(trainer.strategy, hook_name)
325:     if not callable(fn):
326:         return None
327: 
328:     with trainer.profiler.profile(f"[Strategy]{trainer.strategy.__class__.__name__}.{hook_name}"):
329:         output = fn(*args, **kwargs)
330: 
331:     # restore current_fx when nested context
332:     pl_module._current_fx_name = prev_fx_name
333: 
334:     return output
```

## Precision base import and inheritance
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/plugins/precision/precision.py
SHA256: 9651372ff90383370474c5d0a8c3d0cbff7c19c7fb50608126e71da2cb731c70
Lines: 14-42
```text
14: import contextlib
15: from collections.abc import Generator
16: from functools import partial
17: from typing import Any, Callable, Optional, Union
18: 
19: import torch
20: from torch import Tensor
21: from torch.nn import Module
22: from torch.optim import Optimizer
23: from typing_extensions import override
24: 
25: import pytorch_lightning as pl
26: from lightning_fabric.plugins import Precision as FabricPrecision
27: from lightning_fabric.utilities.types import Steppable
28: from pytorch_lightning.core.hooks import CheckpointHooks
29: from pytorch_lightning.trainer import call
30: from pytorch_lightning.utilities import GradClipAlgorithmType
31: 
32: 
33: class Precision(FabricPrecision, CheckpointHooks):
34:     """Base class for all plugins handling the precision-specific parts of the training.
35: 
36:     The class attribute precision must be overwritten in child classes. The default value reflects fp32 training.
37: 
38:     """
39: 
40:     def connect(
41:         self, model: Module, optimizers: list[Optimizer], lr_schedulers: list[Any]
42:     ) -> tuple[Module, list[Optimizer], list[Any]]:
```

## Precision.train_step_context
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/plugins/precision/precision.py
SHA256: 9651372ff90383370474c5d0a8c3d0cbff7c19c7fb50608126e71da2cb731c70
Lines: 169-172
```text
169:     def train_step_context(self) -> Generator[None, None, None]:
170:         """A contextmanager for the training step."""
171:         with self.forward_context():
172:             yield
```

## Precision.val_step_context
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/plugins/precision/precision.py
SHA256: 9651372ff90383370474c5d0a8c3d0cbff7c19c7fb50608126e71da2cb731c70
Lines: 175-178
```text
175:     def val_step_context(self) -> Generator[None, None, None]:
176:         """A contextmanager for the validation step."""
177:         with self.forward_context():
178:             yield
```

## Precision.test_step_context
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/plugins/precision/precision.py
SHA256: 9651372ff90383370474c5d0a8c3d0cbff7c19c7fb50608126e71da2cb731c70
Lines: 181-184
```text
181:     def test_step_context(self) -> Generator[None, None, None]:
182:         """A contextmanager for the test step."""
183:         with self.forward_context():
184:             yield
```

## DoublePrecision.convert_input
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/plugins/precision/double.py
SHA256: 68b7b14453951d904e0f7afe82c322e13ce4ff95eb350702ad926936fdbabb6a
Lines: 60-61
```text
60:     def convert_input(self, data: Any) -> Any:
61:         return apply_to_collection(data, function=_convert_fp_tensor, dtype=Tensor, dst_type=torch.double)
```

## HalfPrecision.convert_input
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/plugins/precision/half.py
SHA256: 96bd5a00aa19965e5969a52fae01d1e778661c0721ec3e07cac4b0f1448b19b3
Lines: 70-71
```text
70:     def convert_input(self, data: Any) -> Any:
71:         return apply_to_collection(data, function=_convert_fp_tensor, dtype=Tensor, dst_type=self._desired_input_dtype)
```

## MixedPrecision.forward_context
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/plugins/precision/amp.py
SHA256: 0911f3c61d94ce164e90e4e1fb2f06113f6d32798e75e45d61e2abdd2ed8d5df
Lines: 120-123
```text
120:     def forward_context(self) -> Generator[None, None, None]:
121:         """Enable autocast context."""
122:         with self.autocast_context_manager():
123:             yield
```

## move_data_to_device
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/utilities/apply_func.py
SHA256: 12df82ab03cca2cf1122770e16274773d5053ad3c3dd929b00c8208fb6b7cb78
Lines: 78-110
```text
78: def move_data_to_device(batch: Any, device: _DEVICE) -> Any:
79:     """Transfers a collection of data to the given device. Any object that defines a method ``to(device)`` will be
80:     moved and all other objects in the collection will be left untouched.
81: 
82:     Args:
83:         batch: A tensor or collection of tensors or anything that has a method ``.to(...)``.
84:             See :func:`apply_to_collection` for a list of supported collection types.
85:         device: The device to which the data should be moved
86: 
87:     Return:
88:         the same collection but with all contained tensors residing on the new device.
89: 
90:     See Also:
91:         - :meth:`torch.Tensor.to`
92:         - :class:`torch.device`
93: 
94:     """
95:     if isinstance(device, str):
96:         device = torch.device(device)
97: 
98:     def batch_to(data: Any) -> Any:
99:         kwargs = {}
100:         # Don't issue non-blocking transfers to CPU
101:         # Same with MPS due to a race condition bug: https://github.com/pytorch/pytorch/issues/83015
102:         if isinstance(data, Tensor) and isinstance(device, torch.device) and device.type not in _BLOCKING_DEVICE_TYPES:
103:             kwargs["non_blocking"] = True
104:         data_output = data.to(device, **kwargs)
105:         if data_output is not None:
106:             return data_output
107:         # user wrongly implemented the `_TransferableDataType` and forgot to return `self`.
108:         return data
109: 
110:     return apply_to_collection(batch, dtype=_TransferableDataType, function=batch_to)
```

## move_data_to_device direct imports
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/lightning_fabric/utilities/apply_func.py
SHA256: 12df82ab03cca2cf1122770e16274773d5053ad3c3dd929b00c8208fb6b7cb78
Lines: 14-28
```text
14: """Utilities used for collections."""
15: 
16: from abc import ABC
17: from functools import partial
18: from typing import TYPE_CHECKING, Any, Callable, Union
19: 
20: import torch
21: from lightning_utilities.core.apply_func import apply_to_collection
22: from torch import Tensor
23: 
24: from lightning_fabric.utilities.imports import _NUMPY_AVAILABLE
25: from lightning_fabric.utilities.types import _DEVICE
26: 
27: if TYPE_CHECKING:
28:     import numpy as np
```

## Installed Trainer constructor arguments
Source: /mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages/pytorch_lightning/trainer/trainer.py
SHA256: 1f3e0b423fb88e68dbb2b1852ed71bbbb59f4c4a136acfc9cb5b77679b8e0b7b
Lines: 88-135
```text
88: 
89: class Trainer:
90:     @_defaults_from_env_vars
91:     def __init__(
92:         self,
93:         *,
94:         accelerator: Union[str, Accelerator] = "auto",
95:         strategy: Union[str, Strategy] = "auto",
96:         devices: Union[list[int], str, int] = "auto",
97:         num_nodes: int = 1,
98:         precision: Optional[_PRECISION_INPUT] = None,
99:         logger: Optional[Union[Logger, Iterable[Logger], bool]] = None,
100:         callbacks: Optional[Union[list[Callback], Callback]] = None,
101:         fast_dev_run: Union[int, bool] = False,
102:         max_epochs: Optional[int] = None,
103:         min_epochs: Optional[int] = None,
104:         max_steps: int = -1,
105:         min_steps: Optional[int] = None,
106:         max_time: Optional[Union[str, timedelta, dict[str, int]]] = None,
107:         limit_train_batches: Optional[Union[int, float]] = None,
108:         limit_val_batches: Optional[Union[int, float]] = None,
109:         limit_test_batches: Optional[Union[int, float]] = None,
110:         limit_predict_batches: Optional[Union[int, float]] = None,
111:         overfit_batches: Union[int, float] = 0.0,
112:         val_check_interval: Optional[Union[int, float, str, timedelta, dict[str, int]]] = None,
113:         check_val_every_n_epoch: Optional[int] = 1,
114:         num_sanity_val_steps: Optional[int] = None,
115:         log_every_n_steps: Optional[int] = None,
116:         enable_checkpointing: Optional[bool] = None,
117:         enable_progress_bar: Optional[bool] = None,
118:         enable_model_summary: Optional[bool] = None,
119:         accumulate_grad_batches: int = 1,
120:         gradient_clip_val: Optional[Union[int, float]] = None,
121:         gradient_clip_algorithm: Optional[str] = None,
122:         deterministic: Optional[Union[bool, _LITERAL_WARN]] = None,
123:         benchmark: Optional[bool] = None,
124:         inference_mode: bool = True,
125:         use_distributed_sampler: bool = True,
126:         profiler: Optional[Union[Profiler, str]] = None,
127:         detect_anomaly: bool = False,
128:         barebones: bool = False,
129:         plugins: Optional[Union[_PLUGIN_INPUT, list[_PLUGIN_INPUT]]] = None,
130:         sync_batchnorm: bool = False,
131:         reload_dataloaders_every_n_epochs: int = 0,
132:         default_root_dir: Optional[_PATH] = None,
133:         enable_autolog_hparams: bool = True,
134:         model_registry: Optional[str] = None,
135:     ) -> None:
```

## Existing comparison dataset_capture.py capture_dataset_boundary
Source: D:\Codex\2026-10-23\task-5\task_D_order_compare_kernel_candidate_v0_2\comparison\dataset_capture.py
SHA256: 885e5c7f16d758a66782a9cce4410aac44fe0ff80fd9e6bbfd1fb3610fce853a
Lines: 19-87
```text
19: def capture_dataset_boundary(pkg,events,worker_monotonic_origin):
20:     # Read-only byte bindings precede all scientific imports. Old plan is source
21:     # metadata only: its C guard/ledger/font policies are NOT executed here.
22:     if sha(pkg/'plan.json')!='c9247777267e35152667be13237d31ed1959e697e28197e18902ce22150c5cfe':
23:         raise RuntimeError('original CL50 source plan SHA mismatch')
24:     source_plan=json.loads((pkg/'plan.json').read_text())
25:     for item in source_plan['external_sources']:
26:         if sha(item['path'])!=item['sha256']:raise RuntimeError('native source SHA mismatch '+item['path'])
27:     if sha(pkg/'pairs.json')!=source_plan['source_pairs_sha256']:raise RuntimeError('pair list SHA mismatch')
28:     for model,expected in source_plan['read_configs'].items():
29:         if sha(pkg/(model+'_read_config.json'))!=expected:raise RuntimeError('read config SHA mismatch')
30:     import sys
31:     sys.path.insert(0,source_plan['unitraj_root'])
32:     import torch
33:     torch.set_num_threads(1);torch.set_num_interop_threads(1)
34:     from exact_inputs import compare,selftest
35:     from native_memory import compatibility,SceneView
36:     import numpy as np
37:     # These are actual existing native selfchecks, not run in local stdlib tests.
38:     checks={'exact_comparator':selftest(),'native_hdf5':compatibility()}
39:     pairs=json.loads((pkg/'pairs.json').read_text());counts={m:0 for m in ('autobot','wayformer')}
40:     summary=[];bufferpeak=0;pairedpeak=0;different=False
41:     for pair in pairs:
42:         if time.monotonic()-worker_monotonic_origin>3600:raise RuntimeError('internal deadline reached between scenes')
43:         for side in ('old','new'):
44:             if sha(pair[side]['path'])!=pair[side]['sha256']:raise RuntimeError('source scene SHA changed')
45:         scene_diff=False
46:         for model in ('autobot','wayformer'):
47:             config=json.loads((pkg/(model+'_read_config.json')).read_text())
48:             if config['load_data_workers']!=1 or config['remove_outliers']:raise RuntimeError('frozen read config mismatch')
49:             views=[];t0=time.monotonic();batch_seconds=0
50:             try:
51:                 for side in ('old','new'):
52:                     view=SceneView(model,config,pair[side]['path'],pair['scenario_id']);views.append(view)
53:                     if set(view.index)!=set(pair['targets']) or len(view.index)!=len(pair['targets']):
54:                         raise RuntimeError('A target identity closure failure')
55:                 left,right=views;bufferpeak=max(bufferpeak,left.buffer.peak,right.buffer.peak)
56:                 pairedpeak=max(pairedpeak,left.buffer.peak+right.buffer.peak)
57:                 if pairedpeak>1024**3:raise MemoryError('paired HDF5 ceiling')
58:                 row={'kind':'scene','identity':pair['identity'],'scenario_id':pair['scenario_id'],'model':model,
59:                      'expected_targets':len(pair['targets']),'native_target_order':[v.native_order for v in views],
60:                      'filter_calls':[v.filter_calls for v in views],'warnings':[v.warnings for v in views],
61:                      'memory_h5_bytes':[v.buffer.peak for v in views],'preprocess_seconds':[v.seconds for v in views]}
62:                 events.write(json.dumps(row)+'\n');events.flush()
63:                 # Fixed A identity batches of one; never sort or align tensor slots.
64:                 for tid in pair['targets']:
65:                     bt=time.monotonic();lr,lb=left.get(tid);rr,rb=right.get(tid)
66:                     dr=compare(lr,rr);db=compare(lb,rb);batch_seconds+=time.monotonic()-bt
67:                     diff=bool(dr or db);scene_diff|=diff;counts[model]+=1
68:                     events.write(json.dumps({'kind':'target','model':model,'identity':pair['identity']+[tid],
69:                         'scenario_id':pair['scenario_id'],'batch_size':1,'old_batch_position':0,'new_batch_position':0,
70:                         'old_native_target_index':left.index[tid],'new_native_target_index':right.index[tid],
71:                         'hdf5_keys':[left.key_orders[tid],right.key_orders[tid]],'getitem_differences':dr,
72:                         'collate_differences':db,'equal':not diff},
73:                         default=lambda x:int(x) if isinstance(x,np.integer) else str(x))+'\n')
74:                 events.flush();summary.append({'model':model,'identity':pair['identity'],'targets':len(pair['targets']),
75:                     'preprocess_seconds':[v.seconds for v in views],
76:                     'getitem_collate_compare_seconds':batch_seconds,'total_seconds':time.monotonic()-t0})
77:             finally:
78:                 for view in views:view.close()
79:         if scene_diff:
80:             different=True;break  # Finish BOTH configurations of this scene, then branch3.
81:     if not different and (counts!={'autobot':1463,'wayformer':1463} or len(summary)!=302):
82:         raise RuntimeError('full expected sample count not reached')
83:     return {'status':'DIFFERENCES_BRANCH_3' if different else 'DATASET_BOUNDARY_EQUAL_ONLY',
84:         'checks':checks,'target_pairs':counts,'scene_pairs_completed':len(summary)//2,
85:         'h5_buffer_peak_per_side':bufferpeak,'h5_buffer_peak_paired':pairedpeak,'timing':summary,
86:         'model_forward_endpoint_verified':False,'acceptance_released':False,
87:         'scope':'native __getitem__/collate only; downstream transfer/precision contract unresolved'}
```

## Existing comparison native_memory.py get
Source: D:\Codex\2026-10-23\task-5\task_D_order_compare_kernel_candidate_v0_2\comparison\native_memory.py
SHA256: 6498ad2f446c7e1ee94eeee5699ebbcd315c2ef4462391dd19cc353b72a154fb
Lines: 107-109
```text
107:     def get(self,tid):
108:         rec=self.dataset[self.index[tid]]
109:         return rec,self.dataset.collate_fn([rec])
```

## Existing comparison single_directory.py starting_frame
Source: D:\Codex\2026-10-23\task-5\task_D_order_compare_kernel_candidate_v0_2\comparison\single_directory.py
SHA256: 1c7683626e45ca78d76e69ed8e3d391f6276b7660d15ef2ef88860856c3b8eac
Lines: 2-8
```text
2: def starting_frame(config, directory_count):
3:     if type(directory_count) is not int or directory_count != 1:
4:         raise ValueError('only the bound one-directory SceneView is supported')
5:     value = config['starting_frame']
6:     if type(value) is not int or value < 0:
7:         raise ValueError('frozen single-directory starting_frame must be a nonnegative scalar integer')
8:     return value
```
