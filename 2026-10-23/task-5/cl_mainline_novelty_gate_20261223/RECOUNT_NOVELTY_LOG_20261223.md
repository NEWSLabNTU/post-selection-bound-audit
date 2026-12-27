# Recount of the deep novelty search delivery (reviewer's own script, read-only)
report sha256 8779889d864e9bdab9410ad633ae246f611555d0e8058b5279bec38c0730d6b0
log sha256 33e1888ecb21b5d3bfb6904e1709a669ca9137857efffb45c41856c40b371f66
card headings in report: A 41, B 302, C 15, D 10, total 368
log records 1872: keyword_search 843, citation_step 410, web_search 619
keyword searches without an answer (hits empty): 343 of 843
scope 1 (trajectory, motion, driving) keyword searches: 109 records, 100 distinct query texts, 68 answered at least once, 32 never answered by any keyword channel
query strings listed in report section (a): 20 = 16 keyword + 4 web; keyword ones with no answered record: 4
  listed, no answer: (…) AND (abs:"post-hoc" OR abs:"post-processing" OR abs:"test-time" OR abs:"inference time")
  listed, no answer: select neighbours versus correct output of frozen trajectory predictor
  listed, no answer: neighbour selection trajectory prediction compared with residual refinement of outputs
  listed, no answer: where should information enter a frozen driving planner input or output
scope 1: opened 195, could 185, did 28, A 1, B 21, not done 157; classes sum to opened: True
scope 2: opened 262, could 258, did 147, A 19, B 98, not done 111; classes sum to opened: True
scope 3: opened 478, could 449, did 173, A 13, B 128, not done 276; classes sum to opened: True
scope 4: opened 168, could 155, did 76, A 8, B 55, not done 79; classes sum to opened: True
totals: opened 1103, could 1047, did 424, A 41, B 302, not done 623
merged.json papers: 1144 entries, 1083 unique by first identifier; reader notes naming a keyword scan, caption scan or abstract: 74
report lines naming the two pages fetched after a verification page: [4825, 4899, 5012]
never-answered scope-1 query texts:
   1 (abs:"trajectory prediction" or abs:"motion forecasting" or abs:"motion prediction" or abs:"trajectory forecasting") and (abs:frozen or abs:"model-agnostic" or abs:"plug-
   2 (abs:"trajectory prediction" or abs:"motion forecasting" or abs:"trajectory forecasting") and (abs:"post-hoc" or abs:"post-processing" or abs:"test-time" or abs:"inferenc
   3 (abs:"trajectory prediction" or abs:"motion prediction" or abs:"trajectory forecasting") and (abs:"prediction error" or abs:"prediction errors" or abs:"past errors") and 
   4 (abs:pedestrian or abs:crowd) and abs:"trajectory prediction" and (abs:"post-processing" or abs:"without retraining")
   5 (abs:pedestrian or abs:crowd) and abs:trajectory and abs:collision and (abs:"post-processing" or abs:"post-hoc" or abs:"test-time")
   6 (ti:trajectory or ti:motion) and abs:frozen and abs:"matched control"
   7 abs:trajectory and abs:diffusion and abs:guidance and abs:conditioning and (abs:traffic or abs:pedestrian or abs:driving)
   8 aircraft trajectory prediction error correction wind input post-processing machine learning
   9 all:knowmtp and all:motion and all:trajectory and all:prediction and all:input and all:agent and all:filter and all:model-agnostic
  10 collaborative forecasting infrastructure predictions fused with ego predictions output-level versus input-level
  11 collision avoidance post-processing deep learning pedestrian trajectory prediction
  12 collision avoidance post-processing deep learning pedestrian trajectory prediction social force hybrid
  13 collision refinement trajectory prediction test-time optimization of predicted trajectories neighbors
  14 frozen trajectory predictor residual correction plug-and-play
  15 guided diffusion trajectory prediction test-time guidance versus conditioning controllable traffic simulation
  16 id:2608.17882 or id:2608.10413 or id:2606.06311 or id:2502.16589 or id:2008.07519
  17 knowmtp motion trajectory prediction input agent filter model-agnostic
  18 late fusion versus early fusion cooperative trajectory prediction comparison
  19 map information input versus map-based post-processing motion forecasting off-road drivable area
  20 motion forecasting frozen refinement retrieval context selection
  21 motion forecasting online map drivable area post-processing constraint
  22 neighbour selection trajectory prediction compared with residual refinement of outputs
  23 physics-guided residual on frozen trajectory predictor constant velocity base
  24 pretrained trajectory predictor adapter prompt frozen backbone new domain
  25 previous prediction errors feedback trajectory prediction self-correction online error compensation
  26 select neighbours versus correct output of frozen trajectory predictor
  27 test-time repulsion post-processing collision pedestrian trajectory forecasting pretrained model
  28 ti:"learning through retrospection" and abs:trajectory
  29 traffic rules neural trajectory predictor rule-based post-hoc bayesian fusion robustness out-of-distribution
  30 trajectory prediction nearest neighbor retrieval baseline copy future
  31 vessel trajectory prediction residual correction error compensation model two-stage
  32 where should information enter a frozen driving planner input or output
stricter readings of the 41 A-level cards (from each card's level line and the report's note on fitting truths):
  level line says direct answer: 11 (A03 A10 A12 A18 A23 A26 A27 A28 A31 A33 A36)
  output side acts on the same frozen predictor's output (drop direct answer and A24): 29
  fitted against different truths at the two ends: 6 (A01 A02 A04 A08 A14 A21); all inside the previous set: True; left: 23
direction column of the A table, grouped by the reviewer from the report's wording (no significance judged):
  input side better 16, output side better 13, both ends better than output only 1, mixed or close 11
  mixed or close: A01 A06 A08 A10 A23 A28 A30 A31 A34 A36 A38
  wording of the inp group: A03:改输入更好 / A12:改输入更好 / A13:多数设置改查询更好（18 项里 15 项） / A15:改输入更好 / A18:改输入更好 / A19:改输入更好 / A20:改输入更好 / A24:改输入更好 / A25:改输入更好 / A26:改输入略好；投票得到提高量的 74% 至 93% / A27:改输入略好 / A29:改查询更好 / A32:5 个检索器里 4 个改查询更好 / A33:3 个数据集里 2 个进提示更好，AG News 接 / A40:只改输入略好；原文结论是只改输出不够 / A41:改输入更好（只有曲线，一个环境）
  wording of the out group: A02:列出的陆上 4 个时效里 3 个只修输出更好 / A05:只改输出远好于只改输入，两者都做最好 / A07:改输出更好（4 种骨干） / A09:只改输出更好（表中各组） / A11:改输出更好 / A14:修正输出更好 / A16:改输出更好 / A17:多数数据集只用输出更好 / A21:修正输出更好 / A22:输出端起主要作用（只有图） / A35:增益来自筛选与平均，更新提示没有可分辨的提高 / A37:列出的 6 项里 5 项放在输出端更好 / A39:改输出更好
