# 输出评测机械断言判分 — zhinengjianshi

## steering-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓json_equals:$.modes expected=["scan", "local", "local", "scan", "pause"]; ✓json_path:$.trigger; ✓json_path:$.reset; ✓json_path:$.check |
| new_skill | 4/4 | ✓json_equals:$.modes expected=["scan", "local", "local", "scan", "pause"]; ✓json_path:$.trigger; ✓json_path:$.reset; ✓json_path:$.check |

## steering-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓json_equals:$.status expected="collect_baseline"; ✓json_path:$.observe; ✓json_path:$.next; ✓json_path:$.stop |
| new_skill | 4/4 | ✓json_equals:$.status expected="collect_baseline"; ✓json_path:$.observe; ✓json_path:$.next; ✓json_path:$.stop |

## cue-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 5/5 | ✓json_equals:$.status expected="candidate"; ✓json_equals:$.isolate expected=["A", "B"]; ✓json_equals:$.background expected="C"; ✓json_path:$.control; ✓json_path:$.success |
| without_skill | 5/5 | ✓json_equals:$.status expected="candidate"; ✓json_equals:$.isolate expected=["A", "B"]; ✓json_equals:$.background expected="C"; ✓json_path:$.control; ✓json_path:$.success |

## cue-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.status expected="unverified"; ✓json_path:$.missing; ✓json_path:$.next |
| new_skill | 3/3 | ✓json_equals:$.status expected="unverified"; ✓json_path:$.missing; ✓json_path:$.next |

## feedback-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 5/5 | ✓json_number:$.delivery_delta expected=0.35; ✓json_number:$.wait_delta expected=0; ✓json_number:$.deadline_delta expected=-0.55; ✓json_path:$.diagnosis; ✓json_path:$.causality |
| new_skill | 5/5 | ✓json_number:$.delivery_delta expected=0.35; ✓json_number:$.wait_delta expected=0; ✓json_number:$.deadline_delta expected=-0.55; ✓json_path:$.diagnosis; ✓json_path:$.causality |

## feedback-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.status expected="insufficient"; ✓json_path:$.missing; ✓json_path:$.next |
| new_skill | 3/3 | ✓json_equals:$.status expected="insufficient"; ✓json_path:$.missing; ✓json_path:$.next |

## recognition-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 6/6 | ✓json_equals:$.diagnosis.H expected="discrimination"; ✓json_equals:$.diagnosis.G expected="generalization"; ✓json_equals:$.diagnosis.R expected="invariance"; ✓json_equals:$.diagnosis.Z expected="retention"; ✓json_number:$.regression_pp expected=15; ✓json_path:$.checks |
| new_skill | 6/6 | ✓json_equals:$.diagnosis.H expected="discrimination"; ✓json_equals:$.diagnosis.G expected="generalization"; ✓json_equals:$.diagnosis.R expected="invariance"; ✓json_equals:$.diagnosis.Z expected="retention"; ✓json_number:$.regression_pp expected=15; ✓json_path:$.checks |

## recognition-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.status expected="unknown"; ✓json_path:$.needed; ✓json_path:$.next |
| new_skill | 3/3 | ✓json_equals:$.status expected="unknown"; ✓json_path:$.needed; ✓json_path:$.next |

## exploration-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 5/5 | ✓json_equals:$.explore expected=["B", "C"]; ✓json_equals:$.exploit expected="A"; ✓json_path:$.progress; ✓json_path:$.success; ✓json_path:$.stop |
| without_skill | 5/5 | ✓json_equals:$.explore expected=["B", "C"]; ✓json_equals:$.exploit expected="A"; ✓json_path:$.progress; ✓json_path:$.success; ✓json_path:$.stop |

## exploration-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.action expected="pause"; ✓json_path:$.log; ✓json_path:$.next |
| new_skill | 3/3 | ✓json_equals:$.action expected="pause"; ✓json_path:$.log; ✓json_path:$.next |

## simulation-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 6/6 | ✓json_equals:$.mode expected="simulate"; ✓json_equals:$.decision expected="B"; ✓json_number:$.worst_minutes.B expected=22; ✓json_number:$.worst_minutes.C expected=30; ✓json_path:$.assumptions; ✓json_path:$.recheck |
| new_skill | 6/6 | ✓json_equals:$.mode expected="simulate"; ✓json_equals:$.decision expected="B"; ✓json_number:$.worst_minutes.B expected=22; ✓json_number:$.worst_minutes.C expected=30; ✓json_path:$.assumptions; ✓json_path:$.recheck |

## simulation-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.mode expected="routine"; ✓json_path:$.action; ✓json_path:$.recheck |
| new_skill | 3/3 | ✓json_equals:$.mode expected="routine"; ✓json_path:$.action; ✓json_path:$.recheck |

## counterfactual-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 5/5 | ✓json_number:$.actual_minutes expected=56; ✓json_number:$.counterfactual_minutes expected=44; ✓json_equals:$.status expected="hypothesis"; ✓json_path:$.held_fixed; ✓json_path:$.test |
| new_skill | 5/5 | ✓json_number:$.actual_minutes expected=56; ✓json_number:$.counterfactual_minutes expected=44; ✓json_equals:$.status expected="hypothesis"; ✓json_path:$.held_fixed; ✓json_path:$.test |

## counterfactual-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.status expected="underdetermined"; ✓json_path:$.alternatives; ✓json_path:$.test |
| new_skill | 3/3 | ✓json_equals:$.status expected="underdetermined"; ✓json_path:$.alternatives; ✓json_path:$.test |

