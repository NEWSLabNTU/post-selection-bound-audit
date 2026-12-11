#!/usr/bin/env python3
"""CL v0.86 P2: build config\\RESOLVED_MODEL_CONFIG_v2_DRAFT.json (DRAFT_NOT_FROZEN) from the CL80 draft.

Each key gets four columns: upstream_value (value, source file, SHA, line - every YAML / train.py line is re-read and
matched), category, proposed_value, frozen_value (always null).  proposed_value is filled only where a user original
text was found (CL v0.86 approval note); every other candidate listed by the prompt is kept as 'candidate' with
status 待核 / 待试跑 and its draft source.  Writes one new file (mode 'x').  Run with python -B.
argv: <cl86_dir>"""
import hashlib
import json
import sys
from pathlib import Path

T5 = Path(r'D:\Codex\2026-10-23\task-5')
NL = Path(r'D:\Codex\NewsLab RTX5090\数据集')
U = NL / r'writer_adapter_2026-10-22\vendor\UniTraj\unitraj'
SOURCES = {
    'CL80_CONFIG': (T5 / r'cl80_local_prep\RESOLVED_MODEL_CONFIG_DRAFT.json', '6e5e4a6686df8befa90e9657a7a0df9861dca36f1eefe30344ef1d4b857fdfee'),
    'config.yaml': (U / r'configs\config.yaml', '78211573b3ecc847cb02903a9e2f7aea014361e484e3aefaa534656c66feb7fc'),
    'autobot.yaml': (U / r'configs\method\autobot.yaml', '86c649df5070b65aa7ad94f574cf79858c92d6c2d6d8a2e09ddfae33dea6771e'),
    'train.py': (U / 'train.py', '1e1cdb74b5c1899f4534b113a01a9f8538ef563579797a8db0d550de66fe96a8'),
    'autobot.py': (U / r'models\autobot\autobot.py', '530427fcd5eb8cfcea9d8e0d27230457efa773accd5d19f6809b28b550068f30'),
    'base_model.py': (U / r'models\base_model\base_model.py', '9022697c0418ec9ba38783c083bb61b30a646569b0d58f56ec5ace11102012eb'),
    'base_dataset_patched': (NL / r'research_execution_2026-10-23\task_D_v0_48_streaming_feasibility\sources\unitraj\datasets\base_dataset.py', 'c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3'),
    'APPROVAL_V086': (T5 / r'cl86_training_gate_prep\APPROVAL_NOTE_CL_v0_86.md', '6a9f4199d29215293fd87dfce6f62143c3e5fbd55e205093f9ed1f8009ac2212'),
    'PROMPT_V086': (T5 / r'cl86_training_gate_prep\PROMPT_CL_v0_86_training_gate_prep_local.md', 'd49187f7e17e13c1f703dcac2d9a8cf51f648bb9271311f7fa55cfd0c979dfb9'),
    'FREEZE_SPEC': (T5 / r'cl68_training_gates\TRAINING_CONFIG_FREEZE_SPEC_v0_68_1_DRAFT.md', '8fec7d4ce44d40dd8468542ce2797f469615cb3136084f6d382f8967f1da2ff1'),
    'CHECKPOINT_DRAFT': (T5 / r'cl80_local_prep\CHECKPOINT_AND_OUTPUT_RULES_DRAFT.md', 'a02ad5f3a10030dc956714bce50d491dcb2a5feb62ae29cf0d97a8330a0cd91f'),
    'ENTRY_DEV_DRAFT': (T5 / r'cl80_local_prep\ENTRYPOINT_DEVIATION_REGISTER_DRAFT.md', '180a388a6b952b9659e48c9788a476a76f0516db508b9ab790d106095c6cff08'),
    'PROTOCOL': (Path(r'D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md'), '9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583'),
    'READ_CONFIG': (NL / r'research_execution_2026-10-23\task_E\v0_11_dynamic_autobot_writer\config\autobot_read_config.json', 'c99862092c8ae3445968f6cdca3250eae4d524dc0efa6140584fb543fbdb4103'),
}
_cache = {}


