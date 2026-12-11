# 材料 A：另一主线会话关于 launch 扫描规则的回复（用户转交，原文）

来源：用户把问题发给另一主线的会话，并把回复贴回本会话，时间 2026-10-31。作者没有读过 `remote_c2r_v4_1.py` 本身，以下内容没有独立核对。

---

我正在核对一条实测证据：之前有一次真实扫描，同账号进程被判为不可读。再核对扫描使用的目录清单，就可以回答了。

**短暂的同账号 SSH 如果正好被扫描抓到，就会触发拒绝，与它访问什么路径无关。** 这说明我上一条回答有误，需要更正：

- 我说只有命中 `/mnt/disk1/thsxw/unitraj_av2_v1` 才会拒绝。这不完整：同账号进程只要有信息读不到，也会拒绝，而 `sshd: thsxw@...` 正属于这种情况。
- 我说扫描“前后段各跑一次”。实际是三次。
- 所以科研线 20:14 那种只读 `/proc` 的 SSH，如果落在扫描时刻，同样会让 launch 失败。

以下代码来自 `remote_c2r_v4_1.py`（fa71d0e8），只读本地文件，没有连接服务器。

## 查什么
查 cmdline、exe、cwd、root 和 fd，**不查 environ**，也不读 `maps`。

```python
# L506–507：逐进程读取
for name, get in (('cmdline', lambda: fs.cmdline(pid)), ('exe', lambda: fs.link(pid, 'exe')),
                  ('cwd', lambda: fs.link(pid, 'cwd')), ('root', lambda: fs.link(pid, 'root')), ('fd', lambda: fs.fds(pid))):

# L334–335：cmdline 按参数内子串匹配，并要求边界
return re.search(re.escape(root.rstrip('/')) + r'(?:/|$|[\s=:,;"\'])', arg) is not None

# L330–331：exe、cwd、root、fd 按路径前缀匹配
return path == root or path.startswith(root.rstrip('/') + '/')

# L350：fd 只看绝对路径目标，socket 和 pipe 不算
if t.startswith('/'):
```

判定顺序如下，“读不到”排在“命中路径”之前：

```python
# L515：本会话进程链（父链加 start_ticks 确认）豁免
if pid in exempt and exempt[pid]['start_ticks'] == st['start_ticks']:
# L518：已退出或僵尸，只记录，不拒绝
if after is None or after['start_ticks'] != st['start_ticks'] or st['state'] in ('Z', 'X'):
# L524 起：有效 UID 是本账号的进程
if unreadable:                                   # L528
    out['unreadable_same_account'].append(rec)   # 拒绝
if cmd == daemon_argv:                           # L531：账本守护进程，不拒绝（除非命中 target_roots）
project = hits_of(items, [project_root])         # L536
names = [w for w in watch_names if any(os.path.basename(a) == w or a.endswith('/' + w) for a in cmd)]  # L537
if project or names:                             # L538
    out['project_processes'].append(...)         # 拒绝
```

`watch_names` 是 11 个脚本名，只比 cmdline 里的参数，例如 `serial_driver.py`、`supervisor.py`。

```python
# L566：三类任一非空就不通过
out['stop_reasons'] = [k for k in ('project_processes', 'references', 'unreadable_same_account') if out[k]]
# L994：三次扫描必须全部 ok
check('processes_no_other_job_reference_or_unreadable', all(s['ok'] for s in obs['scans'].values()), ...)
# L1124–1126：任一判据不过就不启动，返回 3
```

## 何时开始、持续多久
扫描不是持续监控，而是三次单轮遍历，不等待也不重试：先 `os.listdir('/proc')` 取一次 PID（L276），再逐个读取。

| 扫描 | launch（服务器时间） | 距首行输出 | preflight 距首行输出 | 单次耗时上限 |
|---|---|---|---|---|
| early | 18:14:42 | 0.5 s | 0.1 s | 约 0.05 s |
| isolation | 18:14:45 | 3.1 s | 1.7 s | 约 0.3 s，含遍历 isolation 目录 |
| final | 18:44:55 | 1,813 s | 1,967 s | 0.05–0.13 s |

- **耗时依据：** 取自相邻两行输出的时间差，每次遍历约 1,030–1,060 个 PID。
- **扫描间隔：** isolation 和 final 之间约 30 分钟没有扫描。
- **启动时机：** final 之后约 0.55 s，启动命令就已返回。
- **启动之后：** 工具不再扫描。驱动只在 `exit_proof` 和第 1517 行查产物根引用，不查 SSH 会话。

## 短暂 SSH 是否触发拒绝

| 情况 | 结果 | 依据 |
|---|---|---|
| 扫描读取时 `sshd: thsxw@...` 还活着 | **拒绝** | 读不到 cwd、exe、fd、root（L528） |
| 列 PID 时还在，读取时已退出或成僵尸 | 不拒绝，记入 `exited_during_scan` | L501–503、L518–520 |
| 列 PID 之后才连上 | 看不到，这一轮不受影响 | L276 只取一次 |
| root 的 `sshd: thsxw [priv]` | 不拒绝 | 有效 UID 不是本账号（L545–552） |
| 已脱离 SSH 的后台任务，信息可读且未命中路径或脚本名 | 不拒绝，记为无关进程 | L543 |
| 任务的 cwd、解释器或打开的文件在项目根下 | **拒绝** | L536–539 |

**证据强度：**
- 本会话 `sshd: thsxw@notty` 的四项都是 `denied`，preflight 和 launch 的三次扫描都这样记录。
- 另一个会话的 sshd 被拒，来自代码路径和 fixture（`cl83_1_c2_tools\REPORT.md` L447、L490），是推断。
- `task-5` 下的 `stdout*.jsonl` 里，同账号不可读造成的真实停止只有一例，是 CL83.2 的 `(sd-pam)`，没有其他 sshd 触发过。
- launch 的三次扫描都通过（`stop_reasons` 为空），可见这三个时刻没有其他会话的 sshd 被判拒绝。这与科研线 18:08 上传已结束相符。

## 对科研线的安排
- **SSH 连接：** 单次命中概率很小，但 final 的时刻事先算不准，两次实测差约 150 秒。launch 被拒也算用掉一次，所以工具运行全程（约 30–33 分钟）都不要连接同账号 SSH，短连接也一样。
- **后台任务：** 不保持 SSH 连接的话，只要不用项目根下的解释器、不打开项目根下的文件、工作目录不在其中，扫描就不会拒绝。上一条提到的 `/mnt/disk1/thsxw/unitraj_av2_v1/env/...` 解释器本身就会命中。我仍不知道 nuPlan DB 的路径；如果在项目根下，读取期间打开的 fd 也会命中。
- **适用范围：** 以上是 v0.88.1 工具的规则，这个版本的 launch 已用掉。下一版工具还没写；工具头注释写明扫描规则从 v0.83.4 起未变，但下一版是否沿用还要看新版本身。
