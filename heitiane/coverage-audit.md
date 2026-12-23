# 《黑天鹅》覆盖审计

分母是通读后建立的 15 项关键任务，逐项在五类候选中定位。下表包含能力正文、参考和待核查去向，PDF 页号按封面计。表中候选号沿用通读整理的编号。首版覆盖结论和本次细分任务见下文。评测记录见[能力评测](test-results.md)。

| 任务 | 原书位置 | 代表候选 | 判定及实际交付 |
| --- | --- | --- | --- |
| T01 复原事前知道的类别与幅度 | PDF 序言 4–16，第 4 章 59–60，后记二 362–367 | f01、p01、c05、c26、g01 | 可执行，[能力卡](references/capabilities/surprise-review.md) |
| T02 辨认对合计的极端值影响 | PDF 第 3 章 47–53，第 15 章 260–266，第 17 章 305–307 | f02、p03、p26、c04、c22 | 可执行，[能力卡](references/capabilities/tail-dominance.md) |
| T03 给稳定记录写反例与检测范围 | PDF 第 4 章 54–67，第 5 章 68–79 | f04、f05、p05、p06、p07、c06 | 可执行，[能力卡](references/capabilities/test-assumptions.md) |
| T04 分开因果故事、事实和竞争解释 | PDF 第 1 章 23–31，第 6 章 80–104，第 12 章 223–228，后记二 333–334 | f06、f12、p08、c02、c07、c25 | 可执行，[能力卡](references/capabilities/causal-audit.md) |
| T05 恢复入组分母与遗漏分支 | PDF 第 8 章 121–144，后记二 375–377 | f07、f08、p13、c09、c10 | 可执行，[能力卡](references/capabilities/missing-cases.md) |
| T06 校准预测和朴素基线 | PDF 第 6 章 103–104，第 10 章 160–187 | f10、p17、p18、c13、c14 | 可执行，[能力卡](references/capabilities/forecast-audit.md) |
| T07 审查外部拖期和预设应变 | PDF 第 10 章 179–187，第 11 章 199–216，后记二 365–368、380–381 | f11、p19、p20、p21、c15 | 可执行，[能力卡](references/capabilities/forecast-audit.md) |
| T08 核算联合损失上限与底座 | PDF 第 7 章 117–120，第 13 章 232–239，后记二 388–395 | f13、f14、p12、p23、c23 | 可执行，[能力卡](references/capabilities/bound-downside.md) |
| T09 以有界小试发现偏应用 | PDF 序言 7–8，第 11 章 190–196，第 13 章 231–239，后记二 342–344 | f15、p24、c03、c16、c24 | 可执行，[能力卡](references/capabilities/small-experiments.md) |
| T10 追踪反馈、枢纽与共同失效 | PDF 第 14 章 241–254，后记二 336–341、382–384 | f16、f17、p25、c18、c19 | 可执行，[能力卡](references/capabilities/stress-dependencies.md)，另见[极端项诊断](references/capabilities/tail-dominance.md) |
| T11 同窗幂律超过数及敏感性 | PDF 第 15 章 258–263，第 16 章 293–304 | f18、p28、p29、c21 | 可执行，[能力卡](references/capabilities/tail-scenarios.md)。指数拟合与份额反推见[待核查](needs-review.md) |
| T12 按两轴识别第四象限 | PDF 后记二 370–388，两张象限表 | f19、p31、c12、c27、g25 | 可执行，[能力卡](references/capabilities/classify-exposure.md) |
| T13 识别冗余类型并核对替代容量 | PDF 后记二 334–344、392–398 | f16、f20、p32、c24、g27 | 可执行，[能力卡](references/capabilities/stress-dependencies.md) |
| T14 比较干预、不行动与激励错配 | PDF 序言 9–11，第 8 章 131–134，后记二 388–398 | f21、f22、p15、p33、p34、c29 | 可执行，[能力卡](references/capabilities/intervention-audit.md) |
| T15 理解长尾、过程回报、谦卑和退出选择 | PDF 第 7、12、14 章，结语、后记一，后记二 398–404 | f17、f23、f24、p36、g16、g21 | 参考，[整书参考区](references/overview.md)、[术语](references/glossary.md) |

## 首版覆盖结论

14 项进入 12 张能力卡，1 项主要作为阅读背景。五个提取文件的候选逐条核查均有去向。绝对尾部频率、健康类推和政策判断按原书的证据性质处理。

[全书通读记录](READING_AUDIT.md)

## 书架版的 11 项细分任务

沿用原来的 15 项通读覆盖分母。下表记录有独立交付物的细分任务及来源，与首版 12 张合为 23 张。涉及统计计算的实例按卡内明确的样本及模型条件执行。

| 原任务及细分 | 候选 | 原书 PDF 页序 | 书架能力 |
| --- | --- | --- | --- |
| T12，模型前提核查 | f09、p16、p27 | 第 9 章 PDF 147–154、第 15 章 PDF 273–281、第 17 章 PDF 313–317 | [核查模型的现实前提](references/capabilities/audit-model-assumptions.md) |
| T07，仍在拖期的条件队列 | f11、p20 | 第 10 章 PDF 179–187（尤其 183–184）、后记二 PDF 365–368、380–381 | [重估拖期后的剩余时间](references/capabilities/reestimate-delayed-work.md) |
| T05，事后筛选的随机参照 | f08、p14 | 第 8 章 PDF 125–129、135–143 | [模拟随机筛选后的赢家](references/capabilities/simulate-selection-baseline.md) |
| T04，叙述子事件与概率口径 | p09 | 第 6 章 PDF 88、94–96 | [核查叙述中的概率包含关系](references/capabilities/check-event-containment.md) |
| T12，风险表述中的暴露单位 | p35 | 后记二 PDF 344–345、366–369、381–382 | [统一风险陈述的暴露单位](references/capabilities/normalize-risk-statements.md) |
| T14，奖励与损失的结算时差 | f22、p34 | 第 4 章 PDF 58–59、66–67、第 7 章 PDF 117–120、后记二 PDF 392–398、402 注 17 | [核查奖励与损失的结算时差](references/capabilities/audit-incentive-timing.md) |
| T02、T11，已观察的越阈损失 | p30 | 后记二 PDF 362–366、373–382、385–388 | [比较越过阈值后的损失](references/capabilities/compare-conditional-severity.md) |
| T06，已到期预测的区间覆盖 | p17 | 第 6 章 PDF 103–104、第 10 章 PDF 161–165、184–187 | [检查事前预测区间的覆盖率](references/capabilities/calibrate-forecast-intervals.md) |
| T13，备选方案设计与验收 | f20、p32 | 后记二 PDF 334–344（尤其 336、342–343）、392–398 | [设计可验收的功能冗余](references/capabilities/design-function-redundancy.md) |
| T10、T15，领先者的累计过程 | f17、p04 | 第 3 章 PDF 41–47、第 14 章 PDF 242–252 | [追溯领先是怎样被放大的](references/capabilities/trace-accumulated-advantage.md) |
| T02，分窗统计的稳定性 | p26、p27 | 第 15 章 PDF 265–267、第 17 章 PDF 306–311、后记二 PDF 378、393–395 | [重算不同时间窗的波动与相关性](references/capabilities/audit-window-stability.md) |
