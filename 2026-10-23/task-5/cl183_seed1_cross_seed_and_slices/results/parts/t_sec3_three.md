| section | item | metric | stratum | stat | 种子 1 | 种子 2 | 种子 3 | 三种子算术平均 |
|---|---|---|---|---|---|---|---|---|
| counts | all windows | top1 | all | windows | 2915 | 2915 | 2915 | 2915.0 |
| counts | L_w = 0 | top1 | all | windows | 460 | 460 | 460 | 460.0 |
| counts | L_w = 1 | top1 | all | windows | 23 | 23 | 23 | 23.0 |
| counts | L_w >= 2 | top1 | all | windows | 2432 | 2432 | 2432 | 2432.0 |
| counts | L_w >= 2, H_w > 0 | top1 | all | windows | 2432 | 2432 | 2432 | 2432.0 |
| counts | L_w >= 2, H_w = 0 | top1 | all | windows | 0 | 0 | 0 | 0.0 |
| counts | L_w >= 1, H_w > 0 | top1 | all | windows | 2455 | 2454 | 2455 | 2454.6666666666665 |
| counts | L_w >= 1, H_w = 0 | top1 | all | windows | 0 | 1 | 0 | 0.3333333333333333 |
| counts | L_w >= 1, W_w > 0 | top1 | all | windows | 2455 | 2454 | 2453 | 2454.0 |
| counts | L_w >= 1, W_w = 0 | top1 | all | windows | 0 | 1 | 2 | 1.0 |
| counts | L_w >= 1, H_w > 0 and W_w = 0 (NA under AMB-18 r2) | top1 | all | windows | 0 | 1 | 2 | 1.0 |
| counts | L_w >= 1, exact max tied (t > 1) | top1 | all | windows | 0 | 0 | 0 | 0.0 |
| counts | L_w >= 1, exact min tied | top1 | all | windows | 0 | 0 | 0 | 0.0 |
| counts | L_w >= 2, H_w > 0 | pw | all | windows | 2432 | 2431 | 2432 | 2431.6666666666665 |
| counts | L_w >= 2, H_w = 0 | pw | all | windows | 0 | 1 | 0 | 0.3333333333333333 |
| counts | L_w >= 1, H_w > 0 | pw | all | windows | 2455 | 2453 | 2454 | 2454.0 |
| counts | L_w >= 1, H_w = 0 | pw | all | windows | 0 | 2 | 1 | 1.0 |
| counts | L_w >= 1, W_w > 0 | pw | all | windows | 2453 | 2451 | 2451 | 2451.6666666666665 |
| counts | L_w >= 1, W_w = 0 | pw | all | windows | 2 | 4 | 4 | 3.3333333333333335 |
| counts | L_w >= 1, H_w > 0 and W_w = 0 (NA under AMB-18 r2) | pw | all | windows | 2 | 4 | 4 | 3.3333333333333335 |
| counts | L_w >= 1, exact max tied (t > 1) | pw | all | windows | 0 | 0 | 0 | 0.0 |
| counts | L_w >= 1, exact min tied | pw | all | windows | 0 | 0 | 0 | 0.0 |
| counts | L_w >= 2, H_w > 0 | min | all | windows | 2432 | 2432 | 2432 | 2432.0 |
| counts | L_w >= 2, H_w = 0 | min | all | windows | 0 | 0 | 0 | 0.0 |
| counts | L_w >= 1, H_w > 0 | min | all | windows | 2455 | 2455 | 2455 | 2455.0 |
| counts | L_w >= 1, H_w = 0 | min | all | windows | 0 | 0 | 0 | 0.0 |
| counts | L_w >= 1, W_w > 0 | min | all | windows | 2454 | 2453 | 2451 | 2452.6666666666665 |
| counts | L_w >= 1, W_w = 0 | min | all | windows | 1 | 2 | 4 | 2.3333333333333335 |
| counts | L_w >= 1, H_w > 0 and W_w = 0 (NA under AMB-18 r2) | min | all | windows | 1 | 2 | 4 | 2.3333333333333335 |
| counts | L_w >= 1, exact max tied (t > 1) | min | all | windows | 0 | 0 | 0 | 0.0 |
| counts | L_w >= 1, exact min tied | min | all | windows | 0 | 0 | 0 | 0.0 |
| B7 | SST = 0 windows | top1 | all | count | 0 | 0 | 0 | 0.0 |
| B7 | SST_F = 0 windows | top1 | all | count | 0 | 0 | 0 | 0.0 |
| B7 | H_w = 0 windows (outside realisation ratio) | top1 | all | count | 0 | 0 | 0 | 0.0 |
| B7 | max \|SST - (SS_o + SS_i + SSE)\| | top1 | all | max | 1.1920928955078125e-07 | 8.940696716308594e-08 | 1.1920928955078125e-07 | 1.0927518208821614e-07 |
| B7 | max \|beta_F - beta\| | top1 | all | max | 3.410605131648481e-13 | 4.547473508864641e-13 | 4.547473508864641e-13 | 4.168517383125921e-13 |
| B7 | max \|SSE_F - SSE\| | top1 | all | max | 3.725290298461914e-09 | 9.313225746154785e-10 | 3.725290298461914e-09 | 2.7939677238464355e-09 |
| B7 | R2 | top1 | all | three-level mean | 0.963848960902587 | 0.9624804381867722 | 0.95626300052818 | 0.9608641332058464 |
| B7 | int_share | top1 | all | three-level mean | 0.036151039097413094 | 0.037519561813227756 | 0.0437369994718199 | 0.03913586679415358 |
| B7 | o_share | top1 | all | three-level mean | 0.5487809323593241 | 0.6181106881909756 | 0.5544277739747238 | 0.5737731315083412 |
| B7 | i_share | top1 | all | three-level mean | 0.41506802854326275 | 0.34436974999579667 | 0.4018352265534563 | 0.38709100169750527 |
| B7 | df_int_share | top1 | all | three-level mean | 0.041100540874831046 | 0.04257799377900015 | 0.04928022236628304 | 0.04431958567337141 |
| B7 | F_R2 | top1 | all | three-level mean | 0.8892441405551652 | 0.8813999910587796 | 0.8708972281108961 | 0.880513786574947 |
| B7 | F_int_share | top1 | all | three-level mean | 0.11075585944483475 | 0.1186000089412204 | 0.12910277188910385 | 0.119486213425053 |
| B7 | F_o_share | top1 | all | three-level mean | 0.041760580610899455 | 0.05936097218852241 | 0.05459630487462809 | 0.051905952558016645 |
| B7 | F_i_share | top1 | all | three-level mean | 0.8474835599442658 | 0.8220390188702572 | 0.8163009232362681 | 0.8286078340169304 |
| B7 | F_df_int_share | top1 | all | three-level mean | 0.12707920244798238 | 0.13718912601265884 | 0.147369839391159 | 0.13721272261726672 |
| B7 | spearman_hat | top1 | all | three-level mean | 0.9750007295601165 | 0.9746018152466769 | 0.9712552316495409 | 0.9736192588187782 |
| B7 | alpha_gdel_spearman | top1 | all | three-level mean | 0.9664840498996321 | 0.9665592587343772 | 0.9591674216752304 | 0.9640702434364132 |
| B7 | alpha_gdel_pearson | top1 | all | three-level mean | 0.986099691831986 | 0.981147063974549 | 0.9807237441960769 | 0.982656833334204 |
| B7 | R2 > 0.9 windows | top1 | all | count | 2228 | 2221 | 2155 | 2201.3333333333335 |
| B8 E-add | windows whose verification order differs between solvers (AMB-26) | top1 | cross | count | 0 | 0 | 0 | 0.0 |
| B8 E-add | windows whose hit differs between solvers (AMB-26) | top1 | cross; n=10 | count | 0 | 0 | 0 | 0.0 |
| B8 E-add | windows whose worst-side verified minimum or hit differs with descending tie order (critic 4.4 r2) | top1 | cross; n=10 | count | 0 | 0 | 0 | 0.0 |
| B8 E-add | windows whose worst-side cost differs with descending tie order (critic 4.4 r2) | top1 | cross | count | 0 | 0 | 0 | 0.0 |
| B8 E-add | max \|Spearman(sum-to-zero) - Spearman(min-norm)\| (AMB-26) | top1 | cross | max | 0.0 | 0.0 | 0.0 | 0.0 |
