# MTR WOMD：存 S_donor 一列的新程序，和开标签以后会停的检查

Tier 1 - 若有错，更正件会钉住错的程序，或首读读过标签后停在一条没列出来的检查上；首读批示以前都能改正 {{N 分级与范围说明}}。
Action: none

写于 {{NOW}}，MTR WOMD（241）。答的是三件：12-24 22:43 转来的六点 {{E first_read_s_donor/records/RULING_20261224_2243.txt | S_donor 那一列，存}}；统筹 12-25 早上要加的一节 {{E first_read_s_donor/records/RULING_20261225_TIES.txt | 开标签以后，程序里每一处会停下一颗}}；主线总表的两份说明 {{S cl_mainline_mtr_correction_20261225/NOTE_TO_MTR_SESSION_POSTLABEL_STOPS_20261225.md}}{{S cl_mainline_mtr_correction_20261225/NOTE_TO_MTR_SESSION_S_DONOR_AND_MEMBERSHIP_20261225.md}}。**这份不是放行，首读没有批。** 没有打开标签和标注，没有报账本里的任何读数。

## 一、结论

@@CONCLUSION@@

## 二、开标签以后会停的检查

@@SEC2@@

### 7. 这张表怎么来的

- 脚本先把程序里每一处 `need`、`check`、`raise`、`assert`、`sys.exit` 都抽出来，1,005 个位置，每个位置归一条 {{S first_read_s_donor/records/stops47/STOPS_FINAL.tsv}}。
- 六路分头写每条的后果和出处，再由一路逐条反驳、一路查漏。反驳出 33 处不对，已改；漏的是一般报错那一类（分解不收敛、缺栏目），补了 8 条，附表里是 G 开头的。
- 附表是短表。条件原文和更长的说明在长表里，编号相同 {{S first_read_s_donor/records/stops47/STOPS_LONG.md}}。

## 三、新程序：只多存 S_donor 一列

|文件|旧摘要|新摘要|改了什么|
|---|---|---|---|
@@FILES@@

- 程序清单 80 个文件，摘要 `33a89aafad01e8435ae91177e37cb0511d766ed9995edfe2e9c5d9697ed2f497` {{S first_read_s_donor/PROGRAMS_MTR_WOMD_20261225.json}}，原来是 `6915eaf0dbde1425261c97088cd8d5d223a0cddd4215029c8c5492889184ce76` {{S first_read_final/PROGRAM_LIST_MTR_WOMD_FIRST_READ_20261224.json}}。逐个文件对照由脚本生成 {{S first_read_s_donor/records/PROGRAMS_OLD_NEW_20261225.txt}}：别的 77 份一个字节没动，主线总表点名的 `fit29` 整夹、`seed41.py`、`labels41.py`、`prelabel41.py`、`projection39.py`、`endpoint40.py` 都在里面 {{E first_read_s_donor/records/PROGRAMS_OLD_NEW_20261225.txt | changed among them []}}。
- “进出六个”照主线总表的答复：只要个数，不改程序。
- **这一列是什么。** 名字 `Sdonor_choice`，在 `F_statistics` 里，每窗一个双精度数。供体窗（`cl259_core.first_donor`）的菜单里第几个替换，按那张菜单的顺序从 0 数，-1 是没有起作用；编号和“没有”的写法与 `S_choice` 相同，但数的是供体窗的菜单 {{E first_read_s_donor/code/staged_r11.py | Sdonor_choice = index among the replacements of the donor window}}。就是登记页 C3 那条界要的“供体场景里被选中的那个替换” {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | the donor scene's S0 and the donor scene's chosen replacement}}。
- 三颗里过了可用性检查的，每窗都有一个数；没过的那一颗没有这一列，`F_statistics` 里也没有别的数组 {{E first_read_s_donor/code/staged_r11.py | return head,{ ## 1}}。
- 它原样抄自拟合结果 {{L staged_r11.py | Sdonor_choice=z.fit.donor_choice}}。拟合、修正、选择和已有的各列都没有动；合并不读它，主表里没有它。

## 四、验收

@@ACCEPT@@

## 五、给更正件的话

1. **C3 里“donor scene's chosen replacement”指哪一个。** 照字面可以读成“S 给供体窗选中的那一个”，那是另一个东西。应写明：S_donor 给**本窗**选中的、供体菜单里的那个替换，也就是存下的这一列。
2. **没有起作用的窗怎么算。** 登记页没有写。这种窗 S_donor 的轨迹就是修正后的 S0，所以损失的界是本窗 S0 的位移一项，相对 C-eval 的增量是 0 {{L fit29/cl298_core.py | INC['Sdonor|F0'] = np.where(actD, incD}}。每窗都照三项之和加，界会大出很多。
3. **算这个界要什么。** 登记页说只从两份存下的预测账本算 {{E cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md | bounds on the difference between the two ledgers are computed from the two stored prediction ledgers}}。实际还要这一列（正式读取的私有记录），和不带标签的历史文件（用速度找出供体窗）。预测残差不用存。
4. **12-24 的真账本预跑和两个容差是用上一版程序做的。** 不用重做：正式读取在开标签以前自己会再跑一遍免标签的检查。
5. 登记页其余各条照旧有效；`staged_r11.py` 里 195 行以后的行号比先前几份交付里写的多 1。
6. 值守页禁挪清单加上新的程序文件夹 `/home/thsxw/mtr_womd_first_read_5/code`。值守页的 12 处更正和措辞更正，上一份交付第六节已经列过 {{E first_read_final/DELIVERY_FINAL_FORM_MTR_WOMD_20261224.md | ## 六、更正}}。
@@CORRECTION@@

## 六、放行件候选

- 新候选 `RELEASE_CANDIDATE_MTR_WOMD_20261225.json`，摘要 `a80f772e722b10e925a0d44d22be185fa46bca3e48afd363bc50449d4dcf6230` {{S first_read_s_donor/RELEASE_CANDIDATE_MTR_WOMD_20261225.json}}。它代替 12-24 的那一份 {{S first_read_final/RELEASE_CANDIDATE_MTR_WOMD_20261224.json}}。
- 235 栏里改了 6 栏：三个文件的摘要、程序文件夹、解锁文件的路径和摘要（要等更正件签了再填）。
- 还空着 6 栏：起止时间、首读批示的路径和摘要、解锁文件的路径和摘要 {{S first_read_s_donor/OPEN_FIELDS_20261225.txt}}。有一栏空着，放行检查就不认它。
- 新放行件下免标签那一遍跑完，两套拟合和两份特征在三份回执里的最大差，我各报一次，照主线总表第 5 条。

## 七、另外几句

- 模型响应表 MTR 这一格我接了，排在这份交付之后；等共用代码放到本机。{{S cl_mainline_response_table_20261225/NOTE_TO_COORDINATOR_MODEL_RESPONSE_TABLE_20261225.md}}
@@OTHER@@

## 附表：开标签以后会停的检查，逐条

读法：每条先写在哪一行和条件；“自设”是程序自己加的，登记页没有要求。“取决于”一栏：标签，指只有读了标签才知道；账本，指存下的预测、名单和输入。磁盘、内存、进程一类不在这张表里，在走查表里。

@@TABLE@@
