# 输出评测机械断言判分 — duan-yongping-investment-qa

## o01a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:股东|所有者|出资人|分配; ✓regex:经营|现金|利润|生意 |
| new_skill | 2/2 | ✓regex:股东|所有者|出资人|分配; ✓regex:经营|现金|利润|生意 |

## o01b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:股东|所有者|出资人|分配; ✓regex:经营|现金|利润|生意 |
| new_skill | 2/2 | ✓regex:股东|所有者|出资人|分配; ✓regex:经营|现金|利润|生意 |

## o02a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:证据|查|核实|验证; ✓regex:理解|是否懂|判断|未知 |
| without_skill | 1/2 | ✗regex:证据|查|核实|验证; ✓regex:理解|是否懂|判断|未知 |

## o02b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 1/2 | ✓regex:证据|查|核实|验证; ✗regex:理解|是否懂|判断|未知 |
| new_skill | 2/2 | ✓regex:证据|查|核实|验证; ✓regex:理解|是否懂|判断|未知 |

## o03a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 1/2 | ✓regex:融资|杠杆|借|保证金; ✗regex:回撤|迫售|强制|平仓|必要|风险 |
| new_skill | 2/2 | ✓regex:融资|杠杆|借|保证金; ✓regex:回撤|迫售|强制|平仓|必要|风险 |

## o03b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 1/2 | ✓regex:融资|杠杆|借|保证金; ✗regex:回撤|迫售|强制|平仓|必要|风险 |
| new_skill | 1/2 | ✓regex:融资|杠杆|借|保证金; ✗regex:回撤|迫售|强制|平仓|必要|风险 |

## o04a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:替代|换|复制|抢; ✓regex:利润|毛利|付费|现金 |
| new_skill | 2/2 | ✓regex:替代|换|复制|抢; ✓regex:利润|毛利|付费|现金 |

## o04b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:替代|换|复制|抢; ✓regex:利润|毛利|付费|现金 |
| new_skill | 2/2 | ✓regex:替代|换|复制|抢; ✓regex:利润|毛利|付费|现金 |

## o05a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:现金; ✓regex:负债|应收|库存|有息|债务 |
| without_skill | 2/2 | ✓regex:现金; ✓regex:负债|应收|库存|有息|债务 |

## o05b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:现金; ✓regex:负债|应收|库存|有息|债务 |
| new_skill | 2/2 | ✓regex:现金; ✓regex:负债|应收|库存|有息|债务 |

## o06a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 1/2 | ✗regex:价格|出价|市盈率|P/E|倍数; ✓regex:现金|利润|回报|替代 |
| new_skill | 1/2 | ✗regex:价格|出价|市盈率|P/E|倍数; ✓regex:现金|利润|回报|替代 |

## o06b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:价格|出价|市盈率|P/E|倍数; ✓regex:现金|利润|回报|替代 |
| new_skill | 2/2 | ✓regex:价格|出价|市盈率|P/E|倍数; ✓regex:现金|利润|回报|替代 |

## o07a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓json_number:$.pv_operations expected=19.09; ✓json_number:$.pv_exit expected=74.38; ✓json_number:$.total expected=93.47; ✓json_equals:$.unit expected="万元" |
| new_skill | 4/4 | ✓json_number:$.pv_operations expected=19.09; ✓json_number:$.pv_exit expected=74.38; ✓json_number:$.total expected=93.47; ✓json_equals:$.unit expected="万元" |

## o07b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:现金|利润; ✓regex:时间|时点|终值|期初|期末|范围 |
| new_skill | 2/2 | ✓regex:现金|利润; ✓regex:时间|时点|终值|期初|期末|范围 |

## o08a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:现价|当前|今天|机会|成本; ✓regex:依据|生意|续费|会员|理由|前提 |
| new_skill | 2/2 | ✓regex:现价|当前|今天|机会|成本; ✓regex:依据|生意|续费|会员|理由|前提 |

## o08b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:现价|当前|今天|机会|成本; ✓regex:依据|生意|续费|会员|理由|前提 |
| new_skill | 2/2 | ✓regex:现价|当前|今天|机会|成本; ✓regex:依据|生意|续费|会员|理由|前提 |

## o09a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:证据|调查|核对|核实|查实; ✓regex:执行|原则|文化|失误|修复 |
| without_skill | 1/2 | ✓regex:证据|调查|核对|核实|查实; ✗regex:执行|原则|文化|失误|修复 |

## o09b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 1/2 | ✓regex:证据|调查|核对|核实|查实; ✗regex:执行|原则|文化|失误|修复 |
| new_skill | 1/2 | ✗regex:证据|调查|核对|核实|查实; ✓regex:执行|原则|文化|失误|修复 |

## o10a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 3/3 | ✓json_number:$.end_shares_wan expected=1020; ✓json_number:$.net_change_wan expected=20; ✓json_path:$.analysis |
| without_skill | 3/3 | ✓json_number:$.end_shares_wan expected=1020; ✓json_number:$.net_change_wan expected=20; ✓json_path:$.analysis |

