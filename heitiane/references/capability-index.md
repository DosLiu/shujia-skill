# 能力索引（完整版）

| capability_id | 标题 | 重要度 | 意图 | 关键词 | 能力卡 |
|---|---|---|---|---|---|
| cap.the-black-swan.surprise-review | 复原事前预期 | high | 判定对谁构成黑天鹅或灰天鹅；查证哪些警告真的存在于事前；核对事前预料到类别却漏了幅度 | 黑天鹅、灰天鹅、事前、观察者、hindsight | capabilities/surprise-review.md |
| cap.the-black-swan.classify-exposure | 判断决策的四象限 | critical | 按生成机制和实际结算的两轴定位四象限；比较固定结算与按严重度计费的风险，并看能否限制暴露 | 第四象限、复杂获益、固定赔付、游戏谬误、payoff | capabilities/classify-exposure.md |
| cap.the-black-swan.tail-dominance | 检查极端项对总体的影响 | critical | 比较最大值份额与剔除前后总体；检查均值或合计结论是否被几笔极端观测拉动 | 极端斯坦、集中度、去掉最大值、样本敏感性、top-k | capabilities/tail-dominance.md |
| cap.the-black-swan.test-assumptions | 检验稳定经验和反例 | critical | 判断一条反例能否推翻从不或总是；检查从没发生所以不会发生的论证；设计能区分猜想的观察或试验 | 证伪、反例、没有检测到、火鸡问题、falsification | capabilities/test-assumptions.md |
| cap.the-black-swan.causal-audit | 审查事后因果叙事 | high | 把事故复盘中的事实与原因分离；核查同一消息为何能解释相反结果；从单一结果比较多种可能成因 | 叙述谬误、事后归因、逆向问题、时间线、postmortem | capabilities/causal-audit.md |
| cap.the-black-swan.missing-cases | 审计遗漏样本和分母 | critical | 核查成功故事里的失败者和分母；审计只剩上线或存活样本的比率；对尚有未知结果的队列估计上下界 | 沉默的证据、幸存者偏差、分母、失访、survivorship bias | capabilities/missing-cases.md |
| cap.the-black-swan.forecast-audit | 校准预测与计划 | high | 用同一时距回测点预测和最近一期朴素基线；评估整个计划是否过度依赖单值预测、误差后果和复查条件 | 覆盖率、朴素基线、计划谬误、预测校准、forecast audit | capabilities/forecast-audit.md |
| cap.the-black-swan.bound-downside | 核算损失上限与杠铃预算 | critical | 为策略定最大可承受损失；用杠铃分配核心资源与探索池；检查多项试验一起失败会不会穿透底线 | 杠铃策略、坏结果上限、下行截断、损失预算、barbell | capabilities/bound-downside.md |
| cap.the-black-swan.small-experiments | 设计可回滚的小试 | high | 设计多项低成本探测试验；用有界试验寻找新用途；决定如何验证意外信号并何时扩展 | 正面黑天鹅、偏应用、小实验、可选择性、serendipity | capabilities/small-experiments.md |
| cap.the-black-swan.stress-dependencies | 核查共因失效与冗余 | critical | 对现有主备路径查共同故障源和级联；模拟共同依赖失效并验证现有备份能否恢复服务 | 共因失效、冗余、枢纽、备援、common cause | capabilities/stress-dependencies.md |
| cap.the-black-swan.tail-scenarios | 计算幂律超过数情景 | high | 用给定幂律指数换算超过阈值的次数；检验尾指数选择改变多少尾部估计；确认阈值和样本够不够做尾部情景 | 超过数、幂律、灰天鹅、尾指数、exceedance count | capabilities/tail-scenarios.md |
| cap.the-black-swan.intervention-audit | 比较干预及其副作用 | high | 比较做与不做的后果、延迟和撤回条件；审查干预的副作用、未采取措施的代价和退出时点 | 医源性伤害、干预、激励错配、风险转嫁、iatrogenics | capabilities/intervention-audit.md |
| cap.the-black-swan.audit-model-assumptions | 核查模型的现实前提 | high | 分开核算封闭规则的结果与现实适用性；逐项核查模型迁移、独立性和模型外损失 | 游戏谬误、模型迁移、规则内概率、模型外暴露 | capabilities/audit-model-assumptions.md |
| cap.the-black-swan.reestimate-delayed-work | 重估拖期后的剩余时间 | high | 按已拖到时点重算同类工作的条件剩余时间；分已完工、右删失和是否到过该时点未知 | 剩余工期、条件剩余时间、右删失、拖期 | capabilities/reestimate-delayed-work.md |
| cap.the-black-swan.simulate-selection-baseline | 模拟随机筛选后的赢家 | high | 按事后挑选胜者的同一规则算随机基线；比较预先指定的一个人与全队至少一个连胜者 | 事后选赢家、随机筛选、连胜基线、多重筛选 | capabilities/simulate-selection-baseline.md |
| cap.the-black-swan.check-event-containment | 核查叙述中的概率包含关系 | high | 检查同口径的子事件概率有没有超过母事件；将条件概率换算为同分母的联合概率 | 叙述谬误、包含关系、联合概率、同一分母 | capabilities/check-event-containment.md |
| cap.the-black-swan.normalize-risk-statements | 统一风险陈述的暴露单位 | high | 统一每次、每期和每百次的风险陈述；区分次数期望与至少一次的概率 | 风险表达、暴露单位、至少一次、每次概率 | capabilities/normalize-risk-statements.md |
| cap.the-black-swan.audit-incentive-timing | 核查奖励与损失的结算时差 | high | 核对谁决定、谁先拿奖励、谁晚些承担损失；计算同一批次的奖励与到期损失复查的时差 | 激励错配、奖励结算日、迟到损失、风险自担 | capabilities/audit-incentive-timing.md |
| cap.the-black-swan.compare-conditional-severity | 比较越过阈值后的损失 | high | 比较观测损失超过多个门槛的发生率与规模；计算阈值以上平均损失及平均超出额 | 条件严重度、越阈损失、平均超出额、超过比例 | capabilities/compare-conditional-severity.md |
| cap.the-black-swan.calibrate-forecast-intervals | 检查事前预测区间的覆盖率 | high | 专门核对历史名义预测区间命中率、宽度和上下错失；验证事前区间对已经到期实绩的覆盖 | 预测区间、覆盖率、上下界错失、名义覆盖率 | capabilities/calibrate-forecast-intervals.md |
| cap.the-black-swan.design-function-redundancy | 设计可验收的功能冗余 | high | 为最低服务能力设计备用方案和容量组合；比较同类备件、异构路线和可调拨资源 | 功能冗余、替代路线、备用组合、切换演练 | capabilities/design-function-redundancy.md |
| cap.the-black-swan.trace-accumulated-advantage | 追溯领先是怎样被放大的 | high | 回溯早期曝光如何进入后续推荐并放大领先；用时间记录核查累积优势而非只看榜单 | 累积优势、马太效应、早期曝光、推荐反馈 | capabilities/trace-accumulated-advantage.md |
| cap.the-black-swan.audit-window-stability | 重算不同时间窗的波动与相关性 | high | 按不同时间窗重算波动率和成对相关性；检查相关系数是否随窗口切换反号或无定义 | 分窗重算、相关性漂移、样本标准差、稳定性 | capabilities/audit-window-stability.md |
