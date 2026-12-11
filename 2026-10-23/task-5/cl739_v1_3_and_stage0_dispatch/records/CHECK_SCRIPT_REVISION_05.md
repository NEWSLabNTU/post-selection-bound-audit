# 检查脚本修订 05：P28R 必须失败步骤的夹具选取（核对纪律 v4 E 条自行处理）

写于 2026-11-30 00:2x，修正后的检查运行之前。

- 被取代：`tests/test_cl739_supp09_r3.py`（fbc57be3…）。原样留在树里，不再运行。
- 新文件：`tests/test_cl739_supp09_r3_fix1.py`。

## 第一次输出

241 第一次 r5 运行，`fetch_r5/files/logs/tests_supp09.log` 第 1777–1784 行（#3223，取回 #3230）：

```
ERROR: test_failures_timeouts_and_oom (tests.test_cl739_supp09_r3.P28RInjections)
  File ".../test_cl739_supp09_r3.py", line 80, in test_failures_timeouts_and_oom
    shutil.copytree(os.path.join(self.tmp, [x for x in os.listdir(self.tmp) if x.startswith('p28Room')][0]), o)
NotADirectoryError: [Errno 20] Not a directory: '.../tmp_r5/cl739t_xrr4xfyl/p28Room_014.timing.json'
```

同一次运行里，七种注入的主检查（P28R.load … P28R.oom）都已打印 PASS，崩溃发生在其后的必须失败步骤。

## 查明的原因

这份原始输出本身就说明了原因：`self.out('p28Room')` 既建了输出目录 `p28Room_NNN`，也建了计时文件 `p28Room_NNN.timing.json`。检查按名字前缀取 `os.listdir` 的第一项。Linux 上 `listdir` 不排序，取到的是文件；本机 Windows 上排序后目录在前，所以本机三次运行都没有暴露。同一写法也出现在 `p28Rload` 那一步。

## E 条四项

1. 不符的只是我自己的核对脚本能否运行，不判断交付物、远端状态或真值。
2. 原因由上面那份只含原始值的报错输出查明。
3. 修正存新文件：两处选取都改成“排序后、只取目录”，别的一字不改（diff 见下）。比较项一项不减，预期值不动，只在 241 再跑一次。新旧输出都保留。
4. 下一次交付里单列。

```
<         shutil.copytree(os.path.join(self.tmp, [x for x in os.listdir(self.tmp) if x.startswith('p28Room')][0]), o)
>         shutil.copytree(os.path.join(self.tmp, [x for x in sorted(os.listdir(self.tmp)) if x.startswith('p28Room') and os.path.isdir(os.path.join(self.tmp, x))][0]), o)
<         shutil.copytree(os.path.join(self.tmp, [x for x in os.listdir(self.tmp) if x.startswith('p28Rload')][0]), o2)
>         shutil.copytree(os.path.join(self.tmp, [x for x in sorted(os.listdir(self.tmp)) if x.startswith('p28Rload') and os.path.isdir(os.path.join(self.tmp, x))][0]), o2)
```

文件头另加四行说明。

## 同一次运行的 P33 失败不在本条

P33 的失败是代码问题：超时记录在组进程退出后 0.061 s 才出现（241 诊断 #3226）。我改的是代码（`cl162/s07_watchdog.py`，先写记录、再结束进程），检查没有改。P33 第二次运行就是 241 上的这次重跑；再不过，就停下。
