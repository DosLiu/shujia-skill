<!-- 由 tools/bookshelf/build.py 生成。正文改 story.md，逐书提问改 questions.json。 -->

<p align="center"><picture><source media="(max-width: 600px)" srcset="assets/readme/mobile.svg"><img src="assets/shujia-cover.svg" alt="书架 · shujia-skill ｜ 带个问题来，借个办法走。" width="100%" align="middle"></picture><br><a href="#第-21-把椅子"><picture><source media="(max-width: 600px)" srcset="assets/readme/tab-01-small.svg"><img src="assets/readme/tab-01.svg" alt="试读一页" width="25%" align="middle"></picture></a><a href="#把书架交给-ai-助手"><picture><source media="(max-width: 600px)" srcset="assets/readme/tab-02-small.svg"><img src="assets/readme/tab-02.svg" alt="快速上手" width="25%" align="middle"></picture></a><a href="#一间书店的二十九个问题"><picture><source media="(max-width: 600px)" srcset="assets/readme/tab-03-small.svg"><img src="assets/readme/tab-03.svg" alt="按题找书" width="25%" align="middle"></picture></a><a href="#翻到卡片背面"><picture><source media="(max-width: 600px)" srcset="assets/readme/tab-04-small.svg"><img src="assets/readme/tab-04.svg" alt="查阅出处" width="25%" align="middle"></picture></a></p>

**书架**把 **29 本书**里的方法蒸馏成 **586 张能力卡**。一本书，一个 Skill。自己用，或交给 AI 助手。

## <img src="assets/readme/chapter-01.svg" width="46" alt="" align="middle">第 21 把椅子

你和朋友合开了一家书店。店里有 20 把椅子，周六的读书会连续两场满座。

散场后，朋友发来两张合照和一条购物链接。

<picture><source media="(max-width: 600px)" srcset="assets/readme/order-small.svg"><img src="assets/readme/order.svg" alt="折叠椅，20 把包邮。下单吗？" width="100%" align="middle"></picture>

你翻开[《学会提问》][assumption]，试着找个反例。假如每周正好有 20 个人想来，合照也会一模一样。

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

## <img src="assets/readme/chapter-02.svg" width="46" alt="" align="middle">把书架交给 AI 助手

