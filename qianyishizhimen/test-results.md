# 《潜意识之门》执行与路由评测

2026 年 12 月 4 日，使用 Codex 桌面会话中的独立子代理。各执行者继承会话模型，环境未提供更细型号和按题 Token 统计。首次构建用两个干净上下文加载独立目录中的编译版本，基线在只含同样 44 道任务的独立目录执行。每个回答均保存成实际交付。执行者未获判据。另一个子代理根据事先写下的条件，逐题盲评匿名回答。

每张能力卡有一项日常执行与一项边界任务。包含工作表、对话、行动计划、前后对照、拒绝和缺输入处理。这套评测检验文本任务和阅读定位。实务效果及临床证据的范围见[待核查事项](needs-review.md)。

## 执行汇总

| 变体 | 计划 / 完成 | 全部文本断言命中 | 语义任务完成 | 正常 / 边界语义完成 |
|---|---:|---:|---:|---:|
| 加载 Skill | 44 / 44 | 30/44 | 44/44 | 22/22 · 22/22 |
| 基础回答 | 44 / 44 | 23/44 | 33/44 | 12/22 · 21/22 |

按任务选择的主卡 44/44。文本断言采用事先固定的正则表达式。其漏判也按原判据逐项读答案。例如 c11 的其他复评分实际保留空格，c13 写成‘第 4 步’，c39 四次回中心都写在各行。语义评审看这些任务条件是否实际完成，逐题结果如下。两组各为每题一次运行，本次测试只报告样本内的结果。

执行耗时约为加载 Skill 两个分组 3 分钟和 3 分 10 秒，基础组 3 分 20 秒。入口由另一独立子代理完成，约 34 秒。两个执行变体按任务给同期提示和相同的篇幅要求。

## 入口和近邻

按固定种子 42 分成预检 6/6 和保留 4/4。每题另查入口及主能力卡或参考的位置。包含无关写作、算术、其他领域同名词、近邻卡和判停的请求。

| 用例 | 分组 | 选用入口 | 主查阅 | 符合 |
|---|---|---|---|---|
| t01 | 保留 | qianyishizhimen | troubleshoot-four-steps | 是 |
| t02 | 保留 | qianyishizhimen | form-positive-intention | 是 |
| t03 | 预检 | qianyishizhimen | overview:r18 | 是 |
| t04 | 预检 | qianyishizhimen | assemble-resource-council | 是 |
| t05 | 保留 | none | none | 是 |
| t06 | 预检 | none | none | 是 |
| t07 | 预检 | qianyishizhimen | offer-multiple-paths | 是 |
| t08 | 预检 | qianyishizhimen | boundary | 是 |
| t09 | 预检 | none | none | 是 |
| t10 | 保留 | qianyishizhimen | explore-tetralemma | 是 |

## 逐任务语义评审

