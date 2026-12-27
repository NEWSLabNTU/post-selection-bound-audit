# 验收计划补充 01：第 17 片起跑条件

接 ACCEPTANCE_PLAN_FOURWIN243_20261219.md（f9dd77dbf2de597b6fdec8e64e2443295a2de5ce30c071424f4e21ac44e723f1）。依据 OWNER_RULING_FOURWIN_S17_20261219.txt。在第 17 片运行之前写定。

- 多读一个目录：243 上 /mnt/disk1/thsxw/cl1167_ndpnet_repeat243/weights/20261006，只读，只供这四遍用。目录以外不读。
- 起跑前由 weight17.py 取 epoch32.ckpt 的摘要，与五处记录比：N2 06 原作业的配置、原作业第 17 片产物的元数据、06 正式账本的启动脚本、回执、账本元数据。任何一处不同，启动脚本退出 3，四遍都不起。
- 同目录的 training_config.json 正式入口会读，它的摘要须与 06 正式启动脚本所写的相同。
- 脚本 run4.py、strict243.py、compare4.py 的字节不变，四遍、次序、比较办法和判读照原计划。
