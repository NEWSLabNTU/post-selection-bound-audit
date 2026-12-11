# 派发：codec-1 启动准备（仅本地；不含服务器动作）

日期：2026-11-06
依据：D0/V0 角色汇总均已 PASS，Claude 已核对原件。真实 policy 为 `a3108694…`，预注册为 `d9d617a7…`。

**最终四个 SHA（只能用这一组）：**

| 角色 | 根 | inputs | targets |
|---|---|---|---|
| D0 | `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_roles_d0_20261106_v1/D0` | `0dfa31cadba859aaa985ae2fc08e3a0264e06caac98553088f517d6b5a9ee75c` | `7599810f13748947e52d16a31812dda979e7ae1ef3ec1a0086f2a92c32e4292d` |
| V0 | `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/a4_roles_v0_20261106_v1/V0` | `611ac7f0aa27deb4dca1257fc5a7b09392f75d7baef6b1894601f4fac4d71fdd` | `c2ffb3d8d2a5a2961eba3e7ee57cffbd82cc455769252b4fd0dc5ff432dc7439` |

## 要做的

1. **回填。** 把四个 SHA 和两个根填入以下文件，另存为新版本，旧草案保留：G1 v2 第一阶段 plan、codec-1 training request 和 spec、G3 upload plan、G3 task plan。同时填入复用条件 2 的启动前证据，即四个最终 SHA 与训练代码 SHA。参数沿用 V2 决定：H=19,200，pilot 上限 19,200，codec-1 时限 28,800 s，产物 16 MiB，回传 24 MiB。
2. **走查。** 用真实的 v4 入口对最终 codec-1 spec 做 preflight，应当通过：K 已冻结，U 规则、四个 SHA、五条件证据位置都已具备。然后在 policy 副本上，用真实 gate 和 runner 把 upload 和 task 各走一次，直到注入的 SSH Popen，确认真实 policy 前后不变。task 动作的前置条件包括已登记 PASS 的两个角色条目，以及同一份包的 upload PASS。由于副本上还没有 upload，task 走查只能用合成的前置条件，请注明这一点。
3. **R 校核。** 用 D0 和 V0 两次实测（D0：本地 6.3 s，上行 716 KB、下行 470 KB；V0：本地 4.5 s，上行 562 KB、下行 364 KB）估算往返吞吐，说明 256 KiB/s 这个假设是否保守。
4. **两份批准文本草案，各自独立：**
   - **upload：** 写入本线唯一新根，逐文件回读 SHA，给出时限和回传上限的建议值。
   - **codec-1 task：** 一次性执行，启动前现场做 GPU 空闲检查，忙则返回 exit 3，不轮询、不重试。草案要写明本地硬上限（约 8.08 h），以及据此需要的批准有效期和静默窗口（至少覆盖本地硬上限加门禁余量）。还要写明：如果超时，按规则 fail-closed，此时复用条件 1 不成立。
   - 两份草案都包含 hold、VPN、唤醒、K 互斥和共存字段的占位。
5. 交付 `A4_CODEC1_LAUNCH_PREP_DELIVERY_REQUEST_V1.md`，交 Claude 复审。

## 禁止

- 不连接服务器，不查询 GPU，不改真实 policy，不 init 或 open 真实条目。
- 不释放 `read2-final-20261105-hold`，不启动 A4。
- 不改预注册和合同。
- 不自行决定任何未经批准的数值；上面列出的数值都已经确定。
