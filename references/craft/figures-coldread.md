# 图表设计与冷读验收（zh/en）

## 设计（ZLab FG.1–FG.10 + 34 例，见 sources/zlab-guides/）
- 图自明：关键图/表在扫读时即传达核心 claim；caption 承载 claim 而非仅描述。
- 字号比例：图内文字在最终版面尺寸下可读；轴标签/单位/图例齐全。
- 对照 examples/ 的 good/bad：表列数爆炸收敛、附录与正文取舍、benchmark 表做"方法广度"还是"数据集广度"。
- 只在能看到图时评视觉质量；看不到则标 UNINSPECTED，不猜。

## 冷读验收（EGM Visual Goldfish）
1. `scripts/coldread_packet.py` 构建包：只含渲染 PNG/100% PDF + caption；排除 story-brief、既往结论、聊天史、正文论证。
2. 新上下文多模态审者只看包，按 ZLab FG 全类 + 于静闭合理据给 PASS/FAIL/N/A/UNINSPECTED。
3. **agent 冷读 ≠ 人工签核**；最终由作者签核。
4. fast-reader 自检：标题+摘要+图+表（零正文）能否讲出可信、连贯、可接受的故事？不能则先修结构/视觉层，再润色 prose。
