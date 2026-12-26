#!/usr/bin/env python3
"""从 data.json 生成 index.html 榜单页。"""
import json, pathlib, html
from radar import score
root=pathlib.Path(__file__).parent
rows=json.loads((root/"data.json").read_text(encoding="utf-8"))
rows.sort(key=score,reverse=True)
cards=""
for r in rows:
    badge="不用卡" if not r["card_required"] else "要卡"
    cards+=f"""<article class="card" data-card="{str(r['card_required']).lower()}" data-duration="{html.escape(r['duration'])}" data-regions="{html.escape(','.join(r['regions']))}">
<h2>{html.escape(r['name'])} <span class="score">{score(r)}</span></h2>
<p class="meta">{badge} · {html.escape(r['duration'])} · {html.escape(', '.join(r['regions']))}</p>
<p>{html.escape(r['spec'])}</p>
<p class="notes">验证：{html.escape(r['verify'])}<br>{html.escape(r['notes'])}</p>
<a href="{html.escape(r['url'])}" target="_blank" rel="noopener">官网</a>
</article>\n"""
page=f"""<!doctype html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>free-tier 雷达</title>
<style>
body{{font-family:system-ui,sans-serif;margin:0;background:#0b1220;color:#e8eefc}}
main{{max-width:960px;margin:auto;padding:24px}}
h1{{font-size:32px}} .sub{{color:#9fb3d9}}
.filters button{{margin:4px;padding:8px 14px;border-radius:999px;border:1px solid #35507f;background:#13233f;color:#e8eefc;cursor:pointer}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px;margin-top:16px}}
.card{{background:#111c31;border:1px solid #24365a;border-radius:16px;padding:16px}}
.score{{float:right;background:#2f7fc1;border-radius:999px;padding:2px 10px;font-size:14px}}
.meta{{color:#9fd0ff}} .notes{{color:#b8c6e2;font-size:14px}} a{{color:#7cc4ff}}
</style></head><body><main>
<h1>free-tier 雷达</h1>
<p class="sub">免费服务器 / 免费额度榜单：要不要绑卡、能用多久、地区和验证门槛一目了然。条款会变，开通前以官网为准。</p>
<div class="filters">
<button onclick="filter('all')">全部</button>
<button onclick="filter('nocard')">不用卡</button>
<button onclick="filter('long')">长期/永久</button>
<button onclick="filter('near')">地区近</button>
</div>
<section class="grid">{cards}</section>
</main>
<script>
function filter(kind){{
  document.querySelectorAll('.card').forEach(c=>{{
    let show=true;
    if(kind==='nocard') show=c.dataset.card==='false';
    if(kind==='long') show=['long-term','permanent'].includes(c.dataset.duration);
    if(kind==='near') show=/Singapore|Tokyo|Hong Kong|Asia/.test(c.dataset.regions);
    c.style.display=show?'':'none';
  }});
}}
</script></body></html>
"""
(root/"index.html").write_text(page,encoding="utf-8")
print("built index.html",len(rows),"cards")
