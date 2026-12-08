#!/usr/bin/env python3
"""Audit the production output. Uses only Python's standard library."""

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit
from xml.etree import ElementTree

ROOT = Path(sys.argv[1] if len(sys.argv) > 1 else "public").resolve()
BASE = sys.argv[2] if len(sys.argv) > 2 else "https://jerichocheng.github.io/"
HOST = urlsplit(BASE).hostname
CORE = ("", "about/", "projects/", "projects/ros2-pick-place/",
        "projects/offline-replay/", "research/", "ecosystem/", "posts/", "cv/",
        "search/", "archives/", "tags/", "categories/", "404.html",
        "projects/piper-x-manipulation/", "projects/studio/", "datasets/")
LEGACY = ("page/1/", "en/page/1/", "zh/", "posts/page/1/",
          "posts/ros2-arm-overview/", "tags/ros2/", "tags/c++/", "tags/机械臂/",
          "categories/技术复盘/")
FORBIDDEN = re.compile(
    r'gtag\(|googletagmanager|google-analytics\.com|giscus\.app/client\.js|'
    r'mailto:|yourusername|<img location>|example\.(?:com|invalid)|github_pat_|'
    r'gh[pousr]_[A-Za-z0-9]{24,}|-----BEGIN [A-Z ]*PRIVATE KEY-----',
    re.IGNORECASE,
)


