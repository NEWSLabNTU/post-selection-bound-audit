"""Split the bodies opened by the three stopped finders into reading lists and write the round-3 workflow script."""
import io,json,os,re,sys
sys.stdout.reconfigure(encoding='utf-8')
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W=os.path.join(R,'records')
src=io.open(sys.argv[1],encoding='utf-8').read()
def words(k):
    for f in ('text.txt','html.txt'):
        p=os.path.join(R,'fulltext',k,f)
        if os.path.exists(p): return os.path.getsize(p)
    return 0
carded=set(re.findall(r'^@([^|\s]+)\|',''.join(io.open(os.path.join(W,'main','cards',f),encoding='utf-8').read() for f in os.listdir(os.path.join(W,'main','cards')) if re.match(r'c\d_',f)),re.M))
for who in ('g4_llm','g5_vision','g8_ab_cites'):
    keys=[]
    for l in io.open(os.path.join(W,'searchlog',who+'.jsonl'),encoding='utf-8'):
        r=json.loads(l)
        if r['kind']=='open' and r.get('key') and r['key'] not in keys: keys.append(r['key'])
    ok=[k for k in keys if words(k)>8000]; bad=[k for k in keys if k not in ok]
    h=(len(ok)+1)//2
    for i,part in enumerate((ok[:h],ok[h:]),1):
        io.open(os.path.join(W,f'r3_keys_{who}_{i}.txt'),'w',encoding='utf-8',newline='\n').write('\n'.join(k+('\tcarded' if k in carded else '') for k in part)+'\n')
    print(who,'readable',len(ok),'no body',len(bad),'carded already',sum(k in carded for k in ok)); print('   no body:',' '.join(bad)[:500])
s=src
s=re.sub(r"export const meta = \{.*?\n\}\n",'''export const meta = {
  name: 'novelty-round3-finish',
  description: 'Finish the three finders that were stopped (LLM, vision, citation steps) and follow two new veins: calibration transfer, and fixed controllers / missing modalities / world models',
  phases: [{ title: 'Finish', detail: 'read saved bodies, then search the remaining gaps' }],
}
''',s,count=1,flags=re.S)
s=s.replace('You are one of eight literature finders in a SECOND round.','You are one of eight literature finders in a THIRD and last round.').replace('Round 1 already opened 565 papers; your job is to fill named gaps.','Rounds 1 and 2 already opened over 800 papers; your job is to fill named gaps. Aim to finish within about 25 minutes: read first, search second.')
i=s.index('const F = ['); 
seedread="READING LIST: ${ROOT}/records/r3_keys_%s_%d.txt holds keys of papers a colleague already downloaded (fulltext/KEY/text.txt or html.txt) but never reported. Go through ALL keys in that file; lines marked 'carded' are done and need no report. Do not download them again. For each: read title/abstract, then the experiment tables, ablations and baselines, and decide whether one table holds both an input-side arm and an output-side arm that use the same information or scorer. Report every one in opened (scope by field). Batch: print the relevant lines of several papers in one Bash command. THEN, with the remaining time, search the gaps: %s"
gaps={
('g4_llm',1):"kNN vote or label statistics on the SAME neighbours that are used as demonstrations; prompt selection by a quality estimator vs reranking responses with the same estimator.",
('g4_llm',2):"label-bias correction of outputs vs balanced or bias-aware demonstration selection; reranker used as the answerer vs as context selector; answer-level voting vs context selection with the same relevance scores.",
('g5_vision',1):"active feature acquisition where the surrogate itself predicts; sensor/view/modality selection with a control that does not go through the frozen model; context features added to a detector vs rescoring its output.",
('g5_vision',2):"image enhancement before a frozen recogniser vs correcting its outputs; frozen GNN: edge pruning/neighbour selection vs output smoothing; recommender: history item selection vs reranking with the same scorer; spurious-feature masking vs subtracting its estimated effect from the prediction.",
('g8_ab_cites',1):"ONE scorer or loss predictor that both picks the input transformation/candidate input for a frozen predictor and corrects or reweights its output (learned loss for test-time augmentation and its citers).",
('g8_ab_cites',2):"reward model/critic/quality estimator used both to choose among inputs or prompts and to rerank or correct outputs of a frozen generator, tabulated together.",
}
rows=[]
for (who,n),g in gaps.items():
    rows.append((f'h{who[1:]}{n}',{'g4_llm':'2','g5_vision':'3','g8_ab_cites':'3'}[who],seedread%(who,n,g)))
