---
name: hassabis-infinity-machine
description: |
  在查阅《哈萨比斯：谷歌AI之脑》或要把 DeepMind 的研究做法用到真实项目时调用。适用于拆研发里程碑、检验最难假设、审核评测口径、把类比变成可测机制、选择学习信号、决定项目是否改道、合并并行实验、核查独立反馈、比较伙伴、设计工作流试点、评审上线与监督、用少量示例定格式，以及整理争议证据。仅查无关事实、逐字翻译和常规执行请求直接按原任务处理。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: single
  cangjie.bundle-id: bundle.hassabis-infinity-machine
  cangjie.capability-count: 14
  cangjie.entrypoint-count: 1
---
# 哈萨比斯：谷歌AI之脑 — 全书能力入口

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 遇到与本书方法无关的翻译、简单查找或常规执行请求时按原任务处理。
- 需要具体医学、法律或投资决定时，交付限定于资料核对、问题清单及适合专业复核的事实。

## 核心原则（常驻速览，概览类问题读到这里即可回答）

1. 先用使用者在乎的成果定义目标。如把远期目标写成路线图，给下一阶段单独写一项能核验的证据。
2. 在增加预算前，优先测试一旦失败就会改变决策的假设。跨方案比较给出任务、分母、基线、提示与资源条件。
3. 当前的技术路线由问题、数据与结果反馈决定。遇到停滞，有可测的新解释就限额试验，达到复查节点再决定是否投入。
4. 探索时允许多路并行。走向交付时指定共用基线、统一测试，逐项合并并核查扩展后的结果。
5. 在一线查实际瓶颈。在上线和治理情境，核对真实收益、风险证据、已授权的决定人和能执行暂停的负责人。

## 能力路由（先读本表，按意图加载 1 张能力卡）

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 这个研究怎么拆成可验里程碑；怎样选首个研究靶点 | references/capabilities/plan-research-milestones.md | references/capabilities/test-critical-assumption.md、references/capabilities/review-stalled-project.md |
| 先做什么实验才值得加预算；一个便宜的试验怎么证明最难的那点 | references/capabilities/test-critical-assumption.md | references/capabilities/plan-research-milestones.md、references/capabilities/audit-eval-comparison.md、references/capabilities/test-cross-domain-analogy.md、references/capabilities/review-stalled-project.md |
| 两份模型成绩能直接比较吗；怎么设计可信的外部盲测 | references/capabilities/audit-eval-comparison.md | references/capabilities/review-release-readiness.md、references/capabilities/design-few-shot-examples.md、references/capabilities/test-critical-assumption.md、references/capabilities/converge-parallel-experiments.md |
| 能把这个领域的机制移到另一个领域吗；两个解释怎样用一次观察区分 | references/capabilities/test-cross-domain-analogy.md | references/capabilities/test-critical-assumption.md、references/capabilities/choose-learning-feedback.md |
| 应该从示例学还是靠试错；奖励信号很稀疏怎么选方法 | references/capabilities/choose-learning-feedback.md | references/capabilities/design-few-shot-examples.md、references/capabilities/test-cross-domain-analogy.md |
| 项目卡住了还值不值得继续；新方法一开始降分，该换方向吗 | references/capabilities/review-stalled-project.md | references/capabilities/plan-research-milestones.md、references/capabilities/test-critical-assumption.md、references/capabilities/restore-independent-feedback.md |
| 并行试验怎么汇入同一个版本；几个小组争资源如何比改动 | references/capabilities/converge-parallel-experiments.md | references/capabilities/audit-eval-comparison.md |
| 团队都说可以，怎么拿到真实信息；三份好评是否是三个独立来源 | references/capabilities/restore-independent-feedback.md | references/capabilities/verify-contested-account.md、references/capabilities/review-stalled-project.md |
| 选哪家研究合作方；对方承诺给算力，怎样看是否能兑现 | references/capabilities/compare-research-partners.md | references/capabilities/stress-test-oversight.md |
| 在现场流程里哪里值得试点；应该做预测还是先把结果送到人 | references/capabilities/pilot-real-workflow.md | references/capabilities/review-release-readiness.md |
| 这个 AI 功能能否放量；上线审核需要哪两类证据 | references/capabilities/review-release-readiness.md | references/capabilities/pilot-real-workflow.md、references/capabilities/stress-test-oversight.md、references/capabilities/audit-eval-comparison.md |
| 评审组的叫停决定实际能执行吗；章程的否决权遇到业务压力还有效吗 | references/capabilities/stress-test-oversight.md | references/capabilities/review-release-readiness.md、references/capabilities/compare-research-partners.md |
| 给模型几条示例让它按固定字段回答；few-shot 提示怎么对齐格式和缺值 | references/capabilities/design-few-shot-examples.md | references/capabilities/audit-eval-comparison.md、references/capabilities/choose-learning-feedback.md |
| 会议到底是同意还是正式批准；有人说的时间和记录里的时间冲突 | references/capabilities/verify-contested-account.md | references/capabilities/restore-independent-feedback.md |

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

- 关键样本、授权、基线、目标或责任人缺失时，说明可完成的部分及下一项要取得的证据，暂缓作放量、归因或加码判断。
- 根据用户要的交付选最贴近的一张能力卡。复合请求才依次加载互补卡，明确每步输出。
