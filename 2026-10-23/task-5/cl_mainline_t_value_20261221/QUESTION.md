# Independent research consultation • evidence dossier

Please review the science of this trajectory-prediction audit for a methods-focused ML paper. Respond in Chinese. This is one self-contained consultation. You have no external files or prior context. Use only this dossier. The questions, alternative interpretations and numbers for sensitivity analyses are propositions to test. The order and wording of the packet convey no preferred answer. Independently check computations, give concise derivations and concrete counterexamples where appropriate, state what could reverse your recommendation, and separate observations, deductions, assumptions and proposals. Prioritize issues that change a scientific sentence or a consequential choice. No execution requests or changes of registrations. No requirement to agree, disagree, find a novelty, propose more experiments or fill the token budget.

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

## G. Additional context for reproducible analysis, no new observations

Let X,Y be the two actual gains over C with structural zeros. The positive parts are X+,Y+, negative magnitudes X-,Y-. a=E[X+−Y+], b=E[Y-−X-], W2=a+b. A is S's action indicator (not arm A-S). D_A=E[A(X−Y)], off_signed=E[(1−A)(X−Y)], T_off=E[(1−A)|X−Y|]. These are released realized summary components. Current gates can fire in different windows even when rate differences are small. For example in 08 by three speed bands S-count minus N6-count is −607,+217,+475. Within each recording the original-versus-difficulty single-arm exchange groups have equal weighted mass t; G/t is a difference of conditional means, not an individual causal effect. A previous symmetric split of the recording G_N−G_S difference assigned at least 73.6% to net value per exchanged pair, with the balance attributed to exchange mass. A different ordering could change that number. Claims that overall firing frequency or N6 alone accounts for the W2 pattern across three fits have been disputed. Judge such claims on these data only.

A two-by-two comparison uses s=V(S), u=V(A-S), d=D_S, q=unobserved uniform replacement on the difficulty gate at S quotas. Three proposed comparisons are equal-order marginal allocation, separate changes from q, and removing one component at a time from s. Distinguish these from the two separate steps along a single path. Published status is descriptive even where paired. A suggested treatment of T−G_S subtracts opposite marginal endpoints (e.g., about 2.254 and 1.250 mm lower projections for recording matching). It is disputed what coverage, if any, follows from a union bound. Another contrast of interest is G_N−G_S, for which one sometimes sees arguments based on marginal overlap.

For seed 07 only, an exploratory, unrun counterfactual retains all N6-1se actions (H), then enough of the intermediate band M (N6 but not 1se) to match S's total day-weighted firing rate; no per-speed, per-day or per-recording quota. Use the same actions. Ties or atom crossing a mass cutoff may require outcome-independent randomization. z,x,y denote 1se, S, N6 day-weighted rates. Compare random selection within M and descending absolute projection ranks across strata. Possible model classes include a conditional mean linear across the entire [0,y] descending weighted rank interval, a continuous monotone function concentrated on high ranks with a plateau lower down, or other shapes. These hypotheticals must obey the two observed layer totals, are not evaluated strategies, and are not the production estimand. An exploratory check suggested that to change sides of Delta the conditional gap kept-minus-dropped in M should exceed about 8.688 mm for 07 alone and 13.021 for the three-fit mean with 06,08 unmodified. Separate whole-fit choice between two existing gates from a fresh within-fit quota or per-window oracle. No re-opening or new running is allowed.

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
## I. Questions for the independent review

1. Determine which comparisons directly support which scientific claims. Compare alternative narratives that begin the mechanism section with the same-window swap comparison, with W2 relative to Delta, or with gate and fallback contrasts. Recommend an order for the mechanism section and its relation to the main endpoint hierarchy. Test uniqueness statements under the five-contrast family and wider families, including the three individual systems. Distinguish ranking, a rule that picks the top action, location in a menu, pseudo-target information, action magnitude/geometry, outgoing vs incoming identity, and evidence of performance relative to direct correction. Is a large T evidence for any or all of these? Check the interpretation of "same information." Give manuscript-ready wording and the strongest opposing interpretation.
2. Evaluate sensitivity to the uniform comparator. Could a large T be primarily a disadvantage of the comparator? Derive any sharper policy comparisons, quantitative bounds or counterexamples now available from the data. Consider doing nothing, and if relevant, mixing actions under prespecified versus context-dependent weights. Separate full-denominator and firing-conditional quantities and estimands from projections and registered bands. Which apparent comparisons are tautologies or structurally constrained? Explain what per-side and simultaneous assumptions are needed for the suggested band arguments.
3. Audit the 07 issue and what studying the internal development grid (only if separately authorized later) could change. Use the public grid pairs, exact threshold and tuning rules. Check whether development evidence about utility as a function of firing mass or threshold has restrictions from selection, discretization, ranking weights, tuning optimism and transfer, even before disclosure. Can any signs or bounds be obtained without seeing that table? State what is and is not identified by continuous monotonicity or linearity. If a later question is worth answering, identify the smallest nonduplicative summary and how different outcomes would affect a paper sentence. No alter-and-rerun requests.
4. Assess the cross-architecture claims with this division of methods, plans versus delivered fields, calibration and supports. Can the forthcoming WOMD tables address only W2 or other questions? Which of the mechanisms can actually be tested? Consider whether a statistic not explicitly named might still be derivable, and justify any impossibility. State falsifiers that would seriously change the paper. Distinguish what to publish now from what to wait for, including reasons to drop optional analysis.
5. Add your own most useful independent scientific insight if there is one, and criticize it as well. Avoid gratuitous procedures. If evidence cannot decide, name the missing contrast instead of assigning it a value. Report exact compact calculations sufficient to check your conclusions, not private deliberation. The full dossier is A–I and the numerical and implementation appendices embedded in it. End with a short scope and evidence limit statement.
