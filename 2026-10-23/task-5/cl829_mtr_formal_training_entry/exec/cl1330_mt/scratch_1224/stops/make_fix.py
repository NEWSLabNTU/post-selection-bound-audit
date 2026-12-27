"""The corrections of the two checking readers and my own, as FIX.json. Usage: make_fix.py <rows folder> <FIX.json>"""
import json
import sys
from pathlib import Path

E = {e['id']: e for k in 'ABCDEF' for e in json.loads((Path(sys.argv[1]) / (k + '.json')).read_text('utf-8'))}
S = {}
def put(ids, **kw):
    for i in ids.split():
        assert i in E, i
        S.setdefault(i, {}).update(kw)
def more(ids, field, words):
    for i in ids.split():
        put(i, **{field: S.get(i, {}).get(field, E[i][field]) + words})
THREE = '这一颗的主结果 / 这一颗的交接 / 合并'
put('A-30', main_state='主表已写出 / 主表没写出', main_depends='看停在哪：1 时能写的成员已在 joint/aNN，状态 4、6 是没有主表，5 是没有补充表；10 时可能停在写盘以前，也可能写完主表以后在 joint41.py:43、:45 或 mtr_sink40.py:143-150 出错')
put('D-01 D-02 D-03 D-16 E-11 E-12 E-13 E-14', stops=THREE)
put('D-17', stops='这一颗的主结果 / 这一颗的交接 / 合并 / 只这一项分析 / 验收')
more('D-17', 'way_on', '；F_statistics 不在：两次 accept 才交接，合并验收在 check_extra42.py:223-224 必拒，那里没有 accept')
more('E-07', 'way_on', '；accept 以后合并验收仍必拒：C_product 不在而有 C 收条 :177，F_statistics :224，F_projection :195，F_profile :212，F_endpoint :220')
more('E-37 E-38 E-40 E-41 E-42 E-43', 'way_on', '；合并以后 check_extra42.py:194、:195 必拒，那里没有 accept')
more('E-46', 'way_on', '；合并以后 check_extra42.py:212 必拒，那里没有 accept')
more('E-49 E-50 E-52', 'way_on', '；合并以后 check_extra42.py:219、:220 必拒，那里没有 accept')
put('E-46 E-49 E-38', main_state='没封存（F 流里被接住，照样往下封存；E-46 的 C 那一份时已封存）')
put('E-03', way_on='什么都不用做，主表照写；合并验收退出码 1（check_extra42.py:193 措辞，:194 合并一级），那里没有 accept')
put('E-57', way_on='主表照写；合并验收退出码 1（check_extra42.py:194），那里没有 accept')
put('E-54 E-55 E-56', way_on='主表照写；合并验收退出码 1（check_extra42.py:219），那里没有 accept')
put('E-23', way_on='主表照写；合并验收按记录拒：F_statistics :224，F_projection :194、:195，F_profile 和 C_profile :212，F_endpoint :219、:220，C_product :177；没有 accept')
more('F-54', 'way_on', '；若是盘或内存一时出错，重起另写一个 aNN 就过')
put('F-65', way_on='重起能过的一类；F-54 里一时的盘错也是')
put('A-38', reached='not_after_open', main_state='没封存')
put('A-32 A-33 A-34 A-35', main_state='没封存（起步第一次查就拒；合并时只是重查）')
put('A-29', source=E['A-29']['source'].replace('release41.py:57', 'release41.py:56'))
put('F-56', source=E['F-56']['source'].replace('check_extra42.py:119', 'check_extra42.py:120'))
more('A-44', 'way_on', '；若是 store41.py:100 自己拒，则落到 unexpected，只给 end')
more('A-08', 'main_state', '（备用盘不在时可能已封存）')
more('B-12', 'way_on', '；标注文件：扫描已留在内存，可回 stage，文件换回对的字节才过')
put('A-55', source=E['A-55']['source'].replace('prelabel41.py:3', 'prelabel41.py:3-4', 1))
put('B-27', source=E['B-27']['source'].replace('order_view.py:4', 'order_view.py:4-5', 1))
put('B-36', source=E['B-36']['source'].replace('ledger41.py:4', 'ledger41.py:3-4', 1))
for i in 'F-09 F-10 F-55 F-18'.split():
    put(i, source=E[i]['source'].replace('REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md:42', 'REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md:40'))
