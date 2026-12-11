# Official public search-index evidence (not authenticated page access)

Access: 2026-11-14 20:47 Asia/Taipei (UTC+08:00).
Query: `site:waymo.com/intl/jp/open/download/ "sdc_paths" "v1.3.1"`.
The web search tool returned Waymo's own localized download-page index entries.
Primary result URL: https://waymo.com/intl/de/open/download/
Additional matching result: https://waymo.com/intl/fr-ca/open/download/

Paraphrased indexed release facts: Motion v1.3.1 (October 2025) adds example valid future SDC routes in `sdc_paths`; v1.3.0 improves traffic-light timestamp alignment; the page says Motion Prediction leaderboards use v1.2. The English download and motion-data pages led to login, which was not followed. No localized download page, storage bucket, data object, or authentication endpoint was opened to circumvent that boundary. Indexed snippets do not establish dataset size or cross-version ID stability.

Repository commit: not applicable (webpage search index).
