#!/usr/bin/env python3
"""free-tier 雷达：把免费服务器/免费额度整理成能筛选的榜单。

用法:
  python3 radar.py                 # 全部
  python3 radar.py --no-card       # 只看不用信用卡
  python3 radar.py --near          # 只看新加坡/东京/香港等近处
  python3 radar.py --long-term     # 只看长期/永久
  python3 radar.py --no-card --near --long-term
"""
import argparse, json, pathlib
NEAR={"Singapore","Tokyo","Hong Kong","Asia"}
LONG={"long-term","permanent"}
def score(x):
    s=0
    if not x["card_required"]: s+=3
    if x["duration"] in LONG: s+=3
    if NEAR & set(x["regions"]): s+=2
    if x["type"]=="vps": s+=1
    return s
def main():
    ap=argparse.ArgumentParser(description="free-tier 雷达")
    ap.add_argument("--no-card",action="store_true",help="只看不用信用卡")
    ap.add_argument("--near",action="store_true",help="只看离东亚近的地区")
    ap.add_argument("--long-term",action="store_true",help="只看长期/永久免费")
    ap.add_argument("--data",default=str(pathlib.Path(__file__).with_name("data.json")))
    a=ap.parse_args()
    rows=json.loads(pathlib.Path(a.data).read_text(encoding="utf-8"))
    if a.no_card: rows=[r for r in rows if not r["card_required"]]
    if a.near: rows=[r for r in rows if NEAR & set(r["regions"])]
    if a.long_term: rows=[r for r in rows if r["duration"] in LONG]
    rows.sort(key=score,reverse=True)
    print(f"{'score':<5} {'name':<28} {'card':<5} {'duration':<11} regions / spec")
    print("-"*100)
    for r in rows:
        print(f"{score(r):<5} {r['name']:<28} {'yes' if r['card_required'] else 'no':<5} {r['duration']:<11} {','.join(r['regions'])} / {r['spec']}")
        print(f"      verify: {r['verify']} | {r['notes']} | {r['url']}")
    print(f"\n共 {len(rows)} 个。条款会变，开通前请以官网为准。")
if __name__=="__main__":
    main()
