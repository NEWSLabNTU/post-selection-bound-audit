from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[6]
R=D/'records'
ref={
 "3247": [
  "cl1329_keyan11/primary_29a/p12_bridge.py",
  "d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"
 ],
 "4110": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/ndp_m.py",
  "16480e6dcec13cbf5f716c399af717bc849b70c280cc03f18335716bf67ee6d3"
 ],
 "4111": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/verify_m.py",
  "4ec80b70583caee15058fa3de86ddbbde432e8c2e84e3525b022eda103569046"
 ],
 "4159": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/toy_final_n.py",
  "3a271021e7bc4b72c9e6e30e18a3f8654874e3501fab4552a4e0b9d94a6c8460"
 ],
 "4164": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/records/verify_n.txt",
  "9cc4737979e4ba29987dfb82e6e7e2a47edd023b3d5799e9641cfada8a3e2072"
 ]
}
for k,i,j in [(4164,-16,None),(4159,21,34),(4110,72,76),(3247,86,92),(4111,57,62)]:
    p=T/ref[str(k)][0]
    print(p.name,i,j)
    print('\n'.join(p.read_text(encoding='utf-8-sig').splitlines()[i:j]))
