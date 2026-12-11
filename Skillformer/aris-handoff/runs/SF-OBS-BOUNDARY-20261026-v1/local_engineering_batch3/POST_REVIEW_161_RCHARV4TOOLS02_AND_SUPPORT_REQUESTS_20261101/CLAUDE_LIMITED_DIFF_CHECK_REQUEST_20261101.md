# Claude 有限差异核对请求：rcharv4tools02 与支持请求

这不是新一轮完整代码复审。请只读本机文件，不连接服务器、不打开真实数据/mini/数组、
不运行 GPU、不改 policy。请记录 reviewer 身份和会话是否 fresh。

## 1. rcharv4tools02 差异

请逐字节/结构核对：

1. 新旧 `control_upload.sh` 都为
   `599228b0b437d9aeed4717190d62b8b029563761f184d89e1b23c70b8fbcdc2b`；
2. 新 plan `3b93109321c888d51db74a8fe67fd981e19348112f019d364d657129b951176b`
   相对旧 plan 只改 batch id；
3. 新 manifest `0bc6de1ce8adbdd83fcad427982dc5a35dcebc250b2773ea07774f6d0e1c7f68`
   相对旧 manifest 只改 batch id、plan 路径和 plan SHA；
4. 七个服务器文件、远端目录和所有门槛不变；
5. 重新上传请求
   `07874aaac0dc8ed7bbbe536077a91885df8d5aa3152d491861d9c66c9d9a9795`
   如实披露上次 `load1=26.49 > 24.0`，没有放宽门槛。

## 2. policy 与 SSH 边界测试

请核对 init audit
`9c8fd276e94d7eca2bfb5c61c747b436e63c5dd14c4af07ac85687e53dc3df00`：
59 个非目标条目相等；新条目 `scaleout_batch_rcharv4tools02` 全锁、attempts 0；policy
最终 SHA `aafba6e76ea877eef9c25594105e69b241720d40c25f47af5bbcd9d47da31a4b`。

测试文件
`8e8ea88b3e680d04dc4bc5cc6ffe11cb1d6e3bb3bf5fb7a3764c3e976cbce7e8`
须确认使用真实 gate、真实 runner 和真实 policy 副本，只替换 SSH `Popen`，没有替换
gate/runner/driver；证据为 1/1 PASS。不要把它写成真实服务器上传测试。

## 3. 支持请求只核对准确性和缺口披露

- 首个 D0 receipt 请求：
  `1a6117054aff05e705274856a31dcbd95c7bffd8f8793aa7bf57f8b596a11d75`
- receipt spec：
  `ccbff3ab61a71380e57e0f15290455bd91bc670c2c3e875336850e5ecd5608de`
- acceptance decision：
  `37ac7871bd96a0bffc27b8a9585328b0f2455fa914302c3d3a8126a70c9914e7`
- 时钟请求：
  `80ae23ded85035ba7bf23883ae2eb6f0f5f97b2a0d97cf46d01aff2c60b4e43c`

请核对其固定路径、SHA、远端 argv、门槛、占用和禁止范围是否与现有 reviewed 工具一致。
两份请求都明确写成当前不可直接批准：receipt 缺固定 reviewed runner/gate；旧 clock action
已经 PASS、须新全锁 instance。请不要把这两个缺口误写成已经关闭，也不要建议手工
ssh/scp 或临时命令绕过。

## 4. 输出

请只给有限核对结论：`PASS` 或 `BLOCK`；若 BLOCK，列出事实性差异。不要执行、修复、
初始化条目或生成批准文本。主报告 SHA：
`b283e4bac0799cfb92a8279a3f351c1de21c3ab31a7de1d63d0e3c0e8645b3f7`。
