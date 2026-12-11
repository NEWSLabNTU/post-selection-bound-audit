# HDF5 吞吐测量规程草案

**DRAFT_NOT_EXECUTED_NOT_APPROVED｜2026-10-23**

本稿只定义后续只读测量如何执行；当前没有运行 benchmark，不能声称已测得冷读或训练 ETA。对象仅限本项目已经写完并关闭的 pilot HDF5。禁止让 `BaseDataset` 初始化暗中生成、覆盖或补齐 cache；加载前必须验证只读路径、文件hash/size/mtime、manifest 与 `use_cache` 行为。

## 一、冻结测量输入与运行参数

每个模型分别冻结：pilot文件清单与hash、HDF5 layout、dataset/group键、chunk shape、compression/filter、样本ID及其顺序、权重/采样器、`drop_last`，以及 Python、PyTorch、h5py、HDF5、numpy、OS/kernel版本。记录 DataLoader 的 `num_workers`、`prefetch_factor`、`pin_memory`、`persistent_workers`、CPU线程数、batch size，以及 HDF5 raw-data chunk cache（rdcc）参数。记录起止时刻、设备/挂载点、可用内存、其他CPU/磁盘负载和已知共享读取；这些是工程状态，不当作研究协变量筛选结果。

首轮每模型固定读取1024个样本；若合格pilot不足1024则全取，并在执行前冻结实际数量、sample ID hash及顺序。1024是工程候选，不是科学门槛。正式执行前还要预设单次最长墙钟时间、父进程/worker内存上限和失败处置；超限即停止并保留partial，不临时减少样本来制造吞吐结果。

## 二、冷请求与重复读取

计划三对配对运行，每对顺序预先冻结：一次“冷请求候选”和紧随其后的repeat。两组均用新进程、新DataLoader和新HDF5句柄，使用户态HDF5 chunk cache生命周期可控。

冷请求前先确认上一进程、worker、句柄及映射已关闭，然后仅对**本项目专属、已写完关闭且不存在其他读者的pilot文件**调用 `posix_fadvise(..., POSIX_FADV_DONTNEED)` 请求逐出。不得对仍有其他读者的shared inode使用；不得使用 `drop_caches`、sudo、系统设置修改，也不得用大于RAM的文件强迫换出。DONTNEED只是advisory，不能证明页缓存已冷。repeat不发逐出请求，直接按同一sample顺序重读。

如果无法证明专属inode、句柄已关闭或缓存状态，运行仍可记为“first request/repeat”，但不得标为cold/hot。参考：[posix_fadvise(2)](https://man7.org/linux/man-pages/man2/posix_fadvise.2.html)、[h5py chunk cache](https://docs.h5py.org/en/stable/high/file.html#chunk-cache)。

## 三、观测量与计时

每次记录父进程与所有worker的实际 `read_bytes`；worker退出前采集，按PID生命周期去重，避免回收后又把父进程汇总或重复PID计入。major page faults仅作缓存旁证。块设备I/O包含其他用户流量，不能归因为本进程读取；只作为共享负载背景。若证据不足，缓存状态明确写“未证实”。`/proc/<pid>/io`字段含义参考 [Linux proc PID I/O](https://www.kernel.org/doc/html/latest/filesystems/proc.html#proc-pid-io-display-the-io-accounting-fields)。

计时边界固定报告：dataset/DataLoader初始化、首batch等待、其余batch、完成固定样本的总墙钟时间。主吞吐为固定样本数/总读取阶段秒数；另报batch-wait median与P95。三次配对分别保留原值，仅汇总median与range，不伪装置信区间。DataLoader参数语义参考 [PyTorch DataLoader](https://docs.pytorch.org/docs/stable/data.html)。

## 四、GPU端到端与训练预算

GPU端到端测量另需用户授权且只在确认空闲、不干扰他人的时段执行。冻结warmup步数、测量步数、batch和模型状态；分别记录初始化，以及测量区间内 H2D、forward、backward、optimizer step。仅在测量区间起止做CUDA同步，不逐batch同步改变流水。CPU/HDF5吞吐不得直接承诺训练 ETA。

训练规划统一写为：

`T_total = T_startup + E×(N/q + epoch_overhead) + n_val×T_val + n_ckpt×T_ckpt`。

用实测较慢情形与中位情形分别规划，并与实际可用GPU小时比较；首个正式epoch后以真实观测更新预测，保留原预测与偏差。优化顺序优先是layout、可用存储和低竞争资源时段；若采用block shuffle，其块定义与次序必须登记。target cap或stride属于样本/预算规则变更，须另行修订批准，不能因吞吐不足自动削数据。

## 2026-10-23 解释边界补充

pilot 文件较集中且寻道范围较小，其读吞吐通常偏乐观，但不是严格上界；首个较大规模运行必须按同一记录口径复测，不能直接把 pilot 数字外推为正式训练吞吐或 ETA。
