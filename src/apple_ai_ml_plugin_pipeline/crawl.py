from __future__ import annotations

import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

from . import pipeline_state as state
from .io_utils import active_seeds_document, endpoint_for_doc_url, now_iso, read_json, sha256_text, slugify, write_json

def cache_name(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    suffix = ".html" if not url.endswith(".json") else ".json"
    return f"{slugify(parsed.netloc + parsed.path)[:120]}-{sha256_text(url)[:12]}{suffix}"


def fetch_url(url: str, timeout: int = 25) -> bytes:
    request = urllib.request.Request(url, headers={"User-Agent": "apple-intelligence-ml-codex-plugin/0.1"})
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return response.read()


def cached_fetch(url: str) -> tuple[Path | None, str | None]:
    state.RAW_CACHE.mkdir(parents=True, exist_ok=True)
    path = state.RAW_CACHE / cache_name(url)
    if path.exists() and not state.FORCE_REFRESH:
        return path, None
    if state.OFFLINE:
        return None, f"offline cache miss for {url}"
    try:
        path.write_bytes(fetch_url(url))
        return path, None
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        return None, str(exc)


def crawl() -> dict[str, Any]:
    discovered = read_json(state.DISCOVERED_PATH) if state.DISCOVERED_PATH.exists() else discover()
    fetched: list[dict[str, str]] = []
    errors: list[dict[str, str]] = []
    crawl_url_count = 0
    for root in discovered["roots"]:
        for url in root["crawl_urls"]:
            crawl_url_count += 1
            path, error = cached_fetch(url)
            if path:
                fetched.append({"url": url, "cache_path": str(path.relative_to(state.REPO_ROOT))})
            if error:
                errors.append({"url": url, "error": error})
    return {
        "generated_at": now_iso(),
        "crawl_url_count": crawl_url_count,
        "fetched": fetched,
        "errors": errors,
        "skipped_count": 0,
    }
