# guarded fetch: refuses any key whose fulltext folder already exists
g(){ if [ -e "fulltext/$2" ]; then echo "== $2 :: REFUSED, folder already exists"; return 1; fi; timeout 80 python -I tools/lit.py get --who h9_nir "$@" > records/r2_h9_nir_g_$2.txt 2>&1; echo "== $2 :: $(grep -E 'key=|^  [0-9]{3}|citation_title|og:title' records/r2_h9_nir_g_$2.txt | cut -c1-220 | tr '\n' '|')"; }
