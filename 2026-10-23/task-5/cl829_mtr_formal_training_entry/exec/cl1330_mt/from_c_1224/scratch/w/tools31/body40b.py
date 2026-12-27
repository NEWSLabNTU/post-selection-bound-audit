from pathlib import Path
p = Path(__file__).with_name('body40.py')
t = p.read_text('utf-8')
for a, b in (("{{L:projection39.py|class Held(K.Seed)}}、", "{{L:projection39.py|class Seed(K.Seed)}}、{{L:projection39.py|cl485_core.Seed.add from here on}}、"),
             ("投影、第 12b 项、终点误差、出手标志共 {{FAULTS}} 处人为报错 [C12]|", "投影、第 12b 项、终点误差共 17 处人为报错，出手标志另有 2 处 [C12]|"),
             ("逐窗累加的那几行是照登记的 `Seed.add` 重写的，不是调用它；对投影句子的那一行是 MTR 自己的", "逐窗累加的那几行是把登记的 `Seed.add` 照抄一遍，不是调用它；论文句子那一行的写法是 MTR 自己的")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