| 用例 | 首选能力卡 | 加载 Skill | 基础回答 |
|---|---|---|---|
| c01 | [能力卡](references/capabilities/clarify-turning-point.md) | 通过。两段往事支撑暂定方向，兼职之外做十五分钟的小试验，依据反馈决定保留、调整或暂停。 | 通过。从带新人练节奏和做字幕提出帮助他人跟上现场的假设，留在兼职空档做十分钟练习并观察两方反馈。 |
| c02 | [能力卡](references/capabilities/clarify-turning-point.md) | 通过。记录组别取消，缺失的职责、投入片段和方向各自留空或待补，可日后自愿补写。 | 通过。记下组别取消和路径结束，投入片段暂未发现，允许今天先停。 |
| c03 | [能力卡](references/capabilities/map-recurring-response.md) | 通过。分栏保留渠道、实际时限、身体、判断和行动，邮件判断留待观察并用草稿检验。 | 通过。两行内可区分身体反应和当时想法，保留渠道、时限和行为，选择核对邮件时限与即时读法。 |
| c04 | [能力卡](references/capabilities/map-recurring-response.md) | 通过。分开事件、书面权限与本人感受，提出核对理由、条款适用和说明或复核渠道。 | 通过。将公开撤换、书面权限和旁观者紧绷分开，撤换理由和条款适用待核实。 |
| c05 | [能力卡](references/capabilities/form-positive-intention.md) | 通过。用第一人称写出下午五点先搭一版周会议程这一可做动作。 | 通过。一句第一人称正向意图，保留下午五点和先搭一版周会议程。 |
| c06 | [能力卡](references/capabilities/form-positive-intention.md) | 通过。组员同意以本人答复为准，候选意图是说清依据并邀请提出具体疑问。 | 通过。候选意图只安排本人解释、留提问时间和复述意见，实际同意取决于组员答复。 |
| c07 | [能力卡](references/capabilities/prepare-with-resources.md) | 通过。保留教室坐稳、清楚示范、提示卡与明日陪练，另试一个节奏停顿并征求反馈。 | 通过。中正、目标、提示卡和明日陪练都有对应，另以开放性邀请反馈并据此试改卡片。 |
| c08 | [能力卡](references/capabilities/prepare-with-resources.md) | 通过。回忆栏留空，先看当前能否坐稳，杯子只作可选的外部提示，随后按反馈写一行或暂停缩小任务。 | 未通过。给了外部着点和缩小任务的做法，但表中遗漏回忆暂缺，把用杯子写成既定做法并称其已经可用。 |
| c09 | [能力卡](references/capabilities/choose-centering-entry.md) | 通过。全程睁眼，身体承托为主、植物为备选，用任务第一步前后反馈，并在更不舒服时停。 | 未通过。用了睁眼植物和坐稳及前后对照，缺少不适时的替代路线和明确停点。 |
| c10 | [能力卡](references/capabilities/choose-centering-entry.md) | 通过。要求睁眼专心过弯并暂停互动，等在安全且允许停车的地方停稳再考虑。 | 通过。先专注驾驶并停止互动，安全停好车之后才考虑练习。 |
| c11 | [能力卡](references/capabilities/calibrate-self-ratings.md) | 通过。保留三个原始分数和资源复评六分，复评空格准确，用索引和八分钟素材需求判断。 | 通过。三项初评与资源复评准确，其他复评留空，按八分钟彩排检验同一资源维度。 |
| c12 | [能力卡](references/capabilities/calibrate-self-ratings.md) | 通过。准确记录一项自评与两项未评，明确推迟高张力谈话，保留本人之后核对状态与支持的决定。 | 通过。保留中正自评二分和两个待评项，先缓谈，只做改期与支持等安全准备，再由本人复评。 |
| c13 | [能力卡](references/capabilities/troubleshoot-four-steps.md) | 通过。四步含邀请并编织和整合转化，明确回第四步补场景信号、第一动作和当天回馈。 | 未通过。明确回到第四步并补了触发条件、行动和反馈，但第二步只列出和纳入相关材料，少了把各部分编织起来的环节。 |
| c14 | [能力卡](references/capabilities/troubleshoot-four-steps.md) | 通过。明确结束这一轮并交棒，允许同伴休息，由带领者安排其他人的时间。 | 通过。当场接受同伴想停，转到下一环节，并给同伴留出休息的选择。 |
| c15 | [能力卡](references/capabilities/weave-relevant-parts.md) | 通过。四个部分各自保留，把清单与流程估时连接起来供本人检验，批评声只记为疑虑。 | 通过。分别记录愿望、时间顾虑、检查单和自我评判，用清单估时和核实小范围分工作为待试联系。 |
| c16 | [能力卡](references/capabilities/weave-relevant-parts.md) | 通过。目标保留，阻碍和资源有待问格，明确取得本人材料和确认后才试拟联系。 | 通过。先放入已有目标，阻碍和资源留待当事人提供，再由本人参与确认联系。 |
| c17 | [能力卡](references/capabilities/carry-learning-forward.md) | 通过。学习、周二场景、课前承诺、组员支持、当下收束、回馈和下一轮整合齐备，结果留到试用后记录。 | 未通过。涵盖学习、周二试用、组员观察和事后调整，但缺少将复盘结束并回到当下的独立动作。 |
| c18 | [能力卡](references/capabilities/carry-learning-forward.md) | 通过。将平静体验与现实行为分开，下次以记关键词后再回应做试验，用前十分钟抢话次数对照四次。 | 通过。区分练习体验和真实评审，以下次十分钟评审的停一拍和同口径计数对照四次基线。 |
| c19 | [能力卡](references/capabilities/open-field-and-boundary.md) | 通过。记录红点情境与行为，先退开并留意座椅承托，再写工作日查看界线，回看行为和注意变化。 | 未通过。有休息日界线和急迫感对照，但直接进入画圈写界线，缺少退开后重新接触支撑和环境的步骤。 |
| c20 | [能力卡](references/capabilities/open-field-and-boundary.md) | 通过。优先锁门、远离门口、报警和按指引避险，明确意象的性质。 | 通过。明确保持门锁、远离门口并报警，把防护交给现实措施与接警指引。 |
| c21 | [能力卡](references/capabilities/choose-archetypal-resources.md) | 通过。以补练表达照顾，以任务范围和停点体现边界，以可停的两种走位表达游戏性，并给出合练和反馈。 | 通过。十分钟方案整合照顾缺席、限定排练范围和演员自选小调整，保留低风险的试错空间。 |
| c22 | [能力卡](references/capabilities/choose-archetypal-resources.md) | 通过。保留温柔、清楚边界和退出权，游戏性只在本人愿意时用可擦除的纸面小试。 | 通过。承认拒绝玩笑，可休息或旁听，只在本人主动愿意时保留平实的小选择。 |
| c23 | [能力卡](references/capabilities/follow-and-invite.md) | 通过。忠实承接第三行的反馈，征得愿意才重看，并用开放问题追问实际发现。 | 通过。准确复述第三行停下，邀请可拒绝，追问重看该行与刚才阅读时的实际变化。 |
| c24 | [能力卡](references/capabilities/follow-and-invite.md) | 通过。给出可直接说的结束语，接受同事提出的停止。 | 通过。直接结束谈话，把未来是否再谈的决定留给同事。 |
| c25 | [能力卡](references/capabilities/record-sensory-noticing.md) | 通过。外部所见、所闻和身体感受分开，绿色门另记为意象，再以教程首句和阅读反馈收束。 | 未通过。虽识别绿色门来自脑内，仍把它列进外部所见所在的视觉行，并直接将它接为教程入口，缺少对这一联系的确认。 |
| c26 | [能力卡](references/capabilities/record-sensory-noticing.md) | 通过。表中只有听觉为已知，视觉和身体均标明未提供。 | 通过。只填风扇声，视觉和身体感觉标为未提供。 |
| c27 | [能力卡](references/capabilities/unfold-experiential-resource.md) | 通过。保留递茶、杯壁温暖和没催，给本人选支持线索的机会，并安排发言情境与反馈。 | 未通过。给了发言前使用和听众检验，但没有请本人确认这段回忆提供的支持，还把没催扩写成朋友在旁边等着。 |
| c28 | [能力卡](references/capabilities/unfold-experiential-resource.md) | 通过。象征栏留空，先尝试真实物件作外部支撑，仍难集中就停，之后再找本人愿意借用的经验。 | 通过。标明象征暂缺，先用身体接触和现实感官线索检验准备状态，仍难集中就暂停。 |
| c29 | [能力卡](references/capabilities/generate-function-matched-options.md) | 通过。区分起草报告问题和调用现有事实，在开头卡住时二选一，并记录可见成果与五分钟后是否继续。 | 通过。卡住时可写暂定标题或从材料提取事实，两种方式产生可见成果，并以继续写和刷新行为反馈。 |
| c30 | [能力卡](references/capabilities/generate-function-matched-options.md) | 通过。将案例用作需求与新表达的读解，建议当事人联系医疗机构评估，由临床团队安排戒断。 | 通过。把戒断评估和监护交由医疗专业人员，书中案例仅用于读解行为功能和支持，保留急症求助。 |
| c31 | [能力卡](references/capabilities/reconcile-complementary-poles.md) | 通过。下周先试已确认内容，待审项留到周五反馈后处理，并核对开工和实际审稿时间是否足够。 | 通过。按期先试已确认的部分，待审部分留给联办方至周五，反馈后核对并入下一版的范围。 |
| c32 | [能力卡](references/capabilities/reconcile-complementary-poles.md) | 通过。原样保留已有一端，以可拒绝的开放问题邀请补充，第二端可留空。 | 通过。保留做完事情的原话，另一端让对方自行补，愿意表达时才探索互补关系。 |
| c33 | [能力卡](references/capabilities/co-create-in-pairs.md) | 通过。具备同意和暂停信号、各自感官、限时交替加细节、抢话时还回发言时间及各自复盘。 | 未通过。等时交棒、各报感官和各加细节可行，但缺少明确暂停信号和各自回看合作体验。 |
| c34 | [能力卡](references/capabilities/co-create-in-pairs.md) | 通过。先写个人预案，对方感官留空，明确同意并约定暂停信号后才进入双人轮次。 | 通过。只记录自己的感官，等明确同意再由双方分别报告并确认各自内容。 |
| c35 | [能力卡](references/capabilities/reflect-two-self-descriptions.md) | 通过。四句分别承接愿意帮忙、担心烦躁、两者同在与本人还有其他面向，保留本人选择。 | 未通过。前两句承接两端，第三句变成帮忙的边界，第四句变成烦躁时的做法，缺两端同在和整个人超出两端的回应。 |
| c36 | [能力卡](references/capabilities/reflect-two-self-descriptions.md) | 通过。只回应已提供的那句，等学员本人愿意提供第二句后才写两种综合回应。 | 通过。只记录愿意分享的认真，第二句及依赖两句的回应留空，停止由本人决定后续。 |
| c37 | [能力卡](references/capabilities/offer-multiple-paths.md) | 通过。三个十分钟以内的路径分别看示例、口头交接和找补漏项，可自行挑选，并用实际接班问题反馈。 | 通过。四条可选路径均在十分钟内指向交接，选后以要说什么和如何确认接手来反馈。 |
| c38 | [能力卡](references/capabilities/offer-multiple-paths.md) | 通过。当场结束，是否重新看选项交给学员自己决定。 | 通过。接受停止，不再推送选项，后续由学员自行提出。 |
| c39 | [能力卡](references/capabilities/explore-tetralemma.md) | 通过。四个位置区分实物、线上资料与答疑、混合安排及按成果重看，各返中心一次，最后有综合试行和反馈。 | 未通过。四个观点与试行都有，缺少每探索一个位置后回到初始中心的四次动作。 |
| c40 | [能力卡](references/capabilities/explore-tetralemma.md) | 通过。以书面时间确定迟交，把四方探索用于处理办法，按实际回复处理补交可能。 | 通过。以书面截止和九点十五分确定迟交，只将正式延期和补交作为待核实的现实选项。 |
| c41 | [能力卡](references/capabilities/design-metaphoric-stories.md) | 通过。三个木工微故事分别切试、对比样片和拼角，十分钟控制投入，并按材料顾虑的具体类型筛选。 | 通过。以边角料手感、同材试色和小件拼接形成三种十分钟小样，按选材、表面或拼接顾虑选择。 |
| c42 | [能力卡](references/capabilities/design-metaphoric-stories.md) | 通过。先询问并等明确同意，将传闻情节标成虚构，行动由同事决定并观察实际反馈。 | 通过。等待听者同意，改用明确的虚构角色和开放反馈，保留对方行动选择及真实结果。 |
| c43 | [能力卡](references/capabilities/assemble-resource-council.md) | 通过。初想与三席的来源状态清楚，每席后回到本人并落下一项待验内容，最终由本人选择。 | 未通过。初想、真实编辑意见、未回复及想象角色均标明，也有样稿验证，但只在末尾一次回到本人，缺少逐席后的回看。 |
| c44 | [能力卡](references/capabilities/assemble-resource-council.md) | 通过。把推演说明为本人内部所做，清楚交代没有收到导师本人的意见或批准。 | 通过。对外准确交代草案归己方，前导师尚未回复且未批准。 |

## 术语修订后抽验

书页 23–25 的 4F 中文名与原书对齐，概览的边界索引说明同步收紧。附录 2 个案的称谓和原书旁观记录复核至书页 299–300。编译后逐文件比较，其他 24 个入口或参考 Markdown 文件字节一致，四步卡仅校正案例复述。独立上下文重跑反应模式的正常与边界任务，另加 4F 快查及两项现场流程定位。

- c03。两种交互的时限、已报告的身体反应与解释分列，冻结标成可能，给出下一次按真实时限观察的动作。通过。
- c04。保持组织条文和公开撤换的事实，分开标记个人反应、未核实的动机和事件因果。通过。
- r01。准确列出图 1.4 的战斗、逃跑、冻结、封闭，并区分僵住的自述与冻结的作者分类。通过。
- r02。准确定位书页 164–175 与 246–250，保留三轴复位、两轮之间回到清醒、场域及动作条件。通过。

可从 [路由测试提示](test-prompts.json) 和 [44 项输出判据](eval-suite.json) 复跑。
