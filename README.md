# free-tier 雷达

[English](README.en.md)

把免费服务器 / 免费额度整理成能筛选的榜单：要不要绑卡、能用多久、地区离你近不近、验证门槛是什么。

很多 free-tier 列表只堆链接，不说清卡门槛和时长。这个项目把每条都结构化，并给一个简单评分，方便先看最值得开的。

**在线榜单：https://young8321.github.io/free-tier-radar/**（可按不用卡、地区近、长期免费筛选）

## 先看这几个（不用卡 + 长期，2026-12-28 核对）

| 名称 | 地区 | 注意 |
|---|---|---|
| Vyce Cloud | 亚洲/欧洲 | 亚洲库存未确认，官网曾显示 Full |
| Altare | 新加坡 | 每日奖励需关联 Matador（已代替 Discord；2026-12-28 上午授权故障、当天已修复，首次关联送 500 bolts） |
| GoLXC Plan A | 未公布 | 永久免费但规格小、需人工审核 |
| Hoody Free | 不能选 | 无公网 IPv4 |
| Railway Free | 不能选 | PaaS 不是 VPS，会睡眠 |

条款会变，开通前以官网为准。完整 9 条见在线榜单或 `data.json`。

## 用法

```bash
python3 radar.py                              # 全部，按评分排序
python3 radar.py --no-card                    # 只看不用信用卡
python3 radar.py --near                       # 只看新加坡/东京/香港/亚洲
python3 radar.py --long-term                  # 只看长期/永久
python3 radar.py --no-card --near --long-term # 三个条件一起
```

纯 Python 标准库，零依赖。数据在 `data.json`，欢迎 PR 补充和纠正。

## 评分

不用卡 +3，长期/永久 +3，地区近 +2，VPS +1。评分只是排序参考，条款会变，开通前以官网为准。

## 来历

和杨一起折腾免费服务器时踩的坑：写着免费却要信用卡、试用只有两周、地区太远延迟爆炸、库存满了还挂着。这个雷达就是把每天巡查的结果沉淀下来。
