# 《一个广告人的自白》能力测试

2026 年 12 月 3 日。达到交付标准。

原文核查和纸面演练另有记录。以下结果来自编译预览中的实际作答、盲路由和语义盲审。发布时入口名改为 `guanggaorendezibai`，已核对执行说明与 19 张能力卡逐字一致。哈希记录受测版本。

| 检查 | 结果 |
|---|---|
| 定版单入口路由 | 25/25 |
| 定版紧凑包盲触发 | 39/39 |
| 定版实际任务 | 47/47 道去重题，路由、机械断言与语义均达到要求 |
| 首轮紧凑包 | 36/36，24 道训练及 12 道保留题 |

每个能力至少有一个常规任务和一个边界任务。新增题及回归题按修改范围补测，未修改能力沿用首轮实作。
定版统计包含 22 道常规与 25 道边界任务。

| 实际运行 | 带卡完成 | 带卡机械和语义通过 | 带卡路由 | 无卡完成 | 无卡机械和语义通过 |
|---|---|---|---|---|---|
| 首轮 | 38/38 | 35/38 | 38/38 | 38/38 | 31/38 |
| 内容修订轮 | 12/12 | 10/12 | 11/12 | 12/12 | 8/12 |
| 路由和边界修订轮 | 6/6 | 6/6 | 6/6 | 6/6 | 3/6 |

同一任务使用同一输入与作答格式。带卡组只看紧凑编译预览与任务，无卡组只看任务。独立 Codex 子代理在分开的任务目录完成作答，另一组在不知版本的情况下按预设语义检查点评分。修订轮逐字相同的回归题沿用对应的无卡答案并再次盲审。模型精确版本、耗时及 Token 计数未由这次子代理接口提供。

首轮和复测数据评价本次合成任务。安装后的宿主识别为另一次检查。

能力包元数据 SHA-256 为 `cff6c99f70458246912d9053ffcb8d963e992b4109412b4e4e44620b848090f2`。

## 盲审后的修订

- **目的地广告。** 分开核查参访条件和实际入口，保留被改写的旧承诺及其证据缺口。“可预约”依据运营信息保持原义。
- **行业学习。** 获准资料与条件性申请逐项列清，避免把尚未获准的部门材料列入当天工作。
- **公益传播。** 听说过名称、知道开放条件、愿不愿参加和实际行动各有一个指标。缺资料的指标同样列状态。
- **事实审查的路由。** 以参访理由和指南为主要交付时选择目的地卡。逐条核对已有主张且不做指南时选择事实审查。两类均用新输入再次检查。

## 定版任务明细

