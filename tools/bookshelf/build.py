"""Build the GitHub README, cover and standalone preview from the book index."""

import argparse
import json
import re
from dataclasses import dataclass
from html import escape
from pathlib import Path
from urllib.parse import quote, unquote

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt

import cover
import printwork


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MARKDOWN = MarkdownIt("commonmark", {"html": True}).enable("table")


@dataclass(frozen=True)
class Book:
    title: str
    skill: str
    count: int
    scene: str
    question: str
    target: str
    note: str


def text(path):
    return path.read_text(encoding="utf-8-sig")


def local_file(root, name):
    path = root / name
    if not path.resolve().is_relative_to(root.resolve()) or not path.is_file():
        raise ValueError(f"文件不存在或路径越界：{name}")
    return path


def load_books(root, index, questions):
    """Preserve the editorial order, then append new entries in index order."""
    entries = {b["bookId"]: b for b in index["books"]}
    if not entries or len(entries) != len(index["books"]):
        raise ValueError("index.json 中的 books 为空或 bookId 重复")
    result = {}
    seen = set()
    for key in dict.fromkeys([*questions, *entries]):
        if key not in entries:
            continue
        entry = entries[key]
        title = entry["title"].strip()
        skill = next((p for p in entry["files"] if p.endswith("/SKILL.md")), "")
        if not title or not skill or skill in seen or Path(skill).is_absolute() or ".." in Path(skill).parts:
            raise ValueError(f"{key} 缺少书名或 SKILL.md 路径无效、重复")
        seen.add(skill)
        source = local_file(root, skill)
        folder = source.parent / "references/capabilities"
        cards = {p.stem: p for p in sorted(folder.glob("*.md")) if p.is_file()}
        if not cards and entry.get("capabilityCount", 0):
            raise ValueError(f"{key} 没有找到已登记的能力卡，请检查是否完整检出该书")
        entry["capabilityCount"] = len(cards)
        custom = questions.get(key, {})
        target = cards.get(custom.get("card"))
        if target:
            scene, question = custom.get("scene", ""), custom["question"]
        elif cards:
            if custom:
                print(f"::warning::{key} 的示例卡已移除，暂用自动选卡，请检查 questions.json")
            # Prefer the first card in the book's own routing table.
            names = re.findall(r"references/capabilities/([\w.-]+)\.md", text(source))
            target = next((cards[n] for n in names if n in cards), next(iter(cards.values())))
            heading = re.search(r"^#\s+(.+)$", text(target), re.M)
            topic = heading[1].strip() if heading else target.stem
            scene = ""
            question = topic if topic.endswith(("？", "?")) else f"怎样{topic}？"
        else:
            target = source
            scene, question = "", f"《{title}》能帮我解决哪些问题？"
        result[key] = Book(title, skill, len(cards), scene, question,
                           target.relative_to(root).as_posix(), custom.get("note", ""))
    index["totalBooks"] = len(result)
    return result


def cell(value):
    """Keep names and questions literal inside a Markdown table."""
    return re.sub(r"([\\|\[\]*_~\x60])", r"\\\1", escape(" ".join(value.split())))


def row(book, icon=""):
    question = f"{cell(book.scene)}[{cell(book.question)}]({quote(book.target)})"
    note = f"（{cell(book.note)}）" if book.note else ""
    if icon:
        title = f"[{icon}{cell(book.title)}]({quote(book.skill)})"
        return f"| {title}　<sub>{book.count}&nbsp;张{note}</sub> | {question} |"
    title = f"[《{cell(book.title)}》]({quote(book.skill)})"
    return f"| {question} | {title}{note} | {book.count} |"


def catalog(books, github):
    if github:
        header = "| 书目 | 今天碰上的事 |\n| :--- | :--- |"
        rows = [row(b, printwork.book_icon(i)) for i, b in enumerate(books)]
    else:
        header = "| 今天碰上的事 | 翻哪本书 | 卡片数 |\n| --- | --- | ---: |"
        rows = [row(b) for b in books]
    return "\n".join([header, *rows])


def number(n):
    digits = "零一二三四五六七八九"
    if n < 10:
        return digits[n]
    if n >= 100:
        return str(n)
    tens, units = divmod(n, 10)
    return (digits[tens] if tens > 1 else "") + "十" + (digits[units] if units else "")


