# 触发评测判分 — zhinengjianshi

- runs: 19（TP 16 / FP 0 / FN 0 / TN 3）
- precision 1.000 / recall 1.000 / **F1 1.000**
- 兄弟混淆率: 0.000（0/0）

| case | expected | selected | 判定 |
|---|---|---|---|
| route-exploration#r1 | should_trigger | zhinengjianshi | TP |
| no-action-request#r1 | should_not_trigger | none | TN |
| route-curriculum#r1 | should_trigger | zhinengjianshi | TP |
| route-overview#r1 | should_trigger | zhinengjianshi | TP |
| route-counterfactual#r1 | should_trigger | zhinengjianshi | TP |
| route-cues#r1 | should_trigger | zhinengjianshi | TP |
| route-delayed#r1 | should_trigger | zhinengjianshi | TP |
| route-ai#r1 | should_trigger | zhinengjianshi | TP |
| route-perspective#r1 | should_trigger | zhinengjianshi | TP |
| route-recognition#r1 | should_trigger | zhinengjianshi | TP |
| no-medicine#r1 | should_not_trigger | none | TN |
| no-pure-translation#r1 | should_not_trigger | none | TN |
| route-simulation#r1 | should_trigger | zhinengjianshi | TP |
| route-steering#r1 | should_trigger | zhinengjianshi | TP |
| route-glossary#r1 | should_trigger | zhinengjianshi | TP |
| route-handoff#r1 | should_trigger | zhinengjianshi | TP |
| route-edge#r1 | should_trigger | zhinengjianshi | TP |
| route-demonstration#r1 | should_trigger | zhinengjianshi | TP |
| route-hierarchy#r1 | should_trigger | zhinengjianshi | TP |

> 本报告只给原始配对计数与比率；统计非劣需预注册界值 + McNemar/配对 Bootstrap（§10.3），不在此自动宣布。
