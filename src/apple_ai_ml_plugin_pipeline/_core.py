from __future__ import annotations

from typing import Any

from . import pipeline_state as state
from .availability import *  # noqa: F401,F403
from . import crawl as _crawl_module
from . import discovery as _discovery_module
from . import validation as _validation_module
from .crawl import cache_name, cached_fetch
from .examples import *  # noqa: F401,F403
from .io_utils import *  # noqa: F401,F403
from .normalization import *  # noqa: F401,F403
from .relationships import *  # noqa: F401,F403
from .reports import *  # noqa: F401,F403
from .skill_generation import *  # noqa: F401,F403
from .wwdc import *  # noqa: F401,F403


REPO_ROOT = state.REPO_ROOT
CACHE_ROOT = state.CACHE_ROOT
RAW_CACHE = state.RAW_CACHE
DISCOVERED_PATH = state.DISCOVERED_PATH
SEEDS_PATH = state.SEEDS_PATH
PLAYBOOKS_DIR = state.PLAYBOOKS_DIR
WWDC_ENV = state.WWDC_ENV
WWDC_PATH = state.WWDC_PATH
FORCE_REFRESH = state.FORCE_REFRESH
OFFLINE = state.OFFLINE
SOURCE_ROOT_FILTER = state.SOURCE_ROOT_FILTER
SKILL_FILTER = state.SKILL_FILTER
FAIL_ON_PARTIAL = state.FAIL_ON_PARTIAL
SKILLS = state.SKILLS

_STATE_NAMES = [
    "FORCE_REFRESH",
    "OFFLINE",
    "SOURCE_ROOT_FILTER",
    "SKILL_FILTER",
    "FAIL_ON_PARTIAL",
    "REPO_ROOT",
    "CACHE_ROOT",
    "RAW_CACHE",
    "DISCOVERED_PATH",
    "SEEDS_PATH",
    "PLAYBOOKS_DIR",
    "WWDC_PATH",
]


def _sync_to_state() -> None:
    namespace = globals()
    for name in _STATE_NAMES:
        if name in namespace:
            setattr(state, name, namespace[name])


def discover() -> dict[str, Any]:
    _sync_to_state()
    return _discovery_module.discover()


def crawl() -> dict[str, Any]:
    _sync_to_state()
    return _crawl_module.crawl()


def normalize() -> list[dict[str, Any]]:
    _sync_to_state()
    seeds = active_seeds_document(read_json(state.SEEDS_PATH))
    discovered = read_json(state.DISCOVERED_PATH) if state.DISCOVERED_PATH.exists() else {"roots": []}
    crawl_urls: set[str] = set()
    for root in discovered.get("roots", []):
        crawl_urls.update(str(url) for url in root.get("crawl_urls", []))
    rows: list[dict[str, Any]] = []
    for root in discovered.get("roots", []):
        seed = root.get("seed", {})
        parsed_docc = False
        for url in root.get("crawl_urls", []):
            endpoint = str(url)
            if "developer.apple.com/tutorials/data/" not in endpoint:
                endpoint = endpoint_for_doc_url(endpoint) or ""
            if "developer.apple.com/tutorials/data/" not in endpoint:
                endpoint = ""
            if not endpoint:
                continue
            path = state.RAW_CACHE / cache_name(endpoint)
            if path.exists():
                rows.extend(parse_docc_cache(path, seed, endpoint))
                parsed_docc = True
        if not parsed_docc and seed.get("url"):
            skills = [str(item) for item in seed.get("skills", [])]
            skill = skills[0] if skills else "unassigned"
            rows.append(
                topic_row(
                    str(seed["url"]),
                    str(seed.get("title") or seed["url"]),
                    "root",
                    skill,
                    skills,
                    [str(item) for item in seed.get("tags", [])],
                    {**seed, "source_family": source_family_for_url(str(seed["url"]))},
                    str(seed["url"]),
                )
            )
    rows.extend(python_sdk_rows(seeds))
    rows.extend(wwdc_topic_rows(load_or_build_wwdc_sources()))
    return dedupe_rows(rows)


def generate_reports(rows: list[dict[str, Any]], crawl_result: dict[str, Any]) -> None:
    _sync_to_state()
    from .reports import generate_reports as _generate_reports

    _generate_reports(rows, crawl_result)


def generate_skill_files(rows: list[dict[str, Any]], wwdc: dict[str, Any]) -> None:
    _sync_to_state()
    from .skill_generation import generate_skill_files as _generate_skill_files

    _generate_skill_files(rows, wwdc)


def write_wwdc_index(wwdc: dict[str, Any]) -> None:
    _sync_to_state()
    from .wwdc import write_wwdc_index as _write_wwdc_index

    _write_wwdc_index(wwdc)


def validate() -> int:
    _sync_to_state()
    return _validation_module.validate()


def run_all() -> int:
    _sync_to_state()
    build_wwdc_sources()
    discovered = discover()
    crawl_result = crawl()
    rows = normalize()
    write_topic_index(rows)
    wwdc = load_or_build_wwdc_sources()
    generate_reports(rows, crawl_result)
    generate_skill_files(rows, wwdc)
    write_wwdc_index(wwdc)
    print(f"Discovered {len(discovered['roots'])} roots")
    print(f"Generated {len(rows)} topic rows")
    return validate()


def collect_contract_smoke() -> dict[str, Any]:
    return {
        "ok": True,
        "package": "apple_ai_ml_plugin_pipeline",
        "commands": ["discover", "crawl", "normalize", "generate", "validate", "all"],
    }
