---
name: boyilun
description: |
  用冯·诺伊曼和摩根斯顿《博弈论与经济行为》（Theory of Games and Economic Behavior）分析游戏规则、信息集、零和矩阵与极小极大策略、联盟特征函数、占优与稳定集、投票联盟、可转移效用、交易量与议价区间。用于求保障、检验分配或复算原书模型。一般非合作博弈的纳什均衡、私人信息的信念更新和实际价格预测需要各自的模型。
metadata:
  cangjie.generated-by: cangjie-tools v2.5.0
  cangjie.variant: single
  cangjie.bundle-id: bundle.theory-of-games-and-economic-behavior
  cangjie.capability-count: 20
  cangjie.entrypoint-count: 1
---
# 博弈论与经济行为 — 全书能力入口

## 触发与不触发

**适用**：与本书能力域相关的咨询与任务（见下方路由表的意图列）。
**不适用**：
- 一般非合作非零和均衡、重复博弈声誉、贝叶斯或机制设计任务使用相应框架。
- 现实交易预测需要估值、外部选项、市场规则和承诺证据。缺失时可先做明示假设的条件分析。

## 核心原则（常驻速览，概览类问题读到这里即可回答）

1. 先给出参与者、动作、信息、概率、支付和协议约束。市场估值、电话访谈和行为假设分别标注来源。
2. 行方最大化、列方最小化的约定应贯穿解答。以双侧保障核对矩阵值。
3. 多人合作先给联盟能协调的策略和支付域。占优见证同时给出全体成员严格改善与联盟支付上界。
4. 稳定集需要集内无冲突、集外全覆盖。有限枚举结论注明所覆盖的域。
5. 交易量、全体价值与分配区间分开计算。对手的可执行选择与补偿单位会改变结论。

## 能力路由（先读本表，按意图加载 1 张能力卡）

| 用户意图 | 先读 | 补读/备注 |
|---|---|---|
| 区分风险、独自优化与策略选择；判断效用或补偿能否加总；判断何时适用合作博弈 | references/capabilities/classify-game.md | references/capabilities/model-information.md、references/capabilities/value-coalitions.md |
| 用端点彩票标定效用；根据概率比较期望效用；区分金额风险和偏好 | references/capabilities/calibrate-utility.md | references/capabilities/classify-game.md、references/capabilities/build-normal-form.md |
| 画行动顺序或信息树；区分谁知道某一步；检查信号与行动菜单 | references/capabilities/model-information.md | references/capabilities/build-normal-form.md、references/capabilities/solve-sequential-game.md |
| 将扩展式转为正规型；枚举包含条件分支的纯策略；求策略组合的期望收益表 | references/capabilities/build-normal-form.md | references/capabilities/model-information.md、references/capabilities/solve-zero-sum-matrix.md |
| 逆向归纳；给出先后行动的最优策略；对有已知机会节点的零和树倒推 | references/capabilities/solve-sequential-game.md | references/capabilities/model-information.md、references/capabilities/solve-zero-sum-matrix.md |
| 求纯鞍点；算最优混合概率和价值；核查极小极大证书 | references/capabilities/solve-zero-sum-matrix.md | references/capabilities/build-normal-form.md、references/capabilities/evaluate-best-response.md |
| 给定对方策略求最佳反应；按私有类型和信号选动作；核查随机结果是否被对手看见 | references/capabilities/evaluate-best-response.md | references/capabilities/solve-zero-sum-matrix.md、references/capabilities/model-information.md |
| 从原规则计算联盟保障；核算联盟联合策略和补集响应；给出共同讨价前的可信底线 | references/capabilities/value-coalitions.md | references/capabilities/check-coalition-table.md、references/capabilities/solve-zero-sum-matrix.md |
| 验证联盟价值一致性；零简化、战略等价与换单位；改规则后复核联盟值和对称 | references/capabilities/check-coalition-table.md | references/capabilities/value-coalitions.md、references/capabilities/analyze-decomposition.md |
| 检验谁会改投联盟；核算新分配是否能被联盟推翻；解释两份收益哪个占优 | references/capabilities/test-domination.md | references/capabilities/value-coalitions.md、references/capabilities/verify-stable-set.md |
| 检查候选稳定集；找未覆盖或内部冲突的分配；区分网格核验和连续证明 | references/capabilities/verify-stable-set.md | references/capabilities/test-domination.md、references/capabilities/solve-finite-domination.md |
| 求三人多数合作的全部标准形解；找固定一人收益的可行区间；把稳定集还原到原单位 | references/capabilities/solve-three-player-zero-sum.md | references/capabilities/check-coalition-table.md、references/capabilities/verify-stable-set.md |
| 检查局能不能拆分；辨认哑玩家；算两个独立子局允许的预算转移 | references/capabilities/analyze-decomposition.md | references/capabilities/check-coalition-table.md、references/capabilities/verify-stable-set.md |
| 求委员会最小获胜联盟；检验胜负能否用权重表达；计算主简单解方程 | references/capabilities/analyze-voting.md | references/capabilities/value-coalitions.md、references/capabilities/solve-chief-player-game.md |
| 求一人加任一盟友可赢的稳定集；核对定额截面和对称解；区分特权规则与普通多数 | references/capabilities/solve-chief-player-game.md | references/capabilities/analyze-voting.md、references/capabilities/verify-stable-set.md |
| 把一般博弈加虚构玩家；核查可分配的最大社会总值；检验虚构玩家是否为哑玩家 | references/capabilities/model-variable-sum.md | references/capabilities/value-coalitions.md、references/capabilities/test-domination.md |
| 算保留价上下限；从多单位估值确定成交量；求总付款与平均单价 | references/capabilities/evaluate-bilateral-trade.md | references/capabilities/model-variable-sum.md、references/capabilities/evaluate-market-coalitions.md |
| 比较两个买方竞争与联合；按联盟求可守恒配置的最大价值；分析独卖和独买的占优条件 | references/capabilities/evaluate-market-coalitions.md | references/capabilities/evaluate-bilateral-trade.md、references/capabilities/value-coalitions.md |
| 计算有限无环图的稳定集；检验奇环或偶环的解；留下剥除轮次 | references/capabilities/solve-finite-domination.md | references/capabilities/verify-stable-set.md、references/capabilities/compare-payment-grids.md |
| 对比最小支付单位变化；求整数议价的稳定集；检查网格近似和连续结果 | references/capabilities/compare-payment-grids.md | references/capabilities/solve-finite-domination.md、references/capabilities/evaluate-market-coalitions.md |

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

- 如果规则、收益、概率或可缔约性未确定，列出会改变结论的输入与可检验情景。
- 检查原单位和日期。支付整数化、参与者强制合并、规则变更都要重新核验解域。
- 若只完成上下界、有限枚举或单一特例，在结论中写清证明范围。
