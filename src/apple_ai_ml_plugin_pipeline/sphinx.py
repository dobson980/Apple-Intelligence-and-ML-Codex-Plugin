from __future__ import annotations

from typing import Callable
from urllib.parse import urljoin, urlparse

from ._records import TextExtractor, record_for_source


FetchHtml = Callable[[str], str]


def _parse_html(html: str) -> TextExtractor:
    parser = TextExtractor()
    parser.feed(html)
    return parser


def _linked_pages(root_url: str, index_html: str) -> list[str]:
    parser = _parse_html(index_html)
    root_path = urlparse(root_url).path.rstrip("/") + "/"
    urls: list[str] = []
    seen: set[str] = set()
    for href in parser.hrefs:
        if href.startswith("#") or href.startswith("mailto:"):
            continue
        absolute = urljoin(root_url, href)
        parsed = urlparse(absolute)
        if parsed.scheme not in {"http", "https"} or not parsed.path.endswith(".html"):
            continue
        if not parsed.path.startswith(root_path):
            continue
        relative_path = parsed.path[len(root_path) :]
        if relative_path in {"genindex.html", "search.html"}:
            continue
        if relative_path.startswith(("_sources/", "_static/")):
            continue
        normalized = parsed._replace(query="", fragment="").geturl()
        if normalized not in seen:
            seen.add(normalized)
            urls.append(normalized)
    return urls


def parse_sphinx_pages(
    root_url: str,
    index_html: str,
    fetch_html: FetchHtml,
    skill: str,
    tags: list[str],
) -> list[dict[str, object]]:
    records: list[dict[str, object]] = []
    for page_url in _linked_pages(root_url, index_html):
        html = fetch_html(page_url)
        parsed = _parse_html(html)
        title = parsed.title or page_url.rstrip("/").split("/")[-1].removesuffix(".html").replace("-", " ").title()
        records.append(
            record_for_source(
                source_url=page_url,
                title=title,
                kind="sphinx-page",
                primary_skill_slug=skill,
                tags=tags,
                summary=parsed.text,
                source_root=root_url,
                source_metadata={"source_family": "sphinx", "path": urlparse(page_url).path},
            )
        )
    return records
