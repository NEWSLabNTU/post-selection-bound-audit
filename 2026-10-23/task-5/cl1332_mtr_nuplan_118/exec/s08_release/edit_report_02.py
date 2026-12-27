from pathlib import Path
p = Path('total_1225/DRAFT_REPORT.md'); s = p.read_text(encoding='utf-8')
a = '\n\n## 九　要谁做什么'
assert s.count(a) == 1
s = s.replace(a, '\n6. **241 的 `/tmp` 里多了我的两个小文件。** 21:36 量硬盘时落的，各 1,109 字节，只有进程号和读写字节数；按规矩该放在我自己的目录里 [N05]。文件名是 `cl829_s1_3123731` 和 `cl829_s2_3123731`，没有删，等你点头。' + a)
p.write_bytes(s.encode('utf-8'))
