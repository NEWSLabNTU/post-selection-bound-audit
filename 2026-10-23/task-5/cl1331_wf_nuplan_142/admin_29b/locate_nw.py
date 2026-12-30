"""Read only signed administrative documents, never follow links from them."""
from pathlib import Path
import hashlib
import re
import sys

PINS=[
 [
  7612,
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_ASSEMBLY_29Q.txt",
  "e99287d880c67f0daf88fd670ed5f37889dd53e40a9150ad737822e189188af9"
 ],
 [
  7611,
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_ASSEMBLY_29Q.md",
  "dc1a3ca99df1510bb4f46e10c0ae3f44efb33641c4209ec1e770deaec375e2ee"
 ],
 [
  7536,
  "cl_mainline_coord_resume_20261226/takeover/ORDER_ONCE_BY_KEEPER_29B.md",
  "54e9b44a93937cf22cbba703cef9ec8949596344bbc64d291f1da54c77557647"
 ],
 [
  7537,
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_ONCE_BY_KEEPER_29B.txt",
  "81093421e158868cb79d59b4f8a3f3a89509ec2952a0ca258764cbd16833c9f1"
 ],
 [
  7565,
  "cl_mainline_coord_resume_20261226/takeover/AUX_35_ASSIGNMENTS_28K_r2.md",
  "5fdbcc2c990d30cce114ba1006cef88a6573d3bf27b53888c217cb27a3af9b5a"
 ],
 [
  7566,
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_35_ASSIGNMENTS_28K_r2.txt",
  "07302fbf61c8b84473eedd97b9a247019418250542b8839cafae64855aa06206"
 ],
 [
  7260,
  "cl_mainline_coord_resume_20261226/takeover/records/AUX_PRIOR_29Q.tsv",
  "67d21104a43dcadf302b87e5e13abce7c3e1b8defa95e73ddc6b88ae96714d10"
 ],
 [
  7711,
  "cl1331_wf_nuplan_142/aux_nw_28k/CLAIMS_HANDOFF_NW_28K.txt",
  "0e62474a22c6c71dcac8d56d743b1a8c478510f72c39dcdf399ba05d4d93abf0"
 ],
 [
  3630,
  "cl1331_wf_nuplan_142/aux_nw_28k/HANDOFF_NW_28K.md",
  "dd737356e8f56c2f41a91aeb118548e45042f4e627a979c5955969e280e2a3f4"
 ],
 [
  7712,
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECEIPT_AUX_28K_r2.txt",
  "c1b6d567230fe2a77ea8861aa159a7b946cde0aa4cb22a1573bb0f81047d2ce3"
 ],
 [
  3753,
  "cl_mainline_coord_resume_20261226/takeover/RECEIPT_AUX_28K_r2.md",
  "af7014d38578c747a7ceea8d3ec8321b8ff21c32e8503ef8d1fe190586d74ec3"
 ]
]

def eq(label,observed,expected):
    print(label,'observed',observed,'expected',expected,flush=True)
    if observed!=expected:
        raise SystemExit(1)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def pick(tag,lines,keep):
    print('administrative excerpt',tag)
    found=False
    for i,line in enumerate(lines,1):
        if line.startswith('```claims') or line.startswith('SUPERSEDED-OK'):
            break
        if keep(i,line):
            print(tag,i,line)
            found=True
    if not found:
        print(tag,'未查到相应文字')

def main():
    script=Path(__file__)
    eq('locator',digest(script.read_bytes()),sys.argv[1])
    d={}
    want={}
    for key,path,pin in PINS:
        raw=Path(path).read_bytes()
        eq(key,digest(raw),pin)
        d[key]=raw.decode('utf-8-sig').splitlines()
        want[key]=pin
    for page,receipt in [(7611,7612),(7536,7537),(7565,7566),(3630,7711),(3753,7712)]:
        eq(str(receipt)+' PASS',d[receipt][-1],'RESULT: PASS')
        eq(str(receipt)+' bound',d[receipt][1],'draft sha256 after fill: '+want[page])
    pick(7611,d[7611],lambda i,l:i==9)
    pick(7536,d[7536],lambda i,l:i in (4,7,8))
    pick(7260,d[7260],lambda i,l:i in (15,16,17,18))
    pick(7565,d[7565],lambda i,l:i in (17,18,19,22))
    pick(3630,d[3630],lambda i,l:bool(re.search(r'N0[456]|N12|CL807|签收|交接|留缺|查处|未查到|^##',l)))
    pick(3753,d[3753],lambda i,l:bool(re.search(r'C3630|Wayformer 开发|Wayformer开发|NW_28K',l)))
    eq('locator after',digest(script.read_bytes()),sys.argv[1])
    print('PASS administrative provenance only. No field receipt or permission inferred.')

if __name__=='__main__':
    main()