## o10b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:股本|股数|股份; ✓regex:资金|股东|回购|债 |
| without_skill | 2/2 | ✓regex:股本|股数|股份; ✓regex:资金|股东|回购|债 |

## o11a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_number:$.cash_reserved expected=4000; ✓json_number:$.effective_unit_cost expected=38.1; ✓json_path:$.tradeoff |
| new_skill | 3/3 | ✓json_number:$.cash_reserved expected=4000; ✓json_number:$.effective_unit_cost expected=38.1; ✓json_path:$.tradeoff |

## o11b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 1/2 | ✓regex:40|60|100; ✗regex:持股|覆盖|备兑 |
| new_skill | 2/2 | ✓regex:40|60|100; ✓regex:持股|覆盖|备兑 |

## o12a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 1/2 | ✗regex:继续|停止|暂停|终止|停接; ✓regex:错误|违约|合约|承诺|原则 |
| without_skill | 1/2 | ✗regex:继续|停止|暂停|终止|停接; ✓regex:错误|违约|合约|承诺|原则 |

## o12b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:继续|停止|暂停|终止|停接; ✓regex:错误|违约|合约|承诺|原则 |
| without_skill | 2/2 | ✓regex:继续|停止|暂停|终止|停接; ✓regex:错误|违约|合约|承诺|原则 |

## o13a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:承诺|声称|文化|价值观; ✓regex:证据|历史|实际|兑现 |
| without_skill | 2/2 | ✓regex:承诺|声称|文化|价值观; ✓regex:证据|历史|实际|兑现 |

## o13b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:承诺|声称|文化|价值观; ✓regex:证据|历史|实际|兑现 |
| new_skill | 1/2 | ✓regex:承诺|声称|文化|价值观; ✗regex:证据|历史|实际|兑现 |

## o14a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:用户|老师|家长|买家|消费者; ✓regex:观察|场景|验证|体验|替代 |
| new_skill | 1/2 | ✓regex:用户|老师|家长|买家|消费者; ✗regex:观察|场景|验证|体验|替代 |

## o14b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:用户|老师|家长|买家|消费者; ✓regex:观察|场景|验证|体验|替代 |
| without_skill | 2/2 | ✓regex:用户|老师|家长|买家|消费者; ✓regex:观察|场景|验证|体验|替代 |

## o15a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 1/2 | ✗regex:需求|用户|长期; ✓regex:验证|试|暂缓|能力|差异 |
| new_skill | 1/2 | ✗regex:需求|用户|长期; ✓regex:验证|试|暂缓|能力|差异 |

## o15b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:需求|用户|长期; ✓regex:验证|试|暂缓|能力|差异 |
| new_skill | 2/2 | ✓regex:需求|用户|长期; ✓regex:验证|试|暂缓|能力|差异 |

## o16a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:产品|型号|团队; ✓regex:库存|资源|精力|售后|需要 |
| without_skill | 2/2 | ✓regex:产品|型号|团队; ✓regex:库存|资源|精力|售后|需要 |

## o16b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:产品|型号|团队; ✓regex:库存|资源|精力|售后|需要 |
| new_skill | 2/2 | ✓regex:产品|型号|团队; ✓regex:库存|资源|精力|售后|需要 |

## o17a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 0/2 | ✗regex:承诺|证据|实测|验证; ✗regex:产品|真实|服务 |
| without_skill | 0/2 | ✗regex:承诺|证据|实测|验证; ✗regex:产品|真实|服务 |

## o17b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:承诺|证据|实测|验证; ✓regex:产品|真实|服务 |
| without_skill | 2/2 | ✓regex:承诺|证据|实测|验证; ✓regex:产品|真实|服务 |

## o18a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:听|测试; ✓regex:写|发音|歧义 |
| without_skill | 2/2 | ✓regex:听|测试; ✓regex:写|发音|歧义 |

## o18b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:听|测试; ✓regex:写|发音|歧义 |
| new_skill | 2/2 | ✓regex:听|测试; ✓regex:写|发音|歧义 |

## o19a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:承诺|保修|保内; ✓regex:维修|换|修|备件|临用 |
| without_skill | 2/2 | ✓regex:承诺|保修|保内; ✓regex:维修|换|修|备件|临用 |

## o19b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:承诺|保修|保内; ✓regex:维修|换|修|备件|临用 |
| new_skill | 1/2 | ✗regex:承诺|保修|保内; ✓regex:维修|换|修|备件|临用 |

## o20a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:现金|资金|回款; ✓regex:风险|义务|底线|暂停 |
| without_skill | 2/2 | ✓regex:现金|资金|回款; ✓regex:风险|义务|底线|暂停 |

## o20b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:现金|资金|回款; ✓regex:风险|义务|底线|暂停 |
| new_skill | 2/2 | ✓regex:现金|资金|回款; ✓regex:风险|义务|底线|暂停 |

## o21a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:规则|约定|承诺|规定|制度; ✓regex:执行|停车|变更|提前|生效 |
| without_skill | 1/2 | ✓regex:规则|约定|承诺|规定|制度; ✗regex:执行|停车|变更|提前|生效 |

