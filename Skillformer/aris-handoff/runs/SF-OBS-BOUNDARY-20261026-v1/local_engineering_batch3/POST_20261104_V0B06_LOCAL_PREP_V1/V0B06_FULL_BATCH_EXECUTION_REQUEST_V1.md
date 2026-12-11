# v0b06 V0 execution request v1 (unapproved)

Status: `LOCAL_PREPARED / VALIDATORS_PASS / PENDING_CLAUDE_REVIEW / NOT_INITIALIZED / NOT_AUTHORIZED`.

## Fixed bindings

- batch / role / future entry: `v0b06` / `V0` / `scaleout_batch_v0b06`
- ledger revision 136 SHA: `bfc7fb8929b2693a181f16e17ce71d067579b83a87e0adb74606278fc94f41d0`
- batch_sources v5 SHA: `716fcbc719fb59d980e0eb08b0f6caaaa17b45fd7aec17f1c31b35825f30b6ca`
- clock wk1103b SHA: `31cc7acfb57da235e036c584b07f240d21ef85a130f9807a6d231782aeee9056`
- preparer v6 / verifier v3 / static v3: `12c36442884616a87515e43065f4de195d7fb0eb78f8dfe9bfc7c7779489d1be` / `fb34a42ed1acda6bd04a948dd2c1355be0a2b2332acd5cef278b64eb9150c8f3` / `3a38d791be4f44956d9a1a4447fd86e1353e5efe8fdd841a11b6c79fca58c598`
- gate v10 / runner v5 / driver v14 / worker v14: `be29cc96b62d5a88488494fcf0d9a43be150071be8d2dce979b9c9e14155630b` / `a5ea0feb08d777d238444cae920f343eee6741ddaa652d9d797b957fe72e1576` / `9808aaceaf44e31c3807414dff903430b58085081133a7346287e75fb44f8ce8` / `37c3bef5e2554ee08c56b0c4b31ee6a578d6f5fbd7b1ede207f22a06929bf911`
- remote tools: `/mnt/disk1/thsxw/skillformer_obs_boundary_v1/tools/scaleout_rchar_v5_v2`
- receipt v6 SHA: `03d37853e80be5528a71c34dc318bc37da4cc516b8d1db3aa29b5d592448d191`
- plan / script / manifest: `958d195df93dd2299b06ae00f2ca80288f15d55e729a8711de0679094cec81bd` / `806305e7d3c946844768862d5296b501bb515fe8e6a5a66bec541b439cc8bd7c` / `bc2a31f7595f2cc2da1f3514a6278cf6cab9383f19844e4bd3c16e767e849c4c`
- script bytes: `1042262` < 1 MiB; selected `52` of fixed `65` NOT_STARTED parents.

## Parents (lexicographic order)

1. `2021.07.23.01.57.53_veh-47`
2. `2021.07.23.15.59.40_veh-47`
3. `2021.07.23.17.30.53_veh-47`
4. `2021.07.23.21.07.18_veh-47`
5. `2021.08.19.14.06.23_veh-45`
6. `2021.08.19.15.03.05_veh-45`
7. `2021.08.19.17.14.40_veh-45`
8. `2021.08.19.18.08.28_veh-45`
9. `2021.08.19.19.03.27_veh-45`
10. `2021.08.23.12.37.38_veh-45`
11. `2021.08.23.13.26.46_veh-45`
12. `2021.08.23.14.27.31_veh-45`
13. `2021.08.23.16.32.43_veh-45`
14. `2021.08.23.17.20.10_veh-45`
15. `2021.08.23.18.22.47_veh-45`
16. `2021.08.23.19.12.30_veh-45`
17. `2021.08.23.20.15.12_veh-45`
18. `2021.09.01.03.05.10_veh-49`
19. `2021.09.02.02.36.16_veh-49`
20. `2021.09.02.03.09.11_veh-49`
21. `2021.09.02.03.44.09_veh-49`
22. `2021.09.15.07.22.51_veh-49`
23. `2021.09.15.08.03.05_veh-49`
24. `2021.09.15.08.35.19_veh-49`
25. `2021.09.20.14.04.18_veh-08`
26. `2021.09.20.14.50.11_veh-08`
27. `2021.09.20.17.01.23_veh-08`
28. `2021.09.20.17.42.50_veh-08`
29. `2021.09.20.18.15.46_veh-08`
30. `2021.09.20.18.55.11_veh-08`
31. `2021.09.20.19.38.32_veh-08`
32. `2021.09.20.20.32.00_veh-08`
33. `2021.09.23.18.34.30_veh-28`
34. `2021.09.23.19.11.12_veh-28`
35. `2021.09.25.01.07.09_veh-51`
36. `2021.09.30.02.45.10_veh-50`
37. `2021.09.30.03.21.02_veh-50`
38. `2021.09.30.03.55.10_veh-50`
39. `2021.09.30.05.52.32_veh-50`
40. `2021.09.30.06.30.37_veh-50`
41. `2021.09.30.07.13.28_veh-50`
42. `2021.10.04.02.54.04_veh-49`
43. `2021.10.04.03.30.52_veh-49`
44. `2021.10.04.04.10.37_veh-49`
45. `2021.10.04.05.45.21_veh-49`
46. `2021.10.04.06.22.37_veh-49`
47. `2021.10.04.06.58.24_veh-49`
48. `2021.10.04.07.37.18_veh-49`
49. `2021.10.04.08.19.31_veh-49`
50. `2021.10.04.14.24.12_veh-28`
51. `2021.10.04.15.05.57_veh-28`
52. `2021.10.04.15.44.57_veh-28`

The two preserved failures `2021.07.22.17.54.22_veh-17` and `2021.07.23.00.10.00_veh-47` are excluded and remain on the separate retry path.

## Time

- start deadline: `2026-11-04T12:00:00+08:00`
- next mainline action: `2026-11-04T14:00:00+08:00`
- cutoff: `2026-11-04T11:55:00+08:00`
- policy expiry: `2026-11-04T12:45:00+08:00`
- clock basis: local; each future action must verify that the fixed clock record is still under 24 hours old.

## Execution and stop rules

A future approval must fix `control-upload -> engineering acceptance and record-result PASS -> batch-extract`. Each action is single-use; no retry, cleanup, automatic reconnect, or threshold relaxation. Coexistence fields must reflect the facts at approval time. VPN, hold, quiet window, and awake state require explicit user confirmation. CPU only; do not read B, use GPU, or write another mainline's paths.

Every started parent must pass receipt v6 and `validate_full_batch_acceptance_v4.py`. A suffix not started by cutoff remains NOT_STARTED; a failed parent becomes FAILED_PRESERVED and stops the batch. Record the result and confirm full lock before any hold release.

Fixed commands (not authorized now):

`python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v5.py v0b06 control-upload`

`python.exe -I -B D:\Codex\Skillformer\aris-handoff\tools\scaleout_batch_runner_v5.py v0b06 batch-extract`
