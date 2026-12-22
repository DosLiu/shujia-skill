---
name: makesiyuanli
description: |
  调用埃里克·乔根森《马斯克原理》的具体方法来做任务，包括总效用、第一性原理、材料成本下限、极限思维、五步工作法、可回退试验、原型反馈、交付瓶颈、并行排期或阶段商业化。也可查全书原则、案例、术语和出处。遇到已有明确方法的相邻书籍，按用户点明的来源操作。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: single
  cangjie.bundle-id: bundle.the-book-of-elon
  cangjie.capability-count: 20
  cangjie.entrypoint-count: 1
---
# 马斯克原理 — 全书能力入口

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 实时市场结论、医疗或技术安全评估按用户所需的独立资料和专业条件执行。
- 纯翻译、通用事实查询以及明确指名另一本书的任务按所属请求处理。
- 书中的工时、极端下注和长期预测作为来源背景提供。

## 核心原则（常驻速览，概览类问题读到这里即可回答）

1. 从会真正受益的人及可核实的改善开始，把个人兴趣、投入与损失各自记录。
2. 从基础事实核对可行性，把希望、行业做法和现实约束分开，再寻找可推翻结论的证据。
3. 先质疑需求和试着删减，再简化优化、加速和考虑自动化。改动要保留质量验收与恢复路径。
4. 搭出能测试的原型，用使用者和一线执行者提供的真实反馈修订计划。
5. 在有清楚依赖和容量条件时并行推进，以实际有效交付判断系统瓶颈。
6. 将技术进展、外部承诺、实际收付及下阶段资金要求各自列明。

