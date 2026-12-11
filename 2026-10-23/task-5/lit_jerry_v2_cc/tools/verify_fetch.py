# -*- coding: utf-8 -*-
"""主代理的抽查核实脚本（PROMPT 第 4 节硬性规定）。

对每张被抽中的卡片：用 urllib 直接打开所列页面（arXiv abs / arXiv HTML / ar5iv / 出版方页面），
去掉 HTML 标签后，在页面文本里按正则查找卡片上的关键数字与书目信息。
"命中"= 该字符串确实出现在本次取回的页面文本中；"未命中"= 没找到（可能是数字在图里、页面版本不同，
或卡片有误），需要人工看上下文。脚本不判断语义，只做字面匹配，判断写在 VERIFY_LOG.md。

用法:  python -I verify_fetch.py <cache_dir> <out_json> [card_id ...]
  cache_dir  页面缓存目录（放在交付目录之外）
只用标准库；不登录、不带任何 key；429/403/5xx 时退避重试，最多 3 次。
"""
import html
import json
import os
import re
import sys
import time
import hashlib
import urllib.request
import urllib.error

UA = "lit-review-verify/1.0 (python-urllib; academic literature check)"
LAST = {}


def fetch(url, cache_dir):
    key = hashlib.sha256(url.encode()).hexdigest()[:24]
    path = os.path.join(cache_dir, key + ".html")
    if os.path.exists(path):
        with open(path, "rb") as f:
            return 200, f.read().decode("utf-8", "replace"), True
    host = url.split("/")[2]
    wait = 3.2 - (time.time() - LAST.get(host, 0))
    if wait > 0:
        time.sleep(wait)
    status, body = None, ""
    for attempt, backoff in enumerate((0, 6, 18, 45)):
        if backoff:
            time.sleep(backoff)
        if attempt == 4:
            break
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
            with urllib.request.urlopen(req, timeout=60) as r:
                status = r.status
                raw = r.read()
                ctype = r.headers.get("Content-Type", "")
                final = r.geturl()
            LAST[host] = time.time()
            if "pdf" in ctype.lower():
                return status, "", False  # 不解析、不保存 PDF
            body = raw.decode("utf-8", "replace")
            if final != url:
                body = "<!-- final-url: %s -->\n" % final + body
            with open(path, "wb") as f:
                f.write(body.encode("utf-8"))
            return status, body, False
        except urllib.error.HTTPError as e:
            status = e.code
            LAST[host] = time.time()
            if e.code in (429, 403, 500, 502, 503, 504) and attempt < 3:
                continue
            return status, "", False
        except Exception as e:  # noqa
            status = "ERR:" + type(e).__name__
            LAST[host] = time.time()
            if attempt < 3:
                continue
            return status, "", False
    return status, body, False


def to_text(page):
    page = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", page)
    page = re.sub(r"(?is)<annotation\b.*?</annotation>", " ", page)
    m = re.search(r"<!-- final-url: (.*?) -->", page)
    final = m.group(1) if m else ""
    page = re.sub(r"(?s)<[^>]+>", " ", page)
    page = html.unescape(page)
    page = page.replace(" ", " ").replace(" ", " ").replace(" ", " ")
    page = re.sub(r"\s+", " ", page)
    return page, final


