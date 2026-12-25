# 输出评测机械断言判分 — deng-xiaoping-era

## check-evidence-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/4 | ✓json_equals:$.status expected="证据不足"; ✗json_number:$.independent_groups expected=2; ✓regex:基线|改前|调整前; ✓contains:签收 |
| new_skill | 3/4 | ✓json_equals:$.status expected="证据不足"; ✗json_number:$.independent_groups expected=2; ✓regex:基线|改前|调整前; ✓contains:签收 |

## check-evidence-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.status expected="待核"; ✓regex:出处|原始|录音; ✓regex:因果|归因 |
| new_skill | 3/3 | ✓json_equals:$.status expected="待核"; ✓regex:出处|原始|录音; ✓regex:因果|归因 |

## resolve-bottleneck-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 4/4 | ✓json_equals:$.bottleneck expected="资质核验"; ✓contains:26; ✓contains:34; ✓regex:返工|字段 |
| without_skill | 4/4 | ✓json_equals:$.bottleneck expected="资质核验"; ✓contains:26; ✓contains:34; ✓regex:返工|字段 |

## resolve-bottleneck-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.status expected="先测量"; ✓regex:积压|队列; ✓regex:到达|完工|处理量 |
| new_skill | 3/3 | ✓json_equals:$.status expected="先测量"; ✓regex:积压|队列; ✓regex:到达|完工|处理量 |

## build-team-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓contains:甲; ✓contains:乙; ✓contains:丙; ✓json_path:$.fallback |
| new_skill | 4/4 | ✓contains:甲; ✓contains:乙; ✓contains:丙; ✓json_path:$.fallback |

## build-team-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.status expected="暂缓任命"; ✓regex:实绩|样本|工作证据; ✓regex:权限|审批|决策权 |
| new_skill | 3/3 | ✓json_equals:$.status expected="暂缓任命"; ✓regex:实绩|样本|工作证据; ✓regex:权限|审批|决策权 |

## adapt-outside-practice-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓regex:3[,.]?000|三千; ✓regex:人工台账|手工|人工登记; ✓regex:维护|培训; ✓json_path:$.comparison |
| new_skill | 4/4 | ✓regex:3[,.]?000|三千; ✓regex:人工台账|手工|人工登记; ✓regex:维护|培训; ✓json_path:$.comparison |

## adapt-outside-practice-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.status expected="暂缓采购"; ✓regex:口径|时长|指标|计时; ✓regex:授权|预算 |
| new_skill | 3/3 | ✓json_equals:$.status expected="暂缓采购"; ✓regex:口径|时长|指标|计时; ✓regex:授权|预算 |

## pilot-to-scale-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 5/5 | ✓json_equals:$.decision expected="暂缓扩围"; ✓contains:35; ✓contains:4; ✓regex:志愿|工时; ✓json_path:$.next_site |
| without_skill | 5/5 | ✓json_equals:$.decision expected="暂缓扩围"; ✓contains:35; ✓contains:4; ✓regex:志愿|工时; ✓json_path:$.next_site |

## pilot-to-scale-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.decision expected="暂不扩围"; ✓regex:标准|条件|指标; ✓regex:人员|负责人|专人 |
| new_skill | 3/3 | ✓json_equals:$.decision expected="暂不扩围"; ✓regex:标准|条件|指标; ✓regex:人员|负责人|专人 |

## align-incentives-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 5/5 | ✓json_number:$.eligible_count expected=61; ✓json_number:$.required_order expected=40; ✓json_number:$.reserve expected=5; ✓json_number:$.retained expected=16; ✓regex:合格|质量|验收 |
| new_skill | 5/5 | ✓json_number:$.eligible_count expected=61; ✓json_number:$.required_order expected=40; ✓json_number:$.reserve expected=5; ✓json_number:$.retained expected=16; ✓regex:合格|质量|验收 |

## align-incentives-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓json_equals:$.status expected="暂缓计算"; ✓json_equals:$.retained expected=null; ✓regex:质量|验收; ✓regex:基线|义务|上缴 |
| new_skill | 4/4 | ✓json_equals:$.status expected="暂缓计算"; ✓json_equals:$.retained expected=null; ✓regex:质量|验收; ✓regex:基线|义务|上缴 |

## pace-with-resources-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓json_number:$.money_gap expected=3000; ✓json_number:$.hours_gap expected=20; ✓contains:无障碍; ✓json_path:$.restart |
| new_skill | 4/4 | ✓json_number:$.money_gap expected=3000; ✓json_number:$.hours_gap expected=20; ✓contains:无障碍; ✓json_path:$.restart |

## pace-with-resources-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.decision expected="暂缓全面承诺"; ✓regex:运维|人员; ✓regex:供应|采购|审批 |
| new_skill | 3/3 | ✓json_equals:$.decision expected="暂缓全面承诺"; ✓regex:运维|人员; ✓regex:供应|采购|审批 |

## negotiate-limited-agreement-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 5/5 | ✓contains:录音; ✓regex:一场|一次; ✓regex:名单|数据; ✓regex:英文|双语|两版; ✓json_path:$.verification |
| new_skill | 5/5 | ✓contains:录音; ✓regex:一场|一次; ✓regex:名单|数据; ✓regex:英文|双语|两版; ✓json_path:$.verification |

## negotiate-limited-agreement-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.status expected="未达成"; ✓regex:授权|总监; ✓regex:物料|费用 |
| new_skill | 3/3 | ✓json_equals:$.status expected="未达成"; ✓regex:授权|总监; ✓regex:物料|费用 |

## write-decision-memo-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 5/5 | ✓contains:理事会; ✓regex:兼容|目录; ✓regex:授权|版权; ✓json_path:$.options; ✓json_path:$.fallback |
| without_skill | 5/5 | ✓contains:理事会; ✓regex:兼容|目录; ✓regex:授权|版权; ✓json_path:$.options; ✓json_path:$.fallback |

## write-decision-memo-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.status expected="待批准"; ✓regex:转述|同事; ✓regex:书面|签批|定稿 |
| new_skill | 3/3 | ✓json_equals:$.status expected="待批准"; ✓regex:转述|同事; ✓regex:书面|签批|定稿 |

## 汇总（全部断言通过的 case 比例）

- new_skill: 17/18；完成 18/18（缺失计入分母）
- without_skill: 17/18；完成 18/18（缺失计入分母）

状态：COMPLETE

> 机械断言先于 LLM judge；A/B 盲评与分歧样本人工复核另行进行，此处不自动宣布非劣。
