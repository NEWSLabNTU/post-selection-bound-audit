"""The numbers of the look at 241 of 13:22 into the parts; the look itself is y05_1.txt, laid out in TIES_241.txt."""
import re
from pathlib import Path
N = Path(__file__).resolve().parent
S = N.parents[1] / 'first_read_s_donor/records/stops47'
R = 'first_read_s_donor/records/stops47/'
t = (S / 'TIES_241.txt').read_text('utf-8')
led = {}
for s, x in re.findall(r'^ledger (\d+) (.*)$', t, re.M):
    led[s] = dict(re.match(r'(\S+) (.*)$', y).groups() for y in x.split(' | '))
assert len(led) == 3 and all(d['windows'] == '5858' and d['inputs'] == '3150786' and d['equal_groups'] == '0' and d['windows_replacement_equals_S0'] == '0'
                             and d['inputs_whose_six_hold_equal_paths'] == '0' and d['S0_top1_outside_its_six'] == '0' for d in led.values())
assert len(re.findall(r'^projection \d+ held for 15 made-up truths \| broken \{\} \| largest excess mm 0\.0$', t, re.M)) == 3
assert '\ntruths 34 | through 34 | ' in t and len(re.findall(r'^truth .* unequal 0 ', t, re.M)) == 34
look = (S / 'y05_1.txt').read_text('utf-8')
assert len(re.findall(r's joint \w+ \{.*"through": true, "status": 0', look)) == 9 == look.count(' s joint ')
ROW = '|%s|5,858|%s|**0**|0|0|%s {{E ' + R + 'TIES_241.txt | ledger %s windows}}|'
new = dict(
    TIES='|颗|窗|有可换对象的窗|有逐位相同替换预测的窗|有替换与 S0 逐位相同的窗|留下的六条里有相同轨迹的输入|最高概率有并列的输入|\n|---|---|---|---|---|---|---|\n'
         + '\n'.join(ROW % (s[-2:], '{:,}'.format(int(d['with_candidates'])), d['inputs_with_tied_top_probability'], s) for s, d in sorted(led.items()))
         + '\n\n每颗把 3,150,786 次输入的预测全部读过。08 那一次概率并列，照登记取编号最小的，不停；它也不是两条预测相同。',
    PROJ='三颗真账本各配 15 种造数真值，每窗每个删除都成立，没有一次超出 {{E ' + R + 'TIES_241.txt | projection 20261006 held for 15}}；造数整读也走过',
    BIT='真账本配 15 种造数真值，三颗共 45 次，每次 5,858 窗；已走完 34 次，没有一样不等 {{E ' + R + 'TIES_241.txt | truths 34}}。两套的门槛最多差 3.9e-11。离边最近的几处：测试窗的得分离门槛 2.0e-6；菜单里最好与次好的替换差 5.5e-9 毫米；'
        '参数格的效用离并列容许的边 1.4e-5 毫米；训练窗的得分离门槛 3.2e-10（N6 按米，S 按毫米）{{E ' + R + 'TIES_241.txt | nearest to deciding otherwise}}。最近的一处也有两套之差的 8 倍。',
    TIESHORT='三颗正式账本各 5,858 窗全部数过，有逐位相同替换预测的窗，三颗都是 **0** {{S ' + R + 'TIES_241.txt}}。',
    PROJSHORT='三颗真账本各配 15 种造数真值，每窗都成立，没有一次超出。',
    BITSHORT='真账本上已走完 34 次（共 45 次），没有一样不等。',
    RUNNING='''都在 241 上，出来以后另报一句，这份文件不动。
- **15 种造数真值配三颗真账本。** 45 次里走完 34 次，合并 15 次里走完 9 次，全过 {{S ''' + R + '''y05_1.txt}}。其余推算 14:15 前后走完。
- **全规模造数走查（最终程序）。** 排在它后面，推算 16:00 前后有结果。登记要的那一次以它为准。第 1 件若定了改，它要用改后的程序重跑。
- **真账本配造数真值，从正式入口走到合并验收。** 11:11 开始，正在免标签那一遍；同一遍 24 日用了 9.3 小时，所以最早今晚有结果。''')
p = N / 'parts_1225.md'
parts = dict(re.findall(r'^@@(\w+)\n(.*?)(?=^@@[A-Z0-9]+\n|\Z)', p.read_text('utf-8'), re.S | re.M))
parts['CONCLUSION'] = re.search(r'^@@CONCLUSION\n(.*)\Z', (N / 'parts_final.md').read_text('utf-8'), re.S | re.M)[1]
a = '- 全规模造数走查：（待写）'
assert parts['ACCEPT'].count(a) == 1 and parts['CORRECTION'].count('（待写）') == 1
parts['ACCEPT'] = parts['ACCEPT'].replace(a, '- 全规模造数走查还没有开始，排在 241 的走查后面，推算 16:00 前后有结果。')
parts['CORRECTION'] = parts['CORRECTION'].replace('（待写）', '这样的一遍正在 241 上跑，最早今晚有结果。')
b = '造，指造数整读走过，没停；'
assert parts['LEGEND'].count(b) == 1
parts['LEGEND'] = parts['LEGEND'].replace(b, '造，指本机用 15 种造数真值整读走过 {{S ' + R + 'hostile_1.txt}} {{S ' + R + 'hostile_2.txt}} {{S ' + R + 'hostile_4.txt}} {{S ' + R + 'hostile48_5.txt}} {{S ' + R + 'hostile48_6.txt}}，除了 F-27 那一种都没停；')
parts.update(new)
p.write_text(''.join('@@%s\n%s\n' % (k, v.strip('\n')) for k, v in parts.items()), 'utf-8', newline='\n')
q = N / 'fill_1225.py'; u = q.read_text('utf-8')
c = "    assert n == (2 if k == 'RAN' else 1), (k, n)"
assert u.count(c) == 1
q.write_text(u.replace(c, "    assert n == (2 if k in ('RAN', 'NB') else 1), (k, n)"), 'utf-8', newline='\n')
q = N / 'body_1225.md'; u = q.read_text('utf-8')
c = '没有报账本里的任何读数。'
assert u.count(c) == 1, u.count(c)
q.write_text(u.replace(c, '除了主线要的相同预测的个数，没有报账本里的任何读数。'), 'utf-8', newline='\n')
print('ok')