# 每项: card -> [(url, [(label, regex), ...]), ...]
A = "https://arxiv.org/abs/"
H = "https://arxiv.org/html/"
R5 = "https://ar5iv.labs.arxiv.org/html/"
SPECS = {
 "S1-01": [(A + "2301.09633", [("title", r"Prediction-Powered Inference"), ("author", r"Angelopoulos"), ("journal-ref Science", r"Science")]),
           (H + "2301.09633v4", [("Table2 316", r"\b316\b"), ("Table2 799", r"\b799\b"), ("Table2 5569", r"5,?569"), ("finite population", r"finite population"), ("Corollary B", r"Corollary\s*B\.?\s*1|Corollary\s*B1"), ("quote", r"no assumptions on the machine-learning algorithm")])],
 "S1-02": [(A + "2311.01453", [("title", r"PPI\+\+: Efficient Prediction-Powered Inference"), ("author Duchi", r"Duchi")]),
           (H + "2311.01453v2", [("power tuning", r"power tuning"), ("quote", r"never worse than either classical")])],
 "S1-04": [(A + "2403.03208", [("title", r"Active Statistical Inference"), ("author", r"Zrnic"), ("ICML in comments", r"ICML")]),
           (H + "2403.03208v3", [("85%", r"85\s*%"), ("70%", r"70\s*%"), ("80%", r"80\s*%"), ("25%", r"25\s*%")])],
 "S1-05": [(A + "2406.04291", [("title", r"Stratified Prediction-Powered Inference"), ("author", r"Fisch"), ("NeurIPS in comments", r"NeurIPS")]),
           (H + "2406.04291v2", [("Seahorse", r"Seahorse"), ("300", r"\b300\b"), ("600", r"\b600\b"), ("Neyman", r"Neyman")])],
 "S1-16": [(A + "2004.13705", [("title", r"Showing Your Work Doesn.t Always Work"), ("ACL", r"ACL")]),
           (R5 + "2004.13705", [("MeanMax", r"MeanMax"), ("Theorem 1", r"Theorem\s*1"), ("biased", r"negatively biased|statistically biased"), ("coverage ~0.7", r"0\.7\b"), ("1,000,000", r"1,000,000|10\^?6|one million")])],
 "S1-18": [("https://proceedings.neurips.cc/paper/2020/hash/e96c7de8f6390b1e6c71556e4e0a4959-Abstract.html", [("title", r"Confidence sequences for sampling without replacement"), ("authors", r"Waudby-Smith"), ("Ramdas", r"Ramdas")])],
 "S2-01": [(A + "1502.07943", [("title", r"Non-stochastic Best Arm Identification and Hyperparameter Optimization"), ("authors", r"Jamieson")]),
           (R5 + "1502.07943", [("non-stochastic", r"non-stochastic"), ("verify claim", r"verif"), ("2n+1", r"2\s*n\s*\+\s*1")])],
 "S2-02": [(A + "1603.06560", [("title", r"Hyperband"), ("JMLR", r"Journal of Machine Learning Research")]),
           (R5 + "1603.06560", [("geometric search", r"geometric search"), ("30x", r"30\s*[x×]"), ("70x", r"70\s*[x×]")])],
 "S2-03": [("https://proceedings.mlr.press/v28/karnin13.html", [("title", r"Almost Optimal Exploration in Multi-Armed Bandits"), ("authors", r"Karnin"), ("doubly-log", r"doubly[- ]logarithmic"), ("pages", r"1238")])],
 "S2-05": [(A + "1602.04589", [("title", r"Optimal Best Arm Identification with Fixed Confidence"), ("COLT", r"COLT"), ("lower bound", r"lower bound")])],
 "S2-06": [("https://proceedings.neurips.cc/paper/2011/hash/7e889fb76e0e07c11733550f2a6c7a5a-Abstract.html", [("title", r"Optimistic Optimization of a Deterministic Function without the Knowledge of its Smoothness"), ("author", r"Munos"), ("locally smooth", r"locally smooth")])],
 "S2-08": [(A + "1703.02628", [("title", r"Global optimization of Lipschitz functions"), ("authors", r"Malherbe")]),
           (R5 + "1703.02628", [("LIPO", r"LIPO"), ("quote", r"covering the whole input space"), ("AdaLIPO", r"AdaLIPO")])],
 "S2-09": [(A + "2604.24545", [("title", r"Extreme bandits"), ("authors", r"Carpentier"), ("NeurIPS 2014", r"NeurIPS 2014|NIPS 2014|2014")])],
 "S2-11": [(A + "1902.00448", [("title", r"Combinatorial Bayesian Optimization using the Graph Cartesian Product"), ("NeurIPS 2019", r"NeurIPS 2019|NeurIPS")]),
           (R5 + "1902.00448", [("21.28", r"21\.28"), ("21.37", r"21\.37")])],
 "S2-12": [(A + "2102.07188", [("title", r"Think Global and Act Local"), ("ICML 2021", r"ICML")]),
           (R5 + "2102.07188", [("1130", r"1130"), ("3330", r"3330"), ("250 queries", r"\b250\b")])],
 "S2-16": [(A + "2012.07127", [("title", r"Accelerating high-throughput virtual screening through molecular pool-based active learning"), ("DOI", r"d0sc06805e")]),
           (R5 + "2012.07127", [("97.7", r"97\.7"), ("87.9", r"87\.9"), ("94.8", r"94\.8"), ("51.6", r"51\.6"), ("66.8", r"66\.8"), ("2.4%", r"2\.4\s*%"), ("94.9", r"94\.9")])],
 "S2-17": [(A + "2004.00827", [("title", r"Approximate Selection with Guarantees using Proxies"), ("PVLDB", r"PVLDB|VLDB"), ("30x", r"30x")]),
           (R5 + "2004.00827", [("75%", r"75\s*%"), ("importance sampling", r"importance sampling"), ("catastrophically", r"catastrophically fail")])],
 "S2-18": [(A + "2003.00773", [("title", r"Top-K Deep Video Analytics: A Probabilistic Approach"), ("14.3", r"14\.3"), ("20.6", r"20\.6")]),
           (R5 + "2003.00773", [("0.16%", r"0\.16"), ("0.76%", r"0\.76"), ("SIGMOD", r"SIGMOD")])],
 "S3-01": [(A + "2409.00729", [("title", r"ContextCite: Attributing Model Generation to Context"), ("authors", r"Cohen-Wang")]),
           ("https://proceedings.neurips.cc/paper_files/paper/2024/hash/adbea136219b64db96a9941e4249a857-Abstract-Conference.html", [("title@NeurIPS", r"ContextCite"), ("NeurIPS 37 / 2024", r"Advances in Neural Information Processing Systems 37|NeurIPS 2024")]),
           (H + "2409.00729v2", [("32 ablations", r"\b32\b"), ("leave-one-out", r"leave-one-out"), ("quote", r"linear surrogate models are often quite faithful"), ("oracle", r"oracle")])],
 "S3-02": [(A + "2202.00622", [("title arXiv", r"Datamodels: Predicting Predictions from Training Data"), ("authors", r"Ilyas")]),
           ("https://proceedings.mlr.press/v162/ilyas22a.html", [("title PMLR", r"Datamodels: Understanding Predictions with Data and Data with Predictions"), ("pages", r"9525")]),
           (R5 + "2202.00622", [("0.98", r"0\.98"), ("0.94", r"0\.94"), ("300,000", r"300,000"), ("1,500,000", r"1,500,000")])],
 "S3-03": [(A + "2502.13870", [("title", r"SPEX: Scaling Feature Interaction Explanations for LLMs"), ("20%", r"20\s*%")]),
           ("https://proceedings.mlr.press/v267/kang25a.html", [("title PMLR", r"SPEX"), ("pages", r"28878")])],
 "S3-04": [(A + "2505.17495", [("title", r"ProxySPEX"), ("10x", r"10\s*[x×]"), ("20%", r"20\s*%")]),
           ("https://neurips.cc/virtual/2025/poster/118659", [("title@NeurIPS2025", r"ProxySPEX"), ("Spotlight", r"Spotlight")])],
 "S3-05": [(A + "2409.18153", [("title", r"Most Influential Subset Selection: Challenges, Promises, and Beyond"), ("NeurIPS 2024", r"NeurIPS")]),
           (H + "2409.18153v2", [("Theorem 3.5", r"Theorem\s*3\.5"), ("amplification", r"amplif"), ("cancellation", r"cancel"), ("adaptive greedy", r"adaptive greedy"), ("exhaustive/brute", r"exhaustive|brute[- ]force")])],
 "S3-06": [(A + "2405.03875", [("title", r"Rethinking Data Shapley for Data Selection Tasks: Misleads and Merits"), ("ICML 2024", r"ICML"), ("random", r"random selection|no better than")])],
 "S3-10": [("https://www.jmlr.org/papers/v23/21-0439.html", [("title", r"Sampling Permutations for Shapley Value Estimation"), ("authors", r"Mitchell"), ("vol/pages", r"23\(43\)")]),
           (A + "2104.12199", [("quote", r"factor of two")])],
 "S3-12": [("https://proceedings.mlr.press/v151/kwon22a.html", [("title", r"Beta Shapley"), ("pages", r"8780")]),
           (R5 + "2110.14049", [("0.458", r"0\.458"), ("0.411", r"0\.411"), ("0.178", r"0\.178")])],
 "S3-16": [(A + "2401.15866", [("title", r"Stochastic Amortization: A Unified Approach to Accelerate Feature and Data Attribution"), ("authors", r"Covert")]),
           ("https://neurips.cc/virtual/2024/poster/94625", [("title@NeurIPS2024", r"Stochastic Amortization")]),
           (H + "2401.15866v2", [("unbiased", r"unbiased"), ("0.81", r"0\.81"), ("0.58", r"0\.58"), ("512", r"\b512\b")])],
 "S4-01": [("https://www.neelnanda.io/mechanistic-interpretability/attribution-patching", [("title", r"Attribution Patching"), ("quote", r"false positives are much better than false negatives"), ("LayerNorm", r"LayerNorm"), ("year", r"202[2-4]")])],
 "S4-02": [(A + "2403.00745", [("title", r"AtP\*: An efficient and scalable method for localizing LLM behaviour to components"), ("authors", r"Kram")]),
           (H + "2403.00745", [("GradDrop", r"GradDrop"), ("quote", r"two classes of failure modes"), ("saturation", r"saturat"), ("cancellation", r"cancel"), ("false negatives", r"false negatives"), ("Welch", r"Welch")])],
 "S4-03": [(A + "2310.10348", [("title", r"Attribution Patching Outperforms Automated Circuit Discovery"), ("ATTRIB", r"ATTRIB")]),
           (H + "2310.10348", [("R^2 0.27", r"0\.27"), ("slope 0.531", r"0\.531"), ("quote", r"gradient of the metric is the zero vector")])],
 "S4-04": [(A + "2403.17806", [("title", r"Have Faith in Faithfulness"), ("COLM", r"COLM")]),
           (H + "2403.17806", [("EAP-IG", r"EAP-IG"), ("0.8", r"0\.8\b"), ("zero gradient", r"zero[- ]gradient|gradient (is|of) zero|zero gradients"), ("m=5", r"m\s*=\s*5"), ("51%", r"51\s*%")])],
 "S4-05": [(A + "1611.06440", [("title", r"Pruning Convolutional Neural Networks for Resource Efficient Inference"), ("ICLR 2017", r"ICLR")]),
           (R5 + "1611.06440", [("Spearman", r"Spearman"), ("0.73", r"0\.73"), ("0.81", r"0\.81"), ("0.77", r"0\.77"), ("0.14", r"0\.14"), ("0.37", r"0\.37"), ("0.58", r"0\.58"), ("0.02", r"0\.02"), ("0.55", r"0\.55"), ("0.78", r"0\.78"), ("oracle", r"oracle")])],
 "S4-07": [("https://proceedings.mlr.press/v70/koh17a.html", [("title", r"Understanding Black-box Predictions via Influence Functions"), ("pages", r"1885")]),
           (R5 + "1703.04730", [("matched closely", r"match(ed)? closely|closely match"), ("500", r"\b500\b"), ("0.86", r"0\.86"), ("0.95", r"0\.95"), ("SmoothHinge", r"SmoothHinge"), ("leave-one-out", r"leave-one-out")])],
 "S4-12": [(A + "1703.01365", [("title", r"Axiomatic Attribution for Deep Networks"), ("authors", r"Sundararajan"), ("Taly", r"Taly"), ("ICML", r"ICML")]),
           (R5 + "1703.01365", [("quote", r"20 and 300 steps")])],
 "S4-13": [(A + "2307.15043", [("title", r"Universal and Transferable Adversarial Attacks on Aligned Language Models"), ("authors", r"Zou")]),
           (H + "2307.15043", [("k=256", r"\b256\b"), ("B=512", r"\b512\b"), ("one-hot", r"one-hot"), ("88", r"\b88(\.0)?\b"), ("57", r"\b57(\.0)?\b"), ("quote", r"may not accurately reflect")])],
 "S4-14": [(A + "2201.05057", [("title", r"On Adversarial Robustness of Trajectory Prediction for Autonomous Vehicles"), ("CVPR 2022", r"CVPR"), ("150%", r"150\s*%")]),
           (R5 + "2201.05057", [("PGD", r"PGD|projected gradient"), ("PSO", r"PSO|Particle Swarm"), ("167", r"\b167"), ("100 iterations", r"\b100\b"), ("quote", r"black box attack method based on Particle Swarm Optimization")])],
 "S4-15": [(A + "2309.16042", [("title", r"Towards Best Practices of Activation Patching in Language Models: Metrics and Methods"), ("ICLR", r"ICLR")]),
           (H + "2309.16042v2", [("4.33", r"4\.33"), ("1.22", r"1\.22"), ("quote", r"avoiding using probability")])],
 "S4-16": [(A + "2502.06852", [("title", r"EAP-GP: Mitigating Saturation Effect in Gradient-based Automated Circuit Identification")]),
           (H + "2502.06852", [("80.08", r"80\.08"), ("62.47", r"62\.47"), ("56.94", r"56\.94"), ("232.5", r"232\.5")])],
 "S5-03": [(A + "2307.14988", [("title", r"Incrementally-Computable Neural Networks: Efficient Inference for Dynamic Inputs"), ("12.1X", r"12\.1\s*X")])],
 "S5-06": [(A + "2411.15102", [("title", r"AttriBoT: A Bag of Tricks for Efficiently Approximating Leave-One-Out Context Attribution"), ("authors", r"Raffel"), ("300x", r"300\s*[x×]")]),
           (H + "2411.15102", [("0.94", r"0\.94"), ("0.88", r"0\.88"), ("0.97", r"0\.97"), ("85%", r"85\s*%"), ("1.6x", r"1\.6"), ("quote half FLOPs", r"half of the FLOPs"), ("venue ICLR?", r"ICLR|TMLR|ICML|NeurIPS")])],
 "S5-10": [(A + "2207.05844", [("title", r"Wayformer: Motion Forecasting via Simple"), ("early fusion", r"early fusion"), ("ICRA", r"ICRA")])],
 "S5-11": [(A + "2403.15098", [("title", r"UniTraj: A Unified Framework for Scalable Vehicle Trajectory Prediction"), ("ECCV 2024", r"ECCV")])],
 "S6-01": [("https://neurips.cc/virtual/2026/poster/139732", [("title@NeurIPS", r"Right Results, Wrong Reasons|Beyond Accuracy"), ("authors", r"Geonyeong Park|Park"), ("leave-one-out", r"leave-one-out|LOO")]),
           ("https://beyond-accuracy.github.io", [("0.003", r"0\.003"), ("0.033", r"0\.033"), ("49.4", r"49\.4"), ("48.9", r"48\.9"), ("AutoBot", r"AutoBot"), ("Wayformer", r"Wayformer"), ("swap/replace?", r"swap|replac")]),
           ("https://huggingface.co/datasets/madpyro/beyond-accuracy-loo-scores", [("rows AV2", r"2,?685,?450"), ("rows Waymo", r"5,?573,?080"), ("0.026", r"0\.026"), ("minADE", r"minADE")])],
 "S6-02": [(A + "2606.14438", [("title", r"Causal Auditing"), ("authors", r"Guo")]),
           (H + "2606.14438v2", [("4016", r"4,?016"), ("81 frames", r"\b81\b"), ("quote", r"one planning-head pass each")])],
 "S6-04": [(A + "2204.13683", [("title", r"KING: Generating Safety-Critical Driving Scenarios for Robust Imitation via Kinematics Gradients"), ("ECCV", r"ECCV")]),
           (R5 + "2204.13683", [("82.50", r"82\.50?"), ("66.67", r"66\.67"), ("68.33", r"68\.33"), ("180", r"\b180\b")])],
 "S6-10": [(A + "2004.08745", [("title", r"Learning to Evaluate Perception Models Using Planner-Centric Metrics"), ("CVPR", r"CVPR")]),
           (R5 + "2004.08745", [("quote", r"We remove each ground truth detection")])],
 "S6-11": [(A + "2110.03270", [("title", r"Injecting Planning-Awareness into Prediction and Detection Evaluation"), ("IV 2022", r"Intelligent Vehicles|IV 2022|IV22")]),
           (R5 + "2110.03270", [("0.627", r"0\.627"), ("0.90", r"0\.90"), ("0.21", r"0\.21")])],
 "S6-14": [(A + "2502.05677", [("title", r"Surprise Potential as a Measure of Interactivity in Driving Scenarios"), ("authors", r"Ding")]),
           (H + "2502.05677v1", [("quote", r"likened to potential energy")])],
 "S6-S1": [("https://zenodo.org/records/23266552", [("title", r"leave-one-agent-out sensitivity distillation"), ("946", r"\b946\b"), ("1.844", r"1\.844"), ("16,832", r"16,?832"), ("DOI ...553", r"zenodo\.23266553"), ("DOI ...552", r"zenodo\.23266552"), ("embargo", r"embargo"), ("exhaustive", r"exhaustive"), ("swap/replace?", r"swap|replac")])],
 "S6-S2": [(H + "2604.03463v2", [("title", r"Super Agents and Confounders"), ("ApproShapley", r"ApproShapley"), ("24 agents", r"\b24\b"), ("quote", r"Computing exact Shapley values is expensive")])],
}