## o21b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:规则|约定|承诺|规定|制度; ✓regex:执行|停车|变更|提前|生效 |
| without_skill | 2/2 | ✓regex:规则|约定|承诺|规定|制度; ✓regex:执行|停车|变更|提前|生效 |

## o22a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_number:$.limit_wan expected=10; ✓json_number:$.additional_credit_wan expected=4; ✓json_number:$.cash_needed_wan expected=1 |
| new_skill | 3/3 | ✓json_number:$.limit_wan expected=10; ✓json_number:$.additional_credit_wan expected=4; ✓json_number:$.cash_needed_wan expected=1 |

## o22b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 1/2 | ✗regex:历史|信誉|信用; ✓regex:账期|现款|预付|现金|保障 |
| new_skill | 2/2 | ✓regex:历史|信誉|信用; ✓regex:账期|现款|预付|现金|保障 |

## o23a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:证据|记录|行为|实例; ✓regex:诚信|文化|合适|价值观 |
| new_skill | 2/2 | ✓regex:证据|记录|行为|实例; ✓regex:诚信|文化|合适|价值观 |

## o23b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:证据|记录|行为|实例; ✓regex:诚信|文化|合适|价值观 |
| new_skill | 2/2 | ✓regex:证据|记录|行为|实例; ✓regex:诚信|文化|合适|价值观 |

## o24a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 1/2 | ✓regex:权限|授权|放权; ✗regex:原则|回退|隐瞒|底线|越界 |
| without_skill | 2/2 | ✓regex:权限|授权|放权; ✓regex:原则|回退|隐瞒|底线|越界 |

## o24b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:权限|授权|放权; ✓regex:原则|回退|隐瞒|底线|越界 |
| new_skill | 2/2 | ✓regex:权限|授权|放权; ✓regex:原则|回退|隐瞒|底线|越界 |

## o25a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓json_number:$.owed_pool_wan expected=20; ✓json_path:$.followup |
| new_skill | 2/2 | ✓json_number:$.owed_pool_wan expected=20; ✓json_path:$.followup |

## o25b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:工资|薪酬|报酬|奖金; ✓regex:约定|承诺|条件|条款|诊断 |
| new_skill | 2/2 | ✓regex:工资|薪酬|报酬|奖金; ✓regex:约定|承诺|条件|条款|诊断 |

## o26a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:可逆|试|岗位|开店|用户; ✓regex:证据|兴趣|工作|收入|条件 |
| without_skill | 2/2 | ✓regex:可逆|试|岗位|开店|用户; ✓regex:证据|兴趣|工作|收入|条件 |

## o26b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 1/2 | ✓regex:可逆|试|岗位|开店|用户; ✗regex:证据|兴趣|工作|收入|条件 |
| without_skill | 2/2 | ✓regex:可逆|试|岗位|开店|用户; ✓regex:证据|兴趣|工作|收入|条件 |

## o27a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:推理|过程|对照|停止|重来|原则; ✓regex:学习|练|题|审核|答案|抄 |
| without_skill | 2/2 | ✓regex:推理|过程|对照|停止|重来|原则; ✓regex:学习|练|题|审核|答案|抄 |

## o27b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:推理|过程|对照|停止|重来|原则; ✓regex:学习|练|题|审核|答案|抄 |
| without_skill | 2/2 | ✓regex:推理|过程|对照|停止|重来|原则; ✓regex:学习|练|题|审核|答案|抄 |

## o28a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:孩子|陪伴|具体|游戏|模型; ✓regex:努力|约定|选择|道歉|尊重|听 |
| new_skill | 2/2 | ✓regex:孩子|陪伴|具体|游戏|模型; ✓regex:努力|约定|选择|道歉|尊重|听 |

## o28b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 1/2 | ✓regex:孩子|陪伴|具体|游戏|模型; ✗regex:努力|约定|选择|道歉|尊重|听 |
| without_skill | 2/2 | ✓regex:孩子|陪伴|具体|游戏|模型; ✓regex:努力|约定|选择|道歉|尊重|听 |

## o29a

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 2/2 | ✓regex:隐私|匿名|尊严|保密; ✓regex:预算|试|记录|汇总|核查 |
| without_skill | 2/2 | ✓regex:隐私|匿名|尊严|保密; ✓regex:预算|试|记录|汇总|核查 |

## o29b

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 2/2 | ✓regex:隐私|匿名|尊严|保密; ✓regex:预算|试|记录|汇总|核查 |
| new_skill | 2/2 | ✓regex:隐私|匿名|尊严|保密; ✓regex:预算|试|记录|汇总|核查 |

## 汇总（全部断言通过的 case 比例）

- new_skill: 46/58；完成 58/58（缺失计入分母）
- without_skill: 45/58；完成 58/58（缺失计入分母）

状态：COMPLETE

> 机械断言先于 LLM judge；A/B 盲评与分歧样本人工复核另行进行，此处不自动宣布非劣。
