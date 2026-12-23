# 能力索引（完整版）

| capability_id | 标题 | 重要度 | 意图 | 关键词 | 能力卡 |
|---|---|---|---|---|---|
| cap.the-black-swan.surprise-review | 复原事前预期 | high | 判定对谁构成黑天鹅或灰天鹅；查证哪些警告真的存在于事前；核对事前预料到类别却漏了幅度 | 黑天鹅、灰天鹅、事前、观察者、hindsight | capabilities/surprise-review.md |
| cap.the-black-swan.classify-exposure | 判断决策的四象限 | critical | 给决策定位四象限或判断模型能不能用；比较固定结算与按严重度计费的风险；检查已知规则外是否遗漏实际暴露 | 第四象限、复杂获益、固定赔付、游戏谬误、payoff | capabilities/classify-exposure.md |
| cap.the-black-swan.tail-dominance | 检查极端项对总体的影响 | critical | 比较最大值份额与剔除前后总体；检查均值是否被头部几次拉动；检查波动率或相关性在时间窗口是否稳定 | 极端斯坦、集中度、去掉最大值、样本敏感性、top-k | capabilities/tail-dominance.md |
| cap.the-black-swan.test-assumptions | 检验稳定经验和反例 | critical | 判断一条反例能否推翻从不或总是；检查从没发生所以不会发生的论证；设计能区分猜想的观察或试验 | 证伪、反例、没有检测到、火鸡问题、falsification | capabilities/test-assumptions.md |
| cap.the-black-swan.causal-audit | 审查事后因果叙事 | high | 把事故复盘中的事实与原因分离；核查同一消息为何能解释相反结果；从单一结果比较多种可能成因 | 叙述谬误、事后归因、逆向问题、时间线、postmortem | capabilities/causal-audit.md |
| cap.the-black-swan.missing-cases | 审计遗漏样本和分母 | critical | 核查成功故事里的失败者和分母；审计只剩上线或存活样本的比率；对尚有未知结果的队列估计上下界 | 沉默的证据、幸存者偏差、分母、失访、survivorship bias | capabilities/missing-cases.md |
| cap.the-black-swan.forecast-audit | 校准预测与计划 | high | 回测点预测和最近一期基线；检查预测区间有没有覆盖实绩；评估计划依赖单值与已经出现拖期的情形 | 覆盖率、朴素基线、计划谬误、预测校准、forecast audit | capabilities/forecast-audit.md |
| cap.the-black-swan.bound-downside | 核算损失上限与杠铃预算 | critical | 为策略定最大可承受损失；用杠铃分配核心资源与探索池；检查多项试验一起失败会不会穿透底线 | 杠铃策略、坏结果上限、下行截断、损失预算、barbell | capabilities/bound-downside.md |
| cap.the-black-swan.small-experiments | 设计可回滚的小试 | high | 设计多项低成本探测试验；用有界试验寻找新用途；决定如何验证意外信号并何时扩展 | 正面黑天鹅、偏应用、小实验、可选择性、serendipity | capabilities/small-experiments.md |
| cap.the-black-swan.stress-dependencies | 核查共因失效与冗余 | critical | 检查双供应商或两套备份的共因失效；画风险枢纽与反馈路径；按最低服务与切换时间验收冗余 | 共因失效、冗余、枢纽、备援、common cause | capabilities/stress-dependencies.md |
| cap.the-black-swan.tail-scenarios | 计算幂律超过数情景 | high | 用给定幂律指数换算超过阈值的次数；检验尾指数选择改变多少尾部估计；确认阈值和样本够不够做尾部情景 | 超过数、幂律、灰天鹅、尾指数、exceedance count | capabilities/tail-scenarios.md |
| cap.the-black-swan.intervention-audit | 比较干预及其副作用 | high | 比较干预、不行动与小范围试行；检查谁拿当期奖金谁承担后续损失；审查无投诉是否足以证明改动安全 | 医源性伤害、干预、激励错配、风险转嫁、iatrogenics | capabilities/intervention-audit.md |