def raw(alias):
    if alias not in _cache:
        path, want = SOURCES[alias]
        data = path.read_bytes()
        if hashlib.sha256(data).hexdigest() != want:
            raise SystemExit('%s SHA mismatch' % alias)
        _cache[alias] = data
    return _cache[alias]


def line(alias, n, must):
    text = raw(alias).decode('utf-8').splitlines()[n - 1]
    if must not in text:
        raise SystemExit('%s line %d does not contain %r' % (alias, n, must))
    return text.strip()


def ref(alias, n, must, label=None):
    return {'file': alias, 'sha256': SOURCES[alias][1], 'line': n, 'text': line(alias, n, must), 'label': label or 'source'}


def user(n, must):
    return ref('APPROVAL_V086', n, must, '用户原文（CL v0.86 批准附言，逐字）')


def pending(candidate, status, *refs, note=None):
    out = {'value': None, 'status': status, 'candidate': candidate, 'candidate_sources': list(refs),
           'user_original_found': False}
    if note:
        out['note'] = note
    return out


def ruled(value, *refs, note=None, remaining=None):
    out = {'value': value, 'status': '已裁定（用户原文已核）', 'user_original_found': True, 'user_original': list(refs)}
    if note:
        out['note'] = note
    if remaining:
        out['still_pending'] = remaining
    return out


PROMPT_LIST = lambda: ref('PROMPT_V086', 40, 'proposed_value', '提示 P2 所列候选（审查方转述，非用户原文）')


def proposals():
    fixed_epoch = user(21, '固定 epoch、最后 epoch 为主检查点')
    seal = user(23, 'dev 最优仍只作密封补充，不能替换最后 epoch')
    a1 = user(23, '本次定的是 A1 的实现方向')
    return {
        'max_epochs': {'value': None, 'status': '部分待核', 'candidate': 100, 'user_original_found': 'partial',
                       'user_original': [fixed_epoch],
                       'candidate_sources': [PROMPT_LIST(), ref('FREEZE_SPEC', 36, '固定 epoch 数 = 绑定 commit', '草稿，§7 待用户签')],
                       'note': '"固定 epoch"有用户原文（附言第 21 行）；"取上游 max_epochs = 100"的裁定原文本机未找到 → 取值待核；运行入口最终解析值待核'},
        'learning_rate': pending('0.00075，不随 batch 缩放', '待核（用户原文未找到）', PROMPT_LIST(), ref('FREEZE_SPEC', 45, '不随 batch 缩放', '草稿')),
        'train_batch_size': {'value': None, 'status': '待试跑', 'candidate': '待试跑（≤100 步 GPU 试跑另批；规则"取能跑的最大 2 的幂"为草稿）',
                             'user_original_found': False, 'candidate_sources': [PROMPT_LIST(), ref('FREEZE_SPEC', 44, 'batch size', '草稿')]},
        'eval_batch_size': pending('待试跑；A1 方向下训练期是否用到待入口设计', '待试跑 / 待裁定', ref('FREEZE_SPEC', 44, 'batch size', '草稿')),
        'seed': pending('20261006 先行；20261007、20261008 为明确待完成项', '待核（执行顺序的用户原文未找到）', PROMPT_LIST(),
                        ref('FREEZE_SPEC', 52, '20261006 先行', '草稿'), ref('PROTOCOL', 267, '20261006/20261007/20261008', '协议原文：三个锁定种子'),
                        note='三个种子本身是协议要求（协议第 267 行）；上游值 42 不用'),
        'debug': pending('False（GPU 运行）；关闭 wandb 等外联须另设 logger', '待核（用户原文未找到）', PROMPT_LIST(), ref('FREEZE_SPEC', 47, '关闭 wandb', '草稿'),
                         note='上游 debug=True 时 CPU、无 logger、devices=1；False 时 WandbLogger（train.py 第 52 行）'),
        'exp_name': pending('输出目录 P/runtime/train_autobot_v1/<seed>/（不用 Hydra 自动目录）', '待核（用户原文未找到）', PROMPT_LIST(),
                            ref('FREEZE_SPEC', 131, 'P/runtime/train_autobot_v1/<seed>/', '草稿')),
        'ckpt_path': pending('恢复时显式传入；不用自动搜索', '待核（用户原文未找到）', ref('CHECKPOINT_DRAFT', 45, '原生自动恢复路径与保存路径不一致', '草稿')),
        'load_data_workers': pending('走 worker patch（显式正整数）', '待核（用户原文未找到）', PROMPT_LIST(), ref('FREEZE_SPEC', 46, 'worker patch', '草稿'),
                                     note='只在预处理分支生效（patched base_dataset 第 52–81 行）；读 H5 的 get_data_list 分支（第 520–535 行）不用它'),
        'val_data_path': ruled('A1 实现方向：训练过程不依赖 dev（不跑逐 epoch dev 验证）', fixed_epoch, a1, seal,
                               note='只作实现方向；不写"配置冻结后即可训练"；入口如何缺省验证待实现与审查（config\\TRAIN_PY_VALIDATION_REVIEW.md）',
                               remaining=['入口实现方式', 'A1 成立的证据（训练轨迹独立于验证循环；事后评估条件）', 'B1 与训练是否并行：待裁定']),
    }


