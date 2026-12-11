from pathlib import Path
import json
import re

root = Path(__file__).resolve().parent
repos = {
    'U': ('vita-epfl/UniTraj', 'UniTraj'),
    'E': ('a-pru/emp', 'emp'),
    'M': ('sshaoshuai/MTR', 'MTR'),
    'F': ('jchengai/forecast-mae', 'forecast-mae'),
    'S': ('a-pru/seam', 'seam'),
    'H': ('a-pru/sharp', 'sharp'),
    'D': ('MKnoche/DONUT', 'DONUT'),
}
refs = {}
for key, (repo, folder) in repos.items():
    commit = json.loads((root / 'sources' / folder / 'commit.json').read_text(encoding='utf-8-sig'))
    sha = commit['sha']
    repos[key] = (repo, folder, sha)
    refs[f'{key}-commit'] = f'https://github.com/{repo}/commit/{sha}'
    refs[f'{key}-readme'] = f'https://github.com/{repo}/blob/{sha}/README.md'
    if (root / 'sources' / folder / 'LICENSE').exists():
        refs[f'{key}-license'] = f'https://github.com/{repo}/blob/{sha}/LICENSE'
    refs[f'{key}-tree'] = f'https://github.com/{repo}/tree/{sha}'

code = {
    'U-reg': ('U', 'unitraj/models/__init__.py', 1, 29),
    'U-select': ('U', 'unitraj/datasets/base_dataset.py', 597, 643),
    'U-convert': ('U', 'unitraj/models/base_model/base_model.py', 429, 446),
    'U-stream': ('U', 'unitraj/models/base_model/base_model.py', 464, 723),
    'U-auto-cfg': ('U', 'unitraj/configs/method/autobot.yaml', 26, 26),
    'U-way-cfg': ('U', 'unitraj/configs/method/wayformer.yaml', 34, 34),
    'B-auto': ('U', 'unitraj/models/autobot/autobot.py', 1, None),
    'B-way': ('U', 'unitraj/models/wayformer/wayformer.py', 24, 138),
    'E-cfg': ('U', 'unitraj/configs/method/EMP.yaml', 14, 33),
    'E-model': ('U', 'unitraj/models/emp/emp.py', 118, 205),
    'E-dec': ('U', 'unitraj/models/emp/layers/multimodal_decoder_emp.py', 1, None),
    'E-wrap': ('U', 'unitraj/models/emp/trainer_forecast.py', 101, 120),
    'E-data': ('E', 'src/datamodule/av2_extractor.py', 16, 137),
    'M-cfg': ('U', 'unitraj/configs/method/MTR.yaml', 1, 64),
    'M-model': ('U', 'unitraj/models/mtr/MTR.py', 83, 657),
    'M-output': ('U', 'unitraj/models/mtr/MTR.py', 780, 798),
    'M-native': ('M', 'mtr/datasets/waymo/waymo_dataset.py', 169, 208),
    'M-train': ('M', 'docs/TRAIN_EVAL.md', 1, None),
    'F-cfg': ('U', 'unitraj/configs/method/forecast.yaml', 14, 32),
    'F-mae-cfg': ('U', 'unitraj/configs/method/MAE.yaml', 14, 31),
    'F-model': ('U', 'unitraj/models/fmae/model_forecast.py', 85, 146),
    'F-dec': ('U', 'unitraj/models/fmae/layers/multimodal_decoder.py', 1, None),
    'F-wrap': ('U', 'unitraj/models/fmae/trainer_forecast.py', 90, 104),
    'F-data': ('F', 'src/datamodule/av2_extractor.py', 16, 137),
    'S-cfg': ('U', 'unitraj/configs/method/SEAM.yaml', 1, None),
    'S-data': ('S', 'src/datamodules/av2_dataset.py', 12, 149),
    'S-model': ('U', 'unitraj/models/seam/seam.py', 197, 358),
    'S-wrap': ('U', 'unitraj/models/seam/pl_modules.py', 187, 204),
    'H-cfg': ('U', 'unitraj/configs/method/SHARP.yaml', 1, None),
    'H-data': ('H', 'src/datamodules/av2_dataset.py', 12, 142),
    'H-model': ('U', 'unitraj/models/sharp/sharp.py', 312, 350),
    'H-wrap': ('U', 'unitraj/models/sharp/pl_modules.py', 197, 213),
    'D-data': ('D', 'datasets/argoverse_v2_dataset.py', 216, 285),
    'D-attn': ('D', 'layers/donut_attentions.py', 232, 251),
    'D-args': ('D', 'predictors/donut.py', 539, 559),
    'D-forward': ('D', 'predictors/donut.py', 172, 288),
    'D-prob': ('D', 'predictors/donut.py', 432, 491),
    'D-layer': ('D', 'modules/donut_layer.py', 96, 131),
    'D-train': ('D', 'train_donut.py', 25, 79),
}
for label, (key, path, first, last) in code.items():
    repo, folder, sha = repos[key]
    lines = (root / 'sources' / folder / path).read_text(encoding='utf-8-sig').splitlines()
    assert first <= len(lines), (label, first, len(lines))
    if last is not None:
        assert last <= len(lines), (label, last, len(lines))
    anchor = f'#L{first}' + (f'-L{last}' if last is not None and first != last else '')
    refs[label] = f'https://github.com/{repo}/blob/{sha}/{path}{anchor}'

refs.update({
    'E-paper': 'https://arxiv.org/html/2409.16154v1',
    'F-paper': 'https://arxiv.org/html/2308.09882v1',
    'S-paper': 'https://arxiv.org/html/2603.01864v1',
    'H-paper': 'https://arxiv.org/html/2603.28091v1',
    'D-paper': 'https://openaccess.thecvf.com/content/ICCV2025/papers/Knoche_DONUT_A_Decoder-Only_Model_for_Trajectory_Prediction_ICCV_2025_paper.pdf',
    'M-paper': 'https://arxiv.org/html/2209.13508v2',
    'M-releases': 'https://github.com/sshaoshuai/MTR/releases',
    'W-board': 'https://waymo.com/open/challenges/2024/motion-prediction/',
    'A-task': 'https://argoverse.github.io/user-guide/tasks/motion_forecasting.html',
    'A-history': 'https://www.argoverse.org/priorCompetitions.html',
    'A-board': 'https://eval.ai/web/challenges/challenge-page/1719/leaderboard/4098',
    'N-board': 'https://www.nuscenes.org/prediction?externalData=all&mapData=all&modalities=Any',
    'N-tutorial': 'https://www.nuscenes.org/tutorials/prediction_tutorial.html',
    'N-plan': 'https://www.nuscenes.org/',
    'X-hptr': 'https://github.com/zhejz/HPTR',
    'X-qcnet': 'https://github.com/ZikangZhou/QCNet',
    'X-simpl': 'https://github.com/HKUST-Aerial-Robotics/SIMPL',
})

report = root / 'REPORT_CL187.md'
body = report.read_text(encoding='utf-8').split('<!-- SOURCE_REFERENCES -->')[0]
used = set(re.findall(r'\[([A-Z]-[\w-]+)\]', body))
assert not used - refs.keys(), used - refs.keys()
definitions = '\n'.join(f'[{key}]: {refs[key]}' for key in sorted(used))
report.write_text(body + '<!-- SOURCE_REFERENCES -->\n\n' + definitions + '\n', encoding='utf-8')
print(f'Validated {len(used)} source references; all cited local source line ranges exist.')
print(f'Report: {report.stat().st_size} bytes')