def main():
    cache_dir, out_json = sys.argv[1], sys.argv[2]
    only = sys.argv[3:]
    os.makedirs(cache_dir, exist_ok=True)
    results = {}
    if os.path.exists(out_json):
        with open(out_json, encoding="utf-8") as f:
            results = json.load(f)
    for card, items in SPECS.items():
        if only and card not in only:
            continue
        results[card] = []
        for url, checks in items:
            status, page, cached = fetch(url, cache_dir)
            text, final = to_text(page) if page else ("", "")
            entry = {"url": url, "status": status, "chars": len(text), "final_url": final, "checks": []}
            for label, rx in checks:
                m = re.search(rx, text, flags=re.I) if text else None
                ctx = ""
                if m:
                    s, e = max(0, m.start() - 45), min(len(text), m.end() + 45)
                    ctx = text[s:e]
                entry["checks"].append({"label": label, "regex": rx, "hit": bool(m), "context": ctx})
            results[card].append(entry)
            hits = sum(c["hit"] for c in entry["checks"])
            print(f"{card} {status} {len(text):>7} chars  {hits}/{len(checks)}  {url}", flush=True)
            for c in entry["checks"]:
                if not c["hit"]:
                    print(f"     MISS  {c['label']}", flush=True)
        with open(out_json, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
