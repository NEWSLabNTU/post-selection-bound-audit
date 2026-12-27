import sys
from pathlib import Path
p1, p2 = Path('walk_body_1.md'), Path('walk_body_2.md')
def sub(p, pairs):
    t = p.read_text('utf-8')
    for a, b in pairs:
        n = t.count(a)
        print('observed', n, 'expected 1 |', a[:60])
        if n != 1: sys.exit(1)
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
sub(p1, [
 ("records/site241/b12_watch.txt | ALL HOLDS", "records/site241/b12_watch.txt | watch rc 0 \\| checks=26 failed=0".replace('\\|','|')),
 ("labels41.py | 'label_source_absent')}}", "labels41.py | 'label_source_absent') ## 2}}"),
 ("store41.py | aside(p)}}", "store41.py | aside(p) ## 2}}"),
])
sub(p2, [
 ("labels41.py | def scan(self}}", "labels41.py | def scan(self ## 2}}"),
 ("labels41.py | class Scene(dict)}}", "labels41.py | class Scene(pickle.Unpickler):}}"),
 ("**06 读过同样的文件都收了，07 再因为内容被拒就不大可能**：标签的五种核对只有历史那一份随种子不变", "**比的是同一批标签文件和同一份模型输入，06 都收了，07、08 就不会再因为内容被拒**，除非文件变了或盘坏了"),
 ("| 真账本预跑里三颗的历史是同一份输入 |", "| 三颗用同一份输入：真账本预跑 |"),
 ("| 无 | 只在本机 |\n| 53b", "| 无 | 没有专门杀过；起跑被拒以后再给：241 的 60 窗 |\n| 53b"),
 ("| **这一颗**；07、08 也起不来 | 241 的 60 窗 |", "| **这一颗**；07、08 也起不来 | 只在本机；第一版在 241 上走过 |"),
 ("| `P joint` 再给，写到 `a02` | 无 | 只在本机 |", "| `P joint` 再给，写到 `a02` | 无 | 写到 `a02`：241 的 60 窗；半途死掉没有专门试 |"),
 ("；盘满只在本机 |\n| 42", "，含造的写失败；真的盘满只在本机 |\n| 42"),
 ("单份最大约 150 MB | 预跑不落盘", " | 预跑不落盘"),
 ("|标签在 `/mnt/evo`，盘是机械盘还是固态我没有核|和运行目录同一块盘的小文件|二-7|", "|标签文件在 `/mnt/evo`，那块盘的快慢没有量过|几十个小文件|二-7|"),
 ("没有刹车、盘闲时约 2.6 小时，是推算", "没有刹车、盘闲时，光读盘约 2.6 小时，是推算"),
])
