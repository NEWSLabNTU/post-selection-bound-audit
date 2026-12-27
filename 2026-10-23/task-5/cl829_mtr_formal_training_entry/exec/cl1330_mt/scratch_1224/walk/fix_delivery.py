"""Exchanges sentences of the delivery draft; each old text has to stand there once. Nothing is written if one does not."""
from pathlib import Path
p = Path(__file__).with_name('delivery_body.md')
t = p.read_text('utf-8')
R = [
 ('那以后两份文件又照三位核查员和这 26 条改过，所以**它没有看过定稿**。', '那以后两份文件又改过：先照三位核查员，再照这 26 条，最后另三位核查员把改过的句子又核一遍，还改了 20 处。所以**它没有看过定稿**。'),
 ('不会，造了八种空法，都写得出、收得下。比值没有第二套算法，这一半对', '不会，几种空法都造过，都写成空值，照常封存 {{E scratch_1224/walk/judge/out/toy07.txt | all six empty}}。比值没有第二套算法，这一半对'),
 ('走查表第五节列了 241 上 12 个文件夹，合并做完以前都不能挪、不能清。', '走查表第五节列了 241 上 12 个文件夹，合并做完以前都不能挪、不能清。要紧的是账本分片：清单还在而分片没了，起跑时发现不了，标签打开以后才停 {{L release41.py | tables behind the digests (ledger41 checks them) and whether every shard is there;}}。'),
 ('{{S external_review/run2/ANSWER.md}} 发给 `gpt-6.3-astra`，', '发给 `gpt-6.3-astra`，'),
 ('只发了一次 {{E external_review/run2/RECEIPT.json | "status": "completed"}}。', '只发了一次 {{E external_review/run2/RECEIPT.json | "status": "completed"}}。原文在 `external_review\\run2\\ANSWER.md` {{S external_review/run2/ANSWER.md}}。'),
 ('{{E external_review/run2/SCAN.txt | CLEAN}}', '{{E external_review/run2/SCAN.txt | RESULT CLEAN}}'),
 ('（22,921,728,000 和 54,210,834,432 字节）。', '（22,921,728,000 和 54,210,834,432 字节） {{E c_drive/DELETE_REAL_20261224.txt | "free_on_the_drive": 22921728000}}{{E c_drive/DELETE_REAL_20261224.txt | "free_on_the_drive": 54210834432}}。'),
]
bad = [a[:40] for a, _ in R if t.count(a) != 1]
print('wrong', bad)
if not bad:
    for a, b in R:
        t = t.replace(a, b)
    p.write_text(t, 'utf-8')
    print('written')
