# 输出评测机械断言判分 — deng-xiaoping-era

## check-evidence-count-holdout

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 7/7 | ✓json_equals:$.status expected="证据不足"; ✓json_number:$.independent_group_coun expected=2; ✓json_path:$.lineage.0; ✓json_path:$.lineage.1; ✓regex:基线|改前|调整前; ✓regex:纸条|纸质; ✓contains:口头 |
| new_skill | 7/7 | ✓json_equals:$.status expected="证据不足"; ✓json_number:$.independent_group_coun expected=2; ✓json_path:$.lineage.0; ✓json_path:$.lineage.1; ✓regex:基线|改前|调整前; ✓regex:纸条|纸质; ✓contains:口头 |

## 汇总（全部断言通过的 case 比例）

- new_skill: 1/1；完成 1/1（缺失计入分母）
- without_skill: 1/1；完成 1/1（缺失计入分母）

状态：COMPLETE

> 机械断言先于 LLM judge；A/B 盲评与分歧样本人工复核另行进行，此处不自动宣布非劣。
