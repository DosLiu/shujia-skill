import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

from bs4 import BeautifulSoup

import build
import cover


class BookshelfTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / "author" / "story"
        self.cards = self.folder / "references" / "capabilities"
        self.cards.mkdir(parents=True)
        (self.folder / "SKILL.md").write_text(
            "references/capabilities/last.md\nreferences/capabilities/first.md", encoding="utf-8"
        )
        (self.cards / "first.md").write_text("# 提出问题", encoding="utf-8")
        (self.cards / "last.md").write_text("# 核对证据", encoding="utf-8")
        self.entry = {
            "bookId": "story", "title": "书店手记", "files": ["author/story/SKILL.md"],
            "capabilityCount": 999, "aliases": ["手记"],
        }
        self.index = {"books": [self.entry], "totalBooks": 999}

    def test_nested_book_uses_routing_order_and_actual_counts(self):
        book = build.load_books(self.root, self.index, {})["story"]
        self.assertEqual(self.index["totalBooks"], 1)
        self.assertEqual(self.entry["capabilityCount"], 2)
        self.assertEqual(self.entry["aliases"], ["手记"])
        self.assertEqual(book.question, "怎样核对证据？")
        self.assertTrue(book.target.endswith("/last.md"))
        (self.cards / "extra.md").write_text("# 复盘", encoding="utf-8")
        self.assertEqual(build.load_books(self.root, self.index, {})["story"].count, 3)

    def test_editors_choice_survives_a_move_and_falls_back_after_removal(self):
        custom = {"story": {"scene": "散场了。", "question": "谁还在？", "card": "first"}}
        self.folder.rename(self.root / "moved")
        self.entry["files"] = ["moved/SKILL.md"]
        book = build.load_books(self.root, self.index, custom)["story"]
        self.assertEqual(book.target, "moved/references/capabilities/first.md")
        self.assertEqual(book.question, "谁还在？")
        (self.root / book.target).unlink()
        with redirect_stdout(io.StringIO()) as warnings:
            updated = build.load_books(self.root, self.index, custom)["story"]
        self.assertIn("questions.json", warnings.getvalue())
        self.assertEqual(updated.count, 1)
        self.assertEqual(updated.question, "怎样核对证据？")

    def test_missing_entry_and_duplicates_fail_early(self):
        self.index["books"].append(self.entry)
        with self.assertRaises(ValueError):
            build.load_books(self.root, self.index, {})
        self.index["books"].pop()
        self.entry["files"] = ["missing/SKILL.md"]
        with self.assertRaises(ValueError):
            build.load_books(self.root, self.index, {})

    def test_special_characters_in_book_titles(self):
        self.entry["title"] = "A | B & [C] <test>"
        book = build.load_books(self.root, self.index, {})["story"]
        row = build.row(book)
        doc = BeautifulSoup(build.MARKDOWN.render("|a|b|c|\n|---|---|---|\n" + row), "html.parser")
        self.assertEqual(len(doc.select("td")), 3)
        self.assertEqual(doc.select("td")[1].get_text(), "《" + book.title + "》")
        ElementTree.fromstring(cover.cover([book], 2, "test"))

    def test_large_collection_keeps_every_book_reachable(self):
        for n in (14, 15, 100):
            with self.subTest(n=n):
                books = [build.Book(f"第{i}本书", f"{i}/SKILL.md", 2, "", "", "", "")
                         for i in range(1, n + 1)]
                svg = cover.cover(books, n*2, "test")
                ElementTree.fromstring(svg)
                self.assertIn(f"《第{n}本书》", svg)
                self.assertEqual(svg.count('class="spine"'), min(n, cover.LIMIT))
                doc = BeautifulSoup(cover.interactive(books, "https://example.org/"), "html.parser")
                self.assertEqual(len({a["href"] for a in doc.select("a")}), n)
                self.assertEqual(len(doc.select(".row:not([hidden])")), 1)
                self.assertEqual(bool(doc.select("button.next")), n > cover.LIMIT)


if __name__ == "__main__":
    unittest.main()
