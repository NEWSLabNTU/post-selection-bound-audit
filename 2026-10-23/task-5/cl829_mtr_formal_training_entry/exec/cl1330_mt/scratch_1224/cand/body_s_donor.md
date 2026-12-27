# MTR WOMD：存 S_donor 一列，新的程序清单和放行件候选

Tier 1 - 若有错，更正件会钉住错的程序，起跑前被放行检查拒掉；或 S_donor 的那个界读完算不出来，读之前都能改正 {{N 分级与范围说明}}。
Action: none

写于 {{NOW}}，MTR WOMD（241）。答的是 12-24 22:43 转来的六点 {{E first_read_s_donor/records/RULING_20261224_2243.txt | S_donor 那一列，存}}；负责人的原话是“存” {{S cl1344_mtr_womd_s_donor_20261224/OWNER_S_DONOR_STORE_20261224.txt}}。**这份不是放行，首读没有批。** 只用自造数据，没有打开标签和标注，没有报账本里的任何读数。

## 一、结论

@@CONCLUSION@@

## 二、新旧程序的不同（给更正件用）

|文件|旧摘要|新摘要|改了什么|
|---|---|---|---|
@@FILES@@

- 别的 77 份一个字节没动，包括登记页绑住的 `projection39.py`、`endpoint36.py` 和 `fit29` 整夹。
- **这一列是什么。** 名字 `Sdonor_choice`，每窗一个数：供体窗（`cl259_core.first_donor`）的菜单里第几个替换，按那张菜单的顺序从 0 数；-1 是没有起作用。选的时候用的是**本窗**的预测残差，取预测增益最大的那个，并列取第一个。
- 它原样抄自拟合结果 {{L staged_r11.py | Sdonor_choice=z.fit.donor_choice}}，拟合、修正、选择、已有的各列都没有动。它放在 `F_statistics` 里，是私有记录，合并的那一步不读它，主表里没有它。

## 三、验收

计划 `ACCEPTANCE_PLAN_r4.md` 的摘要在第一次运行以前记下 {{S first_read_s_donor/ACCEPTANCE_PLAN_r4.md}}。

@@ACCEPT@@

## 四、给更正件的话

更正件除了换程序清单的摘要，请一并写进这几条：

1. **C3 第三条里“donor scene's chosen replacement”指的是哪一个** {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | the donor scene's S0 and the donor scene's chosen replacement}}。照字面可以读成“S 给供体窗选中的那一个”，那是另一个东西。应写明：S_donor 给**本窗**选中的、供体菜单里的那个替换，也就是存下的这一列。
2. **没有起作用的窗怎么算。** 登记页没有写。这种窗 S_donor 的轨迹就是修正后的 S0，所以损失的界是本窗 S0 的位移一项，相对 C-eval 的增量是 0。每窗都照三项之和加，界会大出很多。
3. **算这个界要什么。** 登记页说只从两份存下的预测账本算 {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | bounds on the difference between the two ledgers are computed from the two stored prediction ledgers}}。实际还要这一列（正式读取的私有记录），和不带标签的历史文件（用速度找出供体窗）。预测残差不用存。
4. **12-24 的真账本预跑和两个容差是用上一版程序做的。** 不用重做：正式读取在开标签以前自己会再跑一遍免标签的检查。
5. 登记页其余各条照旧有效。
6. 值守页禁挪清单加上新的程序文件夹 `/home/thsxw/mtr_womd_first_read_5/code`。值守页的 12 处更正和措辞更正，上一份交付第六节已经列过 {{E first_read_final/DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | ## 六、更正}}。

@@CANDIDATE@@

@@GROUP@@

## 七、另外几句

- 本机的 VPN 又断过一次：23:07 连 241 超时，442 那条显示连着，但只出不进。只重拨了这一条，一次接通，没有动 WiFi 和 215 {{E net_tools/records/reconnect_20261224_231228_vpn442_only.txt | rasdial NEWSLAB442 exit 0}}。241 上的运行挂在 tmux 里，没有受影响。
- 241 上只用 9、10、12、13、14、19、20、23 号核，没有碰 NDPNet 的核和目录。没有删任何东西。登记页、签字件、解锁文件、已交付的程序都没有动。
