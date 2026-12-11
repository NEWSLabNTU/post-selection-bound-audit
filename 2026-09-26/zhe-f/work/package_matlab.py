from pathlib import Path
import json, zipfile, re

root = Path(__file__).resolve().parents[1] / 'outputs'
folder = root / 'HW1_MATLAB'
nb = json.loads((root/'HW1_Python_Colab.ipynb').read_text(encoding='utf-8'))
parts = []
active = False
for cell in nb['cells']:
    if cell['cell_type'] != 'markdown':
        continue
    text = cell['source']
    if text.startswith('## Problem 1'):
        active = True
    if text.startswith('## 综合验证'):
        active = False
    if active:
        parts.append(text)
derivation = '\n\n'.join(parts)
derivation = derivation.replace('符号代入使用 `sp.pi`，保留精确值；数值函数使用 `np.pi`。',
    'MATLAB 脚本用 `P = sym(pi)` 保留精确角度，使用 `double(subs(...))` 得到双精度数值。')
derivation = derivation.replace('接受题目指定的 $3\\times1$ 列向量，也兼容一维长度为 3 的数组；输出 $3\\times3$ 矩阵。没有调用容易混淆主动/被动约定的现成 Euler 转换函数。',
    'MATLAB 函数接受题目指定的 $3\\times1$ 列向量，输出 $3\\times3$ 矩阵，直接实现本题被动坐标变换。')
(folder/'HW1_解答过程.md').write_text('''# HW1 解答过程（MATLAB 配套）

对应代码：`HW1_solution.m`，包含全部小题、符号推导和验证。
本说明沿用先前 Python 解答的数学过程；MATLAB 主脚本中的英文注释也包含逐题过程，可由 `publish_HW1` 一起输出到 PDF。

约定：North–West–Up 右手系，被动变换 $v_b=T_{b/I}v_I$，所有角度使用弧度。
第三题主解遵从题目 3.1(a) 的初始对齐要求，文末另列图中径向角的换算。

''' + derivation, encoding='utf-8')
(folder/'使用说明.txt').write_text('''HW1 MATLAB 文件包

一、文件
1. HW1_solution.m：完整主脚本。覆盖 1.1–1.6、2.1–2.3、3.1–3.3，含英文解答过程、公式、计算及验证。
2. yawpitchroll2rotmat.m：题目 1.4 指定的函数。
3. rotmat2yawpitchroll.m：题目 1.5 指定的函数。
4. publish_HW1.m：运行主脚本，并用 MATLAB publish 生成 PDF。
5. HW1_解答过程.md：中文解答过程，便于阅读理解。

二、运行
需要 MATLAB 和 Symbolic Math Toolbox。解压后，把四个 .m 文件放在同一个文件夹。
在 MATLAB 中将这个文件夹设为 Current Folder，然后执行：

    HW1_solution

正常完成时应显示 ALL CHECKS PASSED.；这句话是预期成功标志，不是本地 MATLAB 实测记录。
最后的奇异姿态测试会产生两条 HW1:GimbalLock 警告，这是预期情况，不代表失败。

三、生成作业 PDF
在同一文件夹的 MATLAB 命令窗口执行：

    publish_HW1

将运行主脚本并生成 published/HW1_solution.pdf。
PDF 包括主脚本中的英文解答过程、代码、计算输出，以及通过 type 命令展示的两份函数源码。
发布入口设置 catchError=false，因此运算出错会停止，不会把带执行错误的文档当成成功输出。
导出后请打开 PDF 检查公式和分页，并补上你自己的姓名、学号等信息。
原作业要求 .m 文件和 PDF；运行后可提交四份 .m 及生成的 PDF。中文 .md 是辅助解答说明。
本文件包中尚不包含 MATLAB 实际生成的 PDF。

四、核对状态与约定
当前电脑没有 MATLAB，没有进行 MATLAB 实际执行或 publish 导出。
已核对 MATLAB 源码、文件依赖和数学转换；对应 Python 推导和数值结果此前已实际执行通过。
脚本内的符号断言、旋转矩阵回代及无滑动验证会在你运行 MATLAB 时执行。
这里不保证未经实测的 MATLAB 版本兼容性，也不把 Python 输出冒充 MATLAB 输出。

参考数值：
T = [0, 0.5, -0.8660254038;
     -0.7071067812, 0.6123724357, 0.3535533906;
      0.7071067812, 0.6123724357, 0.3535533906]
1.5 恢复角度 = [pi/2; pi/3; pi/4] = [90;60;45] 度。
1.6 相对位置 = [41.3; -97.6983288263; 198.8622552033] 米。
3.3 无滑动 = theta_dot = (R/rho)*gamma_dot。

第三题的图示径向角零点与文字初始对齐条件存在 pi/2 偏移。
主解选择文字要求，末尾给出了按图中角度定义时的矩阵；应按课堂约定选用。

五、官方文档
MATLAB publish（PDF、showCode、evalCode 等选项）：
https://www.mathworks.com/help/matlab/ref/publish.html
符号恒等式检查 isAlways：
https://www.mathworks.com/help/symbolic/sym.isalways.html
''', encoding='utf-8')

# Packaging checks: required files, function entry names, ASCII MATLAB sources,
# and presence of every numbered subsection. These are not MATLAB execution.
expected = {'HW1_solution.m','yawpitchroll2rotmat.m','rotmat2yawpitchroll.m','publish_HW1.m'}
assert expected == {p.name for p in folder.glob('*.m')}
for name in expected:
    src = (folder/name).read_text(encoding='utf-8')
    assert src.isascii(), name
    assert src.endswith('\n'), name
    if name != 'HW1_solution.m':
        first = src.splitlines()[0]
        assert re.search(r'\b'+re.escape(Path(name).stem)+r'\(', first), first
src = (folder/'HW1_solution.m').read_text()
for number in ['1.1','1.2','1.3(a)','1.3(b)','1.4','1.5(a)','1.5(b)',
               '1.6','2.1','2.2','2.3','3.1(a)','3.1(b)','3.1(c)',
               '3.1(d)','3.2(a)','3.2(b)','3.3(a)','3.3(b)','3.3(c)']:
    assert '%% '+number in src, number
assert 'type yawpitchroll2rotmat.m' in src
assert 'type rotmat2yawpitchroll.m' in src
archive = root/'HW1_MATLAB_Submission.zip'
with zipfile.ZipFile(archive, 'w', zipfile.ZIP_DEFLATED) as z:
    for path in sorted(folder.iterdir()):
        if path.is_file():
            z.write(path, 'HW1_MATLAB/'+path.name)
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
print('PASS: package contents, entry names, numbered coverage, and ZIP integrity.')
print('MATLAB execution: NOT performed (MATLAB unavailable).')
print(archive)
