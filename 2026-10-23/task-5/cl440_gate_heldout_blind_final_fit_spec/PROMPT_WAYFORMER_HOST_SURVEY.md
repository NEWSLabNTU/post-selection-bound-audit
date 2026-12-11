# Wayformer 提前准备：243 与 139 两台机器的只读摸底

审查方写于 2026-11-20 23:33（UTC+08:00）。开一个新的 Claude Code 会话。不使用 workflow skill、子代理或多代理编排。

## 这件事是什么

Wayformer（K = 31）是登记的次要复现，计划草稿在 `D:\Codex\2026-10-23\task-5\cl192_wayformer_plan\WAYFORMER_REPLICATION_PLAN_v0_2_DRAFT.md`（`ac4365c715d394b55473c610d5906bf0a12449d476ae7fbed93942781aefb3af`），准备度报告在 `cl122_wayformer_readiness\WAYFORMER_READINESS.md`。11-14 的裁定把构建与训练放在 241，但 241 的两张卡现在被 WOMD 生产与 nuPlan 重训占满，要到月底。用户考虑改在 243 或 139 上先开始。本任务只回答一个问题：这两台机器哪一台能训练 Wayformer，各缺什么。

**只读。不建数据、不装环境、不启动任何训练或前向、不写服务器上的任何文件**（回报写在本机）。

## 要查的事（两台机器各查一遍，原始输出存本机）

1. `nvidia-smi`：卡的型号、显存、当前占用与占用者。准备度报告估计训练峰值约 28.5 GB，需要基本独占一张 32 GB 的卡；记下每张卡是否够。
2. CPU 核数、内存、各盘的类型（NVMe 还是机械）、总量与可用空间；`/home` 的可用空间。
3. nuPlan 训练场景与已有训练 H5 的位置、大小与清单文件的 SHA（只列目录与读清单，不打开数据文件的内容）。记录它们是 AutoBot（K = 14）的 H5 还是原始场景；Wayformer 需要另建 H5，说明所需的原始场景这台机器上有没有。
4. Python 环境：有没有可用的 UniTraj 环境，版本与 241 上训练 AutoBot 的环境差在哪（只读 `pip list`／`conda list`）。
5. 近 24 小时别的用户对卡的占用情况，能读到多少记多少。

## 不许做的事

不碰 confirmation 与 sealed 的任何内容，不列它们的目录。不读 dev 真值。不碰 WOMD 数据。不读、不调用任何已有的认证状态。不向已存在的终端发送输入。

## 服务器规则

先 `nvidia-smi`；不 kill、不修改别的用户的进程，不碰 `nvidia-cuda-mps-server`；不用 `sudo`；不复制数据；不删任何文件；不安装或升级任何东西；基于密钥的 SSH 加 `-o BatchMode=yes`；连不上就按 VPN 规则处理（连续 3 次失败后每小时至多试一次），不反复重试；拿不准的路径停下来说明，不猜。

## 交付

本机 `D:\Codex\2026-10-23\task-5\cl441_wayformer_host_survey\REPORT_CL441.md`：结论在最前（哪台能训练、哪台不能、各缺什么），然后是两台机器的五项读数与原始输出的路径。只报读到的事实，不估计训练时长。
