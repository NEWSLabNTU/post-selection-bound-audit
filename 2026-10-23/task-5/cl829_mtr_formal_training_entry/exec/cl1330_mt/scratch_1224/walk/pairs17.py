A, B, E = 'walk_body_1.md', 'walk_body_2.md', 'evi_body_2.md'
R = {A: [
 ('程序会从盘上重读标注文件', '程序会从盘上重读标注文件。第二次停下若写 `label_order`，再回也没有用（只有标注读完那一瞬间内存不够才会这样） {{L labels41.py | need(self.used == [\'scan\'], \'label_order\') ## 2}}'),
 ], B: [
 ('| 误拒：要人，负责人看过 `CHECK` 可放行；数据不丢 |',
  '| 误拒：要人，负责人看过 `CHECK` 可放行；数据不丢。**也可能误收**：投影的命中数、偏差和 12a 的数值，验收不重算 {{L check_records42.py | Tied to the seed by the header alone, not by value:}}，写错而形状和窗数都对，照收，事后不用标签查不出来；主结果不受影响。今天在本机用造的数手算过投影的四组命中数、偏差各时点的均值和 12a 的四个比值，都和记录一致 {{E scratch_1224/walk/judge/out/toy15c.txt | raw IDs by hand}} |'),
 ]}
