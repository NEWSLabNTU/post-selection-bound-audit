from pathlib import Path
import difflib, hashlib, re

d=Path(__file__).resolve().parent.parent
t=d.parent.parent
old=d/'DRAFT_CONTRACT_R3_20261212_r2c.md'
new=d/'DRAFT_CONTRACT_R3_20261212_r3.md'
diff=d/'DIFF_CL1035_CONTRACT_R3_DRAFT_2_TO_3.diff'
review=t/'cl1035_contract_r3_review_draft2_three_reads'/'REVIEW_CL1035_CONTRACT_R3_DRAFT2.md'
owner=t/'cl1030_owner_words_20261212_evening'/'USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md'
a04=t/'cl428_womd_addendum04_freeze'/'WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
for f,h in [(old,'e086cfe39159dd3c4ae431086a751de8e622331237f2dab5ba14c618eacce1e2'),(review,'34d0c8a8786788ff7511fe619ca69d88839780bb8fc7ae20fb6d40f0cd5acb12')]:
    print(f.name,'observed',sha(f),'expected',h)
    assert sha(f)==h
rcpt=review.with_name('CLAIMS_REVIEW_CL1035_CONTRACT_R3_DRAFT2.txt').read_text(encoding='utf-8').splitlines()
assert rcpt[-1]=='RESULT: PASS' and rcpt[1]=='draft sha256 after fill: '+sha(review)
o=owner.read_text(encoding='utf-8').splitlines()
assert o[4]=='同意曲线另读一次真值' and '三次读取的次序写成统筹的建议经负责人同意' in o[17]
src=old.read_text(encoding='utf-8')
s=src.splitlines()
def part(n,x,y):
    assert s[n-1].count(x)==1,(n,x)
    s[n-1]=s[n-1].replace(x,y)
def row(n,start,x):
    assert s[n-1].startswith(start),(n,start)
    s[n-1]=x