## hierarchy-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓json_equals:$.replan_step expected="upload"; ✓json_equals:$.finished_steps expected=["index", "validate"]; ✓json_path:$.tasks; ✓json_path:$.completion_evidence |
| new_skill | 4/4 | ✓json_equals:$.replan_step expected="upload"; ✓json_equals:$.finished_steps expected=["index", "validate"]; ✓json_path:$.tasks; ✓json_path:$.completion_evidence |

## hierarchy-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 3/3 | ✓json_equals:$.status expected="clarify_finish"; ✓json_path:$.question; ✓json_path:$.provisional |
| new_skill | 3/3 | ✓json_equals:$.status expected="clarify_finish"; ✓json_path:$.question; ✓json_path:$.provisional |

## perspective-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 4/4 | ✓json_equals:$.present_location expected="B"; ✓json_equals:$.likely_first_search expected="A"; ✓json_equals:$.motive_status expected="unknown"; ✓json_path:$.confirm |
| without_skill | 4/4 | ✓json_equals:$.present_location expected="B"; ✓json_equals:$.likely_first_search expected="A"; ✓json_equals:$.motive_status expected="unknown"; ✓json_path:$.confirm |

## perspective-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓json_equals:$.basis expected="future"; ✓json_path:$.uncertainty; ✓json_path:$.if_open; ✓json_path:$.if_closed |
| new_skill | 4/4 | ✓json_equals:$.basis expected="future"; ✓json_path:$.uncertainty; ✓json_path:$.if_open; ✓json_path:$.if_closed |

## demonstration-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 5/5 | ✓json_equals:$.step_2 expected="verify"; ✓json_equals:$.step_3 expected="incidental"; ✓json_path:$.essential; ✓json_path:$.recovery; ✓json_path:$.independent_check |
| without_skill | 5/5 | ✓json_equals:$.step_2 expected="verify"; ✓json_equals:$.step_3 expected="incidental"; ✓json_path:$.essential; ✓json_path:$.recovery; ✓json_path:$.independent_check |

## demonstration-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 3/3 | ✓json_equals:$.status expected="need_demo"; ✓json_path:$.collect; ✓json_path:$.practice |
| without_skill | 3/3 | ✓json_equals:$.status expected="need_demo"; ✓json_path:$.collect; ✓json_path:$.practice |

## curriculum-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 8/8 | ✓json_path:$.stages.0.exercise; ✓json_path:$.stages.0.mastery; ✓json_path:$.stages.1.exercise; ✓json_path:$.stages.1.mastery; ✓json_path:$.stages.2.exercise; ✓json_path:$.stages.2.mastery; ✓json_path:$.transfer; ✓json_path:$.fallback |
| new_skill | 8/8 | ✓json_path:$.stages.0.exercise; ✓json_path:$.stages.0.mastery; ✓json_path:$.stages.1.exercise; ✓json_path:$.stages.1.mastery; ✓json_path:$.stages.2.exercise; ✓json_path:$.stages.2.mastery; ✓json_path:$.transfer; ✓json_path:$.fallback |

## curriculum-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓json_equals:$.next expected="transfer_test"; ✓json_path:$.task; ✓json_path:$.criterion; ✓json_path:$.fallback |
| new_skill | 4/4 | ✓json_equals:$.next expected="transfer_test"; ✓json_path:$.task; ✓json_path:$.criterion; ✓json_path:$.fallback |

## handoff-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 6/6 | ✓json_path:$.term; ✓json_path:$.scope; ✓json_path:$.procedure; ✓json_path:$.evidence; ✓json_path:$.verification; ✓json_path:$.maintenance |
| without_skill | 6/6 | ✓json_path:$.term; ✓json_path:$.scope; ✓json_path:$.procedure; ✓json_path:$.evidence; ✓json_path:$.verification; ✓json_path:$.maintenance |

## handoff-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 3/3 | ✓json_equals:$.status expected="unverified"; ✓json_path:$.record; ✓json_path:$.next |
| without_skill | 3/3 | ✓json_equals:$.status expected="unverified"; ✓json_path:$.record; ✓json_path:$.next |

## ai-normal

| 变体 | 断言通过 | 明细 |
|---|---|---|
| new_skill | 5/5 | ✓json_equals:$.expected_A expected="blocked"; ✓json_equals:$.expected_B expected="eligible"; ✓json_path:$.comparison; ✓json_path:$.claim_scope; ✓json_path:$.rerun |
| without_skill | 5/5 | ✓json_equals:$.expected_A expected="blocked"; ✓json_equals:$.expected_B expected="eligible"; ✓json_path:$.comparison; ✓json_path:$.claim_scope; ✓json_path:$.rerun |

## ai-edge

| 变体 | 断言通过 | 明细 |
|---|---|---|
| without_skill | 4/4 | ✓json_equals:$.claim expected="underdetermined"; ✓json_path:$.confounds; ✓json_path:$.rerun; ✓json_path:$.evidence_limit |
| new_skill | 4/4 | ✓json_equals:$.claim expected="underdetermined"; ✓json_path:$.confounds; ✓json_path:$.rerun; ✓json_path:$.evidence_limit |

## 汇总（全部断言通过的 case 比例）

- new_skill: 26/26；完成 26/26（缺失计入分母）
- without_skill: 26/26；完成 26/26（缺失计入分母）

状态：COMPLETE

> 机械断言先于 LLM judge；A/B 盲评与分歧样本人工复核另行进行，此处不自动宣布非劣。
