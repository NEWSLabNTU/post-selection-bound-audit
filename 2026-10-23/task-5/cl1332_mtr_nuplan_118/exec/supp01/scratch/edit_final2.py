from pathlib import Path
S = Path(__file__).resolve().parents[1]
for p, pairs in ((S / 'report/DRAFT_r1.md', [
        ('没有发过 [N02]。\n- **自动串接。**', '没有发过 [N02]。06 已在 14:47:51 跑完 [C33]，现在用不上。\n- **查因程序改一行。** 每个动作只留自己那一行折线选择，不再留整批；判据和算法不变，在替身模型上逐动作全等 [C91]。\n- **自动串接。**'),
        ('和 07 相比有四处新东西', '和 07 相比有五处新东西')]),
        (S / 'report/SCAN_TEXT.txt', [('没有删除、没有终止进程、没有删服务器上的任何东西。', '没有删服务器上和交付里的任何东西，没有终止进程。本机测试脚本删过自己测试目录里的三种临时文件（两个标记文件，一份用来造坏例的合并结果）。')])):
    t = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    p.write_bytes(t.encode())