row(1,'# NDPNet','# NDPNet/DenseTNT WOMD 分析合同 r2 → r3 改动草稿第三稿（CL1035，未冻结）')
row(8,'本稿只按','本稿接续已交付的第二稿，仅按 CL1035 写明每颗三次读取并整理 K2 英文句的排版；不改现有各稿。派发与相邻 PASS 回执相符，未见第 2 节理由与原件矛盾。只改文字；未运行实验、读取真值、启动噪声生产或重算前向。交统筹核改动；由统筹送跨族复审，再请负责人批准确切字节。[C219][C220][N02]')
part(16,'C210–C218','C210–C222')
part(69,'and noise is produced afterwards and read in a separate read per seed (K1 and the section "Truth-read order").','and noise production follows main-ledger production, not access to the main readings. Under the coordinator’s sequence accepted by the owner [C219][C220][C221], each seed has at most three reads in order: main readings, the registered 0.1 m noise reading subset, and display-only curves (K1 and T1–T4).')
part(117,'and scored in a separate authorized read per seed (truth-read order T1–T3);','and scored in separate authorized reads for the reading subset and the display-only curves (T1–T4);')
part(138,'[C210][C211][C212]','[C219][C211][C212]')
a=a04.read_text(encoding='utf-8').splitlines()
p=a[243].removeprefix('   > ').replace('14L','31L')
q=a[247].removeprefix('   > ').replace('√14','√31')
assert s[140]==p and s[141]=='[C210][C212] “'+q+'”'
s[141]=q
part(227,"replaced by T1–T3 under the owner's 2026-12-11 rulings, and the departure is disclosed with these readings [C57][C58]","replaced by the T1–T4 sequence of up to three reads per seed under the owner’s rulings of 2026-12-11 and 2026-12-12; disclose the deviation with these readings [C57][C58][C219][C220][C221]")
part(228,"K2, the streams, gates and thresholds are fixed by this contract before the first main truth read; record and disclose for each seed whether its noise seal occurred before or after its own main truth read. No assumption is made that main readings are known during noise production [C210][C215]","K2, the random streams, amplitudes, display form for the curves, gates and thresholds are fixed by this contract before the first main truth read. For each seed, record and disclose whether its reading-subset seal preceded or followed its own main read, and separately whether each named curve seal preceded or followed its own main read and its own noise read. No assumption is made that main readings are known during noise production [C210][C215][C219][C220]")
row(229,'| T3 |','| T3 | The second read per seed is independently released and logged. Score only the sealed registered reading subset from T2: N1 and N1b at 0.1 m and N2 at 0.01 and 0.1 m, including the registered readings and candidate-matched versions that depend on those products. It follows that seed’s main read and does not wait for curve production or sealing [C57][C58][C219][C220] | Before opening the first seed of the model for this read, require accepted pass receipts and verified digest-bound positive seals for the reading subset of all three registered seeds of that model; bind the sealed named subset and require its separate release and access entries [C67][C216][C219] | A seed failing the usability gate makes the registered three-seed noise readings not applicable [C02][C69]. Cross-seed quantities use saved authorized scalars only; no truth reopen. One run per authorized read; stop on failure, no rerun with changed code [C66][C100][C219] |')
row(230,'| T4 |','| T4 | Display-only N1 and N1b curves at 0.3, 1.0 and 3.0 m are the third read per seed, after that same seed’s noise read, with separate release and a separate access entry. Curves enter no reading rule [C219][C220][C217] | Before opening the first seed of the model for the curve read, require accepted pass receipts for all three registered seeds of that model and verified digest-bound seals for the curve blocks named in the pre-read inventories. If a scope omits a curve block, fix that scope before release, independently of observed readings [C216][C219] | At most three reads per seed. A product not both sealed and named at its authorized access stays unscored unless the owner separately rules; later arrivals are not grounds for another read. All three reads write only authorized scalars (and permitted identity keys), not truth coordinates or frame-level error vectors; cross-seed work never reopens truth. One run per authorized read; stop on failure, no rerun with changed code. Round two remains required, belongs to T1 and reuses the main ledgers. An unavailable noise product limits only its own comparison and does not delay the main reading [C02][C66][C89][C100][C219] |')
row(234,'- T1 对 A04','- T1 对 A04 的偏离：A04 原为每颗一次，噪声闸先于任何真值读取；补充 02 为两个新模型先分主读数、噪声读数，本稿再依 CL1035 写明每颗至多三次并披露。负责人原话仅“同意曲线另读一次真值”；主读数 → 0.1 m 噪声读数 → 曲线，是统筹建议、经负责人同意。[C65][C66][C67][C202][C219][C220][C221]')
part(248,'noise consumers receive truth in the separate noise read (T3) [C57][C58]','read the noise subset under T3 and the display-only curves separately under T4 [C57][C58][C219]')
part(262,'scoring uses a separate authorized access (T1–T3) [C57][C58][C210]','scoring uses separate authorized accesses for the reading subset and the display-only curves (T1–T4) [C57][C58][C210][C219]')
part(287,'C210–C218','C210–C222')
row(296,'- **R1-4','- **R1-4 第二次噪声读取与第三次曲线读取，两个独立入口**：[C219][C220] 噪声入口在本颗主读取之后。第一颗打开前核本模型三颗闸签收的通过回执、读法子集正幅封存摘要与逐颗清单，以及独立放行和访问项；只评分封存列名的 N1/N1b 0.1 m 与 N2 0.01/0.1 m，不等曲线、不含 O，按登记照旧算读法及其候选数匹配版 [C60][C02][C216]。曲线入口在本颗噪声读取之后。第一颗打开前核本模型三颗闸通过回执与清单内曲线块的封存摘要、曲线单独放行和访问项；只评分封存列名的 N1/N1b 0.3、1.0、3.0 m 展示块，曲线不进读法。若缺块，放行前按与已见读数无关的规则确定范围；未封存列名的产物不得补读，除非负责人另裁。两入口只写获准的标量与允许的身份键，不写真值坐标或逐帧误差向量 [C66][C217][C219]。')
row(297,'- **R1-5','- **R1-5 联合**：三颗主读取齐时走原联合路径；原入口要求三份完成的种子状态记录 [C83]。三颗噪声读取齐后，用已保存的标量另算登记的噪声联合与 T′、S′ 等跨种子量，不再读真值 [C02][C65][C66][N04]。曲线若逐颗展示，不另跑联合；仅当放行前写定的展示形式包含跨种子的量时，在三颗曲线读取齐后用已存获准标量汇总，不读真值，也不重算噪声读法 [C217][C219]。')
row(298,'- **R1-6','- **R1-6 访问记录**：每颗的主读取、噪声读取、曲线读取分三种，各为独立放行和访问条目，写明类型；未放行或不适用的不产生该类访问记录。分别记录并披露每颗、每项封存与该颗主读取及噪声读取的先后，按 T2 [C57][C58][C219][C220]。')
row(304,'2. **T1','2. **T1 对 A04 的偏离**：A04 原为每颗一次，噪声闸先于任何真值读取 [C66][C67]。两个新模型改为每颗至多三次，主读数、噪声读数与曲线依次、独立放行及记访问；偏离在 T1 披露，由统筹冻结时记台账。[C210][C219][C220][C221]')
part(309,'- 全文读过：','- 第二稿的既有全文阅读记录：')
part(310,'- 按节读过：','- 第二稿的既有分节阅读记录：')
part(311,'- 只核了被引的单行：','- 第二稿的既有单行核对记录：')
row(312,'- 没读','- 本轮前提：CL1035 全文及相邻 PASS（决定 8–9 的范围）[C219][C223]；比对第二稿（正文引用和原有规格）[C224]；负责人原话快照（读取次序的批准来源）[C220][C221]；A04 两句原文、访问与标量条款（逐字替换及范围）[C211][C212][C66][C216]；噪声冻结登记的曲线展示条款 [C217]。核对纪律 v4 用于本轮核对；生成脚本为工具。未读原始真值、服务器记录或模型实现全文，未打开任何生产产物。本轮只交第三稿和差异；冻结前仍由统筹完成 CL1035 §4 所列的完整阅读。 [C219][N02]')
changes=r"""C219 | sha | T5\cl1035_contract_r3_review_draft2_three_reads\REVIEW_CL1035_CONTRACT_R3_DRAFT2.md | 34d0c8a8786788ff7511fe619ca69d88839780bb8fc7ae20fb6d40f0cd5acb12
C220 | ruling | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 5 | contains "同意曲线另读一次真值"
C221 | line | T5\cl1030_owner_words_20261212_evening\USER_INSTRUCTION_20261212_1944_CURVES_SEPARATE_READ.md | 18 | contains "三次读取的次序写成统筹的建议经负责人同意"
C222 | line | T5\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_v1_0_FROZEN.md | 92 | contains "更大幅度的 ρ 只作曲线展示"
C223 | output | T5\cl1035_contract_r3_review_draft2_three_reads\CLAIMS_REVIEW_CL1035_CONTRACT_R3_DRAFT2.txt | regex ^RESULT: PASS$ | exactly 1
C224 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\contract_r3\DRAFT_CONTRACT_R3_20261212_r2c.md | e086cfe39159dd3c4ae431086a751de8e622331237f2dab5ba14c618eacce1e2"""
assert s[-1]=='\x60\x60\x60'
s[-1:-1]=changes.splitlines()
dst='\n'.join(s)+'\n'
assert not any(f.exists() for f in (new,diff))
print('K2 canonical sentences',int(s[140]==p)+int(s[141]==q),'expected 2')
assert len(re.findall(r'^\| T[1-4] \|',dst,re.M))==4
print('T1–T4 rows',4,'expected 4; numerical text in T2 unchanged')
assert '12,294,492 forwards (3.7264 times the main ledger) and the curves 17,978,760 (5.4493 times)' in s[227]
new.write_bytes(dst.encode('utf-8'))
diff.write_bytes(''.join(difflib.unified_diff(src.splitlines(keepends=True),dst.splitlines(keepends=True),fromfile=old.name,tofile=new.name)).encode('utf-8'))
for f in (new,diff):print(f,sha(f),sep='\n')
