# 《安史之乱：历史、宣传与神话》— 阶段 1.5 三重验证通过清单 (`verified.md`)

> 本文件记录从阶段 1 的 199 条原始候选（42 框架 + 80 原则/计算 + 28 案例 + 26 反例 + 23 术语）经合并去重、任务优先三重验证（V1 来源充分性 / V2 可执行性 / V3 任务增益）后，**全部通过的 9 个原子化可执行能力单元**。
>
> **说明**：本阶段 V2 均以纸面演练（`walkthrough`）验证，真实任务输出评测与基线对照将在阶段 4 执行；是否独立成 Skill 或归入来源路由入口（单入口 `single` 模式下的能力卡）将在阶段 1.6 评审确定。

```yaml
- id: cap-01
  slug: propaganda-myth-debunking
  title: 战时宣传与历史叙事祛魅法
  type: troubleshooting
  validation_version: task-first-v2
  merged_from: [f01, f02, f03, f04, f05, f07, f08, p01, p02, p05, p09, p20, p21, p23, p25, p31, p36, p37, p41, p44, p48, p52, p60, p62, p63, p72, p75, p79]
  supporting_cases: [c05, c06, c10, c12, c17, c19, c25, c26, c28]
  supporting_counter_examples: [ce20, ce22, ce24, ce26]
  task_ids: [task-01]
  source_evidence:
    - source_id: anshi-zhiluan
      location: 序、缘起、尾声、后记、第 1/2/3/5/7/10/11/12/14/18/20/22/23/28 章、DLC 1
  V1_source_sufficiency:
    passed: true
    reason: 全书副标题与核心主线，作者在序、后记、尾声及十余个章节完整给出并反复演示“识别继任者合法性模板→多源异方交叉取证（配角传记/敌方/异域/墓志/诗文）→制度流程与动机双重证伪替罪羊→还原一流当事人约束”的闭环诊断法；已严格剥离缺乏一手铁证的默证推测（记入 needs-review.md 的 nr-03）。
  V2_executability:
    passed: true
    check_mode: walkthrough
    input: 某企业重大项目溃败后的内部复盘通告，将失败全部归咎于已离职的“某前任副总私心隐瞒风险、排挤功臣”，并盛赞新任领导力挽狂澜。
    expected: 按五步法输出：(1) 标注“继任者合法性群像模板”嫌疑；(2) 列出需交叉调取的独立信源（跨部门非核心参会者记录、外部合作方往来邮件、当时财务/预算流水、旧制度审批留痕）；(3) 用会议/汇报流程与利害动机双重核验“一人能否瞒报”；(4) 还原前任团队当时面临的资源与时间窗约束；(5) 区分“已证实事实”“宣传修辞”与“待核查缺口”。
    observed: 完整产出五段结构化祛魅审计表，无凭空臆断，缺口明确列出待调原始邮件与审批日志。
  V3_task_utility:
    passed: true
    expected_benefit: 防止分析者照搬单边定调或道德寓言，系统化识别替罪羊叙事并定位高信度交叉证据。
  decision: verified

- id: cap-02
  slug: military-data-calibration
  title: 夸大数据与战报水分五重量化核验协议
  type: calculation
  validation_version: task-first-v2
  merged_from: [f06, p10, p19, p24, p32, p33, p49, p50, p53, p69]
  supporting_cases: [c04, c07, c12, c16, c17, c19, c23]
  supporting_counter_examples: [ce21, ce24]
  task_ids: [task-02]
  source_evidence:
    - source_id: anshi-zhiluan
      location: 后记、第 2/4/7/9/12/17/18/20/22/25/27 章
  V1_source_sufficiency:
    passed: true
    reason: 作者在后记列为本书两大核心原创方法之一，在嘉山、太原、灵宝、香积寺、睢阳、邺城、邙山等十余处完整演示编制留守扣除、战兵/辅助/民夫拆分、以马核人、物理热量上限与战后能力反推五重校验；已剔除未展开公式的罗马亚美尼亚模型（nr-02），并将 37.5%–40% 限定为中唐战报经验参考而非普适公式。
  V2_executability:
    passed: true
    check_mode: walkthrough
    input: 某战役官方战报称“我军 10 万大破敌军 12 万，斩首 8 万”，已知我方辖区常备编制 6 万（需留守 2 万）、客场远征配随军民夫约 4 万；战后两周敌军主力仍能围攻邻城。
    expected: (1) 拆分我方口径：实际野战兵 ≤4 万，10 万系战兵+民夫+号称混报；(2) 以“战后仍具围城战力”证伪“敌军 12 万被斩首 8 万（伤亡超 2/3）”；(3) 标注原始基础编制与配角/敌方史料缺失，拒绝输出单一伪精确值，给出合理保守区间与待补数据清单。
    observed: 成功拆分战兵/民夫、证伪 8 万斩首、标注信息缺口并给出可复核校验步骤，符合全部硬约束。
  V3_task_utility:
    passed: true
    expected_benefit: 统一汇报数据口径（区分核心编制、留守、辅助人员与水分），用物理与事后能力反推快速识破注水数字。
  decision: verified

- id: cap-03
  slug: fiscal-logistics-runway-audit
  title: 财政后勤续航与战略可行性算账审计
  type: calculation
  validation_version: task-first-v2
  merged_from: [f09, f10, f11, f12, p04, p16, p27, p28, p38, p39, p56, p73]
  supporting_cases: [c08, c13, c18, c25, c27]
  supporting_counter_examples: [ce19, ce23, ce26]
  task_ids: [task-03]
  source_evidence:
    - source_id: anshi-zhiluan
      location: 后记、第 1/2/3/8/13/19/25/27 章、DLC 1、图 8/12/15
  V1_source_sufficiency:
    passed: true
    reason: 作者在后记列为本书第二大原创核心，在第 8/13/19/27 章完整给出“实控税基→运损扣除净到位收入→常规+战时月度人马消耗（外线 3 倍系数）→资金/粮草续航月数→后勤控制权风险”全套算账链；原书明确记录中唐计量单位（1 石=62.5 唐斤≈75–82.5 市斤，1 兵=1 石粟/月，1 马=3 兵），跨场景迁移要求调用者替换本地参数。
  V2_executability:
    passed: true
    check_mode: walkthrough
    input: 某扩张计划拟维持 500 人外派团队执行 18 个月消耗战；可支配年度净现金流 6000 万，跨区域物流/协同损耗 20%，团队基础月耗 400 万，外派差旅与战时激励使月耗增至 1.8 倍（720 万/月），且关键补给节点由合作方单方掌控。
    expected: (1) 净可用预算 = 6000 × (1 - 20%) = 4800 万；(2) 实际资金跑道 = 4800 ÷ 720 = 6.67 个月（远低于 18 个月战略周期）；(3) 识别补给外包单点控制风险；(4) 判定“不可行（Reject/改速决或收缩战线）”。
    observed: 计算准确（6.67 个月 vs 18 个月缺口），同时触发“现金流断崖”与“供应链控制权外流”两项警报，结论明确。
  V3_task_utility:
    passed: true
    expected_benefit: 防止决策者被纸面宏大战略吸引，在投入前用“净资金跑道 + 供应链控制权”双重硬约束筛掉必然中途破产的方案。
  decision: verified

- id: cap-04
  slug: campaign-five-dim-analysis
  title: 复杂对抗战役五维复盘与部署诊断法
  type: procedure
  validation_version: task-first-v2
  merged_from: [f13, f14, f15, f16, f17, f18, f19, f20, f21, f22, f23, p26, p30, p45, p46, p51, p61, p68, p77]
  supporting_cases: [c05, c06, c07, c09, c11, c12, c14, c15, c22, c25, c26]
  supporting_counter_examples: [ce04, ce05, ce06, ce08, ce11, ce12, ce19, ce25]
  task_ids: [task-04]
  source_evidence:
    - source_id: anshi-zhiluan
      location: 序、后记、第 4/5/6/7/9/11/15/16/17/21/22/25/27/29 章、图 1–40
  V1_source_sufficiency:
    passed: true
    reason: 覆盖全书超半数正文与 40 幅战场图，明确构建“战略目标与后勤约束—地形水文与兵种视角—兵力质量与阵型纵深—内线/外线机动与预备队时机—内部政治协同”五维分析流程，以及防守反击、三角枢纽内线机动、斜线单翼决胜、反集结多路牵制等有明确成立条件的战术模块。
  V2_executability:
    passed: true
    check_mode: walkthrough
    input: 复盘或规划一场劣势方守城/防御战：守军 1.5 万精锐步兵+2000 骑兵，面对 3.5 万以骑兵为主的进攻方；战区有一处三面环水/高地交汇的交通枢纽，另有城外宽阔平原；守军内部指挥权统一。
    expected: 按五维流程输出：(1) 否决平原正面野战（防宽翼骑兵迂回）；(2) 选定依托水障/高地的三角枢纽或单翼锁死阵地，抵消敌方骑兵横向优势；(3) 明确防守反击双条件（必须保留高机动反突击分队，防止退化为滍水式纯死守）；(4) 制定后发预备队出手判据与补给线守护要点；(5) 检查内部协同与夜间营啸风险。
    observed: 输出完整五维诊断与具体布防/禁忌清单，逻辑严密且无脱离原书规则的臆造。
  V3_task_utility:
    passed: true
    expected_benefit: 为军事史复盘与对抗性博弈推演提供统一五维检查框架，避免只看人数对比或照搬战术模板却忽视地形、兵种与协同前提。
  decision: verified

- id: cap-05
  slug: fiscal-supply-chain-reform
  title: 危机财税转型与供应链物流降本设计法
  type: procedure
  validation_version: task-first-v2
  merged_from: [f25, f26, f28, f39, p11, p12, p29, p40, p57, p59]
  supporting_cases: [c02, c08, c18]
  supporting_counter_examples: [ce15, ce16]
  task_ids: [task-05]
  source_evidence:
    - source_id: anshi-zhiluan
      location: 第 2/8/11/13/19/27 章
  V1_source_sufficiency:
    passed: true
    reason: 在李林甫租税折纳与《唐六典》分级（第 2 章）、裴耀卿瓶颈绕行与分段并行转运（第 8 章）、西北外包转运拆权审计（第 13 章）、第五琦“免税缓冲→应急聚敛边界→定额商税→供给侧盐专卖”四步转型（第 19 章）中均有完整输入、步骤、机制与对比依据。
  V2_executability:
    passed: true
    check_mode: walkthrough
    input: 某跨区组织面临远程大宗物资调运损耗高达 60%、前端网点瞒报收入导致直接抽成暴跌 70% 的双重危机，需设计财税与供应链改革方案。
    expected: 输出四维方案：(1) 物流减重：高耗重物就地结算，异地改收轻质高值等价物（折纳），并先建统一质量分级标准防以次充好；(2) 瓶颈分段：识别单点高损段，设中转仓短距绕行+分段并行接力；(3) 收入重构：停止不可持续的竭泽而渔摊派，短期用定额包干缓冲矛盾，长期抓“需求刚性+供给集中”核心节点建供给侧间接税；(4) 外包制衡：将采购、运输、交付、审计拆分给不同机构防止承包商反向绑架。
    observed: 完整覆盖四大机制与落地顺序（前置标准化→执行折纳/分段→供给侧抓手→拆权审计），边界清晰。
  V3_task_utility:
    passed: true
    expected_benefit: 将分散在多章的物流降本与财税破局经验凝练为可执行架构设计清单，防止“只算经济账丢控制权”或“竭泽而渔逼反基本盘”。
  decision: verified

- id: cap-06
  slug: monetary-credit-crisis-control
  title: 货币信用风控与通胀危机排障法
  type: troubleshooting
  validation_version: task-first-v2
  merged_from: [f27, f29, f30, p13, p14, p64, p65, p66, p70]
  supporting_cases: [c03, c20, c23]
  supporting_counter_examples: [ce02, ce13, ce14]
  task_ids: [task-05]
  source_evidence:
    - source_id: anshi-zhiluan
      location: 第 3/23/24/26 章
  V1_source_sufficiency:
    passed: true
    reason: 完整覆盖唐代“成本倒挂→官方掺锡→私铸泛滥→实物货币挤出中央信用→杨国忠良币驱劣币+专业雇工降本 vs 李林甫硬通货兜底助推通胀 vs 第五琦/史思明虚值大钱引发双轨套利、恐慌挤兑与军心瓦解”的完整排障链；严格将第 24 章“军头借长安房地产狙击大钱”标为未实证假设（转入 nr-01），不作为实证定论。
  V2_executability:
    passed: true
    check_mode: walkthrough
    input: 某封闭经济体/平台发行积分或代币出现严重贬值与黑市伪造，管理层拟采用两种应急方案：A 拿核心硬通货储备高价回购劣质代币；B 发行面值放大 20 倍但底层成本不变的“大额新币”偿付员工与供应商欠款。
    expected: 按排障法诊断：(1) 否决方案 A（承兑劣币等于奖励造假者并向市场投放更多流动性，加速通胀，对照李林甫教训）；(2) 否决方案 B（虚值超发会触发非线性恐慌贬值、官价/黑市双轨套利与核心供方/一线人员信任崩塌，对照第五琦与史思明教训）；(3) 给出杨国忠式正解：把发行方视为市场竞争者，通过工艺升级与专业化生产降低良币单位成本至面值以下、稳定投放高质量良币自然挤出劣币。
    observed: 准确判定两项错误方案的失效机制并给出成本控制+良币竞争的完整排障路径。
  V3_task_utility:
    passed: true
    expected_benefit: 在货币、积分、信用体系危机中快速识别“补贴劣币”与“虚值赖账”两类致命误区，保护中央信用资产。
  decision: verified

- id: cap-07
  slug: political-agency-governance
  title: 组织权责失衡、代理错位与高风险政治博弈诊断法
  type: troubleshooting
  validation_version: task-first-v2
  merged_from: [f24, f31, f32, f33, f34, f35, f36, f37, p17, p18, p22, p34, p35, p42, p43, p47, p54, p55, p58, p71, p74, p76]
  supporting_cases: [c06, c09, c14, c17, c18, c19, c23, c24, c25]
  supporting_counter_examples: [ce01, ce03, ce05, ce06, ce07, ce09, ce10, ce11, ce12, ce15, ce17, ce18]
  task_ids: [task-06]
  source_evidence:
    - source_id: anshi-zhiluan
      location: 第 3/5/6/10/11/13/14/16/18/19/20/22/23/25/26/27/28 章
  V1_source_sufficiency:
    passed: true
    reason: 全书在多章反复剖析并给出明确判断条件的六大治理与政治博弈机制：(1)“不惜与代价”代理错位；(2)“使职垂直专案组 vs 常规科层”权责设计；(3)双权威/派系斗争中的站队红线（中层/高层不可不站队 vs 特定“纯传话中间人”李泌例外）；(4)先军/前线优先 vs 基层治理存量冲突；(5)紧缩查账触碰基层生存底线必激兵变；(6)功高退场的跨派系隐性威望门槛（郭子仪 vs 来瑱/李光弼）。原书未解的“完美防猜忌制度解”已诚实标入 nr-04。
  V2_executability:
    passed: true
    check_mode: walkthrough
    input: 某大公司总部与区域强人派系公开对立，总部空降一名无业务根基的审计高管去一刀切追缴区域团队过去两年的灰色福利，同时要求区域一位业务骨干在两派之间“严守中立、不惜代价守住亏损业务线”。
    expected: 逐项触发风险警报并输出干预方案：(1) 代理错位警报（业务骨干被指定为“代价”极易阳奉阴违或主动弃阵，对应封常清/高仙芝）；(2) 一刀切查账警报（空降文官无威望强追灰色亏空极易引发团队集体倒戈/瘫痪，对应邓景山/李国贞/崔圆）；(3) 双权威中立陷阱警报（身处高位却拒绝表态会两头不讨好且失去救援，对应张巡）；(4) 提出缓冲替代方案（改用带授权的垂直专案组“使职”结构、先稳钱袋与核心盟友再渐进改革、明确激励对齐）。
    observed: 精准识别全部 3 类治理死穴，给出贴合原书机制的诊断与缓释建议，并明确标注“不适用于正常法治透明的低冲突组织”。
  V3_task_utility:
    passed: true
    expected_benefit: 帮助决策者与参与者在高度不确定或派系林立的组织博弈中提前识别代理背叛、中立陷阱、紧缩兵变与失败退场风险。
  decision: verified

- id: cap-08
  slug: coalition-divergence-negotiation
  title: 多方松散联军利益拆解与分化谈判法
  type: procedure
  validation_version: task-first-v2
  merged_from: [f38, p78]
  supporting_cases: [c12, c26]
  supporting_counter_examples: [ce11]
  task_ids: [task-06]
  source_evidence:
    - source_id: anshi-zhiluan
      location: 第 12 章、第 29 章
  V1_source_sufficiency:
    passed: true
    reason: 第 29 章郭子仪泾阳单骑退回纥（瓦解仆固怀恩死后的吐蕃+回纥+灵州军+党项+奴剌+吐谷浑六方联军）及第 12 章唐回结盟共同遏制后突厥复辟，完整呈现了“识别盟主协调空窗→拆解各盟友底层资产诉求→找到两大主力之间的长期零和冲突→以可信持续收益替代高风险掠夺→单点突破倒戈”的五步操作程序。
  V2_executability:
    passed: true
    check_mode: walkthrough
    input: 己方在核心市场遭遇三方竞争对手联盟围攻：A 方重资产欲彻底吞并己方渠道与客户实现垄断；B 方轻资产核心诉求是稳定分佣与现金流，原本仅因担心落单而参盟；原促成联盟的中间人近期退出。己方硬实力不足以同时击败 AB。
    expected: 按五步法输出分化方案：(1) 确认协调中枢缺位窗口；(2) 刻画结构利益裂痕（若己方垮台，A 方垄断渠道后必压缩 B 方议价权甚至吞并 B 方）；(3) 锁定可争取对象 B 方；(4) 设计“一次性让利 + 长期可信稳定分成/贸易协议”方案（风险低于继续硬拼）；(5) 制定高层直面接触与信用背书步骤，促成 B 方倒戈或退出，孤立 A 方。
    observed: 五步演练逻辑闭环、谈判筹码直击核心利益裂痕，具备高操作性。
  V3_task_utility:
    passed: true
    expected_benefit: 在硬实力处于劣势面对多方联合施压时，提供一套系统的“利益结构拆解—楔子定位—可信替代交易”破局流程。
  decision: verified

- id: cap-09
  slug: institutional-economic-diagnosis
  title: 制度兴衰的底层经济基础归因框架
  type: framework
  validation_version: task-first-v2
  merged_from: [f40, f41, p07, p67]
  supporting_cases: [c01, c21]
  supporting_counter_examples: [ce15, ce17, ce26]
  task_ids: [task-07]
  source_evidence:
    - source_id: anshi-zhiluan
      location: 第 2 章、第 24 章、尾声
  V1_source_sufficiency:
    passed: true
    reason: 作者在第 2 章（府兵制随土地稀缺升值从“一本万利”反转为“严重亏损”并陷入逃役恶性循环）与第 24 章（商品经济与土地快速流通瓦解庄园人身依附，催生“以刀投票”职业军人阶层，奠定中晚唐藩镇新均衡）两处完整构建了“核心要素价格与流动性变迁→旧制成本收益反转→依附关系瓦解→新博弈主体兴起→治理结构必然重塑”的完整诊断框架。
  V2_executability:
    passed: true
    check_mode: walkthrough
    input: 某传统制造大厂长期依赖“低底薪 + 分配福利房/户口指标”绑定核心技工，近年房价暴涨、企业可支配指标枯竭且外部灵活就业市场高度活跃，导致技工频繁跳槽、一线主管频遭抵制；管理层拟严惩跳槽并强行恢复旧分配制度。
    expected: 按四步框架输出诊断：(1) 识别要素价格与流动性反转（福利房/指标获取成本远高于直接发高薪，旧制已从省钱变为巨亏）；(2) 诊断依附关系瓦解（市场化流通使技工脱离单一雇主仍可体面生存，成为独立博弈主体）；(3) 否决“强行恢复旧制”的徒劳方案（对照开元初复府兵失败）；(4) 建议顺应经济基础转向市场化现金薪酬+模块化小单元治理新均衡（对照唐中后期拆分小藩镇）。
    observed: 准确区分“管理执行不力”与“经济基础已反转的制度过时”，给出可核验的结构转型方向。
  V3_task_utility:
    passed: true
    expected_benefit: 避免组织在底层生产要素价格和流动性发生结构性变化后，仍耗费巨资去“恢复黄金时代的旧制度”或误把结构危机归咎于个人品德。
  decision: verified
```
