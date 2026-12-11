from pathlib import Path
import hashlib
import shutil
import zipfile

root = Path(__file__).resolve().parent.parent
source = root/'work'/'Real-Skillformer-Master'
output = root/'outputs'
output.mkdir(exist_ok=True)
files = sorted(p for p in (source/'diagnostics').rglob('*')
               if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc')
archive = output/'SkillFormer_Selection_Diagnostic.zip'
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
    for path in files:
        z.write(path, path.relative_to(source).as_posix())
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    assert len(z.namelist()) == len(files)
shutil.copyfile(source/'diagnostics'/'README.md', output/'README_诊断运行说明.md')
report = '''# 交付与验证记录

基于 GitHub 仓库 YatmingLuk/Real-Skillformer-Master，提交
f963a8d0d3bbb6aedde789d05acf1799cce59702。

ZIP 仅包含新增 diagnostics/ 目录，可直接解压到该版本仓库根目录。
没有修改原有模型、训练、数据处理文件；没有提交或推送到远端。

已实现用户要求的 11 项诊断流程，具体接口和运行顺序见 README。

验证：

- 13 项 NumPy 单元/集成测试全部通过，包括 toy 前向、统计和结果导出。
- diagnostics 全部 Python 文件编译检查通过。
- CLI --help 检查通过。
- Git 状态仅显示新增 diagnostics/；原受版本控制文件无 diff。
- ZIP 文件完整性检查通过，未包含缓存或测试临时数据。

验证边界：本机没有 PyTorch、nuPlan 原始数据、SkillFormer checkpoint 和 VAE 权重。
未实跑真实模型加载、GPU 前向、nuPlan pool 提取或正式实验。
测试通过不能替代真实环境中的首场景 baseline 一致性验收，也不构成 headroom 实证。

已核实的关键差异：真实 pool 有 Top-K 前 100-track cap，首尾时间过滤不保证中间帧完整；
当前模型是单模态固定 ego trajectory，使用 ADE 而非不存在的 NLL；旧诊断 M_oracle
与新 pool 不同；五档 performance tier 无可核实阈值，需外部提供标签。
'''
(output/'验证记录.md').write_text(report, encoding='utf-8')
print('Packaged files:', len(files))
print('Archive bytes:', archive.stat().st_size)
print('SHA256:', hashlib.sha256(archive.read_bytes()).hexdigest())
