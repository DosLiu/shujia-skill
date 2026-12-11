# 能力索引（完整版）

| capability_id | 标题 | 重要度 | 意图 | 关键词 | 能力卡 |
|---|---|---|---|---|---|
| cap.boyilun.classify-game | 选择博弈模型和效用范围 | high | 区分风险、独自优化与策略选择；判断效用或补偿能否加总；判断何时适用合作博弈 | 模型选择、风险与策略、可转移效用、TU、NTU | capabilities/classify-game.md |
| cap.boyilun.calibrate-utility | 用概率等价定个人效用 | high | 用端点彩票标定效用；根据概率比较期望效用；区分金额风险和偏好 | 期望效用、概率等价、vNM utility、正仿射变换 | capabilities/calibrate-utility.md |
| cap.boyilun.model-information | 构造博弈树和信息集 | high | 画行动顺序或信息树；区分谁知道某一步；检查信号与行动菜单 | information set、博弈树、完美信息、机会节点 | capabilities/model-information.md |
| cap.boyilun.build-normal-form | 从完整计划生成正规型 | high | 将扩展式转为正规型；枚举包含条件分支的纯策略；求策略组合的期望收益表 | strategy profile、normal form、正规型、机会期望 | capabilities/build-normal-form.md |
| cap.boyilun.solve-sequential-game | 从终局反推可见的零和博弈 | high | 逆向归纳；给出先后行动的最优策略；对有已知机会节点的零和树倒推 | backward induction、完美信息、零和树、逆向归纳 | capabilities/solve-sequential-game.md |
| cap.boyilun.solve-zero-sum-matrix | 求零和矩阵值并验证双方保障 | critical | 求纯鞍点；算最优混合概率和价值；核查极小极大证书 | minimax、纯鞍点、混合策略、零和、值 | capabilities/solve-zero-sum-matrix.md |
| cap.boyilun.evaluate-best-response | 用条件收益选择对给定对手的行动 | high | 给定对方策略求最佳反应；按私有类型和信号选动作；核查随机结果是否被对手看见 | best response、条件概率、私有类型、保障策略 | capabilities/evaluate-best-response.md |
| cap.boyilun.value-coalitions | 把联盟当作复合玩家求保障值 | critical | 从原规则计算联盟保障；核算联盟联合策略和补集响应；给出共同讨价前的可信底线 | 联盟价值、characteristic function、coalition、联合策略 | capabilities/value-coalitions.md |
| cap.boyilun.check-coalition-table | 检验与规范化联盟特征函数 | high | 验证联盟价值一致性；零简化、战略等价与换单位；改规则后复核联盟值和对称 | 超可加、补集、战略等价、reduced form、强制合并 | capabilities/check-coalition-table.md |
| cap.boyilun.test-domination | 核查联盟能否占优于一项分配 | critical | 检验谁会改投联盟；核算新分配是否能被联盟推翻；解释两份收益哪个占优 | imputation、占优、有效联盟、分配域 | capabilities/test-domination.md |
| cap.boyilun.verify-stable-set | 验证候选集的内部与外部稳定 | critical | 检查候选稳定集；找未覆盖或内部冲突的分配；区分网格核验和连续证明 | stable set、内部稳定、外部稳定、集合占优 | capabilities/verify-stable-set.md |
| cap.boyilun.solve-three-player-zero-sum | 求本质三人零和博弈的稳定集 | high | 求三人多数合作的全部标准形解；找固定一人收益的可行区间；把稳定集还原到原单位 | 三人零和、three-person、零和合作、三点解 | capabilities/solve-three-player-zero-sum.md |
| cap.boyilun.analyze-decomposition | 检验联盟分解和跨成分转移 | high | 检查局能不能拆分；辨认哑玩家；算两个独立子局允许的预算转移 | decomposition、splitting set、余量、excess、哑玩家 | capabilities/analyze-decomposition.md |
| cap.boyilun.analyze-voting | 检验最小获胜联盟、权重和支付方程 | critical | 求委员会最小获胜联盟；检验胜负能否用权重表达；计算主简单解方程 | 简单博弈、weighted majority、投票权、最小胜盟 | capabilities/analyze-voting.md |
| cap.boyilun.solve-chief-player-game | 求一名主要玩家的简单博弈解 | medium | 求一人加任一盟友可赢的稳定集；核对定额截面和对称解；区分特权规则与普通多数 | chief player、主导参与者、一人加任一盟友、特例稳定集 | capabilities/solve-chief-player-game.md |
| cap.boyilun.model-variable-sum | 构造变总和博弈的零和扩展 | high | 把一般博弈加虚构玩家；核查可分配的最大社会总值；检验虚构玩家是否为哑玩家 | general game、zero-sum extension、虚构玩家、变总和 | capabilities/model-variable-sum.md |
| cap.boyilun.evaluate-bilateral-trade | 求双边交易量和议价区间 | high | 算保留价上下限；从多单位估值确定成交量；求总付款与平均单价 | reservation value、双边垄断、边际对、平均单价 | capabilities/evaluate-bilateral-trade.md |
| cap.boyilun.evaluate-market-coalitions | 比较多方市场的竞争和联盟价值 | high | 比较两个买方竞争与联合；按联盟求可守恒配置的最大价值；分析独卖和独买的占优条件 | monopoly、monopsony、买方联盟、竞争区间 | capabilities/evaluate-market-coalitions.md |
| cap.boyilun.solve-finite-domination | 自有限占优图构造稳定集 | high | 计算有限无环图的稳定集；检验奇环或偶环的解；留下剥除轮次 | acyclic、有限占优图、有向环、稳定集 | capabilities/solve-finite-domination.md |
| cap.boyilun.compare-payment-grids | 重算整数支付网格的议价结果 | high | 对比最小支付单位变化；求整数议价的稳定集；检查网格近似和连续结果 | indivisible utility、支付格点、整数议价、支付精度 | capabilities/compare-payment-grids.md |
