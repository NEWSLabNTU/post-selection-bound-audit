**修订 05 操作员规则（本节后文的重装条件受这两条进一步限制）。**

1. 安装只做一次，在正式预检之前，且服务器上不存在本任务的远端运行。已有分离运行正在等待时，没有新派发不得重新安装；即使冻结与绑定完全相同也不例外。
2. 安装前操作员列出六个目标（amendment04、amendment04_authority、CODE_FREEZE_CL286_AMENDMENT_04.md、BINDINGS_CL286_TRUTH_v3.json、amendment04_deploy.tar、RELEASE_INPUTS.json），逐项记录存在性与属性，确认没有链接或 junction；在任务根执行 `dir /AL` 须显示没有此类项目，并保存完整列举结果。路径防护仍保留，链接案例因本机需要提升权限而不运行；不以 junction 替代测试。