def render_readme(books, total, repo, *, github=False):
    fields = {
        "repo": repo, "books": str(len(books)), "number": number(len(books)),
        "cards": str(total), "catalog": catalog(books.values(), github),
    }
    for key, book in books.items():
        fields["path:" + key] = book.skill.removesuffix("/SKILL.md")
    story = text(HERE / "story.md")
    body = re.sub(r"\{\{([^{}]+)\}\}", lambda m: fields[m[1]], story)
    return "<!-- 由 tools/bookshelf/build.py 生成。正文改 story.md，逐书提问改 questions.json。 -->\n\n" + body


def preview(root, readme, books, repo, base):
    doc = BeautifulSoup(MARKDOWN.render(readme), "html.parser")
    doc.h1.decompose()  # The interactive shelf replaces the cover image.
    nav = doc.find("p", align="center").extract()
    intro = doc.find("p").extract()
    links = "".join(
        f'<a href="{a["href"]}"><small>{i:02d}</small>{a.get_text()}</a>'
        for i, a in enumerate(nav.select("a"), 1)
    )
    for i, h in enumerate(doc.select("h2"), 1):
        h["id"] = h.get_text().strip().lower().replace(" ", "-")
        h["data-num"] = f"{i:02d}"
    for a in nav.select("a") + intro.select("a") + doc.select("a"):
        href = a["href"]
        if href.startswith("#"):
            if not doc.find(id=unquote(href[1:])):
                raise ValueError(f"页内链接失效：{href}")
        elif href == "docs/index.html":
            continue
        elif not href.startswith(("https://", "http://")):
            local_file(root, unquote(href))
            a["href"] = base + href
            a["target"] = "_blank"
            a["rel"] = "noopener"
    # The GitHub footer points to this HTML file, so leave it out here.
    doc.select_one('a[href="docs/index.html"]').find_parent("p").decompose()
    for table in doc.select("table"):
        if table.find("a", href=lambda url: url and url.endswith("/SKILL.md")):
            table["class"] = "catalog"
        elif table.find_parent("details"):
            table["class"] = "minutes"
    if len(doc.select("table.catalog tbody tr")) != len(books):
        raise ValueError("书目行数与索引不一致")
    for pre in doc.select("pre"):
        wrapper = doc.new_tag("div", attrs={"class": "snippet"})
        pre.wrap(wrapper)
        label = "Git" if "language-sh" in pre.code.get("class", []) else "提示词"
        button = doc.new_tag("button", type="button", attrs={"aria-label": "复制" + label})
        button.string = "复制"
        bar = doc.new_tag("div", attrs={"class": "bar"})
        bar.extend([label, button])
        wrapper.insert(0, bar)
    doc.select_one('p[align="center"]')["class"] = "signoff"
    fields = {
        "BOOKS": cover.interactive(books, base), "NAV": links, "INTRO": str(intro),
        "BODY": str(doc), "REPO": repo, "OWNER": repo.split("/")[-2],
    }
    return re.sub(r"%%([A-Z]+)%%", lambda m: fields[m[1]], text(HERE / "page.html"))


def generate(root):
    index = json.loads(text(root / "index.json"))
    original = json.dumps(index)
    name = index["repository"]
    if not re.fullmatch(r"[\w.-]+/[\w.-]+", name):
        raise ValueError("请检查 index.json 的 repository 字段")
    repo = "https://github.com/" + name
    base = repo + "/blob/" + quote(index["branch"]) + "/"
    books = load_books(root, index, json.loads(text(HERE / "questions.json")))
    total = sum(b.count for b in books.values())
    readme = render_readme(books, total, repo)
    ordered = list(books.values())
    files = {
        "assets/shujia-cover.svg": cover.cover(ordered, total, name.split("/")[0]),
        "assets/readme/mobile.svg": cover.narrow_cover(ordered, total, name.split("/")[0]),
        "docs/index.html": preview(root, readme, ordered, repo, base),
        **printwork.edition(render_readme(books, total, repo, github=True)),
    }
    if json.dumps(index) != original:
        files["index.json"] = json.dumps(index, ensure_ascii=False, indent=2) + "\n"
    print(f"{len(books)} 本书，{total} 张能力卡")
    return files


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只检查差异，不写入")
    args = parser.parse_args()
    changed = []
    for name, content in generate(ROOT).items():
        path = ROOT / name
        if path.is_file() and text(path) == content:
            continue
        changed.append(name)
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")
    if changed:
        print("需更新：" if args.check else "已更新：", ", ".join(changed))
    else:
        print("书架已是最新。")
    return int(args.check and bool(changed))


if __name__ == "__main__":
    raise SystemExit(main())