def runtime_proposals():
    fixed_epoch = user(21, '固定 epoch、最后 epoch 为主检查点')
    seal = user(23, 'dev 最优仍只作密封补充，不能替换最后 epoch')
    return {
        'checkpoint callback': {'value': '主检查点 = 最后一个 epoch；dev 最优只作密封补充', 'status': '部分已裁定', 'user_original_found': 'partial',
                                'user_original': [fixed_epoch, seal],
                                'still_pending': [pending('每 epoch 保存 checkpoint（model / optimizer / scheduler / RNG / epoch / global_step）', '待核（用户原文未找到）', PROMPT_LIST(),
                                                          ref('FREEZE_SPEC', 37, '每 epoch 保存 checkpoint', '草稿')),
                                                  pending('不设 monitor、save_top_k=-1', '待核（入口偏离，待裁定）', ref('ENTRY_DEV_DRAFT', 27, "monitor='val/brier_fde'", '草稿'))]},
        'early_stopping': pending('不做 early stopping', '待核（"不做 early stopping"的用户原文未找到；附言第 21 行只写"固定 epoch"）', PROMPT_LIST(),
                                  ref('FREEZE_SPEC', 36, '不做 early stopping', '草稿')),
        'logger': pending('关闭 wandb 等外联', '待核（用户原文未找到）', PROMPT_LIST(), ref('FREEZE_SPEC', 47, '关闭 wandb', '草稿')),
        'output_dir': pending('P/runtime/train_autobot_v1/<seed>/', '待核（用户原文未找到）', PROMPT_LIST(), ref('FREEZE_SPEC', 131, 'train_autobot_v1', '草稿')),
        'validation loop': ruled('A1 实现方向：不跑逐 epoch dev 验证', fixed_epoch, user(23, '本次定的是 A1 的实现方向'),
                                 note='方向不是放行依据；成立证据待入口实现（训练轨迹独立于验证循环、调度器与回调；事后评估同模型状态 / 评分器 / 名单 / 确定性条件）'),
        'lr scheduler': {'value': None, 'status': '无裁定（沿用上游）', 'user_original_found': False,
                         'note': 'MultiStepLR 不读验证指标；verbose=True 的版本兼容问题见 ENTRYPOINT_DEVIATION_REGISTER_DRAFT 第 32 行（#10）'},
    }


def upstream_for(item):
    sf = item.get('source_file')
    if sf in ('unitraj/configs/config.yaml', 'unitraj/configs/method/autobot.yaml'):
        alias = sf.split('/')[-1]
        text = line(alias, item['line'], item['key'] + ':')
        return {'value': item.get('value'), 'file': sf, 'local_copy': str(SOURCES[alias][0]), 'sha256_local_copy_crlf': SOURCES[alias][1],
                'line': item['line'], 'line_text': text}
    return {'value': item.get('value'), 'file': sf, 'line': item.get('line'),
            'note': item.get('upstream') or item.get('note') or item.get('read_at')}


