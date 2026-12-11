# CL139 文献核对（第 7 节第 5 步）

- 方法：本机 Claude Code 的 WebSearch（标准模式）检索标题+作者，核对是否存在、作者、年份、出处。只核对存在性与书目信息，不评价内容，也不评价回复对文献的转述是否准确。
- 核对日期：2026-11-13。
- 范围：`T5\cl136_external_views_inference\` 与 `T5\cl138_external_views_estimand\` 下四份 `response.md`（T5 = `D:\Codex\2026-10-23\task-5\`）。

## 每份回复引用了哪些文献

| 回复 | 引用文献 |
|---|---|
| cl136 / response_codex/response.md | 无具体文献引用 |
| cl136 / response_fable51/response.md | Cameron, Gelbach & Miller 2011；Owen 2007；Owen & Eckles 2012 |
| cl138 / response_codex/response.md | 无具体文献引用 |
| cl138 / response_fable51/response.md | Abadie, Athey, Imbens & Wooldridge (Econometrica 2020)；“classical Neyman conservative-variance argument”（未给年份与出处，见下文） |

## 核对表

| # | 回复中的写法（出现位置） | 是否存在 | 作者 | 年份 | 出处 | 与回复所写是否一致 | 来源 |
|---|---|---|---|---|---|---|---|
| 1 | “Cameron, Gelbach & Miller 2011”（cl136 fable51，Q2-B） | 存在 | A. Colin Cameron, Jonah B. Gelbach, Douglas L. Miller | 2011 | Robust Inference With Multiway Clustering. *Journal of Business & Economic Statistics* 29(2):238–249, DOI 10.1198/jbes.2010.07136（前身为 2006 年 NBER Technical Working Paper 327） | 一致（作者、年份；回复未写期刊） | [EconPapers](https://econpapers.repec.org/RePEc:taf:jnlbes:v:29:y:2011:i:2:p:238-249)，[EconBiz](https://www.econbiz.de/Record/robust-inference-with-multiway-clustering/10010825868) |
| 2 | “Owen 2007”（cl136 fable51，Q2-C） | 存在 | Art B. Owen | 2007 | The pigeonhole bootstrap. *Annals of Applied Statistics* 1(2):386–411, DOI 10.1214/07-AOAS122 | 一致（作者、年份；回复未写标题与期刊） | [Project Euclid](https://www.projecteuclid.org/euclid.aoas/1196438024)，[arXiv 0712.1111](https://arxiv.org/pdf/0712.1111) |
| 3 | “Owen & Eckles 2012”（cl136 fable51，Q2-C） | 存在 | Art B. Owen, Dean Eckles | 2012 | Bootstrapping data arrays of arbitrary order. *Annals of Applied Statistics* 6(3):895–927, DOI 10.1214/12-AOAS547 | 一致（作者、年份；回复未写标题与期刊） | [Project Euclid](https://projecteuclid.org/euclid.aoas/1346418567)，[arXiv 1106.2125](https://arxiv.org/pdf/1106.2125) |
| 4 | “Abadie, Athey, Imbens & Wooldridge (Econometrica 2020)”（cl138 fable51，开头与 §2） | 存在 | Alberto Abadie, Susan Athey, Guido W. Imbens, Jeffrey M. Wooldridge | 2020 | Sampling-Based versus Design-Based Uncertainty in Regression Analysis. *Econometrica* 88(1):265–296, DOI 10.3982/ECTA12675 | 一致（作者、年份、期刊） | [Econometric Society](https://www.econometricsociety.org/publications/econometrica/2020/01/01/sampling-based-versus-design-based-uncertainty-regression)，[EconPapers](https://econpapers.repec.org/RePEc:wly:emetrp:v:88:y:2020:i:1:p:265-296) |
| 5 | “the classical Neyman conservative-variance argument”（cl138 fable51，开头与 §2） | 不可核对 | — | — | — | 回复只提到 Neyman 这一论证，未给出文献、年份或出处，因此没有可核对的书目条目；未检索，不作判断 | — |

## 未纳入的

- 两份回复里出现的 “CR2/CR3”、“BCa”、“bootstrap-t”、“REML” 等是方法名，不是文献引用，未核对。
- cl138 fable51 里关于 nuPlan 的事实（四个城市、日志名中的 `veh-NN`）被回复自己标为“own knowledge”，不是文献引用，未核对。
