---
name: heitiane
description: |
  用《黑天鹅》复盘黑天鹅、第四象限、尾部损失、模型前提、预测校准、幸存者偏差与随机筛选、限损、激励时差或功能冗余。可查本书术语，也可执行有明确交付物的风险与不确定性审查。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: single
  cangjie.bundle-id: bundle.the-black-swan
  cangjie.capability-count: 23
  cangjie.entrypoint-count: 1
---
# 《黑天鹅》 — 全书能力入口

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 日常文本处理、纯翻译与仅求封闭规则内答案的教科书练习按原任务执行。
- 具体医疗、投资等专业决定采用相应领域程序与当期证据。

## 核心原则（常驻速览，概览类问题读到这里即可回答）

1. 把事前可获得的证据和事后解释分开，按观察者检验意外与影响。
2. 为主张找会改变判断的反例，恢复入组分母并记录缺失来源。
3. 重要预测根据同一时距和可见基线校验，把误差后果与名义信心分开。
4. 极端结果的影响、实际结算与共因路径一起决定暴露。
5. 先核查可以承受的最大损失，再争取有退出选项与可复验上行的小试。

## 能力路由（先读本表，按意图加载 1 张能力卡）

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 判定对谁构成黑天鹅或灰天鹅；查证哪些警告真的存在于事前；核对事前预料到类别却漏了幅度 | references/capabilities/surprise-review.md | references/capabilities/causal-audit.md、references/capabilities/classify-exposure.md |
| 按生成机制和实际结算的两轴定位四象限；比较固定结算与按严重度计费的风险，并看能否限制暴露 | references/capabilities/classify-exposure.md | references/capabilities/tail-dominance.md、references/capabilities/bound-downside.md、references/capabilities/surprise-review.md |
| 比较最大值份额与剔除前后总体；检查均值或合计结论是否被几笔极端观测拉动 | references/capabilities/tail-dominance.md | references/capabilities/classify-exposure.md、references/capabilities/tail-scenarios.md |
| 判断一条反例能否推翻从不或总是；检查从没发生所以不会发生的论证；设计能区分猜想的观察或试验 | references/capabilities/test-assumptions.md | references/capabilities/causal-audit.md、references/capabilities/forecast-audit.md |
| 把事故复盘中的事实与原因分离；核查同一消息为何能解释相反结果；从单一结果比较多种可能成因 | references/capabilities/causal-audit.md | references/capabilities/surprise-review.md、references/capabilities/test-assumptions.md、references/capabilities/missing-cases.md |
| 核查成功故事里的失败者和分母；审计只剩上线或存活样本的比率；对尚有未知结果的队列估计上下界 | references/capabilities/missing-cases.md | references/capabilities/causal-audit.md、references/capabilities/forecast-audit.md |
| 用同一时距回测点预测和最近一期朴素基线；评估整个计划是否过度依赖单值预测、误差后果和复查条件 | references/capabilities/forecast-audit.md | references/capabilities/missing-cases.md、references/capabilities/bound-downside.md |
| 为策略定最大可承受损失；用杠铃分配核心资源与探索池；检查多项试验一起失败会不会穿透底线 | references/capabilities/bound-downside.md | references/capabilities/classify-exposure.md、references/capabilities/stress-dependencies.md、references/capabilities/small-experiments.md |
| 设计多项低成本探测试验；用有界试验寻找新用途；决定如何验证意外信号并何时扩展 | references/capabilities/small-experiments.md | references/capabilities/bound-downside.md、references/capabilities/test-assumptions.md、references/capabilities/intervention-audit.md |
| 对现有主备路径查共同故障源和级联；模拟共同依赖失效并验证现有备份能否恢复服务 | references/capabilities/stress-dependencies.md | references/capabilities/classify-exposure.md、references/capabilities/bound-downside.md、references/capabilities/intervention-audit.md |
| 用给定幂律指数换算超过阈值的次数；检验尾指数选择改变多少尾部估计；确认阈值和样本够不够做尾部情景 | references/capabilities/tail-scenarios.md | references/capabilities/tail-dominance.md、references/capabilities/classify-exposure.md |
| 比较做与不做的后果、延迟和撤回条件；审查干预的副作用、未采取措施的代价和退出时点 | references/capabilities/intervention-audit.md | references/capabilities/bound-downside.md、references/capabilities/stress-dependencies.md、references/capabilities/missing-cases.md |
| 分开核算封闭规则的结果与现实适用性；逐项核查模型迁移、独立性和模型外损失 | references/capabilities/audit-model-assumptions.md | references/capabilities/classify-exposure.md、references/capabilities/test-assumptions.md |
| 按已拖到时点重算同类工作的条件剩余时间；分已完工、右删失和是否到过该时点未知 | references/capabilities/reestimate-delayed-work.md | references/capabilities/forecast-audit.md、references/capabilities/missing-cases.md |
| 按事后挑选胜者的同一规则算随机基线；比较预先指定的一个人与全队至少一个连胜者 | references/capabilities/simulate-selection-baseline.md | references/capabilities/missing-cases.md、references/capabilities/test-assumptions.md |
| 检查同口径的子事件概率有没有超过母事件；将条件概率换算为同分母的联合概率 | references/capabilities/check-event-containment.md | references/capabilities/causal-audit.md、references/capabilities/normalize-risk-statements.md |
| 统一每次、每期和每百次的风险陈述；区分次数期望与至少一次的概率 | references/capabilities/normalize-risk-statements.md | references/capabilities/check-event-containment.md、references/capabilities/classify-exposure.md |
| 核对谁决定、谁先拿奖励、谁晚些承担损失；计算同一批次的奖励与到期损失复查的时差 | references/capabilities/audit-incentive-timing.md | references/capabilities/intervention-audit.md、references/capabilities/bound-downside.md |
| 比较观测损失超过多个门槛的发生率与规模；计算阈值以上平均损失及平均超出额 | references/capabilities/compare-conditional-severity.md | references/capabilities/tail-dominance.md、references/capabilities/tail-scenarios.md |
| 专门核对历史名义预测区间命中率、宽度和上下错失；验证事前区间对已经到期实绩的覆盖 | references/capabilities/calibrate-forecast-intervals.md | references/capabilities/forecast-audit.md、references/capabilities/reestimate-delayed-work.md |
| 为最低服务能力设计备用方案和容量组合；比较同类备件、异构路线和可调拨资源 | references/capabilities/design-function-redundancy.md | references/capabilities/stress-dependencies.md、references/capabilities/bound-downside.md |
| 回溯早期曝光如何进入后续推荐并放大领先；用时间记录核查累积优势而非只看榜单 | references/capabilities/trace-accumulated-advantage.md | references/capabilities/causal-audit.md、references/capabilities/tail-dominance.md |
| 按不同时间窗重算波动率和成对相关性；检查相关系数是否随窗口切换反号或无定义 | references/capabilities/audit-window-stability.md | references/capabilities/tail-dominance.md、references/capabilities/audit-model-assumptions.md |

**非能力类查询**：
- 书名/作者/章节/整书概览 → references/overview.md
- 术语解释 → references/glossary.md
- 决策规则速查（不需要原文依据时） → references/cheatsheet.md
- 完整意图与关键词索引（本表未覆盖的意图先查这里） → references/capability-index.md

## 加载规则

- 每次任务先读本文件，再按路由表加载 **1** 张能力卡；任务明确跨域时最多加载 2 张。
- 概览/书名类问题不加载能力卡，用「核心原则」与 overview.md 回答。
- 路由表与 capability-index.md 都无法命中的意图，明确告知超出本书范围，不要硬套。

## 边界与判停

- 缺观察来源、单位、分母或关键机制时，交付可做的条件判断和需补资料。
- 累计或连带损失的上限不明时，先把它作为待验证暴露。
- 给出的模型区间与所问阈值不重叠时，保留估计缺口。
- 先按用户要看的交付物选卡。点预测、区间覆盖、拖期重估，或极端项占比、越阈幅度、分窗稳定性，都各有单独路由。
