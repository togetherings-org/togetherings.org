"""Checks the two pages in site/."""

import re
import unittest
from html.parser import HTMLParser
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent / "site"
PAGES = {"en": SITE / "index.html", "fr": SITE / "fr" / "index.html"}


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.text = path.read_text(encoding="utf-8")
        self.tags, self.links, self.files = [], [], []
        self.feed(self.text)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.tags.append((tag, attrs.get("class")))
        if tag == "a":
            self.links.append(attrs["href"])
        for name in ("src", "href"):
            value = attrs.get(name)
            if value and tag in ("img", "link", "a", "script") and not re.match(r"https?:|mailto:|#", value):
                self.files.append(value)


class Site(unittest.TestCase):
    def setUp(self):
        self.pages = {lang: Page(path) for lang, path in PAGES.items()}

    def test_both_languages_have_the_same_parts_and_links(self):
        self.assertEqual(self.pages["en"].tags, self.pages["fr"].tags)
        english = [a.replace("faya.games/", "faya.games/fr/") for a in self.pages["en"].links]
        self.assertEqual(english[1:], self.pages["fr"].links[1:])  # the first is the other language
        self.assertEqual((self.pages["en"].links[0], self.pages["fr"].links[0]), ("fr/", "../"))

    def test_the_snow_has_a_hidden_box_beside_the_theme(self):
        for lang, word in (("en", "Snow"), ("fr", "Neige")):
            text = self.pages[lang].text
            self.assertIn('snow.js" defer></script>', text)
            line = re.search(r'<p class="theme" hidden>.*</p>', text).group()
            self.assertIn(f'<label class="snow" hidden><input type="checkbox" id="snow" autocomplete="off"> {word}</label>', line)

    def test_every_file_is_there(self):
        for lang, page in self.pages.items():
            for name in page.files:
                path = (PAGES[lang].parent / name).resolve()
                self.assertTrue(path.exists() and SITE in (path, *path.parents), name)

    def test_links_use_https_and_never_the_box(self):
        for page in self.pages.values():
            self.assertNotIn("http://", page.text.replace("http://www.w3.org/2000/svg", ""))
            self.assertNotRegex(page.text, r"https?://(www\.)?faya\.spot")

    def test_each_page_says_its_language_and_address(self):
        for lang, address in (("en", "https://togetherings.org/"), ("fr", "https://togetherings.org/fr/")):
            text = self.pages[lang].text
            self.assertIn(f'<html lang="{lang}">', text)
            self.assertIn(f'<link rel="canonical" href="{address}">', text)


if __name__ == "__main__":
    unittest.main()
