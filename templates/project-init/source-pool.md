# 证据与来源池（Source Pool）

> 统一承载外部已核文献与本地知识库一手实证来源。支持 URL、DOI，也支持本地相对路径（如实验报表、源码脚本、观测日志），禁止把未核实的回忆写进本表。

| Source ID | 类型（外部文献/本地T1数据/法规判例/原典） | 文献或路径标识（DOI / URL / 本地路径） | 核验状态（verified / local-T1 / unverified） | 可用核心事实（一两句客观陈述） | 拟支撑论点与位置（citation slot） |
| :--- | :--- | :--- | :---: | :--- | :--- |
| `ref01` | 外部文献 | `DOI: 10.xxxx/xxxxx` | `verified` | `<客观摘要级/全文级事实>` | `Ch1-P2 方法谱系` |
| `local01` | 本地T1数据 | `data/eval_summary.csv` | `local-T1` | `<主实验消融指标与样本口径>` | `Ch4-表2 主结果` |
