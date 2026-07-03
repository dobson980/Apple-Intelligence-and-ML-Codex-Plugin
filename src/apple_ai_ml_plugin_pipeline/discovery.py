from __future__ import annotations

import json
from typing import Any

from . import pipeline_state as state
from .crawl import cached_fetch
from .io_utils import absolute_doc_url, active_seeds, active_seeds_document, endpoint_for_doc_url, now_iso, read_json, write_json
from .normalization import should_include_ref_url

def discover() -> dict[str, Any]:
    seeds = active_seeds_document(read_json(state.SEEDS_PATH))
    discovered: dict[str, Any] = {"generated_at": now_iso(), "roots": [], "errors": []}

    for seed in seeds["roots"]:
        root_entry = {"seed": seed, "crawl_urls": [seed["endpoint"]], "topic_urls": []}
        path, error = cached_fetch(seed["endpoint"])
        if error:
            discovered["errors"].append({"url": seed["endpoint"], "error": error})
            discovered["roots"].append(root_entry)
            continue
        if not path or not path.suffix == ".json":
            discovered["roots"].append(root_entry)
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            discovered["errors"].append({"url": seed["endpoint"], "error": str(exc)})
            discovered["roots"].append(root_entry)
            continue
        refs = data.get("references", {})
        if isinstance(refs, dict):
            for ref in refs.values():
                if not isinstance(ref, dict):
                    continue
                ref_url = absolute_doc_url(str(ref.get("url", "")))
                if not ref_url:
                    continue
                if should_include_ref_url(ref_url, seed):
                    endpoint = endpoint_for_doc_url(ref_url)
                    if endpoint and endpoint not in root_entry["crawl_urls"]:
                        root_entry["crawl_urls"].append(endpoint)
                    root_entry["topic_urls"].append(ref_url)
        discovered["roots"].append(root_entry)

    write_json(state.DISCOVERED_PATH, discovered)
    return discovered
