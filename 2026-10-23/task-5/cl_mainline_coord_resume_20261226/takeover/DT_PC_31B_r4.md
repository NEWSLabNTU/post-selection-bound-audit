# P12 DenseTNT 本机入口附令 [C7600]
Tier 1 - 原令第二笔未发，本机入口和附件另名，权限不增 [C7600]。[C11][C12]
Action: run
DT31B1_PC dd03791fbece2616ef646a6f5995a6d34f46b5405369010c1a79ae108d50aa22 90be643626ad593bafdc05675b28c12d8dc653685675d8a85ceb82268f179b5e c76e005bcadeb1dbfca500ea5e3614e53fea250da10645403db4d98e45a43a09 DT_CONTROL_ACCESS_31B1_r2.md CLAIMS_DT_CONTROL_ACCESS_31B1_r2.txt [C11][C13][C14][C7600]
只准原保管岗在原单有效窗口沿原件、原扣额、同一未用登记及原请求执行 [C7600]。本附令仅为保留首拒原件而改用另名私页和回执，补同句计划出处，不另发令或另扣账 [C7600]。原保护、身份与次数不变 [C7600]。[C11][C12][C13][C14]
SUPERSEDED-OK port_31b.py 核原授权要求的旧版入口原件，实际仅执行 port_31b_r2.py [C7600][C11][C13][C14]。
按原单核本件、原件和填时回执，新入口 port_31b_r2.py 同号调用 on_shift，原入口只核字节 [C7600]。原版请求与控制三件逐字一致且未发、未占、未撤回时接续唯一一笔，原令禁限与异常停报照旧 [C7600]。[C11][C12][C14]
```access
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\DT_BUSINESS_31B_r2.md
READ | pc | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DT_BUSINESS_31B_r2.txt
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\landing_o\step_p\port_31b.py
READ | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\landing_o\step_p\port_31b_r2.py
RUN | pc | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\landing_o\step_p\port_31b_r2.py
```
```claims
C7600 | plan | DT31B.P1-P5
C11 | sha | T5\cl_mainline_coord_resume_20261226\takeover\DT_BUSINESS_31B_r2.md | dd03791fbece2616ef646a6f5995a6d34f46b5405369010c1a79ae108d50aa22
C12 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_DT_BUSINESS_31B_r2.txt | 26d83b4ca8433d28c73f9f485722171ee8a0744ce5cd4317867840260d3d76eb
C13 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\landing_o\step_p\port_31b.py | 90be643626ad593bafdc05675b28c12d8dc653685675d8a85ceb82268f179b5e
C14 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\p12_29m\29n\next_n\step_o\landing_o\step_p\step_q\step_31b\work\landing_o\step_p\port_31b_r2.py | c76e005bcadeb1dbfca500ea5e3614e53fea250da10645403db4d98e45a43a09
```
