## Direct numerical records, highest priority


Case W-A, n=5858 fixed scenarios. Same five-fold out-of-fold frozen policies. 20000 shared scenario draws with replacement, n per draw, percentile .025 and .975 linear. Statistics are frozen across draws. No refitting. Common 4972 replaceable scenarios. Both rules default to C when unavailable. Supports below are counts of windows, pooled counts are logical OR across seeds, pooled values are equal weights on three seed-specific contributions per scenario then all scenarios. A=actual S action, G=top displacement subset within A defined per seed. Event membership may differ across seeds. No raw draws. One column reported for X on A (zero off A so X complete), another for d on A (zeros elsewhere by design). All bands are for contribution with full denominator. Exact raw interval endpoints and point values in mm.

20261006 A_count 4230 G_count 846 X and A*d [{'point': 15.557701005212667, 'A95': [13.066174608530662, 18.066718164573995]}, {'point': 1.9902866072159069, 'A95': [-0.2343395483416758, 4.240422774840193]}] G*X and G*d [11.112258744124862, 2.1162606502351196]

20261007 A_count 3733 G_count 747 X and A*d [{'point': 14.188779303774538, 'A95': [11.82996895682701, 16.57662708956065]}, {'point': -0.025145031342065336, 'A95': [-2.189142925862964, 2.160739508130643]}] G*X and G*d [8.50768131864619, 1.2282453643850808]

20261008 A_count 3513 G_count 703 X and A*d [{'point': 20.097774690090525, 'A95': [16.328714917502296, 23.93540546761755]}, {'point': 1.4570564782405742, 'A95': [-1.7154481509118562, 4.756403225807106]}] G*X and G*d [15.028114437771105, 1.9056205940302047]

pool A_count 4354 G_count 1516 X and A*d [{'point': 16.614751666359243, 'A95': [14.385435155097298, 18.88857699081466]}, {'point': 1.1407326847048052, 'A95': [-0.6070601749538067, 2.9520073646642633]}] G*X and G*d [11.549351500180716, 1.750042202883468]

A-W full pooled W1 16.614751666359243 [14.385435155097298, 18.88857699081466] [13.876035998737105, 19.37581925282488]

A-W full pooled W4 15.406134165012304 [13.006884237270523, 17.787985834525262] [12.512527088408595, 18.20821436941551]

A-W full pooled W2 1.20861750134694 [-0.5734251959133233, 3.0702974815678545] [-0.9858570625917984, 3.4664660766476056]

Case W-B: 5858, 3 passing, 3247 replaceable per seed. X,Y,d seed and pooled point, .025 and .975 percentile, same resampling design. Compare endpoint types carefully.

[[20261006], 'W4', 0.7384591624353599, 0.16646338239966585, 1.309116717428778]

[[20261006], 'W2', 0.821394036138886, 0.23828533515388994, 1.395069280897627]

[[20261006], 'W1', 1.5598531985742463, 0.7961047839607397, 2.31628603814557]

[[20261007], 'W4', 0.4978884842379534, 0.08844576244063809, 0.9012313579867736]

[[20261007], 'W2', 1.1775891798054332, 0.5204794202623281, 1.830153413752942]

[[20261007], 'W1', 1.6754776640433864, 0.8778314732992775, 2.4800794235536965]

[[20261008], 'W4', 0.526430619823241, 0.020408252077829998, 1.0167082907190912]

[[20261008], 'W2', 2.336259443849596, 0.914105622984889, 3.8286314476461003]

[[20261008], 'W1', 2.8626900636728365, 1.3044301490266461, 4.478532336895182]

[[20261006, 20261007, 20261008], 'W4', 0.5875927554988514, 0.20385689922465605, 0.9619173117394414]

[[20261006, 20261007, 20261008], 'W2', 1.4450808865979718, 0.8288016987250114, 2.08576663196448]

[[20261006, 20261007, 20261008], 'W1', 2.0326736420968237, 1.24521882240382, 2.8301382553041097]

