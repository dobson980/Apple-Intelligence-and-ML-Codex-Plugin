from __future__ import annotations

import html
import keyword
import re
from typing import Any


VALID_PYTHON_SDK_SYMBOLS = {
    "AppleFoundationModelsError",
    "Attachment",
    "Generable",
    "GeneratedContent",
    "GenerationOptions",
    "GenerationSchema",
    "ImageAttachment",
    "LanguageModelSession",
    "ModelUnavailableError",
    "SystemLanguageModel",
    "SystemLanguageModelGuardrails",
    "SystemLanguageModelUnavailableReason",
    "SystemLanguageModelUseCase",
    "Tool",
    "Transcript",
    "__init__",
    "call",
    "fm CLI",
    "fm run",
    "from_json",
    "from_transcript",
    "generable",
    "generation_schema",
    "guide",
    "guided_generation",
    "is_available",
    "is_responding",
    "respond",
    "stream_response",
    "to_dict",
    "to_json",
    "value",
}
VALID_FM_CLI_SIGNATURES = {
    "fm run",
}

INVALID_PYTHON_SYMBOLS = set(keyword.kwlist) | {
    "Cat",
    "apple_fm_sdk",
    "fm",
    "prompt",
    "schema",
}


def compact_text(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def dedupe_strings(values: list[str]) -> list[str]:
    output: list[str] = []
    for value in values:
        cleaned = compact_text(str(value))
        if cleaned and cleaned not in output:
            output.append(cleaned)
    return output


def html_text(html_value: str) -> str:
    text = re.sub(r"<script\b.*?</script>", " ", html_value, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r"<style\b.*?</style>", " ", text, flags=re.IGNORECASE | re.DOTALL)
    text = re.sub(r"<[^>]+>", " ", text)
    return compact_text(html.unescape(text))


def clean_sphinx_article_text(text: str) -> str:
    cleaned = text.replace("#", ". ")
    cleaned = re.sub(
        r"Note Swift Equivalent:.*?(?:Framework|framework|Swift)\.",
        " ",
        cleaned,
        flags=re.IGNORECASE,
    )
    cleaned = re.sub(r"\bThis guide covers concepts that correspond to [^.]+\.", " ", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\bThis page documents\b", "This page describes", cleaned, flags=re.IGNORECASE)
    return compact_text(cleaned)


def strip_html(value: str) -> str:
    return compact_text(html.unescape(re.sub(r"<[^>]+>", " ", value)))


def symbol_from_signature(signature: str) -> str:
    cleaned = compact_text(signature)
    cleaned = re.sub(r"^(?:async\s+def|async|def|class|classmethod|property)\s+", "", cleaned)
    cleaned = cleaned.lstrip("@")
    name = re.split(r"[(,: ]", cleaned, maxsplit=1)[0].strip()
    if "." in name:
        name = name.rsplit(".", 1)[-1]
    return name


def is_valid_python_symbol(symbol: str) -> bool:
    cleaned = compact_text(symbol).strip("`., ")
    if not cleaned or cleaned in INVALID_PYTHON_SYMBOLS:
        return False
    return cleaned in VALID_PYTHON_SDK_SYMBOLS


def is_valid_python_signature(signature: str) -> bool:
    cleaned = compact_text(signature).strip("` ")
    if not cleaned:
        return False
    if cleaned.startswith("async for "):
        return False
    if "stream_response" in cleaned and any(token in cleaned for token in ("generating=", "json_schema=")):
        return False
    if cleaned.startswith("pip install "):
        return cleaned == "pip install apple-fm-sdk"
    if cleaned.startswith("fm "):
        return cleaned in VALID_FM_CLI_SIGNATURES
    if re.search(r"\b(class|def|async\s+def)\s+(?:in|Cat|apple_fm_sdk)\s*\(", cleaned):
        return False
    if re.fullmatch(r'respond\(["\'].*["\']\)', cleaned):
        return False
    symbol = symbol_from_signature(cleaned)
    if not is_valid_python_symbol(symbol):
        return False
    return (
        "(" in cleaned
        or cleaned.startswith(("@", "class ", "property "))
        or re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*:[A-Za-z_][A-Za-z0-9_ .|\\[\\]]*", cleaned)
    )


def sphinx_api_metadata(url: str, title: str, html_value: str) -> dict[str, Any]:
    article_match = re.search(r"<article\b[^>]*>(.*?)</article>", html_value, flags=re.IGNORECASE | re.DOTALL)
    article_html = article_match.group(1) if article_match else html_value
    text = clean_sphinx_article_text(html_text(article_html))
    lower_url = url.lower()
    symbols: list[str] = []
    signatures: list[str] = []

    def add_symbol(value: str) -> None:
        cleaned = compact_text(value).strip("`., ")
        if is_valid_python_symbol(cleaned) and cleaned not in symbols and len(cleaned) <= 80:
            symbols.append(cleaned)

    def add_signature(value: str) -> None:
        cleaned = compact_text(value).strip("` ")
        if is_valid_python_signature(cleaned) and cleaned not in signatures and len(cleaned) <= 180:
            signatures.append(cleaned)
            add_symbol(symbol_from_signature(cleaned))

    for dt in re.findall(r"<dt[^>]*>(.*?)</dt>", article_html, flags=re.IGNORECASE | re.DOTALL):
        signature = strip_html(dt)
        signature = signature.replace("\u201c", '"').replace("\u201d", '"')
        signature = re.sub(r"\s+([().,:])", r"\1", signature)
        signature = re.sub(r"([().,:])\s+", r"\1", signature)
        signature = re.sub(r"\s*\[source\]\s*", "", signature, flags=re.IGNORECASE)
        signature = re.sub(r"\s*#\s*$", "", signature)
        signature = re.sub(r"\bapple_fm_sdk\.\s*", "", signature)
        signature = signature.strip()
        add_signature(signature)

    for pre in re.findall(r"<pre[^>]*>(.*?)</pre>", article_html, flags=re.IGNORECASE | re.DOTALL):
        pre_text = html.unescape(re.sub(r"<[^>]+>", " ", pre))
        for line in pre_text.splitlines():
            command = compact_text(line)
            if command.startswith("$ "):
                command = command[2:].strip()
            match = re.match(
                r"^fm\s+[a-z][a-z0-9-]*(?:\s+--[a-z0-9-]+(?:\s+(?:\"[^\"]+\"|'[^']+'|[^\s<]+))?)*$",
                command,
            )
            if match:
                parts = command.split()
                if len(parts) >= 2:
                    add_signature(" ".join(parts[:2]))

    if "getting_started" in lower_url or lower_url.rstrip("/").endswith("python-apple-fm-sdk"):
        for symbol in ["fm CLI"]:
            add_symbol(symbol)
        add_signature("pip install apple-fm-sdk")

    sections = [
        compact_text(strip_html(match))
        for match in re.findall(r"<h[12][^>]*>(.*?)</h[12]>", article_html, flags=re.IGNORECASE | re.DOTALL)
    ]
    return {
        "url": url,
        "source_family": "python-apple-fm-sdk",
        "sphinx_body": text[:1200],
        "sphinx_symbols": dedupe_strings(symbols)[:24],
        "sphinx_signatures": dedupe_strings(signatures)[:16],
        "sphinx_sections": sections[:12],
    }
