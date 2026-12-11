3. **VPN 检查方式（补全原第 3 点）。** 执行时，在 control-upload 和 batch-extract 各自 open 之前，按下面做：
   - 单独对命令 `rasdial`（不带任何参数，只列出当前连接）申请 `require_escalated`，并写方法记录；
   - 如果输出里有 `NEWSLAB442`，就算 VPN 检查通过，继续执行；
   - 如果输出里没有 `NEWSLAB442`，或者命令报错，就不要 open，也不要启动 runner。立即停下来告诉我，等我手动连好 VPN 并明确说“继续”之后，再重新做一次这项检查；
   - 不要自己执行 `rasdial NEWSLAB442` 去重连，不要输入任何凭据，也不要用 SSH 或连 22 端口来做检查；
   - runner 运行期间如果断线，按 fail-closed 处理：hold 保留，不续跑、不补跑、不重跑。

请据此定稿执行请求、全锁 init 草案和 Claude 核对包，然后交给 Claude 核对。仍然不要 init，也不要连接服务器。
