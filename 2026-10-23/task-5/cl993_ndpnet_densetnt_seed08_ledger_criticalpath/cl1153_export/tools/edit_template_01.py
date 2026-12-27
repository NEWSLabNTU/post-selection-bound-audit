from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'template.md'; s = p.read_text(encoding='utf-8')
for a, b in [('传输的情形是在 241 上用小的合成文件跑同一份程序试的；只有源库那几条用了真的 06 [N01]。', 'CL1153 的情形用 06 的前 12 窗试；CL1156 的情形在 241 上用小的合成文件试，跑的是同一份程序 [N01]。'),
             ('NDPNet 的三份按同样大小约 29.0 GB，放不进去；这三份派生件不删的话，NDPNet 的导出要换地方落 [N02]。', 'NDPNet 的三份若一样大，约 29.0 GB，写完就几乎不剩，低于你定的 10 GB 停线。所以 NDPNet 的导出要换地方落，或先由负责人决定这三份怎么处置 [N02]。')]:
    assert s.count(a) == 1; s = s.replace(a, b)
p.write_bytes(s.encode()); print('edited 2')
