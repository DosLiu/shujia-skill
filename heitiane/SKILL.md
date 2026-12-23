---
name: heitiane
description: |
  用《黑天鹅》审查重大的不确定性决策、黑天鹅事件、第四象限、极端项、预测、尾部损失、证伪、幸存者偏差、可回滚试验或冗余。适用于书中术语查阅及有明确产出的风险审查。普通排版、单词翻译、给定规则内的概率练习按各自任务直接处理。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: single
  cangjie.bundle-id: bundle.the-black-swan
  cangjie.capability-count: 12
  cangjie.entrypoint-count: 1
---
# 《黑天鹅》 — 全书能力入口

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 日常文本处理、纯翻译和规则已知的教科书演算按原任务执行。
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
| 给决策定位四象限或判断模型能不能用；比较固定结算与按严重度计费的风险；检查已知规则外是否遗漏实际暴露 | references/capabilities/classify-exposure.md | references/capabilities/tail-dominance.md、references/capabilities/bound-downside.md、references/capabilities/surprise-review.md |
| 比较最大值份额与剔除前后总体；检查均值是否被头部几次拉动；检查波动率或相关性在时间窗口是否稳定 | references/capabilities/tail-dominance.md | references/capabilities/classify-exposure.md、references/capabilities/tail-scenarios.md |
| 判断一条反例能否推翻从不或总是；检查从没发生所以不会发生的论证；设计能区分猜想的观察或试验 | references/capabilities/test-assumptions.md | references/capabilities/causal-audit.md、references/capabilities/forecast-audit.md |
| 把事故复盘中的事实与原因分离；核查同一消息为何能解释相反结果；从单一结果比较多种可能成因 | references/capabilities/causal-audit.md | references/capabilities/surprise-review.md、references/capabilities/test-assumptions.md、references/capabilities/missing-cases.md |
| 核查成功故事里的失败者和分母；审计只剩上线或存活样本的比率；对尚有未知结果的队列估计上下界 | references/capabilities/missing-cases.md | references/capabilities/causal-audit.md、references/capabilities/forecast-audit.md |
| 回测点预测和最近一期基线；检查预测区间有没有覆盖实绩；评估计划依赖单值与已经出现拖期的情形 | references/capabilities/forecast-audit.md | references/capabilities/missing-cases.md、references/capabilities/bound-downside.md |
| 为策略定最大可承受损失；用杠铃分配核心资源与探索池；检查多项试验一起失败会不会穿透底线 | references/capabilities/bound-downside.md | references/capabilities/classify-exposure.md、references/capabilities/stress-dependencies.md、references/capabilities/small-experiments.md |
| 设计多项低成本探测试验；用有界试验寻找新用途；决定如何验证意外信号并何时扩展 | references/capabilities/small-experiments.md | references/capabilities/bound-downside.md、references/capabilities/test-assumptions.md、references/capabilities/intervention-audit.md |
| 检查双供应商或两套备份的共因失效；画风险枢纽与反馈路径；按最低服务与切换时间验收冗余 | references/capabilities/stress-dependencies.md | references/capabilities/classify-exposure.md、references/capabilities/bound-downside.md、references/capabilities/intervention-audit.md |
| 用给定幂律指数换算超过阈值的次数；检验尾指数选择改变多少尾部估计；确认阈值和样本够不够做尾部情景 | references/capabilities/tail-scenarios.md | references/capabilities/tail-dominance.md、references/capabilities/classify-exposure.md |
| 比较干预、不行动与小范围试行；检查谁拿当期奖金谁承担后续损失；审查无投诉是否足以证明改动安全 | references/capabilities/intervention-audit.md | references/capabilities/bound-downside.md、references/capabilities/stress-dependencies.md、references/capabilities/missing-cases.md |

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
