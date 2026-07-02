from __future__ import annotations

from typing import Any, Callable
from urllib.parse import urlparse

from ._records import absolute_doc_url, primary_skill, record_for_source, text_from_fragments


FetchJson = Callable[[str], dict[str, Any]]


def _docc_endpoint(public_url: str) -> str:
    parsed = urlparse(absolute_doc_url(public_url))
    if parsed.netloc.lower() != "developer.apple.com":
        raise ValueError(f"DocC URL must be on developer.apple.com: {public_url}")
    path = parsed.path.strip("/")
    if not path.lower().startswith("documentation/"):
        raise ValueError(f"DocC URL must be under /documentation/: {public_url}")
    return f"https://developer.apple.com/tutorials/data/{path.lower()}.json"


def _child_urls(page: dict[str, Any], seed: dict[str, Any]) -> list[str]:
    seed_url = absolute_doc_url(str(seed["url"])).rstrip("/")
    seed_url_lower = seed_url.lower()
    urls: list[str] = []
    references = page.get("references")
    if not isinstance(references, dict):
        return urls

    identifiers: set[str] = set()
    for section in page.get("topicSections", []) or []:
        if isinstance(section, dict):
            identifiers.update(str(item) for item in section.get("identifiers", []) if item)

    candidates = identifiers or set(references)
    for identifier in candidates:
        ref = references.get(identifier)
        if not isinstance(ref, dict):
            continue
        url = absolute_doc_url(str(ref.get("url", "")))
        url_lower = url.rstrip("/").lower()
        if url and (url_lower == seed_url_lower or url_lower.startswith(seed_url_lower + "/")):
            urls.append(url)
    return urls


def discover_source_graph(seed: dict[str, Any], fetch_json: FetchJson) -> dict[str, Any]:
    """Fetch a seed DocC page and recursively fetch linked child topics."""

    pending = [str(seed["endpoint"])]
    seen_endpoints: set[str] = set()
    pages: list[dict[str, Any]] = []

    while pending:
        endpoint = pending.pop(0)
        if endpoint in seen_endpoints:
            continue
        seen_endpoints.add(endpoint)
        page = fetch_json(endpoint)
        pages.append({"endpoint": endpoint, "data": page})
        for child_url in _child_urls(page, seed):
            child_endpoint = _docc_endpoint(child_url)
            if child_endpoint not in seen_endpoints:
                pending.append(child_endpoint)

    return {"seed": seed, "pages": pages}


def parse_topic_records(graph: dict[str, Any], seed: dict[str, Any]) -> list[dict[str, Any]]:
    skill = primary_skill(seed)
    skills = [str(item) for item in seed.get("skills", [])]
    secondaries = [item for item in skills if item != skill]
    tags = [str(item) for item in seed.get("tags", [])]
    root_url = absolute_doc_url(str(seed["url"]))
    records: list[dict[str, Any]] = []
    seen_urls: set[str] = set()

    for page_entry in graph.get("pages", []):
        if not isinstance(page_entry, dict) or not isinstance(page_entry.get("data"), dict):
            continue
        data = page_entry["data"]
        source_url = absolute_doc_url(str(data.get("url") or seed.get("url", "")))
        if not source_url or source_url in seen_urls:
            continue
        seen_urls.add(source_url)
        title = str(data.get("title") or data.get("metadata", {}).get("title") or source_url.rstrip("/").split("/")[-1])
        kind = str(data.get("kind") or data.get("role") or data.get("metadata", {}).get("role") or "topic")
        records.append(
            record_for_source(
                source_url=source_url,
                title=title,
                kind=kind,
                primary_skill_slug=skill,
                secondary_skills=secondaries,
                tags=tags,
                summary=text_from_fragments(data.get("abstract")),
                source_root=root_url,
                source_metadata={
                    "endpoint": page_entry.get("endpoint"),
                    "identifier": data.get("identifier"),
                    "source_family": "docc",
                },
            )
        )

    return records
