# AutoBot A24 callback-only acceptance

The new checker is `check_authorize_ab_a24.py` SHA-256 `f96e2493de3364c3500cd74970beda06bd579ac81af6a1b87fa24763213cd777`. The new callback is `authorize_ab_a24.py` SHA-256 `da720e8a2e377a782a7c7118eddb3d9b73024776e7ef80294355e3813618293d`. Run the checker once using `python -IB` and capture stdout, stderr and exit.

| Property | Passing fabricated grant | Single change that must refuse |
| --- | --- | --- |
| Match the admitted physical mixed store and A24 purpose | Exact purpose, role, seed, canonical path and whole mixed archive authority returns the admitted SHA. These inputs come from the original 29Q Member-to-SHA interface and the original writer's whole store product. | Change the access term to array decoding only. Independently change just the path, SHA or purpose. Each mutation returns no admission. |
| Obtain an original administrative trust-root commitment | The same authorized status member can resolve its independently attested SHA when the request has no derived pin. | Changing the request identity is covered by the same exact identity rule. |
| Restrict the label-free forward decision to the bound eligible key | Exact seed, eligible key, pathname and supplied INDEX SHA returns the authorized SHA. | Change just the request window key with filename and SHA fixed. No admission. |

The checker uses artificial grant objects. It invokes the callback alone. The earlier intake and statistics tests are reused as existing evidence, while their scripts and readers stay idle.
