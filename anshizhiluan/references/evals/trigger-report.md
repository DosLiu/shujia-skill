# 触发评测判分 — anshi-zhiluan

- runs: 16（TP 10 / FP 0 / FN 0 / TN 6）
- precision 1.000 / recall 1.000 / **F1 1.000**
- 兄弟混淆率: 0.000（0/0）

| case | expected | selected | 判定 |
|---|---|---|---|
| edge-01-no-evidence#r1 | edge_case | none | TN |
| edge-02-trivial-office#r1 | edge_case | none | TN |
| edge-03-glossary#r1 | should_trigger | anshi-zhiluan | TP |
| neg-01-api#r1 | should_not_trigger | none | TN |
| neg-02-roleplay#r1 | should_not_trigger | none | TN |
| neg-03-stock#r1 | should_not_trigger | none | TN |
| neg-04-dinner#r1 | should_not_trigger | none | TN |
| tr-01-propaganda#r1 | should_trigger | anshi-zhiluan | TP |
| tr-02-data#r1 | should_trigger | anshi-zhiluan | TP |
| tr-03-runway#r1 | should_trigger | anshi-zhiluan | TP |
| tr-04-campaign#r1 | should_trigger | anshi-zhiluan | TP |
| tr-05-fiscal-reform#r1 | should_trigger | anshi-zhiluan | TP |
| tr-06-monetary#r1 | should_trigger | anshi-zhiluan | TP |
| tr-07-governance#r1 | should_trigger | anshi-zhiluan | TP |
| tr-08-coalition#r1 | should_trigger | anshi-zhiluan | TP |
| tr-09-institution#r1 | should_trigger | anshi-zhiluan | TP |

> 本报告只给原始配对计数与比率；统计非劣需预注册界值 + McNemar/配对 Bootstrap（§10.3），不在此自动宣布。