class Document(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.ids = set()
        self.references = []
        self.alternates = {}
        self.canonicals = []
        self.inline_json = []
        self.collecting_json = False
        self.language = None
        self.headings = 0
        self.main_count = 0
        self.alias = False
        self.feed(source)

    def handle_starttag(self, tag, pairs):
        attrs = dict(pairs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        if tag == "html":
            self.language = attrs.get("lang")
        if tag == "h1":
            self.headings += 1
        if tag == "main":
            self.main_count += 1
        if tag == "meta" and attrs.get("http-equiv", "").lower() == "refresh":
            self.alias = True
            redirect = attrs.get("content", "").split("=", 1)
            if len(redirect) == 2:
                self.references.append(redirect[1])
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonicals.append(attrs.get("href"))
        if tag == "link" and attrs.get("hreflang"):
            self.alternates[attrs["hreflang"]] = attrs["href"]
        for name in ("href", "src", "poster"):
            if attrs.get(name):
                self.references.append(attrs[name])
        self.collecting_json = tag == "script" and attrs.get("type") == "application/ld+json"

    def handle_data(self, text):
        if self.collecting_json:
            self.inline_json.append(text)

    def handle_endtag(self, tag):
        if tag == "script":
            self.collecting_json = False


def local_file(path):
    relative = unquote(path).lstrip("/")
    target = ROOT / relative
    return target / "index.html" if not relative or target.is_dir() else target


def check_output():
    errors = []
    html_files = {}
    reference_count = 0

    for path in sorted(ROOT.rglob("*.html")):
        source = path.read_text()
        doc = Document(source)
        html_files[path] = doc
        if FORBIDDEN.search(source):
            errors.append(f"{path.relative_to(ROOT)} contains blocked placeholder or private/analytics output")
        for data in doc.inline_json:
            try:
                json.loads(data)
            except ValueError as exc:
                errors.append(f"{path.relative_to(ROOT)} has invalid JSON-LD: {exc}")

    for path, doc in html_files.items():
        relative = path.relative_to(ROOT).as_posix()
        page_url = urljoin(BASE, relative.removesuffix("index.html"))
        for ref in doc.references:
            candidate = urlsplit(urljoin(page_url, ref))
            if candidate.hostname != HOST:
                if candidate.scheme == "https" and candidate.username:
                    errors.append(f"{relative}: credential-bearing link")
                continue
            reference_count += 1
            target = local_file(candidate.path)
            if not target.is_file():
                errors.append(f"{relative}: broken internal reference {ref}")
            elif candidate.fragment and target in html_files:
                if unquote(candidate.fragment) not in html_files[target].ids:
                    errors.append(f"{relative}: missing anchor {ref}")

    for prefix, language, other_prefix, other_language in (
        ("", "zh-CN", "en/", "en-US"), ("en/", "en-US", "", "zh-CN")
    ):
        for route in CORE:
            path = local_file(prefix + route)
            doc = html_files.get(path)
            if not doc:
                errors.append(f"missing {prefix + route}")
                continue
            if (doc.language, doc.headings, doc.main_count) != (language, 1, 1):
                errors.append(f"wrong language or landmarks at {prefix + route}: {doc.language}, {doc.headings}, {doc.main_count}")
            if doc.canonicals != [urljoin(BASE, prefix + route)]:
                errors.append(f"wrong canonical for {prefix + route}: {doc.canonicals}")
            if route in CORE[:11] or route in CORE[14:]:
                expected = urljoin(BASE, other_prefix + route)
                if doc.alternates.get(other_language) != expected:
                    errors.append(f"missing paired hreflang {expected} at {prefix + route}")

    stamp = "g2-fixture-draft-do-not-publish"
    for route in LEGACY:
        if not local_file(route).is_file():
            errors.append(f"legacy route missing: {route}")
    for route in ("sitemap.xml", "zh/sitemap.xml", "en/sitemap.xml", "index.xml", "en/index.xml", "posts/index.xml", "en/posts/index.xml"):
        path = ROOT / route
        try:
            xml = ElementTree.parse(path)
            for item in xml.findall(".//{*}loc"):
                if item.text and not local_file(urlsplit(item.text).path).is_file():
                    errors.append(f"{route}: missing sitemap target {item.text}")
            if stamp in path.read_text():
                errors.append(f"{route}: draft leak")
        except (OSError, ElementTree.ParseError) as exc:
            errors.append(f"{route}: {exc}")

    for prefix in ("", "en/"):
        route = prefix + "index.json"
        try:
            source = (ROOT / route).read_text()
            entries = json.loads(source)
            targets = {urlsplit(entry["permalink"]).path for entry in entries}
            if len(entries) < 6 or f"/{prefix}projects/ros2-pick-place/" not in targets:
                errors.append(f"{route}: missing project search records")
            if not prefix and "/posts/ros2-arm-overview/" not in targets:
                errors.append("Chinese search index lost the historical article")
            if stamp in source or FORBIDDEN.search(source):
                errors.append(f"{route}: unexpected draft, placeholder, or private output")
        except (OSError, ValueError, KeyError) as exc:
            errors.append(f"{route}: {exc}")

    # Build-only records and drafts must not become public endpoint assets.
    for banned in ("docs", "data", "evidence-register.json", "execution-log.json"):
        if (ROOT / banned).exists():
            errors.append(f"Build-only evidence unexpectedly published: {banned}")
    for prefix in ("", "en/"):
        for route in ("datasets/", "research/"):
            text = local_file(prefix + route).read_text()
            body = text.split('<main', 1)[-1].split('</main>', 1)[0]
            if "**" in body:
                errors.append(f"Literal Markdown emphasis at {prefix + route}")
    site_files = [path for path in ROOT.rglob("*") if path.is_file()]
    largest = max((path.stat().st_size for path in site_files), default=0)
    for path in site_files:
        budget = 8 * 1024 * 1024 if path.suffix == ".mp4" else 1024 * 1024
        if path.stat().st_size > budget:
            errors.append(f"Emitted asset exceeds budget: {path.relative_to(ROOT)}")
    if any(stamp in path.as_posix() for path in site_files):
        errors.append("Draft route was generated")

    for error in errors:
        print(error, file=sys.stderr)
    print(f"{len(html_files)} HTML documents, {reference_count} internal references, "
          f"{len(site_files)} files, largest {largest} bytes, {len(errors)} errors")
    return bool(errors)


if __name__ == "__main__":
    sys.exit(check_output())