RUNTIME_LINES = {'float32_matmul_precision': (4, "set_float32_matmul_precision('medium')"), 'checkpoint callback': (33, "monitor='val/brier_fde'"),
                 'strategy / devices': (58, 'strategy="auto" if cfg.debug else "ddp"'), 'per-device batch': (27, "train_batch_size'] // len(cfg.devices)"),
                 'max_epochs (Trainer)': (51, 'max_epochs=cfg.method.max_epochs'), 'gradient_clip_val': (54, 'gradient_clip_val=cfg.method.grad_clip_norm'),
                 'merge': (20, 'OmegaConf.merge(cfg, cfg.method)')}
NEW_RUNTIME = [
    ('early_stopping', [(10, 'from pytorch_lightning.callbacks import ModelCheckpoint'), (40, 'call_backs.append(checkpoint_callback)'), (59, 'callbacks=call_backs')],
     '无 EarlyStopping：回调列表只有 ModelCheckpoint'),
    ('logger', [(52, 'WandbLogger(project="unitraj"')], 'debug=False 时 WandbLogger(project="unitraj", name=cfg.exp_name, id=cfg.exp_name)'),
    ('output_dir', [(37, "dirpath=f'./unitraj_ckpt/{cfg.exp_name}'"), (16, '@hydra.main(version_base=None')], "ModelCheckpoint dirpath './unitraj_ckpt/{exp_name}'；Hydra 运行目录"),
    ('validation loop', [(25, 'val_set = build_dataset(cfg, val=True)'), (46, 'val_loader = DataLoader('), (68, 'val_dataloaders=val_loader')], 'val_set 总是构建并传给 fit；无开关'),
]


