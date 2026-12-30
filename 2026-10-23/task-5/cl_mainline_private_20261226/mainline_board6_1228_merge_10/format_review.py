from pathlib import Path
import hashlib,difflib
# Presentation only. Keep full r7 and first receipt, two missing sentence/row references and markup after the evidence block.
p=Path(__file__).resolve().parent
source=p/'MAINLINE_BOARD_6_20261228_r7.md'
target=p/'MAINLINE_BOARD_6_20261228_r7_2.md'
before=source.read_bytes()
print('before',hashlib.sha256(before).hexdigest(),'expected fe5b1ed216be76c38e745a8f6bc6dc9b926d952908f27829b0c318481841f132')
assert hashlib.sha256(before).hexdigest()=='fe5b1ed216be76c38e745a8f6bc6dc9b926d952908f27829b0c318481841f132'
s=before.decode('utf8')
line=s.splitlines()[324]
assert line=='| MTR | 41.234 / 仅交全窗 | 未交 | 未交 | 未交 |'
s=s.replace(line,line.replace('仅交全窗','仅交全窗〔[C105] 35，[C118][C303]〕'))
s=s.replace('only Wayformer improved over all ten.', 'only Wayformer improved over all ten 〔[C05][C100][C105][C118]〕.')
s=s.replace('<details>\n<summary>逐项文证与源文件摘要</summary>','**逐项文证与源文件摘要**')
assert s.endswith('\n\n</details>\n')
s=s[:-len('\n</details>\n')]
print('replacement',target.name,'supersedes layout draft',source.name,'only missing references and end markup')
d=''.join(difflib.unified_diff(before.decode('utf8').splitlines(True),s.splitlines(True),fromfile=source.name,tofile=target.name,n=1))
with (p/'records'/'format_review.diff').open('xb') as f:f.write(d.encode('utf-8'))
with target.open('xb') as f:f.write(s.encode('utf-8'))
print('diff',d)
print('MD',target.name,hashlib.sha256(target.read_bytes()).hexdigest())