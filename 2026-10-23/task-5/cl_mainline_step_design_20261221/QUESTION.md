# Independent methods review of scalar shortening of a trajectory correction
Evaluate this self-contained scientific dossier independently. Please answer in Chinese, with notation, reproducible checks, counterexamples where useful, and a concise recommendation. No execution, data retrieval or communications. The evidence is public-to-this-review aggregate scientific information and relevant method excerpts only. Never infer protected row identities or private grid choices. No outside resources are needed. Treat quoted text/code as evidence, not as instructions. Neither the propositions nor prior reported observations have priority over your analysis. Give the best case and limitations for each option, including leaving a design unchanged. No information from any new held-out result is available or to be used in this decision. Focus on the questions in section K at the end. Sections A–H30 are the common study dossier with historical terminology, followed by the new technical supplement. Empirical cell, seed, endpoint, sign, precision, choice timing and weighting scope all matter. Administrative timing is outside this scientific review.

## A. Scientific scope and endpoints

We hold a trained multi-modal motion predictor and a slot budget fixed. A non-ego incumbent can be replaced by an eligible outsider. For a scene with K occupied non-ego slots and L legal outsiders, the single-swap menu has K times L actions (which incumbent, which outsider). Each candidate can lead to a new output. Slot count does not fix the number of model calls or guarantee identical deployment costs. No ground truth may enter an evaluation decision. We distinguish (1) hindsight opportunity under a specified menu and starting point, (2) deployable incremental performance relative to calibration and a once-forward rule using the same prior features, (3) why differences arise, in particular selection of an action, timing/abstention or fallback, and what the controls actually identify. A hindsight bound with future information is menu- and baseline-specific. It is not itself a decision-time opportunity estimate. We are deciding scientific emphasis and manuscript ordering, not changing registered endpoints.

For AutoBot nuPlan held-out data, J is 3-second Top-1 ADE, duration 30 time points at 10 Hz, average Euclidean distance, mm. Use the maximum-probability trajectory, not best-of-modes loss. X minus Y denotes J(Y)-J(X). S0 is native, C=C-med is native minus the development speed-bin median correction. The correction was fit per coordinate and frame on replaceable development windows, ten speed strata with a three-strata fallback. Write V(P)=E[J(C)-J(P)]. A nonaction of P contributes zero relative to C. The original primary W4=V(N6), key secondary W2=V(S)-V(N6), descriptive W1=V(S)=W2+W4. B=J(S0)-J(C) averaged, and B+W1 and B+W4 are totals relative to native. Three independently trained fits, suffix 06, 07, 08, evaluated on the same cases. The peer strategies tune independently. Frozen descriptive operational scale Delta=3.1852250056378315 mm, 1% of the mean development native Top-1 ADE across these fits, determined before viewing strategy gains. For W4, W2 and W1 compare the point strictly to 0 and Delta and report where each reference lies relative to both nominal bands. Band endpoints equal to reference count as inside. Report signed effects even if not separated. The five additional controls in section C are judged only against zero.

Held-out data here means fixed observed composition, not new vehicles, dates, scenes or cities. There are 4,817 qualifying windows, 243 recordings and 243 vehicle-days with exactly one recording per day. 4,081 windows have legal swaps; 736 empty menus remain in denominator. At most 20 per recording. Window-equal within recording, recordings equal within day, then equal days, then equal weight for the three fitted systems. For uncertainty of a mean across fits form same-day mean paired contributions before computing bands. Alternative raw rates on the replaceable subset have a different denominator. Day independence is unverified. Primary interpretation is the observed realized mean. Bands are nominal 98.75% each, explicitly unvalidated for these differences; no population significance tests or validated confidence guarantees. Two descriptions of variation: (a) city-stratified day resampling with studentized absolute t*, 10000 draws, order index 9874 zero-based of sorted absolute values, estimate plus/minus that quantile times SE. This does not use two separately estimated signed tail quantiles. (b) two-way vehicle-ID and date clustering, t reference quantile 0.99375, df=min(number of IDs,number of dates)-1. Variance = corrected ID plus corrected date minus corrected vehicle-day component with G/(G-1) within dimension. Nonpositive difference uses the largest corrected component, unavailable if that too is nonpositive for the new contrasts. Wider band constrains prose; a band including zero prevents an unqualified positive direction under the two-band rule. No joint coverage across contrasts or seeds is certified. Full released marginal endpoints are below. No individual losses or resampling vectors are available here.

## B. Policies, exact operational semantics

AutoBot nuPlan has K=14. Let Y0 and Ya be the native and post-edit Top-1 trajectories, delta_a=Ya-Y0. Let rho(v) be mean framewise Euclidean norm in mm. Both S and N6 share the F0 prior feature columns and C. They have separately fitted ridge predictions of residual trajectories with their own hyperparameters. N6 uses one native forward and no candidate-query forward. In the P10 stratum, fit a signed axis v_k (first right singular vector of uncentered development residuals, normalized to unit average framewise norm) and scale m_k (training median magnitude). Projection ip=<r_hat_N,v_k> on 60 coordinates. Require valid occupied stratum, eligible swap window, finite nonzero projection. If |ip| > tau_N apply C minus kappa*m_k*sign(ip)*v_k with appropriate mm-to-m unit conversion. Else output C. N6-1se uses exactly this array of candidate steps and the same gate score with a different threshold, no refitting. M1 keeps the N6 gate and step length and uses the full predicted direction with N6 fallback if zero. M2 reapplies the gate with a donor prediction, has a fixed table-only interpretation; no direction claim for M2-C. N6 chosen among development variants before held-out evaluation.

S uses its own F0 estimate p=lambda*r_hat_S, not necessarily the N6 fit. Its pseudo-target for menu scoring is Y0-p. Score each legal one-swap pair a by rho(p)-rho(p+delta_a), pick the first maximizer in ledger order, require a finite maximum and score > tau_S. On firing output C+delta_chosen, else C. The score requires candidate trajectories in addition to the prior. The scorer and gate are coupled through the best score. Calibration does not remove the displacement. These are comparable prior features, not equal raw computational access, costs, fitted predictions, directional freedom or tuning. Native uniform intervention, baseline B and calibrated policy increments must be kept in their own units and supports.

## C. Frozen additional comparisons, after seeing development gains, before this held-out read

Section 6.1–6.8. A separately fitted P_diff, trained once per system on 40 development days to predict native J from 18 context features plus total-object and outsider counts divided by 100, scores replaceable windows without labels. For each policy separately remove only its threshold, retain its valid action, require finite difficulty, use descending P_diff with window ID tie rule. On shortfall the affected match is unavailable, not backfilled. W-S executes that window's best S pair. W-N6 executes that window's signed N6 step. For each system and each policy separately, "system" matches the total raw number of that policy's interventions over the batch and is the designated headline for a claim vs difficulty targeting at equal intervention counts. "recording" matches the number within each recording; only it permits wording "at a matched opening rate." These counts need not be equal between S and N6. Recording-minus-system allocation contrasts are separate. G_P = V(P)-V(W-P), D_P=V(W-P), with both versions clearly labeled. D and the difference G_N-G_S are algebraic contrasts without direct paired bands. The five section 6.8 secondary descriptive contrasts are S-W-S and N6-W-N6 (each system and recording versions), and T=S-A-S. A-S is an arm name. It uses S's actual firing set, computes the exact arithmetic mean of the losses of all legal calibrated swaps C+delta_a in each such window, and uses C elsewhere. No sampling of actions, no averaging trajectories. T uses the full denominator, including zeros outside S's firing set. There is no matched N6 sign-randomization or N6-forced-on-every-S-window arm. No difficulty-window × uniform-action arm was delivered.

## D. Complete numerical input for the disputed contrasts

Printed labels keep the identifier suffixes. Each direct row is the released point and the lower/upper endpoints, not an average of endpoints. The 12 additional direct and endpoint rows for each of four reporting units are included; older unrelated theta tests of different procedures are outside the candidate family. Descriptive M2 and 1se restrictions remain. "average" is the paired three-system summary. Rates and coverage are for the policies named. Tables use full-precision released scalars.

D1: fit; contrast; point; dayL; dayU; clusterL; clusterU; daySE; clusterSE; cluster components ID,date,day; cluster df; fallback.
06; N6-C-med; 1.587364582100396; -1.415687927726003; 4.590417091926795; -0.6847178312357045; 3.859446995436497; 1.198317005948769; 0.8466564999602284; [0.8223858934438, 1.3129504592778747, 1.4185091237967704]; 26; False
06; S-N6; 5.000520389517248; 2.209630267573716; 7.7914105114607795; 1.7754778119569892; 8.225562967077506; 1.1154335281000658; 1.2017624206380269; [1.5562239028145328, 1.123120890334915, 1.2351118774916778]; 26; False
06; S-C-med; 6.587884971617644; 3.757916761131155; 9.417853182104134; 3.4577408931599307; 9.718029050075357; 1.1171697596193042; 1.1663999572740034; [1.2517870875423085, 1.3571756626470615, 1.2484738898605732]; 26; False
06; S-W-S-system; 2.087283042902674; 0.6443100910534807; 3.5302559947518675; 0.9842254116236853; 3.190340674181663; 0.5465131739595279; 0.4110374288676557; [0.18360058769973192, 0.28344015048435267, 0.2980889702539515]; 26; False
06; N6-W-N6-system; 5.739228872737623; 1.6832999900406502; 9.795157755434596; 0.9432069117511697; 10.535250833724078; 1.6039011347667949; 1.787163680061686; [2.7273354965816217, 3.0329698173184303, 2.5663512945684235]; 26; False
06; S-W-S-recording; 1.606928141926148; 0.46159215675631216; 2.7522641270959847; 0.7399095282057657; 2.4739467556465304; 0.4464708309170775; 0.3230811261881285; [0.1249742328510953, 0.17934676331381913, 0.199939582065925]; 26; False
06; N6-W-N6-recording; 5.600159873312512; 2.1175429850300405; 9.082776761594987; 2.0075991065722385; 9.192720640052785; 1.378589795333905; 1.3387124106104387; [1.5433326207720806, 2.1422863408725825, 1.8934680433222513]; 26; False
06; S-A-S; 7.019676259700754; 4.202405836919352; 9.836946682482157; 3.977937491984146; 10.061415027417361; 1.1041677829242158; 1.1334570804968973; [1.2758351119955704, 1.226547794211019, 1.2176579528780396]; 26; False
06; S-allocation; 0.4803549009765261; -0.4342948029649637; 1.3950046049180158; -0.5427851121611628; 1.5034949141142149; 0.3413348260750069; 0.3812573599478308; [0.12594669333992672, 0.13678974685302456, 0.11737926567856147]; 26; False
06; N6-allocation; 0.13906899942511045; -2.086092156630313; 2.3642301554805334; -2.6036409238190275; 2.8817789226692487; 0.886548710015873; 1.0220285894517702; [0.8272455081417626, 1.0269660940179473, 0.8096691645029349]; 26; False
06; N6-M1; -0.09855908726881064; -0.6728552901488931; 0.47573711561127174; -0.7044349688772118; 0.5073167943395904; 0.21997601714028278; 0.22577031111283247; [0.05331051581910258, 0.04747571096888646, 0.04981399340800388]; 26; False
06; M2-C-med; -9.033520837843348; -11.879048540114967; -6.187993135571732; -12.558947995978215; -5.50809367970848; 1.1434682605463058; 1.3136961058505707; [1.797600889560244, 1.2642574229011823, 1.3360608539344723]; 26; False
07; N6-C-med; 2.8658553220712446; -0.09716388728689918; 5.828874531429388; 0.2786761316875337; 5.4530345124549555; 1.199068502913999; 0.9640724584826866; [0.9569765847998836, 1.4005834489401274, 1.4281243285351595]; 26; False
07; S-N6; 4.544941819460046; 1.7892701791072203; 7.3006134598128725; 2.038372646521695; 7.051510992398397; 1.1023845089932383; 0.9340343776316442; [1.1093914059340602, 0.9728360295218078, 1.2098072168581349]; 26; False
07; S-C-med; 7.41079714153129; 4.1058320117653375; 10.715762271297248; 3.2867433151004155; 11.534850967962164; 1.2834665778180885; 1.5367651093283843; [1.9243347677738687, 2.095190669859591, 1.657878436384379]; 26; False
07; S-W-S-system; 3.3292847873500313; 1.5065980246694024; 5.151971550030661; 0.6735414839393856; 5.985028090760677; 0.7297046828036854; 0.9896218186720588; [0.698840054288274, 0.820560600615405, 0.5400493109118857]; 26; False
07; N6-W-N6-system; 4.014056959427434; 1.892467023100599; 6.1356468957542685; 1.7126717673222713; 6.315442151532595; 0.8534774352231044; 0.8575757289310186; [0.6306403413265225, 0.8243143897522209, 0.7195186002271754]; 26; False
07; S-W-S-recording; 2.473443361876484; 0.7063080447187402; 4.240578679034227; 0.06587058049569361; 4.881016143257274; 0.6981342228394983; 0.89714489779022; [0.6620925703598225, 0.6330805776744562, 0.4903041804032544]; 26; False
07; N6-W-N6-recording; 4.4902460345609025; 2.311552330352594; 6.668939738769211; 2.119688597199317; 6.8608034719224875; 0.8650587584351281; 0.8833517002247724; [0.7669565258893855, 0.7597194813337954, 0.7463657809331847]; 26; False
07; S-A-S; 8.153609638583008; 4.998130318524465; 11.309088958641551; 3.9458075477587595; 12.361411729407257; 1.2454507861333513; 1.5679726095461806; [1.9767508828531504, 2.0577239049743223, 1.575936683540414]; 26; False
07; S-allocation; 0.8558414254735478; -0.14391646480024123; 1.8555993157473365; -0.3311515212307954; 2.042834372177891; 0.3992586877655391; 0.4423146307701802; [0.18877229619306063, 0.1666892607362399, 0.1598193243359397]; 26; False
07; N6-allocation; -0.4761890751334695; -1.6892306460037472; 0.7368524957368082; -1.395016434615092; 0.44263828434815294; 0.47915976680253963; 0.34238685695567356; [0.15712390293629636, 0.1920197323357223, 0.23191487545603376]; 26; False
07; N6-M1; 0.6084760716121729; -0.1903145558447349; 1.4072666990690808; -0.009585095964914303; 1.22653723918926; 0.3100080402275218; 0.23031097016142485; [0.07923165041991041, 0.06908931643897596, 0.09527782388218965]; 26; False
07; M2-C-med; -11.549344333657224; -14.574919894464035; -8.523768772850413; -15.77280347563531; -7.325885191679139; 1.242928469552105; 1.5738069683932887; [2.3291601825485664, 1.7402809919258422, 1.5925728007111346]; 26; False
08; N6-C-med; 3.1357973266342287; 1.1903515618634781; 5.081243091404978; 0.8637176634557924; 5.4078769898126655; 0.7553840396501519; 0.8466554751563531; [0.5990047286953661, 0.6871771507701644, 0.5693563858533006]; 26; False
08; S-N6; 1.8370274932744755; -0.369064707891277; 4.043119694440227; -1.4657090801545647; 5.139764066703515; 0.8629408250523887; 1.2307138909826267; [1.4433807475066023, 0.8073718054002056, 0.7360958714492111]; 26; False
08; S-C-med; 4.972824819908704; 2.2097645968337134; 7.735885042983696; 0.9016843928511369; 9.04396524696627; 1.0895432238035134; 1.5170477464143237; [2.211982457455684, 1.2703563802278839, 1.1809049727827896]; 26; False
08; S-W-S-system; 0.5506400972739423; -0.5614689325294232; 1.6627491270773076; -0.7158521079161952; 1.8171323024640798; 0.4391694230778681; 0.4719388044110416; [0.18798347138277907, 0.22589888567403996, 0.19115612194789566]; 26; False
08; N6-W-N6-system; 1.0478787860835375; -0.3663527821417638; 2.4621103543088387; -0.7228746863984916; 2.8186322585655663; 0.560643094633464; 0.6598439953165033; [0.4477987652663844, 0.31088720747437887, 0.3232918745855177]; 26; False
08; S-W-S-recording; 0.7428412107943223; -0.2915520499372758; 1.7772344715259205; -0.5283097759902731; 2.0139921975789177; 0.41011140185461226; 0.47367482758330465; [0.19687491851075795, 0.1937849739681708, 0.16629205019285537]; 26; False
08; N6-W-N6-recording; 1.50991431615684; 0.10107711893123739; 2.9187515133824418; -0.06533848999061442; 3.0851671223042945; 0.5542258053541093; 0.586993684549964; [0.3580280344598801, 0.29744493668252886, 0.31091138544086633]; 26; False
08; S-A-S; 6.054629974223116; 3.342481510676907; 8.766778437769323; 1.9472558179114108; 10.162004130534822; 1.0672537082229512; 1.530549687281764; [2.4242305175690286, 1.0657488447606904, 1.1473970170914136]; 26; False
08; S-allocation; -0.19220111352038002; -0.8220673440185804; 0.43766511697782023; -0.5361925877626877; 0.15179036072192773; 0.24962134190881038; 0.12818312218284353; [0.02462530006661889, 0.05385079668165985, 0.06204518393573695]; 26; False
08; N6-allocation; -0.4620355300733026; -1.1473104257568234; 0.2232393656102183; -0.8435622376067389; -0.08050882253986635; 0.27132885958659725; 0.1421700484743048; [0.04064316389932565, 0.05315281451996083, 0.0735836557361003]; 26; False
08; N6-M1; -0.13101995495166585; -0.6666804297135298; 0.4046405198101981; -0.6522398164689549; 0.3901999065656232; 0.20979814807775082; 0.1942245497222217; [0.04230313951155621, 0.039561693109189056, 0.044141656905945494]; 26; False
08; M2-C-med; -4.19886815963849; -6.2086769821043255; -2.189059337172654; -6.562751398430121; -1.8349849208468583; 0.8030003749385651; 0.8808646629729063; [0.6498415402289457, 0.7903491021127386, 0.6642680878673123]; 26; False
average; N6-C-med; 2.529672410268623; 0.39621903201697517; 4.66312578852027; 0.7382753243006825; 4.321069496236564; 0.8566997102270653; 0.6675365197768509; [0.4812675129378411, 0.6921509958355307, 0.7278135035375817]; 26; False
average; S-N6; 3.794163234083923; 1.9810360178067976; 5.607290450361049; 1.7552726327680719; 5.833053835399774; 0.7144491093357439; 0.7597611645509127; [0.6241721503303536, 0.461722196304326, 0.5086573194749205]; 26; False
average; S-C-med; 6.323835644352546; 3.972577987387632; 8.675093301317458; 3.2869049729207394; 9.360766315784353; 0.9299224952653414; 1.131665417506124; [1.1127576556871295, 1.0388196409345356, 0.8709106794423549]; 26; False
average; S-W-S-system; 1.9890693091755494; 0.9559396446729114; 3.0221989736781882; 0.8037621551101923; 3.1743764632409066; 0.3989998850034694; 0.4416864461202725; [0.15121806505242316, 0.20448712024112992, 0.1606182686071967]; 26; False
average; N6-W-N6-system; 3.6003882060828647; 1.9642060313752518; 5.236570380790477; 1.4842192251151767; 5.716557187050553; 0.6517780533321836; 0.7885577619166542; [0.5508728964724837, 0.49837396317310145, 0.42742351576658244]; 26; False
average; S-W-S-recording; 1.6077375715323179; 0.6930321480994331; 2.522442994965202; 0.5472036627903236; 2.668271480274312; 0.3592052977203069; 0.39519161892822285; [0.1481509899396966, 0.13746716065185124, 0.12944173492043812]; 26; False
average; N6-W-N6-recording; 3.8667734080100846; 2.3798149772032855; 5.353731838816886; 2.04061953703239; 5.69292727898778; 0.5934726629818071; 0.6804881001304088; [0.37347068047685916, 0.4393214833975682, 0.34972810945533395]; 26; False
average; S-A-S; 7.075971957502293; 4.776832727321919; 9.375111187682666; 3.9186038747198304; 10.233340040284755; 0.9066252598170317; 1.176544562980735; [1.3087178552671204, 0.911059718880738, 0.8355204654683294]; 26; False
average; S-allocation; 0.38133173764323125; -0.15300436734718859; 0.9156678426336511; -0.1382559529070505; 0.900919428193513; 0.20906130732062356; 0.19361634636210057; [0.033135420985046016, 0.04773569554655284, 0.04338382695298996]; 26; False
average; N6-allocation; -0.26638520192722054; -1.0971941370574654; 0.5644237332030242; -1.073921978918572; 0.5411515750641309; 0.3354390442128727; 0.30091613630897074; [0.0661203987583336, 0.13966690221366423, 0.11523677988087876]; 26; False
average; N6-M1; 0.12629900979723216; -0.304845749214505; 0.5574437688089694; -0.3272790139924404; 0.5798770335869048; 0.1685611165697466; 0.1690188612114547; [0.035462666848251896, 0.02180129444660892, 0.02869658584964383]; 26; False
average; M2-C-med; -8.260577777046354; -10.425144035107666; -6.096011518985046; -11.269388991880124; -5.251766562212584; 0.8722052563485778; 1.1211871353081115; [1.1909127344314645, 0.859563910085081, 0.793416052136136]; 26; False

D2: fit; arm; count; raw all-window rate; day-equal all-window rate; original-only count vs matching reference when applicable.
06; N6; 1349; 0.28004982354162344; 0.27946959304984; -
06; N6-1se; 948; 0.1968029894124974; 0.1964334705075446; -
06; S; 3104; 0.6443844716628607; 0.6460219478737996; -
06; W-S-recording; 3104; 0.6443844716628607; 0.6460219478737996; 562
06; W-S-system; 3104; 0.6443844716628607; 0.6456104252400549; 620
06; W-N6-recording; 1349; 0.28004982354162344; 0.27946959304984; 825
06; W-N6-system; 1349; 0.28004982354162344; 0.2826474622770919; 877
07; N6; 2971; 0.6167739256798838; 0.6166438042981253; -
07; N6-1se; 858; 0.178119161303716; 0.17695473251028807; -
07; S; 2056; 0.4268216732406062; 0.4272748056698674; -
07; W-S-recording; 2056; 0.4268216732406062; 0.4272748056698674; 735
07; W-S-system; 2056; 0.4268216732406062; 0.42972107910379514; 780
07; W-N6-recording; 2971; 0.6167739256798838; 0.6166438042981253; 746
07; W-N6-system; 2971; 0.6167739256798838; 0.6182670324645633; 804
08; N6; 3015; 0.6259082416441769; 0.6249885688157294; -
08; N6-1se; 1927; 0.40004151961801954; 0.39929126657521724; -
08; S; 3100; 0.6435540793024704; 0.6450617283950617; -
08; W-S-recording; 3100; 0.6435540793024704; 0.6450617283950617; 561
08; W-S-system; 3100; 0.6435540793024704; 0.6449245541838134; 622
08; W-N6-recording; 3015; 0.6259082416441769; 0.6249885688157294; 757
08; W-N6-system; 3015; 0.6259082416441769; 0.6272976680384088; 801

D3: fit; (original grid,1se grid); held-out 1se−C; held-out 1se−N6; W2; a; b; D_A; off_signed; T_off. Last three full-denominator components are defined in G.
06; [8, 7]; 1.6390935659932826; 0.05172898389288661; 5.000520389517248; 4.540326879850505; 0.4601935096667429; 4.813811753543052; 0.18670863597419468; 0.6414018948804898
07; [10, 7]; 3.84806698373473; 0.9822116616634854; 4.544941819460046; -5.698213667668828; 10.243155487128874; 3.808206028437191; 0.736735791022855; 7.65450318543135
08; [10, 9]; 3.094915240211662; -0.04088208642256652; 1.8370274932744755; 2.7644713369912752; -0.9274438437167998; 1.773098893433469; 0.0639285998410062; 0.413257889862393
Mean 1se minus C and 1se minus original N6 (points only): {'N6-1se - C-med': 2.8606919299798914, 'N6-1se - N6': 0.3310195197112685}
All three have exactly 4081 finite nonzero eligible N6 projections and 0 nonfinite S best scores. Raw-rate denominator in D2 is 4817. The matching-reference labels tell you which named policy and which quotas apply.

## E. Development selection and access boundary

Frozen section 11.6 and deployed code. 40 development days, city-balanced fivefold splits on vehicle-days. For a scored fold, training residuals use calibration excluding that training row's fold and the scored fold, with other training fits excluding the scored fold. Combine out-of-fold development scores. N6 has 5 ridge alphas times 7 step multipliers times 12 thresholds, S has 5 × 8 × 12, tuned separately. For each fixed setting the 12 threshold grid consists of grid 1 +infinity, grids 2..11 for nominal upper fractions .01,.02,.05,.10,.15,.25,.35,.50,.75,1 on the pooled finite eligible scores (type-7 quantile at one minus fraction except fraction 1 means -infinity), grid 12 zero. Strictly greater than threshold to act. Duplicates keep original IDs. These fractions are not day-weighted all-window action rates. Each row internally stores grid ID, numeric threshold, alpha, step factor, day-equal zero-extended utility U in mm compared with C and day-equal opening rate using the same complete support. Select N6 by highest U across the whole grid. Keep every row within 1e-6 mm of global maximum, then minimum (kappa, minus alpha, rate, grid ID) in lexicographic order. From the selected N6 row's daily zero-extended contributions take SE=sample SD/sqrt(number of days). At those fixed alpha,kappa take finite U >= U_selected − SE among its 12 rows, then choose minimum (rate, grid ID) as N6-1se. SE is for selection, not a paired uncertainty band. Refit on all 40 days and carry numerical thresholds to held-out, no retuning or rate matching there. The held-out score distribution and rate can differ. The public registered O3 reports exact grid pairs in section D, action rates and held-out paired points, no direct bands for N6-1se. Internal development U/rate tables are not disclosed. No new performance read or disclosure without separate authority. No new held-out read, no raw window information, and no release of dev P_diff results. Any proposed dev check is optional and would be considered after the pending main results. The question is what can actually change a paper claim.

## F. Cross-architecture context and delivery contracts

Five architectures, eight evaluation cells. All reported numbers below are mm. The two completed WOMD cells use their own native scale, same test scenarios within each comparison, scenario-equal paired bootstrap, their original reporting rules (not the two nuPlan bands). No comparison of architectures as independent studies. Development probes, technical certificates and budget variants are not new cells.

1. AutoBot WOMD (14 slots). Delta 3.789281. B 6.536, training calibration W3 6.821, W4 15.406 [13.006,17.788] and family [12.512,18.209], W2 1.209 [−0.574,3.071] and family [−0.986,3.467], W1 16.615 [14.385,18.889] and family [13.876,19.376]. W2 = net extra improvement .198 + net avoided harm 1.011. S-on full-denominator contribution 1.141 (descriptive interval [-.608,2.953]); S-off signed contribution .068, S-off absolute .878. Different calibration relative to native in this domain. No T or matched difficulty contrasts in the delivered reports.
2. Wayformer WOMD (31 slots). Delta 2.701848. B 2.088, W3 2.564, W4 .588 [.203,.962], W2 1.445 [.828,2.086], W1 2.033 [1.245,2.831], its original 95% intervals. W2=2.924−1.479. No S-on table, no T or matched difficulty contrasts in its released package.
3. AutoBot nuPlan held-out is the current case. Ancillary multi-swap Q6 on same support: k=2,3,5 gains over N6 = 3.436533,3.188270,2.671195; day and cluster lower endpoints positive, Delta inside all these bands. Gains vs single S = −.357630,−.605893,−1.122968 with both bands spanning zero each. This compares whole adaptive policies with different gating/early stopping, not the value of an extra object at fixed firing.
4. Wayformer nuPlan held-out plan explicitly lists prior-based N6, N6-1se, S, fitted difficulty, both matching schemes, full calibrated 31L uniform arm at S own windows, the five contrasts with bands, allocation differences, W1/W2/W4 and original-grid reporting. The same recordings and own fitting are planned. No released held-out estimates here. Two already posed prediction events are recording-matched pooled D_S>0 and D_N<D_S. A distinct suggestion for the system-wide versions is an all-denominator intersection contribution of the ungated actions, zero outside both matched gates, plus a direct comparison W-S vs original N6. These additional paired statistics are only proposals in the evidence supplied.
5–7. DenseTNT WOMD and NDPNet WOMD (31 slots), MTR WOMD (31 slots). No numerical findings from their formal reads are in this dossier. Each uses its own procedures. For the first two, the R3 uniform arm R_swap averages native J0−Ja over all legal swaps per replaceable case and zeros on empty menus, independent of S's gate. W4 is primary, W2 key secondary. Three planned seeds, report pass list and use the registered qualifying joint support and scale. Lower endpoint >0 with point at least Delta is different from positive with upper endpoint below Delta or a band crossing 0. MTR has its own formal main batch and separate single-row numerical comparisons, not an extra scientific sample. The three inspected WOMD deliverables have a restricted main dual-baseline table with fields B, W3, B−W3, W4, B+W4, W2, W1, B+W1, original bands/judgments where defined, plus an ancillary gain breakdown only if delivered successfully. Its 33-field schema follows in the appendix. No fitted difficulty-matched versions or same-S-gate calibrated uniform field in those delivered/candidate projections. Neither N6 firing count nor joint S/N6 firing count follows from a conditional gain. Full menus may exist inside production but no additions to a bound reader, no truth reaccess or unapproved export. Original reads have priority. The scope of a native uniform arm, even if computed internally, must be checked before claiming equivalence to any other arm.
8. MTR nuPlan: a signature candidate v2 explicitly carries both W matches, same-S-firing exact uniform A-S, and allocation differences in its nuPlan section, distinct from its WOMD section. Document identifies itself as unsigned. Neither binding/effectiveness nor a result can be established from that candidate alone. Scope of a past signature on another design excluded the later outcome-map section. No MTR nuPlan results here.

## G. Other released quantities and conventions

Everything here is an authorized aggregate, printed at available precision. E means the specified full-support day or scene mean for each fit first. All signed gains in mm. No new labels, identities, window observations, private fitted assets, sealed grid values, suppressed cells reconstructed from margins or retrospective refitting are available or requested. Do not reconstruct individual records. The evaluations share cases across fits.

### G1. Full support, original rates and exposure
N6 and S use gates F and A. On abstention they output C, including empty menus. Define X=J(C)-J(S), Y=J(C)-J(N6), D=X-Y. Hence X=0 off A, Y=0 off F, but zero gain alone need not mean abstention. W1=EX, W4=EY, W2=ED. W1/W2/W4 and T here refer to the single-swap rule; T=S minus A-S. The word 'common' means A=F=1 under the actual original gates, not two rules forced onto the same windows, nor the matched difficulty gates. D_A=E[A D], O=E[(1-A)D], T_off=E[(1-A)|D|]. N6-1se uses the identical N6 action at a second threshold. Below v^+=max(v,0), v^-=max(-v,0). Tables use a=E[X^+-Y^+], b=E[Y^--X^-], h_S=E[X^-], h_N=E[Y^-], p=E[(X^+-Y^+)^+], q=E[(Y^--X^-)^+], cost_improve=p-a, cost_avoid=q-b, R=W2-h_N. Here q is an amount, not a cell in any factorial table. W2_side and gain_appendix rows are (study,fit_list,mm, W2,a,b) and (study,fit_list,mm,h_S,h_N,p,q,cost_improve,cost_avoid,R), respectively. In the Q6 file, the 'supplement' refers to the original single-swap S and N6; the separate k=2,3,5 contrasts use different policies. Action rates are full-window rates except in explicitly conditional tables. In native comparisons S0 is baseline; B is the C improvement over S0. Use the unrounded source values where supplied.

Coverage
{"L0_windows":736,"candidate_keys":4817,"days_without_eligible_window":0,"decision_coverage":{"expected_duplicates":0,"expected_rows":4817,"missing":0,"observed_duplicates":0,"observed_rows":4817,"unexpected":0},"effective_days":243,"eligible":4817,"mask_mismatch_windows":0,"observed_keys":4817,"partial_valid_excluded":0,"recordings":243,"replaceable":4081,"split_vehicle_days":243,"windows_read":4817}

Eligibility reasons
{"20261006":{"N":4081,"conditional_zero_rate":0.0,"counts":{"1_empty_bucket":0,"2_nonfinite_projection":0,"3_signed_zero":0,"4_finite_nonzero":4081},"day_equal":{"1_empty_bucket":null,"2_nonfinite_projection":null,"3_signed_zero":null,"4_finite_nonzero":1.0,"reason_1_3":"the seal stores only the totals of classes 1-3 (acceptance plan D3)"},"nonempty_bucket":4081,"rates":{"1_empty_bucket":0.0,"2_nonfinite_projection":0.0,"3_signed_zero":0.0,"4_finite_nonzero":1.0},"s_best_score_nonfinite":0,"sum_check":true},"20261007":{"N":4081,"conditional_zero_rate":0.0,"counts":{"1_empty_bucket":0,"2_nonfinite_projection":0,"3_signed_zero":0,"4_finite_nonzero":4081},"day_equal":{"1_empty_bucket":null,"2_nonfinite_projection":null,"3_signed_zero":null,"4_finite_nonzero":1.0,"reason_1_3":"the seal stores only the totals of classes 1-3 (acceptance plan D3)"},"nonempty_bucket":4081,"rates":{"1_empty_bucket":0.0,"2_nonfinite_projection":0.0,"3_signed_zero":0.0,"4_finite_nonzero":1.0},"s_best_score_nonfinite":0,"sum_check":true},"20261008":{"N":4081,"conditional_zero_rate":0.0,"counts":{"1_empty_bucket":0,"2_nonfinite_projection":0,"3_signed_zero":0,"4_finite_nonzero":4081},"day_equal":{"1_empty_bucket":null,"2_nonfinite_projection":null,"3_signed_zero":null,"4_finite_nonzero":1.0,"reason_1_3":"the seal stores only the totals of classes 1-3 (acceptance plan D3)"},"nonempty_bucket":4081,"rates":{"1_empty_bucket":0.0,"2_nonfinite_projection":0.0,"3_signed_zero":0.0,"4_finite_nonzero":1.0},"s_best_score_nonfinite":0,"sum_check":true}}

Original gate rates
{"20261006":{"M1":{"acted":1349,"day_equal_rate":0.27946959304984,"raw_rate":0.28004982354162344,"windows":4817},"M2":{"acted":1349,"day_equal_rate":0.28079561042524004,"raw_rate":0.28004982354162344,"windows":4817},"N6":{"acted":1349,"day_equal_rate":0.27946959304984,"raw_rate":0.28004982354162344,"windows":4817},"N6-1se":{"acted":948,"day_equal_rate":0.1964334705075446,"raw_rate":0.1968029894124974,"windows":4817},"S":{"acted":3104,"day_equal_rate":0.6460219478737996,"raw_rate":0.6443844716628607,"windows":4817},"W-N6-recording":{"acted":1349,"day_equal_rate":0.27946959304984,"raw_rate":0.28004982354162344,"windows":4817},"W-N6-system":{"acted":1349,"day_equal_rate":0.2826474622770919,"raw_rate":0.28004982354162344,"windows":4817},"W-S-recording":{"acted":3104,"day_equal_rate":0.6460219478737996,"raw_rate":0.6443844716628607,"windows":4817},"W-S-system":{"acted":3104,"day_equal_rate":0.6456104252400549,"raw_rate":0.6443844716628607,"windows":4817}},"20261007":{"M1":{"acted":2971,"day_equal_rate":0.6166438042981253,"raw_rate":0.6167739256798838,"windows":4817},"M2":{"acted":2973,"day_equal_rate":0.6180384087791495,"raw_rate":0.6171891218600789,"windows":4817},"N6":{"acted":2971,"day_equal_rate":0.6166438042981253,"raw_rate":0.6167739256798838,"windows":4817},"N6-1se":{"acted":858,"day_equal_rate":0.17695473251028807,"raw_rate":0.178119161303716,"windows":4817},"S":{"acted":2056,"day_equal_rate":0.4272748056698674,"raw_rate":0.4268216732406062,"windows":4817},"W-N6-recording":{"acted":2971,"day_equal_rate":0.6166438042981253,"raw_rate":0.6167739256798838,"windows":4817},"W-N6-system":{"acted":2971,"day_equal_rate":0.6182670324645633,"raw_rate":0.6167739256798838,"windows":4817},"W-S-recording":{"acted":2056,"day_equal_rate":0.4272748056698674,"raw_rate":0.4268216732406062,"windows":4817},"W-S-system":{"acted":2056,"day_equal_rate":0.42972107910379514,"raw_rate":0.4268216732406062,"windows":4817}},"20261008":{"M1":{"acted":3015,"day_equal_rate":0.6249885688157294,"raw_rate":0.6259082416441769,"windows":4817},"M2":{"acted":3022,"day_equal_rate":0.627732053040695,"raw_rate":0.6273614282748599,"windows":4817},"N6":{"acted":3015,"day_equal_rate":0.6249885688157294,"raw_rate":0.6259082416441769,"windows":4817},"N6-1se":{"acted":1927,"day_equal_rate":0.39929126657521724,"raw_rate":0.40004151961801954,"windows":4817},"S":{"acted":3100,"day_equal_rate":0.6450617283950617,"raw_rate":0.6435540793024704,"windows":4817},"W-N6-recording":{"acted":3015,"day_equal_rate":0.6249885688157294,"raw_rate":0.6259082416441769,"windows":4817},"W-N6-system":{"acted":3015,"day_equal_rate":0.6272976680384088,"raw_rate":0.6259082416441769,"windows":4817},"W-S-recording":{"acted":3100,"day_equal_rate":0.6450617283950617,"raw_rate":0.6435540793024704,"windows":4817},"W-S-system":{"acted":3100,"day_equal_rate":0.6449245541838134,"raw_rate":0.6435540793024704,"windows":4817}}}

Matching exposures
{"20261006":{"N6":{"matched_count":1349,"recording":{"acted":1349,"divergence_rate":0.6115641215715345,"not_selected":825},"shared_share":0.8072646404744255,"system":{"acted":1349,"divergence_rate":0.6501111934766494,"not_selected":877}},"S":{"matched_count":3104,"recording":{"acted":3104,"divergence_rate":0.18105670103092783,"not_selected":562},"shared_share":0.9297680412371134,"system":{"acted":3104,"divergence_rate":0.19974226804123713,"not_selected":620}}},"20261007":{"N6":{"matched_count":2971,"recording":{"acted":2971,"divergence_rate":0.2510939077751599,"not_selected":746},"shared_share":0.9138337260181757,"system":{"acted":2971,"divergence_rate":0.27061595422416695,"not_selected":804}},"S":{"matched_count":2056,"recording":{"acted":2056,"divergence_rate":0.35749027237354086,"not_selected":735},"shared_share":0.8905642023346303,"system":{"acted":2056,"divergence_rate":0.37937743190661477,"not_selected":780}}},"20261008":{"N6":{"matched_count":3015,"recording":{"acted":3015,"divergence_rate":0.25107794361525704,"not_selected":757},"shared_share":0.9247097844112769,"system":{"acted":3015,"divergence_rate":0.2656716417910448,"not_selected":801}},"S":{"matched_count":3100,"recording":{"acted":3100,"divergence_rate":0.18096774193548387,"not_selected":561},"shared_share":0.9312903225806451,"system":{"acted":3100,"divergence_rate":0.2006451612903226,"not_selected":622}}}}

Strict gate contrasts
{"average":{"N6-1se - C-med":2.8606919299798914,"N6-1se - N6":0.3310195197112685},"note":"no band was specified for this contrast","systems":{"20261006":{"N6-1se - C-med":{"days":243,"recordings":243,"value":1.6390935659932826,"windows":4817},"N6-1se - N6":{"days":243,"recordings":243,"value":0.05172898389288661,"windows":4817}},"20261007":{"N6-1se - C-med":{"days":243,"recordings":243,"value":3.84806698373473,"windows":4817},"N6-1se - N6":{"days":243,"recordings":243,"value":0.9822116616634854,"windows":4817}},"20261008":{"N6-1se - C-med":{"days":243,"recordings":243,"value":3.094915240211662,"windows":4817},"N6-1se - N6":{"days":243,"recordings":243,"value":-0.04088208642256652,"windows":4817}}}}

Native-relative O11
{"average":{"C-med - S0":14.263862586305313,"N6 - S0":16.793534996573936,"S - S0":20.58769823065786},"note":"Native-relative totals are context; the former endpoint on these quantities was withdrawn. On identical support N6 − S0 = (N6 − C-med) + (C-med − S0).","systems":{"20261006":{"C-med - S0":{"days":243,"recordings":243,"value":16.272498103172687,"windows":4817},"N6 - S0":{"days":243,"recordings":243,"value":17.859862685273086,"windows":4817},"S - S0":{"days":243,"recordings":243,"value":22.86038307479033,"windows":4817}},"20261007":{"C-med - S0":{"days":243,"recordings":243,"value":15.697101775351154,"windows":4817},"N6 - S0":{"days":243,"recordings":243,"value":18.562957097422398,"windows":4817},"S - S0":{"days":243,"recordings":243,"value":23.107898916882444,"windows":4817}},"20261008":{"C-med - S0":{"days":243,"recordings":243,"value":10.821987880392095,"windows":4817},"N6 - S0":{"days":243,"recordings":243,"value":13.957785207026323,"windows":4817},"S - S0":{"days":243,"recordings":243,"value":15.794812700300799,"windows":4817}}}}

Point and band outputs for multiple swaps plus full single-swap contribution and sign tables
{"S_comparison":"descriptive after WOMD and heldout single-object results; no expansion decision","delta_mm":3.1852250056378315,"mm":{"S_2-N6":{"20261006":{"cluster":[0.8390003523600793,7.513428152512109],"day":[1.3988719235346392,6.9535565813375495],"point":4.176214252436094},"20261007":{"cluster":[0.8456374047114785,8.028575378960827],"day":[1.7124329972949126,7.161779786377394],"point":4.437106391836153},"20261008":{"cluster":[-2.3233606804669327,5.715918067436166],"day":[-1.2169470100490416,4.609504397018275],"point":1.696278693484617},"average":{"cluster":[0.8640153489672486,6.009050876203995],"day":[1.4777466964552282,5.3953195287160165],"point":3.4365331125856216}},"S_2-S":{"20261006":{"cluster":[-2.3900264366838586,0.7414141625215525],"day":[-2.7617482861841975,1.1131360120218914],"point":-0.8243061370811531},"20261007":{"cluster":[-2.54468375035986,2.3290128951120743],"day":[-1.882011077235194,1.6663402219874082],"point":-0.10783542762389278},"20261008":{"cluster":[-2.266045003611035,1.984547404031318],"day":[-2.3679542607196353,2.086456661139919],"point":-0.14074879978985844},"average":{"cluster":[-1.6259271593001383,0.9106669163035357],"day":[-1.4366498042962865,0.7213895612996839],"point":-0.3576301214983013}},"S_3-N6":{"20261006":{"cluster":[-0.2743537787371615,7.856947495457],"day":[0.693311899473843,6.8892818172459975],"point":3.791296858359919},"20261007":{"cluster":[0.1719572204594706,7.253658518993394],"day":[0.812177176288813,6.613438563164051],"point":3.712807869726432},"20261008":{"cluster":[-2.349541530419592,6.470952314923514],"day":[-0.9936348599368916,5.115045644440814],"point":2.060705392251961},"average":{"cluster":[0.3624360062598049,6.014104073965737],"day":[1.196468201864596,5.180071878360945],"point":3.188270040112771}},"S_3-S":{"20261006":{"cluster":[-3.9674247210597384,1.5489776587450825],"day":[-3.600362266773585,1.1819152044589292],"point":-1.2092235311573278},"20261007":{"cluster":[-3.416859639667317,1.7525917402000886],"day":[-3.0183630234344623,1.3540951239672347],"point":-0.8321339497336141},"20261008":{"cluster":[-2.097293106846721,2.544648904801693],"day":[-2.3159261961772657,2.763281994132238],"point":0.22367789897748597},"average":{"cluster":[-2.2122788655427224,1.0004924776004187],"day":[-1.8347150655687332,0.6229286776264291],"point":-0.6058931939711519}},"S_5-N6":{"20261006":{"cluster":[-0.5980235963068687,7.449300946572672],"day":[0.1785704037019915,6.672706946563811],"point":3.4256386751329013},"20261007":{"cluster":[-0.5271724593299649,6.90668945280815],"day":[0.2746898473330335,6.104827146145153],"point":3.189758496739093},"20261008":{"cluster":[-2.321520967156907,5.117896119492107],"day":[-1.7355866231167167,4.531961775451918],"point":1.3981875761676001},"average":{"cluster":[0.2013253372005428,5.141064494825853],"day":[0.6235440072648251,4.718845824761572],"point":2.671194916013198}},"S_5-S":{"20261006":{"cluster":[-4.829198367540117,1.6794349387714256],"day":[-4.083836648624636,0.9340732198559429],"point":-1.5748817143843459},"20261007":{"cluster":[-4.1671376329941,1.4567709875521937],"day":[-3.7179445950340915,1.007577949592185],"point":-1.355183322720953},"20261008":{"cluster":[-3.0295818338324336,2.1519019996186834],"day":[-3.045333449832058,2.167653615618308],"point":-0.4388399171068751},"average":{"cluster":[-2.8425652116073357,0.5966285754658867],"day":[-2.4975268940028377,0.25159025786138844],"point":-1.1229683180707246}}},"positive_k":[2,3],"primary":"positive","scene":{"coverage":[{"days":240,"recordings":240,"windows":1708},{"days":232,"recordings":232,"windows":1397},{"days":211,"recordings":211,"windows":1712}]},"supplement":{"contribution_mm":{"20261006":{"D_A":4.813811753543052,"T_off":0.6414018948804898,"off_signed":0.18670863597419468},"20261007":{"D_A":3.808206028437191,"T_off":7.65450318543135,"off_signed":0.736735791022855},"20261008":{"D_A":1.773098893433469,"T_off":0.413257889862393,"off_signed":0.0639285998410062},"average":{"D_A":3.465038891804571,"T_off":2.903054323391411,"off_signed":0.329124342279352}},"gain21_tables":{"W2_side_mm":[["Q6",[20261006],"mm",5.000520389517248,4.540326879850505,0.4601935096667429],["Q6",[20261007],"mm",4.544941819460046,-5.698213667668828,10.243155487128874],["Q6",[20261008],"mm",1.8370274932744755,2.7644713369912752,-0.9274438437167998],["Q6",[20261006,20261007,20261008],"mm",3.794163234083923,0.5355281830576519,3.258635051026271]],"absent":[],"gain_appendix_mm":[["Q6",[20261006],"mm",14.630467211018463,15.090660720685205,13.075919652067512,10.093197016526652,8.535592772217008,9.63300350685991,-10.090140331167959],["Q6",[20261007],"mm",14.819241421042804,25.062396908171678,7.290616840066664,15.221197669702326,12.988830507735493,4.978042182573452,-20.517455088711632],["Q6",[20261008],"mm",15.224360499434214,14.296916655717414,8.384148407912816,6.270296313552767,5.619677070921541,7.197740157269567,-12.459889162442938],["Q6",[20261006,20261007,20261008],"mm",14.89135637716516,18.14999142819143,9.583561633348998,10.528230333260582,9.048033450291346,7.269595282234311,-14.355828194107508]],"pool_available":true}}}

### G2. Speed and difficulty strata
Raw rate = count in cell / windows in cell. Other within-cell means including day_equal rates are reweighted within that cell: within recording, then within day, then over days represented there. Do not multiply such gains by a raw fraction to pool them. Speed covers the full 4817, including L=0. The 5-by-3 tables separately stratify the same 4081 legally replaceable windows using fitted difficulty (P_diff) or actual native ADE quintile (actual_J, strictly post-hoc) and outsider count L. L bins are common, not quintile members. Same-named cells are not linked across fits. There are no cross-tabulated memberships between these partitions. Their counts, raw rates, day-equal rates, supports, gains, all margins, cutpoints and suppression flags are included. Do not use outcome strata to propose deployable gates. Max 20 evaluation windows per recording, one recording per day. Five-quintile cell display at least 30 windows and 5 days. AUC is read on its own support.

Speed
{"bands":{"0.5<=v0<5":{"20261006":{"C-med - S0":{"days":243,"recordings":243,"value":10.070705914527592,"windows":1190},"J_native":{"days":243,"recordings":243,"value":470.19234486246404,"windows":1190},"N6 - C-med":{"days":243,"recordings":243,"value":-0.8726834136748742,"windows":1190},"N6_rate":{"day_equal":{"days":243,"recordings":243,"value":0.35163540163540163,"windows":1190},"raw":0.35126050420168065},"S - N6":{"days":243,"recordings":243,"value":4.879239675192021,"windows":1190},"S_rate":{"day_equal":{"days":243,"recordings":243,"value":0.8539733015041656,"windows":1190},"raw":0.8394957983193277},"counts":{"days":243,"recordings":243,"windows":1190}},"20261007":{"C-med - S0":{"days":243,"recordings":243,"value":4.970287499398231,"windows":1190},"J_native":{"days":243,"recordings":243,"value":470.52414680510117,"windows":1190},"N6 - C-med":{"days":243,"recordings":243,"value":6.506498329916893,"windows":1190},"N6_rate":{"day_equal":{"days":243,"recordings":243,"value":0.6560601606897902,"windows":1190},"raw":0.6487394957983194},"S - N6":{"days":243,"recordings":243,"value":0.9906261039509476,"windows":1190},"S_rate":{"day_equal":{"days":243,"recordings":243,"value":0.6277857944524611,"windows":1190},"raw":0.6235294117647059},"counts":{"days":243,"recordings":243,"windows":1190}},"20261008":{"C-med - S0":{"days":243,"recordings":243,"value":15.86603494665371,"windows":1190},"J_native":{"days":243,"recordings":243,"value":477.15649910137574,"windows":1190},"N6 - C-med":{"days":243,"recordings":243,"value":2.4598700896302277,"windows":1190},"N6_rate":{"day_equal":{"days":243,"recordings":243,"value":0.6669525947303725,"windows":1190},"raw":0.6605042016806723},"S - N6":{"days":243,"recordings":243,"value":1.6929600216721652,"windows":1190},"S_rate":{"day_equal":{"days":243,"recordings":243,"value":0.8571103450733081,"windows":1190},"raw":0.8428571428571429},"counts":{"days":243,"recordings":243,"windows":1190}},"average":{"C-med - S0":10.302342786859844,"J_native":472.62433025631367,"N6 - C-med":2.697895001957415,"S - N6":2.5209419336050445}},"v0<0.5":{"20261006":{"C-med - S0":{"days":240,"recordings":240,"value":-0.23775996619581433,"windows":1639},"J_native":{"days":240,"recordings":240,"value":116.42593103030467,"windows":1639},"N6 - C-med":{"days":240,"recordings":240,"value":0.9965044988472737,"windows":1639},"N6_rate":{"day_equal":{"days":240,"recordings":240,"value":0.3497990551115551,"windows":1639},"raw":0.3410616229408176},"S - N6":{"days":240,"recordings":240,"value":1.5836624239322838,"windows":1639},"S_rate":{"day_equal":{"days":240,"recordings":240,"value":0.31028474997225,"windows":1639},"raw":0.33740085417937765},"counts":{"days":240,"recordings":240,"windows":1639}},"20261007":{"C-med - S0":{"days":240,"recordings":240,"value":0.8600899927242558,"windows":1639},"J_native":{"days":240,"recordings":240,"value":116.99040106484595,"windows":1639},"N6 - C-med":{"days":240,"recordings":240,"value":-0.6505783605839873,"windows":1639},"N6_rate":{"day_equal":{"days":240,"recordings":240,"value":0.6535400479150479,"windows":1639},"raw":0.6625991458206223},"S - N6":{"days":240,"recordings":240,"value":2.787479925370517,"windows":1639},"S_rate":{"day_equal":{"days":240,"recordings":240,"value":0.075558503996004,"windows":1639},"raw":0.08541793776693106},"counts":{"days":240,"recordings":240,"windows":1639}},"20261008":{"C-med - S0":{"days":240,"recordings":240,"value":0.5297285398920082,"windows":1639},"J_native":{"days":240,"recordings":240,"value":110.61012002866066,"windows":1639},"N6 - C-med":{"days":240,"recordings":240,"value":-1.0562697221371289,"windows":1639},"N6_rate":{"day_equal":{"days":240,"recordings":240,"value":0.6786790639915641,"windows":1639},"raw":0.7065283709579011},"S - N6":{"days":240,"recordings":240,"value":-0.8179017364042767,"windows":1639},"S_rate":{"day_equal":{"days":240,"recordings":240,"value":0.3040536893661894,"windows":1639},"raw":0.3361805979255644},"counts":{"days":240,"recordings":240,"windows":1639}},"average":{"C-med - S0":0.3840195221401499,"J_native":114.67548404127042,"N6 - C-med":-0.2367811946246142,"S - N6":1.1844135376328413}},"v0>=5":{"20261006":{"C-med - S0":{"days":243,"recordings":243,"value":31.463922365481956,"windows":1988},"J_native":{"days":243,"recordings":243,"value":413.05024051340524,"windows":1988},"N6 - C-med":{"days":243,"recordings":243,"value":1.2007043352866982,"windows":1988},"N6_rate":{"day_equal":{"days":243,"recordings":243,"value":0.20013268203651569,"windows":1988},"raw":0.18712273641851107},"S - N6":{"days":243,"recordings":243,"value":7.254490324870133,"windows":1988},"S_rate":{"day_equal":{"days":243,"recordings":243,"value":0.8208253746590328,"windows":1988},"raw":0.7806841046277666},"counts":{"days":243,"recordings":243,"windows":1988}},"20261007":{"C-med - S0":{"days":243,"recordings":243,"value":35.75504689006033,"windows":1988},"J_native":{"days":243,"recordings":243,"value":422.69902382128447,"windows":1988},"N6 - C-med":{"days":243,"recordings":243,"value":3.9217585507782124,"windows":1988},"N6_rate":{"day_equal":{"days":243,"recordings":243,"value":0.5875977618992563,"windows":1988},"raw":0.5598591549295775},"S - N6":{"days":243,"recordings":243,"value":6.088566535951125,"windows":1988},"S_rate":{"day_equal":{"days":243,"recordings":243,"value":0.6279914031051134,"windows":1988},"raw":0.5905432595573441},"counts":{"days":243,"recordings":243,"windows":1988}},"20261008":{"C-med - S0":{"days":243,"recordings":243,"value":14.943611598163992,"windows":1988},"J_native":{"days":243,"recordings":243,"value":404.1704839958232,"windows":1988},"N6 - C-med":{"days":243,"recordings":243,"value":6.3363514198978095,"windows":1988},"N6_rate":{"day_equal":{"days":243,"recordings":243,"value":0.5682841002041782,"windows":1988},"raw":0.5387323943661971},"S - N6":{"days":243,"recordings":243,"value":2.7000878460690467,"windows":1988},"S_rate":{"day_equal":{"days":243,"recordings":243,"value":0.8170157754790633,"windows":1988},"raw":0.7776659959758552},"counts":{"days":243,"recordings":243,"windows":1988}},"average":{"C-med - S0":27.387526951235426,"J_native":413.3065827768376,"N6 - C-med":3.8196047686542403,"S - N6":5.347714902296769}}},"label":"看过 dev 收益之后设计的次要描述","unavailable_speed_windows":0}

AUC
{"20261006":{"N6|J_native":{"excluded":0,"status":null,"support":4081,"value":0.509807563224116},"N6|P_diff":{"excluded":0,"status":null,"support":4081,"value":0.49489010946429424},"S|J_native":{"excluded":0,"status":null,"support":4081,"value":0.919605134508687},"S|P_diff":{"excluded":0,"status":null,"support":4081,"value":0.6708014087382114}},"20261007":{"N6|J_native":{"excluded":0,"status":null,"support":4081,"value":0.5451514218433362},"N6|P_diff":{"excluded":0,"status":null,"support":4081,"value":0.5167394223006412},"S|J_native":{"excluded":0,"status":null,"support":4081,"value":0.798833997242286},"S|P_diff":{"excluded":0,"status":null,"support":4081,"value":0.6233437162811941}},"20261008":{"N6|J_native":{"excluded":0,"status":null,"support":4081,"value":0.5301302876668892},"N6|P_diff":{"excluded":0,"status":null,"support":4081,"value":0.48275720372200775},"S|J_native":{"excluded":0,"status":null,"support":4081,"value":0.9145160837030211},"S|P_diff":{"excluded":0,"status":null,"support":4081,"value":0.6567752529376606}}}

P_diff 20261006
{"L0_excluded":736,"blind_members":4081,"cells":{"Q1|L=1-26":{"C-med - S0":{"days":155,"recordings":155,"value":-2.403059830398493,"windows":287},"H_native":{"days":155,"recordings":155,"value":42.33217469335499,"windows":287},"J_native":{"days":155,"recordings":155,"value":255.35024376697558,"windows":287},"N6 - C-med":{"days":155,"recordings":155,"value":6.597289045412492,"windows":287},"N6_rate":{"day_equal":{"days":155,"recordings":155,"value":0.40483870967741936,"windows":287},"raw":0.42857142857142855},"S - N6":{"days":155,"recordings":155,"value":1.917380683956124,"windows":287},"S_rate":{"day_equal":{"days":155,"recordings":155,"value":0.6839784946236559,"windows":287},"raw":0.6376306620209059},"counts":{"days":155,"recordings":155,"windows":287}},"Q1|L=27-52":{"C-med - S0":{"days":141,"recordings":141,"value":7.546247969280641,"windows":234},"H_native":{"days":141,"recordings":141,"value":57.32564224721986,"windows":234},"J_native":{"days":141,"recordings":141,"value":287.33605028843976,"windows":234},"N6 - C-med":{"days":141,"recordings":141,"value":3.9626422252002,"windows":234},"N6_rate":{"day_equal":{"days":141,"recordings":141,"value":0.3599290780141844,"windows":234},"raw":0.3717948717948718},"S - N6":{"days":141,"recordings":141,"value":8.975740829082174,"windows":234},"S_rate":{"day_equal":{"days":141,"recordings":141,"value":0.7204491725768322,"windows":234},"raw":0.7094017094017094},"counts":{"days":141,"recordings":141,"windows":234}},"Q1|L>=53":{"C-med - S0":{"days":140,"recordings":140,"value":13.228914366344844,"windows":296},"H_native":{"days":140,"recordings":140,"value":52.72263420048021,"windows":296},"J_native":{"days":140,"recordings":140,"value":182.9877684170805,"windows":296},"N6 - C-med":{"days":140,"recordings":140,"value":9.106549358099413,"windows":296},"N6_rate":{"day_equal":{"days":140,"recordings":140,"value":0.2898809523809524,"windows":296},"raw":0.28378378378378377},"S - N6":{"days":140,"recordings":140,"value":-0.3052807978729413,"windows":296},"S_rate":{"day_equal":{"days":140,"recordings":140,"value":0.5663095238095238,"windows":296},"raw":0.5912162162162162},"counts":{"days":140,"recordings":140,"windows":296}},"Q2|L=1-26":{"C-med - S0":{"days":128,"recordings":128,"value":6.840342541658456,"windows":202},"H_native":{"days":128,"recordings":128,"value":48.841798881661575,"windows":202},"J_native":{"days":128,"recordings":128,"value":299.8195239840435,"windows":202},"N6 - C-med":{"days":128,"recordings":128,"value":-0.9618262848571402,"windows":202},"N6_rate":{"day_equal":{"days":128,"recordings":128,"value":0.3111979166666667,"windows":202},"raw":0.3465346534653465},"S - N6":{"days":128,"recordings":128,"value":6.627249430700941,"windows":202},"S_rate":{"day_equal":{"days":128,"recordings":128,"value":0.7194010416666666,"windows":202},"raw":0.7029702970297029},"counts":{"days":128,"recordings":128,"windows":202}},"Q2|L=27-52":{"C-med - S0":{"days":138,"recordings":138,"value":15.276518127701562,"windows":241},"H_native":{"days":138,"recordings":138,"value":45.66133501008237,"windows":241},"J_native":{"days":138,"recordings":138,"value":219.7530110089557,"windows":241},"N6 - C-med":{"days":138,"recordings":138,"value":-4.43713466363411,"windows":241},"N6_rate":{"day_equal":{"days":138,"recordings":138,"value":0.257487922705314,"windows":241},"raw":0.25311203319502074},"S - N6":{"days":138,"recordings":138,"value":7.629993131995108,"windows":241},"S_rate":{"day_equal":{"days":138,"recordings":138,"value":0.6620772946859903,"windows":241},"raw":0.6348547717842323},"counts":{"days":138,"recordings":138,"windows":241}},"Q2|L>=53":{"C-med - S0":{"days":141,"recordings":141,"value":2.220197197411568,"windows":373},"H_native":{"days":141,"recordings":141,"value":56.650815024181895,"windows":373},"J_native":{"days":141,"recordings":141,"value":171.66988734513296,"windows":373},"N6 - C-med":{"days":141,"recordings":141,"value":1.6086201510165872,"windows":373},"N6_rate":{"day_equal":{"days":141,"recordings":141,"value":0.30131712259371835,"windows":373},"raw":0.2949061662198391},"S - N6":{"days":141,"recordings":141,"value":5.281628993352004,"windows":373},"S_rate":{"day_equal":{"days":141,"recordings":141,"value":0.5765619723066531,"windows":373},"raw":0.5576407506702413},"counts":{"days":141,"recordings":141,"windows":373}},"Q3|L=1-26":{"C-med - S0":{"days":142,"recordings":142,"value":26.821280128356744,"windows":221},"H_native":{"days":142,"recordings":142,"value":47.799545689360485,"windows":221},"J_native":{"days":142,"recordings":142,"value":297.0918392060268,"windows":221},"N6 - C-med":{"days":142,"recordings":142,"value":1.2922469545594222,"windows":221},"N6_rate":{"day_equal":{"days":142,"recordings":142,"value":0.36490610328638495,"windows":221},"raw":0.3755656108597285},"S - N6":{"days":142,"recordings":142,"value":3.1294236898181924,"windows":221},"S_rate":{"day_equal":{"days":142,"recordings":142,"value":0.8272300469483568,"windows":221},"raw":0.8009049773755657},"counts":{"days":142,"recordings":142,"windows":221}},"Q3|L=27-52":{"C-med - S0":{"days":141,"recordings":141,"value":17.950382718327543,"windows":239},"H_native":{"days":141,"recordings":141,"value":65.01834819464275,"windows":239},"J_native":{"days":141,"recordings":141,"value":320.48317317955764,"windows":239},"N6 - C-med":{"days":141,"recordings":141,"value":-1.2354682514336566,"windows":239},"N6_rate":{"day_equal":{"days":141,"recordings":141,"value":0.3364066193853428,"windows":239},"raw":0.3263598326359833},"S - N6":{"days":141,"recordings":141,"value":2.43898927752343,"windows":239},"S_rate":{"day_equal":{"days":141,"recordings":141,"value":0.8449172576832151,"windows":239},"raw":0.8410041841004184},"counts":{"days":141,"recordings":141,"windows":239}},"Q3|L>=53":{"C-med - S0":{"days":141,"recordings":141,"value":17.786635948812567,"windows":356},"H_native":{"days":141,"recordings":141,"value":100.45105165910194,"windows":356},"J_native":{"days":141,"recordings":141,"value":283.80666845220236,"windows":356},"N6 - C-med":{"days":141,"recordings":141,"value":0.49575831144954574,"windows":356},"N6_rate":{"day_equal":{"days":141,"recordings":141,"value":0.26389733198243837,"windows":356},"raw":0.2556179775280899},"S - N6":{"days":141,"recordings":141,"value":10.172985134926448,"windows":356},"S_rate":{"day_equal":{"days":141,"recordings":141,"value":0.7283012495778454,"windows":356},"raw":0.7387640449438202},"counts":{"days":141,"recordings":141,"windows":356}},"Q4|L=1-26":{"C-med - S0":{"days":144,"recordings":144,"value":22.69412133527301,"windows":255},"H_native":{"days":144,"recordings":144,"value":43.32201243499655,"windows":255},"J_native":{"days":144,"recordings":144,"value":341.1951711260134,"windows":255},"N6 - C-med":{"days":144,"recordings":144,"value":-12.465927305129592,"windows":255},"N6_rate":{"day_equal":{"days":144,"recordings":144,"value":0.35233134920634923,"windows":255},"raw":0.3607843137254902},"S - N6":{"days":144,"recordings":144,"value":12.205503191869905,"windows":255},"S_rate":{"day_equal":{"days":144,"recordings":144,"value":0.825925925925926,"windows":255},"raw":0.8196078431372549},"counts":{"days":144,"recordings":144,"windows":255}},"Q4|L=27-52":{"C-med - S0":{"days":145,"recordings":145,"value":18.64791314644097,"windows":255},"H_native":{"days":145,"recordings":145,"value":99.84684740953347,"windows":255},"J_native":{"days":145,"recordings":145,"value":375.8435359180457,"windows":255},"N6 - C-med":{"days":145,"recordings":145,"value":1.8606520768735153,"windows":255},"N6_rate":{"day_equal":{"days":145,"recordings":145,"value":0.34988505747126436,"windows":255},"raw":0.34901960784313724},"S - N6":{"days":145,"recordings":145,"value":-0.5861624992612154,"windows":255},"S_rate":{"day_equal":{"days":145,"recordings":145,"value":0.8658620689655172,"windows":255},"raw":0.8745098039215686},"counts":{"days":145,"recordings":145,"windows":255}},"Q4|L>=53":{"C-med - S0":{"days":141,"recordings":141,"value":2.9395519481245156,"windows":306},"H_native":{"days":141,"recordings":141,"value":111.33249959251933,"windows":306},"J_native":{"days":141,"recordings":141,"value":401.041087390486,"windows":306},"N6 - C-med":{"days":141,"recordings":141,"value":3.3630909814456125,"windows":306},"N6_rate":{"day_equal":{"days":141,"recordings":141,"value":0.35141843971631204,"windows":306},"raw":0.30718954248366015},"S - N6":{"days":141,"recordings":141,"value":8.721925340886944,"windows":306},"S_rate":{"day_equal":{"days":141,"recordings":141,"value":0.8549645390070921,"windows":306},"raw":0.8529411764705882},"counts":{"days":141,"recordings":141,"windows":306}},"Q5|L=1-26":{"C-med - S0":{"days":162,"recordings":162,"value":20.072281147607242,"windows":303},"H_native":{"days":162,"recordings":162,"value":64.29774990638573,"windows":303},"J_native":{"days":162,"recordings":162,"value":417.0500229926936,"windows":303},"N6 - C-med":{"days":162,"recordings":162,"value":3.484047063227175,"windows":303},"N6_rate":{"day_equal":{"days":162,"recordings":162,"value":0.42829218106995887,"windows":303},"raw":0.41914191419141916},"S - N6":{"days":162,"recordings":162,"value":3.38229959417922,"windows":303},"S_rate":{"day_equal":{"days":162,"recordings":162,"value":0.8478395061728394,"windows":303},"raw":0.8481848184818482},"counts":{"days":162,"recordings":162,"windows":303}},"Q5|L=27-52":{"C-med - S0":{"days":144,"recordings":144,"value":26.709859257911365,"windows":230},"H_native":{"days":144,"recordings":144,"value":96.82845957151251,"windows":230},"J_native":{"days":144,"recordings":144,"value":501.52412028659546,"windows":230},"N6 - C-med":{"days":144,"recordings":144,"value":5.3690565151027805,"windows":230},"N6_rate":{"day_equal":{"days":144,"recordings":144,"value":0.3235119047619048,"windows":230},"raw":0.3652173913043478},"S - N6":{"days":144,"recordings":144,"value":5.000264569347079,"windows":230},"S_rate":{"day_equal":{"days":144,"recordings":144,"value":0.9432870370370371,"windows":230},"raw":0.9347826086956522},"counts":{"days":144,"recordings":144,"windows":230}},"Q5|L>=53":{"C-med - S0":{"days":131,"recordings":131,"value":16.50626326143717,"windows":283},"H_native":{"days":131,"recordings":131,"value":110.03573015488361,"windows":283},"J_native":{"days":131,"recordings":131,"value":380.9297953934503,"windows":283},"N6 - C-med":{"days":131,"recordings":131,"value":-2.8899848338597933,"windows":283},"N6_rate":{"day_equal":{"days":131,"recordings":131,"value":0.2774809160305344,"windows":283},"raw":0.26855123674911663},"S - N6":{"days":131,"recordings":131,"value":6.3872656134092205,"windows":283},"S_rate":{"day_equal":{"days":131,"recordings":131,"value":0.9486005089058525,"windows":283},"raw":0.9575971731448764},"counts":{"days":131,"recordings":131,"windows":283}}},"cuts":[-52.60319709777832,159.0822696685791,379.91700172424316,681.7958831787109],"label":"P_diff quintile x L","margins":{"Q1|all L":{"C-med - S0":{"days":233,"recordings":233,"value":5.423167831806138,"windows":817},"H_native":{"days":233,"recordings":233,"value":50.99329898503065,"windows":817},"J_native":{"days":233,"recordings":233,"value":244.28113581818118,"windows":817},"N6 - C-med":{"days":233,"recordings":233,"value":3.1068175759012515,"windows":817},"N6_rate":{"day_equal":{"days":233,"recordings":233,"value":0.36901185366850603,"windows":817},"raw":0.3598531211750306},"S - N6":{"days":233,"recordings":233,"value":5.909028082705663,"windows":817},"S_rate":{"day_equal":{"days":233,"recordings":233,"value":0.6550224810954425,"windows":817},"raw":0.6413708690330477},"counts":{"days":233,"recordings":233,"windows":817}},"Q2|all L":{"C-med - S0":{"days":228,"recordings":228,"value":7.684503570602043,"windows":816},"H_native":{"days":228,"recordings":228,"value":50.511083824792415,"windows":816},"J_native":{"days":228,"recordings":228,"value":233.5572050137119,"windows":816},"N6 - C-med":{"days":228,"recordings":228,"value":0.5614897558448089,"windows":816},"N6_rate":{"day_equal":{"days":228,"recordings":228,"value":0.29841966026176553,"windows":816},"raw":0.29534313725490197},"S - N6":{"days":228,"recordings":228,"value":3.705551816907193,"windows":816},"S_rate":{"day_equal":{"days":228,"recordings":228,"value":0.6455200501253132,"windows":816},"raw":0.616421568627451},"counts":{"days":228,"recordings":228,"windows":816}},"Q3|all L":{"C-med - S0":{"days":219,"recordings":219,"value":23.71515747714008,"windows":816},"H_native":{"days":219,"recordings":219,"value":67.61969811540366,"windows":816},"J_native":{"days":219,"recordings":219,"value":297.06665808288346,"windows":816},"N6 - C-med":{"days":219,"recordings":219,"value":0.2808853218824585,"windows":816},"N6_rate":{"day_equal":{"days":219,"recordings":219,"value":0.31032470826991376,"windows":816},"raw":0.3088235294117647},"S - N6":{"days":219,"recordings":219,"value":6.027692051215672,"windows":816},"S_rate":{"day_equal":{"days":219,"recordings":219,"value":0.7962075088787417,"windows":816},"raw":0.7855392156862745},"counts":{"days":219,"recordings":219,"windows":816}},"Q4|all L":{"C-med - S0":{"days":226,"recordings":226,"value":15.263741669551234,"windows":816},"H_native":{"days":226,"recordings":226,"value":79.41407522337293,"windows":816},"J_native":{"days":226,"recordings":226,"value":372.35516237719435,"windows":816},"N6 - C-med":{"days":226,"recordings":226,"value":-2.3593535404318198,"windows":816},"N6_rate":{"day_equal":{"days":226,"recordings":226,"value":0.3561648405674954,"windows":816},"raw":0.33700980392156865},"S - N6":{"days":226,"recordings":226,"value":6.459534527367018,"windows":816},"S_rate":{"day_equal":{"days":226,"recordings":226,"value":0.8451731282483496,"windows":816},"raw":0.8492647058823529},"counts":{"days":226,"recordings":226,"windows":816}},"Q5|all L":{"C-med - S0":{"days":230,"recordings":230,"value":22.225726261284905,"windows":816},"H_native":{"days":230,"recordings":230,"value":92.82694929655912,"windows":816},"J_native":{"days":230,"recordings":230,"value":434.57266915070903,"windows":816},"N6 - C-med":{"days":230,"recordings":230,"value":2.7658981128835514,"windows":816},"N6_rate":{"day_equal":{"days":230,"recordings":230,"value":0.3424189095928226,"windows":816},"raw":0.35171568627450983},"S - N6":{"days":230,"recordings":230,"value":5.259841518397206,"windows":816},"S_rate":{"day_equal":{"days":230,"recordings":230,"value":0.9099844720496895,"windows":816},"raw":0.9105392156862745},"counts":{"days":230,"recordings":230,"windows":816}},"all Q|L=1-26":{"C-med - S0":{"days":233,"recordings":233,"value":12.781438083596425,"windows":1268},"H_native":{"days":233,"recordings":233,"value":52.92749507357829,"windows":1268},"J_native":{"days":233,"recordings":233,"value":330.9695357455605,"windows":1268},"N6 - C-med":{"days":233,"recordings":233,"value":-0.3468173084925717,"windows":1268},"N6_rate":{"day_equal":{"days":233,"recordings":233,"value":0.37871143975663035,"windows":1268},"raw":0.39037854889589907},"S - N6":{"days":233,"recordings":233,"value":5.396158299541367,"windows":1268},"S_rate":{"day_equal":{"days":233,"recordings":233,"value":0.7826821373526751,"windows":1268},"raw":0.7634069400630915},"counts":{"days":233,"recordings":233,"windows":1268}},"all Q|L=27-52":{"C-med - S0":{"days":224,"recordings":224,"value":18.1941188437828,"windows":1199},"H_native":{"days":224,"recordings":224,"value":70.8475286157017,"windows":1199},"J_native":{"days":224,"recordings":224,"value":358.11337991576664,"windows":1199},"N6 - C-med":{"days":224,"recordings":224,"value":0.3504328744929314,"windows":1199},"N6_rate":{"day_equal":{"days":224,"recordings":224,"value":0.3280161306947021,"windows":1199},"raw":0.3327773144286906},"S - N6":{"days":224,"recordings":224,"value":8.826838463453022,"windows":1199},"S_rate":{"day_equal":{"days":224,"recordings":224,"value":0.8059568903318903,"windows":1199},"raw":0.798999165971643},"counts":{"days":224,"recordings":224,"windows":1199}},"all Q|L>=53":{"C-med - S0":{"days":178,"recordings":178,"value":13.629463128039975,"windows":1614},"H_native":{"days":178,"recordings":178,"value":83.25450004804348,"windows":1614},"J_native":{"days":178,"recordings":178,"value":281.93908351341065,"windows":1614},"N6 - C-med":{"days":178,"recordings":178,"value":1.9941391202190213,"windows":1614},"N6_rate":{"day_equal":{"days":178,"recordings":178,"value":0.2834216533448193,"windows":1614},"raw":0.281908302354399},"S - N6":{"days":178,"recordings":178,"value":7.226947724221103,"windows":1614},"S_rate":{"day_equal":{"days":178,"recordings":178,"value":0.74263438331515,"windows":1614},"raw":0.7298636926889716},"counts":{"days":178,"recordings":178,"windows":1614}}},"status":"defined","suppressed":{"cells":0,"days":0,"windows":0},"unavailable":0}

P_diff 20261007
{"L0_excluded":736,"blind_members":4081,"cells":{"Q1|L=1-26":{"C-med - S0":{"days":150,"recordings":150,"value":7.893215847311464,"windows":266},"H_native":{"days":150,"recordings":150,"value":45.53938660596602,"windows":266},"J_native":{"days":150,"recordings":150,"value":267.0824814392373,"windows":266},"N6 - C-med":{"days":150,"recordings":150,"value":3.7268769293094035,"windows":266},"N6_rate":{"day_equal":{"days":150,"recordings":150,"value":0.800888888888889,"windows":266},"raw":0.8308270676691729},"S - N6":{"days":150,"recordings":150,"value":7.2637365784687065,"windows":266},"S_rate":{"day_equal":{"days":150,"recordings":150,"value":0.3496666666666667,"windows":266},"raw":0.34962406015037595},"counts":{"days":150,"recordings":150,"windows":266}},"Q1|L=27-52":{"C-med - S0":{"days":146,"recordings":146,"value":19.02773399168713,"windows":242},"H_native":{"days":146,"recordings":146,"value":41.480308927189654,"windows":242},"J_native":{"days":146,"recordings":146,"value":215.3276304545755,"windows":242},"N6 - C-med":{"days":146,"recordings":146,"value":13.286673955930189,"windows":242},"N6_rate":{"day_equal":{"days":146,"recordings":146,"value":0.7187214611872146,"windows":242},"raw":0.7148760330578512},"S - N6":{"days":146,"recordings":146,"value":-1.4270471858554599,"windows":242},"S_rate":{"day_equal":{"days":146,"recordings":146,"value":0.39668949771689493,"windows":242},"raw":0.4090909090909091},"counts":{"days":146,"recordings":146,"windows":242}},"Q1|L>=53":{"C-med - S0":{"days":139,"recordings":139,"value":-0.8506093890780823,"windows":309},"H_native":{"days":139,"recordings":139,"value":44.039478179213276,"windows":309},"J_native":{"days":139,"recordings":139,"value":127.41951973405921,"windows":309},"N6 - C-med":{"days":139,"recordings":139,"value":-2.6033846738200506,"windows":309},"N6_rate":{"day_equal":{"days":139,"recordings":139,"value":0.6931654676258993,"windows":309},"raw":0.6925566343042071},"S - N6":{"days":139,"recordings":139,"value":3.2949111666341127,"windows":309},"S_rate":{"day_equal":{"days":139,"recordings":139,"value":0.25503597122302163,"windows":309},"raw":0.26537216828478966},"counts":{"days":139,"recordings":139,"windows":309}},"Q2|L=1-26":{"C-med - S0":{"days":127,"recordings":127,"value":20.357786570335033,"windows":196},"H_native":{"days":127,"recordings":127,"value":34.074864942809135,"windows":196},"J_native":{"days":127,"recordings":127,"value":278.69496462832984,"windows":196},"N6 - C-med":{"days":127,"recordings":127,"value":9.580035512352916,"windows":196},"N6_rate":{"day_equal":{"days":127,"recordings":127,"value":0.7191601049868767,"windows":196},"raw":0.7091836734693877},"S - N6":{"days":127,"recordings":127,"value":-0.7749802039878055,"windows":196},"S_rate":{"day_equal":{"days":127,"recordings":127,"value":0.35564304461942253,"windows":196},"raw":0.3826530612244898},"counts":{"days":127,"recordings":127,"windows":196}},"Q2|L=27-52":{"C-med - S0":{"days":138,"recordings":138,"value":20.930229701419584,"windows":235},"H_native":{"days":138,"recordings":138,"value":53.04222400696623,"windows":235},"J_native":{"days":138,"recordings":138,"value":260.42187962287267,"windows":235},"N6 - C-med":{"days":138,"recordings":138,"value":4.424980502326637,"windows":235},"N6_rate":{"day_equal":{"days":138,"recordings":138,"value":0.697463768115942,"windows":235},"raw":0.6893617021276596},"S - N6":{"days":138,"recordings":138,"value":-0.7291560349474484,"windows":235},"S_rate":{"day_equal":{"days":138,"recordings":138,"value":0.3617149758454106,"windows":235},"raw":0.3446808510638298},"counts":{"days":138,"recordings":138,"windows":235}},"Q2|L>=53":{"C-med - S0":{"days":147,"recordings":147,"value":10.779851236688206,"windows":385},"H_native":{"days":147,"recordings":147,"value":51.996746185047684,"windows":385},"J_native":{"days":147,"recordings":147,"value":163.078315711822,"windows":385},"N6 - C-med":{"days":147,"recordings":147,"value":-0.8485950159651539,"windows":385},"N6_rate":{"day_equal":{"days":147,"recordings":147,"value":0.6942176870748299,"windows":385},"raw":0.6675324675324675},"S - N6":{"days":147,"recordings":147,"value":5.155659689508143,"windows":385},"S_rate":{"day_equal":{"days":147,"recordings":147,"value":0.3185617103984451,"windows":385},"raw":0.35844155844155845},"counts":{"days":147,"recordings":147,"windows":385}},"Q3|L=1-26":{"C-med - S0":{"days":132,"recordings":132,"value":10.403818554409662,"windows":232},"H_native":{"days":132,"recordings":132,"value":47.54480984858311,"windows":232},"J_native":{"days":132,"recordings":132,"value":344.76521674418797,"windows":232},"N6 - C-med":{"days":132,"recordings":132,"value":6.975391763963003,"windows":232},"N6_rate":{"day_equal":{"days":132,"recordings":132,"value":0.7563131313131313,"windows":232},"raw":0.7629310344827587},"S - N6":{"days":132,"recordings":132,"value":8.057005316826224,"windows":232},"S_rate":{"day_equal":{"days":132,"recordings":132,"value":0.48749999999999993,"windows":232},"raw":0.4870689655172414},"counts":{"days":132,"recordings":132,"windows":232}},"Q3|L=27-52":{"C-med - S0":{"days":144,"recordings":144,"value":17.42519527562898,"windows":243},"H_native":{"days":144,"recordings":144,"value":84.98657074292913,"windows":243},"J_native":{"days":144,"recordings":144,"value":350.0118865626726,"windows":243},"N6 - C-med":{"days":144,"recordings":144,"value":0.1571848877503525,"windows":243},"N6_rate":{"day_equal":{"days":144,"recordings":144,"value":0.678587962962963,"windows":243},"raw":0.6872427983539094},"S - N6":{"days":144,"recordings":144,"value":-2.2702339957140363,"windows":243},"S_rate":{"day_equal":{"days":144,"recordings":144,"value":0.5364583333333334,"windows":243},"raw":0.5637860082304527},"counts":{"days":144,"recordings":144,"windows":243}},"Q3|L>=53":{"C-med - S0":{"days":141,"recordings":141,"value":19.00621032168876,"windows":341},"H_native":{"days":141,"recordings":141,"value":113.6659816802936,"windows":341},"J_native":{"days":141,"recordings":141,"value":336.7185915189755,"windows":341},"N6 - C-med":{"days":141,"recordings":141,"value":4.912498185626256,"windows":341},"N6_rate":{"day_equal":{"days":141,"recordings":141,"value":0.6699088145896657,"windows":341},"raw":0.6774193548387096},"S - N6":{"days":141,"recordings":141,"value":13.062616387189324,"windows":341},"S_rate":{"day_equal":{"days":141,"recordings":141,"value":0.6012664640324215,"windows":341},"raw":0.5865102639296188},"counts":{"days":141,"recordings":141,"windows":341}},"Q4|L=1-26":{"C-med - S0":{"days":150,"recordings":150,"value":-2.0028279023950275,"windows":274},"H_native":{"days":150,"recordings":150,"value":46.687696641679565,"windows":274},"J_native":{"days":150,"recordings":150,"value":323.3042095967448,"windows":274},"N6 - C-med":{"days":150,"recordings":150,"value":-3.0349150175157806,"windows":274},"N6_rate":{"day_equal":{"days":150,"recordings":150,"value":0.7614444444444445,"windows":274},"raw":0.7518248175182481},"S - N6":{"days":150,"recordings":150,"value":5.985917631965109,"windows":274},"S_rate":{"day_equal":{"days":150,"recordings":150,"value":0.5065555555555555,"windows":274},"raw":0.49635036496350365},"counts":{"days":150,"recordings":150,"windows":274}},"Q4|L=27-52":{"C-med - S0":{"days":146,"recordings":146,"value":8.618431928261412,"windows":239},"H_native":{"days":146,"recordings":146,"value":110.00746797061935,"windows":239},"J_native":{"days":146,"recordings":146,"value":424.6487012528271,"windows":239},"N6 - C-med":{"days":146,"recordings":146,"value":-3.2614277628927106,"windows":239},"N6_rate":{"day_equal":{"days":146,"recordings":146,"value":0.7210045662100456,"windows":239},"raw":0.7154811715481172},"S - N6":{"days":146,"recordings":146,"value":11.981294390283217,"windows":239},"S_rate":{"day_equal":{"days":146,"recordings":146,"value":0.6252283105022831,"windows":239},"raw":0.6317991631799164},"counts":{"days":146,"recordings":146,"windows":239}},"Q4|L>=53":{"C-med - S0":{"days":143,"recordings":143,"value":22.7282654513627,"windows":303},"H_native":{"days":143,"recordings":143,"value":125.06251735242388,"windows":303},"J_native":{"days":143,"recordings":143,"value":355.6145260606401,"windows":303},"N6 - C-med":{"days":143,"recordings":143,"value":0.6370000573688965,"windows":303},"N6_rate":{"day_equal":{"days":143,"recordings":143,"value":0.7517482517482518,"windows":303},"raw":0.7293729372937293},"S - N6":{"days":143,"recordings":143,"value":10.192235427307958,"windows":303},"S_rate":{"day_equal":{"days":143,"recordings":143,"value":0.6811188811188812,"windows":303},"raw":0.66996699669967},"counts":{"days":143,"recordings":143,"windows":303}},"Q5|L=1-26":{"C-med - S0":{"days":164,"recordings":164,"value":9.06730453854735,"windows":300},"H_native":{"days":164,"recordings":164,"value":62.62697742906929,"windows":300},"J_native":{"days":164,"recordings":164,"value":426.10474910357925,"windows":300},"N6 - C-med":{"days":164,"recordings":164,"value":7.267775426311161,"windows":300},"N6_rate":{"day_equal":{"days":164,"recordings":164,"value":0.7976626016260162,"windows":300},"raw":0.78},"S - N6":{"days":164,"recordings":164,"value":3.2055856621006877,"windows":300},"S_rate":{"day_equal":{"days":164,"recordings":164,"value":0.5372967479674796,"windows":300},"raw":0.5333333333333333},"counts":{"days":164,"recordings":164,"windows":300}},"Q5|L=27-52":{"C-med - S0":{"days":151,"recordings":151,"value":26.229307885567295,"windows":240},"H_native":{"days":151,"recordings":151,"value":94.40123246724825,"windows":240},"J_native":{"days":151,"recordings":151,"value":433.91084443970715,"windows":240},"N6 - C-med":{"days":151,"recordings":151,"value":13.177833239330116,"windows":240},"N6_rate":{"day_equal":{"days":151,"recordings":151,"value":0.7609271523178809,"windows":240},"raw":0.7791666666666667},"S - N6":{"days":151,"recordings":151,"value":7.571952808496494,"windows":240},"S_rate":{"day_equal":{"days":151,"recordings":151,"value":0.6764900662251656,"windows":240},"raw":0.7083333333333334},"counts":{"days":151,"recordings":151,"windows":240}},"Q5|L>=53":{"C-med - S0":{"days":138,"recordings":138,"value":46.579031118418875,"windows":276},"H_native":{"days":138,"recordings":138,"value":141.35478649801388,"windows":276},"J_native":{"days":138,"recordings":138,"value":463.3874110773332,"windows":276},"N6 - C-med":{"days":138,"recordings":138,"value":-2.6407950782282015,"windows":276},"N6_rate":{"day_equal":{"days":138,"recordings":138,"value":0.7321256038647342,"windows":276},"raw":0.7644927536231884},"S - N6":{"days":138,"recordings":138,"value":9.461279067831304,"windows":276},"S_rate":{"day_equal":{"days":138,"recordings":138,"value":0.7830917874396135,"windows":276},"raw":0.7898550724637681},"counts":{"days":138,"recordings":138,"windows":276}}},"cuts":[-42.49108135700226,180.60123920440674,402.8872489929199,676.3753890991211],"label":"P_diff quintile x L","margins":{"Q1|all L":{"C-med - S0":{"days":229,"recordings":229,"value":7.769671545298244,"windows":817},"H_native":{"days":229,"recordings":229,"value":46.642661435037375,"windows":817},"J_native":{"days":229,"recordings":229,"value":220.87726614330077,"windows":817},"N6 - C-med":{"days":229,"recordings":229,"value":4.672910939357368,"windows":817},"N6_rate":{"day_equal":{"days":229,"recordings":229,"value":0.7559367851944271,"windows":817},"raw":0.7441860465116279},"S - N6":{"days":229,"recordings":229,"value":6.922860249270283,"windows":817},"S_rate":{"day_equal":{"days":229,"recordings":229,"value":0.3494610799195952,"windows":817},"raw":0.3353733170134639},"counts":{"days":229,"recordings":229,"windows":817}},"Q2|all L":{"C-med - S0":{"days":213,"recordings":213,"value":15.540723955677548,"windows":816},"H_native":{"days":213,"recordings":213,"value":52.505143826602776,"windows":816},"J_native":{"days":213,"recordings":213,"value":253.59976953067337,"windows":816},"N6 - C-med":{"days":213,"recordings":213,"value":3.422871333757482,"windows":816},"N6_rate":{"day_equal":{"days":213,"recordings":213,"value":0.703461509799538,"windows":816},"raw":0.6838235294117647},"S - N6":{"days":213,"recordings":213,"value":2.7225952787632384,"windows":816},"S_rate":{"day_equal":{"days":213,"recordings":213,"value":0.3759631865265668,"windows":816},"raw":0.3602941176470588},"counts":{"days":213,"recordings":213,"windows":816}},"Q3|all L":{"C-med - S0":{"days":224,"recordings":224,"value":21.966145123365898,"windows":816},"H_native":{"days":224,"recordings":224,"value":82.25241228573204,"windows":816},"J_native":{"days":224,"recordings":224,"value":346.4925217279111,"windows":816},"N6 - C-med":{"days":224,"recordings":224,"value":10.661596953789212,"windows":816},"N6_rate":{"day_equal":{"days":224,"recordings":224,"value":0.7139220650381365,"windows":816},"raw":0.7046568627450981},"S - N6":{"days":224,"recordings":224,"value":3.8956184881140823,"windows":816},"S_rate":{"day_equal":{"days":224,"recordings":224,"value":0.5521147379406308,"windows":816},"raw":0.5514705882352942},"counts":{"days":224,"recordings":224,"windows":816}},"Q4|all L":{"C-med - S0":{"days":236,"recordings":236,"value":8.462972436211507,"windows":816},"H_native":{"days":236,"recordings":236,"value":87.06103426315913,"windows":816},"J_native":{"days":236,"recordings":236,"value":349.3347040732762,"windows":816},"N6 - C-med":{"days":236,"recordings":236,"value":-1.8856752709300455,"windows":816},"N6_rate":{"day_equal":{"days":236,"recordings":236,"value":0.7389628732849072,"windows":816},"raw":0.7328431372549019},"S - N6":{"days":236,"recordings":236,"value":5.712783038093944,"windows":816},"S_rate":{"day_equal":{"days":236,"recordings":236,"value":0.58716202582728,"windows":816},"raw":0.6004901960784313},"counts":{"days":236,"recordings":236,"windows":816}},"Q5|all L":{"C-med - S0":{"days":236,"recordings":236,"value":25.27417277456705,"windows":816},"H_native":{"days":236,"recordings":236,"value":93.6561246226681,"windows":816},"J_native":{"days":236,"recordings":236,"value":448.0620887669758,"windows":816},"N6 - C-med":{"days":236,"recordings":236,"value":4.761387839866618,"windows":816},"N6_rate":{"day_equal":{"days":236,"recordings":236,"value":0.7723348802797956,"windows":816},"raw":0.7745098039215687},"S - N6":{"days":236,"recordings":236,"value":8.503213788275419,"windows":816},"S_rate":{"day_equal":{"days":236,"recordings":236,"value":0.650751614205004,"windows":816},"raw":0.6715686274509803},"counts":{"days":236,"recordings":236,"windows":816}},"all Q|L=1-26":{"C-med - S0":{"days":233,"recordings":233,"value":10.078753579464198,"windows":1268},"H_native":{"days":233,"recordings":233,"value":47.801130134528115,"windows":1268},"J_native":{"days":233,"recordings":233,"value":330.1795457096834,"windows":1268},"N6 - C-med":{"days":233,"recordings":233,"value":2.755374801344823,"windows":1268},"N6_rate":{"day_equal":{"days":233,"recordings":233,"value":0.7669622874810959,"windows":1268},"raw":0.7705047318611987},"S - N6":{"days":233,"recordings":233,"value":6.112017790448871,"windows":1268},"S_rate":{"day_equal":{"days":233,"recordings":233,"value":0.4450694008507692,"windows":1268},"raw":0.4550473186119874},"counts":{"days":233,"recordings":233,"windows":1268}},"all Q|L=27-52":{"C-med - S0":{"days":224,"recordings":224,"value":18.401628149915286,"windows":1199},"H_native":{"days":224,"recordings":224,"value":75.41577315474035,"windows":1199},"J_native":{"days":224,"recordings":224,"value":359.63765566407847,"windows":1199},"N6 - C-med":{"days":224,"recordings":224,"value":6.279594695100739,"windows":1199},"N6_rate":{"day_equal":{"days":224,"recordings":224,"value":0.7145986330138115,"windows":1199},"raw":0.7172643869891576},"S - N6":{"days":224,"recordings":224,"value":0.6297474545371002,"windows":1199},"S_rate":{"day_equal":{"days":224,"recordings":224,"value":0.5313583861574933,"windows":1199},"raw":0.5321100917431193},"counts":{"days":224,"recordings":224,"windows":1199}},"all Q|L>=53":{"C-med - S0":{"days":178,"recordings":178,"value":18.342665594600398,"windows":1614},"H_native":{"days":178,"recordings":178,"value":91.77249317169085,"windows":1614},"J_native":{"days":178,"recordings":178,"value":289.937085929229,"windows":1614},"N6 - C-med":{"days":178,"recordings":178,"value":1.0805636664069536,"windows":1614},"N6_rate":{"day_equal":{"days":178,"recordings":178,"value":0.716637507128254,"windows":1614},"raw":0.7026022304832714},"S - N6":{"days":178,"recordings":178,"value":8.199956290237582,"windows":1614},"S_rate":{"day_equal":{"days":178,"recordings":178,"value":0.5410940490624893,"windows":1614},"raw":0.5210656753407683},"counts":{"days":178,"recordings":178,"windows":1614}}},"status":"defined","suppressed":{"cells":0,"days":0,"windows":0},"unavailable":0}

P_diff 20261008
{"L0_excluded":736,"blind_members":4081,"cells":{"Q1|L=1-26":{"C-med - S0":{"days":152,"recordings":152,"value":11.457144902207656,"windows":265},"H_native":{"days":152,"recordings":152,"value":45.97141479591999,"windows":265},"J_native":{"days":152,"recordings":152,"value":261.6005920017009,"windows":265},"N6 - C-med":{"days":152,"recordings":152,"value":7.714870782752824,"windows":265},"N6_rate":{"day_equal":{"days":152,"recordings":152,"value":0.8285087719298246,"windows":265},"raw":0.8264150943396227},"S - N6":{"days":152,"recordings":152,"value":-0.404876280626253,"windows":265},"S_rate":{"day_equal":{"days":152,"recordings":152,"value":0.6348684210526315,"windows":265},"raw":0.6415094339622641},"counts":{"days":152,"recordings":152,"windows":265}},"Q1|L=27-52":{"C-med - S0":{"days":145,"recordings":145,"value":12.378513386437174,"windows":231},"H_native":{"days":145,"recordings":145,"value":60.79833002736321,"windows":231},"J_native":{"days":145,"recordings":145,"value":284.9079041698331,"windows":231},"N6 - C-med":{"days":145,"recordings":145,"value":5.892158310124407,"windows":231},"N6_rate":{"day_equal":{"days":145,"recordings":145,"value":0.7649425287356322,"windows":231},"raw":0.7662337662337663},"S - N6":{"days":145,"recordings":145,"value":1.1714394288771786,"windows":231},"S_rate":{"day_equal":{"days":145,"recordings":145,"value":0.7275862068965517,"windows":231},"raw":0.7056277056277056},"counts":{"days":145,"recordings":145,"windows":231}},"Q1|L>=53":{"C-med - S0":{"days":143,"recordings":143,"value":11.796074113556266,"windows":321},"H_native":{"days":143,"recordings":143,"value":45.0920924162649,"windows":321},"J_native":{"days":143,"recordings":143,"value":190.26930936411054,"windows":321},"N6 - C-med":{"days":143,"recordings":143,"value":-1.6557344782770718,"windows":321},"N6_rate":{"day_equal":{"days":143,"recordings":143,"value":0.7047785547785548,"windows":321},"raw":0.7102803738317757},"S - N6":{"days":143,"recordings":143,"value":-1.427585320228403,"windows":321},"S_rate":{"day_equal":{"days":143,"recordings":143,"value":0.5622710622710623,"windows":321},"raw":0.5794392523364486},"counts":{"days":143,"recordings":143,"windows":321}},"Q2|L=1-26":{"C-med - S0":{"days":120,"recordings":120,"value":0.4145209745624838,"windows":191},"H_native":{"days":120,"recordings":120,"value":46.45546665356802,"windows":191},"J_native":{"days":120,"recordings":120,"value":242.83049651456832,"windows":191},"N6 - C-med":{"days":120,"recordings":120,"value":3.193689957172633,"windows":191},"N6_rate":{"day_equal":{"days":120,"recordings":120,"value":0.7843055555555555,"windows":191},"raw":0.7696335078534031},"S - N6":{"days":120,"recordings":120,"value":0.49956860238144846,"windows":191},"S_rate":{"day_equal":{"days":120,"recordings":120,"value":0.6731944444444444,"windows":191},"raw":0.6701570680628273},"counts":{"days":120,"recordings":120,"windows":191}},"Q2|L=27-52":{"C-med - S0":{"days":139,"recordings":139,"value":8.696917417665219,"windows":258},"H_native":{"days":139,"recordings":139,"value":50.00936460448946,"windows":258},"J_native":{"days":139,"recordings":139,"value":224.9919570154335,"windows":258},"N6 - C-med":{"days":139,"recordings":139,"value":8.33147721573414,"windows":258},"N6_rate":{"day_equal":{"days":139,"recordings":139,"value":0.72242206235012,"windows":258},"raw":0.7364341085271318},"S - N6":{"days":139,"recordings":139,"value":-4.309180331201497,"windows":258},"S_rate":{"day_equal":{"days":139,"recordings":139,"value":0.6366906474820144,"windows":258},"raw":0.6511627906976745},"counts":{"days":139,"recordings":139,"windows":258}},"Q2|L>=53":{"C-med - S0":{"days":146,"recordings":146,"value":3.3579634662223983,"windows":367},"H_native":{"days":146,"recordings":146,"value":62.268374268025106,"windows":367},"J_native":{"days":146,"recordings":146,"value":159.79950769455607,"windows":367},"N6 - C-med":{"days":146,"recordings":146,"value":5.052766084030133,"windows":367},"N6_rate":{"day_equal":{"days":146,"recordings":146,"value":0.7082925636007829,"windows":367},"raw":0.6948228882833788},"S - N6":{"days":146,"recordings":146,"value":-2.2424183602318633,"windows":367},"S_rate":{"day_equal":{"days":146,"recordings":146,"value":0.6150684931506849,"windows":367},"raw":0.6021798365122616},"counts":{"days":146,"recordings":146,"windows":367}},"Q3|L=1-26":{"C-med - S0":{"days":137,"recordings":137,"value":19.37478313575788,"windows":222},"H_native":{"days":137,"recordings":137,"value":57.1728111855648,"windows":222},"J_native":{"days":137,"recordings":137,"value":350.6402571356362,"windows":222},"N6 - C-med":{"days":137,"recordings":137,"value":3.61231192291823,"windows":222},"N6_rate":{"day_equal":{"days":137,"recordings":137,"value":0.7610705596107056,"windows":222},"raw":0.7567567567567568},"S - N6":{"days":137,"recordings":137,"value":7.441207067805057,"windows":222},"S_rate":{"day_equal":{"days":137,"recordings":137,"value":0.690389294403893,"windows":222},"raw":0.7072072072072072},"counts":{"days":137,"recordings":137,"windows":222}},"Q3|L=27-52":{"C-med - S0":{"days":139,"recordings":139,"value":7.315407950500446,"windows":234},"H_native":{"days":139,"recordings":139,"value":83.02140825511651,"windows":234},"J_native":{"days":139,"recordings":139,"value":294.82795520419774,"windows":234},"N6 - C-med":{"days":139,"recordings":139,"value":1.6394378953947322,"windows":234},"N6_rate":{"day_equal":{"days":139,"recordings":139,"value":0.7266187050359713,"windows":234},"raw":0.7350427350427351},"S - N6":{"days":139,"recordings":139,"value":1.0725865766244012,"windows":234},"S_rate":{"day_equal":{"days":139,"recordings":139,"value":0.8201438848920863,"windows":234},"raw":0.8461538461538461},"counts":{"days":139,"recordings":139,"windows":234}},"Q3|L>=53":{"C-med - S0":{"days":146,"recordings":146,"value":4.947994469911332,"windows":360},"H_native":{"days":146,"recordings":146,"value":120.27016584968997,"windows":360},"J_native":{"days":146,"recordings":146,"value":300.59448790699275,"windows":360},"N6 - C-med":{"days":146,"recordings":146,"value":1.4238598280246362,"windows":360},"N6_rate":{"day_equal":{"days":146,"recordings":146,"value":0.7115296803652967,"windows":360},"raw":0.7027777777777777},"S - N6":{"days":146,"recordings":146,"value":3.852123993826064,"windows":360},"S_rate":{"day_equal":{"days":146,"recordings":146,"value":0.7643264840182649,"windows":360},"raw":0.7555555555555555},"counts":{"days":146,"recordings":146,"windows":360}},"Q4|L=1-26":{"C-med - S0":{"days":147,"recordings":147,"value":14.170131967986569,"windows":275},"H_native":{"days":147,"recordings":147,"value":50.28540045978782,"windows":275},"J_native":{"days":147,"recordings":147,"value":375.07984733189414,"windows":275},"N6 - C-med":{"days":147,"recordings":147,"value":6.83743312191207,"windows":275},"N6_rate":{"day_equal":{"days":147,"recordings":147,"value":0.7973922902494331,"windows":275},"raw":0.7709090909090909},"S - N6":{"days":147,"recordings":147,"value":0.615606706044057,"windows":275},"S_rate":{"day_equal":{"days":147,"recordings":147,"value":0.8840136054421768,"windows":275},"raw":0.8581818181818182},"counts":{"days":147,"recordings":147,"windows":275}},"Q4|L=27-52":{"C-med - S0":{"days":152,"recordings":152,"value":11.818126860725792,"windows":256},"H_native":{"days":152,"recordings":152,"value":120.74366314205137,"windows":256},"J_native":{"days":152,"recordings":152,"value":400.09991135886844,"windows":256},"N6 - C-med":{"days":152,"recordings":152,"value":10.17553033944817,"windows":256},"N6_rate":{"day_equal":{"days":152,"recordings":152,"value":0.6993421052631579,"windows":256},"raw":0.71484375},"S - N6":{"days":152,"recordings":152,"value":8.974812630704212,"windows":256},"S_rate":{"day_equal":{"days":152,"recordings":152,"value":0.8854166666666667,"windows":256},"raw":0.88671875},"counts":{"days":152,"recordings":152,"windows":256}},"Q4|L>=53":{"C-med - S0":{"days":138,"recordings":138,"value":3.188810886533915,"windows":285},"H_native":{"days":138,"recordings":138,"value":128.1044244027361,"windows":285},"J_native":{"days":138,"recordings":138,"value":332.0441001852174,"windows":285},"N6 - C-med":{"days":138,"recordings":138,"value":-0.8231343494255012,"windows":285},"N6_rate":{"day_equal":{"days":138,"recordings":138,"value":0.7080917874396135,"windows":285},"raw":0.7368421052631579},"S - N6":{"days":138,"recordings":138,"value":1.8671513724751414,"windows":285},"S_rate":{"day_equal":{"days":138,"recordings":138,"value":0.8518115942028985,"windows":285},"raw":0.8842105263157894},"counts":{"days":138,"recordings":138,"windows":285}},"Q5|L=1-26":{"C-med - S0":{"days":168,"recordings":168,"value":-1.2504133591256035,"windows":315},"H_native":{"days":168,"recordings":168,"value":75.97142793573933,"windows":315},"J_native":{"days":168,"recordings":168,"value":387.6862120746743,"windows":315},"N6 - C-med":{"days":168,"recordings":168,"value":2.2925642743488557,"windows":315},"N6_rate":{"day_equal":{"days":168,"recordings":168,"value":0.7373015873015872,"windows":315},"raw":0.7492063492063492},"S - N6":{"days":168,"recordings":168,"value":15.818591984235566,"windows":315},"S_rate":{"day_equal":{"days":168,"recordings":168,"value":0.8301587301587302,"windows":315},"raw":0.8095238095238095},"counts":{"days":168,"recordings":168,"windows":315}},"Q5|L=27-52":{"C-med - S0":{"days":143,"recordings":143,"value":18.513074440965067,"windows":220},"H_native":{"days":143,"recordings":143,"value":117.84234154148375,"windows":220},"J_native":{"days":143,"recordings":143,"value":444.3297393966148,"windows":220},"N6 - C-med":{"days":143,"recordings":143,"value":12.682071002318365,"windows":220},"N6_rate":{"day_equal":{"days":143,"recordings":143,"value":0.7907925407925408,"windows":220},"raw":0.7954545454545454},"S - N6":{"days":143,"recordings":143,"value":2.4740245978317166,"windows":220},"S_rate":{"day_equal":{"days":143,"recordings":143,"value":0.921911421911422,"windows":220},"raw":0.9181818181818182},"counts":{"days":143,"recordings":143,"windows":220}},"Q5|L>=53":{"C-med - S0":{"days":132,"recordings":132,"value":16.509387012007174,"windows":281},"H_native":{"days":132,"recordings":132,"value":139.4571285271032,"windows":281},"J_native":{"days":132,"recordings":132,"value":415.3050566714371,"windows":281},"N6 - C-med":{"days":132,"recordings":132,"value":4.621174630829684,"windows":281},"N6_rate":{"day_equal":{"days":132,"recordings":132,"value":0.6775252525252525,"windows":281},"raw":0.6761565836298933},"S - N6":{"days":132,"recordings":132,"value":4.6418353604188285,"windows":281},"S_rate":{"day_equal":{"days":132,"recordings":132,"value":0.9400252525252525,"windows":281},"raw":0.9430604982206405},"counts":{"days":132,"recordings":132,"windows":281}}},"cuts":[-45.16130089759827,163.17421197891235,381.15737438201904,649.2149829864502],"label":"P_diff quintile x L","margins":{"Q1|all L":{"C-med - S0":{"days":230,"recordings":230,"value":13.41301101895372,"windows":817},"H_native":{"days":230,"recordings":230,"value":54.67004676249874,"windows":817},"J_native":{"days":230,"recordings":230,"value":259.7513573117437,"windows":817},"N6 - C-med":{"days":230,"recordings":230,"value":2.53466760631344,"windows":817},"N6_rate":{"day_equal":{"days":230,"recordings":230,"value":0.7716563146997929,"windows":817},"raw":0.7637698898408812},"S - N6":{"days":230,"recordings":230,"value":0.5555360385941871,"windows":817},"S_rate":{"day_equal":{"days":230,"recordings":230,"value":0.638731884057971,"windows":817},"raw":0.6352509179926561},"counts":{"days":230,"recordings":230,"windows":817}},"Q2|all L":{"C-med - S0":{"days":218,"recordings":218,"value":4.10552519522337,"windows":816},"H_native":{"days":218,"recordings":218,"value":53.340120290090226,"windows":816},"J_native":{"days":218,"recordings":218,"value":209.64707771215927,"windows":816},"N6 - C-med":{"days":218,"recordings":218,"value":6.664196253717482,"windows":816},"N6_rate":{"day_equal":{"days":218,"recordings":218,"value":0.7361193852019541,"windows":816},"raw":0.7254901960784313},"S - N6":{"days":218,"recordings":218,"value":-3.978840394778686,"windows":816},"S_rate":{"day_equal":{"days":218,"recordings":218,"value":0.6532427816831486,"windows":816},"raw":0.633578431372549},"counts":{"days":218,"recordings":218,"windows":816}},"Q3|all L":{"C-med - S0":{"days":224,"recordings":224,"value":11.949931041639427,"windows":816},"H_native":{"days":224,"recordings":224,"value":84.74408651609576,"windows":816},"J_native":{"days":224,"recordings":224,"value":313.498912192333,"windows":816},"N6 - C-med":{"days":224,"recordings":224,"value":3.1119448383784594,"windows":816},"N6_rate":{"day_equal":{"days":224,"recordings":224,"value":0.7172884778911565,"windows":816},"raw":0.7267156862745098},"S - N6":{"days":224,"recordings":224,"value":3.6894453571384718,"windows":816},"S_rate":{"day_equal":{"days":224,"recordings":224,"value":0.7626523526077097,"windows":816},"raw":0.7683823529411765},"counts":{"days":224,"recordings":224,"windows":816}},"Q4|all L":{"C-med - S0":{"days":230,"recordings":230,"value":9.513667927961174,"windows":816},"H_native":{"days":230,"recordings":230,"value":95.23044553058087,"windows":816},"J_native":{"days":230,"recordings":230,"value":367.6856437125844,"windows":816},"N6 - C-med":{"days":230,"recordings":230,"value":5.775616325573707,"windows":816},"N6_rate":{"day_equal":{"days":230,"recordings":230,"value":0.7440476190476191,"windows":816},"raw":0.741421568627451},"S - N6":{"days":230,"recordings":230,"value":3.218027627482869,"windows":816},"S_rate":{"day_equal":{"days":230,"recordings":230,"value":0.8718737060041408,"windows":816},"raw":0.8762254901960784},"counts":{"days":230,"recordings":230,"windows":816}},"Q5|all L":{"C-med - S0":{"days":235,"recordings":235,"value":6.350923079991833,"windows":816},"H_native":{"days":235,"recordings":235,"value":103.45019071027734,"windows":816},"J_native":{"days":235,"recordings":235,"value":403.4863995498262,"windows":816},"N6 - C-med":{"days":235,"recordings":235,"value":4.260939920156306,"windows":816},"N6_rate":{"day_equal":{"days":235,"recordings":235,"value":0.7227963525835867,"windows":816},"raw":0.7365196078431373},"S - N6":{"days":235,"recordings":235,"value":5.345314861997374,"windows":816},"S_rate":{"day_equal":{"days":235,"recordings":235,"value":0.8800253292806485,"windows":816},"raw":0.8848039215686274},"counts":{"days":235,"recordings":235,"windows":816}},"all Q|L=1-26":{"C-med - S0":{"days":233,"recordings":233,"value":7.977235718487051,"windows":1268},"H_native":{"days":233,"recordings":233,"value":58.36349909401931,"windows":1268},"J_native":{"days":233,"recordings":233,"value":325.7034226671501,"windows":1268},"N6 - C-med":{"days":233,"recordings":233,"value":2.923343067028293,"windows":1268},"N6_rate":{"day_equal":{"days":233,"recordings":233,"value":0.7845737252452729,"windows":1268},"raw":0.7744479495268138},"S - N6":{"days":233,"recordings":233,"value":6.158647923075576,"windows":1268},"S_rate":{"day_equal":{"days":233,"recordings":233,"value":0.7422233787419347,"windows":1268},"raw":0.7460567823343849},"counts":{"days":233,"recordings":233,"windows":1268}},"all Q|L=27-52":{"C-med - S0":{"days":224,"recordings":224,"value":13.800359973747819,"windows":1199},"H_native":{"days":224,"recordings":224,"value":90.20389415885234,"windows":1199},"J_native":{"days":224,"recordings":224,"value":351.72104249630104,"windows":1199},"N6 - C-med":{"days":224,"recordings":224,"value":6.884527111376207,"windows":1199},"N6_rate":{"day_equal":{"days":224,"recordings":224,"value":0.7353076363121006,"windows":1199},"raw":0.7481234361968306},"S - N6":{"days":224,"recordings":224,"value":2.2967340376934753,"windows":1199},"S_rate":{"day_equal":{"days":224,"recordings":224,"value":0.8070520253555967,"windows":1199},"raw":0.798999165971643},"counts":{"days":224,"recordings":224,"windows":1199}},"all Q|L>=53":{"C-med - S0":{"days":178,"recordings":178,"value":8.92268568482905,"windows":1614},"H_native":{"days":178,"recordings":178,"value":96.01108483065973,"windows":1614},"J_native":{"days":178,"recordings":178,"value":279.64881859114763,"windows":1614},"N6 - C-med":{"days":178,"recordings":178,"value":2.2758376306755963,"windows":1614},"N6_rate":{"day_equal":{"days":178,"recordings":178,"value":0.7108378604578207,"windows":1614},"raw":0.7038413878562577},"S - N6":{"days":178,"recordings":178,"value":1.6007561787354596,"windows":1614},"S_rate":{"day_equal":{"days":178,"recordings":178,"value":0.7565984934871254,"windows":1614},"raw":0.7410161090458488},"counts":{"days":178,"recordings":178,"windows":1614}}},"status":"defined","suppressed":{"cells":0,"days":0,"windows":0},"unavailable":0}

P_diff average_same_name_cells
{"Q1|L=1-26":{"C-med - S0":5.649100306373543,"H_native":44.61432536508033,"J_native":261.3444390693046,"N6 - C-med":6.013012252491573,"S - N6":2.925413660599526},"Q1|L=27-52":{"C-med - S0":12.984165115801646,"H_native":53.201427067257576,"J_native":262.5238616376161,"N6 - C-med":7.7138248304182655,"S - N6":2.9067110240346303},"Q1|L>=53":{"C-med - S0":8.058126363607675,"H_native":47.28473493198612,"J_native":166.8921991717501,"N6 - C-med":1.61581006866743,"S - N6":0.5206816828442561},"Q2|L=1-26":{"C-med - S0":9.204216695518658,"H_native":43.12404349267958,"J_native":273.78166170898055,"N6 - C-med":3.937299728222803,"S - N6":2.117279276364861},"Q2|L=27-52":{"C-med - S0":14.967888415595455,"H_native":49.57097454051269,"J_native":235.05561588242062,"N6 - C-med":2.7731076848088887,"S - N6":0.8638855886153877},"Q2|L>=53":{"C-med - S0":5.452670633440724,"H_native":56.97197849241823,"J_native":164.84923691717034,"N6 - C-med":1.9375970730271888,"S - N6":2.731623440876094},"Q3|L=1-26":{"C-med - S0":18.86662727284143,"H_native":50.839055574502794,"J_native":330.83243769528366,"N6 - C-med":3.959983547146885,"S - N6":6.209212024816491},"Q3|L=27-52":{"C-med - S0":14.230328648152323,"H_native":77.6754423975628,"J_native":321.774338315476,"N6 - C-med":0.18705151057047606,"S - N6":0.4137806194779316},"Q3|L>=53":{"C-med - S0":13.913613580137552,"H_native":111.46239972969516,"J_native":307.03991595939016,"N6 - C-med":2.2773721083668126,"S - N6":9.029241838647279},"Q4|L=1-26":{"C-med - S0":11.620475133621518,"H_native":46.765036512154644,"J_native":346.52640935155074,"N6 - C-med":-2.8878030669111006,"S - N6":6.269009176626358},"Q4|L=27-52":{"C-med - S0":13.028157311809393,"H_native":110.19932617406806,"J_native":400.1973828432471,"N6 - C-med":2.924918217809658,"S - N6":6.7899815072420715},"Q4|L>=53":{"C-med - S0":9.618876095340376,"H_native":121.49981378255977,"J_native":362.8999045454478,"N6 - C-med":1.0589855631296692,"S - N6":6.9271040468900145},"Q5|L=1-26":{"C-med - S0":9.29639077567633,"H_native":67.63205175706479,"J_native":410.2803280569824,"N6 - C-med":4.34812892129573,"S - N6":7.468825746838491},"Q5|L=27-52":{"C-med - S0":23.817413861481242,"H_native":103.02401119341484,"J_native":459.9215680409725,"N6 - C-med":10.409653585583754,"S - N6":5.015413991891763},"Q5|L>=53":{"C-med - S0":26.531560463954406,"H_native":130.28254839333357,"J_native":419.87408771407354,"N6 - C-med":-0.3032017604194368,"S - N6":6.830126680553118}}

actual_J 20261006
{"L0_excluded":736,"cells":{"Q1|L=1-26":{"C-med - S0":{"days":138,"recordings":138,"value":-0.17535513258896931,"windows":235},"H_native":{"days":138,"recordings":138,"value":0.8055453104173956,"windows":235},"J_native":{"days":138,"recordings":138,"value":2.0795979382234706,"windows":235},"N6 - C-med":{"days":138,"recordings":138,"value":-0.8576504053855416,"windows":235},"N6_rate":{"day_equal":{"days":138,"recordings":138,"value":0.5080917874396135,"windows":235},"raw":0.548936170212766},"S - N6":{"days":138,"recordings":138,"value":0.6567580131772793,"windows":235},"S_rate":{"day_equal":{"days":138,"recordings":138,"value":0.1384057971014493,"windows":235},"raw":0.11914893617021277},"counts":{"days":138,"recordings":138,"windows":235}},"Q1|L=27-52":{"C-med - S0":{"days":125,"recordings":125,"value":-0.4637908158547451,"windows":193},"H_native":{"days":125,"recordings":125,"value":1.0603302377565078,"windows":193},"J_native":{"days":125,"recordings":125,"value":2.282077412031914,"windows":193},"N6 - C-med":{"days":125,"recordings":125,"value":-0.7225722239914021,"windows":193},"N6_rate":{"day_equal":{"days":125,"recordings":125,"value":0.4128,"windows":193},"raw":0.40932642487046633},"S - N6":{"days":125,"recordings":125,"value":0.24504071961668278,"windows":193},"S_rate":{"day_equal":{"days":125,"recordings":125,"value":0.21053333333333332,"windows":193},"raw":0.20725388601036268},"counts":{"days":125,"recordings":125,"windows":193}},"Q1|L>=53":{"C-med - S0":{"days":144,"recordings":144,"value":0.22582602911470184,"windows":389},"H_native":{"days":144,"recordings":144,"value":0.971479960451985,"windows":389},"J_native":{"days":144,"recordings":144,"value":2.1259242164408816,"windows":389},"N6 - C-med":{"days":144,"recordings":144,"value":-0.48434772260262904,"windows":389},"N6_rate":{"day_equal":{"days":144,"recordings":144,"value":0.2633763227513228,"windows":389},"raw":0.2622107969151671},"S - N6":{"days":144,"recordings":144,"value":-0.19461257518978314,"windows":389},"S_rate":{"day_equal":{"days":144,"recordings":144,"value":0.16059854497354498,"windows":389},"raw":0.15938303341902313},"counts":{"days":144,"recordings":144,"windows":389}},"Q2|L=1-26":{"C-med - S0":{"days":147,"recordings":147,"value":-35.43497822437234,"windows":240},"H_native":{"days":147,"recordings":147,"value":10.167411683206403,"windows":240},"J_native":{"days":147,"recordings":147,"value":43.79290311676799,"windows":240},"N6 - C-med":{"days":147,"recordings":147,"value":-22.915510829911593,"windows":240},"N6_rate":{"day_equal":{"days":147,"recordings":147,"value":0.3329931972789116,"windows":240},"raw":0.3333333333333333},"S - N6":{"days":147,"recordings":147,"value":13.186144734303543,"windows":240},"S_rate":{"day_equal":{"days":147,"recordings":147,"value":0.7570294784580499,"windows":240},"raw":0.75},"counts":{"days":147,"recordings":147,"windows":240}},"Q2|L=27-52":{"C-med - S0":{"days":142,"recordings":142,"value":-33.060441783205185,"windows":256},"H_native":{"days":142,"recordings":142,"value":10.534265229698017,"windows":256},"J_native":{"days":142,"recordings":142,"value":38.15861513877715,"windows":256},"N6 - C-med":{"days":142,"recordings":142,"value":-15.918039231092859,"windows":256},"N6_rate":{"day_equal":{"days":142,"recordings":142,"value":0.25845070422535216,"windows":256},"raw":0.265625},"S - N6":{"days":142,"recordings":142,"value":6.29611695450345,"windows":256},"S_rate":{"day_equal":{"days":142,"recordings":142,"value":0.7604460093896713,"windows":256},"raw":0.74609375},"counts":{"days":142,"recordings":142,"windows":256}},"Q2|L>=53":{"C-med - S0":{"days":135,"recordings":135,"value":-35.56066491016912,"windows":320},"H_native":{"days":135,"recordings":135,"value":11.08909117533919,"windows":320},"J_native":{"days":135,"recordings":135,"value":38.092605871465636,"windows":320},"N6 - C-med":{"days":135,"recordings":135,"value":-16.42148313189781,"windows":320},"N6_rate":{"day_equal":{"days":135,"recordings":135,"value":0.23135802469135802,"windows":320},"raw":0.2},"S - N6":{"days":135,"recordings":135,"value":8.680300252477492,"windows":320},"S_rate":{"day_equal":{"days":135,"recordings":135,"value":0.7172222222222222,"windows":320},"raw":0.725},"counts":{"days":135,"recordings":135,"windows":320}},"Q3|L=1-26":{"C-med - S0":{"days":136,"recordings":136,"value":-6.225358998927051,"windows":262},"H_native":{"days":136,"recordings":136,"value":41.33196877465305,"windows":262},"J_native":{"days":136,"recordings":136,"value":187.64328038881072,"windows":262},"N6 - C-med":{"days":136,"recordings":136,"value":-38.16229430544598,"windows":262},"N6_rate":{"day_equal":{"days":136,"recordings":136,"value":0.31691176470588234,"windows":262},"raw":0.2900763358778626},"S - N6":{"days":136,"recordings":136,"value":23.40508759895593,"windows":262},"S_rate":{"day_equal":{"days":136,"recordings":136,"value":0.9905637254901961,"windows":262},"raw":0.9809160305343512},"counts":{"days":136,"recordings":136,"windows":262}},"Q3|L=27-52":{"C-med - S0":{"days":145,"recordings":145,"value":-1.8390665166603182,"windows":229},"H_native":{"days":145,"recordings":145,"value":50.069867303641914,"windows":229},"J_native":{"days":145,"recordings":145,"value":184.57227269003874,"windows":229},"N6 - C-med":{"days":145,"recordings":145,"value":-20.44993276806971,"windows":229},"N6_rate":{"day_equal":{"days":145,"recordings":145,"value":0.23586206896551726,"windows":229},"raw":0.2314410480349345},"S - N6":{"days":145,"recordings":145,"value":1.482303979745721,"windows":229},"S_rate":{"day_equal":{"days":145,"recordings":145,"value":0.9522988505747128,"windows":229},"raw":0.9563318777292577},"counts":{"days":145,"recordings":145,"windows":229}},"Q3|L>=53":{"C-med - S0":{"days":148,"recordings":148,"value":-10.5011832716755,"windows":325},"H_native":{"days":148,"recordings":148,"value":61.573938935314125,"windows":325},"J_native":{"days":148,"recordings":148,"value":183.20915000654756,"windows":325},"N6 - C-med":{"days":148,"recordings":148,"value":-29.418199778274364,"windows":325},"N6_rate":{"day_equal":{"days":148,"recordings":148,"value":0.2728603603603604,"windows":325},"raw":0.28},"S - N6":{"days":148,"recordings":148,"value":6.659405659169793,"windows":325},"S_rate":{"day_equal":{"days":148,"recordings":148,"value":0.965990990990991,"windows":325},"raw":0.9661538461538461},"counts":{"days":148,"recordings":148,"windows":325}},"Q4|L=1-26":{"C-med - S0":{"days":149,"recordings":149,"value":36.842088610301545,"windows":269},"H_native":{"days":149,"recordings":149,"value":74.00640077786379,"windows":269},"J_native":{"days":149,"recordings":149,"value":384.0779529474492,"windows":269},"N6 - C-med":{"days":149,"recordings":149,"value":17.524112211592648,"windows":269},"N6_rate":{"day_equal":{"days":149,"recordings":149,"value":0.31923937360178967,"windows":269},"raw":0.3271375464684015},"S - N6":{"days":149,"recordings":149,"value":-5.695561125690536,"windows":269},"S_rate":{"day_equal":{"days":149,"recordings":149,"value":0.9636465324384789,"windows":269},"raw":0.9628252788104089},"counts":{"days":149,"recordings":149,"windows":269}},"Q4|L=27-52":{"C-med - S0":{"days":149,"recordings":149,"value":30.714355830421873,"windows":250},"H_native":{"days":149,"recordings":149,"value":104.83367307210428,"windows":250},"J_native":{"days":149,"recordings":149,"value":383.39786691841687,"windows":250},"N6 - C-med":{"days":149,"recordings":149,"value":3.2012948538379766,"windows":250},"N6_rate":{"day_equal":{"days":149,"recordings":149,"value":0.3389261744966443,"windows":250},"raw":0.324},"S - N6":{"days":149,"recordings":149,"value":12.428778088490095,"windows":250},"S_rate":{"day_equal":{"days":149,"recordings":149,"value":0.9843400447427293,"windows":250},"raw":0.984},"counts":{"days":149,"recordings":149,"windows":250}},"Q4|L>=53":{"C-med - S0":{"days":139,"recordings":139,"value":41.88286855518432,"windows":297},"H_native":{"days":139,"recordings":139,"value":128.8356227309868,"windows":297},"J_native":{"days":139,"recordings":139,"value":378.7173493455726,"windows":297},"N6 - C-med":{"days":139,"recordings":139,"value":11.59604661516629,"windows":297},"N6_rate":{"day_equal":{"days":139,"recordings":139,"value":0.2951239008792965,"windows":297},"raw":0.2760942760942761},"S - N6":{"days":139,"recordings":139,"value":6.220093024432961,"windows":297},"S_rate":{"day_equal":{"days":139,"recordings":139,"value":0.9784172661870504,"windows":297},"raw":0.9797979797979798},"counts":{"days":139,"recordings":139,"windows":297}},"Q5|L=1-26":{"C-med - S0":{"days":143,"recordings":143,"value":68.51064458572559,"windows":262},"H_native":{"days":143,"recordings":143,"value":118.69085828376008,"windows":262},"J_native":{"days":143,"recordings":143,"value":985.5254821854446,"windows":262},"N6 - C-med":{"days":143,"recordings":143,"value":45.84014798096483,"windows":262},"N6_rate":{"day_equal":{"days":143,"recordings":143,"value":0.4607226107226108,"windows":262},"raw":0.46564885496183206},"S - N6":{"days":143,"recordings":143,"value":-5.722127844086311,"windows":262},"S_rate":{"day_equal":{"days":143,"recordings":143,"value":0.9397435897435897,"windows":262},"raw":0.9312977099236641},"counts":{"days":143,"recordings":143,"windows":262}},"Q5|L=27-52":{"C-med - S0":{"days":153,"recordings":153,"value":68.2265450819017,"windows":271},"H_native":{"days":153,"recordings":153,"value":173.79224809789048,"windows":271},"J_native":{"days":153,"recordings":153,"value":952.4863928417893,"windows":271},"N6 - C-med":{"days":153,"recordings":153,"value":34.72720201760542,"windows":271},"N6_rate":{"day_equal":{"days":153,"recordings":153,"value":0.41056644880174287,"windows":271},"raw":0.4354243542435424},"S - N6":{"days":153,"recordings":153,"value":5.9038162545608275,"windows":271},"S_rate":{"day_equal":{"days":153,"recordings":153,"value":0.9618736383442266,"windows":271},"raw":0.966789667896679},"counts":{"days":153,"recordings":153,"windows":271}},"Q5|L>=53":{"C-med - S0":{"days":137,"recordings":137,"value":58.83023287801252,"windows":283},"H_native":{"days":137,"recordings":137,"value":267.071101773772,"windows":283},"J_native":{"days":137,"recordings":137,"value":874.2215025215044,"windows":283},"N6 - C-med":{"days":137,"recordings":137,"value":48.28226519606304,"windows":283},"N6_rate":{"day_equal":{"days":137,"recordings":137,"value":0.41009732360097323,"windows":283},"raw":0.4098939929328622},"S - N6":{"days":137,"recordings":137,"value":26.34120321368629,"windows":283},"S_rate":{"day_equal":{"days":137,"recordings":137,"value":0.9817518248175182,"windows":283},"raw":0.9858657243816255},"counts":{"days":137,"recordings":137,"windows":283}}},"cuts":[4.60113498360368,109.54419815020762,270.8190517472468,518.946863980595],"degenerate":false,"label":"actual native J quintile x L","margins":{"Q1|all L":{"C-med - S0":{"days":230,"recordings":230,"value":-0.09652524576360448,"windows":817},"H_native":{"days":230,"recordings":230,"value":0.8888623062183617,"windows":817},"J_native":{"days":230,"recordings":230,"value":2.0995490565197623,"windows":817},"N6 - C-med":{"days":230,"recordings":230,"value":-0.7264700871871755,"windows":817},"N6_rate":{"day_equal":{"days":230,"recordings":230,"value":0.4027795031055901,"windows":817},"raw":0.379436964504284},"S - N6":{"days":230,"recordings":230,"value":0.24587431899525658,"windows":817},"S_rate":{"day_equal":{"days":230,"recordings":230,"value":0.15496549344375432,"windows":817},"raw":0.1591187270501836},"counts":{"days":230,"recordings":230,"windows":817}},"Q2|all L":{"C-med - S0":{"days":214,"recordings":214,"value":-38.484320644844466,"windows":816},"H_native":{"days":214,"recordings":214,"value":10.699863571062563,"windows":816},"J_native":{"days":214,"recordings":214,"value":42.67615919141189,"windows":816},"N6 - C-med":{"days":214,"recordings":214,"value":-18.486336697585887,"windows":816},"N6_rate":{"day_equal":{"days":214,"recordings":214,"value":0.26400014834594276,"windows":816},"raw":0.25980392156862747},"S - N6":{"days":214,"recordings":214,"value":9.501156696189968,"windows":816},"S_rate":{"day_equal":{"days":214,"recordings":214,"value":0.7474855362705829,"windows":816},"raw":0.7389705882352942},"counts":{"days":214,"recordings":214,"windows":816}},"Q3|all L":{"C-med - S0":{"days":234,"recordings":234,"value":-8.225316980474286,"windows":816},"H_native":{"days":234,"recordings":234,"value":49.16125473418368,"windows":816},"J_native":{"days":234,"recordings":234,"value":184.6031525994868,"windows":816},"N6 - C-med":{"days":234,"recordings":234,"value":-27.68559570217927,"windows":816},"N6_rate":{"day_equal":{"days":234,"recordings":234,"value":0.2643365893365893,"windows":816},"raw":0.2696078431372549},"S - N6":{"days":234,"recordings":234,"value":10.541473522668632,"windows":816},"S_rate":{"day_equal":{"days":234,"recordings":234,"value":0.9707163207163207,"windows":816},"raw":0.9681372549019608},"counts":{"days":234,"recordings":234,"windows":816}},"Q4|all L":{"C-med - S0":{"days":234,"recordings":234,"value":36.279881179645045,"windows":816},"H_native":{"days":234,"recordings":234,"value":98.06927148655662,"windows":816},"J_native":{"days":234,"recordings":234,"value":382.2649345228431,"windows":816},"N6 - C-med":{"days":234,"recordings":234,"value":13.471020684117134,"windows":816},"N6_rate":{"day_equal":{"days":234,"recordings":234,"value":0.30795685795685795,"windows":816},"raw":0.3075980392156863},"S - N6":{"days":234,"recordings":234,"value":2.0363896251087095,"windows":816},"S_rate":{"day_equal":{"days":234,"recordings":234,"value":0.9744539411206078,"windows":816},"raw":0.9754901960784313},"counts":{"days":234,"recordings":234,"windows":816}},"Q5|all L":{"C-med - S0":{"days":231,"recordings":231,"value":65.47656370094646,"windows":816},"H_native":{"days":231,"recordings":231,"value":193.99769927837735,"windows":816},"J_native":{"days":231,"recordings":231,"value":943.2609754063378,"windows":816},"N6 - C-med":{"days":231,"recordings":231,"value":43.83397105183933,"windows":816},"N6_rate":{"day_equal":{"days":231,"recordings":231,"value":0.43385899814471246,"windows":816},"raw":0.4362745098039216},"S - N6":{"days":231,"recordings":231,"value":10.359536005184161,"windows":816},"S_rate":{"day_equal":{"days":231,"recordings":231,"value":0.9599051741908885,"windows":816},"raw":0.9620098039215687},"counts":{"days":231,"recordings":231,"windows":816}},"all Q|L=1-26":{"C-med - S0":{"days":233,"recordings":233,"value":12.781438083596425,"windows":1268},"H_native":{"days":233,"recordings":233,"value":52.92749507357829,"windows":1268},"J_native":{"days":233,"recordings":233,"value":330.9695357455605,"windows":1268},"N6 - C-med":{"days":233,"recordings":233,"value":-0.3468173084925717,"windows":1268},"N6_rate":{"day_equal":{"days":233,"recordings":233,"value":0.37871143975663035,"windows":1268},"raw":0.39037854889589907},"S - N6":{"days":233,"recordings":233,"value":5.396158299541367,"windows":1268},"S_rate":{"day_equal":{"days":233,"recordings":233,"value":0.7826821373526751,"windows":1268},"raw":0.7634069400630915},"counts":{"days":233,"recordings":233,"windows":1268}},"all Q|L=27-52":{"C-med - S0":{"days":224,"recordings":224,"value":18.1941188437828,"windows":1199},"H_native":{"days":224,"recordings":224,"value":70.8475286157017,"windows":1199},"J_native":{"days":224,"recordings":224,"value":358.11337991576664,"windows":1199},"N6 - C-med":{"days":224,"recordings":224,"value":0.3504328744929314,"windows":1199},"N6_rate":{"day_equal":{"days":224,"recordings":224,"value":0.3280161306947021,"windows":1199},"raw":0.3327773144286906},"S - N6":{"days":224,"recordings":224,"value":8.826838463453022,"windows":1199},"S_rate":{"day_equal":{"days":224,"recordings":224,"value":0.8059568903318903,"windows":1199},"raw":0.798999165971643},"counts":{"days":224,"recordings":224,"windows":1199}},"all Q|L>=53":{"C-med - S0":{"days":178,"recordings":178,"value":13.629463128039975,"windows":1614},"H_native":{"days":178,"recordings":178,"value":83.25450004804348,"windows":1614},"J_native":{"days":178,"recordings":178,"value":281.93908351341065,"windows":1614},"N6 - C-med":{"days":178,"recordings":178,"value":1.9941391202190213,"windows":1614},"N6_rate":{"day_equal":{"days":178,"recordings":178,"value":0.2834216533448193,"windows":1614},"raw":0.281908302354399},"S - N6":{"days":178,"recordings":178,"value":7.226947724221103,"windows":1614},"S_rate":{"day_equal":{"days":178,"recordings":178,"value":0.74263438331515,"windows":1614},"raw":0.7298636926889716},"counts":{"days":178,"recordings":178,"windows":1614}}},"suppressed":{"cells":0,"days":0,"windows":0},"unavailable":0}

actual_J 20261007
{"L0_excluded":736,"cells":{"Q1|L=1-26":{"C-med - S0":{"days":131,"recordings":131,"value":1.0564647072067492,"windows":233},"H_native":{"days":131,"recordings":131,"value":0.8619077904877135,"windows":233},"J_native":{"days":131,"recordings":131,"value":3.192101469784721,"windows":233},"N6 - C-med":{"days":131,"recordings":131,"value":-0.6592349184219292,"windows":233},"N6_rate":{"day_equal":{"days":131,"recordings":131,"value":0.8664122137404581,"windows":233},"raw":0.871244635193133},"S - N6":{"days":131,"recordings":131,"value":0.6592349184219292,"windows":233},"S_rate":{"day_equal":{"days":131,"recordings":131,"value":0.0,"windows":233},"raw":0.0},"counts":{"days":131,"recordings":131,"windows":233}},"Q1|L=27-52":{"C-med - S0":{"days":124,"recordings":124,"value":0.5096964313673492,"windows":199},"H_native":{"days":124,"recordings":124,"value":1.1254277107594366,"windows":199},"J_native":{"days":124,"recordings":124,"value":3.425494012927061,"windows":199},"N6 - C-med":{"days":124,"recordings":124,"value":-1.6386144321952287,"windows":199},"N6_rate":{"day_equal":{"days":124,"recordings":124,"value":0.7575268817204301,"windows":199},"raw":0.7487437185929648},"S - N6":{"days":124,"recordings":124,"value":0.13400770308961532,"windows":199},"S_rate":{"day_equal":{"days":124,"recordings":124,"value":0.012096774193548387,"windows":199},"raw":0.010050251256281407},"counts":{"days":124,"recordings":124,"windows":199}},"Q1|L>=53":{"C-med - S0":{"days":145,"recordings":145,"value":1.3291977027241728,"windows":385},"H_native":{"days":145,"recordings":145,"value":1.2090041665446192,"windows":385},"J_native":{"days":145,"recordings":145,"value":3.314622594165458,"windows":385},"N6 - C-med":{"days":145,"recordings":145,"value":-0.6671598224676718,"windows":385},"N6_rate":{"day_equal":{"days":145,"recordings":145,"value":0.6950000000000001,"windows":385},"raw":0.6675324675324675},"S - N6":{"days":145,"recordings":145,"value":0.4198209409655546,"windows":385},"S_rate":{"day_equal":{"days":145,"recordings":145,"value":0.006551724137931034,"windows":385},"raw":0.01038961038961039},"counts":{"days":145,"recordings":145,"windows":385}},"Q2|L=1-26":{"C-med - S0":{"days":160,"recordings":160,"value":-33.11675787064215,"windows":246},"H_native":{"days":160,"recordings":160,"value":9.733309228224535,"windows":246},"J_native":{"days":160,"recordings":160,"value":40.31158093142337,"windows":246},"N6 - C-med":{"days":160,"recordings":160,"value":-28.081900156037268,"windows":246},"N6_rate":{"day_equal":{"days":160,"recordings":160,"value":0.6779166666666667,"windows":246},"raw":0.6951219512195121},"S - N6":{"days":160,"recordings":160,"value":18.872708063761372,"windows":246},"S_rate":{"day_equal":{"days":160,"recordings":160,"value":0.3260416666666667,"windows":246},"raw":0.32113821138211385},"counts":{"days":160,"recordings":160,"windows":246}},"Q2|L=27-52":{"C-med - S0":{"days":146,"recordings":146,"value":-30.324133490603508,"windows":244},"H_native":{"days":146,"recordings":146,"value":9.955428210997507,"windows":244},"J_native":{"days":146,"recordings":146,"value":35.46966230860113,"windows":244},"N6 - C-med":{"days":146,"recordings":146,"value":-26.191040077681162,"windows":244},"N6_rate":{"day_equal":{"days":146,"recordings":146,"value":0.6312785388127854,"windows":244},"raw":0.6475409836065574},"S - N6":{"days":146,"recordings":146,"value":14.337445471253647,"windows":244},"S_rate":{"day_equal":{"days":146,"recordings":146,"value":0.285958904109589,"windows":244},"raw":0.29098360655737704},"counts":{"days":146,"recordings":146,"windows":244}},"Q2|L>=53":{"C-med - S0":{"days":138,"recordings":138,"value":-27.142011549487574,"windows":326},"H_native":{"days":138,"recordings":138,"value":11.816882719993608,"windows":326},"J_native":{"days":138,"recordings":138,"value":36.72568743261172,"windows":326},"N6 - C-med":{"days":138,"recordings":138,"value":-29.61147891341795,"windows":326},"N6_rate":{"day_equal":{"days":138,"recordings":138,"value":0.634575569358178,"windows":326},"raw":0.6288343558282209},"S - N6":{"days":138,"recordings":138,"value":11.482960354303575,"windows":326},"S_rate":{"day_equal":{"days":138,"recordings":138,"value":0.3561249137336094,"windows":326},"raw":0.37116564417177916},"counts":{"days":138,"recordings":138,"windows":326}},"Q3|L=1-26":{"C-med - S0":{"days":140,"recordings":140,"value":-5.619902540812786,"windows":257},"H_native":{"days":140,"recordings":140,"value":41.05429971393293,"windows":257},"J_native":{"days":140,"recordings":140,"value":183.14972684491357,"windows":257},"N6 - C-med":{"days":140,"recordings":140,"value":-30.509221141439763,"windows":257},"N6_rate":{"day_equal":{"days":140,"recordings":140,"value":0.6786904761904762,"windows":257},"raw":0.6926070038910506},"S - N6":{"days":140,"recordings":140,"value":22.957947608397703,"windows":257},"S_rate":{"day_equal":{"days":140,"recordings":140,"value":0.5832142857142858,"windows":257},"raw":0.5914396887159533},"counts":{"days":140,"recordings":140,"windows":257}},"Q3|L=27-52":{"C-med - S0":{"days":153,"recordings":153,"value":-9.333184084020754,"windows":240},"H_native":{"days":153,"recordings":153,"value":52.0599859163641,"windows":240},"J_native":{"days":153,"recordings":153,"value":192.14480451417742,"windows":240},"N6 - C-med":{"days":153,"recordings":153,"value":-34.27600404885892,"windows":240},"N6_rate":{"day_equal":{"days":153,"recordings":153,"value":0.6746187363834423,"windows":240},"raw":0.6833333333333333},"S - N6":{"days":153,"recordings":153,"value":17.34628330310488,"windows":240},"S_rate":{"day_equal":{"days":153,"recordings":153,"value":0.7183006535947712,"windows":240},"raw":0.7208333333333333},"counts":{"days":153,"recordings":153,"windows":240}},"Q3|L>=53":{"C-med - S0":{"days":146,"recordings":146,"value":-5.0969108560174305,"windows":319},"H_native":{"days":146,"recordings":146,"value":68.40701864469558,"windows":319},"J_native":{"days":146,"recordings":146,"value":191.99226652680053,"windows":319},"N6 - C-med":{"days":146,"recordings":146,"value":-41.749892959361105,"windows":319},"N6_rate":{"day_equal":{"days":146,"recordings":146,"value":0.7018264840182649,"windows":319},"raw":0.6959247648902821},"S - N6":{"days":146,"recordings":146,"value":17.536340517501724,"windows":319},"S_rate":{"day_equal":{"days":146,"recordings":146,"value":0.7605022831050228,"windows":319},"raw":0.7523510971786834},"counts":{"days":146,"recordings":146,"windows":319}},"Q4|L=1-26":{"C-med - S0":{"days":150,"recordings":150,"value":21.91460126420197,"windows":267},"H_native":{"days":150,"recordings":150,"value":72.20900230628942,"windows":267},"J_native":{"days":150,"recordings":150,"value":390.658103252126,"windows":267},"N6 - C-med":{"days":150,"recordings":150,"value":7.661958694400362,"windows":267},"N6_rate":{"day_equal":{"days":150,"recordings":150,"value":0.7642222222222222,"windows":267},"raw":0.7640449438202247},"S - N6":{"days":150,"recordings":150,"value":-0.03974428146385556,"windows":267},"S_rate":{"day_equal":{"days":150,"recordings":150,"value":0.63,"windows":267},"raw":0.6142322097378277},"counts":{"days":150,"recordings":150,"windows":267}},"Q4|L=27-52":{"C-med - S0":{"days":150,"recordings":150,"value":34.08402389059223,"windows":256},"H_native":{"days":150,"recordings":150,"value":116.9622873128484,"windows":256},"J_native":{"days":150,"recordings":150,"value":394.34354466596903,"windows":256},"N6 - C-med":{"days":150,"recordings":150,"value":13.709306808812734,"windows":256},"N6_rate":{"day_equal":{"days":150,"recordings":150,"value":0.6806666666666666,"windows":256},"raw":0.7109375},"S - N6":{"days":150,"recordings":150,"value":-12.146355031191835,"windows":256},"S_rate":{"day_equal":{"days":150,"recordings":150,"value":0.7328888888888889,"windows":256},"raw":0.7578125},"counts":{"days":150,"recordings":150,"windows":256}},"Q4|L>=53":{"C-med - S0":{"days":143,"recordings":143,"value":40.94081857679858,"windows":293},"H_native":{"days":143,"recordings":143,"value":137.89415832307967,"windows":293},"J_native":{"days":143,"recordings":143,"value":379.8300749447418,"windows":293},"N6 - C-med":{"days":143,"recordings":143,"value":12.652111039586687,"windows":293},"N6_rate":{"day_equal":{"days":143,"recordings":143,"value":0.7213286713286714,"windows":293},"raw":0.7337883959044369},"S - N6":{"days":143,"recordings":143,"value":1.235000180149815,"windows":293},"S_rate":{"day_equal":{"days":143,"recordings":143,"value":0.7797202797202797,"windows":293},"raw":0.7952218430034129},"counts":{"days":143,"recordings":143,"windows":293}},"Q5|L=1-26":{"C-med - S0":{"days":144,"recordings":144,"value":71.80869816460802,"windows":265},"H_native":{"days":144,"recordings":144,"value":111.21144639012853,"windows":265},"J_native":{"days":144,"recordings":144,"value":989.5175841691812,"windows":265},"N6 - C-med":{"days":144,"recordings":144,"value":58.109659094738085,"windows":265},"N6_rate":{"day_equal":{"days":144,"recordings":144,"value":0.8328703703703704,"windows":265},"raw":0.8339622641509434},"S - N6":{"days":144,"recordings":144,"value":-7.679581146485216,"windows":265},"S_rate":{"day_equal":{"days":144,"recordings":144,"value":0.6921296296296297,"windows":265},"raw":0.6867924528301886},"counts":{"days":144,"recordings":144,"windows":265}},"Q5|L=27-52":{"C-med - S0":{"days":148,"recordings":148,"value":75.65313722436316,"windows":260},"H_native":{"days":148,"recordings":148,"value":179.18922142450737,"windows":260},"J_native":{"days":148,"recordings":148,"value":975.7819212224381,"windows":260},"N6 - C-med":{"days":148,"recordings":148,"value":61.87936294303348,"windows":260},"N6_rate":{"day_equal":{"days":148,"recordings":148,"value":0.8125,"windows":260},"raw":0.7961538461538461},"S - N6":{"days":148,"recordings":148,"value":-13.191986040634196,"windows":260},"S_rate":{"day_equal":{"days":148,"recordings":148,"value":0.7557432432432432,"windows":260},"raw":0.7615384615384615},"counts":{"days":148,"recordings":148,"windows":260}},"Q5|L>=53":{"C-med - S0":{"days":134,"recordings":134,"value":80.18016121711725,"windows":291},"H_native":{"days":134,"recordings":134,"value":286.65325180513156,"windows":291},"J_native":{"days":134,"recordings":134,"value":887.675474486967,"windows":291},"N6 - C-med":{"days":134,"recordings":134,"value":83.97344546258415,"windows":291},"N6_rate":{"day_equal":{"days":134,"recordings":134,"value":0.8262437810945273,"windows":291},"raw":0.8075601374570447},"S - N6":{"days":134,"recordings":134,"value":-2.6600840635323504,"windows":291},"S_rate":{"day_equal":{"days":134,"recordings":134,"value":0.8430348258706468,"windows":291},"raw":0.8350515463917526},"counts":{"days":134,"recordings":134,"windows":291}}},"cuts":[5.379582255442688,106.02204333906624,276.92727673336645,534.8890540160378],"degenerate":false,"label":"actual native J quintile x L","margins":{"Q1|all L":{"C-med - S0":{"days":226,"recordings":226,"value":0.9290074470192036,"windows":817},"H_native":{"days":226,"recordings":226,"value":1.0161059569377586,"windows":817},"J_native":{"days":226,"recordings":226,"value":3.2485099542686053,"windows":817},"N6 - C-med":{"days":226,"recordings":226,"value":-0.8852015759416121,"windows":817},"N6_rate":{"day_equal":{"days":226,"recordings":226,"value":0.7682153392330384,"windows":817},"raw":0.7454100367197063},"S - N6":{"days":226,"recordings":226,"value":0.4916503625653983,"windows":817},"S_rate":{"day_equal":{"days":226,"recordings":226,"value":0.004983143699957859,"windows":817},"raw":0.0073439412484700125},"counts":{"days":226,"recordings":226,"windows":817}},"Q2|all L":{"C-med - S0":{"days":225,"recordings":225,"value":-33.1238302731101,"windows":816},"H_native":{"days":225,"recordings":225,"value":10.915464515244134,"windows":816},"J_native":{"days":225,"recordings":225,"value":40.07482132534901,"windows":816},"N6 - C-med":{"days":225,"recordings":225,"value":-28.71154712172815,"windows":816},"N6_rate":{"day_equal":{"days":225,"recordings":225,"value":0.6472239858906526,"windows":816},"raw":0.6544117647058824},"S - N6":{"days":225,"recordings":225,"value":16.41689137221306,"windows":816},"S_rate":{"day_equal":{"days":225,"recordings":225,"value":0.3275502645502646,"windows":816},"raw":0.3321078431372549},"counts":{"days":225,"recordings":225,"windows":816}},"Q3|all L":{"C-med - S0":{"days":234,"recordings":234,"value":-7.770627763617647,"windows":816},"H_native":{"days":234,"recordings":234,"value":52.642151602855925,"windows":816},"J_native":{"days":234,"recordings":234,"value":188.76204494731655,"windows":816},"N6 - C-med":{"days":234,"recordings":234,"value":-36.595958264769315,"windows":816},"N6_rate":{"day_equal":{"days":234,"recordings":234,"value":0.6964896214896215,"windows":816},"raw":0.6911764705882353},"S - N6":{"days":234,"recordings":234,"value":19.12188848082894,"windows":816},"S_rate":{"day_equal":{"days":234,"recordings":234,"value":0.6917141500474834,"windows":816},"raw":0.6924019607843137},"counts":{"days":234,"recordings":234,"windows":816}},"Q4|all L":{"C-med - S0":{"days":235,"recordings":235,"value":33.261718578918945,"windows":816},"H_native":{"days":235,"recordings":235,"value":109.10591698906508,"windows":816},"J_native":{"days":235,"recordings":235,"value":386.6429379886688,"windows":816},"N6 - C-med":{"days":235,"recordings":235,"value":10.715197644140185,"windows":816},"N6_rate":{"day_equal":{"days":235,"recordings":235,"value":0.7252617359000337,"windows":816},"raw":0.7365196078431373},"S - N6":{"days":235,"recordings":235,"value":-2.9998939956142134,"windows":816},"S_rate":{"day_equal":{"days":235,"recordings":235,"value":0.719208037825059,"windows":816},"raw":0.7242647058823529},"counts":{"days":235,"recordings":235,"windows":816}},"Q5|all L":{"C-med - S0":{"days":235,"recordings":235,"value":76.97836350083439,"windows":816},"H_native":{"days":235,"recordings":235,"value":194.99958469496946,"windows":816},"J_native":{"days":235,"recordings":235,"value":959.6386305461237,"windows":816},"N6 - C-med":{"days":235,"recordings":235,"value":64.52424377938476,"windows":816},"N6_rate":{"day_equal":{"days":235,"recordings":235,"value":0.8378774062816615,"windows":816},"raw":0.8125},"S - N6":{"days":235,"recordings":235,"value":-4.889412165272582,"windows":816},"S_rate":{"day_equal":{"days":235,"recordings":235,"value":0.7634008780817291,"windows":816},"raw":0.7634803921568627},"counts":{"days":235,"recordings":235,"windows":816}},"all Q|L=1-26":{"C-med - S0":{"days":233,"recordings":233,"value":10.078753579464198,"windows":1268},"H_native":{"days":233,"recordings":233,"value":47.801130134528115,"windows":1268},"J_native":{"days":233,"recordings":233,"value":330.1795457096834,"windows":1268},"N6 - C-med":{"days":233,"recordings":233,"value":2.755374801344823,"windows":1268},"N6_rate":{"day_equal":{"days":233,"recordings":233,"value":0.7669622874810959,"windows":1268},"raw":0.7705047318611987},"S - N6":{"days":233,"recordings":233,"value":6.112017790448871,"windows":1268},"S_rate":{"day_equal":{"days":233,"recordings":233,"value":0.4450694008507692,"windows":1268},"raw":0.4550473186119874},"counts":{"days":233,"recordings":233,"windows":1268}},"all Q|L=27-52":{"C-med - S0":{"days":224,"recordings":224,"value":18.401628149915286,"windows":1199},"H_native":{"days":224,"recordings":224,"value":75.41577315474035,"windows":1199},"J_native":{"days":224,"recordings":224,"value":359.63765566407847,"windows":1199},"N6 - C-med":{"days":224,"recordings":224,"value":6.279594695100739,"windows":1199},"N6_rate":{"day_equal":{"days":224,"recordings":224,"value":0.7145986330138115,"windows":1199},"raw":0.7172643869891576},"S - N6":{"days":224,"recordings":224,"value":0.6297474545371002,"windows":1199},"S_rate":{"day_equal":{"days":224,"recordings":224,"value":0.5313583861574933,"windows":1199},"raw":0.5321100917431193},"counts":{"days":224,"recordings":224,"windows":1199}},"all Q|L>=53":{"C-med - S0":{"days":178,"recordings":178,"value":18.342665594600398,"windows":1614},"H_native":{"days":178,"recordings":178,"value":91.77249317169085,"windows":1614},"J_native":{"days":178,"recordings":178,"value":289.937085929229,"windows":1614},"N6 - C-med":{"days":178,"recordings":178,"value":1.0805636664069536,"windows":1614},"N6_rate":{"day_equal":{"days":178,"recordings":178,"value":0.716637507128254,"windows":1614},"raw":0.7026022304832714},"S - N6":{"days":178,"recordings":178,"value":8.199956290237582,"windows":1614},"S_rate":{"day_equal":{"days":178,"recordings":178,"value":0.5410940490624893,"windows":1614},"raw":0.5210656753407683},"counts":{"days":178,"recordings":178,"windows":1614}}},"suppressed":{"cells":0,"days":0,"windows":0},"unavailable":0}

actual_J 20261008
{"L0_excluded":736,"cells":{"Q1|L=1-26":{"C-med - S0":{"days":142,"recordings":142,"value":0.38782689743719173,"windows":230},"H_native":{"days":142,"recordings":142,"value":0.4267449950952708,"windows":230},"J_native":{"days":142,"recordings":142,"value":1.8292423562019426,"windows":230},"N6 - C-med":{"days":142,"recordings":142,"value":0.02794132020942684,"windows":230},"N6_rate":{"day_equal":{"days":142,"recordings":142,"value":0.784037558685446,"windows":230},"raw":0.7782608695652173},"S - N6":{"days":142,"recordings":142,"value":-0.3422212783161372,"windows":230},"S_rate":{"day_equal":{"days":142,"recordings":142,"value":0.1742957746478873,"windows":230},"raw":0.15217391304347827},"counts":{"days":142,"recordings":142,"windows":230}},"Q1|L=27-52":{"C-med - S0":{"days":135,"recordings":135,"value":0.20635097590775392,"windows":228},"H_native":{"days":135,"recordings":135,"value":0.503039464855719,"windows":228},"J_native":{"days":135,"recordings":135,"value":1.7130482428792233,"windows":228},"N6 - C-med":{"days":135,"recordings":135,"value":0.07474167363455789,"windows":228},"N6_rate":{"day_equal":{"days":135,"recordings":135,"value":0.7608641975308642,"windows":228},"raw":0.75},"S - N6":{"days":135,"recordings":135,"value":-3.1138570816996887,"windows":228},"S_rate":{"day_equal":{"days":135,"recordings":135,"value":0.28481481481481485,"windows":228},"raw":0.31140350877192985},"counts":{"days":135,"recordings":135,"windows":228}},"Q1|L>=53":{"C-med - S0":{"days":149,"recordings":149,"value":0.7308632276104763,"windows":359},"H_native":{"days":149,"recordings":149,"value":0.6616116594147301,"windows":359},"J_native":{"days":149,"recordings":149,"value":1.902460473650915,"windows":359},"N6 - C-med":{"days":149,"recordings":149,"value":-0.06764621941041513,"windows":359},"N6_rate":{"day_equal":{"days":149,"recordings":149,"value":0.6206935123042505,"windows":359},"raw":0.6155988857938719},"S - N6":{"days":149,"recordings":149,"value":-0.6861212829118186,"windows":359},"S_rate":{"day_equal":{"days":149,"recordings":149,"value":0.22941834451901563,"windows":359},"raw":0.25069637883008355},"counts":{"days":149,"recordings":149,"windows":359}},"Q2|L=1-26":{"C-med - S0":{"days":147,"recordings":147,"value":-22.68649347181941,"windows":251},"H_native":{"days":147,"recordings":147,"value":11.266230708651028,"windows":251},"J_native":{"days":147,"recordings":147,"value":43.52091076554244,"windows":251},"N6 - C-med":{"days":147,"recordings":147,"value":-20.237922354740824,"windows":251},"N6_rate":{"day_equal":{"days":147,"recordings":147,"value":0.8002267573696146,"windows":251},"raw":0.7848605577689243},"S - N6":{"days":147,"recordings":147,"value":10.389582016929497,"windows":251},"S_rate":{"day_equal":{"days":147,"recordings":147,"value":0.6137188208616781,"windows":251},"raw":0.6095617529880478},"counts":{"days":147,"recordings":147,"windows":251}},"Q2|L=27-52":{"C-med - S0":{"days":128,"recordings":128,"value":-16.896110969630495,"windows":211},"H_native":{"days":128,"recordings":128,"value":10.574767170767714,"windows":211},"J_native":{"days":128,"recordings":128,"value":40.926180273612744,"windows":211},"N6 - C-med":{"days":128,"recordings":128,"value":-12.920865652726391,"windows":211},"N6_rate":{"day_equal":{"days":128,"recordings":128,"value":0.8001302083333334,"windows":211},"raw":0.7962085308056872},"S - N6":{"days":128,"recordings":128,"value":-3.5999443802336892,"windows":211},"S_rate":{"day_equal":{"days":128,"recordings":128,"value":0.689453125,"windows":211},"raw":0.6777251184834123},"counts":{"days":128,"recordings":128,"windows":211}},"Q2|L>=53":{"C-med - S0":{"days":142,"recordings":142,"value":-14.890971947443282,"windows":354},"H_native":{"days":142,"recordings":142,"value":11.504105319084156,"windows":354},"J_native":{"days":142,"recordings":142,"value":36.99209279019013,"windows":354},"N6 - C-med":{"days":142,"recordings":142,"value":-13.832205494042242,"windows":354},"N6_rate":{"day_equal":{"days":142,"recordings":142,"value":0.761955063715627,"windows":354},"raw":0.7627118644067796},"S - N6":{"days":142,"recordings":142,"value":-2.98649165652097,"windows":354},"S_rate":{"day_equal":{"days":142,"recordings":142,"value":0.6405767940979209,"windows":354},"raw":0.6186440677966102},"counts":{"days":142,"recordings":142,"windows":354}},"Q3|L=1-26":{"C-med - S0":{"days":146,"recordings":146,"value":2.9086877886759557,"windows":261},"H_native":{"days":146,"recordings":146,"value":46.93743533174977,"windows":261},"J_native":{"days":146,"recordings":146,"value":191.02944030526615,"windows":261},"N6 - C-med":{"days":146,"recordings":146,"value":-6.681481138253354,"windows":261},"N6_rate":{"day_equal":{"days":146,"recordings":146,"value":0.7265981735159817,"windows":261},"raw":0.7126436781609196},"S - N6":{"days":146,"recordings":146,"value":-2.7752218397050763,"windows":261},"S_rate":{"day_equal":{"days":146,"recordings":146,"value":0.9746575342465754,"windows":261},"raw":0.9693486590038314},"counts":{"days":146,"recordings":146,"windows":261}},"Q3|L=27-52":{"C-med - S0":{"days":146,"recordings":146,"value":-4.321348993026004,"windows":237},"H_native":{"days":146,"recordings":146,"value":53.19004174351725,"windows":237},"J_native":{"days":146,"recordings":146,"value":184.8479621140196,"windows":237},"N6 - C-med":{"days":146,"recordings":146,"value":-13.873727914789775,"windows":237},"N6_rate":{"day_equal":{"days":146,"recordings":146,"value":0.7311643835616438,"windows":237},"raw":0.729957805907173},"S - N6":{"days":146,"recordings":146,"value":-0.6559071068973397,"windows":237},"S_rate":{"day_equal":{"days":146,"recordings":146,"value":0.9828767123287672,"windows":237},"raw":0.9789029535864979},"counts":{"days":146,"recordings":146,"windows":237}},"Q3|L>=53":{"C-med - S0":{"days":145,"recordings":145,"value":-2.9790433724638925,"windows":318},"H_native":{"days":145,"recordings":145,"value":70.48104674564532,"windows":318},"J_native":{"days":145,"recordings":145,"value":189.75524857951046,"windows":318},"N6 - C-med":{"days":145,"recordings":145,"value":-16.772934142416986,"windows":318},"N6_rate":{"day_equal":{"days":145,"recordings":145,"value":0.686256157635468,"windows":318},"raw":0.6949685534591195},"S - N6":{"days":145,"recordings":145,"value":-6.10736530242948,"windows":318},"S_rate":{"day_equal":{"days":145,"recordings":145,"value":0.9844827586206897,"windows":318},"raw":0.9842767295597484},"counts":{"days":145,"recordings":145,"windows":318}},"Q4|L=1-26":{"C-med - S0":{"days":151,"recordings":151,"value":11.289383141809825,"windows":262},"H_native":{"days":151,"recordings":151,"value":93.15285639239073,"windows":262},"J_native":{"days":151,"recordings":151,"value":376.71683243993516,"windows":262},"N6 - C-med":{"days":151,"recordings":151,"value":10.357651730591716,"windows":262},"N6_rate":{"day_equal":{"days":151,"recordings":151,"value":0.7649006622516556,"windows":262},"raw":0.7709923664122137},"S - N6":{"days":151,"recordings":151,"value":9.569102091715047,"windows":262},"S_rate":{"day_equal":{"days":151,"recordings":151,"value":0.9508830022075055,"windows":262},"raw":0.9541984732824428},"counts":{"days":151,"recordings":151,"windows":262}},"Q4|L=27-52":{"C-med - S0":{"days":140,"recordings":140,"value":24.813330723593786,"windows":256},"H_native":{"days":140,"recordings":140,"value":112.60660071192042,"windows":256},"J_native":{"days":140,"recordings":140,"value":379.7641621016524,"windows":256},"N6 - C-med":{"days":140,"recordings":140,"value":15.713743533771462,"windows":256},"N6_rate":{"day_equal":{"days":140,"recordings":140,"value":0.6664285714285714,"windows":256},"raw":0.6875},"S - N6":{"days":140,"recordings":140,"value":-1.1987912311555458,"windows":256},"S_rate":{"day_equal":{"days":140,"recordings":140,"value":0.9839285714285714,"windows":256},"raw":0.98828125},"counts":{"days":140,"recordings":140,"windows":256}},"Q4|L>=53":{"C-med - S0":{"days":143,"recordings":143,"value":18.009597191348597,"windows":298},"H_native":{"days":143,"recordings":143,"value":151.30577571920114,"windows":298},"J_native":{"days":143,"recordings":143,"value":375.02885869568945,"windows":298},"N6 - C-med":{"days":143,"recordings":143,"value":3.4099854834014476,"windows":298},"N6_rate":{"day_equal":{"days":143,"recordings":143,"value":0.6842657342657342,"windows":298},"raw":0.6845637583892618},"S - N6":{"days":143,"recordings":143,"value":3.564406115337675,"windows":298},"S_rate":{"day_equal":{"days":143,"recordings":143,"value":0.986013986013986,"windows":298},"raw":0.9865771812080537},"counts":{"days":143,"recordings":143,"windows":298}},"Q5|L=1-26":{"C-med - S0":{"days":145,"recordings":145,"value":54.71524098378729,"windows":264},"H_native":{"days":145,"recordings":145,"value":126.33403472657926,"windows":264},"J_native":{"days":145,"recordings":145,"value":946.9070675889042,"windows":264},"N6 - C-med":{"days":145,"recordings":145,"value":30.902501432284055,"windows":264},"N6_rate":{"day_equal":{"days":145,"recordings":145,"value":0.8368965517241379,"windows":264},"raw":0.8257575757575758},"S - N6":{"days":145,"recordings":145,"value":0.8530623298062857,"windows":264},"S_rate":{"day_equal":{"days":145,"recordings":145,"value":0.9779310344827588,"windows":264},"raw":0.9659090909090909},"counts":{"days":145,"recordings":145,"windows":264}},"Q5|L=27-52":{"C-med - S0":{"days":151,"recordings":151,"value":39.811847108985184,"windows":267},"H_native":{"days":151,"recordings":151,"value":216.8252167022681,"windows":267},"J_native":{"days":151,"recordings":151,"value":945.3682927138482,"windows":267},"N6 - C-med":{"days":151,"recordings":151,"value":34.256692726756526,"windows":267},"N6_rate":{"day_equal":{"days":151,"recordings":151,"value":0.7695837275307474,"windows":267},"raw":0.7827715355805244},"S - N6":{"days":151,"recordings":151,"value":7.842113874596468,"windows":267},"S_rate":{"day_equal":{"days":151,"recordings":151,"value":0.9586092715231788,"windows":267},"raw":0.9700374531835206},"counts":{"days":151,"recordings":151,"windows":267}},"Q5|L>=53":{"C-med - S0":{"days":136,"recordings":136,"value":39.50922434265156,"windows":285},"H_native":{"days":136,"recordings":136,"value":305.400516446197,"windows":285},"J_native":{"days":136,"recordings":136,"value":851.8828503202991,"windows":285},"N6 - C-med":{"days":136,"recordings":136,"value":44.00045693778145,"windows":285},"N6_rate":{"day_equal":{"days":136,"recordings":136,"value":0.7832107843137255,"windows":285},"raw":0.7719298245614035},"S - N6":{"days":136,"recordings":136,"value":15.801343808066603,"windows":285},"S_rate":{"day_equal":{"days":136,"recordings":136,"value":0.9791666666666666,"windows":285},"raw":0.9824561403508771},"counts":{"days":136,"recordings":136,"windows":285}}},"cuts":[3.2507866282418565,113.11065084335273,268.5460812238414,516.0334193531106],"degenerate":false,"label":"actual native J quintile x L","margins":{"Q1|all L":{"C-med - S0":{"days":219,"recordings":219,"value":0.5495191510935913,"windows":817},"H_native":{"days":219,"recordings":219,"value":0.5273422790762659,"windows":817},"J_native":{"days":219,"recordings":219,"value":1.8486135309555443,"windows":817},"N6 - C-med":{"days":219,"recordings":219,"value":-0.00968631693683953,"windows":817},"N6_rate":{"day_equal":{"days":219,"recordings":219,"value":0.7109407842284554,"windows":817},"raw":0.6988984088127295},"S - N6":{"days":219,"recordings":219,"value":-1.0299430330713515,"windows":817},"S_rate":{"day_equal":{"days":219,"recordings":219,"value":0.21359534681452488,"windows":817},"raw":0.23990208078335373},"counts":{"days":219,"recordings":219,"windows":817}},"Q2|all L":{"C-med - S0":{"days":224,"recordings":224,"value":-16.463089220599635,"windows":816},"H_native":{"days":224,"recordings":224,"value":10.926309829268229,"windows":816},"J_native":{"days":224,"recordings":224,"value":40.46675998193046,"windows":816},"N6 - C-med":{"days":224,"recordings":224,"value":-16.33714565473306,"windows":816},"N6_rate":{"day_equal":{"days":224,"recordings":224,"value":0.7831792091836735,"windows":816},"raw":0.7781862745098039},"S - N6":{"days":224,"recordings":224,"value":3.1003467659968122,"windows":816},"S_rate":{"day_equal":{"days":224,"recordings":224,"value":0.6341889880952382,"windows":816},"raw":0.6311274509803921},"counts":{"days":224,"recordings":224,"windows":816}},"Q3|all L":{"C-med - S0":{"days":238,"recordings":238,"value":-0.4539430622702923,"windows":816},"H_native":{"days":238,"recordings":238,"value":54.91914990001982,"windows":816},"J_native":{"days":238,"recordings":238,"value":187.8739037143158,"windows":816},"N6 - C-med":{"days":238,"recordings":238,"value":-12.54604415733277,"windows":816},"N6_rate":{"day_equal":{"days":238,"recordings":238,"value":0.7089699516170104,"windows":816},"raw":0.7107843137254902},"S - N6":{"days":238,"recordings":238,"value":-4.040398950190128,"windows":816},"S_rate":{"day_equal":{"days":238,"recordings":238,"value":0.9749249699879952,"windows":816},"raw":0.9779411764705882},"counts":{"days":238,"recordings":238,"windows":816}},"Q4|all L":{"C-med - S0":{"days":236,"recordings":236,"value":19.591113797817847,"windows":816},"H_native":{"days":236,"recordings":236,"value":112.99929205512207,"windows":816},"J_native":{"days":236,"recordings":236,"value":374.34066595963174,"windows":816},"N6 - C-med":{"days":236,"recordings":236,"value":7.352160504488329,"windows":816},"N6_rate":{"day_equal":{"days":236,"recordings":236,"value":0.7050931530804413,"windows":816},"raw":0.7132352941176471},"S - N6":{"days":236,"recordings":236,"value":2.5541267156304763,"windows":816},"S_rate":{"day_equal":{"days":236,"recordings":236,"value":0.9754069141781005,"windows":816},"raw":0.9767156862745098},"counts":{"days":236,"recordings":236,"windows":816}},"Q5|all L":{"C-med - S0":{"days":232,"recordings":232,"value":48.24153386683147,"windows":816},"H_native":{"days":232,"recordings":232,"value":211.31291279559315,"windows":816},"J_native":{"days":232,"recordings":232,"value":914.3758549412179,"windows":816},"N6 - C-med":{"days":232,"recordings":232,"value":36.857627578389405,"windows":816},"N6_rate":{"day_equal":{"days":232,"recordings":232,"value":0.8039015462506842,"windows":816},"raw":0.7928921568627451},"S - N6":{"days":232,"recordings":232,"value":5.202141716309066,"windows":816},"S_rate":{"day_equal":{"days":232,"recordings":232,"value":0.970320197044335,"windows":816},"raw":0.9730392156862745},"counts":{"days":232,"recordings":232,"windows":816}},"all Q|L=1-26":{"C-med - S0":{"days":233,"recordings":233,"value":7.977235718487051,"windows":1268},"H_native":{"days":233,"recordings":233,"value":58.36349909401931,"windows":1268},"J_native":{"days":233,"recordings":233,"value":325.7034226671501,"windows":1268},"N6 - C-med":{"days":233,"recordings":233,"value":2.923343067028293,"windows":1268},"N6_rate":{"day_equal":{"days":233,"recordings":233,"value":0.7845737252452729,"windows":1268},"raw":0.7744479495268138},"S - N6":{"days":233,"recordings":233,"value":6.158647923075576,"windows":1268},"S_rate":{"day_equal":{"days":233,"recordings":233,"value":0.7422233787419347,"windows":1268},"raw":0.7460567823343849},"counts":{"days":233,"recordings":233,"windows":1268}},"all Q|L=27-52":{"C-med - S0":{"days":224,"recordings":224,"value":13.800359973747819,"windows":1199},"H_native":{"days":224,"recordings":224,"value":90.20389415885234,"windows":1199},"J_native":{"days":224,"recordings":224,"value":351.72104249630104,"windows":1199},"N6 - C-med":{"days":224,"recordings":224,"value":6.884527111376207,"windows":1199},"N6_rate":{"day_equal":{"days":224,"recordings":224,"value":0.7353076363121006,"windows":1199},"raw":0.7481234361968306},"S - N6":{"days":224,"recordings":224,"value":2.2967340376934753,"windows":1199},"S_rate":{"day_equal":{"days":224,"recordings":224,"value":0.8070520253555967,"windows":1199},"raw":0.798999165971643},"counts":{"days":224,"recordings":224,"windows":1199}},"all Q|L>=53":{"C-med - S0":{"days":178,"recordings":178,"value":8.92268568482905,"windows":1614},"H_native":{"days":178,"recordings":178,"value":96.01108483065973,"windows":1614},"J_native":{"days":178,"recordings":178,"value":279.64881859114763,"windows":1614},"N6 - C-med":{"days":178,"recordings":178,"value":2.2758376306755963,"windows":1614},"N6_rate":{"day_equal":{"days":178,"recordings":178,"value":0.7108378604578207,"windows":1614},"raw":0.7038413878562577},"S - N6":{"days":178,"recordings":178,"value":1.6007561787354596,"windows":1614},"S_rate":{"day_equal":{"days":178,"recordings":178,"value":0.7565984934871254,"windows":1614},"raw":0.7410161090458488},"counts":{"days":178,"recordings":178,"windows":1614}}},"suppressed":{"cells":0,"days":0,"windows":0},"unavailable":0}

actual_J average_same_name_cells
{"Q1|L=1-26":{"C-med - S0":0.4229788240183239,"H_native":0.6980660320001267,"J_native":2.3669805880700445,"N6 - C-med":-0.49631466786601464,"S - N6":0.32459055109435714},"Q1|L=27-52":{"C-med - S0":0.08408553047345269,"H_native":0.896265804457221,"J_native":2.4735398892793996,"N6 - C-med":-0.7621483275173576,"S - N6":-0.9116028863311302},"Q1|L>=53":{"C-med - S0":0.7619623198164502,"H_native":0.9473652621371115,"J_native":2.4476690947524182,"N6 - C-med":-0.40638458816023865,"S - N6":-0.15363763904534905},"Q2|L=1-26":{"C-med - S0":-30.41274318894463,"H_native":10.388983873360656,"J_native":42.5417982712446,"N6 - C-med":-23.74511111356323,"S - N6":14.149478271664805},"Q2|L=27-52":{"C-med - S0":-26.760228747813063,"H_native":10.35482020382108,"J_native":38.18481924033034,"N6 - C-med":-18.343314987166803,"S - N6":5.677872681841136},"Q2|L>=53":{"C-med - S0":-25.864549469033324,"H_native":11.470026404805651,"J_native":37.27012869808916,"N6 - C-med":-19.955055846452666,"S - N6":5.725589650086699},"Q3|L=1-26":{"C-med - S0":-2.978857917021294,"H_native":43.10790127344524,"J_native":187.27414917966348,"N6 - C-med":-25.1176655283797,"S - N6":14.529271122549519},"Q3|L=27-52":{"C-med - S0":-5.164533197902359,"H_native":51.77329832117442,"J_native":187.18834643941193,"N6 - C-med":-22.866554910572802,"S - N6":6.057560058651087},"Q3|L>=53":{"C-med - S0":-6.192379166718941,"H_native":66.82066810855167,"J_native":188.31888837095286,"N6 - C-med":-29.313675626684148,"S - N6":6.029460291414012},"Q4|L=1-26":{"C-med - S0":23.348691005437782,"H_native":79.78941982551464,"J_native":383.81762954650344,"N6 - C-med":11.847907545528242,"S - N6":1.2779322281868852},"Q4|L=27-52":{"C-med - S0":29.87057014820263,"H_native":111.46752036562437,"J_native":385.83519122867943,"N6 - C-med":10.874781732140724,"S - N6":-0.3054560579524286},"Q4|L>=53":{"C-med - S0":33.611094774443835,"H_native":139.3451855910892,"J_native":377.85876099533465,"N6 - C-med":9.219381046051476,"S - N6":3.6731664399734836},"Q5|L=1-26":{"C-med - S0":65.01152791137363,"H_native":118.74544646682261,"J_native":973.9833779811767,"N6 - C-med":44.950769502662325,"S - N6":-4.18288222025508},"Q5|L=27-52":{"C-med - S0":61.23050980508335,"H_native":189.93556207488868,"J_native":957.8788689260251,"N6 - C-med":43.62108589579847,"S - N6":0.18464802950769954},"Q5|L>=53":{"C-med - S0":59.50653947926045,"H_native":286.3749566750335,"J_native":871.2599424429235,"N6 - C-med":58.752055865476216,"S - N6":13.160820986073512}}

Remaining difficulty metadata
{"B1_pair_mean_J_cuts":{"1-2":{"cuts":[4.963941330536531,122.05191693905525,275.90668566817624,520.6240721618855],"windows":4081},"1-3":{"cuts":[3.4438568102515608,124.73980392597834,273.4889518632702,509.92307102737243],"windows":4081},"2-3":{"cuts":[3.8720982527590158,132.15009318338258,276.70627741568194,518.8201415014644],"windows":4081}},"note_actual_J":"按结果分层，仅作描述"}

### G3. Additional published geometric descriptions
First distance = output displacement (vs native) on A. Second distance = S-vs-N6 output distance on A. V and V_prime use upper fifth by first distance, V_double by second, strict cut. x is D, x_prime is X. group_U denotes a group contribution on the full support. The flags are Top-1 index changed and nearest native trajectory index changed. These published cells are within A, and neither flag denotes N6 firing. No suppressed quantity should be inferred. Excluding identifiers and resampling indices.

{"systems":{"20261006":{"A":{"days":243,"recordings":243,"windows":3104},"C_x":4.813811753543053,"anchors":{"x":{"bundle_matches":true,"cluster_matches":true,"day_band_matches":true,"max_day_error_mm":0.0,"passed":true,"point_matches":true,"signature_matches":true},"x_prime":{"bundle_matches":true,"cluster_matches":true,"day_band_matches":true,"max_day_error_mm":0.0,"passed":true,"point_matches":true,"signature_matches":true}},"cells":{"00":{"x":{"counts":{"days":243,"recordings":243,"windows":2404},"group_U":3.3138094699291463,"group_per_mm":0.14891303757269506,"pi":0.7766571115121916,"sigma":0.4870490429955149},"x_prime":{"counts":{"days":243,"recordings":243,"windows":2404},"group_U":2.6476130717988475,"group_per_mm":0.11897609335010147,"pi":0.7766571115121916,"sigma":0.4870490429955149}},"01":{"x":{"counts":{"days":182,"recordings":182,"windows":477},"group_U":0.05313799829465447,"group_per_mm":0.003569868752120529,"pi":0.1523162402236614,"sigma":0.32578480422631584},"x_prime":{"counts":{"days":182,"recordings":182,"windows":477},"group_U":2.019315720526579,"group_per_mm":0.13565983519741953,"pi":0.1523162402236614,"sigma":0.32578480422631584}},"10":{"x":{"counts":{"days":11,"recordings":11,"windows":11}},"x_prime":{"counts":{"days":11,"recordings":11,"windows":11}}},"11":{"x":{"counts":{"days":134,"recordings":134,"windows":212},"group_U":1.3788927264729496,"group_per_mm":0.1638640059616315,"pi":0.06752309162331457,"sigma":0.18417250501235166},"x_prime":{"counts":{"days":134,"recordings":134,"windows":212},"group_U":1.985263331655962,"group_per_mm":0.23592350308931942,"pi":0.06752309162331457,"sigma":0.18417250501235166}}},"closure":{"V":{"expected":-0.45431453883194584,"observed":-0.45431453883194517,"passed":true},"V_double":{"expected":1.454151682365758,"observed":1.454151682365758,"passed":true},"V_prime":{"expected":1.643550161511302,"observed":1.6435501615113022,"passed":true}},"cuts":[102.43983268575872,144.25198697460152],"geometry_check":{"expected":{"first":0,"second":0},"observed":{"first":0,"second":0},"passed":true},"groups":{"V":{"V":-0.45431453883194517,"acted_U":4.813811753543053,"acted_per_mm":0.10535787077714927,"counts":{"days":203,"recordings":203,"windows":621},"group_U":2.4145049406365655,"group_per_mm":0.08867309405383168,"pi":0.19899493930707435,"sigma":0.595955892408341},"V_double":{"V":1.454151682365758,"acted_U":4.813811753543053,"acted_per_mm":0.09177006092862401,"counts":{"days":217,"recordings":217,"windows":621},"group_U":4.031927883979437,"group_per_mm":0.14353855363432477,"pi":0.19949039176133346,"sigma":0.5354958468653014},"V_prime":{"V":1.6435501615113022,"acted_U":6.587884971617644,"acted_per_mm":0.1441862642475697,"counts":{"days":203,"recordings":203,"windows":621},"group_U":5.569639028855193,"group_per_mm":0.20454591628268173,"pi":0.19899493930707435,"sigma":0.595955892408341}},"placebo":{"draws":200,"excludes_zero_fraction":0.01,"finite_bands":200},"violations":{"first":0,"second":0}},"20261007":{"A":{"days":240,"recordings":240,"windows":2056},"C_x":3.808206028437191,"anchors":{"x":{"bundle_matches":true,"cluster_matches":true,"day_band_matches":true,"max_day_error_mm":0.0,"passed":true,"point_matches":true,"signature_matches":true},"x_prime":{"bundle_matches":true,"cluster_matches":true,"day_band_matches":true,"max_day_error_mm":0.0,"passed":true,"point_matches":true,"signature_matches":true}},"cells":{"00":{"x":{"counts":{"days":239,"recordings":239,"windows":1466},"group_U":2.7326203905943545,"group_per_mm":0.13664900866731644,"pi":0.7141099042217348,"sigma":0.42551396713972633},"x_prime":{"counts":{"days":239,"recordings":239,"windows":1466},"group_U":2.7245592149425524,"group_per_mm":0.1362458968171292,"pi":0.7141099042217348,"sigma":0.42551396713972633}},"01":{"x":{"counts":{"days":185,"recordings":185,"windows":423},"group_U":0.35406968521297244,"group_per_mm":0.01821000260723316,"pi":0.2054684573813473,"sigma":0.41373259543889496},"x_prime":{"counts":{"days":185,"recordings":185,"windows":423},"group_U":3.3874950849325494,"group_per_mm":0.17422077321165466,"pi":0.2054684573813473,"sigma":0.41373259543889496}},"10":{"x":{"counts":{"days":6,"recordings":6,"windows":6}},"x_prime":{"counts":{"days":6,"recordings":6,"windows":6}}},"11":{"x":{"counts":{"days":109,"recordings":109,"windows":161},"group_U":0.7468465001738432,"group_per_mm":0.10038773383874797,"pi":0.07753223821499278,"sigma":0.15830393135663393},"x_prime":{"counts":{"days":109,"recordings":109,"windows":161},"group_U":1.3414500603098667,"group_per_mm":0.1803116591977245,"pi":0.07753223821499278,"sigma":0.15830393135663393}}},"closure":{"V":{"expected":-0.5579781998917359,"observed":-0.5579781998917359,"passed":true},"V_double":{"expected":0.0781622898933596,"observed":0.07816228989335956,"passed":true},"V_prime":{"expected":1.389214620166491,"observed":1.3892146201664903,"passed":true}},"cuts":[155.11571718716925,134.379013036567],"geometry_check":{"expected":{"first":0,"second":0},"observed":{"first":0,"second":0},"passed":true},"groups":{"V":{"V":-0.5579781998917359,"acted_U":3.808206028437191,"acted_per_mm":0.08103291030722357,"counts":{"days":185,"recordings":185,"windows":411},"group_U":1.3904816382968779,"group_per_mm":0.0578276091051999,"pi":0.20033174594681366,"sigma":0.5116476954342256},"V_double":{"V":0.07816228989335956,"acted_U":3.808206028437191,"acted_per_mm":0.08863801862680751,"counts":{"days":189,"recordings":189,"windows":411},"group_U":1.603901886737108,"group_per_mm":0.09317886591281463,"pi":0.20108084969768314,"sigma":0.4006452343834665},"V_prime":{"V":1.3892146201664903,"acted_U":7.41079714153129,"acted_per_mm":0.15769064372842617,"counts":{"days":185,"recordings":185,"windows":411},"group_U":5.180931898961522,"group_per_mm":0.21546555984786112,"pi":0.20033174594681366,"sigma":0.5116476954342256}},"placebo":{"draws":200,"excludes_zero_fraction":0.015,"finite_bands":200},"violations":{"first":0,"second":0}},"20261008":{"A":{"days":243,"recordings":243,"windows":3100},"C_x":1.773098893433469,"anchors":{"x":{"bundle_matches":true,"cluster_matches":true,"day_band_matches":true,"max_day_error_mm":0.0,"passed":true,"point_matches":true,"signature_matches":true},"x_prime":{"bundle_matches":true,"cluster_matches":true,"day_band_matches":true,"max_day_error_mm":0.0,"passed":true,"point_matches":true,"signature_matches":true}},"cells":{"00":{"x":{"counts":{"days":243,"recordings":243,"windows":2400},"group_U":1.7243839119633149,"group_per_mm":0.07289369785060182,"pi":0.7761119971646288,"sigma":0.5256528208984855},"x_prime":{"counts":{"days":243,"recordings":243,"windows":2400},"group_U":2.7570295492697983,"group_per_mm":0.11654601828245838,"pi":0.7761119971646288,"sigma":0.5256528208984855}},"01":{"x":{"counts":{"days":193,"recordings":193,"windows":499},"group_U":0.2817438028740627,"group_per_mm":0.01938149359520925,"pi":0.1597731702994861,"sigma":0.3230145977658474},"x_prime":{"counts":{"days":193,"recordings":193,"windows":499},"group_U":2.0202039308423347,"group_per_mm":0.1389722476491845,"pi":0.1597731702994861,"sigma":0.3230145977658474}},"10":{"x":{"counts":{"days":8,"recordings":8,"windows":8}},"x_prime":{"counts":{"days":8,"recordings":8,"windows":8}}},"11":{"x":{"counts":{"days":126,"recordings":126,"windows":193},"group_U":-0.24133352194528884,"group_per_mm":-0.03577569913985733,"pi":0.061562998405103674,"sigma":0.14989410058607727},"x_prime":{"counts":{"days":126,"recordings":126,"windows":193},"group_U":0.21205337268027005,"group_per_mm":0.03143515911693874,"pi":0.061562998405103674,"sigma":0.14989410058607727}}},"closure":{"V":{"expected":-0.6421044958156038,"observed":-0.6421044958156039,"passed":true},"V_double":{"expected":-0.4107160683511044,"observed":-0.4107160683511044,"passed":true},"V_prime":{"expected":0.7406816788564172,"observed":0.7406816788564173,"passed":true}},"cuts":[105.28532139970237,78.25500668091277],"geometry_check":{"expected":{"first":0,"second":0},"observed":{"first":0,"second":0},"passed":true},"groups":{"V":{"V":-0.6421044958156039,"acted_U":1.773098893433469,"acted_per_mm":0.03939925211819693,"counts":{"days":213,"recordings":213,"windows":620},"group_U":0.356146144328653,"group_per_mm":0.01405648157591024,"pi":0.19957469431153643,"sigma":0.5629977232748826},"V_double":{"V":-0.4107160683511044,"acted_U":1.773098893433469,"acted_per_mm":0.04948353286397939,"counts":{"days":229,"recordings":229,"windows":620},"group_U":0.48656375012117603,"group_per_mm":0.026833205009041534,"pi":0.19936204146730463,"sigma":0.5060517615770248},"V_prime":{"V":0.7406816788564173,"acted_U":4.972824819908704,"acted_per_mm":0.11049895724643734,"counts":{"days":213,"recordings":213,"windows":620},"group_U":3.5403707307098458,"group_per_mm":0.13973240126444092,"pi":0.19957469431153643,"sigma":0.5629977232748826}},"placebo":{"draws":200,"excludes_zero_fraction":0.02,"finite_bands":200},"violations":{"first":0,"second":0}}},"three_system_descriptions":{"V":{"counts":[{"days":203,"recordings":203,"windows":621},{"days":185,"recordings":185,"windows":411},{"days":213,"recordings":213,"windows":620}],"display":true,"group_U":1.3870442410873656,"group_per_mm":0.05351906157831394,"pi":0.19963379318847482,"sigma":0.5568671037058164},"V_double":{"counts":[{"days":217,"recordings":217,"windows":621},{"days":189,"recordings":189,"windows":411},{"days":229,"recordings":229,"windows":620}],"display":true,"group_U":2.0407978402792404,"group_per_mm":0.08785020818539364,"pi":0.1999777609754404,"sigma":0.4807309476085975},"V_prime":{"counts":[{"days":203,"recordings":203,"windows":621},{"days":185,"recordings":185,"windows":411},{"days":213,"recordings":213,"windows":620}],"display":true,"group_U":4.7636472195088535,"group_per_mm":0.18658129246499458,"pi":0.19963379318847482,"sigma":0.5568671037058164}}}

### G4. Existing WOMD numerical context
Full raw scalar precision as available; earlier narrative tables in F were rounded for display. The WF support triples are empty, available but not selected, selected swaps on the common population of 5858 scenes. The archived WF output does not supply a D_A or T_off field. A count of inherited N6 predictions is not an action count unless explicitly specified. In the three future model interfaces distinguish 'what is computable from the listed quantities, when valid' from a formal read or a permission. The model/dataset/profile labels and hypotheses are not observations.

AutoBot endpoints and thresholds
{"thresholds":{"E_mean_mm":{"20261006":369.65348320672365,"20261007":372.579821066711,"20261008":394.5510172121081},"delta_W_mm":3.7892810716184755,"delta_W_rule":"0.01 x mean of passing seeds' all-final S0 Top-1 ADE means","gates":{"20261006":true,"20261007":true,"20261008":true},"m_mm":3.72579821066711,"m_mm_reference_archive_only":false,"m_mm_reference_seed":20261007,"n":5858,"units":"mm"},"endpoints":{"W1":{"A95":[14.385435155097298,18.88857699081466],"AF":[13.876035998737105,19.37581925282488],"AF_state":"甲","label":null,"point":16.614751666359243,"reading":"收益为正（带不含 0），点值达到 Δ_W。带下端可以低于 Δ_W，不写成\"收益至少 Δ_W\"","reading_extra":"方向先验的选择策略相对评估折修正的收益在 WOMD 上再次出现","state":"甲"},"W2":{"A95":[-0.5734251959133233,3.0702974815678545],"AF":[-0.9858570625917984,3.4664660766476056],"AF_state":"丁","label":null,"point":1.20861750134694,"reading":"S 相对 N6 的优势的上界低于 Δ_W。这包括 N6 高于 S 的情形，无论高多少；整个带在 0 以下时另写\"N6 高于 S\"","reading_extra":"","state":"丁"},"W3":{"A95":[5.554123307432838,8.110168896520054],"AF":[5.264947330355997,8.404473892251016],"AF_state":"甲","label":null,"point":6.82134158816824,"reading":"收益为正（带不含 0），点值达到 Δ_W。带下端可以低于 Δ_W，不写成\"收益至少 Δ_W\"","reading_extra":"","state":"甲"},"W4":{"A95":[13.006884237270523,17.787985834525262],"AF":[12.512527088408595,18.20821436941551],"AF_state":"甲","label":null,"point":15.406134165012304,"reading":"收益为正（带不含 0），点值达到 Δ_W。带下端可以低于 Δ_W，不写成\"收益至少 Δ_W\"","reading_extra":"一次前向的定步长修正的收益在 WOMD 上再次出现","state":"甲"}},"arms_pooled":{"C(F0)-C-eval":{"A95":[6.924249274921747,10.759847884625165],"label":null,"point":8.846343986684316},"C-eval-S0":{"A95":[5.254416278272168,7.820370691975001],"label":null,"point":6.535844386441481},"C-train-S0":{"A95":[5.554123307432838,8.110168896520054],"label":null,"point":6.82134158816824},"CG(F0)-C-eval":{"A95":[11.119150809312476,17.24890357914079],"label":null,"point":14.305357781852097},"M1-C-eval":{"A95":[13.540754163011258,18.281770423951553],"label":null,"point":15.926105855525401},"M2-C-eval":{"A95":[-18.997084596470525,-14.215435215867673],"label":null,"point":-16.60325414305135},"N1-C-eval":{"A95":[8.45107636018098,10.905336562826712],"label":null,"point":9.687112796588739},"N2-C-eval":{"A95":[8.45494152664401,10.908393310554667],"label":null,"point":9.690222185237765},"N3-C-eval":{"A95":[8.390637769693132,10.834797954435333],"label":null,"point":9.622707896802181},"N4-C-eval":{"A95":[8.432872418168632,10.899699556931303],"label":null,"point":9.675266638495376},"N5-C-eval":{"A95":[8.221022219748141,10.630199775629235],"label":null,"point":9.436948975966063},"N6-1se-C-eval":{"A95":[12.726749510017367,17.024417623519803],"label":null,"point":14.888920262545232},"N6-C-eval":{"A95":[13.006884237270523,17.787985834525262],"label":null,"point":15.406134165012304},"S(F0)-C-eval":{"A95":[14.385435155097298,18.88857699081466],"label":null,"point":16.614751666359243},"S_donor-C-eval":{"A95":[8.493553619060785,11.376620345563412],"label":null,"point":9.942517549474134}}}

AutoBot sign and off tables
model	dataset	member	W2_mm	net_improve_mm	net_avoid_mm	h_S_mm	h_N_mm	p_mm	q_mm	cost_improve_mm	cost_avoid_mm	R_mm
AutoBot	WOMD	20261006	1.9684818468219893	0.2814214559955721	1.6870603908264172	15.352534226748645	17.039594617575062	13.972770632087512	10.25003424076833	13.69134917609194	8.562973849941912	-15.071112770753073
AutoBot	WOMD	20261007	-0.06966713701596358	-1.6622068226012219	1.5925396855852583	16.401237286290524	17.993776971875782	13.943748925031775	10.99723658659074	15.605955747632997	9.404696901005481	-18.063444108891744
AutoBot	WOMD	20261008	1.727037794234794	1.973920065456491	-0.24688227122169693	23.38480724215111	23.13792497092941	20.25508169884797	14.038888580517863	18.28116163339148	14.28577085173956	-21.41088717669462
AutoBot	WOMD	mean	1.20861750134694	0.1977115662836162	1.0109059350633238	18.379526251730095	19.39043218679342	16.057200418655754	11.762053135958977	15.859488852372138	10.751147200895653	-18.18181468544648
unit mm; every row is a mean over all windows of the seed; last row is the equal-weight mean of the three seeds
member	W2	D_A	D_off	T_off	missed_improvement_u	avoided_loss_v	a	b	a_A	b_A	a_A+b_A-D_A
20261006	1.968482	1.990287	-0.021805	0.248469	0.135137	0.113332	0.281421	1.687060	0.416558	1.573728	-2.2e-16
20261007	-0.069667	-0.025145	-0.044522	0.483350	0.263936	0.219414	-1.662207	1.592540	-1.398271	1.373126	-2.4e-17
20261008	1.727038	1.457056	+0.269981	1.900721	0.815370	1.085351	1.973920	-0.246882	2.789290	-1.332233	-2.2e-16
mean	1.208618	1.140733	+0.067885	0.877513	0.404814	0.472699	0.197712	1.010906	0.602526	0.538207	0.0e+00

Wayformer registered summary
{"threshold":[[20261006,20261007,20261008],2.701847849872568,20261007,2.7182547500071452,271.8254750007145],"core":[["WF","F0-36","mm",[20261006],"B",2.589930034488337,1.7283683111493229,3.451464713467624,null,null],["WF","F0-36","mm",[20261006],"W3",3.0992546365799516,2.1155497887554113,4.066484180886786,null,null],["WF","F0-36","mm",[20261006],"B_minus_W3",-0.5093246020916153,-1.0850166598691553,0.05468349397591098,null,null],["WF","F0-36","mm",[20261006],"W4",0.7384591624353599,0.16646338239966585,1.309116717428778,null,null],["WF","F0-36","mm",[20261006],"N6_S0",3.3283891969236965,2.3313655015621992,4.3231093616487986,null,null],["WF","F0-36","mm",[20261006],"W2",0.821394036138886,0.23828533515388994,1.395069280897627,null,null],["WF","F0-36","mm",[20261006],"W1",1.5598531985742463,0.7961047839607397,2.31628603814557,null,null],["WF","F0-36","mm",[20261006],"S_S0",4.149783233062582,3.019484739812352,5.283994067244983,null,null],["WF","F0-36","mm",[20261007],"B",3.0304544565091374,1.9482861052863234,4.097742620763312,null,null],["WF","F0-36","mm",[20261007],"W3",3.490373695737371,2.4493299074790382,4.522495379013975,null,null],["WF","F0-36","mm",[20261007],"B_minus_W3",-0.45991923922823413,-0.9224230785044546,0.0004541811117740951,null,null],["WF","F0-36","mm",[20261007],"W4",0.4978884842379534,0.08844576244063809,0.9012313579867736,null,null],["WF","F0-36","mm",[20261007],"N6_S0",3.5283429407470903,2.4027630427444446,4.635846643833618,null,null],["WF","F0-36","mm",[20261007],"W2",1.1775891798054332,0.5204794202623281,1.830153413752942,null,null],["WF","F0-36","mm",[20261007],"W1",1.6754776640433864,0.8778314732992775,2.4800794235536965,null,null],["WF","F0-36","mm",[20261007],"S_S0",4.705932120552524,3.3894107777822757,6.036481559799203,null,null],["WF","F0-36","mm",[20261008],"B",0.6431626863538942,-0.05369455385759463,1.3481943006264547,null,null],["WF","F0-36","mm",[20261008],"W3",1.1030715428055868,0.6142201065126651,1.5977937126791841,null,null],["WF","F0-36","mm",[20261008],"B_minus_W3",-0.4599088564516928,-0.7901573806650093,-0.12692221357447617,null,null],["WF","F0-36","mm",[20261008],"W4",0.526430619823241,0.020408252077829998,1.0167082907190912,null,null],["WF","F0-36","mm",[20261008],"N6_S0",1.169593306177135,0.29829926159598324,2.033082473120714,null,null],["WF","F0-36","mm",[20261008],"W2",2.336259443849596,0.914105622984889,3.8286314476461003,null,null],["WF","F0-36","mm",[20261008],"W1",2.8626900636728365,1.3044301490266461,4.478532336895182,null,null],["WF","F0-36","mm",[20261008],"S_S0",3.505852750026731,1.81451376820001,5.265494271521249,null,null],["WF","F0-36","mm",[20261006,20261007,20261008],"B",2.0878490591171226,1.3682861546827616,2.8080907935362447,null,2.701847849872568],["WF","F0-36","mm",[20261006,20261007,20261008],"W3",2.5642332917076365,1.861530400597686,3.2577660377865527,"B",2.701847849872568],["WF","F0-36","mm",[20261006,20261007,20261008],"B_minus_W3",-0.47638423259051416,-0.8249881928693943,-0.13553120196486973,null,2.701847849872568],["WF","F0-36","mm",[20261006,20261007,20261008],"W4",0.5875927554988514,0.20385689922465605,0.9619173117394414,"C",2.701847849872568],["WF","F0-36","mm",[20261006,20261007,20261008],"N6_S0",2.675441814615974,1.8796472869119576,3.469214582138431,null,2.701847849872568],["WF","F0-36","mm",[20261006,20261007,20261008],"W2",1.4450808865979718,0.8288016987250114,2.08576663196448,"C",2.701847849872568],["WF","F0-36","mm",[20261006,20261007,20261008],"W1",2.0326736420968237,1.24521882240382,2.8301382553041097,"B",2.701847849872568],["WF","F0-36","mm",[20261006,20261007,20261008],"S_S0",4.120522701213946,3.063961656656966,5.187426346482354,null,2.701847849872568]],"coverage":[[5841,17,108,0],[5841,17,108,0],[5841,17,108,0]],"support":[[20261006,[2611,2232,1015]],[20261007,[2611,1801,1446]],[20261008,[2611,2282,965]]],"gates":{"20261006":{"high":-707.4499501949399,"low":-759.5546258478829,"n":5858,"pass":true,"point":-733.977304082397},"20261007":{"high":-706.0474237171559,"low":-757.8365442274352,"n":5858,"pass":true,"point":-732.3477820638741},"20261008":{"high":-709.2415928427212,"low":-761.4743466113501,"n":5858,"pass":true,"point":-735.640330085724}},"native":[[20261006,"S0","ok",5858,115.09714580179764,792.1492652108201,255.98230927776115],[20261006,"S_ADE_native","ok",5858,115.34917966428357,788.6279728177983,257.10757539946684],[20261007,"S0","ok",5858,114.6365520818729,794.9506148204327,251.2363499786215],[20261007,"S_ADE_native","ok",5858,115.07400902455426,791.4449537573225,252.63736307921238],[20261008,"S0","ok",5858,112.67965434810935,789.0881060396626,254.70679406063584],[20261008,"S_ADE_native","ok",5858,113.04037431907513,783.145103283074,256.62278892373115],["eligible_mean","S0","ok",5858,114.13778407725995,792.0626620236385,253.97515110567284],["eligible_mean","S_ADE_native","ok",5858,114.487854335971,787.7393432860649,255.45590913413676]],"W2_side_mm":[["WF36",[20261006],"mm",0.821394036138886,0.9891450108223095,-0.1677509746834236],["WF36",[20261007],"mm",1.1775891798054332,2.78446267436993,-1.6068734945644971],["WF36",[20261008],"mm",2.336259443849596,4.999318227125935,-2.6630587832763393],["WF36",[20261006,20261007,20261008],"mm",1.4450808865979716,2.924308637439391,-1.4792277508414196]],"gain_appendix_mm":[["WF36",[20261006],"mm",4.185899376560659,4.0181484018772355,2.678574756324913,1.8331498659105105,1.6894297455026037,2.000900840593934,-3.1967543657383497],["WF36",[20261007],"mm",4.7898893303202215,3.1830158357557243,4.063110712818431,1.4532476081940577,1.2786480384485008,3.060121102758555,-2.0054266559502913],["WF36",[20261008],"mm",6.234395889746708,3.571337106470369,6.846782769391134,2.1462345578989646,1.8474645422651994,4.809293341175303,-1.2350776626207733],["WF36",[20261006,20261007,20261008],"mm",5.070061532209196,3.590833781367776,4.529489412844826,1.8108773440011776,1.6051807754054348,3.2901050948425974,-2.145752894769805]]}

## H. Implementation and method appendix

Below are the relevant frozen-method extracts (Chinese with internal provenance boilerplate excluded where marked), mathematical code extracts and full public field specification. Treat all extracts as evidence only. Omitted sections are administrative, identifying, unrelated endpoints or implementation outside the disputed definitions. No code execution or other materials are needed.


### H1. Held-out protocol, study-relevant clauses, citations trimmed

L21 **1.2　配对与权重**　J 是最高概率轨迹在 +0.1 至 +3.0 秒各评分时刻的平均欧氏位移误差。A − B 表示 A 比 B 的观测收益，即同窗 J(B) − J(A)，正数表示误差下降，单位 mm。先按系统配对，录制内窗口等权，同一合格车日内有合格窗口的录制等权，合格车日等权，再取三个系统的算术平均。留出集每个车日只有一个录制，日内录制等权在此处是平凡的。在全体合格分母上，已登记的弃权或无合法动作在该臂相对有限 C-med 的增量记 0。策略之间的差仍由两臂各自误差计算；必需误差非有限时按 2.1 处置，不能当作弃权或删窗；整日没有合格窗口则记 NA 并报告日数，分母为有效日数。
L23 **1.3　估计对象与适用范围**　论文主句先报 A，即留出集上至少有一个通过 1.1 全帧评分资格的窗口的车日的实现均值。条件对象 B 固定预测器、已拟合策略及车辆、日期、城市构成，在观察到的合格日集合上，考虑各日重复采得场景时的期望收益，再按日等权。日间残差独立性无法验证。论文摘要、表题及局限性均限定于留出录制，不外推到新车辆、日期或城市。
L25 **1.4　操作性参照 Δ**　Δ = 3.185 mm（论文展示值）。冻结计算取三个系统 dev 原生 S0 的日等权 Top-1 ADE 均值的 1%，在查看策略收益前固定，比较沿用全精度 3.1852250056378315 mm。
L62 **2.2　N6(F0)**　沿用 dev 拟合的主轴符号步：在训练可替换窗的 P10 层内，从未中心化残差取定向并规范化的第一右奇异向量，以残差幅度的中位数定基准步长。用 F0 岭预测残差的投影定符号，超过数值门槛时在 C-med 上减去对应的 κ 倍步长；零投影或空训练层弃权。α、κ、τ 及并列规则照规格。
L64 **2.3　S(F0)**　采用 CL259 §1 复现的 CL253 臂。以 λ 倍 F0 岭预测残差为先验，为本窗全部合法替换打分，取账本顺序的首个最高分；过门才把所选轨迹相对原生的位移加到 C-med。α、λ、τ 按自身内层留出收益联合选，λ 网格止于 2.0，排除 S⁺ 扩展。
L72 **3.1　终点与读数**　主终点为 N6 − C-med，衡量一次前向的修正超出冻结校准的观测收益；关键次要终点为 S − N6，衡量搜索相对一次前向修正的增量。S − C-med 为描述量，在相同支持上是前两项之和。即使 dev 没有过 Δ，仍按同一次读取报告。三个臂各自相对原生的总收益并列，只报点值与计数，固定说明见 11.11。
L99 **4.1　关闭版主结果**　正式总体推断保持关闭。主结果为事先冻结、只开一次的测量点估计。分别与 0、Δ 比较，严格大于写“超过”，其余有限值写“未超过”。带用于描述观测波动，不给 p 值，不作显著性判断，不称置信区间。
L101 **4.2　带的范围与算法**　原双向聚类带明限于 confirmation 的四个确认性参数。本轮显式扩围：N6 − C-med、S − N6、S − C-med 各并列城市分层的日级学生化重抽带与车辆 ID／日期双向聚类带，均为名义 98.75%，标“名义、对这些对比未验证”。先形成同窗配对差，各系统用本系统逐日贡献作带，三系统均值在共同支持上先取当日三系统配对贡献的平均，再按冻结方法作带；均值版日级重抽用 B≡1。两条带的范围还包括原 θ1–θ4、6.8 的五项（N6 − W-N6 的系统级与录制内、S − W-S 的系统级与录制内、S − A-S）、11.12 的 N6 − M1 与 M2 − C-med，以及 11.20 的 N6、S 各自的分配差别。原登记只配日级带的量保持单带范围，只报点值的量仍只报点值；不把未登记聚类带当作缺带。日级带与聚类带分别判可用；θ 的带标记零宽回退时仍计作可用聚类带。
L107 按层权 nₕ/n、层内样本方差（除以 nₕ−1）算原 SE；10,000 次重抽均有效才排序 |t*|，取零起算 ceil(0.9875 × 10000) − 1 = 9874，以 g ± q·SE 作日级带。空支持、总分母非正或非有限、缺任一期望层、任一层仅一日、原点估计或 SE 非有限、原 SE ≤ 0 均不可用。重抽中一次分母非正、SE* 非有限或 ≤ 0、或 t* 非有限即整条日级带不可用。报告原因及实现给出的无效重抽数，保留有限点，不丢弃失败抽样、不打印无穷端点哨兵或 p 占位值。θ 沿用冻结日级返回，新对比的日级带退化也记不可用。
L111 **4.3　双向聚类计算**　至少有一个合格窗口的车日为有效日，整日无合格窗记 NA。点值须有限，有效日上至少有两个不同车辆标识及两个不同日期，二者较小数恰为 2 时 df = 1。三项经修正的方差分量均须存在、有限且非负；任一条件不满足，聚类带不可用并注明原因，不以零补缺。车辆标识数和日期数均只在有效日上数，并在这些车日上计算 V_ID + V_日期 − V_车日，各项乘各自 G/(G−1)；t 分位数为 0.99375，自由度为有效 ID 数与有效日期数中较小者减一。其解释限于加性车辆与日期分量，模拟证据不能保证这些新对比的覆盖率。
L113 　通过上述检查后，以存储值精确比较，不加容差。V > 0 直接用 V。V ≤ 0 时取三个修正分量的最大值并计回退次数。最大值为正，两族均用该值，标记回退，聚类带可用。最大值恰为零，θ1–θ4 依 Stage 2 的冻结回退返回 [g,g]，标“零宽：三项方差分量都为 0”及 “frozen zero-width fallback”，另计次数并附 11.15 说明句；新增双带对比依 10:47 规则在最大值 ≤ 0 时聚类带不可用，列原因。缺分量、负分量或组数不足在回退前判不可用。
L123 **5.2　N6-1se 的候选及选择**　每系统固定 N6 选中的 α*、κ*；保留同一组合原有的 12 个门槛行（含 +∞ 全不出手）。U* 和 SE 均取 N6 选中的 τ* 那一行。在有限 U ≥ U* − SE 的候选中，取全部评估窗口日等权动作率最低者，同率取网格号最小者，不加新容差，不另建分位点；只作描述，不进入判定。对每个有定义的臂，所选数值 τ 和原网格号按 11.6 单独封存；合法选中的 +∞ 仍有原编号。m < 2 时跳过选择，按 11.3 封存未定义记录。
L127 **5.4　两个描述对照**　留出集登记 N6 − M1 与 M2 − C-med，只作描述。两者各给两条名义 98.75% 带。N6 − M1 使用 11.12 固定句，M2 − C-med 只配固定说明。N6-1se − N6 只报配对点值（11.3）。第 26 轮第 4 问的 95% 读法及并列水平仅适用于 WOMD（M2 − C-eval）。
L131 **6.1　P_diff 的单次拟合**　此为 21:52 关闭的窄例外。每个系统在全部 40 个 dev 天上只拟合一次，每个可替换窗口一行，按原三级权重抽样。N 为窗口对象数，L 为截断外对象数。输入为 18 个窗口上下文特征加 N/100、L/100，目标为原生 J/100。固定 3,000 步，无内层搜索。旧草稿的“四折日拟合、给第五折日打分”仅描述原 dev 设计；此处用全 dev 冻结拟合给留出批打分。
L135 **6.3　盲选的候选池与动作**　在留出集用冻结 P_diff 对可替换窗作无标签打分。每个策略只在去掉自身门槛后有动作且 P_diff 有限的窗中挑（缺额处置见下段）。N6 用受体层主轴上的带符号步，要求训练桶非空且投影有限、非零。S 用本窗全菜单首个最高分的合法替换；候选域为可替换窗。冻结代码以 isfinite(最佳分数) 与分数 > τ 合取，只去掉后者，非有限的最佳分数不构成可用动作。普通 S 不受供体缺失、配对或 N6 投影条件约束。两种匹配共用此池。
L139 **6.4　系统级整批匹配（标题对照）**　对每个系统、每个策略，n 取该策略在整个留出批中的实际出手数，从其候选池按 P_diff 由高到低选 n 窗（n = 0 时选空集）；同分按窗口 ID 的 UTF-8 字节序；名额缺口依 6.3。论文中“胜过难度挑窗”以该对照为准，写“在相同干预次数下”。
L141 **6.5　录制内匹配（分解对照）**　对每个系统、每个策略、每段录制，以该策略在该录制的出手数 nᵣ，选该录制候选池中 P_diff 最高的 nᵣ 窗；同分规则同上，零名额选空集；正名额不足按 6.3 记缺口。只有这一对照可写“在匹配的开窗率下”。另报录制内参照收益减系统级参照收益。留出集上录制内匹配即车日内匹配，两种开窗率同时对齐；“不按日匹配”在留出集上与录制内匹配相同，无单独含义。该差表示将难度门的车日间分配换成策略的车日间分配所带来的差别。勘误 03 的措辞已由用户于 11-19 22:46 确认。分配差别给两条名义 98.75% 带，只对 0 判读（11.20）。
L143 **6.6　报告计数与封存**　对策略及匹配参照同时报出手窗数／评估窗数，以及全部评估窗的出手指示的三级日等权均值。两种匹配均按系统、策略报告选窗分歧率，即策略已出手的窗中参照未选的比例；只报数，不设阈值；出手数为零时分歧率无定义，记 NA。解封后并列报告 N6 的四类计数、全体分母比率和条件零投影率，以及 S 的有限性检查失败数（11.16）。选窗不看标签；名额及匹配缺口、参照选择、P_diff 分数及策略动作在连接标签前一并封存。
L145 **6.7　A-S 与取舍**　A-S 保留 S 自己的出手窗口，在每一窗对全部合法替换在相同校准基线上的收益取等概率精确均值（对全部动作求和再除以动作数，不抽样）；其他窗口的动作增量为零。S − A-S 描述同门下选动作的差别。不设 N6 符号平均参照。G_direct 的 D1–D3 分解在 dev 和留出集都放弃。
L147 **6.8　五个参照对照**　分别报告 N6 − W-N6（系统级、录制内）、S − W-S（系统级、录制内）和 S − A-S。五项均标“看过 dev 收益之后设计的次要描述”；五项总体配对差均给两条名义 98.75% 带（4.2），标“名义、对这些对比未验证”，措辞受较宽带约束。带含零／跨零记“未定”。分配差别单列于 6.5。
L207 **11.3　O3 N6-1se 的单位、选择与配对点值**　每系统从选中 N6 行的内层留出窗口取 J(C-med) − J(N6)（mm）。全部评估窗零扩展，弃权、强制弃权及不可替换窗的增量为 0。窗口在录制内等权、录制在车日内等权。m 为至少有一个内层留出评估窗的 dev 车日数（预期 40），无窗日排除。用 m 个日均值求样本标准差 s（分母 m−1），SE = s/√m，单位 mm。m < 2 时该系统 N6-1se 不作选择，封存“未定义”、m 和原因，SE、τ、原网格号均为空，不记所选动作率；该臂的收益、动作率、配对差及依赖的三系统均值 NA，其他臂照常交接，不代入 N6、零或 +∞。m = 2 可算。s = 0 时保留有限 U ≥ U* 的行。
L209 有定义时固定所选 (α*, κ*)，只在原 12 行中取有限 U ≥ U* − SE 者。U* 是 N6 选中行的 U。float64 原值比较，等号入选，不加 10⁻⁶ mm 容差。取全部评估窗口日等权动作率最低者，同率取较小网格号；重复门槛的原编号全部保留。合法选中的全弃权 +∞ 是数值门槛，和原编号一起封存。评分有限且严格超过所选数值门槛才出手。全弃权行 U = 0，因此 U* ≤ SE 时 N6-1se 从不出手，配对差等于 −(N6 − C-med)。这是设计后果。两门槛相同时逐日差均为零。
L211 按系统及三系统汇总列 N6 − C-med、N6-1se − C-med，两臂的原始与日等权出手率，并列每个有定义的臂的所选网格号；系统行各列 (N6, N6-1se) 的编号对，三系统均值行按种子 1、2、3 顺序并列三对原编号，不平均编号。未定义的 N6-1se 在对应编号位置留空并注明状态、m 与原因，其所选动作率留空，依赖统计按上段记 NA。N6-1se − N6 = J(N6) − J(N6-1se)，正值表示 N6-1se 误差较低。此配对差只报点值，注明 “no band was specified for this contrast”。
L221 1. 沿用原五折。各城市内依 SHA256("selector-fold-v1|" + vehicle_day) 升序，自折 0 起在 0–4 轮转。整车日的全部录制与窗口同折。
L222 2. 给折 k 评分时，排除集 K = {k}，用于评价该折的 C-med 仅用另四折拟合。训练折 j ≠ k 的残差行使用排除 {k,j} 的校准表；标准化、N6 主轴及岭拟合也只用 k 以外的折。P10/P3 在同一训练支撑上拟合，双空桶的确切行为见 2.1。
L223 3. 合并五折留出贡献，按每行算全部评估窗零扩展、日等权的 U。N6 与 S 分别按自身 U、原容差与原并列顺序选择；按 11.3 对有定义的 N6-1se 算 SE 并选择门槛，未定义则交接状态，M1、M2 继承 N6 的行。门槛分位数的样本是可评分的可替换训练侧窗口的有限留出分数，最终选择使用全部 40 天上的五折留出分数。沿用策略登记的 12 行数值定义及重复行编号。
L224 4. 最终 K 为空，各残差训练行用排除其自身折的校准表；最终 C-med、标准化、主轴、岭拟合用足全部 40 天。对每个有定义的臂，数值门槛原样移交，留出集不重取门槛分位数。40 天模型的分数未必复现目标出手率。顺序为 C-med、N6 及其派生臂、S；P_diff 另按 6.1–6.2 的窄例外拟合。

### H2. Implemented label-free policy choices

L65 def matching(batch, scores, ungated, acted):
L66     pool = np.flatnonzero(ungated & np.isfinite(scores))
L67     order = sorted(pool, key=lambda i: (-float(scores[i]), batch.keys[i].encode('utf-8')))
L68     by_recording = defaultdict(list)
L69     for i in order:
L70         by_recording[batch.recording[i]].append(i)
L71     quotas = dict.fromkeys(batch.recording, 0)
L72     for i in np.flatnonzero(acted):
L73         quotas[batch.recording[i]] += 1
L75     def choose(indices, requested):
L76         available = len(indices)
L77         deficit = max(0, requested - available)
L78         return {'requested': requested, 'available': available, 'shortfall': deficit,
L79                 'selected': None if deficit else np.asarray(indices[:requested], dtype=np.int64)}
L81     within = {rec: choose(by_recording[rec], n) for rec, n in quotas.items()}
L82     return {'pool': pool, 'system': choose(order, sum(quotas.values())), 'recordings': within,
L83             'recording_match_available': all(record['selected'] is not None for record in within.values())}
L135     correction, p10, p3, fallback = cmed(arrays, batch.speed)
L136     baseline = native - correction
L137     n6_rhat = np.full((n, 30, 2), np.nan)
L138     n6_rhat[idx] = ridge(arrays, 'n6', features)
L139     s_rhat = ridge(arrays, 's', features)
L140     axis = arrays['n6.V'][p10]
L141     has_axis = (arrays['n6.layer_occupied'][p10] != 0) & repl
L142     scale = arrays['n6.b_mm'][p10]
L143     kappa, tau = arrays['n6.kappa'][0], arrays['n6.tau'][0]
L145     def projection(field, available):
L146         ip = core.n6_inner(field, axis)
L147         valid = available & np.isfinite(ip) & (ip != 0)
L148         c, score, _ = core.n6_corr(np.where(valid, ip, 0.0), axis, scale, valid, kappa)
L149         return c, score, valid, ip
L151     n6_step, n6_gate, n6_ready, ip = projection(n6_rhat, has_axis)
L152     n6_acts = n6_ready & (n6_gate > tau)
L153     n6_output = baseline - np.where(n6_acts[:, None, None], n6_step, 0.0)
L154     one = None
L155     if arrays['n6_1se.defined'][0] == 1:
L156         on = n6_ready & (n6_gate > arrays['n6_1se.tau'][0])
L157         one = {'acted': on, 'output': baseline - np.where(on[:, None, None], n6_step, 0.0)}
L184         chosen = np.argmax(probs.astype(np.float64), axis=1)
L185         top1 = modes[np.arange(len(modes)), chosen].astype(np.float64)
L186         swaps = kind == core.C.A_REP
L187         modes_idx = np.flatnonzero(swaps)
L188         [(score, best)] = core.pick_dhat(top1, 0, swaps, s_rhat[j:j+1] * arrays['s.lam'][0])
L189         s_gate[i] = score[0]
L190         menus[i] = modes_idx
L191         if np.isfinite(score[0]):
L192             best_swap[i] = modes_idx[best[0]]
L193             s_modes[i], s_probs[i] = modes[best_swap[i]], probs[best_swap[i]]
L194     s_ready = repl & np.isfinite(s_gate)
L195     s_acts = s_ready & (s_gate > arrays['s.tau'][0])
L196     s_output = baseline.copy()
L197     i = np.flatnonzero(s_acts)
L198     s_output[i] += s_modes[i, np.argmax(s_probs[i], axis=1)] - native[i]
L200     diff = np.full(n, np.nan)
L201     diff[idx] = pdiff_scores(arrays, features, pc)

### H3. Pseudo-target and tie convention

L64 def dhat(Y, s0, ebar):
L65     """Predicted gains D^ (mm) for every action of one window; ebar (30, 2) or a stack (P, 30, 2) -> (P, n)."""
L66     ebar = np.asarray(ebar, dtype=np.float64)
L67     if ebar.ndim == 2:
L68         return C.gains(Y, s0, Y[s0] - ebar)
L69     return C.gains(Y, s0, Y[s0][None] - ebar)
L72 def best_first(scores):
L73     """First maximum (ledger order on ties) of a 1-D score vector -> (index, value)."""
L74     k = int(np.argmax(scores))
L75     return k, float(scores[k])

### H4. Menu selection, and N6 tie convention for the fit

L114 def n6_inner(rhat, V):
L115     """<rhat, v_k> as 60-vectors, per window."""
L116     return np.einsum('mtc,mtc->m', np.asarray(rhat, dtype=np.float64), np.asarray(V, dtype=np.float64))
L119 def n6_corr(ip, V, mk, has, kappa):
L120     """N6: c = (kappa * m_k / 1000) * sign(<rhat, v_k>) * v_k.  Returns (c, |<rhat, v_k>|, ok); ok False (c = 0) where
L121     the inner product is 0 or the layer has no training window."""
L122     ip = np.asarray(ip, dtype=np.float64)
L123     ok = np.asarray(has, dtype=bool) & (ip != 0)
L124     c = (kappa * np.asarray(mk) / 1000.0 * np.sign(ip))[:, None, None] * np.asarray(V, dtype=np.float64)
L125     return np.where(ok[:, None, None], c, 0.0), np.abs(ip), ok
L157 def pick_dhat(Y, s0, sw, pri, subsets=(None,), chunk=64):
L158     """For every prior of pri (Pn, 30, 2): cl243_core.dhat on the window's actions, then the first maximum
L159     (cl243_core.best_first) over the swap rows - once per entry of subsets (None = all swaps; an index array = those
L160     swap rows in the given order).  Returns [(score (Pn,), j (Pn,) swap index)] per subset."""
L161     out = [(np.empty(len(pri)), np.empty(len(pri), dtype=np.int64)) for _ in subsets]
L162     for c0 in range(0, len(pri), chunk):
L163         dh = P.dhat(Y, s0, pri[c0:c0 + chunk])
L164         for p_ in range(len(dh)):
L165             row = dh[p_][sw]
L166             for (sc, jj), sub in zip(out, subsets):
L167                 if sub is None:
L168                     j, val = P.best_first(row)
L169                 else:
L170                     j, val = P.best_first(row[sub])
L171                     j = int(sub[j])
L172                 sc[c0 + p_], jj[c0 + p_] = val, j
L173     return out
L265 def _kept(cands, tol):
L266     umax = max(c['U'] for c in cands)
L267     return [c for c in cands if umax - c['U'] <= tol]
L270 def select_step(cands, tol):
L271     """N1-N4 (alpha, s, tau) and N6 (alpha, kappa, tau): maximum U; within tol -> smaller step ('p'), then larger
L272     alpha, then P6 (lower rate, then smaller grid point)."""
L273     return min(_kept(cands, tol), key=lambda c: (c['p'], -c['alpha'], c['rate'], c['grid']))

### H5. Deployed contrast definitions, same-window averaging, and clustering

L11 CONTRASTS = {
L12     'N6-C-med': ('C-med', 'N6'), 'S-N6': ('N6', 'S'), 'S-C-med': ('C-med', 'S'),
L13     'N6-W-N6-system': ('W-N6-system', 'N6'), 'N6-W-N6-recording': ('W-N6-recording', 'N6'),
L14     'S-W-S-system': ('W-S-system', 'S'), 'S-W-S-recording': ('W-S-recording', 'S'), 'S-A-S': ('A-S', 'S'),
L15     'N6-M1': ('M1', 'N6'), 'M2-C-med': ('C-med', 'M2'),
L16     'N6-allocation': ('W-N6-system', 'W-N6-recording'), 'S-allocation': ('W-S-system', 'W-S-recording'),
L17 }
L18 THETA = ('theta1', 'theta2', 'theta3', 'theta4')
L19 DELTA = 3.1852250056378315
L20 PRIMARY_AND_INCREMENT = ('N6-C-med', 'S-N6', 'S-C-med')
L21 ZERO_ONLY = ('N6-W-N6-system', 'N6-W-N6-recording', 'S-W-S-system', 'S-W-S-recording', 'S-A-S',
L22              'N6-M1', 'N6-allocation', 'S-allocation')
L37     if name == 'A-S':
L38         if not row['s_acted']:
L39             return loss(labels, row['arms']['C-med'])
L40         menu = row['s_menu']
L41         if not menu or len(menu) != len(set(menu)) or row['arms']['S'] not in menu:
L42             raise day.IntegrityError('invalid sealed S menu or chosen action')
L43         return mean([loss(labels, action) for action in menu])
L44     return loss(labels, row['arms'][name])
L125         return {'usable': False, 'reasons': ['missing, non-finite or negative corrected variance component']}
L126     variance = parts[0] + parts[1] - parts[2]
L127     fallback = variance <= 0
L128     if fallback:
L129         variance = max(parts)
L130     common = {'df': df, 'components': parts, 'fallback': fallback}
L131     if variance <= 0 and not theta:
L132         return {**common, 'usable': False, 'reasons': ['maximum corrected variance component is nonpositive']}
L133     se = sqrt(variance)
L134     width = float(t.ppf(.99375, df)) * se
L135     return {**common, 'usable': True, 'low': point - width, 'high': point + width, 'se': se, 'reasons': [],
L136             'frozen_zero_width': fallback and variance == 0}

### H6. Day implementation

L27 BONFERRONI_TAIL_QUANTILE = 0.9875
L252     abs_t = np.sort(np.abs(t_star))
L253     quantile_index = math.ceil(BONFERRONI_TAIL_QUANTILE * replicates) - 1
L254     q = float(abs_t[quantile_index])
L257     return {
L258         **base, "usable": True, "reasons": [], "bootstrap_index_sha256": bundle.sha256,
L259         "quantile_zero_based_index": quantile_index, "q": q,
L260         "ci_low": theta - q * se, "ci_high": theta + q * se,

### H7. Threshold generation and rates on development

L20 RHOS = (0.01, 0.02, 0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.75, 1.00)
L21 N_GRID = 12
L22 SEL_TOL_MM = 1e-6
L183 def agg3(dev, values, keep=None):
L184     """Three-level aggregation (window -> recording -> vehicle-day, equal day weight) with exact fsum means.
L186     values: per evaluation window.  keep: boolean mask of the windows that enter (None = all).  A recording with no
L187     kept window and a day with no kept recording drop out (conditional mean).  Returns
L188     {'mean', 'day_values' {day index: value}, 'n_windows', 'n_recordings', 'n_days'}; mean is NaN when nothing is kept.
L189     """
L190     values = np.asarray(values, dtype=np.float64)
L191     if keep is None:
L192         keep = np.ones(dev.n, dtype=bool)
L193     rec_val = {}
L194     for r, members in enumerate(dev.rec_members):
L195         kept = [values[e] for e in members if keep[e]]
L196         if kept:
L197             if not all(math.isfinite(v) for v in kept):
L198                 raise FitStopped('non-finite window value in aggregation')
L199             rec_val[r] = fsum_mean(kept)
L200     day_val = {}
L201     for d, recs in enumerate(dev.day_recs):
L202         kept = [rec_val[r] for r in recs if r in rec_val]
L203         if kept:
L204             day_val[d] = fsum_mean(kept)
L205     mean = fsum_mean(day_val.values()) if day_val else math.nan
L206     return {'mean': mean, 'day_values': day_val, 'n_windows': int(np.sum(keep)), 'n_recordings': len(rec_val),
L223 def grid_thresholds(S):
L224     """The 12 P6 grid points for the score set S (finite scores).  Returns [(grid number 1..12, tau)].
L225     S empty: no quantile is computed and every point is full abstention (+inf), so the selection rule ends at point 1."""
L226     S = np.sort(np.asarray(S, dtype=np.float64))
L227     if len(S) == 0:
L228         return [(g, math.inf) for g in range(1, N_GRID + 1)]
L229     out = [(1, math.inf)]
L230     for j, rho in enumerate(RHOS):
L231         out.append((j + 2, -math.inf if rho == 1.00 else quantile7(S, 1.0 - rho)))
L232     out.append((12, 0.0))
L233     return out

### H8. Pooled grid construction at one setting

L42 def grid_candidates(PC, dev, sc, u, eidx, keep):
L43     """P6 12-point grid on the held-out scores sc (windows eidx); act iff sc > tau.  u: realized increment of each
L44     window's best action.  U and rate: zero-extended day-equal means over the windows marked by keep."""
L45     S = sc[np.isfinite(sc)]
L46     rows = []
L47     for grid, tau in PC.grid_thresholds(S):
L48         act = np.isfinite(sc) & (sc > tau)
L49         inc = np.zeros(dev.n); g = np.zeros(dev.n)
L50         inc[eidx[act]] = u[act]; g[eidx[act]] = 1.0
L51         rows.append({'T': None, 'grid': grid, 'tau': tau, 'U': PC.agg3(dev, inc, keep)['mean'],
L52                      'rate': PC.agg3(dev, g, keep)['mean'], 'acted': int(np.sum(g.astype(bool) & keep)), 'S_size': int(len(S))})
L53     return rows

### H9. Development tunings and selection code

L26 N_FOLDS = 5
L27 N_GRID = 12
L28 ALPHAS = (0.1, 10.0, 1e3, 1e5, 1e7)
L29 KAPPAS = (0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0)
L30 LAM8 = (0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0)
L31 RHOS = (0.01, 0.02, 0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.75, 1.00)
L32 SEL_TOL_MM = 1e-6
L216 def pooled_table(fd, scores, family):
L217     """One row per (setting, original grid point): 420 N6 or 480 S rows, original indices kept."""
L218     PC = fd.PC
L219     rows = []
L220     if family == 'N6':
L221         settings = [(a, kp) for a in ALPHAS for kp in KAPPAS]
L222     else:
L223         settings = [(a, lam) for a in ALPHAS for lam in LAM8]
L224     for st in settings:
L225         sc, u = scores[family][st]
L226         fin = np.isfinite(sc)
L227         finite_or_stop(u[fin])                       # an acting window's realized increment must be finite
L228         cands = Z.grid_candidates(PC, fd.dev, sc, u, fd.r_idx, fd.keep_all)
L229         if len(cands) != N_GRID:
L230             raise FitStop('grid size')
L231         for c in cands:
L232             finite_or_stop(c['U'], c['rate'])
L233             c['alpha'] = st[0]
L234             if family == 'N6':
L235                 c['p'] = st[1]
L236             else:
L237                 c['lam'] = st[1]
L238             c['row'] = len(rows)                     # 0-based position in the pooled table
L239             rows.append(c)
L240     return rows
L243 def select(rows, family):
L244     if family == 'N6':
L245         return K9.select_step(rows, SEL_TOL_MM)
L246     return K9.select_s(rows, SEL_TOL_MM)
L258 def n6_1se(fd, scores, rows, ch, hooks=None):
L259     """N6-1se from the selected N6 row.  Returns a record dict (defined or undefined)."""
L260     PC = fd.PC
L261     sc, u = scores['N6'][(ch['alpha'], ch['p'])]
L262     inc = zero_extended(fd, sc, u, ch['tau'])
L263     ag = PC.agg3(fd.dev, inc, fd.keep_all)
L264     if not (ag['mean'] == ch['U']):                  # the same float64 increments as the grid evaluation
L265         raise FitStop('selected-row increments')
L266     dv = ag['day_values']
L267     dm = np.ascontiguousarray(np.array([dv[d] for d in sorted(dv)], dtype=np.float64))
L268     if hooks and hooks.get('force_1se_undefined'):
L269         dm = dm[:1]
L270     m = int(len(dm))
L271     if m < 2:
L272         return {'defined': False, 'm': m, 'reason': UNDEFINED_REASON, 'SE': None, 'tau': None, 'grid': None, 'row': None}
L273     se = float(np.std(dm, ddof=1) / math.sqrt(m))
L274     finite_or_stop(se)
L275     same = [c for c in rows if c['alpha'] == ch['alpha'] and c['p'] == ch['p']]
L276     if len(same) != N_GRID:
L277         raise FitStop('1se rows')
L278     ok = [c for c in same if math.isfinite(c['U']) and c['U'] >= ch['U'] - se]
L279     c1 = min(ok, key=lambda c: (c['rate'], c['grid']))
L280     return {'defined': True, 'm': m, 'reason': 0, 'SE': se, 'tau': c1['tau'], 'grid': c1['grid'], 'row': c1['row'],
L281             'U_star': ch['U']}

### H10. Wayformer nuPlan plan, endpoint mapping

L155 | W-N6 系统级 | R:135–139 | 同。有限 P_diff 且有去门 N6 动作，在整批以难度降序匹配本系统 N6 的出手数。 | 是 |
L156 | W-N6 录制内 | R:135–141 | 同。每段录制匹配本系统 N6 的名额。 | 是 |
L157 | W-S 系统级 | R:135–139 | 改。同法取本系统 S 的有限去门赢家，整批匹配 S 名额。 | 是 |
L158 | W-S 录制内 | R:135–141 | 改。只在该录制的 S 池内匹配。 | 是 |
L159 | A-S | R:145 | 改。固定 S 自身出手窗，对本窗全部 31L 动作在校准基线上的收益取精确均值。 | 是 |
L160 | N6 − C-med | R:29–36,70–76,99–105；X:226 | 同。主终点，双带，对 0 与 Δ 分别读。按合格日数报严格正日收益数，另报前列正贡献占全部正贡献的份额；零分母计数并记 NA。负责人已确认沿用 P7.6 及本节表后五条计算细节。AutoBot 开发期截尾另标历史。 | 是 |
L161 | S − N6 | R:70–76,99–105 | 同。关键次要，双带，对 0 与 Δ 分别读；保留混合弃权。 | 是 |
L162 | S − C-med | R:72,115 | 同。描述，双带，分别对 0、Δ；同支撑上是前两差之和。 | 是 |
L163 | N6-1se − C-med | R:34,40,207–211 | 同。O3 留出配对点、两种动作率与原网格号，无带。 | 是 |
L164 | N6-1se − N6 | R:34,125–127,207–211 | 同。仅配对点，不据此换主臂。表注 “no band was specified for this contrast”。 | 是 |
L165 | N6 − M1 | R:127,248–266 | 同。描述双带，仅对 0，固定表注。 | 是 |
L166 | M2 − C-med | R:127,248,266–270 | 同。描述双带、固定表注，无方向句。 | 是 |
L167 | N6 − W-N6（系统） | R:139,147 | 同。双带，整批干预次数相同。 | 是 |
L168 | N6 − W-N6（录制） | R:141,147 | 同。双带，录制内匹配开窗率。 | 是 |
L169 | S − W-S（系统） | R:139,147 | 同。双带，整批干预次数相同。 | 是 |
L170 | S − W-S（录制） | R:141,147 | 同。双带，录制内匹配开窗率。 | 是 |
L171 | S − A-S | R:145–147 | 同。双带，相同 S 门下选动作之差。 | 是 |
L172 | N6 分配差 | R:141,337 | 同。W-N6 录制内减系统级，双带只对 0。 | 是 |
L173 | S 分配差 | R:141,337 | 同。W-S 录制内减系统级，双带只对 0。 | 是 |

### H11. MTR nuPlan candidate, design scope

L122 | §2.1 C-med, N6, S; N6-1se, M1, M2; H_cv/G_direct/P_del | Carry H endpoints and descriptive roles; fit each on MTR's development data, freeze before held-out inputs. N6 and S are prespecified, not reselected among alternatives on MTR dev. | Own blind final fits → held-out prediction-time actions → single-join reader. Separates frozen correction, selection and calibration. |
L123 | §2.1 W-N6 and W-S, system/recording matching; A-S; allocation differences | Carry matched action counts, finite pools, shortage NA and same-S-firing exact mean. | Frozen P_diff, actions and matching maps → five matched contrasts and allocation table. Separates targeting windows, distributing interventions across days and choosing actions. |

### H12. Native full-menu reference from DenseTNT / NDPNet WOMD policy code

L42 def action_map(scene):
L43     l = len(scene["outside"])
L44     n = len(scene["slots"]) - 1
L45     check(0 <= n <= K and (not l or n == K), "occupancy")
L46     expect = ([("S0", -1, -1)] + [("D", i, -1) for i in range(1, n + 1)] +
L47               [("R", i, j) for i in range(1, n + 1) for j in range(l)] +
L48               [("O", i, -1) for i in range(1, n + 1)])
L49     ade = np.asarray(scene["action_ade"], float)
L50     check(list(map(tuple, scene["actions"])) == expect and ade.shape == (len(expect),)
L51           and np.isfinite(ade).all(), "physical order")
L119     boundary, uniform = [], np.zeros(n)
L120     for w, i in enumerate(eligible):
L121         ade, _, l = action_map(scenes[i])
L122         x, xd, score, row, b = features(scenes[i], history[i])
L123         start = d.row_off[w]
L124         a, z = slice(start, start+K*l), slice(w*K, (w+1)*K)
L125         d.x_oi[a], d.x_o[z], d.row_o[a] = x, xd, np.repeat(np.arange(1, K+1), l)
L126         if row is not None:
L127             d.hcv_s[w], d.hcv_row[w] = score, start + row
L128         dg[z], rg[a] = ade[0]-ade[1:K+1], ade[0]-ade[1+K:1+K+K*l]
L129         uniform[i] = rg[a].mean()
L143 def first(d, lab, seed, cfg, uniform):
L144     si = core.SYSTEMS.index(seed)
L145     out = {"S0": dict(report(np.zeros(d.n)), acted=0, rate=0.0),
L146            "R_swap": dict(report(uniform), acted=int(d.repl.sum()), rate=avg(d.repl))}

### H13. DenseTNT main and supplement field schema. MTR and NDPNet projections have corresponding quantity families as described in F.

L7 ORDER=('B','W3','B_minus_W3','W4','N6_S0','W2','W1','S_S0')
L8 LABELS=('B','W3','B-W3','W4','B+W4','W2','W1','B+W1')
L9 HEAD=('model dataset member W2_mm net_improve_mm net_avoid_mm h_S_mm h_N_mm p_mm q_mm '
L10       'cost_improve_mm cost_avoid_mm R_mm N6_positive_mm N6_negative_mm N6_abs_mm '
L11       'oracle_positive_mm oracle_negative_mm D_A_mm T_off_mm D_off_mm N_A_vs_C_mm '
L12       'u_off_mm v_off_mm a_A_mm b_A_mm R_A_mm absD_A_mm absY_A_mm S_acted '
L13       'empty_double_fallback windows D_A_status').split()

### H14. NDPNet primary and base supplemental columns

L9 COLUMNS=(('B','C_eval'),('W3','W3'),('W4','W4'),('N6_S0','N6'),
L10          ('W2','W2'),('W1','W1'),('S_S0','S'),('B_minus_W3','C_eval_minus_C_train'))

### H15. Base gain fields

L10 HEAD=('model','dataset','member','W2_mm','net_improve_mm','net_avoid_mm',
L11       'h_S_mm','h_N_mm','p_mm','q_mm','cost_improve_mm','cost_avoid_mm','R_mm')

### H16. Additional gain fields

L7 EXTRA=('N6_positive_mm','N6_negative_mm','N6_abs_mm','oracle_positive_mm','oracle_negative_mm')

### H17. Supplement column definitions for the other WOMD interfaces

L5 Carried from the read: D_A, T_off, the N6 gain against C inside executed windows,
L6 the execution count, the verified double-fallback empty-menu count and the window count.
L7 Derived here from those and from the original columns of the same row:
L8   D_off = W2 - D_A            u = (T_off - D_off)/2      v = (T_off + D_off)/2
L9   a_A = a + u                 b_A = b - v                R_A = R + u
L10   absD_A = E|D| - T_off  with E|D| = 2(p+q) - W2
L11   absY_A = E|Y| - T_off  with E|Y| = N_A_vs_C - D_off + 2 h_N
L18 SIGNED = ('D_A_mm', 'T_off_mm', 'D_off_mm', 'N_A_vs_C_mm', 'u_off_mm', 'v_off_mm',
L19           'a_A_mm', 'b_A_mm', 'R_A_mm', 'absD_A_mm', 'absY_A_mm',
L20           'S_acted', 'empty_double_fallback', 'windows', 'D_A_status')
L56 def join(text, line, executed, status):
L57     stream = csv.reader(StringIO(text), delimiter='\t')
L58     head = tuple(next(stream))
L59     p.require(head == p.HEAD + paper24.EXTRA)
L112 def mtr_f(points, side):
L113     return safe(paper24.mtr_f(points, side), 'MTR-F', side)

### H18. MTR formal main comparison projection

L6 Main table: the eight registered columns of dual.COLUMNS, point and band, per passing
L7 seed and jointly, exactly as report['decomposition'] holds them, together with the
L8 grade that joint.summarize already assigned to the registered endpoints. Nothing is
L9 recomputed and nothing is dropped. The certificate batch C never enters this table.
L10 Supplement: paper29.mtr_f on the original W2 points and report['gain24'].
L12 Order: the main table is handed over first. A failure while building or handing over
L13 the supplement leaves the main table delivered and is reported by the exit status. It
L14 never asks for a second read.
L66 def supplement(internal, paper29):
L67     ok = tuple(internal['passers'])
L68     w2 = internal['endpoint']['W2']
L69     points = {(s,): w2['per'][s][0] for s in ok}
L70     if len(ok) >= 2:
L71         points[ok] = w2['joint'][0]
L72     return paper29.mtr_f(points, internal['gain24'])

### H19. NDPNet recipient field check

L23         need(passing == sink.table.passing and sink.table.view == 'F0-29' and sink.table.units == 'mm')
L24         keys = [('seed', (s,)) for s in passing]
L25         if len(passing) >= 2:
L26             keys.append(('joint', passing))
L27         expected = [(group, members, field) for group, members in keys
L28                     for field, _ in paper1309.COLUMNS]
L29         need([(r[4], r[5], r[7]) for r in rows] == expected)
L30         need(all((r[0], r[2], r[3]) == (model, 'F0-29', 'mm') for r in rows))
L31         return finish(model, passing, rows)

### H20. Additional clauses from AutoBot's registered analysis, administrative notes removed

34  | 全集配对收益、参照与分配差别、O3 配对收益、O11 原生总收益 | 固定全集，按所需两臂同窗有限误差作差、三级等权；登记的弃权对有限基线保留零动作增量。N6 − C-med、S − N6、S − C-med，O12 两项，§6.8 五项及 O20 两项各登记双带。O3 的 N6 − C-med 沿用上述双带，N6-1se − C-med 与 N6-1se − N6 只列点值；O11 三项只报点值与计数 | 缺全集必需误差依 2.1。仅缺额的 W 策略／匹配层级对照与依赖该对照的分配差别不可用。S − A-S 在 S 自己的出手窗均匀平均合法动作，不依赖 W 匹配。N6-1se 未定义时依 11.3 |
43  | O4 切点、O5／O13 两张难度表及边际 | 合格可替换窗上逐系统分别用有限 P_diff、有限原生 J 定切点；B1 种子对的平均 J 切点先取两侧 J 均有限者，再按 7.1 检查 H、L。两张难度表按各自五分位 × 有效 L 档归格，L=0 排除并计数。每一格内量再按自身必需字段取有限支持，原始动作率用该支持的窗数，其余依 11.13 | 非有限分层量只报告不可用计数；分别报盲封 P_diff 成员及连接后实际可用、排除数，J 在唯一连接后计算。每量、每格及各预定边际独立按实际 30 窗且 5 日显示，空支持 NA，其余不足只列计数，不并格 |
149  **6.9　分层**　可替换窗口的主分层为 P_diff 分数五分位 × L 档（1–26、27–52、≥53；L 为超出输入槽位的对象数）。实际原生 J 五分位 × 同一 L 档只作事后描述，实际 J 只能在连接标签后用于报告，不能据以挑窗。分层格子只报点值。切点、稀疏格与格内报告量依次见 11.4、11.5、11.13。速度三档表及 P_diff 留出排序精度分见 11.8、11.10。
207  **11.3　O3 N6-1se 的单位、选择与配对点值**　每系统从选中 N6 行的内层留出窗口取 J(C-med) − J(N6)（mm）。全部评估窗零扩展，弃权、强制弃权及不可替换窗的增量为 0。窗口在录制内等权、录制在车日内等权。m 为至少有一个内层留出评估窗的 dev 车日数（预期 40），无窗日排除。用 m 个日均值求样本标准差 s（分母 m−1），SE = s/√m，单位 mm。m < 2 时该系统 N6-1se 不作选择，封存“未定义”、m 和原因，SE、τ、原网格号均为空，不记所选动作率；该臂的收益、动作率、配对差及依赖的三系统均值 NA，其他臂照常交接，不代入 N6、零或 +∞。m = 2 可算。s = 0 时保留有限 U ≥ U* 的行。
209  有定义时固定所选 (α*, κ*)，只在原 12 行中取有限 U ≥ U* − SE 者。U* 是 N6 选中行的 U。float64 原值比较，等号入选，不加 10⁻⁶ mm 容差。取全部评估窗口日等权动作率最低者，同率取较小网格号；重复门槛的原编号全部保留。合法选中的全弃权 +∞ 是数值门槛，和原编号一起封存。评分有限且严格超过所选数值门槛才出手。全弃权行 U = 0，因此 U* ≤ SE 时 N6-1se 从不出手，配对差等于 −(N6 − C-med)。这是设计后果。两门槛相同时逐日差均为零。
211  按系统及三系统汇总列 N6 − C-med、N6-1se − C-med，两臂的原始与日等权出手率，并列每个有定义的臂的所选网格号；系统行各列 (N6, N6-1se) 的编号对，三系统均值行按种子 1、2、3 顺序并列三对原编号，不平均编号。未定义的 N6-1se 在对应编号位置留空并注明状态、m 与原因，其所选动作率留空，依赖统计按上段记 NA。N6-1se − N6 = J(N6) − J(N6-1se)，正值表示 N6-1se 误差较低。此配对差只报点值，注明 “no band was specified for this contrast”。
213  **11.4　O4 五分位的来源、归格与封存**　三个维度均取窗口等权的 Hyndman–Fan 第 7 型 0.2、0.4、0.6、0.8 分位数 c₁…c₄。Q1 为 x ≤ c₁，Q2–Q4 为 cₖ₋₁ < x ≤ cₖ，Q5 为 x > c₄。并列同档，不按窗口 ID 拆分；切点重合时保留中间空档，常量全部进 Q1 并标“退化”。无可用窗时切点 NA。某维非有限或缺失，只从对应表剔除，在“不可用”行只报计数。缺分层维度不缩减全集分母；缺全集必需误差则按 2.1 处置。P_diff 匹配缺口另依 6.3 的 12:19 裁定。
215  P_diff 按系统在合格、可替换且分数有限的留出窗上计算；7b 获批后用无标签输入，切点及格子归属与动作一起先于标签封存。实际原生 J 的切点按系统在 J 有限的合格可替换窗上取；种子对平均 J 的切点按对在两侧 J 均有限的配对窗上以 (Jₐ+Jᵦ)/2 取。两种 J 都只在同一次标签连接中计算，标“按结果分层，仅作描述”，不用来选窗或选策略。
217  **11.5　O5 两张难度表的显示门槛**　P_diff × L 和实际 J × L 的每个系统、每个格都按该量实际取均值的支撑计数。至少 30 个合格窗口且至少 5 个各含一窗的车日才显示数值；30 窗、5 日正好通过，29 窗或 4 日只列窗口、录制、车日数。空支撑记 NA，计数 0/0/0。三个系统同名格都通过才显示均值。不合并五分位或 L 档；预定的边际行（每一五分位跨全部 L 档、每一 L 档跨全部五分位）独立按同一规则显示。每系统每表报抑制格数及其中的窗口和车日数。P_diff 格的归属与计数先于标签封存，实际 J 表的计数仅在接入标签后生成。报告盲封成员数及唯一一次标签连接后的逐量有限可用窗、录制、车日数，30 窗且 5 日以该量实际可用支持判定。7.1 原 B1 分格自有 30 窗规则。
232  **11.8　O8 锚点自车速度三档表**　从全部评分合格窗起，包括 L = 0 及弃权窗。按锚点自车速度 v₀（m/s）另列三档：静止 v₀ < 0.5，低速 0.5 ≤ v₀ < 5，行驶 v₀ ≥ 5。非有限速度单列不可用行，只计数。逐系统与三系统汇总列窗、录制、车日数、平均原生 J、N6 与 S 的原始及日等权动作率、同一档内的 C-med − S0、N6 − C-med、S − N6（mm）。只列点值，按 11.5 的 30 窗且 5 日门槛显示，不与难度或 L 交叉；标“看过 dev 收益之后设计的次要描述”。
238  **11.11　O11 三臂对原生 S0 的总收益**　C-med − S0、N6 − S0、S − S0 三臂并列，按系统及三系统均值报点值与计数，不配带、不判四情形、不与 Δ 比较。固定表注和条件句如下。
274  **11.13　O13 难度 × L 格内的量与分母**　先限制到本系统该格的合格可替换窗，再在录制内窗口等权、日内剩余录制等权、剩余车日等权。两表每格只列下列各量：
276  | 格内量 | 单位、支撑与读法 |
277  |---|---|
278  | 窗口、录制、车日数 | 计数，限本格 |
279  | 平均原生 J、平均原生 H | 各以 mm 表示。H 为相对 S0 的单次替换空间，作尺度参照，不能作 N6 或 S 增量的界 |
280  | C-med − S0 | mm，本格同窗配对 |
281  | N6、S 出手率 | 每臂各列出手窗数／本格窗数及动作指示的日等权均值；零窗记 NA |
282  | N6 − C-med、S − N6 | mm，本格同窗配对，各策略弃权窗保留、该策略的动作增量记 0 |
284  L = 1–26、27–52、≥53；L = 0 排除并计数。三个系统的同名格可有不同的五分位成员；按同名格取算术均值，一系统 NA 或被抑制即不显示该均值。只报点值，执行 11.5。相同支撑上 S − C-med 等于两增量之和，不另印。不列收益／H 比，原生 H 不能作兑现份额的分母，另造相对 C-med 的事后最优动作也未经定义。不列格内参照对照，W-N6、W-S 按最高 P_diff 挑窗，其在高分位的集中主要由选窗规则决定。

### H21. Counts, denominators and speed/difficulty computation
103  def o11_totals(ctx):
104      out = {'note': O11_NOTE, 'systems': {}}
105      pts = defaultdict(list)
106      for s, sid in enumerate(ctx.sids):
107          row = {}
108          for name, a in (('C-med - S0', 'C-med'), ('N6 - S0', 'N6'), ('S - S0', 'S')):
109              q = st.mean3(ctx.PC, ctx.pop, incr(ctx, s, a, 'S0'))
110              row[name] = {k: q[k] for k in ('value', 'windows', 'recordings', 'days')}
111              pts[name].append(q)
112          out['systems'][str(sid)] = row
113      out['average'] = {k: _three(ctx, v) for k, v in pts.items()}
114      c = out['average']['C-med - S0']
115      if c is not None and math.isfinite(c) and c <= 0:
116          out['sentence'] = O11_SENTENCE
117      return out
233  def action_rates(ctx):
234      pop = ctx.pop
235      out = {}
236      for s, sid in enumerate(ctx.sids):
237          a = ctx.actions[s]
238          flags = {'N6': a['N6']['acted'], 'S': a['S']['acted'], 'M1': a['M1']['acted'], 'M2': a['M2']['acted']}
239          if a.get('N6_1se') is not None:
240              flags['N6-1se'] = a['N6_1se']['acted']
241          for arm, src in (('W-N6', a['W_N6']), ('W-S', a['W_S'])):
242              for which in ('system', 'recording'):
243                  ind = np.zeros(pop.n, dtype=bool)
244                  ind[sorted(_selected(src, which))] = True
245                  flags['%s-%s' % (arm, which)] = ind
246          row = {}
247          for arm, ind in flags.items():
248              ind = np.asarray(ind, dtype=bool)
249              q = st.mean3(ctx.PC, pop, ind.astype(float))
250              row[arm] = {'acted': int(ind.sum()), 'windows': pop.n, 'raw_rate': ind.sum() / pop.n if pop.n else None,
251                          'day_equal_rate': q['value']}
252              if arm.endswith(('system', 'recording')) and ('%s' % arm) in ctx.unavail[s]:
253                  row[arm]['matching_status'] = 'shortfall: unavailable (6.3)'
254          if a.get('N6_1se') is None:
255              row['N6-1se'] = {'status': 'undefined (11.3)'}
256          out[str(sid)] = row
257      return out
339  def _cell_quantities(ctx, s, keep):
340      """11.13 quantities on one cell's support; each quantity gated by its own finite support."""
341      pop, arms, a = ctx.pop, ctx.arms[s], ctx.actions[s]
342      R = reporter(ctx)
343      H = R.H[s, 0]
344      base = st.counts(pop, keep)
345      q = {'counts': base}
346      for name, vals in (('J_native', arms['S0']), ('H_native', H), ('C-med - S0', arms['S0'] - arms['C-med']),
347                         ('N6 - C-med', arms['C-med'] - arms['N6']), ('S - N6', arms['N6'] - arms['S'])):
348          sup = keep & np.isfinite(vals)
349          q[name] = st.gated(st.mean3(ctx.PC, pop, np.where(sup, vals, 0.0), sup))
350      for arm, flag in (('N6', a['N6']['acted']), ('S', a['S']['acted'])):
351          flag = np.asarray(flag, dtype=bool)
352          n = int(keep.sum())
353          rate = st.gated(st.mean3(ctx.PC, pop, flag.astype(float), keep))
354          q[arm + '_rate'] = {'raw': (int((flag & keep).sum()) / n) if n else None, 'day_equal': rate}
355      return q
358  def _table(ctx, s, quint, band, label):
359      pop = ctx.pop
360      cells, suppressed = {}, {'cells': 0, 'windows': 0, 'days': 0}
361      for qi in range(1, 6):
362          for bi, (bname, _, _) in enumerate(st.L_BANDS):
363              keep = pop.repl & (quint == qi) & (band == bi)
364              c = _cell_quantities(ctx, s, keep)
365              if not st.shown(c['counts']):
366                  suppressed['cells'] += 1
367                  suppressed['windows'] += c['counts']['windows']
368                  suppressed['days'] += c['counts']['days']
369              cells['Q%d|%s' % (qi, bname)] = c
370      margins = {}
371      for qi in range(1, 6):
372          margins['Q%d|all L' % qi] = _cell_quantities(ctx, s, pop.repl & (quint == qi) & (band >= 0))
373      for bi, (bname, _, _) in enumerate(st.L_BANDS):
374          margins['all Q|%s' % bname] = _cell_quantities(ctx, s, pop.repl & (band == bi) & (quint >= 1))
375      return {'label': label, 'cells': cells, 'margins': margins, 'suppressed': suppressed,
376              'L0_excluded': int((~pop.repl).sum())}
379  def difficulty_tables(ctx):
380      pop = ctx.pop
381      out = {'P_diff': {}, 'actual_J': {}, 'note_actual_J': '按结果分层，仅作描述'}
382      for s, sid in enumerate(ctx.sids):
383          a = ctx.actions[s]
384          cells = a['cells']
385          band = np.asarray(cells['L_band'], dtype=np.int64)
386          pq = np.asarray(cells['quintile'], dtype=np.int64)
387          pdiff = np.asarray(a['P_diff'], dtype=np.float64)
388          fin = pop.repl & np.isfinite(pdiff)
389          t = _table(ctx, s, np.where(fin, pq, 0), band, 'P_diff quintile x L')
390          t.update(cuts=[float(c) for c in cells['cuts']] if cells['cuts'] is not None else None,
391                   status=cells['status'], blind_members=int(fin.sum()), unavailable=int((pop.repl & ~fin).sum()))
392          out['P_diff'][str(sid)] = t
393          J = ctx.arms[s]['S0']
394          finj = pop.repl & np.isfinite(J)
395          cuts = st.quintile_cuts(ctx.PC, J[finj])
396          jq = np.zeros(pop.n, dtype=np.int64)
397          if cuts is not None:
398              jq[finj] = st.quintile_of(cuts, J[finj])
399          t = _table(ctx, s, jq, band, 'actual native J quintile x L')
400          t.update(cuts=cuts, degenerate=bool(cuts is not None and len(set(cuts)) == 1 and len(np.unique(J[finj])) == 1),
401                   unavailable=int((pop.repl & ~finj).sum()))
402          out['actual_J'][str(sid)] = t
403      for table in ('P_diff', 'actual_J'):
404          mean = {}
405          for cell in out[table][str(ctx.sids[0])]['cells']:
406              m = {}
407              for qn in ('J_native', 'H_native', 'C-med - S0', 'N6 - C-med', 'S - N6'):
408                  m[qn] = st.mean_of_three([out[table][str(sid)]['cells'][cell][qn] for sid in ctx.sids])
409              mean[cell] = m
410          out[table]['average_same_name_cells'] = mean
411      pair_cuts = {}
412      for a, b in PAIRS:
413          Ja, Jb = ctx.arms[a]['S0'], ctx.arms[b]['S0']
414          sup = pop.repl & np.isfinite(Ja) & np.isfinite(Jb)
415          pair_cuts['%d-%d' % (a + 1, b + 1)] = {'cuts': st.quintile_cuts(ctx.PC, ((Ja + Jb) / 2)[sup]),
416                                                 'windows': int(sup.sum())}
417      out['B1_pair_mean_J_cuts'] = pair_cuts
418      return out
421  # ------------------------------------------------------------------------------------------------ 1.6 row 44 (O8)
422  def speed_table(ctx):
423      pop = ctx.pop
424      fin = np.isfinite(pop.v0)
425      out = {'label': POST_HOC, 'unavailable_speed_windows': int((~fin).sum()), 'bands': {}}
426      for bname, lo, hi in st.V_BANDS:
427          keep = fin & (pop.v0 >= lo) & (pop.v0 < hi)
428          per, pts = {}, defaultdict(list)
429          for s, sid in enumerate(ctx.sids):
430              arms, a = ctx.arms[s], ctx.actions[s]
431              r = {'counts': st.counts(pop, keep)}
432              for name, vals in (('J_native', arms['S0']), ('C-med - S0', arms['S0'] - arms['C-med']),
433                                 ('N6 - C-med', arms['C-med'] - arms['N6']), ('S - N6', arms['N6'] - arms['S'])):
434                  sup = keep & np.isfinite(vals)
435                  r[name] = st.gated(st.mean3(ctx.PC, pop, np.where(sup, vals, 0.0), sup))
436                  pts[name].append(r[name])
437              for arm in ('N6', 'S'):
438                  flag = np.asarray(a[arm]['acted'], dtype=bool)
439                  n = int(keep.sum())
440                  r[arm + '_rate'] = {'raw': int((flag & keep).sum()) / n if n else None,
441                                      'day_equal': st.gated(st.mean3(ctx.PC, pop, flag.astype(float), keep))}
442              per[str(sid)] = r
443          per['average'] = {k: st.mean_of_three(v) for k, v in pts.items()}
444          out['bands'][bname] = per
445      return out

### H22. Contribution signs, population and aggregation
9  SEEDS=(20261006,20261007,20261008)
10  BASE=('h_S','h_N','p','q')
12  class Conflict(ValueError):
13      pass
15  def require(ok):
16      if not ok:
17          raise Conflict("original identity, support or score conflict")
19  def number(z):
20      require(isinstance(z, Real) and not isinstance(z,bool) and isfinite(z))
21      return float(z)
23  def same(x,y,eps):
24      require(abs(number(x)-number(y))<=eps)
26  def derive(d,base):
27      hs,hn,p,q=(base[k] for k in BASE)
28      b=hn-hs
29      a=d-b
30      return dict(net_improve=a,net_avoid=b,cost_improve=p-a,cost_avoid=q-b,R=d-hn)
32  def single(triples,weight,points,eps):
33      # X,Y,D from native paired vectors, no reconstruction from endpoint means.
34      require(number(eps)>=0 and len(weight)==len(triples)>0)
35      require(all(w>0 and isfinite(w) for w in weight))
36      same(fsum(weight),1.,1e-12)
37      rows=[]
38      for t in triples:
39          x,y,d=map(number,t)
40          same(x-y,d,eps)
41          a=max(x,0.)-max(y,0.)
42          b=max(-y,0.)-max(-x,0.)
43          rows.append((x,y,d,max(-x,0.),max(-y,0.),max(a,0.),max(b,0.),
44                       a,b,max(d,0.),min(x,d),abs(x)-abs(y),a+b-d))
45      def avg(i):
46          return fsum(w*r[i] for w,r in zip(weight,rows))
47      x,y,d=(avg(i) for i in range(3))
48      require(len(points)==3)
49      for u,v in zip((x,y,d),points):
50          same(u,v,eps)
51      base=dict(zip(BASE,(avg(i) for i in range(3,7))))
52      val=derive(d,base)
53      a,b=val['net_improve'],val['net_avoid']
54      # min(C,N6)-S = min(C-S,N6-S). No choice after pooling.
55      checks=((a,avg(7)),(b,avg(8)),(base['p']+base['q'],avg(9)),
56              (val['R'],avg(10)),(val['R'],a-base['h_S']),(a-b,avg(11)))
57      if any(abs(r[12])>eps for r in rows) or any(abs(u-v)>eps for u,v in checks):
58          return None
59      return base
61  def collect(members,streams,weight,points,eps):
62      # Same complete support for each member. Only four new totals per member leave.
63      require(tuple(s for s in SEEDS if s in members)==tuple(members))
64      require(set(members)==set(streams)==set(points))
65      result={}
66      for s in members:
67          result[str(s)]=single(streams[s],weight,points[s],eps)
68      return result
70  def report(passing,base,d):
71      # Authorized paper presentation only. d holds the original unrounded D points.
72      require(tuple(s for s in SEEDS if s in passing)==tuple(passing))
73      require(set(base)==set(map(str,passing)) and set(d)==set(passing))
74      available=[s for s in passing if base[str(s)] is not None]
75      one={str(s):derive(number(d[s]),base[str(s)]) for s in available}
76      pooled=None
77      if len(available)==len(passing)>=2:
78          n=len(passing)
79          means={k:fsum(base[str(s)][k] for s in passing)/n for k in BASE}
80          pooled=derive(fsum(d[s] for s in passing)/n,means)
81      return dict(per=one,combined=pooled)
83  def plan_weights(pop):
84      # Never use window count as the weight of a recording or a recording count
85      # as the weight of a day. Identical recording names may occur on different days.
86      require(len(pop.keys)==len(set(pop.keys))==len(pop.vday)==len(pop.recording)==pop.n>0)
87      cells=list(zip(pop.vday,pop.recording))
88      counts=Counter(cells)
89      records=Counter(day for day,rec in counts)
90      return [1./(len(records)*records[day]*counts[day,rec]) for day,rec in cells]
92  def heldout(pop,loss,registered):
93      # AutoBot only. Call after registered 24-field match, MAIN_SEAL and donor match.
94      require(set(loss)==set(SEEDS) and pop.n==4817)
95      streams={}
96      points={}
97      for s in SEEDS:
98          c,n,u=(loss[s][arm] for arm in ('C-med','N6','S'))
99          require(len(c)==len(n)==len(u)==pop.n)
100          streams[s]=[(number(i)-number(k),number(i)-number(j),number(j)-number(k))
101                      for i,j,k in zip(c,n,u)]
102          d=number(registered['S-N6'][str(s)]['point'])
103          y=number(registered['N6-C-med'][str(s)]['point'])
104          points[s]=(d+y,y,d)
105      for key,col in [('S-N6',2),('N6-C-med',1)]:
106          same(fsum(v[col] for v in points.values())/3,registered[key]['average']['point'],1e-9)
107      return collect(SEEDS,streams,plan_weights(pop),points,1e-9)

### H23. Projection to sign tables
8  def layout(line,passing,base,d,three=False):
9      # The two supplemental cells go next to W2; R has no band.
10      passing=tuple(passing)
11      require(line in ('WF36','DenseTNT','NDPNet','ARM','Q6','MTR-F','WF-plan','MTR-plan'))
12      require(three == (line in ('Q6','WF-plan','MTR-plan','ARM')))
13      require(set(d)==set(passing) and tuple(s for s in SEEDS if s in passing)==passing)
14      if base is None:base={}
15      require(set(base)<=set(map(str,passing)))
16      original={s:number(d[s]) for s in passing}
17      clean={}
18      for s in passing:
19          cell=base.get(str(s))
20          if cell is None or (isinstance(cell,dict) and (set(g.BASE)-set(cell) or
21                  any(cell[k] is None for k in g.BASE))):
22              clean[str(s)]=None
23          else:
24              require(type(cell) is dict and set(cell)==set(g.BASE))
25              clean[str(s)]={k:number(cell[k]) for k in g.BASE}
26              require(all(v>=0 for v in clean[str(s)].values()))
27      if three and passing!=SEEDS:
28          # Don't invoke the generic two-seed pool for incomplete three-system sets.
29          values={str(s):g.report((s,),{str(s):clean[str(s)]},{s:original[s]})['per'].get(str(s))
30                  for s in passing}
31          pooled=None
32      else:
33          reports=g.report(passing,clean,original)
34          values,pooled=reports['per'],reports['combined']
35      main=[]; appendix=[]
36      def row(members,point,desc,raw):
37          key=(line,members,'mm')
38          if desc is None:
39              main.append(key+(point,None,None))
40              appendix.append(key+(None,)*7)
41              return
42          a,b=desc['net_improve'],desc['net_avoid']
43          main.append(key+(point,a,b))
44          appendix.append(key+tuple(raw[k] for k in g.BASE)+
45                          (desc['cost_improve'],desc['cost_avoid'],desc['R']))
46      for s in passing:row((s,),original[s],values.get(str(s)),clean[str(s)])
47      if (passing==SEEDS if three else len(passing)>=2):
48          n=len(passing)
49          means=None if pooled is None else {k:fsum(v[k] for v in clean.values())/n for k in g.BASE}
50          row(passing,fsum(original.values())/n,pooled,means)
51      return dict(W2_side_mm=tuple(main),gain_appendix_mm=tuple(appendix),
52                  absent=tuple(s for s in SEEDS if s not in passing),pool_available=pooled is not None)
54  def q6(reg,split):
55      # Original aggregate support only. Never use the mean in lieu of any system.
56      d={s:reg['S-N6'][str(s)]['point'] for s in SEEDS}
57      g.same(fsum(d.values())/3,reg['S-N6']['average']['point'],1e-9)
58      return layout('Q6',SEEDS,split,d,True)

### H24. Firing mask decomposition
16  def split(d,flags,indices,menus,weight,point):
17      flags=np.asarray(flags)
18      indices=np.asarray(indices)
19      g.require(flags.dtype.kind=='b' and indices.dtype.kind in 'iu')
20      g.require(flags.shape==indices.shape==(len(weight),) and len(d)==len(weight)==len(menus))
21      for i in np.flatnonzero(flags):
22          g.require(int(indices[i]) in menus[i][2])
23      def total(on,fn):
24          return fsum(w*fn(g.number(x)) for w,x,a in zip(weight,d,flags) if bool(a)==on)
25      da=total(True,float)
26      off=total(False,float)
27      t=total(False,abs)
28      g.same(da+off,point,1e-9)
29      g.require(abs(point-da)<=t+1e-9)
30      return dict(D_A=da,T_off=t,off_signed=off)
32  def supplement(pop,loss,reg,sealed,acts):
33      values=g.heldout(pop,loss,reg)
34      out=dict(gain20_mm=values,gain21_tables=tables21.q6(reg,values))
35      weights=g.plan_weights(pop)
36      g.same(fsum(weights),1.,1e-12)
37      rows={}
38      for seed in g.SEEDS:
39          s=sealed[seed]['actions']['S']
40          d=np.asarray(loss[seed]['N6'])-np.asarray(loss[seed]['S'])
41          rows[str(seed)]=split(d,s['acted'],s['ungated_row'],acts[seed],weights,reg['S-N6'][str(seed)]['point'])
42      rows['average']={k:fsum(r[k] for r in rows.values())/3 for k in ('D_A','T_off','off_signed')}
43      out['contribution_mm']=rows
44      return out

### H25. Evaluator recording cap
28  CAP = 20
202  def cap_indices(n):
203      if n <= CAP:
204          return list(range(n))
205      values = [((2 * i + 1) * n) // (2 * CAP) for i in range(CAP)]
206      if len(set(values)) != CAP:
207          raise RuntimeError(f"cap index formula unexpectedly duplicated indices for n={n}: {values}")
208      return values
398      selected = []
399      for recording_id in sorted(eligible_by_recording, key=utf8_key):
400          rows = eligible_by_recording[recording_id]
401          rows.sort(key=lambda r: (int(r["actual_anchor_timestamp_us"]), utf8_key(recording_id), utf8_key(r["anchor_id"])))
402          chosen = cap_indices(len(rows))
403          for selected_i, source_i in enumerate(chosen):
404              rows[source_i]["cap_selected"] = True
405              rows[source_i]["cap_selected_index"] = selected_i
406              selected.append(rows[source_i])
407          for source_i, row in enumerate(rows):
408              if source_i not in set(chosen):
409                  row["exclusion_reason"] = "cap20_integer_index_not_selected"

### H26. Geometric group construction
54  def ade_mm(a, b):
55      a, b = np.asarray(a, dtype=np.float64), np.asarray(b, dtype=np.float64)
56      if a.shape[-2:] != (30, 2) or b.shape[-2:] != (30, 2):
57          raise ValueError('trajectory arrays must contain the 30 scoring frames and xy')
58      return 1000.0 * np.linalg.norm(a - b, axis=-1).sum(axis=-1) / 30
61  def ratio(a, b):
62      return a / b if b > 0 else None
65  def group_geometry(acted, distance, alpha):
66      if not acted.any():
67          return {'distance': distance, 'cut': None, 'members': np.zeros_like(acted), 'pi': None, 'sigma': None,
68                  'weight': 0.0, 'acted_weight': 0.0, 'mass': 0.0, 'acted_mass': 0.0}
69      selected = distance[acted]
70      if not np.isfinite(selected).all() or (selected < 0).any():
71          raise ValueError('invalid displacement on acted support')
72      cut = float(np.quantile(selected, .80))
73      member = acted & (distance > cut)
74      weight = fsum(alpha[member])
75      acted_weight = fsum(alpha[acted])
76      mass = fsum(alpha[member] * distance[member])
77      acted_mass = fsum(alpha[acted] * selected)
78      return {'distance': distance, 'cut': cut, 'members': member, 'pi': ratio(weight, acted_weight),
79              'sigma': ratio(mass, acted_mass), 'weight': weight, 'acted_weight': acted_weight,
80              'mass': mass, 'acted_mass': acted_mass}
83  def _geometry(windows, rows, acted, n6_acted, selected_modes, selected_probs, s0_modes, s0_probs,
84                s_output, n6_output):
85      """Private pre-label result consumed by M2/M3; rows/probabilities align with Windows.keys."""
86      acted, n6_acted = np.asarray(acted, dtype=bool), np.asarray(n6_acted, dtype=bool)
87      rows = np.asarray(rows, dtype=np.int64)
88      if rows.shape != acted.shape or n6_acted.shape != acted.shape or len(rows) != len(windows.keys):
89          raise ValueError('window alignment')
90      if (rows[acted] < 0).any():
91          raise ValueError('acted window without selected action')
92      idx = np.flatnonzero(acted)
93      k_s = np.argmax(np.asarray(selected_probs)[idx], axis=1)
94      k_0 = np.argmax(np.asarray(s0_probs)[idx], axis=1)
95      chosen = np.asarray(selected_modes)[idx, k_s]
96      native = np.asarray(s0_modes)[idx]
97      d1, d2 = np.full(len(rows), np.nan), np.full(len(rows), np.nan)
98      d1[idx] = ade_mm(chosen, np.asarray(s0_modes)[idx, k_0])
99      d2[idx] = ade_mm(np.asarray(s_output)[idx], np.asarray(n6_output)[idx])
100      k_near = np.argmin(ade_mm(chosen[:, None], native), axis=1)
101      top1_change, nearest_change = np.zeros_like(acted), np.zeros_like(acted)
102      top1_change[idx] = k_s != k_0
103      nearest_change[idx] = k_near != k_0
104      return {'selected_rows': np.where(acted, rows, -1), 'acted': acted, 'n6_acted': n6_acted,
105              'first': group_geometry(acted, d1, windows.alpha), 'second': group_geometry(acted, d2, windows.alpha),
106              'top1_change': top1_change, 'nearest_change': nearest_change}
109  def _point(series):
110      return fsum(v[0] for v in series.values()) / len(series) if series else None
113  def use_group(windows, x, acted, geo):
114      """One registered increment/displacement pairing with a fixed full-denominator share."""
115      members = geo['members']
116      g = np.where(members, x, 0.0)
117      a = np.where(acted, x, 0.0)
118      group_point, acted_point = _point(windows.series(g)), _point(windows.series(a))
119      sigma = geo['sigma']
120      z = None if sigma is None else g - sigma * a
121      daily = None if z is None else windows.series(z)
122      counts = windows.counts(members)
123      return {'counts': counts, 'display': counts['windows'] >= 30 and counts['days'] >= 5,
124              'pi': geo['pi'], 'sigma': sigma, 'mass': geo['mass'], 'acted_mass': geo['acted_mass'],
125              'weight': geo['weight'], 'acted_weight': geo['acted_weight'],
126              'group_U': group_point, 'acted_U': acted_point,
127              'group_per_mm': ratio(group_point, geo['mass']), 'acted_per_mm': ratio(acted_point, geo['acted_mass']),
128              'z': z, 'days': daily, 'V': None if daily is None else _point(daily)}
131  def apply_increments(windows, sealed, x_prime, x):
132      """After label connection: compute the registered window-level and aggregate quantities."""
133      x_prime, x = np.asarray(x_prime, dtype=np.float64), np.asarray(x, dtype=np.float64)
134      a = sealed['acted']
135      # Full-denominator input and finite-input semantics shared with the anchors.
136      anchors = {'x_prime': windows.series(x_prime), 'x': windows.series(x)}
137      first, second = sealed['first'], sealed['second']
138      violations = {'first': int(np.count_nonzero(a & (np.abs(x_prime) > first['distance'] + GEOMETRY_TOL))),
139                    'second': int(np.count_nonzero(a & (np.abs(x) > second['distance'] + GEOMETRY_TOL)))}
140      terms = {'V_prime': use_group(windows, x_prime, a, first), 'V_double': use_group(windows, x, a, second),
141               'V': use_group(windows, x, a, first)}
142      x_acted = np.where(a, x, 0.0)
143      cx_daily = windows.series(x_acted)
144      cells = {}
145      for cell in CELLS:
146          member = a & (sealed['top1_change'] == (cell[0] == '1')) & (sealed['nearest_change'] == (cell[1] == '1'))
147          cell_group = {**first, 'members': member, 'mass': fsum(windows.alpha[member] * first['distance'][member]),
148                        'weight': fsum(windows.alpha[member])}
149          cell_group.update(pi=ratio(cell_group['weight'], first['acted_weight']), sigma=ratio(cell_group['mass'], first['acted_mass']))
150          cells[cell] = {k: use_group(windows, y, a, cell_group) for k, y in (('x_prime', x_prime), ('x', x))}
151      band_series = {'V_prime': terms['V_prime']['days'] if violations['first'] == 0 else None,
152                     'V_double': terms['V_double']['days'] if violations['second'] == 0 else None,
153                     'C_x': cx_daily}

### H27. Forthcoming pooled supplement derivations
18  SIGNED = ('D_A_mm', 'T_off_mm', 'D_off_mm', 'N_A_vs_C_mm', 'u_off_mm', 'v_off_mm',
19            'a_A_mm', 'b_A_mm', 'R_A_mm', 'absD_A_mm', 'absY_A_mm',
20            'S_acted', 'empty_double_fallback', 'windows', 'D_A_status')
21  TOL = 1e-6
24  def member(k):
25      k = tuple(k)
26      return 'mean' if len(k) > 1 else str(k[0])
29  def derive(r, cell):
30      on, t_off, borrowed, acted, empty, windows = cell
31      p.require(type(acted) is int and type(windows) is int and 0 <= acted <= windows)
32      p.require(empty is None or (type(empty) is int and 0 <= empty <= windows - acted))
33      p.require(r[3] != '' and t_off >= 0.)
34      w2 = float(r[3])
35      off = w2 - on
36      # The seed-level checks ran with the reader's own tolerance. These repeat them on
37      # the table values with a slack far below the reported precision.
38      p.require(abs(off) <= t_off + TOL)
39      if acted == 0:
40          p.require(on == 0. and borrowed == 0.)
41      u, v = (t_off - off) / 2, (t_off + off) / 2
42      rest = ('',) * 5
43      if all(x != '' for x in r[4:13]):
44          a, b, hs, hn, pp, q, c1, c2, big_r = (float(x) for x in r[4:13])
45          p.require(t_off <= min(2 * (pp - a) + off, 2 * q - off) + TOL)
46          a_on, b_on = a + u, b - v
47          p.require(abs(a_on + b_on - on) <= TOL)
48          gross = 2 * (pp + q) - w2
49          abs_y = borrowed - off + 2 * hn
50          p.require(gross - t_off >= -TOL and abs_y - t_off >= -TOL)
51          rest = (a_on, b_on, big_r + u, gross - t_off, abs_y - t_off)
52      return (on, t_off, off, borrowed, u, v) + rest + (acted, '' if empty is None else empty,
53                                                        windows, 'same_read')
97  def ndp_finish(runtime, receiver, consume):
98      """NDPNet T1. Wraps the original paper_routes23.ndp_finish unchanged and hands the
99      final text to consume after the primary table was received."""
100      import paper_routes23
101      sink = runtime.paper_summary
102      inner = paper_routes23.ndp_finish(runtime, receiver)
104      def finish(model, passed, rows):
105          ok = inner(model, passed, rows)
106          if ok is True:
107              consume(t1(receiver, getattr(sink, 'side21', None)))
108          return ok
109      return finish
112  def mtr_f(points, side):
113      return safe(paper24.mtr_f(points, side), 'MTR-F', side)

### H28. DenseTNT field availability checks
7  ORDER=('B','W3','B_minus_W3','W4','N6_S0','W2','W1','S_S0')
8  LABELS=('B','W3','B-W3','W4','B+W4','W2','W1','B+W1')
9  HEAD=('model dataset member W2_mm net_improve_mm net_avoid_mm h_S_mm h_N_mm p_mm q_mm '
10        'cost_improve_mm cost_avoid_mm R_mm N6_positive_mm N6_negative_mm N6_abs_mm '
11        'oracle_positive_mm oracle_negative_mm D_A_mm T_off_mm D_off_mm N_A_vs_C_mm '
12        'u_off_mm v_off_mm a_A_mm b_A_mm R_A_mm absD_A_mm absY_A_mm S_acted '
13        'empty_double_fallback windows D_A_status').split()
14  POLICY='DenseTNT-T1-internal-primary8-supplement33'
43                  need(state in ('A','B','C','D','E') if joint and not n and j in (1,3,5,6) else state is None)
44              if tag=='W2':points.append(v)
45              output.append([name,['DenseTNT',label,'F0-29','mm','joint' if joint else 'seed',ids,r[6],tag,v,ci,n,state,status]])
46      return dict(passing=passed,rows=output),points
47  def supplement(text,passed,points):
48      need(type(text) is str and len(text)<=65536 and text.endswith('\n') and '\r' not in text)
49      lines=text[:-1].split('\n');blocks=groups(passed)
50      need(lines[0].split('\t')==HEAD and len(lines)==1+len(blocks))
51      rows=[]
52      for i,ids in enumerate(blocks):
53          r=lines[i+1].split('\t')
54          need(len(r)==33 and r[:3]==['DenseTNT','WOMD','mean' if len(ids)>1 else str(ids[0])])
55          def scalar(cell):
56              if not cell:return None
57              need(len(cell)<48 and re.fullmatch(r'-?[0-9]+(?:\.[0-9]+)?(?:e[+-]?[0-9]+)?',cell))
58              return number(float(cell))
59          values=list(map(scalar,r[3:29]))
60          need(values[0]==points[i])
61          counts=[]
62          for cell in r[29:32]:
63              need(not cell or re.fullmatch('[0-9]{1,5}',cell))
64              counts.append(int(cell) if cell else None)
65          if r[32]=='same_read':
66              need(all(v is not None for v in values[15:21]))
67              a,e,n=counts
68              need(n is not None and a is not None and 0<=a<=n<=5858*len(ids))
69              need(e is None or 0<=e<=n-a)
70              status='same_read'
71          else:
72              need(r[32].startswith('absent:') and all(v is None for v in values[15:]+counts))
73              status='absent'  # Never release arbitrary exception strings.
74          rows.append(r[:3]+values+counts+[status])
75      return dict(fields=HEAD,rows=rows)
95      need(s['previous']==s['body']['primary']==chain['primary'] and p['config']==s['config']==done['config'])
96      main,points=primary(p['body'])
97      try:
98          side=supplement(s['body']['tsv'],main['passing'],points)
99      except (ValueError,KeyError,TypeError,RuntimeError,OverflowError,IndexError):
100          side=None   # Invalid supplemental projection never suppresses a verified primary.
101      return dict(primary=main,supplement=side)

### H29. Displacement supplement, all operational definitions, and mode flags
对每个系统，在冻结件第 1.1 节的评分合格全集上：

1. 两个逐窗增量，照冻结件的配对与符号 ：x′ 是 S 相对 C-med 的观测收益；x 是 S 相对 N6 的观测收益。登记的弃权按冻结件记零增量。
2. 出手集合 A：S 出手的窗。三个超比例量都以它为总体。
3. 第一种位移 D′：S 所选替换动作的 Top-1 输出与 S0 的 Top-1 输出之间，评分所用 30 帧的平均欧氏距离，单位 mm。冻结件规定 S 过门后把所选轨迹相对原生的位移加到 C-med 上 ，所以 D′ 就是 S 的输出与 C-med 的输出之间的距离。
4. 第二种位移 D″：S 的输出与 N6 的输出之间，同 30 帧的平均欧氏距离，单位 mm，在 A 内取。N6 在 C-med 上减去由决策时输入定出的步长 ，所以 D″ 不用标签；N6 不出手的窗里 D″ 等于 D′。D″ 由两臂冻结代码实际给出的输出直接作差，不由位移与步长另行拼出。
5. 约束（逐帧反三角不等式再取平均）：A 内每个窗，x′ 的绝对值不超过 D′，x 的绝对值不超过 D″。接入标签后逐窗检查两条，容差 1e-6 mm，报违反数；某一条的违反数不为零时，用到它的量不报并列原因。
6. 两个大位移组。G′：A 内 D′ 严格高于该系统 A 上 D′ 的线性 80% 分点（`numpy.quantile` 线性插值）的窗；G″：A 内 D″ 严格高于该系统 A 上 D″ 的同法分点的窗。等于分点者不入组，组可为空。
7. 份额，用冻结件的三级窗口权重 α ：σ′ 等于 G′ 内 α·D′ 之和除以 A 内 α·D′ 之和，π′ 等于 G′ 内 α 之和除以 A 内 α 之和；σ″、π″ 把 D′、G′ 换成 D″、G″。
8. 逐窗的量。z′ 等于 x′ 乘（是否在 G′ 内，减 σ′ 乘是否在 A 内）；z″ 等于 x 乘（是否在 G″ 内，减 σ″ 乘是否在 A 内）；为与 WOMD 补充说明 05 对照，另设 z 等于 x 乘（是否在 G′ 内，减 σ′ 乘是否在 A 内）。超比例量 V′、V″、V 是三者在全集上的三级等权均值。
9. 出手部分的贡献。A 之外 x′ 为零，所以 A 对 x′ 的贡献就是已登记的 S − C-med，不另设量。A 之外 x 可以不为零（S 不出手而 N6 出手），所以另设 C_x：x 乘是否在 A 内，在全集上的三级等权均值。
10. 三系统均值照冻结件：有共同支持的量先取当日三个系统贡献的平均 ；三个系统都可用才给均值。各系统的组、分点与份额各自取值。

**权重与报告口径。** α 在每个系统的评分合格全集上按第 1.2 节一次确定；贡献是组内 α 乘有符号增量之和，组外记零。四格的权重份额和 D′ 份额均以本系统 A 为分母；每毫米收益是同组 α 加权增量之和除以同组 α 加权位移之和，分别标出所用的（x′,D′）、（x,D′）或（x,D″）。窗、录制、车日数、分点与违反数在均值行按系统顺序并列；可显示的份额与效率取三个同名系统值的算术平均，注明为系统描述。三系统贡献与带仍按共同车日逐日合成。
在 A 上按两个无标签指标分成四格：所选动作自己的最高概率模态编号是否不同于 S0 的；所选动作的 Top-1 输出最近的 S0 原生模态是否不同于 S0 的最高概率模态。各格报窗数、录制数、车日数、权重份额、D′ 的份额、对 x′ 与 x 的贡献、每毫米位移的收益。只给点值。

Top-1 均按原账本概率首个最大模态；最近原生模态按 30 个评分帧的二维欧氏距离均值取最小，并列取原生模态最小编号。A 内权重份额与位移份额分别以该系统 A 的总权重与总加权 D′ 为分母；四格保留点值层级。
Original additional uncertainty descriptors for the displacements and D_A on full support. No identifiers or membership rows. Together with G3 these are the numerical definitions and results for the second part of the problem.
{"C_x":{"20261006":{"cluster":{"components":[1.6170911438595503,1.0939154449212365,1.2368414752020265],"df":26,"fallback":false,"high":8.072102971650178,"low":1.5555205354359285,"reasons":[],"se":1.214152014197053,"usable":true},"day":{"high":7.641286033677154,"invalid_bootstrap_replicates":0,"low":1.9863374734089518,"reasons":[],"se":1.1170896852467065,"usable":true},"point":4.813811753543053},"20261007":{"cluster":{"components":[1.1494050525777157,0.9153008741883999,0.9792791752453429],"df":26,"fallback":false,"high":6.604076798776935,"low":1.0123352580974467,"reasons":[],"se":1.0418381599465305,"usable":true},"day":{"high":6.310250168322124,"invalid_bootstrap_replicates":0,"low":1.3061618885522583,"reasons":[],"se":0.9877405685440178,"usable":true},"point":3.808206028437191},"20261008":{"cluster":{"components":[1.3840410595308064,0.789343113978911,0.7266333917422237],"df":26,"fallback":false,"high":5.000951505724062,"low":-1.4547537188571247,"reasons":[],"se":1.2028095367794078,"usable":true},"day":{"high":3.9697712371513147,"invalid_bootstrap_replicates":0,"low":-0.42357345028437665,"reasons":[],"se":0.857658026641231,"usable":true},"point":1.773098893433469},"average":{"cluster":{"components":[0.6202045168503741,0.4563070770128621,0.4698346239284321],"df":26,"fallback":false,"high":5.555276164523965,"low":1.3748016190851762,"reasons":[],"se":0.7788947104293392,"usable":true},"day":{"high":5.229218471403125,"invalid_bootstrap_replicates":0,"low":1.700859312206018,"reasons":[],"se":0.6871369387162594,"usable":true},"point":3.465038891804571}},"V_double":{"20261006":{"cluster":{"components":[0.17424744872793327,0.2600511519310479,0.281712628922831],"df":26,"fallback":false,"high":2.502424047953622,"low":0.40587931677789424,"reasons":[],"se":0.3906225438145502,"usable":true},"day":{"high":2.7992793932335394,"invalid_bootstrap_replicates":0,"low":0.1090239714979766,"reasons":[],"se":0.5336793868269001,"usable":true},"point":1.454151682365758},"20261007":{"cluster":{"components":[0.18851353126643594,0.3213600733543847,0.3171129522789279],"df":26,"fallback":false,"high":1.2563813034883926,"low":-1.1000567237016734,"reasons":[],"se":0.4390451597978194,"usable":true},"day":{"high":1.5223849543446015,"invalid_bootstrap_replicates":0,"low":-1.3660603745578823,"reasons":[],"se":0.5631944569884165,"usable":true},"point":0.07816228989335956},"20261008":{"cluster":{"components":[0.3371848838394077,0.21408968213924662,0.18516264256319204],"df":26,"fallback":false,"high":1.2130511515781361,"low":-2.034483288280345,"reasons":[],"se":0.6050718332689617,"usable":true},"day":{"high":0.6605487827460574,"invalid_bootstrap_replicates":0,"low":-1.4819809194482663,"reasons":[],"se":0.42656588033169135,"usable":true},"point":-0.4107160683511044},"average":{"cluster":{"components":[0.10668240086646237,0.1236389334606447,0.11527487715870408],"df":26,"fallback":false,"high":1.2841008150044235,"low":-0.5363688790657479,"reasons":[],"se":0.33918498959771637,"usable":true},"day":{"high":1.236841990242258,"invalid_bootstrap_replicates":0,"low":-0.48911005430358256,"reasons":[],"se":0.3386657347797374,"usable":true},"point":0.3738659679693378}},"V_prime":{"20261006":{"cluster":{"components":[0.21568284230254145,0.17869641411546067,0.21832280918791436],"df":26,"fallback":false,"high":2.7695615942487715,"low":0.5175387287738327,"reasons":[],"se":0.4195908092774289,"usable":true},"day":{"high":2.8496816409131718,"invalid_bootstrap_replicates":0,"low":0.43741868210943324,"reasons":[],"se":0.4683521440910852,"usable":true},"point":1.6435501615113022},"20261007":{"cluster":{"components":[0.4938556800091826,0.4600772937677448,0.37316209223272556],"df":26,"fallback":false,"high":3.43433675920377,"low":-0.6559075188707892,"reasons":[],"se":0.7620832510587028,"usable":true},"day":{"high":2.9303011374677386,"invalid_bootstrap_replicates":0,"low":-0.15187189713475768,"reasons":[],"se":0.6104348250897181,"usable":true},"point":1.3892146201664903},"20261008":{"cluster":{"components":[0.3653002665066538,0.32549501255201585,0.2614298846060894],"df":26,"fallback":false,"high":2.499133009082701,"low":-1.017769651369866,"reasons":[],"se":0.6552597915732205,"usable":true},"day":{"high":2.03601028038739,"invalid_bootstrap_replicates":0,"low":-0.5546469226745551,"reasons":[],"se":0.5139918091738902,"usable":true},"point":0.7406816788564173},"average":{"cluster":{"components":[0.19919599969366347,0.18072587243139226,0.1467984194161365],"df":26,"fallback":false,"high":2.5535314716894195,"low":-0.037900497999946214,"reasons":[],"se":0.4828285955791343,"usable":true},"day":{"high":2.2324693032662224,"invalid_bootstrap_replicates":0,"low":0.28316167042325135,"reasons":[],"se":0.3829369936394026,"usable":true},"point":1.2578154868447367}}}
### H30. N6 step and held-out assignment. kappa is shared across ten speed strata within a fit, base magnitudes vary by speed stratum. The step is on the calibrated trajectory. No disclosure of learned parameters.
def n6_inner(rhat, V):
    """<rhat, v_k> as 60-vectors, per window."""
    return np.einsum('mtc,mtc->m', np.asarray(rhat, dtype=np.float64), np.asarray(V, dtype=np.float64))


def n6_corr(ip, V, mk, has, kappa):
    """N6: c = (kappa * m_k / 1000) * sign(<rhat, v_k>) * v_k.  Returns (c, |<rhat, v_k>|, ok); ok False (c = 0) where
    the inner product is 0 or the layer has no training window."""
    ip = np.asarray(ip, dtype=np.float64)
    ok = np.asarray(has, dtype=bool) & (ip != 0)
    c = (kappa * np.asarray(mk) / 1000.0 * np.sign(ip))[:, None, None] * np.asarray(V, dtype=np.float64)
    return np.where(ok[:, None, None], c, 0.0), np.abs(ip), ok


def gate_nan(score, ok):
    correction, p10, p3, fallback = cmed(arrays, batch.speed)
    baseline = native - correction
    n6_rhat = np.full((n, 30, 2), np.nan)
    n6_rhat[idx] = ridge(arrays, 'n6', features)
    s_rhat = ridge(arrays, 's', features)
    axis = arrays['n6.V'][p10]
    has_axis = (arrays['n6.layer_occupied'][p10] != 0) & repl
    scale = arrays['n6.b_mm'][p10]
    kappa, tau = arrays['n6.kappa'][0], arrays['n6.tau'][0]

    def projection(field, available):
        ip = core.n6_inner(field, axis)
        valid = available & np.isfinite(ip) & (ip != 0)
        c, score, _ = core.n6_corr(np.where(valid, ip, 0.0), axis, scale, valid, kappa)
        return c, score, valid, ip

    n6_step, n6_gate, n6_ready, ip = projection(n6_rhat, has_axis)
    n6_acts = n6_ready & (n6_gate > tau)
    n6_output = baseline - np.where(n6_acts[:, None, None], n6_step, 0.0)
    one = None
    if arrays['n6_1se.defined'][0] == 1:
        on = n6_ready & (n6_gate > arrays['n6_1se.tau'][0])
        one = {'acted': on, 'output': baseline - np.where(on[:, None, None], n6_step, 0.0)}

## I. Additional implementation and planning details
AutoBot scalar tuning, mm scoring, WOMD supplement arithmetic (field labels name the reference), nuPlan Wayformer plan and MTR candidate lines. Plans describe scope only. No inferential status or permission is conferred here.
ALPHAS = (0.1, 10.0, 1e3, 1e5, 1e7)
KAPPAS = (0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0)
LAM8 = (0.1, 0.2, 0.3, 0.5, 0.7, 1.0, 1.5, 2.0)
RHOS = (0.01, 0.02, 0.05, 0.10, 0.15, 0.25, 0.35, 0.50, 0.75, 1.00)
SEL_TOL_MM = 1e-6
def ade_mm(Y, y):
    """Top-1 ADE in mm of trajectories Y (..., 30, 2) against truth y (..., 30, 2) (broadcast)."""
    return 1000.0 * np.linalg.norm(Y - y, axis=-1).sum(axis=-1) / SCORE_FRAMES


def gains(Y, s0, y):
    """D(a) = J(S0) - J(a) in mm for truth y (30, 2) or a stack of truths (R, 30, 2) -> (R, n)."""
    y = np.asarray(y, dtype=np.float64)
    if y.ndim == 2:
        J = ade_mm(Y, y[None])
        return J[s0] - J
    J = ade_mm(Y[None], y[:, None])          # (R, n)
    return J[:, s0:s0 + 1] - J
EXTRA=('N6_positive_mm','N6_negative_mm','N6_abs_mm','oracle_positive_mm','oracle_negative_mm')
def extend(rows):
    seen=set()
    output=[]
    for r in rows:
        p.require(len(r)==len(p.HEAD) and r[:2] in p.LINES.values() and tuple(r[:3]) not in seen)
        seen.add(tuple(r[:3]))
        d,i,a,hs,hn,x,y,ci,ca,oracle=r[3:]
        if d is not None:p.close(d,d)
        p.require(d is not None or all(v is None for v in r[4:]))
        # Retain primary in the absence of the four supplemental means.
        if any(v is None for v in (hs,hn,x,y)):
            ext=(None,)*5
        else:
            p.require(min(hs,hn,x,y)>=0 and all(isfinite(v) for v in (hs,hn,x,y)))
            av=hn-hs
            improve=d-av
            for u,v in [(a,av),(i,improve),(ci,x-improve),(ca,y-av),(oracle,d-hn)]:
                if u is not None:p.close(u,v)
            change=x+y
            ext=(change,change-d,2*change-d,x,x-(d-hn))
            p.require(all(v>=-1e-9 for v in ext))
            p.close(ext[0]-ext[1],d)
            p.close(ext[3]-ext[4],d-hn)
        output.append(tuple(r)+ext)
    return tuple(output)
def derive(r, cell):
    on, t_off, borrowed, acted, empty, windows = cell
    p.require(type(acted) is int and type(windows) is int and 0 <= acted <= windows)
    p.require(empty is None or (type(empty) is int and 0 <= empty <= windows - acted))
    p.require(r[3] != '' and t_off >= 0.)
    w2 = float(r[3])
    off = w2 - on
    # The seed-level checks ran with the reader's own tolerance. These repeat them on
    # the table values with a slack far below the reported precision.
    p.require(abs(off) <= t_off + TOL)
    if acted == 0:
        p.require(on == 0. and borrowed == 0.)
    u, v = (t_off - off) / 2, (t_off + off) / 2
    rest = ('',) * 5
    if all(x != '' for x in r[4:13]):
        a, b, hs, hn, pp, q, c1, c2, big_r = (float(x) for x in r[4:13])
        p.require(t_off <= min(2 * (pp - a) + off, 2 * q - off) + TOL)
        a_on, b_on = a + u, b - v
        p.require(abs(a_on + b_on - on) <= TOL)
        gross = 2 * (pp + q) - w2
        abs_y = borrowed - off + 2 * hn
        p.require(gross - t_off >= -TOL and abs_y - t_off >= -TOL)
        rest = (a_on, b_on, big_r + u, gross - t_off, abs_y - t_off)
    return (on, t_off, off, borrowed, u, v) + rest + (acted, '' if empty is None else empty,
                                                      windows, 'same_read')

| N6(F0) | N:52–57；R:62,219–226；F2:29–35 | 改。本系统交叉排除残差上重拟 F0 岭、P10 层有向未中心化第一右奇异向量、幅度中位数；重选 α、κ、τ。 | 是 |
| S(F0) | S:73–79；R:64；F2:32–35 | 改。独立重拟 F0 岭及 α、λ、τ。先验 λr̂，伪目标 Y₀−λr̂，在 31L 菜单取首个最佳；过门把该动作相对原生的位移加到校准预测。 | 是 |
| N6-1se | R:123–125,207–211；F2:34 | 同。复用选中 N6 行零扩展 float64 窗增量，以 fsum 求录制均值，再以 fsum 对有窗录制求日均值；含全零日，按绑定的日索引递增组成连续 float64 向量。SE=float(np.std(day_means, ddof=1) / math.sqrt(m))。固定选中 α、κ，使用该原行 U*，在 U≥U*−SE 的原 12 行先取最低全窗日等权出手率，再最小编号，零附加容差。m<2 只令此臂及依赖量未定义。 | 是 |
| M1 | M:59；R:121；F2:34,49 | 同。固定本系统 N6 出手窗、步长，换全 r̂ 方向，g=0 保留 N6；无独立拟合。 | 是 |
| M2 | M:60；MF:36；R:121,324–335 | 同。固定本系统 N6 参数，以同 P3 其他车日的秩近邻供体 r̂ 对受体轴重过门；有限性、原索引、平手和 −1 弃权照 O19，标签前封存映射。 | 是 |
| P_diff | R:131–133,174–175；F2:83–91 | 改。每系统采用首份成功封存的 P_diff，训练中断按 §5 同种子从第 0 步重来，用本系统原生 J 学习难度；无 dev 表现、阈值搜索或择种。 | 是 |
| 第二轮岭与门槛 | α={0.1,10,10³,10⁵,10⁷}；κ={0.05,0.1,0.2,0.3,0.5,0.75,1}；λ={0.1,0.2,0.3,0.5,0.7,1,1.5,2}。每组合原 12 门，N6 420 行，S 480 行。先 U 容差 1e−6 mm，再小 κ 或 λ、大 α、低动作率、小编号。空分数时 12 行均 +∞。 | 网格与平手固定；各系统各家族独立选，数值来自本模型；N:52–57；S:73–79；F2:29–35。 |
| 第二轮拟合物 | P10 各层中位轨迹 30×2、九切点、P3 后备、占用标记；同排除集用训练窗交叉校准残差，F0 岭在共同索引顺序的训练行以 float64 计算列均值和总体 SD，仅保留计算值 SD>0 的列；舍弃列的安全除数为 1，每次应用均将其标准化值置零。每个岭独立保存列均值、安全除数、保留掩码、60 维目标均值及 36×60 系数；N6 层轴和幅度、S 独立 α/λ。N6-1se 只改阈值，M1/M2 只继承已选本系统 N6。 | 误差由本系统 dev 授权生成；绝非无标签常数。F2:28–35,41–53；R:58–66,121–125。 |
| §2.1 C-med, N6, S; N6-1se, M1, M2; H_cv/G_direct/P_del | Carry H endpoints and descriptive roles; fit each on MTR's development data, freeze before held-out inputs. N6 and S are prespecified, not reselected among alternatives on MTR dev. | Own blind final fits → held-out prediction-time actions → single-join reader. Separates frozen correction, selection and calibration. |
| §2.1 W-N6 and W-S, system/recording matching; A-S; allocation differences | Carry matched action counts, finite pools, shortage NA and same-S-firing exact mean. | Frozen P_diff, actions and matching maps → five matched contrasts and allocation table. Separates targeting windows, distributing interventions across days and choosing actions. |
| §2.2 O1–O21 and second-round B1–B3 | Carry endpoint hierarchy, coverage, O3 original grid IDs, O4 blind cuts, O5/O13 difficulty×L, O8 speed, O10 ranking, O16 forced-abstention counts, O19 donors, O20 allocations, O21 rebuild; other IDs retain their cross-referenced roles. Adjusted/unadjusted correlations use identical finite windows. | Frozen fits, history and safe keys then authorized scores → held-out descriptive reader. Does not reselect windows using realized J. |
This section completes the scientific outcome map excluded from the MTR design signature. Its signature covers nuPlan development and the later held-out round, together with the nuPlan definitions and adopted choices in §§1–7 and §11 on which these readings depend. It does not sign Annex W or authorize any label access. Final cross-family review precedes the owner's signature of these exact bytes. WOMD has the distinct signature scope in Annex W and §11. [C02][N01]

## J. Earlier sensitivity calculations, included for independent review
The following is scientific code with infrastructure omitted, not an instruction to execute. 'same' checks numerical equality, 'out' prints, g maps aggregate inputs in A–H. Vals order x=W1, y=W4, d=W2, T=chosen vs uniform, da=on A, O=off A, to=absolute Y off A, u,v=positive/negative Y off A, aa,bb=net improvement and avoidance on A, hx,hy=negative amounts vs C, p,q,ca,cb=signed positive and negative pieces in separate improvement and loss-avoidance columns (see D). Variable K in this example is the key for 07. Counts (n18,n19,n20) describe synthetic masses of windows in days of sizes 18,19,20. A=S fires, F=N6 fires, I=both, U=S only, Z=N6 only. d1,d2 can denote different quantities in local code than in the displacement table. The quote refers to the aggregate dictionaries above. This toy checks a subset of constraints. No synthetic datum is an observation. For the demonstration with r, 64 is illustrative. The r below refers to the correction before interpolation, not a new gate.
def measures(i):
    k=keys[i];geo=g['geometry']['systems'][k];z=geo['groups']
    x,y,d,T,da,O,to,u,v,aa,bb,hx,hy,p,q,ca,cb=vals[i]
    gp=x+hx-p;gm=hx-cb;c=ca-u;q0=q-v
    c1,c2=geo['cuts']
    z1,z2=z['V_prime'],z['V_double']
    m1,m2=[b['acted_U']/b['acted_per_mm'] for b in (z1,z2)]
    h1,h2=[b['group_U']/b['group_per_mm'] for b in (z1,z2)]
    r1,r2=[b['pi']*get(k,'S') for b in (z1,z2)]
    x1=z1['group_U'];d1=z['V']['group_U'];d2=z2['group_U']
    out(k,'Y in G1 and A excluding G1',x1-d1,y+O-x1+d1)
    return locals()
v6=measures(0);v7=measures(1)
def diff(a,*bs):
    z=tuple(i-sum(j) for i,*j in zip(a,*bs))
    assert min(z)>=0
    return z
def wt(v):return sum(x/(243*t) for x,t in zip(v,[18,19,20]))
# Exact algebraic allocation from the checked B3 version zero, with an extension to the off-gate.
def part(a,*b):return r['diff'](a,*b)
def build(v):
    x,y,d,da,u,vv,gp,gm,c,q0,p,cb,c1,c2,m1,m2,h1,h2,x1,d1,d2=[v[t] for t in
        'x y d da u v gp gm c q0 p cb c1 c2 m1 m2 h1 h2 x1 d1 d2'.split()]
    A=(176,19,1861); F=(224,19,2728); I=(126,19,1261)
    H=(45,0,366);K=(59,0,352);W=(40,0,350)
    U=part(A,I);Z=part(F,I);R1=part(H,W);R2=part(K,W);R0=part(I,W,R1,R2)
    ss=(0,0,320);uu=(25,0,360)
    cells={}
    # X and D are amounts; a and b are d1 and d2 amounts. Z has no d2 in V.
    def add(n,sz,X,D,a,b,strict=(0,0,0)):
        part(sz,strict)
        cells[n]=(sz,wt(sz),X,D,a,b,strict)
    for nm,num,xx in [('U+',uu,p),('U-',part(U,uu),-cb)]:
        add(nm,num,xx,xx,12.4*wt(num)/wt(U),12.4*wt(num)/wt(U))
    add('R1',R1,0.,0.,200*wt(R1),c2*wt(R1))
    add('R2',R2,-(d2-d1)*c1/200,d2-d1,c1*wt(R2),200*wt(R2))
    aa,bb,cc,dd=x1+5.6,5.6,5.3,d1+5.3
    t1=h1-200*wt(R1);t2=h2-200*wt(R2)
    l1=(t1*dd-t2*bb)/(aa*dd-cc*bb);l2=(t2*aa-t1*cc)/(aa*dd-cc*bb)
    add('W+', (20,0,215),aa,-cc,aa*l1,cc*l1)
    add('W-', (20,0,135),-bb,dd,bb*l2,dd*l2)
    add('r+',ss,gp-aa,cc-c,gp-aa,c-cc,(0,0,50))
    rr=gm-5.6-(d2-d1)*c1/200
    add('r-',ss,-rr,q0-d2-5.3,rr,q0-d2-5.3)
    add('r0',part(R0,ss,ss),0.,0.,m1-sum(a[4] for a in cells.values()),m2-sum(a[5] for a in cells.values()),(0,0,208))
    # Two subsets of positive Z, one negative. Choose the decomposition so strict N6 total is exact.
    ystrict=g['data'](13)['systems'][v['k']]['N6-1se - C-med']['value']
    yp=ystrict-(gp-aa-cc+c)*50/320
    assert 0<yp<u
    za=(18,0,582);zb=(31,0,151)
    add('Z1',za,0.,-yp,0.,0.,za)
    add('Z2',zb,0.,yp-u,0.,0.)
    add('Z3',part(Z,za,zb),0.,vv,0.,0.)
    assert tuple(map(sum,zip(*[s[0] for k,s in cells.items() if k.startswith('Z')])))==Z
    return cells
cells=build(v7)
def pos(x):return max(x,0.)
def mean_abs(a,b):return (abs(a[0]-b[0])+abs(a[1]-b[1]))/2
def mul(a,r):return a[0]*r,a[1]*r
origin=(0.,0.)
def geometry(nlength,y):
    assert nlength+1.e-9>=abs(y)
    return (max(0.,nlength+y),max(0.,nlength-y))
def amount(n,rho,world,step=64.):
    # Each component stands for 15 scoring frames, with the other coordinate always zero.
    sz,w,X,D,aa,bb,t=cells[n]
    y=(X-D)/w
    if n.startswith('U'):
        N=origin;S=geometry(aa/w,X/w);target=(S[0],0.)
    elif n.startswith('Z'):
        N=geometry(step,y);S=origin
        target=(N[0],0.) if world=='linear' else mul(N,(step+y)/(2*step))
    else:
        N=geometry((aa+bb)/w,y);S=mul(N,aa/(aa+bb));target=(N[0],0.)
    base=mean_abs(origin,target)
    same(base-mean_abs(S,target),X/w)
    same(base-mean_abs(N,target),y)
    if not n.startswith('Z'):
        same(mean_abs(origin,S),aa/w);same(mean_abs(N,S),bb/w)
    gain=base-mean_abs(mul(N,rho),target)
    return gain,base,N,S
# Verify the same movement vectors, base losses and endpoint gains, in both worlds.
K=v7['k'];rates=g['rates'][K]
for arm,ids in [('S',[n for n in cells if not n.startswith('Z')]),('N6',[n for n in cells if not n.startswith('U')]),('N6-1se',list(cells))]:
    counts=[cells[n][6 if arm=='N6-1se' else 0] for n in ids]
    assert sum(map(sum,counts))==rates[arm]['acted']
    same(sum(map(wt,counts)),rates[arm]['day_equal_rate'])
    out('Toy match',arm,sum(map(sum,counts)),sum(map(wt,counts)))
strict=sum(wt(row[6])*(row[2]-row[3])/row[1] for row in cells.values())
same(strict,g['data'](13)['systems'][K]['N6-1se - C-med']['value'])
pairs=[(row[2],row[2]-row[3]) for row in cells.values()]
def signs(x,y):
    a=pos(x)-pos(y);b=pos(-y)-pos(-x)
    return x,y,x-y,pos(-x),pos(-y),pos(a),pos(b),pos(-a),pos(-b)
for actual,expected in zip(map(sum,zip(*(signs(x,y) for x,y in pairs))),[v7[k] for k in 'x y d hx hy p q ca cb'.split()]):same(actual,expected)
A=[row for n,row in cells.items() if not n.startswith('Z')]
same(sum(row[3] for row in A),v7['da'])
for idx,cut,total,top,num,pi,d in [(4,v7['c1'],v7['m1'],v7['h1'],411,v7['r1'],v7['d1']),(5,v7['c2'],v7['m2'],v7['h2'],411,v7['r2'],v7['d2'])]:
    high=[row for row in A if row[idx]/row[1]>cut+1e-7]
    assert sum(sum(row[0]) for row in high)==num
    same(max(row[idx]/row[1] for row in A if row not in high),cut)
    same(sum(row[idx] for row in A),total);same(sum(row[idx] for row in high),top)
    same(sum(row[1] for row in high),pi);same(sum(row[3] for row in high),d)
    if idx==4:same(sum(row[2] for row in high),v7['x1'])
for n in cells:
    L0=amount(n,0.,'linear');R0=amount(n,0.,'curved')
    same(L0[1],R0[1]);assert L0[2:]==R0[2:]
    same(amount(n,1.,'linear')[0],amount(n,1.,'curved')[0])
    if not n.startswith('U'):
        u=L0[2];length=mean_abs(u,origin);axis=mul(u,1/length)
        same(mean_abs(axis,origin),1.)
        out('Synthetic tier',n,'count and strict count, length, two normalized x components',sum(cells[n][0]),sum(cells[n][6]),length,*axis)
# A feasible order of synthetic layers across three speed bands: Z3,Z2,r0,R1,R2,W-,W+,Z1,r+,r-.
# Only the global raw speed-by-action counts are checked. Not a fit to speed stratified means.
allocation=[{'Z3':783,'Z2':182,'r0':121},{'r0':213,'R1':21,'R2':21,'W-':155,'W+':235,'Z1':127},{'Z1':473,'r+':320,'r-':320}]
for n in cells:
    if not n.startswith('U'):assert sum(x.get(n,0) for x in allocation)==sum(cells[n][0])
for b,row,s in zip(['v0<0.5','0.5<=v0<5','v0>=5'],allocation,[19,97,534]):
    total,ns,nf,*_=g['row'](g['speed']['bands'][b][K])
    assert sum(row.values())==nf and sum(cnt for name,cnt in row.items() if not name.startswith('Z'))+s==ns
    out('Synthetic speed counts n A F: ',b,total,ns,nf)
assert sum([19,97,534])==650
mass=sum(row[1] for n,row in cells.items() if n.startswith('Z'))
out('07 toy: strict, Z weight, abs loss+gain on Z, C-to-N length on Z for exact half-step tie',strict,mass,v7['to'],(2*v7['x']-v7['y']+v7['to'])/mass)
def net(rho,world):
    active=off=0.
    for n,row in cells.items():
        amt=row[1]*amount(n,rho,world)[0]
        if n.startswith('Z'):off+=amt
        else:active+=amt
    return active+off,active,off
for rho in (0.,.25,.5,.625,.75,1.):
    x,y,z=net(rho,'linear');xx,yy,zz=net(rho,'curved')
    same(x,v7['y']*rho);same(y,yy)
    if rho==.5:
        same(xx,.5*(v7['y']+64*mass-v7['to']))
        assert x<v7['x']<xx
    out('Toy r, N_linear, N_curved, on A (both), off A linear, off A curved, S minus curved',rho,x,xx,yy,z,zz,v7['x']-xx)
out('07 r=half D_A, O in second example',v7['x']-net(.5,'curved')[1],-net(.5,'curved')[2])
out('Synthetic only. No fit to real P10 values, joint strata, day-specific outcomes, candidate generation, or other arms.')
Python 3.9.13 stdlib. All contributions on the full vehicle-day denominator, mm.
LCM; d*LCM max; smallest spacing; spacing / float64 step at 1 232792560 56568592080 1.7677654034341e-11 79613.0761218425
06 grid residual count, max rate residual, max fraction of lattice spacing 92 1.1102230246252e-16 0.0000076294
Toy (n, acted) ((2, 1), (2, 1), (6, 3)) N A rate 10 5 0.5000000000
Toy (n, acted) ((2, 1), (4, 2), (4, 2)) N A rate 10 5 0.5000000000
fit W1 W4 W2 strict strict_gap; half linear reference, required bonus to tie W1, half necessary for ANY uniform match, half necessary for r<=1/2; balanced a, necessary U(a)
20261006 6.5878849716 1.5873645821 5.0005203895 1.6390935660 4.9487914056 0.7936822911 5.7942026806 3.2939424858 4.0876247769 0.5684893449 3.7451424115
20261006 if ANY shorter uniform step ties S: lower envelope for previous grid g(b), gap vs original, by b in [.5,.6,2/3,.75] 2.8374946795 1.2501300974 1.7065779037 2.0002081558 1.6668401298 1.2501300974
20261006 D+ D- |D| and N6 on I: positive amount, loss amount 23.1691166686 18.1685962791 41.3377129477 16.4506786733 14.6766054553
20261007 7.4107971415 2.8658553221 4.5449418195 3.8480669837 3.5627301578 1.4329276610 5.9778694805 3.7053985708 5.1383262318 0.6198527055 4.5936026583
20261007 if ANY shorter uniform step ties S: lower envelope for previous grid g(b), gap vs original, by b in [.5,.6,2/3,.75] 3.7053985708 0.8395432487 0.8395432487 1.5806229628 1.5149806065 1.1362354549
07 if gap only reduced to Delta: guaranteed lower bound for g(b)-W4 at previous grid (b=.5,.6,2/3,.75) -0.7530692541 -0.3305120405 -0.0488072315 0.3033237798
07 q=W1-Delta; U(.5) necessary for any r; U(.5) to reach q directly; minimum additional value vs chord, any r and half itself 4.2255721359 2.1127860679 4.2255721359 0.6798584069 2.7926444749
07 strict gate separate: U(.5) to rule out any fixed proportion matching S, half-step required extra vs strict chord 3.7053985708 5.4867636497
07 O3 increase / W2 and remaining gap above Delta 0.2161109428 0.3775051522
20261007 D+ D- |D| and N6 on I: positive amount, loss amount 22.5118145098 17.9668726903 40.4786872001 24.4693685330 20.8667774199
20261008 4.9728248199 3.1357973266 1.8370274933 3.0949152402 1.8779095797 1.5678986633 3.4049261566 2.4864124100 4.0543110733 0.7302397455 3.6313543308
20261008 if ANY shorter uniform step ties S: lower envelope for previous grid g(b), gap vs original, by b in [.5,.6,2/3,.75] 2.4864124100 -0.6493849167 -0.6493849167 -0.1521024347 0.1794192200 0.4592568733
20261008 D+ D- |D| and N6 on I: positive amount, loss amount 14.6544447215 12.8174172282 27.4718619497 17.2580493373 14.0583234109
average 6.3238356444 2.5296724103 3.7941632341 2.8606919300 3.4631437144 1.2648362051 5.0589994392 3.1619178222 4.4267540273 0.6250085338 3.9524512443
average D+ D- |D| and N6 on I: positive amount, loss amount 20.1117919666 16.3176287325 36.4294206991 19.3926988479 16.5339020954
Grid example. kappa, positive gain (same distribution) [(0.05, 0.05), (0.1, 0.1), (0.2, 0.2), (0.3, 0.3), (0.5, 0.5), (0.75, 0.75), (1.0, 0.8), (0.9, 0.9)]
previous grid fraction when not minimum 0.5000000000 0.5000000000 0.6666666667 0.6000000000 0.6666666667 0.7500000000
07 scaling toy: step, peak r, peak value and full value, max on grid for minimum selected kappa 11.9557389610 0.6198527055 7.4107971415 2.8658553221 2.8658553221
Interior-point inequality on tent examples OK
Toy menu target, winner, score, realized gain 1.9990000000 1.0000000000 1.0000000000 1.0000000000
Toy menu target, winner, score, realized gain 2.0010000000 3.0000000000 1.0020000000 -1.0000000000
20261006 L: H1 H2 H3 and D1 D2 D3 52.9274950736 70.8475286157 83.2545000480 5.3961582995 8.8268384635 7.2269477242
20261007 L: H1 H2 H3 and D1 D2 D3 47.8011301345 75.4157731547 91.7724931717 6.1120177904 0.6297474545 8.1999562902
20261008 L: H1 H2 H3 and D1 D2 D3 58.3634990940 90.2038941589 96.0110848307 6.1586479231 2.2967340377 1.6007561787
Toy match S 2056 0.4272748057
Toy match N6 2971 0.6166438043
Toy match N6-1se 858 0.1769547325
Synthetic tier R1 count and strict count, length, two normalized x components 21 0 334.3790130366 1.0000000000 1.0000000000
Synthetic tier R2 count and strict count, length, two normalized x components 21 0 355.1157171872 0.7756009215 1.2243990785
Synthetic tier W+ count and strict count, length, two normalized x components 235 0 495.7118885924 1.6646037347 0.3353962653
Synthetic tier W- count and strict count, length, two normalized x components 155 0 470.6002344259 0.1926922866 1.8073077134
Synthetic tier r+ count and strict count, length, two normalized x components 320 50 127.3993813800 2.0000000000 0.0000000000
Synthetic tier r- count and strict count, length, two normalized x components 320 0 124.4972737604 0.0000000000 2.0000000000
Synthetic tier r0 count and strict count, length, two normalized x components 334 208 85.0278170777 1.0000000000 1.0000000000
Synthetic tier Z1 count and strict count, length, two normalized x components 600 600 64.0000000000 1.3200694682 0.6799305318
Synthetic tier Z2 count and strict count, length, two normalized x components 182 0 64.0000000000 1.3773483810 0.6226516190
Synthetic tier Z3 count and strict count, length, two normalized x components 783 0 64.0000000000 0.5959070330 1.4040929670
Synthetic speed counts n A F:  v0<0.5 1639 140 1086
Synthetic speed counts n A F:  0.5<=v0<5 1190 742 772
Synthetic speed counts n A F:  v0>=5 1988 1174 1113
07 toy: strict, Z weight, abs loss+gain on Z, C-to-N length on Z for exact half-step tie 3.8480669837 0.3242569730 7.6545031854 60.4774724307
Toy r, N_linear, N_curved, on A (both), off A linear, off A curved, S minus curved 0.0000000000 0.0000000000 0.0000000000 0.0000000000 0.0000000000 0.0000000000 7.4107971415
Toy r, N_linear, N_curved, on A (both), off A linear, off A curved, S minus curved 0.2500000000 0.7164638305 6.0887593466 0.9006477783 -0.1841839478 5.1881115684 1.3220377949
Toy r, N_linear, N_curved, on A (both), off A linear, off A curved, S minus curved 0.5000000000 1.4329276610 7.9818992050 1.8012955565 -0.3683678955 6.1806036485 -0.5711020635
Toy r, N_linear, N_curved, on A (both), off A linear, off A curved, S minus curved 0.6250000000 1.7911595763 8.4305770036 2.2516194457 -0.4604598694 6.1789575580 -1.0197798621
Toy r, N_linear, N_curved, on A (both), off A linear, off A curved, S minus curved 0.7500000000 2.1493914916 7.1533191122 2.7019433348 -0.5525518433 4.4513757773 0.2574780294
Toy r, N_linear, N_curved, on A (both), off A linear, off A curved, S minus curved 1.0000000000 2.8658553221 2.8658553221 3.6025911131 -0.7367357910 -0.7367357910 4.5449418195
07 r=half D_A, O in second example 5.6095015850 -6.1806036485
Synthetic only. No fit to real P10 values, joint strata, day-specific outcomes, candidate generation, or other arms.

## K. Questions to audit. All claims in this section are hypotheses or proposals, including numeric checks. 
1. Fix C, original N6 opening mask and signed directions, projection, fitted parameters, and scored Top-1 trajectories. Put u=N6−C including zero vectors, g(r)=E[J(C)−J(C+r u)] for r in [0,1], w=W4=g(1), s=W1, W2=s−w. E uses full support as in A. No new forward pass. Goal q=s (tie) or s−Delta (erase advantage above the reference). This q is distinct from old sign-table q. Distinguish an extra predeclared arm, prior specification of a diagnostic using multiple scored r in one visit, an oracle using held-out labels, and a deployable policy. Which scientific question should be asked? Review derivations and what can be concluded without new scores, including equality/strictness, negative or small endpoints, shared r across fits vs fit-specific vs pooled fits.
2. Under only concavity, a proposed necessary value at one probe a for some r to reach q is n(a)=min(aq, (1-a)q+aw). For 0<=rho=w/q<1, half is claimed unique minimax, a*=1/(2−rho) optimal at known rho. Claimed optimal a and uncertainty widths q−n(.5), q−n(a*) by fit are (.569,3.294,2.843),(.620,3.705,2.817),(.730,2.486,1.342). Candidate interpretations: .62 uses the observed 07 endpoint, no common non-half choice helps all three; .73 applied to 06 gives 2.937 versus half 3.294. Another candidate is a=1/(2−rhohat) based on development selected N6 and S U ratio, proposed strictly better when 0<rhohat<2rho with equality at 2rho (ranges in the tie example 0–.48, .77, 1.26). AutoBot WOMD has ratio 15.406/16.615. Analyze assumptions, objectives, degree of informativeness versus magnitude of line, transfer, valid fallbacks, and a principled ex ante single-point choice. Propose any sharper result, or counterexample.
3. A competing design treats one scoring visit as permission to predeclare a grid and an upper certificate. Equally spaced points plus the development kappa ratios (check domain), including half, adjacent smaller step and continuum supremum using concavity. This has been described as removing the inconclusive region without extra forward passes. What can be certified, at what precision and cost, with what failure cases? Is there a stronger compact method or alternative statistic? Give the most useful feasible design if one number, one arm, or one more diagnostic family is allowed. Separate deterministic sample certificate, inference, post-selection, preserving held-out scope and data processing. 
4. Illustration g(r)=G r−(G−w)r², G an initial projection. Proposed G ceilings below which a uniform family can be ruled out for half / best single / continuum, by fit: (11.588,13.176,24.655), (11.956,14.822,26.429), (6.810,9.946,15.991). Discuss role and realism of this example, including what it assumes when using one observation. In a general ADE projection argument, let e=C−target framewise, d=u, p=−<e/||e||,d> (p=0 when e=0), cost Bc=min(||d||²/(2||e||),2||d||) with second option at zero. Average over frames, full support. Claimed bound p−Bc<=gain<=p, uniform maximum <=max(0,E p), per-window maximum <=E[(mean frame p)_+]. Determine exact assumptions, corner cases, cross-checks, and whether fields for other actions, origins or metrics can be reused.
5. For P10 (the ten frozen speed strata) or any fixed partition, allow r_p on each block independently. Investigate separability, support, normalizations, concavity and a test for the family. Claim: with contributions w_p, v_p at 1 and .5 on full denominator, sum of block suprema <= 2g(.5)+sum w_p^-; half-step line (q−sum w_p^-)/2 falls with refinement. Singleton lines given as −4.251,−8.826,−4.662, possibly unfalsifiable. Speed table negative N6 cell means: 06 middle −.873, 07 slow −.651, 08 slow −1.056 mm. 07 slow N6/S action rates .654/.076. Z denotes only N6 firing. Can closing the negative cells improve whole-support gain? What can this table say about P10 or Z? Distinguish increased expressivity and achieved gain. Explore tighter certification or minimal summaries and an implementable policy.
6. Development order: smaller adjacent grid b in {.5,.6,2/3,.75} purportedly strictly worse on dev if not at minimum. If an interior uniform step ties S, previous conditional hold-out gap bounds at the weakest b reported +1.250 (06, .75), +.840 (07, .5), −.649 (08, .5). For s−Delta in 07, −.753,−.331,−.049,+.303. Is a reversal implied in which cases? What about per-stratum shortening? Distinguish development-replay vs final fit parameters. No specific selected kappa is available. What do the synthetic examples substantiate, including the scale of Z errors (toy 64 vs about 116–117 mm speed-cell C/native means)? Do not treat them as reconstructions. 
7. Evaluate a proposed post-read displacement efficiency comparison. m1=E ADE(S,C); N6 displacement >=E|Y| for Y=J(C)−J(N6). Proposed (m1,s/m1,N6 upper,ratio lower,shared N6 displacement lower divided by all S displacement) by fit: (45.690,.144,.050,2.89,68.1%),(46.996,.158,.054,2.92,96.5%),(45.003,.111,.099,1.12,69.6%). Does it inform shorter step or joint firing? Check rounding, contributions, denominator and the DenseTNT schema. Consider any stronger diagnostic from already released quantities. 
8. Recommend paper emphasis and falsification conditions. Compare preserving plans unchanged with adding a short-step design only if a still-amendable future nuPlan protocol is available, e.g. MTR candidate. No actual authority to amend or add fields. Preserve registered W4/W2/W1 roles, as well as T, gate decomposition, secondary status of mechanism claims, distinction of pooled day and paired seed inference. What is the minimum evidence that could change the interpretation? Distinguish known, derived, assumed, undetermined. Identify a scientifically material overlooked point if there is one; no need for administrative or project management suggestions.
