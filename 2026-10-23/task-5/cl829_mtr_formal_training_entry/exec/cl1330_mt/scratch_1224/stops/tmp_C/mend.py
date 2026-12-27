import sys
p=sys.argv[1]; t=open(p,encoding='utf-8').read()
def r(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
r('有外侧对象的窗，32 个在内对象都要至少有一帧有效历史，自车在当前帧有效，36 个特征都有限。','有外侧对象的窗，自车和 31 个在内对象都要至少有一帧有效历史，自车在当前帧有效；每一窗的 36 个特征都有限。')
r("'prelabel41.py:101 开标签前按同一容差比过；'+PRE","'prelabel41.py:101 开标签前先比过 18 列上下文；36 列在预跑里按同一容差比过；'+PRE")
r("触发时主结果已经比对通过，仍然封不了 F_product。')","触发时主结果已经比对通过，仍然封不了 F_product。R3 写的是 NDPNet、DenseTNT 的合同，MTR 自己的登记计划和附录 W 不在点名文件里；本区引 R3 的各条都是如此。')")
r("这些臂里 numpy 自己抛的错（机读清单里没有行）同样会挡住 F_product。')","这些臂里 numpy 自己抛的错（机读清单里没有行）同样会挡住 F_product。对照 '+R3+'61 \"not an all-or-nothing deletion of unrelated finite results\"。')")
open(p,'w',encoding='utf-8',newline='\n').write(t)
