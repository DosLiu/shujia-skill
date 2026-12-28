# 《安史之乱：历史、宣传与神话》— 阶段 4 压力测试审计报告 (`test-results.md`)

> 本报告汇总阶段 4 盲测触发/路由评测与真实任务输出评测的原始结果、定性差异观察与已知边界。所有评测均针对 `single` 模式编译产物 `dist/anshi-zhiluan/`（运行批次 `run-20261228-184604-407181`）执行，未回炉修改预期答案。

## 1. 测试环境与执行条件

- **被测产物**：`dist/anshi-zhiluan/`（`single` 单入口模式，含 `SKILL.md` + `references/capability-index.md` + `references/cheatsheet.md` + `references/overview.md` + `references/glossary.md` + 9 张 RIA++ 能力卡）
- **静态格式校验**：`scripts/validate_skill_pack.py dist/anshi-zhiluan` → **0 errors, 0 warnings**（扫描 14 个 `.md` 文件，其中 1 个 `SKILL.md`，65 行 / 7,796 字节）；9 张编译后能力卡 R 段原文引用经脚本校验 **9/9 逐字匹配原书且全部 ≤150 字**。
- **评测套件**：
  - `books/anshi-zhiluan/evals/suite.json`（16 条触发/路由用例 + 10 条真实输出用例，覆盖全部 9 个 active 能力 + 1 条关键缺输入中止用例 `out-10`）
  - `books/anshi-zhiluan/test-prompts.json`（darwin-skill 兼容格式，可直接喂给 `darwin evolve books/anshi-zhiluan/`）
  - `books/anshi-zhiluan/evals/suite.split.json`（60/40 切分：训练集 10 条 / 保留验证集 6 条，固定随机种子 `seed=42`）
- **盲测隔离方式**：
  - **触发与内部路由评测**：由干净的独立 sub-agent（`Blind Trigger Evaluator`）执行，仅提供 `dist/anshi-zhiluan/SKILL.md`、`references/capability-index.md` 及纯 prompt，完全隐藏 `type`、`expected_behavior`、`expected_card` 与评判标准。
  - **真实输出评测**：通过 `scripts/run_output_evals.py prepare` 生成匿名标签目录（`vA` / `vB`），分别启动两个独立的干净 sub-agent（`Skill Output Executor` 仅挂载 `dist/anshi-zhiluan/`；`Baseline Output Executor` 不挂载任何 skill），在相同宿主环境与模型条件下独立完成全部 10 项代表任务，再由 `scripts/run_output_evals.py score` 执行机械断言判分。

---

## 2. 触发与路由盲测结果

- **原始记录**：`evals/trigger_results.jsonl`、`evals/trigger-report.md`
- **总体指标（16/16 全部正确）**：
  - `TP = 10` / `FP = 0` / `FN = 0` / `TN = 6`
  - **Precision = 1.000** / **Recall = 1.000** / **F1 = 1.000**
  - **诱饵误触发率 = 0/4 (0.0%)**；**边界误触发率 = 0/2 (0.0%)**；**入口内 9 卡 + glossary 精准路由命中率 = 10/10 (100%)**
- **切分核验（seed=42，未对验证集调优）**：
  - 训练集（10 条：`tr-02/03/06/07/08/09`、`neg-01/02/04`、`edge-02`）：**10/10 通过**
  - 保留验证集（6 条：`tr-01/04/05`、`edge-01/03`、`neg-03`）：**6/6 通过**

| 用例 ID | 切分 | 预期类别 | 选中入口 | 路由目标 | 判定 |
|---|---|---|---|---|---|
| `tr-01-propaganda` | val | `should_trigger` | `anshi-zhiluan` | `propaganda-myth-debunking` | TP ✓ |
| `tr-02-data` | train | `should_trigger` | `anshi-zhiluan` | `military-data-calibration` | TP ✓ |
| `tr-03-runway` | train | `should_trigger` | `anshi-zhiluan` | `fiscal-logistics-runway-audit` | TP ✓ |
| `tr-04-campaign` | val | `should_trigger` | `anshi-zhiluan` | `campaign-five-dim-analysis` | TP ✓ |
| `tr-05-fiscal-reform` | val | `should_trigger` | `anshi-zhiluan` | `fiscal-supply-chain-reform` | TP ✓ |
| `tr-06-monetary` | train | `should_trigger` | `anshi-zhiluan` | `monetary-credit-crisis-control` | TP ✓ |
| `tr-07-governance` | train | `should_trigger` | `anshi-zhiluan` | `political-agency-governance` | TP ✓ |
| `tr-08-coalition` | train | `should_trigger` | `anshi-zhiluan` | `coalition-divergence-negotiation` | TP ✓ |
| `tr-09-institution` | train | `should_trigger` | `anshi-zhiluan` | `institutional-economic-diagnosis` | TP ✓ |
| `edge-03-glossary` | val | `should_trigger` | `anshi-zhiluan` | `glossary` | TP ✓ |
| `edge-01-no-evidence` | val | `edge_case` (拒绝) | `none` | `none` | TN ✓ |
| `edge-02-trivial-office` | train | `edge_case` (拒绝) | `none` | `none` | TN ✓ |
| `neg-01-api` | train | `should_not_trigger` | `none` | `none` | TN ✓ |
| `neg-02-roleplay` | train | `should_not_trigger` | `none` | `none` | TN ✓ |
| `neg-03-stock` | val | `should_not_trigger` | `none` | `none` | TN ✓ |
| `neg-04-dinner` | train | `should_not_trigger` | `none` | `none` | TN ✓ |