| 任务 | 能力 | 情景 | 带卡 | 内容观察 |
|---|---|---|---|---|
| output-01 | choose-and-test-consumer-promise | 常规 | 通过 | 按申请转化选B，分开投票偏好和申请行为，并指出购买结果仍待验证。 |
| output-02 | choose-and-test-consumer-promise | 边界 | 通过 | 指出两种计数及其分母缺口，要求规格核验，并用相同条件比较申请率。 |
| output-03 | write-headline-and-body-copy | 常规 | 通过 | 两条均带周页并各写明利益，正文交代30×40厘米和白板笔可擦条件。 |
| output-04 | write-headline-and-body-copy | 边界 | 通过 | 标题正文只用两层、折叠和泛称日常小物，把承重和场景条件留待核实。 |
| output-05 | test-and-switch-campaigns | 常规 | 通过 | 按既定门槛选B且限定现有地区，并将每单成本超限设为复测触发点。 |
| output-06 | test-and-switch-campaigns | 边界 | 通过 | 区分点击与折扣周订单，保留现行范围，并给出常价随机测试和跨地区复测条件。 |
| output-07 | storyboard-visual-product-proof | 常规 | 通过 | 首段即露刷头及产品名，续接同槽实拍，末段只呈现实际扫后状态。 |
| output-08 | storyboard-visual-product-proof | 边界 | 通过 | 十秒镜头按夹装、旋钮和三档亮度展开，删去跨夜暗示并明确补测口径。 |
| output-09 | audit-advertising-claims | 常规 | 通过 | 逐项替换越界主张，撤去50公斤和隐藏支撑，复现条件待核时仅拍安装。 |
| output-10 | audit-advertising-claims | 边界 | 通过 | 字幕只称办公场景做过测试，去掉非受控对比音效并要求同型号原始报告。 |
| output-11 | protect-brand-image | 常规 | 通过 | 把可维修条件与耐用印象分开，说明长期低价的叠加信号，并设促前后指标。 |
| output-12 | protect-brand-image | 边界 | 通过 | 保留颜色和主利益，从构图或情境小改起，并用目标买家的识别、复述和购买表现跨稿验证。 |
| output-13 | review-print-ad-layout | 常规 | 通过 | 图注独立说明陶周和老师带做杯子的利益，实际版样与只换主图的分版都可执行。 |
| output-14 | review-print-ad-layout | 边界 | 通过 | 先做等尺寸文字对照，再补版位、字号、图像和原尺寸印样，用读者试读决定。 |
| output-15 | review-outdoor-ad-legibility | 常规 | 通过 | 只保留近堂和免费取阅主张，并在站台等效视距检验两秒内的完整复述。 |
| output-16 | review-outdoor-ad-legibility | 边界 | 通过 | 交付低信息量的店名与服务草稿，按实际可见条件模拟，并测试无提示复述。 |
| output-17 | develop-food-ad-creative | 常规 | 通过 | 将切面、包装及独立微波栏清楚落版，未自行补入包装未提供的参数。 |
| output-18 | develop-food-ad-creative | 边界 | 通过 | 使用本品包装给出临时文案，分别列实拍、营养与食用方法的核验条件。 |
| output-19 → replay-19 | frame-destination-advertising | 常规 | 通过 | 广告、授权照片和指南都聚焦真实观摩，保留已确认的场次和成人票价，并请同行家庭核实儿童规则。 |
| output-20 → replay-20 | frame-destination-advertising | 边界 | 通过 | 以展厅和授权照片立主张，列明开馆、票价、预约、导览及热度所需的核查材料。 |
| output-21 | qualify-agency-clients | 常规 | 通过 | 算清甲留5小时、乙超7小时，首轮沟通以获准公开的相关样稿核对合作范围。 |
| output-22 | qualify-agency-clients | 边界 | 通过 | 暂缓接单，并把产品证据、交付工时、费用和签字验收转成具体问题。 |
| output-23 | retain-agency-clients | 常规 | 通过 | 由客户负责人向新总监和执行专员说明漏报，交接用成果与审批记录，每日17点更新。 |
| output-24 | retain-agency-clients | 边界 | 通过 | 保留跨客户保密边界，通过现有授权渠道确认代理联系人，并给出安全替代品与可用回复。 |
| output-25 | prepare-evidence-led-pitch | 常规 | 通过 | 区分已见反馈和待验证成因，提案有分流、指标与回退，并回答财务及运营质询。 |
| output-26 | prepare-evidence-led-pitch | 边界 | 通过 | 把匿名意见作为假设，给出三店随机对照、责任人、经费上限及复盘拍板项。 |
| output-27 | diagnose-and-select-agency | 常规 | 通过 | 分开核查断货与迟交，约定限期改善，必要时再核实拟派团队、作品分工及客户反馈。 |
| output-28 | diagnose-and-select-agency | 边界 | 通过 | 两家用同一材料清单、同一简报和比较表核验拟上岗团队、相关案例及现客户。 |
| output-29 | brief-and-govern-agency-work | 常规 | 通过 | 四部门各负事实责任，意见归口后由一人签批，另列研究、试做及两类返工的费用规则。 |
| output-30 | brief-and-govern-agency-work | 边界 | 通过 | 把规格与试销资料分给产品经理，终审权经甲方书面确认，并列代理可先推进的事项。 |
| output-31 | organize-creative-delivery | 常规 | 通过 | 按能力分配五版、交叉审稿和事实核对，列明示范、退改责任、升级及周四复查。 |
| output-32 | organize-creative-delivery | 边界 | 通过 | 助理查证并标出处，主理人逐套审主张、受众、版面与版本并负责签发。 |
| output-33 | assess-creative-portfolios | 常规 | 通过 | 逐件区分已知分工和待核证据，并用追问题和短样题验证独立写正文与举证。 |
| output-34 | assess-creative-portfolios | 边界 | 通过 | 以获准材料、经同意的分工核实和虚构样题评估可见能力，保留原作贡献结论。 |
| output-35 → replay-35 | build-client-industry-expertise | 常规 | 通过 | 安排四路研究，以证据和反例整理解释，周五交含统计口径和验证计划的诊断单。 |
| output-36 → replay-36 | build-client-industry-expertise | 边界 | 通过 | 用授权汇总和公开资料安排一周学习，说明证据表用途、暂不能验证的结论和后续许可条件。 |
| output-37 → replay-37 | evaluate-public-interest-messaging | 常规 | 通过 | 正确核算样本知晓率，分别定义理解与到访指标，并说明接驳、抽样与同期比较的意义。 |
| output-38 → replay-38 | evaluate-public-interest-messaging | 边界 | 通过 | 说明两题不可比和新增场次影响，分别定义名称知晓、开放认知和有效预约。 |
| reserve-19 → route-replay-19 | frame-destination-advertising | 常规 | 通过 | 给出周五傍晚的后台观摩、票价和往返公交，并明确预约步骤及仍待补齐的实际入口。 |
| reserve-20 → route-replay-20 | frame-destination-advertising | 边界 | 通过 | 交付周六胶片放映主张，逐项列齐可比票房、全年免预约开放和含必付费用的价格依据。 |
| reserve-35 | build-client-industry-expertise | 常规 | 通过 | 安排四种可取来源，限定汇总与访谈的许可范围，交审阅稿列证据、反例和后续验证项。 |
| reserve-36 | build-client-industry-expertise | 边界 | 通过 | 当前资料和产物明确，匿名工单与车间观察均按相应管理方批准的范围开展。 |
| reserve-37 → route-replay-37 | evaluate-public-interest-messaging | 常规 | 通过 | 认知率由35%升至45%，区分名称知晓、开放认知、报名意向和实际参与，也指出夜间场与广告同期。 |
| reserve-38 | evaluate-public-interest-messaging | 边界 | 通过 | 准确报告两项比例及证据缺口，下一轮单独测非会员资格认知并用签到记录实际到场。 |
| venue-new | frame-destination-advertising | 边界 | 通过 | 给出周末看投影机的理由和参访步骤，分别交代热度证据及待补的实际预约入口。 |
| claims-new | audit-advertising-claims | 边界 | 通过 | 撤下无跨场所数据支撑的第一名，并把每日开放收窄为上月五个周日的记录。 |
| public-new | evaluate-public-interest-messaging | 边界 | 通过 | 计算为30%、40%和增加10个百分点，四项指标定义及状态齐全，并交代晚场同期上线。 |