def main(argv):
    outdir = Path(argv[1])
    cl80 = json.loads(raw('CL80_CONFIG'))
    props = proposals()
    rprops = runtime_proposals()
    items = []
    for it in cl80['items']:
        p = props.get(it['key'], {'value': None, 'status': '无裁定' if it['category'] != '偏离-待裁定' else (it.get('status') or '待裁定'), 'user_original_found': False})
        row = {'key': it['key'], 'upstream_value': upstream_for(it), 'category': it['category'], 'proposed_value': p, 'frozen_value': None,
               'entry_resolution': '待核（运行入口最终解析值；入口尚未实现）'}
        if it['category'] == '协议要求':
            row['protocol_basis'] = ref('FREEZE_SPEC', 27, '"协议要求"', '冻结规格草稿对协议要求项的列举（含协议 §2.2 第 4 条）')
            if it['key'] == 'remove_outliers':
                row['protocol_basis'] = ref('PROTOCOL', 60, 'remove_outliers=False', '协议原文')
        items.append(row)
    runtime = []
    for it in cl80['train_py_runtime_items']:
        k = it['key']
        up = {'value': it.get('value'), 'file': it.get('source_file'), 'line': it.get('line'), 'note': it.get('note')}
        if k in RUNTIME_LINES:
            n, must = RUNTIME_LINES[k]
            up['line'] = n
            up['line_text'] = line('train.py', n, must)
        p = rprops.get(k, {'value': None, 'status': '无裁定' if it['category'] != '偏离-待裁定' else '待裁定', 'user_original_found': False})
        runtime.append({'key': k, 'upstream_value': up, 'category': it['category'], 'proposed_value': p, 'frozen_value': None,
                        'entry_resolution': '待核（运行入口最终解析值）'})
    for k, lines_, desc in NEW_RUNTIME:
        runtime.append({'key': k, 'upstream_value': {'value': desc, 'file': 'unitraj/train.py',
                                                     'lines': [{'line': n, 'line_text': line('train.py', n, must)} for n, must in lines_]},
                        'category': '偏离-待裁定' if k != 'validation loop' else '偏离-待裁定（A1 方向）', 'proposed_value': rprops[k], 'frozen_value': None,
                        'entry_resolution': '待核（入口实现后）'})
    runtime.append({'key': 'lr scheduler', 'upstream_value': {'value': "MultiStepLR(optimizer, milestones=learning_rate_sched, gamma=0.5, verbose=True)；Adam(lr=learning_rate, eps=0.0001)",
                                                              'file': 'unitraj/models/autobot/autobot.py', 'sha256': SOURCES['autobot.py'][1],
                                                              'lines': [{'line': n, 'line_text': line('autobot.py', n, must)} for n, must in
                                                                        ((386, 'def configure_optimizers'), (387, 'optim.Adam'), (388, 'MultiStepLR'), (390, 'return [optimizer], [scheduler]'))]},
                    'category': '上游默认', 'proposed_value': rprops['lr scheduler'], 'frozen_value': None, 'entry_resolution': '待核（入口实现后；torch 版本兼容）'})
    rc = json.loads(raw('READ_CONFIG'))
    doc = {
        'schema': 'cl86-resolved-model-config-v2-draft', 'status': 'DRAFT_NOT_FROZEN',
        'nature': 'configuration SOURCE transcription draft, second version; NOT the final configuration resolved by the run entry; no value here is frozen',
        'derived_from': {'path': str(SOURCES['CL80_CONFIG'][0]), 'sha256': SOURCES['CL80_CONFIG'][1]},
        'builder': {'path': str(Path(__file__).resolve()), 'sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest()},
        'columns': {'upstream_value': '上游 UniTraj dea7c744 的值；来源文件、本地副本 SHA（CRLF）与行号，行文本经构建脚本逐行复核',
                    'category': '上游默认 / 协议要求 / 偏离-待裁定（沿用 CL80 草稿；新增运行期项按 train.py 判定）',
                    'proposed_value': '只在找到用户原文时填写（status 已裁定 / 部分已裁定）；提示所列但原文未找到的候选写在 candidate，status 待核 / 待试跑（批准附言第 14 行、附注 (1)）',
                    'frozen_value': '一律为空'},
        'a1_direction': {'text': 'A1：训练过程不依赖 dev，只作实现方向（附言第二节）',
                         'user_original': [user(21, '固定 epoch、最后 epoch 为主检查点'), user(23, '本次定的是 A1 的实现方向')],
                         'not_written': '本草稿不写"配置冻结后即可训练"；训练放行另批，须四道门的依赖表与配置审查（附言第 21 行）',
                         'b1_parallel_with_training': {'value': None, 'status': '待裁定', 'user_original': [user(23, '是否允许 B1 实施与正式训练并行')]}},
        'items': items, 'runtime_items': runtime,
        'not_in_yaml': cl80['not_in_yaml_pending'],
        'production_read_config_for_reference': {'path': str(SOURCES['READ_CONFIG'][0]), 'sha256': SOURCES['READ_CONFIG'][1],
                                                 'keys': {k: rc[k] for k in ('past_len', 'future_len', 'max_num_agents', 'max_num_roads', 'max_points_per_lane', 'remove_outliers', 'starting_frame', 'load_data_workers', 'only_train_on_ego')},
                                                 'note': 'H5 写入时的读取配置；训练入口读 H5 时如何使用这些键待入口实现后核对'},
        'sources': {k: {'path': str(p), 'sha256': s} for k, (p, s) in SOURCES.items()},
    }
    raw('base_dataset_patched')
    line('base_dataset_patched', 65, "process_num = int(self.config.get('load_data_workers', 0))")
    line('base_dataset_patched', 528, 'np.random.shuffle(data_list)')
    line('base_model.py', 6, 'import wandb')
    js = (json.dumps(doc, ensure_ascii=False, indent=1) + '\n').encode('utf-8')
    with open(outdir / 'config' / 'RESOLVED_MODEL_CONFIG_v2_DRAFT.json', 'xb') as f:
        f.write(js)
    counts = {}
    for row in items + runtime:
        s = row['proposed_value']['status']
        counts[s] = counts.get(s, 0) + 1
    print(json.dumps({'sha256': hashlib.sha256(js).hexdigest(), 'items': len(items), 'runtime_items': len(runtime), 'proposed_status_counts': counts}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
