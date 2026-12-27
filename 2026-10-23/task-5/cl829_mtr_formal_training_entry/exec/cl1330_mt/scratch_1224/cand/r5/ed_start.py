from pathlib import Path
p = Path(__file__).parent / 'sec_start.md'
t = p.read_text('utf-8')
i = t.index('- **两份可以同一次签。**'); j = t.index('\n', i)
t = t[:i] + '''- **两份可以同一次签，次序是这样：**
  1. 更正件定稿，先不签，把它给我。里面请写上清单摘要的全文和候选的文件名，两样都会核。
  2. 我把更正件的摘要填进候选，出一份新候选。脚本已经写好，用造的更正件和批示走通过 {{S first_read_two_kept/fill_lock46.py}}{{E first_read_two_kept/records/LOCK46_TRY_20261225.txt | checks failed 0}}。
  3. 批示里写明新候选的文件名或摘要 {{L first_read_two_kept/fill_ruling44.py | need(pin in text or source.name in text}}，负责人两份一起签。更正件定稿以后一个字节都不能再动，签字请写在另外的文件里。
- 放行期从批示写的那一分钟起算 72 小时。''' + t[j:]
p.write_text(t, 'utf-8', newline='\n')
