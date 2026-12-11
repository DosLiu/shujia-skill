# 原书任务覆盖审计

以整书分析形成的 31 项原书任务为分母。候选编号可在本项目的分视角记录回查。卡片内的适用条件须与输入相符。

| 原书任务 | 原文位置 | 候选证据编号 | 判定及交付 |
|---|---|---|---|
| `model-scope` 判断属于独自优化、对自然风险作选择或策略相依。识别人数、联盟和总和是否可能变化的问题。 | §§1–2、§§4–5、§12 | f01、f05、p01、c04、ce01、g02、g03、g10 | 可执行。[`classify-game`](references/capabilities/classify-game.md)。 |
| `utility-calibration` 用端点彩票为中间结果定效用或区间，检查题目是否满足概率混合条件。 | §§3.2–3.8、A.1–A.3 | f02、f28、p02、p32、c01、c22、ce02、ce03、ce28、g01 | 可执行。[`calibrate-utility`](references/capabilities/calibrate-utility.md)。 |
| `game-tree` 写出行动者、动作、机会概率和收束条件。 | §§5–9、图 9–10 | f03、f04、p03、p04、c02、c04、ce01、ce04、ce05、g02、g03、g04、g05 | 可执行。[`model-information`](references/capabilities/model-information.md)。 |
| `information-set` 以行动之前实际可见的信号和可选菜单对历史分组。 | §§6.3–6.4、9.1–10.4 | f03、f06、f09、f10、p03、c02、c07、ce04、ce05、g04、g05 | 可执行。[`model-information`](references/capabilities/model-information.md)。 |
| `normal-form` 枚举每人的完整计划并对机会求期望。 | §§11–12 | f04、p04、c02、ce05、g02、g03、g04、g05 | 可执行。[`build-normal-form`](references/capabilities/build-normal-form.md)。 |
| `pure-saddle` 比较行最小、列最大和纯鞍点，明确玩家的行列方向。 | §§13–14、图 11–15 | f05、f07、p05、p08、c03、c05、ce06、ce07、g05、g07、g08 | 可执行。[`solve-zero-sum-matrix`](references/capabilities/solve-zero-sum-matrix.md)。 |
| `backward-evaluation` 对完美信息的二人零和树由终局向前求值。 | §15 | f06、p06、c04、ce04、ce06、g03、g04、g08 | 可执行。[`solve-sequential-game`](references/capabilities/solve-sequential-game.md)。 |
| `mixed-guarantee` 求并验证行方和列方的最优混合策略。 | §§16–17、§18.1–18.5 | f07、f08、p07、p08、p09、c03、c05、c06、c07、ce06、ce07、ce08、g05、g06、g07、g08、g09 | 可执行。[`solve-zero-sum-matrix`](references/capabilities/solve-zero-sum-matrix.md)。 |
| `best-response` 分别计算保障策略和针对给定对方行为的最佳反应。 | §17.10、§19.9–19.10 | f08、f10、p05、p07、p09、p11、c05、c07、ce08、ce22、g09 | 可执行。[`evaluate-best-response`](references/capabilities/evaluate-best-response.md)。 |
| `private-randomness` 在有限离散例中核对私人随机结果的不可见性与等价概率，或验证给定的循环构造。 | §§17.1–17.4、18.6–18.7 | f07、f09、p10、c03、c06、ce06、ce09、g03、g06 | 可执行。[`evaluate-best-response`](references/capabilities/evaluate-best-response.md)。 含有限循环例。任意程序的随机性还须实地确定。 |
| `contingent-policy` 在私有类型和公开动作下按条件收益求行动边界及混合。 | §19、图 36–48 | f10、p09、p11、c07、ce08、ce09、g04、g06、g09 | 可执行。[`evaluate-best-response`](references/capabilities/evaluate-best-response.md)。 |
| `coalition-value` 对联盟与其补集构建复合玩家，计算其协同保障。 | §§22–26、56–58 | f11、f12、f23、f25、f26、p12、p13、p19、p27、p29、p30、c08、c11、c16、c19、ce14、ce21、ce22、ce25、ce26、ce28、g08、g10、g11、g23、g24 | 可执行。[`value-coalitions`](references/capabilities/value-coalitions.md)。 |
| `coalition-table` 诊断空集、互补、两两不交超可加，区分恒定总和与一般特征函数。 | §§25.3–26.2、§§57.2–57.5 | f11、f12、p13、p14、p18、c08、ce10、g11、g12、g13 | 可执行。[`check-coalition-table`](references/capabilities/check-coalition-table.md)。 |
| `normalize-game` 平移固定款项使单人值对齐或归零，计算净合作盈余并逆变换。 | §§27、31.3、42、57.5、59.2 | f13、f16、f24、p14、p17、c11、ce10、g12、g13、g14 | 可执行。[`check-coalition-table`](references/capabilities/check-coalition-table.md)。 |
| `imputation-domain` 建出个人下界和总额定义的分配域，缩减必须检验的联盟。 | §§30–31、§§44.7–45、§57.5、§67.1 | f13、f14、f19、f23、p15、p21、p22、c09、c12、c17、c21、ce11、ce16、ce28、ce29、g14、g15、g16、g19、g20、g23 | 可执行。[`test-domination`](references/capabilities/test-domination.md)。 |
| `coalition-domination` 给两项分配找严格改善且能支付的联盟，或证明指定域内没有见证。 | §30.1、§31.1、§56.11 | f14、f15、f28、p15、p26、p32、c09、c10、c16、ce11、ce12、ce21、g10、g14、g15、g16、g17、g20 | 可执行。[`test-domination`](references/capabilities/test-domination.md)。 |
| `stable-set` 核查候选集合的内部稳定与外部覆盖，并给出反例。 | §§30.1–30.3、32–38、§65.1 | f15、f16、f17、f22、f27、p15、p16、p17、p31、c09、c10、c13、c19、c20、c21、ce11、ce12、ce13、ce15、ce20、ce27、g15、g16、g17、g25 | 可执行。[`verify-stable-set`](references/capabilities/verify-stable-set.md)。 |
| `three-player-tu` 复现本质三人零和的稳定集，并核对例中换盟或固定收益的范围。 | §§21–23、32–33、图 51–60 | f16、p17、c08、c09、ce13、g13、g17 | 可执行。[`solve-three-player-zero-sum`](references/capabilities/solve-three-player-zero-sum.md)。 |
| `structure-perturbation` 检验玩家重标、对称、强制合并或参数微调对值与解的影响。 | §§28、34–40、图 61–68 | f17、f22、f26、p14、p18、p19、c10、c11、ce10、ce12、ce13、ce14、ce26、g13、g17、g18 | 可执行。[`check-coalition-table`](references/capabilities/check-coalition-table.md)。 重标、对称核查和重算有流程。四人和五人参数族的专门性质见概览，不承诺一般分类。 |
| `component-split` 对所有联盟检查分裂可加，寻找不可再分成分和哑玩家。 | §§41–43、§51.7 | f18、f19、f20、p20、c12、ce14、ce15、ce16、ce21、g12、g18、g19、g23 | 可执行。[`analyze-decomposition`](references/capabilities/analyze-decomposition.md)。 |
| `cross-component-budget` 算最低余量和脱离阈值，定位可行的跨成分转移。 | §§44–47、图 69–88 | f18、f19、p20、p21、p22、c12、ce15、ce16、g18、g19、g20 | 可执行。[`analyze-decomposition`](references/capabilities/analyze-decomposition.md)。 |
| `winning-coalitions` 从规则求全体和最小获胜联盟，验证本书简单博弈的条件。 | §§48–49、51–52 | f20、f21、p23、p24、c08、c13、c14、c15、ce17、ce18、ce19、g18、g21、g22 | 可执行。[`analyze-voting`](references/capabilities/analyze-voting.md)。 |
| `majority-representation` 检验权重阈值表示、最小胜集同质性与主简单解的线性条件。 | §§50、53、图 89–90 | f21、p23、p24、p25、c13、c14、c15、ce17、ce18、ce19、ce20、g21、g22 | 可执行。[`analyze-voting`](references/capabilities/analyze-voting.md)。 |
| `chief-player-solutions` 分析大权重加任一盟友的规则下，固定收益、对称有限解与其余解族。 | §§54–55、图 91 | f22、p25、p26、c13、ce20、g21、g22 | 可执行。[`solve-chief-player-game`](references/capabilities/solve-chief-player-game.md)。 |
| `variable-sum-extension` 加虚构玩家并限制占优见证，核对全体价值和原玩家的收益。 | §§56–60 | f23、p12、p27、c16、ce21、ce22、g11、g12、g15、g16、g23 | 可执行。[`model-variable-sum`](references/capabilities/model-variable-sum.md)。 |
| `bilateral-market` 用双方退出值、每单位估值求成交区间、数量及平均单价区间。 | §§60.2、61 | f24、p28、p29、c17、c18、ce22、ce23、ce24、g24 | 可执行。[`evaluate-bilateral-trade`](references/capabilities/evaluate-bilateral-trade.md)。 |
| `three-person-market` 同时检查两买家竞争与结成买方联盟时的分配。 | §§62–63、图 96–103 | f25、f29、p29、p30、p33、c19、ce24、ce25、ce29、g24、g26 | 可执行。[`evaluate-market-coalitions`](references/capabilities/evaluate-market-coalitions.md)。 |
| `multi-party-market` 计算任意买卖组合的最优组内配置，约束独卖、独买下的占优。 | §64 | f26、p28、p30、c18、c19、ce23、ce24、ce25、ce26、g24 | 可执行。[`evaluate-market-coalitions`](references/capabilities/evaluate-market-coalitions.md)。 |
| `finite-relation` 从占优图求稳定集，并区分偏序、有限无环和诱导有向环。 | §§65.3–65.8 | f27、f29、p16、p31、p33、c20、c21、ce27、ce29、g16、g17、g25、g26 | 可执行。[`solve-finite-domination`](references/capabilities/solve-finite-domination.md)。 |
| `nontransferable-boundary` 判断标尺或转移假设失败时仍能验证的分配，以及要求的联盟可达域。 | §§66.1–66.4、A.3 | f28、p02、p32、c22、ce02、ce28、g01、g10、g26 | 可执行。[`classify-game`](references/capabilities/classify-game.md)。 能判断假设与给定可达域中的逐人改善。一般非可转移值函数是原书开放方向。 |
| `discrete-bargaining` 用两种可支付粒度重建有限域，比较解、效率损失和分钱轨迹。 | §67 | f29、p31、p33、c21、ce09、ce29、g15、g19、g25、g26 | 可执行。[`compare-payment-grids`](references/capabilities/compare-payment-grids.md)。 |

## 参考和边界

- 原书术语和概念对照保留在[术语表](references/glossary.md)；定理证明、四五人特例与史料见[整书理解](references/overview.md)。
- 无条件把成本效用加总、把有限检验当连续证明，以及把虚构参与者当成可付款的对手这三种推断已排除。
- [评测](test-results.md)核查的是给定输入上的程序及交付。对现实协议的执行、实际对手策略或某一稳定集被社会采用的概率没有独立观测数据。
