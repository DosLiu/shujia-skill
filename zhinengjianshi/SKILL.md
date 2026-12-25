---
name: zhinengjianshi
description: |
  《智能简史》麦克斯·班尼特全书能力入口。用于查阅五个智能突破及术语，或执行局部反馈、线索归因、迟到奖励、模式识别、探索、有限推演、反事实复盘、目标分层、视角核对、示范学习、练习课程、知识交接和 AI 能力对照测试。A Brief History of Intelligence，Max Bennett。纯翻译、通用计算、医学指导和部署操作采用各自的工作流程。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: single
  cangjie.bundle-id: bundle.a-brief-history-of-intelligence
  cangjie.capability-count: 13
  cangjie.entrypoint-count: 1
---
# 智能简史 — 全书能力入口

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 纯算术、无关翻译或一般写作。
- 诊断疾病、给药、动物实验操作、替代专业判断。
- 依据流畅回答直接判定内部机制、未经授权代行现实动作。

## 核心原则（常驻速览，概览类问题读到这里即可回答）

1. 识别任务需要处理的真正信息，从线索、状态、行动及结果中确定可检验的环节。
2. 即时反应、结果更新、未来推演、角色视角和思想传递要求不同的输入与验证。
3. 情况稳定时使用已验证的行动，遇条件变化或难以区分的选项时再暂停并扩大观察。
4. 标明哪些是原书所述观察、哪些是作者解释、哪些是本次应用的假设和实现约定。
5. 判断模型或人员是否掌握能力，用有明确预期的新例和反例完成对照。

## 能力路由（先读本表，按意图加载 1 张能力卡）

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 信号断续时决定继续、转向和停止；设计可复核的局部反馈 | references/capabilities/feedback-steering.md | references/capabilities/cue-attribution.md、references/capabilities/targeted-exploration.md |
| 判断同时出现的多个提示中谁能预测结果；区分联结消退、恢复和重学 | references/capabilities/cue-attribution.md | references/capabilities/delayed-feedback.md、references/capabilities/recognition-evaluation.md |
| 为延迟回报拆开反馈与遗漏；计算相邻预测变化并记录终点 | references/capabilities/delayed-feedback.md | references/capabilities/cue-attribution.md、references/capabilities/counterfactual-review.md |
| 定位分类错误和旧能力退步；构造泛化及不变性的对照 | references/capabilities/recognition-evaluation.md | references/capabilities/test-ai-capability.md |
| 奖励很少时挑下一轮探索；检查新进展是否变成无效新奇 | references/capabilities/targeted-exploration.md | references/capabilities/feedback-steering.md、references/capabilities/bounded-simulation.md |
| 决定先按惯例做还是暂停推演；在变化后比较少数行动方案 | references/capabilities/bounded-simulation.md | references/capabilities/goal-hierarchy.md、references/capabilities/counterfactual-review.md |
| 复盘如果当时换行动会怎样；把事后归因转成可验证假设 | references/capabilities/counterfactual-review.md | references/capabilities/bounded-simulation.md、references/capabilities/delayed-feedback.md |
| 把目标分解成子目标、动作和完成证据；行动遇阻时保留已完成步骤并重规划 | references/capabilities/goal-hierarchy.md | references/capabilities/bounded-simulation.md、references/capabilities/perspective-check.md |
| 推断他人所知道的信息和可能意图；按未来处境重估自己的准备 | references/capabilities/perspective-check.md | references/capabilities/knowledge-handoff.md |
| 把专家示范拆成能复现的步骤；用纠错和新例核对学会与否 | references/capabilities/learn-from-demonstration.md | references/capabilities/scaffold-learning.md、references/capabilities/knowledge-handoff.md |
| 设计由简到难的学习任务和验收；从重复熟题转到新样例测试 | references/capabilities/scaffold-learning.md | references/capabilities/learn-from-demonstration.md |
| 把项目经验写成可维护的交接卡；做共同术语、复执行与版本验收 | references/capabilities/knowledge-handoff.md | references/capabilities/perspective-check.md、references/capabilities/scaffold-learning.md |
| 检查模型在陌生状态或角色变化下是否仍能完成任务；判断当前 AI 测试能支持什么样的能力主张 | references/capabilities/test-ai-capability.md | references/capabilities/recognition-evaluation.md、references/capabilities/perspective-check.md |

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

- 若判定所需的事实或约束不全，交付可完成部分、缺失项与最小的补证动作。
- 出现来源冲突或需要检验书中的神经和演化假说时，回到阅读总览，标明证据及可验证范围。
- 能力到达完整交付物与复核条件即可停止加载其它卡片。