## 能力路由（先读本表，按意图加载 1 张能力卡）

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 比较两个提案能给多少人带来多大改善；为候选方向计算同口径的总效用；明确哪里缺少受益人数或改善数据 | references/capabilities/compare-benefit.md | references/capabilities/check-first-principles.md、references/capabilities/test-payment-path.md |
| 用马斯克的第一性原理检验一个新方案；质疑行业惯例是不是硬限制；列出重要假设和反证试验 | references/capabilities/check-first-principles.md | references/capabilities/test-limiting-cases.md、references/capabilities/estimate-material-cost.md、references/capabilities/plan-recoverable-test.md |
| 从物料清单计算理论成本下限；比较成品成本与原材料成本的倍率；找出优先排查的高成本部件 | references/capabilities/estimate-material-cost.md | references/capabilities/check-first-principles.md、references/capabilities/test-limiting-cases.md、references/capabilities/review-delivery-boundary.md |
| 区分成本问题来自规模还是设计；倒推理想产品需要哪些工具和工艺；做极大或极小的限制检验 | references/capabilities/test-limiting-cases.md | references/capabilities/check-first-principles.md、references/capabilities/estimate-material-cost.md、references/capabilities/find-throughput-constraint.md |
| 进入陌生领域并安排学习路径；用语义树整理需要掌握的知识；列出适合向专家请教的疑难 | references/capabilities/learn-with-knowledge-tree.md | references/capabilities/check-first-principles.md、references/capabilities/prototype-feedback.md |
| 设计一个可用原型并收集反馈；根据试用结果决定优先开发什么；给第一版原型设真实验证任务 | references/capabilities/prototype-feedback.md | references/capabilities/inspect-product-design.md、references/capabilities/plan-recoverable-test.md、references/capabilities/stage-market-entry.md |
| 跨团队的信息层层转述导致返工；直接核对一线异常或重复工序；协调设计与执行的接口冲突 | references/capabilities/trace-frontline-issue.md | references/capabilities/five-step-algorithm.md、references/capabilities/find-throughput-constraint.md、references/capabilities/trim-meetings.md |
| 准备结构化面试来核实真实能力；查候选人所说的项目贡献；用困难情景提问减少对学历和名气的依赖 | references/capabilities/interview-for-evidence.md | references/capabilities/trace-frontline-issue.md、references/capabilities/choose-progress-metric.md |
| 按马斯克五步工作法审查存量流程；判断哪些工序值得删掉或自动化；分析自动化前是否保留了错误需求 | references/capabilities/five-step-algorithm.md | references/capabilities/trace-frontline-issue.md、references/capabilities/find-throughput-constraint.md、references/capabilities/plan-recoverable-test.md |
| 把高风险功能放到可恢复的环境试验；设计可回退的试点和停机条件；复核风险清单如何覆盖未知或偶发故障 | references/capabilities/plan-recoverable-test.md | references/capabilities/prototype-feedback.md、references/capabilities/five-step-algorithm.md、references/capabilities/check-support-interruption.md |
| 把可并行的工作拆开排期；计算外部等待和项目最早完成时间；核对压缩排期是否可承诺 | references/capabilities/schedule-parallel-work.md | references/capabilities/trim-meetings.md、references/capabilities/protect-survival-milestone.md、references/capabilities/find-throughput-constraint.md |
| 找出产线最慢环节或缺料瓶颈；分析工序高效却交付慢的原因；检验一次局部改善能否提高总体产出 | references/capabilities/find-throughput-constraint.md | references/capabilities/five-step-algorithm.md、references/capabilities/choose-progress-metric.md、references/capabilities/review-delivery-boundary.md |
| 设计从高价小市场走向大众的进入路径；给新技术产品选择首批可付费客户；区分首单、试制、量产和下一阶段所需资源 | references/capabilities/stage-market-entry.md | references/capabilities/compare-benefit.md、references/capabilities/prototype-feedback.md、references/capabilities/test-payment-path.md、references/capabilities/protect-survival-milestone.md |
| 现金或交付临界点前决定优先顺序；找出必须先保住的短期里程碑；梳理当前资金和回款什么时候才能支撑下一步 | references/capabilities/protect-survival-milestone.md | references/capabilities/stage-market-entry.md、references/capabilities/schedule-parallel-work.md、references/capabilities/test-payment-path.md |
| 核对自制和外包由谁负责更合适；找出供应商层级或渠道影响交期及用户反馈之处；设计一个能比较内部和外部能力的小试点 | references/capabilities/review-delivery-boundary.md | references/capabilities/trace-frontline-issue.md、references/capabilities/find-throughput-constraint.md、references/capabilities/stage-market-entry.md |
| 判断社会需求能不能靠市场自我维持；核实谁会为免费或低价服务持续付费；比较收费、资助和混合的验证路径 | references/capabilities/test-payment-path.md | references/capabilities/compare-benefit.md、references/capabilities/stage-market-entry.md、references/capabilities/protect-survival-milestone.md |
| 为团队进度选一个有用的指标；识别计数指标掩盖质量或最终交付；把代理量补上分母、暴露条件与核查办法 | references/capabilities/choose-progress-metric.md | references/capabilities/find-throughput-constraint.md、references/capabilities/prototype-feedback.md、references/capabilities/plan-recoverable-test.md |
| 检查备份有没有和主系统共用同一单点；做外援停止或供应商中断的存续推演；确认关键依赖是否有独立替代 | references/capabilities/check-support-interruption.md | references/capabilities/plan-recoverable-test.md、references/capabilities/review-delivery-boundary.md、references/capabilities/choose-progress-metric.md |
| 削减没有产出的周会；决定谁需要参加哪一段会议；紧急复盘结束后恢复低频协调 | references/capabilities/trim-meetings.md | references/capabilities/schedule-parallel-work.md、references/capabilities/trace-frontline-issue.md |
| 把好看或不好看的设计意见说清楚；比较两个产品外形方案并保留实用条件；把模糊审美反馈变成下一版可测调整 | references/capabilities/inspect-product-design.md | references/capabilities/prototype-feedback.md、references/capabilities/test-limiting-cases.md、references/capabilities/choose-progress-metric.md |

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

- 当关键成本、分母、周期或基线无法对齐时，展示当前可证部分和补数据项。
- 当删减或试验的许可、恢复或质量条件未满足时，停在范围定义和验证计划。
- 当外部承诺、硬截止或有效产出未知时，保留条件性判断与复查动作。
