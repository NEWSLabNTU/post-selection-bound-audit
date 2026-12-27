# CL1160 第 1、2 节验收计划

以下均在 T5\wayformer_posttraining_ports\policy31\cl1134_xhost。
采集源码 read60.py d5e120abcbf1ecc3ffc53cc55a50310291636cfbebc0f0aa4537ef9c402f11ac。本地构造 collect60.sh 后另记其 SHA，单次只读 nice 19，禁卡，逐件校验路径。禁止越过三根或跟随符号链接。

|性质|核验脚本 SHA-256|正例、依据|改一项反例|
|---|---|---|---|
|V-1|verify60.py 4e31420126a917fa2d88016947f08d2eb5491ea7b33a4db568106afc5cda51d3|CL1160 C03 C10，按 UTF8 通用换行重编码，15 个整表 SHA 相同，相同文本 same|一字节变动 different|
|V-2|verify60.py 4e31420126a917fa2d88016947f08d2eb5491ea7b33a4db568106afc5cda51d3|C11 中 unknown 的 2686 项，142 实物及存在的行摘要各与 243 实物相等|把实物 SHA 改一位 different|
|V-3|verify60.py 4e31420126a917fa2d88016947f08d2eb5491ea7b33a4db568106afc5cda51d3|C12 C13 和生产时间原件，无摘要项的 mtime_ns 与三个 formal 开始逐一比，相等 not_later|分别后移 1 ns 为 later|

相对路径保留。243 的 unitraj_cu128/lib/python3.10/site-packages 映至 142 的 /home/thsxw/cl464/venv310/lib/python3.10/site-packages，repos/MetaDrive 与 repos/ScenarioNet 分别映至 /home/thsxw/cl464/src 下同名目录。06 用 formal_gpu.json 的 started，07 和 08 用进度回执中 FULL02_STEP_START 的 formal 事件，均按含时区时间转换。同期报 19 包。生产 RECORD 相对行只解析文本，不沿入口脚本路径读取。逐行差异按路径及同名出现序号比较，保留重复项。

证据缺失先记 incomplete。证据齐备时 V-1 或 V-3 出现变化优先记 unestablished，禁止私建环境，分担须正式全量逐位通过。否则 V-2 有差记 private_required，全同记 identical。三目录缺失即停。
