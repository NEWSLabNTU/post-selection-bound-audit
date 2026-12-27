"""template.md: the third request is taken out, CL1187 section 4 already gives seeds 07 and 08 to 118 and lets 243 run 07 as a filler; a sentence under the risks says so."""
import re
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'template.md'; a = p.read_bytes().decode('utf-8'); n = len(re.findall(r'^3\. \*\*定一句：243 .*\n', a, re.M)); assert n == 1
a = re.sub(r'^3\. \*\*定一句：243 .*\n', '', a, flags=re.M)
for x, y in (('## 1. 请你做的三件事', '## 1. 请你做的两件事'), ('- NDPNet 在卡上不逐位重复，', '- **243 的填空会和这份包重复算 07。** 243 的 06 零幅 N2 没批下来之前、做完以后，都照已批的次序做 07 的零幅 N1，这是 CL1187 第 4 节写明的填空 [C01]。我不改它，只是不让那张卡空着；243 真正的下一项是 06 的 0.1 m 子集，我接着备 [N01]。\n- NDPNet 在卡上不逐位重复，')): assert a.count(x) == 1, x; a = a.replace(x, y)
p.write_bytes(a.encode('utf-8')); print('done')
