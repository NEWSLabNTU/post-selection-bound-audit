from pathlib import Path
p = Path('total_1225/DRAFT_REPORT.md'); s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
a = '\n## 九　要谁做什么'
assert s.count(a) == 1
s = s.replace(a, '8. **我把自己定的一条空间线放宽过一次。** 我的部署工具在 `/home` 剩余不到 250 GiB 时拒绝写。N6 试跑部署时只剩约 246 GiB，我改成 230 GiB 才放上去，写进去的只有程序文件 [N05]。230 是全量演练一直用的那条线 [N05]。\n' + a)
b = '|四次读取，逐次签|负责人。上面都齐了再请|'
assert s.count(b) == 1
s = s.replace(b, b + '\n|删 241 `/tmp` 里我的那两个小文件|负责人点头|')
p.write_bytes(s.encode('utf-8'))
