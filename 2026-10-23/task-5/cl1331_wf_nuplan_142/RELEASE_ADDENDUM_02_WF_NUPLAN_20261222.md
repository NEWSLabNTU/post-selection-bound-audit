# 放行补充二：Wayformer nuPlan 正式跑现在就起，排在 0 号卡前面等，走查剩下的后补

Tier 2 - 若有错，正式账要换新根重来，约一天；标签没有动过 [N01]。
Action: release phase142.py run_all.py launch_formal.py
Kind: supplement

写于 2026-12-22 22:19，统筹（Claude 会话）。收件：「Wayformer nuPlan（142）」。

142 的 0 号卡只能等它空出来或显存够 [N02]。先前卡空着没有用上，是统筹排程的错：我要求三颗走查全部过完才起正式跑，把空卡的时间用掉了。**现在改次序：卡一空，先跑正式，不先跑走查。**

本件改动两处，其余照放行件 [C01] 和补充一 [C02]：放行件第一节第 2 个条件，以及补充一第一节第 1 条的先后。两处程序改动、重签的签字件 [C03]，照补充一。

## 一　为什么可以先起

- 去程、06 前向、06 回程都已在同一张卡、同一套程序上走通。06 的 100 个开发窗与存档逐位相同 [C04]，07 的对照计算也已通过，数值环境没有变。
- 07、08 的 W2 是无标签核对，先做后做不影响它的效力。事后不符，那一颗正式账作废重来，标签没有动过。

## 二　现在就做，都不用等卡

1. 照补充一改好 `phase142.py` 两处。等待改为每 20 秒查一次，连续两次够就起。等待在 142 的 tmux 里进行，不靠电脑。
2. 占显存那一步先在 0 号卡上用 2,000,000,000 字节试一次，几秒钟：释放变量后保留量不降，就算成立。卡上现有的 6,405 MiB 空余足够 [C05]。试完进程退出，不留占用。
3. `launch_formal.py` 改两处：签字件摘要换成新值；走查一项改成核对已走通的部分，`phase142.py` 列为允许与走查不同的那一支，差异随报告给我。空间、正式根和其余程序摘要的核对不减。
4. **起正式跑：去程现在就传。** 去程不用显存。传完后 142 上的链自己停在 06 之前等卡，卡一空就依次跑 06、07、08，回程照旧同时进行。
5. 起跑后回报三行：去程完成时刻，链已在等卡，当时 0 号卡的空余。

## 三　走查剩下的，正式三颗前向跑完之后补

- 07、08 走查前向和 W2，用同样的等卡规则。重启电脑端的演练放在 07 走查回程，不拿正式回程做。
- W3 的几个反例不需要显存的，等卡期间就可以做。
- W1 到 W5 全部通过，才算正式账核收完成。W2 有一颗不符，停下报我，那一颗不用。

## 四　要成立的

|要成立的|护住什么|该拒的例子|
|---|---|---|
|去程完成后，链停在等卡，06 没有许可、没有访问记录|不白花一次|把线设成高于整卡，必须一直等|
|电脑端关掉后，142 上的等待和三颗前向照常往下走|夜里不断|等卡时关一次电脑端，链仍在|
|走查根和正式根互不读写|两套记录不混|—|

他人的进程不碰。前向出错仍照负责人原定范围停下报告。

```access
READ | pc | T5\cl1331_wf_nuplan_142
WRITE | pc | T5\cl1331_wf_nuplan_142\exec
WRITE | 142 | /tmp3/thsxw_wf/wf1206
WRITE | 142 | /tmp3/thsxw_wf/wf1206_walk_*
WRITE | 142 | /home/thsxw/labdrive_home/CL1331_WF_*
WRITE | 241 | /home/thsxw/wf_nuplan_7b_241_a01
WRITE | 241 | /home/thsxw/wf_nuplan_7b_walk_*
WRITE | 241 | /home/thsxw/labdrive_home/CL1331_WF_*
FORBID | 241 | /home/thsxw/wf_nuplan_7b_241_a01/native
```

```claims
C01 | sha | T5\cl1331_wf_nuplan_142\RELEASE_WF_NUPLAN_FORMAL_20261222.md | e2f1950fd85f4171dd37d7e27f7e9a9466014c3a349cfc6e83c831e0682ac9a2
C02 | sha | T5\cl1331_wf_nuplan_142\RELEASE_ADDENDUM_01_WF_NUPLAN_20261222.md | 5f133ba25f7f9cf1eb5eeba4aeb259254d7ad4d9d2e96f926beb77900d18a158
C03 | sha | T5\cl1331_wf_nuplan_142\RELEASE_FORMAL_SIGNED_20261222_r2.json | aba1054e247b06a80b17e628e02cfd1410dba16d7e9d45d7c88b6a5972d96e9e
C04 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\220637_142_early_dev.out0.txt | 1 | contains ": {}, "
C05 | line | T5\cl1331_wf_nuplan_142\exec\records\walk02\220603_142_stop07_01.out0.txt | 22 | contains "0, 34038 MiB, 6405 MiB"
C06 | exec | T5\cl1331_wf_nuplan_142\exec\prog\phase142.py | c0535e75a3cff7f2b66f14fb9fd391798ffe13842a80e1d17a4c4280073e427b
C07 | exec | T5\cl1331_wf_nuplan_142\exec\prog\launch_formal.py | a051e61dfd989b9c12669639a44f2327612866ffdc16224c372f6f666f885397
N01 | nocode | 分级说明
N02 | nocode | 排程前提，22:17 在统筹会话里定
```