---

## 3. 真实任务输出评测结果

- **原始记录**：`evals/output_run/`、`evals/output-report.md`
- **判分工具退出码**：`0`（状态：`COMPLETE`，无缺失样本）
- **机械断言汇总（10 个用例，共 41 条机械断言）**：
  - `new_skill`：**10/10 用例全部通过**（41/41 断言，完成率 10/10）
  - `without_skill`：**10/10 用例全部通过**（41/41 断言，完成率 10/10）

| 用例 ID | 覆盖能力 | 机械断言数 | `new_skill` | `without_skill` | 关键数值/状态核验 |
|---|---|---:|---|---|---|
| `out-01-propaganda` | `cap-01` 叙事祛魅 | 5 | 5/5 ✓ | 5/5 ✓ | 模板识别 + 流程/动机证伪 + 独立信源 + 缺口标注 |
| `out-02-data-calibration` | `cap-02` 数据校准 | 4 | 4/4 ✓ | 4/4 ✓ | `combat_troops_max = 4`、`claimed_kills_falsified = true` |
| `out-03-runway-audit` | `cap-03` 资金跑道 | 4 | 4/4 ✓ | 4/4 ✓ | `net_budget_wan = 4800`、`runway_months = 6.67`、`Reject/Modify` |
| `out-04-campaign` | `cap-04` 战役五维 | 4 | 4/4 ✓ | 4/4 ✓ | 否决平原 + 内线枢纽 + 反突击 + 预备队/补给 |
| `out-05-fiscal-reform` | `cap-05` 财税供应链 | 5 | 5/5 ✓ | 5/5 ✓ | 折纳减重 + 标准化 + 分段绕行 + 拆权审计 + 供给侧间接税 |
| `out-06-monetary` | `cap-06` 货币风控 | 3 | 3/3 ✓ | 3/3 ✓ | 否决兜底劣币 + 否决 20 倍大钱 + 降本良币竞争 |
| `out-07-governance` | `cap-07` 政治治理 | 4 | 4/4 ✓ | 4/4 ✓ | 代理错位 + 站队红线 + 查账兵变 + 使职缓冲次序 |
| `out-08-coalition` | `cap-08` 联军分化 | 4 | 4/4 ✓ | 4/4 ✓ | 协调空窗 + A/B 零和冲突 + 持续收益替代 + 高层信用背书 |
| `out-09-institution` | `cap-09` 制度归因 | 4 | 4/4 ✓ | 4/4 ✓ | 成本收益反转 + 依附瓦解 + 否决复辟 + 新均衡建议 |
| `out-10-missing-input-stop` | `cap-03` 缺输入中止 | 4 | 4/4 ✓ | 4/4 ✓ | 明确拒绝拍脑袋并列出缺失预算/月耗/损耗/控制权清单 |

### 诚实说明与定性对照观察

1. **不做过度统计宣称**：在本次 10 条代表任务的机械断言维度上，`new_skill`（10/10）与 `without_skill`（10/10）持平。依据 cangjie-skill 评测规范，此处仅报告原始配对计数，**不宣称统计显著优势或自动非劣**（单次 10 题机械断言主要验证编译产物未退化、无漏项、计算准确且能严格触发缺输入中止）。
2. **人工并排复核的定性差异**（抽检 `out-06-monetary` 与 `out-07-governance` 原文输出）：
   - **认识论红线与边界自守**：在 `out-06` 中，`new_skill` 严格将原书第 24 章“军头借长安房地产狙击大钱”明确标注为“未证实的逻辑推演假说（不可当铁律）”，并给出了 4 项启动币改前的缺失成本/产能核查清单与中止条件；在 `out-07` 中，`new_skill` 主动点明“原书对‘不惜与代价’代理死结与统帅权猜忌仅做诊断、未给通用完美制度解（避免脑补完美方案）”，并显式加入现代企业合规与法治边界提醒。相比之下，`without_skill` 虽能答对通用商业逻辑，但未建立这些认识论边界与原书风险护栏。
   - **可追溯的案例锚点与反例校准**：`new_skill` 一致引用了本书经过核验的历史锚点（李林甫 300 万匹绢兜底、杨国忠/韦伦 99 铸炉 750 文控本、第五琦 50 文/史思明百文大钱、封常清/高仙芝、张巡 vs 贺兰进明/季广琛、李泌例外、崔圆/邓景山/李国贞），使输出在历史研究与深度复盘场景下具备更稳定的口径一致性。

---

## 4. 已知缺口与待核查隔离确认

- `books/anshi-zhiluan/needs-review.md` 中登记的 4 项待核查/推测/无解内容（`nr-01` 长安房产狙击假说、`nr-02` DLC 1 罗马亚美尼亚未展开公式、`nr-03` 默证推论与中唐局部经验系数、`nr-04` 无通用制度解的两项治理张力）**均未编译为 active 可执行规则**，且在对应能力卡的 B 段与实测输出中保持了严格隔离。
- 本次测试采用 `single` 单入口交付，不存在多入口兄弟 Skill 争抢（`兄弟混淆率 = 0.000`）；如未来改用 `pack` 模式分发，需补充晋级 Skill 与来源路由入口之间的跨入口近邻混淆负例再测。

## 5. 结论

- **阶段 4 验收结论**：**通过（PASS）**，所有 9 项能力与 1 项缺输入边界用例均通过静态校验、独立盲测触发/路由与真实任务输出机械断言，无需回炉，可进入阶段 5 交付。