Case D-heldout A: 4817 windows, nested within recordings within vehicle-day. Use equal weights of 243 days, equal recordings within day, equal windows within recording. A day order and resampling signature common to all 12 rows; separate support from W. day.se is an actual reported analytical SE, not computed from the endpoints: square equals sum across cities (n_c/n)^2 times sample variance within city of paired day means divided by n_c. Day CI nominal 98.75% via studentized bootstrap, common bundle, 10000 draws. Cluster components are by vehicle, date and individual day key respectively; for grouping into k cells, each component is k/(k-1) times sum over cells of squared sums of deviations from global mean divided by 243^2. CGM variance component1+component2-component3 unless fallback. Use a component only at its legitimate aggregation level. Original X=S-C-med, Y=N6-C-med, d=S-N6. Average row is average across members at each day, then same computations.

S-C-med 20261006 point 6.587884971617644 day band 3.757916761131155 9.417853182104134 day SE 1.1171697596193042 cluster SE 1.1663999572740034 components [1.2517870875423085, 1.3571756626470615, 1.2484738898605732]

S-C-med 20261007 point 7.41079714153129 day band 4.1058320117653375 10.715762271297248 day SE 1.2834665778180885 cluster SE 1.5367651093283843 components [1.9243347677738687, 2.095190669859591, 1.657878436384379]

S-C-med 20261008 point 4.972824819908704 day band 2.2097645968337134 7.735885042983696 day SE 1.0895432238035134 cluster SE 1.5170477464143237 components [2.211982457455684, 1.2703563802278839, 1.1809049727827896]

S-C-med average point 6.323835644352546 day band 3.972577987387632 8.675093301317458 day SE 0.9299224952653414 cluster SE 1.131665417506124 components [1.1127576556871295, 1.0388196409345356, 0.8709106794423549]

N6-C-med 20261006 point 1.587364582100396 day band -1.415687927726003 4.590417091926795 day SE 1.198317005948769 cluster SE 0.8466564999602284 components [0.8223858934438, 1.3129504592778747, 1.4185091237967704]

N6-C-med 20261007 point 2.8658553220712446 day band -0.09716388728689918 5.828874531429388 day SE 1.199068502913999 cluster SE 0.9640724584826866 components [0.9569765847998836, 1.4005834489401274, 1.4281243285351595]

N6-C-med 20261008 point 3.1357973266342287 day band 1.1903515618634781 5.081243091404978 day SE 0.7553840396501519 cluster SE 0.8466554751563531 components [0.5990047286953661, 0.6871771507701644, 0.5693563858533006]

N6-C-med average point 2.529672410268623 day band 0.39621903201697517 4.66312578852027 day SE 0.8566997102270653 cluster SE 0.6675365197768509 components [0.4812675129378411, 0.6921509958355307, 0.7278135035375817]

S-N6 20261006 point 5.000520389517248 day band 2.209630267573716 7.7914105114607795 day SE 1.1154335281000658 cluster SE 1.2017624206380269 components [1.5562239028145328, 1.123120890334915, 1.2351118774916778]

S-N6 20261007 point 4.544941819460046 day band 1.7892701791072203 7.3006134598128725 day SE 1.1023845089932383 cluster SE 0.9340343776316442 components [1.1093914059340602, 0.9728360295218078, 1.2098072168581349]

S-N6 20261008 point 1.8370274932744755 day band -0.369064707891277 4.043119694440227 day SE 0.8629408250523887 cluster SE 1.2307138909826267 components [1.4433807475066023, 0.8073718054002056, 0.7360958714492111]

S-N6 average point 3.794163234083923 day band 1.9810360178067976 5.607290450361049 day SE 0.7144491093357439 cluster SE 0.7597611645509127 components [0.6241721503303536, 0.461722196304326, 0.5086573194749205]

All above numbers are pooled contributions/means or intervals, not individual rows. No roster or input histories. Other derived tables below supply more digits of W and holdout d positive/negative splits and off-action amounts. No evidence that seed-specific residuals, gates, hyperparameters, individual signs or covariance matrices are shared unless explicitly stated. The two W models are not independent samples of architectures. We do not supply a full cross-architecture paired contrast.

DENSE upcoming W panel if the protocol succeeds: common scenarios n=5858, primary 8 contrasts for each passed member and joint if at least two; individual B,W3,B-W3,W4,B+W4,W2,W1,B+W1 with possible missing intervals; supplemental P, Nminus, L, positive and negative arm components and possibly D_A, T_off, acted counts (not A*d interval). No new columns. Verify conditional forecasts only prospectively.
