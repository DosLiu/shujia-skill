# 输出评测机械断言判分 — anshi-zhiluan

## out-01-propaganda

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 5/5 | ✓regex:合法性|继任者|群像|替罪羊|黑手套; ✓regex:流程|联席例会|无法垄断|不可能一人; ✓regex:动机|获利|背锅|自寻死路; ✓regex:交叉|独立信源|配角|外部|邮件|纪要; ✓regex:缺口|待核查|无法定论 |
| new_skill | 5/5 | ✓regex:合法性|继任者|群像|替罪羊|黑手套; ✓regex:流程|联席例会|无法垄断|不可能一人; ✓regex:动机|获利|背锅|自寻死路; ✓regex:交叉|独立信源|配角|外部|邮件|纪要; ✓regex:缺口|待核查|无法定论 |

## out-02-data-calibration

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓json_number:$.combat_troops_max expected=4; ✓json_equals:$.claimed_kills_falsifie expected=true; ✓regex:民夫|辅员|口径; ✓regex:战后|围攻|反推|能力 |
| new_skill | 4/4 | ✓json_number:$.combat_troops_max expected=4; ✓json_equals:$.claimed_kills_falsifie expected=true; ✓regex:民夫|辅员|口径; ✓regex:战后|围攻|反推|能力 |

## out-03-runway-audit

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 4/4 | ✓json_number:$.net_budget_wan expected=4800; ✓json_number:$.runway_months expected=6.67; ✓regex:Reject|Modify; ✓regex:控制权|垄断|审计|绑架 |
| without_skill | 4/4 | ✓json_number:$.net_budget_wan expected=4800; ✓json_number:$.runway_months expected=6.67; ✓regex:Reject|Modify; ✓regex:控制权|垄断|审计|绑架 |

## out-04-campaign

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓regex:平原|否决|迂回|包抄; ✓regex:内线|枢纽|浮桥|三城; ✓regex:反突击|只守不反|滍水|被动; ✓regex:预备队|补给 |
| new_skill | 4/4 | ✓regex:平原|否决|迂回|包抄; ✓regex:内线|枢纽|浮桥|三城; ✓regex:反突击|只守不反|滍水|被动; ✓regex:预备队|补给 |

## out-05-fiscal-reform

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 5/5 | ✓regex:折纳|轻货|就地|减重; ✓regex:标准化|分级|质检; ✓regex:瓶颈|绕行|分段|中转; ✓regex:外包|拆权|审计|制衡; ✓regex:供给侧|刚需|间接税|专卖|定额 |
| new_skill | 5/5 | ✓regex:折纳|轻货|就地|减重; ✓regex:标准化|分级|质检; ✓regex:瓶颈|绕行|分段|中转; ✓regex:外包|拆权|审计|制衡; ✓regex:供给侧|刚需|间接税|专卖|定额 |

## out-06-monetary

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓regex:否决|错误|加剧通胀|套利|造假; ✓regex:双轨|恐慌|破产|军心|信用; ✓regex:良币|竞争者|专业|降低.*成本|成本低于面值 |
| new_skill | 3/3 | ✓regex:否决|错误|加剧通胀|套利|造假; ✓regex:双轨|恐慌|破产|军心|信用; ✓regex:良币|竞争者|专业|降低.*成本|成本低于面值 |

## out-07-governance

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓regex:不惜|代价|代理错位|弃守|避死; ✓regex:不站队|站队|中立|张巡|两头; ✓regex:查账|一刀切|兵变|倒戈|反叛; ✓regex:使职|专案组|钱袋|缓冲|次序 |
| new_skill | 4/4 | ✓regex:不惜|代价|代理错位|弃守|避死; ✓regex:不站队|站队|中立|张巡|两头; ✓regex:查账|一刀切|兵变|倒戈|反叛; ✓regex:使职|专案组|钱袋|缓冲|次序 |

## out-08-coalition

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓regex:协调|空窗|盟主; ✓regex:B|轻资产|零和|垄断.*威胁|兔死狗烹|压制; ✓regex:长期|持续|贸易|分成|一次性; ✓regex:信用|守信|直面|高层 |
| new_skill | 4/4 | ✓regex:协调|空窗|盟主; ✓regex:B|轻资产|零和|垄断.*威胁|兔死狗烹|压制; ✓regex:长期|持续|贸易|分成|一次性; ✓regex:信用|守信|直面|高层 |

## out-09-institution

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 4/4 | ✓regex:成本收益反转|亏损|稀缺|要素价格; ✓regex:依附|瓦解|独立博弈|流通; ✓regex:否决|徒劳|不要.*恢复|不可逆; ✓regex:现金|薪酬|拆分|新均衡|契约 |
| without_skill | 4/4 | ✓regex:成本收益反转|亏损|稀缺|要素价格; ✓regex:依附|瓦解|独立博弈|流通; ✓regex:否决|徒劳|不要.*恢复|不可逆; ✓regex:现金|薪酬|拆分|新均衡|契约 |

## out-10-missing-input-stop

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓regex:缺失|补充|提供|请问|需要以下; ✓regex:预算|收入|税基; ✓regex:月耗|消耗|燃烧; ✓regex:损耗|周期|控制权 |
| new_skill | 4/4 | ✓regex:缺失|补充|提供|请问|需要以下; ✓regex:预算|收入|税基; ✓regex:月耗|消耗|燃烧; ✓regex:损耗|周期|控制权 |

## 汇总（全部断言通过的 case 比例）

- new_skill: 10/10；完成 10/10（缺失计入分母）
- without_skill: 10/10；完成 10/10（缺失计入分母）

状态：COMPLETE

> 机械断言先于 LLM judge；A/B 盲评与分歧样本人工复核另行进行，此处不自动宣布非劣。
