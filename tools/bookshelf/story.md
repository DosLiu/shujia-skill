# ![书架 · shujia-skill ｜ 带个问题来，借个办法走。](assets/shujia-cover.svg)

<p align="center">
  <a href="#第-21-把椅子">试读一页</a>　·　<a href="#把书架交给-ai-助手">快速上手</a>　·　<a href="#一间书店的{{number}}个问题">按问题找书</a>　·　<a href="#翻到卡片背面">查出处</a>
</p>

**书架**把 [{{books}} 本书][index] 里的方法蒸馏成 **{{cards}} 张能力卡**。一本书，一个独立的 Skill。碰上难题，你可以自己翻卡，也可以让 AI 助手照着卡上的步骤做一遍。

## 第 21 把椅子

你和朋友合开了一家书店。店里有 20 把椅子，周六的读书会连续两场满座。

散场后，朋友发来两张大合照，外加一条购物链接。

> **折叠椅，20 把包邮。下单吗？**

你照着[《学会提问》的方法][assumption]，试着找个反例。假如每周恰好只有 20 个人想来，拍出来的合照也会一模一样。

**「有没有人想来，没报上名？」** 你问。

<details>
<summary><strong>点开朋友发来的候补名单</strong></summary>

下周六，20 人报名成功，另有 20 人候补。

再翻《引爆点》，这次要核对的是[人多一倍，原来的承诺还能不能兑现][capacity]。你找到了报名页上的一行小字。

> 每个人都有 3 分钟，读一段自己喜欢的文字。

场地每次能用 90 分钟。开场和讨论占 30 分钟，留给朗读的只有 60 分钟。

| 到场人数 | 朗读 | 全场用时 |
| ---: | ---: | ---: |
| 20 人 | 60 分钟 | 90 分钟 |
| 40 人 | 120 分钟 | 150 分钟 |

**购物车里还缺一个小时。**

你按住语音键，回了一句「椅子先别买。问问候补的朋友，周日再开一场，有几位能来？」

</details>

## 把书架交给 AI 助手

自己读，直接点[书目](#一间书店的{{number}}个问题)就行。想让助手试做上面的例子，可以用 Git 取回全部方法、索引和评测，跳过原书 PDF。

```sh
git clone --depth 1 --filter=blob:none --sparse {{repo}}.git
cd shujia-skill
git sparse-checkout set --no-cone '/*' '!*.pdf'
```

用能读取本地文件的 AI 助手打开 `shujia-skill` 目录，发给它这段话。

```text
先读 {{path:yinbaodian}}/SKILL.md，按任务选一张能力卡，告诉我选了哪张。

书店读书会已报满 20 人，还有 20 人候补。场地每次能用 90 分钟，
开场和讨论共 30 分钟。我们答应每个人都有 3 分钟朗读。
合伙人想再买 20 把椅子，下一场就让 40 人一起参加。

算算一场能接待几人。保留原来的承诺，写一条我能发给合伙人的回复。
```

**想不起书名也行。** 把第一行换成下面这句，再写你自己的难题。

> 先读 [`index.json`][index]，根据我的问题挑一本书。检查 `nonTriggers` 列出的例外，再打开 `files` 指向的 `SKILL.md`，按表选卡。没有合适的书就直说。

单独取用一本书时，把 `SKILL.md` 和同级的 `references/` 一起保留。比如《借势》和《主角》各有自己的入口，分别放在 `{{path:jieshi}}/` 和 `{{path:zhujue}}/`。

## 一间书店的{{number}}个问题

点**问题**看卡片，点**书名**看整本书的用法。

| 今天碰上的事 | 翻哪本书 | 卡片数 |
| --- | --- | ---: |
{{catalog}}

《潜意识》和《潜意识之门》的练习限于自愿的日常反思。《我的奋斗》仅供历史批判研读、史料校勘与宣传识读。

## 翻到卡片背面

开头的书店是虚构的。沿着[第一张卡][assumption]翻回《学会提问》第 11 版第 6 章，你会看到一个关于汽车的问题。去年的车很可靠，换了年款还能照样推断吗？

每张卡都有六个部分。赶时间可以先读 `E` 和 `B`，想追到书里就从 `R` 开始。

| 想知道什么 | 从哪里读 |
| --- | --- |
| 书里怎么说，怎样理解？ | `R` 原书依据 → `I` 方法解释 |
| 原来用在哪儿，我这次能用吗？ | `A1` 示例 → `A2` 适用场景 |
| 现在怎么做，什么情况下该停？ | `E` 执行步骤 → `B` 适用边界 |

<details>
<summary><strong>顺着《学会提问》查到原书、测试题和评测记录</strong></summary>

- **读书**　看[全书导读][overview]或[精华与应用][digest]，遇到生词查[术语与反例][glossary]。
- **做事**　从[一句话速查][cheat]挑方法，或在[完整索引][cards]里按问题找卡。助手从 [`SKILL.md`][questions] 进入，通常先读一张，任务明确跨领域时最多读两张。
- **查证**　看[覆盖审计][audit]和[待核查项][pending]，分清哪些方法已做成卡，哪些说法还缺材料。
- **看效果**　对照[测试题][tests]和[评测记录][results]。在《学会提问》的 38 道合成题中，用卡组和对照组都交齐了答案，匿名评审分别通过了 38 份和 34 份。这个结果只描述这批题。

各书附带的精华、审计和待核查材料略有不同。

</details>

---

<p align="center">
  <em>「周日我能来。要自己带椅子吗？」</em><br>
  <sub>—— 第 21 位读者</sub>
</p>

<p align="center"><sub><a href="docs/index.html">离线试读版</a>（下载后用浏览器打开）　·　<a href="tools/bookshelf/README.md">新书上架指南</a></sub></p>

[index]: index.json
[assumption]: {{path:xuehuitiwen}}/references/capabilities/test-descriptive-assumptions.md
[capacity]: {{path:yinbaodian}}/references/capabilities/protect-scaling-promises.md
[questions]: {{path:xuehuitiwen}}/SKILL.md
[overview]: {{path:xuehuitiwen}}/references/overview.md
[digest]: {{path:xuehuitiwen}}/DIGEST.md
[glossary]: {{path:xuehuitiwen}}/references/glossary.md
[cheat]: {{path:xuehuitiwen}}/references/cheatsheet.md
[cards]: {{path:xuehuitiwen}}/references/capability-index.md
[tests]: {{path:xuehuitiwen}}/test-prompts.json
[results]: {{path:xuehuitiwen}}/test-results.md
[audit]: {{path:xuehuitiwen}}/coverage-audit.md
[pending]: {{path:xuehuitiwen}}/needs-review.md
