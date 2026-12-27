在 241 上按全规模的菜单量了一次（造数，5,858 窗，299.6 万个替换）{{S first_read_two_kept/records/site/cost_full.txt}}：

|记录|每颗多用的时间|每颗多占的私有空间|
|---|---|---|
|`F_gain`|1.2 秒 {{E first_read_two_kept/records/site/cost_full.txt | F_gain 1.2 s}}|24.0 MB|
|`F_pick`|27.5 秒 {{E first_read_two_kept/records/site/cost_full.txt | F_pick 27.5 s}}|1.0 MB|

- 内存：各窗的菜单要多留到这两份算完，约 1.5 GB。拟合自己的上限是 12 GB {{L fit29/cl298_core.py | RSS_LIMIT_GB = 12.0}}；全规模走查同时在量整段的峰值，还没出来。
- 时间花在主结果封存以后，标签那时还在内存里，所以每颗开着标签的时间多大约半分钟。
