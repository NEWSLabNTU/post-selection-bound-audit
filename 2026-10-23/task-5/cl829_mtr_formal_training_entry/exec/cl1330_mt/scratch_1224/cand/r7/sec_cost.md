在 241 上按全规模的菜单量了两次（造数，5,858 窗，299.6 万个替换）{{S first_read_two_kept/records/site/cost_full.txt}}：

|记录|每颗多用的计算时间（不含写盘）|每颗多占的私有空间|
|---|---|---|
|`F_gain`|1.2 秒 {{E first_read_two_kept/records/site/cost_full.txt | F_gain 1.2 s}}|24.0 MB|
|`F_pick`|27.5 秒 {{E first_read_two_kept/records/site/cost_full.txt | F_pick 27.5 s}}，第二次量是 29.5 秒 {{E first_read_two_kept/records/site/z06_1.txt | F_pick 29.5 s}}|1.0 MB|

- **时间**花在主结果封存以后，标签那时还在内存里，所以每颗开着标签的时间多大约半分钟。
- **内存**：各窗的菜单要留到这两份都存成，约 1.5 GB；有一份写不成，就留到这一颗结束。拟合里面有一道 12 GB 的上限 {{L fit29/cl298_core.py | RSS_LIMIT_GB = 12.0}}，超了会停在主结果封存以前；这两份能碍到主结果的只有这一条路。离上限还远：@PEAK@