put('F-19', source=E['F-19']['source'].replace('profile39.py:15', 'profile39.py:11'))
put('E-20', main_state='没封存（要紧的只有 F_product 还没写成的时候）')
put('D-33 D-34 D-35 E-58 E-62', main_state='不适用：首读没有一步调用它')
put('E-05', main_depends='依赖：匀速误差进可用性检查，检查不过这一颗就没有 W（同 C-27）；在 F 流里没被接住，停的是整颗')
put('E-12', main_depends='依赖：真值是主结果的输入，每个误差和收益都对它算')
def new(i, places, kind, meaning, source, main_depends, label_free, checked, note=''):
    return dict(id=i, members=[], places=places.split(), reached='after_open', kind=kind, condition='隐含的出错，不是一条写明的检查', meaning=meaning, source=source, stops=THREE,
                main_state='没封存', main_depends=main_depends, way_on='没有人接住：HOLD stage_failed，stage 一次，确定性的会再停，只剩 end', label_free=label_free, checked=checked, ties=False, note=note)
ADD = [
    new('G-01', 'fit29/cl259_core.py:94 fit29/independent.py:60', 'LABEL', 'N6 主方向的奇异值分解不收敛', '程序自设', '依赖：N6 进 W4、W2', '部分', '真账本和造数都走过'),
    new('G-02', 'fit29/cl244_core.py:73 fit29/independent.py:56', 'LEDGER', '岭回归的方程解不出', '程序自设', '依赖', '能：矩阵只由特征定，加了对角项，正定', '真账本和造数都走过'),
    new('G-03', 'fit29/cl259_core.py:39 fit29/cl259_core.py:50 fit29/cl172_analysis.py:55', 'LEDGER', 'N3、N4、可加性检验的最小二乘不收敛', '程序自设', '不依赖：描述性的臂和检验', '能：要分解的矩阵不含标签', '真账本和造数都走过'),
    new('G-04', 'fit29/independent.py:41', 'LEDGER', '一窗的十分位层和三档层都空', '附录 W', '依赖', '能', '真账本和造数都走过'),
    new('G-05', 'fit29/items18_k31.py:108 fit29/items18_k31.py:109 fit29/items18_k31.py:110 fit29/items18_k31.py:132 fit29/items18_k31.py:147', 'LEDGER', '标注那几行要用的名册栏目缺了或长度不合', '程序自设', '不依赖', '能：ledger41.py:109-113 开标签前逐窗查过', '造数走过（有标注的窗）'),
    new('G-06', 'fit29/items18_k31.py:60 fit29/items18_k31.py:62 fit29/items18_k31.py:80', 'LEDGER', '边界替换要用的名册栏目缺了，或收益个数不是 31 乘 L', '程序自设', '不依赖', '能', '真账本和造数都走过'),
    new('G-07', 'seed41.py:84', 'LABEL', '最大差不是有限数时取整出错', '程序自设', '依赖', '能：labels41.py:280-284 先拒', '造数走过'),
    new('G-08', 'seed41.py:100 seed41.py:102', 'LABEL', '标注条目的样子不对时在具名的拒绝旁边先出错', '程序自设', '不依赖', '能：labels41.py:307 定死了样子', '造数走过'),
]
Path(sys.argv[2]).write_text(json.dumps(dict(set=S, drop=[], add=ADD), ensure_ascii=False, indent=1) + '\n', 'utf-8', newline='\n')
print('corrected', len(S), 'added', len(ADD))
