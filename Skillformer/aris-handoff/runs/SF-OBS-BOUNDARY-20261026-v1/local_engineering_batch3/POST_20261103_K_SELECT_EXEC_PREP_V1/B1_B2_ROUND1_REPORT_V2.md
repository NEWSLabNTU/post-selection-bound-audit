# K选择执行链B1/B2唯一修复轮交付

Claude回复SHA已逐字节核对：78236467026f6688817b150f59d41eae4594e0c4c863755045ad712ef4e329f7，与用户78236467…29f7一致。Claude Opus5.5（claude-opus-5-5）/Anthropic/cross-family/会话不是fresh；原结论BLOCK，2 blocking、2 non-blocking。回复与Claude复跑证据test-evidence/KS1_4d0a4cfe原样保留。

只修B1/B2。新版本worker/common/gate/runner/remote v2及K专用per-parent流v1；旧V1全部保留，用OLD_FILES_SHA_BEFORE_B1_B2_ROUND1.json逐文件核验。common/gate/runner/remote只重新绑定版本/chain及新增流；runner额外核验B2逐行判定SHA。原状态机、参数、资源/时间/负载/占用门禁未改。

B1：用SHA固定角色catalog替代不存在的合并manifest。每父单独走已验收回执→manifest SHA→生产read_manifest→INPUT_SPEC load_group→_validated_rows，完整冻结角色、不缺多重复、角色/controls/代码/有效性/计数/回执文件size与SHA全检查，不打开排除或目标。没有复制/合并服务器store。

B2：删去没有生产者的stored_A_proxy输入。worker读取上传的固定timeline/matching-rule，通过原adapter v2与filter v4直接计算每条A代理判定；全量逐行判定随report回传，并以SHA绑定selection provenance。没有新增服务器数据读取或改过滤规则；对混合timeline的非A仅沿用adapter的recording_id选择语义，方法披露写入新请求。

最终真实入口测试：`test_k_select_execution_v2.py` exit0，证据 `D:\Codex\Skillformer\test-evidence\KS2_4c1a1a0a`。4个父日志（D0×2、A×2）、4个不同role_dir，均保留真实per-parent manifest/13个INPUT_SPEC NPY和回执结构，生产pack/write/manifest函数生成；不创建exclusions或targets。实际worker CLI完整通过原K gate/select，输出selection/completion且不冻结。A共32行逐条判定，31合格、1因合成未来lidar gap被拒，reason保留；判定由真实adapter/filter产生，不再由夹具预填。catalog缺父、重复、receipt SHA错、manifest SHA错、timeline SHA错、B角色、未来flag、非法资源8负例全部真实CLI exit2，逐一检查stderr确认是在目标条件失败（没有被旧输出目录已存在掩盖）；每例独立候选输出和request/policy副本。真实gate/runner在policy副本走到单次SSH Popen，只替换该Popen；互斥未解除/false夹字段拒绝、close后重开拒绝。没有服务器结果，不能把边界测试写成真实执行PASS。

两条non-blocking只登记：历史首D0回执导入仍待完成；D4=0真实证据的schema衔接、预算/clock/批准等仍缺。不在本轮补齐、不造合成真实值。第二至四项独立本地准备保留原任务范围；K和A4实际执行仍阻断。

未连接服务器、未读真实数组/DB/排除/timeline、未用GPU、未改真实policy、未init/open真实条目。合同/预注册/K规则/统计方法均未改。待Claude重审；若仍BLOCK，按用户要求停止交用户，不进入第二修复轮。
