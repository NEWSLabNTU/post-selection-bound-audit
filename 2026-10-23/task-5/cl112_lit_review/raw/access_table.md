| 端点 | 时间（2026-11-08，UTC+08:00） | HTTP/工具返回 | 是否可用 |
|---|---|---|---|
| [arXiv摘要](https://arxiv.org/abs/2207.03586) | 13:07:35 | 200 | 是 |
| [arXiv全文](https://arxiv.org/pdf/2207.03586) | 13:07:35 | 200 | 是，有效PDF头 |
| [arXiv API（HTTP）](http://export.arxiv.org/api/query?search_query=all%3A%22agent%20selection%22%20AND%20all%3Atrajectory&max_results=50) | 13:07:35 | 200 | 是 |
| [arXiv API（HTTPS）](https://export.arxiv.org/api/query?search_query=all%3A%22agent%20selection%22%20AND%20all%3Atrajectory&max_results=50) | 13:07:35 | 200 | 是 |
| [S2前向](https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/citations?fields=title,year,externalIds,venue&limit=1000) | 13:07:36 | 200 | 是 |
| [S2网页](https://www.semanticscholar.org/search?q=agent%20selection%20trajectory%20prediction&sort=relevance) | 13:07:36 | 202，空响应 | 否 |
| [S2后向](https://api.semanticscholar.org/graph/v1/paper/arXiv:2207.03586/references?fields=title,year,externalIds,venue&limit=1000) | 13:07:36 | 200 | 是 |
| [OpenReview首页](https://openreview.net) | 13:07:36 | 200 | 是 |
| [Google Scholar](https://scholar.google.com/scholar?q=agent+selection+trajectory+prediction) | 13:07:36 | 200 | 未核验：转Google sgsync，非有效检索结果 |
| [OpenAlex关键词](https://api.openalex.org/works?search=CausalAgents&per-page=30) | 13:07:36 | 200 | 是 |
| [IEEE首页](https://ieeexplore.ieee.org) | 13:07:37 | 200 | 是 |
| [ACM首页](https://dl.acm.org) | 13:07:39 | 403 | 否 |
| [CVF首页](https://openaccess.thecvf.com) | 13:07:37 | 200 | 是 |
| [S2关键词](https://api.semanticscholar.org/graph/v1/paper/search?query=agent%20selection%20trajectory&fields=title,year,externalIds,venue,abstract&limit=100) | 13:07:35—13:08:08 | 429 → 429 → 429 → 429 → 429 | 否 |
| [OpenAlex后向记录](https://api.openalex.org/works/W4401413975) | 13:08:08 | 200 | 是，referenced_works 42条 |
| [OpenAlex前向](https://api.openalex.org/works?filter=cites:W4401413975&per-page=30) | 13:08:09 | 200 | 是 |
| web.run 通用搜索 | 当日；工具未给具体时间戳 | 28组原分面均有返回；无HTTP/全网总命中数 | 搜索可用，不代表结果原站可用 |
| [作者原稿PDF](https://paul-harvey.org/publication/2026-v2x-computational-offload/2026-v2x-computational-offload.pdf) | 13:14:24 | 200，有效PDF，6页 | 是 |
| [KnowMTP OpenReview](https://openreview.net/forum?id=UrAfgOOzMd) | 当日；工具未给具体时分秒 | browser verification | 该页不可用，未绕过 |
| [Ko出版记录](https://doi.org/10.1016/j.patcog.2007.10.015)、[Cruz出版记录](https://doi.org/10.1016/j.inffus.2017.09.010) | 当日；工具未给具体时分秒 | 出版方直接打开403；公开搜索返回摘要/设定片段 | 片段可用，全文未取得 |
| R3 [r3_public_arxiv_abs](https://arxiv.org/abs/2207.03586) | 14:20:37 | 200 | 是 |
| R3 [r3_public_arxiv_api](https://export.arxiv.org/api/query?search_query=all%3ACausalAgents&max_results=1) | 14:20:38 | 200 | 是 |
| R3 [r3_public_arxiv_pdf](https://arxiv.org/pdf/2207.03586) | 14:20:38 | 200 | 是 |
| R3 [r3_public_oa_citations](https://api.openalex.org/works?filter=cites:W4401413975&per-page=1) | 14:20:40 | 200 | 是 |
| R3 [r3_public_oa_record](https://api.openalex.org/works/W4401413975) | 14:20:40 | 200 | 是 |
| R3 [r3_public_oa_search](https://api.openalex.org/works?search=CausalAgents&per-page=1) | 14:20:39 | 200 | 是 |
| R3 [r3_knowmtp](https://openaccess.thecvf.com/content/CVPR2026F/papers/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.pdf) | 14:26:06 | 200 | 是 |
| R3 [r3_know_openreview](https://openreview.net/pdf?id=UrAfgOOzMd) | 14:28:52 | 403 | 否 |
| R3 [r3_know_cvf_page](https://openaccess.thecvf.com/content/CVPR2026F/html/Bai_KnowMTP_A_Knowledge-Guided_Framework_for_Multi-Agent_Trajectory_Prediction_in_Autonomous_CVPRF_2026_paper.html) | 14:28:52 | 200 | 是 |
| R3 [r3_know_supp](https://openaccess.thecvf.com/content/CVPR2026F/supplemental/Bai_KnowMTP_A_Knowledge-Guided_CVPRF_2026_supplemental.pdf) | 14:28:53 | 200 | 是 |
| R3 [r3_resp_s2](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1109/IROS55552.2023.10341712?fields=title,year,venue,openAccessPdf,externalIds) | 14:29:45 | 200 | 是 |
| R3 [r3_resp_oa](https://api.openalex.org/works/https://doi.org/10.1109/IROS55552.2023.10341712) | 14:28:55 | 200 | 是 |
| R3 [r3_resp_ieee](https://ieeexplore.ieee.org/document/10341712) | 14:29:46 | 202 | 否 |
| R3默认沙箱网络 | 14:20:21 | arXiv摘要/PDF/API均DNS失败 | 环境限制；公开GET获准后均200，非必需源不可用 |
| R3网页检索 | 当日；工具未给时分秒 | 题名/作者/域名查询有返回；精确目标无匹配时另记 | 可用；不把无匹配当不可访问 |
| R4 [r4_arxiv_abs](https://arxiv.org/abs/2207.03586) | 14:47:48 | 200 | 是 |
| R4 [r4_arxiv_pdf](https://arxiv.org/pdf/2207.03586) | 14:47:48 | 200 | 是 |
| R4 [r4_arxiv_api](https://export.arxiv.org/api/query?search_query=all:CausalAgents&max_results=1) | 14:47:48 | 200 | 是 |
| R4 [r4_oa_search](https://api.openalex.org/works?search=CausalAgents&per-page=1) | 14:47:48 | 200 | 是 |
| R4 [r4_oa_record](https://api.openalex.org/works/W4401413975) | 14:47:49 | 200 | 是 |
| R4 [r4_oa_cites](https://api.openalex.org/works?filter=cites:W4401413975&per-page=1) | 14:47:49 | 200 | 是 |
