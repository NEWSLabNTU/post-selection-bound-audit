"""Builds QUESTION.md and request.json for the one external review from the finished walk, evidence list and release draft.
Usage: make_question42.py <walk> <evidence> <release draft> <new folder>   The folder must not exist; consult.py is copied into it. Sends nothing.
Left out: the claims blocks and their tags. Replaced: paths, host, account and user number of the server."""
import json
import re
import sys
from hashlib import sha256
from pathlib import Path

walk, evidence, draft, new = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
HERE = Path(__file__).resolve().parent
sha = lambda b: sha256(b).hexdigest()

HEAD = """# 复核请求：一次性读取之前的走查表、证据清单和放行草稿

**只有一个问题：请找出“花费之后才会出错、而我们没走过的步骤”。**

花费指：某一颗种子的评估标签一旦打开（文件里写作 `ACCESS_<颗>.jsonl` 写成），这一颗就只有这一次，不能再读。三颗种子依次各读一次，然后合并。没走过指：下面走查表里没有列出，或者列了，但“哪次跑过”一栏把它说成跑过、而按表里写的情形其实没有盖住。

请逐条列出，每条写：

1. 是哪一步，发生在标签打开之后的什么位置；
2. 在什么具体情形下会出错；
3. 依据：下面材料里的哪一行、哪一句，或者哪两处对不上。拿不准是不是真的，请写明缺什么材料才能判断；
4. 出错的代价：丢掉这一颗、要人处理但数据不丢、还是只耽误；
5. 能不能在不打开标签的前提下先查出来，怎么查。

请按代价从重到轻排。走查表第二节已经列出的二十几条不用重复，除非你认为它的说法、代价或建议是错的。不需要评价文风、统计方法、研究设计，也不需要总结材料。没有找到就直接说没有找到，并说明你逐段看过哪些。请用中文回答。

## 材料怎么给的

- 甲：走查表全文。乙：证据清单全文。丙：放行草稿全文，按键排开；写着 TO_BE_FILLED 的格还没有填。
- 甲、乙里原来的出处标记和文末的出处表已经去掉。`文件名:行号` 指程序的行；**程序本身没有附上**，需要看程序才能判断的地方，请说要看哪个文件的哪一段。
- 服务器上的路径、主机名、账号已经换成方括号里的代称：[home] 和 [evo] 是同一台服务器上的两块盘。
- 这不是放行，读取没有批准；材料里没有任何标签，也没有任何读数。

"""


def scrub(t):
    t = t.replace('/mnt/evo/thsxw', '[evo]').replace('/home/thsxw', '[home]').replace('/mnt/evo', '[evo]').replace('newslab-server-241', '[host]')
    t = t.replace('`/home`', '`[home]`').replace('from139', 'from_host2').replace('mtr_formal_241', 'mtr_formal')
    t = re.sub(r'(?<![\d.:_])241(?![\d_])', '服务器', t)
    return re.sub(r' ?服务器 ?', '服务器', t)


def page(p):
    t = p.read_text('utf-8')
    head, mark, _ = t.partition('\n```claims\n')
    if not mark or '{{' in head:
        sys.exit('WRONG no claims block, or an open mark: ' + p.name)
    return scrub(re.sub(r' ?\[[CN]\d+\]', '', head)).rstrip('\n') + '\n'


d = json.loads(draft.read_bytes())
d['uid'] = '[number]'
parts = [('甲：走查表', walk, page(walk)), ('乙：证据清单', evidence, page(evidence)),
         ('丙：放行草稿', draft, scrub(json.dumps(d, ensure_ascii=False, indent=1)) + '\n')]
text = HEAD
for name, p, body in parts:
    text += '===== %s 开始（原件 SHA-256 %s） =====\n%s===== %s 结束 =====\n\n' % (name, sha(p.read_bytes()), body, name)
text += '请现在回答那一个问题。\n'
new.mkdir()
sender = (HERE / 'consult.py').read_bytes()
if sender.count(b'max_output_tokens=100000') != 1:
    sys.exit('WRONG cap in consult.py')
(new / 'consult.py').write_bytes(sender.replace(b'max_output_tokens=100000', b'max_output_tokens=128000'))
(new / 'QUESTION.md').write_text(text, 'utf-8', newline='\n')
body = json.dumps(dict(model='gpt-6.3-astra', reasoning=dict(effort='max'), max_output_tokens=128000, background=True,
                       input=(new / 'QUESTION.md').read_text(encoding='utf8')), ensure_ascii=False).encode()
(new / 'request.json').write_bytes(body)
print('QUESTION.md', len(text.encode()), 'bytes', sha(text.encode()))
print('request.json', len(body), 'bytes', sha(body))
for name, p, b in parts:
    print(name, len(b.encode()), 'bytes; digits left of the host name:', len(re.findall('newslab|thsxw|1000090|from139|formal_241', b)), 'expected 0')
