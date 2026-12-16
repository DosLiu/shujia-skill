# 新书上架指南

[回到书架](../../README.md) · [书目索引](../../index.json) · [查看自动更新记录](https://github.com/DosLiu/shujia-skill/actions/workflows/bookshelf.yml)

## 上架一本书

1. 按现有结构放好新书的 `SKILL.md` 和 `references/`。每张能力卡放在同一本书的 `references/capabilities/` 下，扩展名用 `.md`。
2. 在根目录 [`index.json`](../../index.json) 的 `books` 数组末尾添加一条记录。复制相近的书目条目，换成新书的资料。保持 `bookId` 唯一，`title` 填书名，`files` 数组里写从仓库根目录出发的入口路径，例如 `["zuozhe/shuming/SKILL.md"]`。别名、适用场景和排除条件供助手选书使用。
3. 把书和索引一起推到 `main`。工作流按实际文件核算 `totalBooks` 和各书的 `capabilityCount`，同步首页、封面和离线试读版。没有差异时不会多一次提交。下次在本地继续工作前，先拉取机器人的提交。

只改已有书的卡片时，照常推送即可。书目以 `index.json` 为准，尚未登记的草稿目录不会上架。修改书籍目录时，保留原有 `bookId` 并更新 `files` 和 `optionalFiles` 里的路径。

## 给新书留一道问题

没写专属问题时，脚本优先选 `SKILL.md` 路由表里第一张存在的卡，用它的标题来提问。没有路由时按文件名选第一张。一本书确实没有卡片时，链接直接指向书的入口。

想把问题写得更像书店里的事，可以在 [questions.json](questions.json) 里用 `bookId` 作为键，添加一条记录。例如《定位》的这条记录。

```json
{
  "dingwei": {
    "scene": "隔壁开了大书城。",
    "question": "读者为什么还愿意拐进这条巷子？",
    "card": "find-a-defensible-gap"
  }
}
```

`card` 填能力卡文件名，去掉 `.md`。如果这张卡以后被删掉，脚本会在工作流里提示，并改用自动选卡。可选的 `note` 用作书名旁的短注，例如「批判研读」。

书目先按 `questions.json` 的顺序排手写问题，再按索引顺序排其余书。电脑和手机封面都展示书目末尾最多 14 本，完整目录始终保留。目录里的小书标自动沿用书脊的配色，上架时无需另画图。用浏览器打开 [离线试读版](../../docs/index.html)，书多时可点「换一层」看其余书脊。

## 改文字、排版和封面

| 想改什么 | 编辑哪个文件 |
| --- | --- |
| 开篇故事、使用示例、正文及评测说明 | [story.md](story.md) |
| 逐本提问与书目顺序 | [questions.json](questions.json) |
| 书脊、配色和两种宽度的封面 | [cover.py](cover.py) |
| GitHub 的导航、章节书签、采购单和书标 | [printwork.py](printwork.py) |
| 试读版的样式与交互 | [page.html](page.html) |

首页和试读版共用同一份正文。在 `story.md` 里改章节名时，记得同步顶部导航和文内跳转。GitHub 版会把开篇第一条粗体引文排成采购单，试读版保留文字引文。

`README.md`、`assets/shujia-cover.svg`、`assets/readme/` 和 `docs/index.html` 是生成结果，直接修改会在下次构建时被覆盖。故事引用的书或卡片改名时，也要更新对应的正文和文末引用。生成器会核对这些链接，路径缺失时会停止发布。

## 可选的本地检查

在仓库根目录用 Python 3.13 运行以下命令。日常上架也可以直接交给 GitHub Actions。

```sh
python -m pip install --require-hashes --only-binary=:all: -r tools/bookshelf/requirements.txt
python -m unittest discover -s tools/bookshelf -v
python tools/bookshelf/build.py
python tools/bookshelf/build.py --check
```

`--check` 只比较内容。需要重跑时，在 [Actions](https://github.com/DosLiu/shujia-skill/actions/workflows/bookshelf.yml) 里选择 `Run workflow`，分支选 `main`。