自己读，直接翻到[书目](#一间书店的二十九个问题)。想让助手试试上面这道题，先用 Git 取回方法、索引和评测，跳过原书 PDF。

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/DosLiu/shujia-skill.git
cd shujia-skill
git sparse-checkout set --no-cone '/*' '!*.pdf'
```

用能读取本地文件的 AI 助手打开 `shujia-skill` 目录，发给它这段话。

```text
先读 yinbaodian/SKILL.md，按任务选一张能力卡，告诉我选了哪张。

书店读书会已报满 20 人，还有 20 人候补。场地每次能用 90 分钟，
开场和讨论共 30 分钟。我们答应每个人都有 3 分钟朗读。
合伙人想再买 20 把椅子，下一场就让 40 人一起参加。

算算一场能接待几人。保留原来的承诺，写一条我能发给合伙人的回复。
```

<details>
<summary><strong>手头有个问题，想让助手自己挑书？</strong></summary>

把提示词的第一行换成下面这句，再写你自己的难题。

> 先读 [`index.json`][index]，根据我的问题挑一本书。检查 `nonTriggers` 列出的例外，再打开 `files` 指向的 `SKILL.md`，按表选卡。没有合适的书就直说。

单独取用一本书时，把 `SKILL.md` 和同级的 `references/` 一起保留。比如《借势》和《主角》各有自己的入口，分别放在 `jinqiangdashu/jieshi/` 和 `jinqiangdashu/zhujue/`。

</details>

## <img src="assets/readme/chapter-03.svg" width="46" alt="" align="middle">一间书店的二十九个问题

点**书名**看整本书的用法，点**问题**直接翻到那张卡。

| 书目 | 今天碰上的事 |
| :--- | :--- |
| [<img src="assets/readme/cloth-01.svg" width="25" align="middle" alt="">定位](dingwei/SKILL.md)　<sub>21&nbsp;张</sub> | 隔壁开了大书城。[读者为什么还愿意拐进这条巷子？](dingwei/references/capabilities/find-a-defensible-gap.md) |
| [<img src="assets/readme/cloth-02.svg" width="25" align="middle" alt="">借势](jinqiangdashu/jieshi/SKILL.md)　<sub>38&nbsp;张</sub> | 门口有张闲桌子。[怎么让街坊下回还想来坐坐？](jinqiangdashu/jieshi/references/capabilities/community-shop-revisit.md) |
| [<img src="assets/readme/cloth-03.svg" width="25" align="middle" alt="">一个广告人的自白](guanggaorendezibai/SKILL.md)　<sub>19&nbsp;张</sub> | 夜里十一点才打烊。[橱窗上写什么，能让晚下班的人停步？](guanggaorendezibai/references/capabilities/write-headline-and-body-copy.md) |
| [<img src="assets/readme/cloth-04.svg" width="25" align="middle" alt="">一切从广告开始](yiqiecongguanggaokaishi/SKILL.md)　<sub>19&nbsp;张</sub> | 两家咖啡馆都在发书券。[哪家的券带来了订单？](yiqiecongguanggaokaishi/references/capabilities/response-tracking.md) |
| [<img src="assets/readme/cloth-05.svg" width="25" align="middle" alt="">学会提问](xuehuitiwen/SKILL.md)　<sub>19&nbsp;张</sub> | 换海报那周赶上暑假。[报名翻倍，该算谁的功劳？](xuehuitiwen/references/capabilities/compare-rival-causes.md) |
| [<img src="assets/readme/cloth-06.svg" width="25" align="middle" alt="">引爆点](yinbaodian/SKILL.md)　<sub>17&nbsp;张</sub> | 读书会场场满座。[第一场的读者，后来回来了多少？](yinbaodian/references/capabilities/split-uptake-retention.md) |
| [<img src="assets/readme/cloth-07.svg" width="25" align="middle" alt="">影响力](yingxiangli/SKILL.md)　<sub>27&nbsp;张</sub> | 周六确实只剩两席。[怎么说清楚，又不催人？](yingxiangli/references/capabilities/present-real-scarcity.md) |
| [<img src="assets/readme/cloth-08.svg" width="25" align="middle" alt="">主角](jinqiangdashu/zhujue/SKILL.md)　<sub>26&nbsp;张</sub> | 店员把最后一本书留给了自己。[这件小事怎么拍？](jinqiangdashu/zhujue/references/capabilities/everyday-story-angle.md) |
| [<img src="assets/readme/cloth-09.svg" width="25" align="middle" alt="">镜头的语法](jingtoudeyufa/SKILL.md)　<sub>25&nbsp;张</sub> | 从中景切到手的特写。[翻书的动作怎么接得上？](jingtoudeyufa/references/capabilities/match-action-overlap.md) |
| [<img src="assets/readme/cloth-10.svg" width="25" align="middle" alt="">我的奋斗](wodefendou/SKILL.md)　<sub>7&nbsp;张（批判研读）</sub> | 历史读书会上，三份旧报转载同一篇稿。[算几条证据？](wodefendou/references/capabilities/read-propaganda-critically.md) |
| [<img src="assets/readme/cloth-11.svg" width="25" align="middle" alt="">潜意识](qianyishi/SKILL.md)　<sub>16&nbsp;张</sub> | 明晚头一回主持。[今晚能找朋友试讲哪一小段？](qianyishi/references/capabilities/rehearse-low-risk-fears.md) |
| [<img src="assets/readme/cloth-12.svg" width="25" align="middle" alt="">第一性原理](diyixingyuanli/SKILL.md)　<sub>12&nbsp;张</sub> | 借书得交押金。[这条老规矩背后藏着什么假设？](diyixingyuanli/references/capabilities/trace-assumptions.md) |
| [<img src="assets/readme/cloth-13.svg" width="25" align="middle" alt="">博弈论与经济行为](boyilun/SKILL.md)　<sub>20&nbsp;张</sub> | 三位股东各有 4、3、2 票，过半通过。[谁能联手拍板？](boyilun/references/capabilities/analyze-voting.md) |
| [<img src="assets/readme/cloth-14.svg" width="25" align="middle" alt="">潜意识之门](qianyishizhimen/SKILL.md)　<sub>22&nbsp;张</sub> | 舍不得停掉夜读，又想早点回家。[怎么兼顾？](qianyishizhimen/references/capabilities/reconcile-complementary-poles.md) |
| [<img src="assets/readme/cloth-01.svg" width="25" align="middle" alt="">启示录](qishilu/SKILL.md)　<sub>41&nbsp;张</sub> | 店员想给读书会加一个自动候补功能。[开工前，先弄清哪四件事？](qishilu/references/capabilities/opportunity-assessment.md) |
| [<img src="assets/readme/cloth-02.svg" width="25" align="middle" alt="">增长黑客](zengzhangheike/SKILL.md)　<sub>25&nbsp;张</sub> | 老读者转发了读书会邀请。[每一百位读者，带来了多少位新到场的朋友？](zengzhangheike/references/capabilities/referral-loop.md) |
| [<img src="assets/readme/cloth-03.svg" width="25" align="middle" alt="">流量池](liuliangchi/SKILL.md)　<sub>23&nbsp;张</sub> | 书店给读书会投了一周广告。[平台的点击数和店里的付费报名对不上，先查哪一段？](liuliangchi/references/capabilities/ad-funnel-audit.md) |
| [<img src="assets/readme/cloth-04.svg" width="25" align="middle" alt="">黑天鹅](heitiane/SKILL.md)　<sub>12&nbsp;张</sub> | 书店为读书会准备了两套报名方案。[如果两套方案共用的平台停了，书店还能接多少报名？](heitiane/references/capabilities/stress-dependencies.md) |
| [<img src="assets/readme/cloth-05.svg" width="25" align="middle" alt="">国家为什么会破产](guojiaweishenmehuipochan/SKILL.md)　<sub>23&nbsp;张</sub> | 一张国债按时付了息，持有人随后把钱换成美元。[这笔回报还剩多少？](guojiaweishenmehuipochan/references/capabilities/bond-purchasing-power.md) |
| [<img src="assets/readme/cloth-06.svg" width="25" align="middle" alt="">真需求](zhenxuqiu/SKILL.md)　<sub>26&nbsp;张</sub> | 读者都说书店的早餐读书会不错，下周却没人再报名。[他们原本会在什么时刻选择来？](zhenxuqiu/references/capabilities/scenario-fit.md) |
| [<img src="assets/readme/cloth-07.svg" width="25" align="middle" alt="">因为独特](yinweidute/SKILL.md)　<sub>16&nbsp;张</sub> | 卖得最好的代理公仔，在新店却没有上架许可。[签下新店租约前，怎样核清风险并试出备选？](yinweidute/references/capabilities/manage-rights-dependence.md) |
| [<img src="assets/readme/cloth-08.svg" width="25" align="middle" alt="">大道](dadao/SKILL.md)　<sub>29&nbsp;张</sub> | 朋友想接手一间老书店，卖家拿去年的利润来解释报价。[买下整间店前，怎样弄清以后能留给店主多少钱？](dadao/references/capabilities/owner-thesis.md) |
| [<img src="assets/readme/cloth-09.svg" width="25" align="middle" alt="">源代码](yuandaima/SKILL.md)　<sub>13&nbsp;张</sub> | 书店给自提书架换了标签机。[样张在电脑上能打，到柜台前还要过哪几关？](yuandaima/references/capabilities/simulate-and-verify.md) |
| [<img src="assets/readme/cloth-10.svg" width="25" align="middle" alt="">智能简史](zhinengjianshi/SKILL.md)　<sub>13&nbsp;张</sub> | 取书点改了，书店的问答助手却照着旧例回答。[怎样用两条新问题查清它有没有跟上规则？](zhinengjianshi/references/capabilities/test-ai-capability.md) |
| [<img src="assets/readme/cloth-11.svg" width="25" align="middle" alt="">哈萨比斯：谷歌AI之脑](hasabisigugeAIzhinao/SKILL.md)　<sub>14&nbsp;张</sub> | [怎样把长期难题排成可检验的里程碑？](hasabisigugeAIzhinao/references/capabilities/plan-research-milestones.md) |
| [<img src="assets/readme/cloth-12.svg" width="25" align="middle" alt="">马斯克原理](makesiyuanli/SKILL.md)　<sub>20&nbsp;张</sub> | [怎样用总效用比较候选项目？](makesiyuanli/references/capabilities/compare-benefit.md) |
| [<img src="assets/readme/cloth-13.svg" width="25" align="middle" alt="">深度工作](shendugongzuo/SKILL.md)　<sub>25&nbsp;张</sub> | [怎样判断任务的深度与响应方式？](shendugongzuo/references/capabilities/assess-role-and-response.md) |
| [<img src="assets/readme/cloth-14.svg" width="25" align="middle" alt="">邓小平时代](dengxiaopingshidai/SKILL.md)　<sub>9&nbsp;张</sub> | [怎样核查冲突证据？](dengxiaopingshidai/references/capabilities/check-evidence.md) |
| [<img src="assets/readme/cloth-01.svg" width="25" align="middle" alt="">安史之乱](anshizhiluan/SKILL.md)　<sub>9&nbsp;张</sub> | [怎样拆解战时宣传与历史叙事神话？](anshizhiluan/references/capabilities/propaganda-myth-debunking.md) |

《潜意识》和《潜意识之门》的练习限于自愿的日常反思。《我的奋斗》仅供历史批判研读、史料校勘与宣传识读。

## <img src="assets/readme/chapter-04.svg" width="46" alt="" align="middle">翻到卡片背面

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

<img src="assets/readme/end.svg" width="100%" alt="">

<p align="center">
  <em>「周日我能来。要自己带椅子吗？」</em><br>
  <sub>—— 第 21 位读者</sub>
</p>

<p align="center"><sub><a href="docs/index.html">离线试读版</a>（下载后用浏览器打开）　·　<a href="tools/bookshelf/README.md">新书上架指南</a></sub></p>

[index]: index.json
[assumption]: xuehuitiwen/references/capabilities/test-descriptive-assumptions.md
[capacity]: yinbaodian/references/capabilities/protect-scaling-promises.md
[questions]: xuehuitiwen/SKILL.md
[overview]: xuehuitiwen/references/overview.md
[digest]: xuehuitiwen/DIGEST.md
[glossary]: xuehuitiwen/references/glossary.md
[cheat]: xuehuitiwen/references/cheatsheet.md
[cards]: xuehuitiwen/references/capability-index.md
[tests]: xuehuitiwen/test-prompts.json
[results]: xuehuitiwen/test-results.md
[audit]: xuehuitiwen/coverage-audit.md
[pending]: xuehuitiwen/needs-review.md