rows.append(('h9_nir','3',"CALIBRATION TRANSFER and instrument standardisation (chemometrics, NIR/Raman/MIR spectroscopy, electronic nose, gas sensors, biosensors, clinical assay harmonisation). A fixed master model is applied on a second instrument. Input side: correct the SPECTRA or sensor signals (direct standardisation, piecewise direct standardisation, Shenk-Westerhaus clone, drift compensation). Output side: slope/bias (skew) correction of PREDICTIONS, using the same transfer samples. Papers seem to ask explicitly when the simple output correction is enough: Bouveresse, Hartmann, Massart, Last, Prebble 1996 'Standardization of Near-Infrared Spectrometric Instruments' (10.1021/ac9510595) is closed; look for an openly posted copy (thesis chapter by Eric Bouveresse, VUB; institutional page) but never bypass a paywall. Find other papers with OPEN full text that ask or conclude whether output slope/bias correction suffices or whether the spectra must be standardised, with numbers for both and the same transfer samples; earliest first (1985-2005: Osborne & Fearn, Shenk & Westerhaus, Wang & Kowalski, Bouveresse, Dardenne, Park, Tillmann, de Noord, Feudale review 2002, Fearn review 2001; JNIRS, NIR news, USDA/ARS pages, CRA-W uploads such as www.cra.wallonie.be/uploads, theses by Igne at Iowa State (10.31274/etd-180810-2961), ETH, patents). Then recent ones (Watari 2004 title compares a new transfer method with slope/bias; Cooper 2011; Tian 2023; Kulcitki 2026; Ramanandraibe 2026 SSRN 6308430; Workman 2018 review; US6441388; US7098037; PMC articles, MDPI Sensors, arXiv). Already saved and read: dardenne2004a, lignin2022nir, pls2019subspace, zhao2019ctai, biores2022wang, pmc7728050, fearnucl14, dardenne1999cra, dardenne2004b. Also gas-sensor drift: signal-level drift compensation vs output correction with a fixed classifier/regressor; clinical prediction models: input measurement harmonisation or predictor recalibration vs output (intercept/slope) recalibration for the same new site; remote sensing: radiometric normalisation of inputs vs correcting the predicted map."))
rows.append(('h10_fixed','3',"NEW VEINS around FIXED models not covered before. (1) Fixed controller: the same learned compensator added to the REFERENCE/feedback (input of the controller) vs to its COMMAND (output); older work 1985-2010 (Jung & Hsia 1996/1997 reference compensation, Jung & Cho 2004, neural-network feedforward compensation, iterative learning control: reference-update vs feedforward-update ILC, 'serial vs parallel ILC', disturbance observer placement). (2) Missing modality or missing features with a frozen predictor: impute the input vs correct the prediction with the same remaining information (arXiv 2608.18311 citations; 2404.15161; 2605.15235; 2604.05558; 2403.09428; clinical prediction models with missing predictors at deployment, Sisk 2023; 2505.03393; 2612.05868). (3) Frozen world models and simulators: corrected action/state input vs corrected output (2612.x and earlier; sim-to-real action transformation vs state transformation; 'grounded action transformation' vs residual dynamics). (4) Speaker/speech/biometrics: normalising embeddings or features vs normalising scores with the same cohort (z-norm, t-norm, feature warping, Barras & Gauvain 2003; McLaren 2020; face recognition cohort normalisation; cepstral mean normalisation vs score-domain compensation for a fixed recogniser). (5) Reduced-order, PDE, climate emulators: input correction vs output correction of a fixed solver. (6) Machine translation and speech: pre-editing vs post-editing with the same tool or information, before 2020 too. (7) Fixed demand/transport/crop/air-quality/hydraulic models: correct inputs or outputs, asked as a question. Skip what tools/seen.py says was opened unless it was only partial."))
def js(x): return '`'+x.replace('`','\\`')+'`'
s=s[:i]+'const F = [\n'+''.join(f"  {{ who: '{w}', scope: '{sc}', seed: {js(sd)} }},\n" for w,sc,sd in rows)+']\n'+s[s.index("phase('Fill gaps')"):].replace("phase('Fill gaps')","phase('Finish')").replace("phase: 'Fill gaps'","phase: 'Finish'")
out=os.path.join(W,'main','wf_round3.js'); io.open(out,'w',encoding='utf-8',newline='\n').write(s); print(out,len(s))
