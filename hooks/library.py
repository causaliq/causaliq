"""Validate the paper library against its controlled vocabulary.

This module is a MkDocs hook, loaded through ``hooks:`` in ``mkdocs.yml``. It
reports a warning when a page under ``docs/library/`` breaks the contract in
``docs/development_policy/06-website.md``, or when an entry is not linked from
a Learn page. The project requires ``mkdocs build --strict``, which turns those
warnings into a failed build.
"""

from __future__ import annotations

import logging
import posixpath
import re
from pathlib import Path
from typing import Any, Mapping

import yaml

LOG = logging.getLogger("mkdocs.hooks.library")

LIBRARY_PREFIX = "library/"
LEARN_PREFIX = "learn/"
REQUIRED = (
    "citekey",
    "paper_title",
    "authors",
    "year",
    "short_cite",
    "venue",
    "type",
    "tier",
    "topics",
    "links",
)
TEMPLATE = LIBRARY_PREFIX + "paper_template.md"
LINKED_STATUSES = ("annotated", "reviewed")
LINK = re.compile(r"\]\(([^)\s]+)\)")
SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:")

_taxonomy: Mapping[str, Any] = {}
_referenced: set[str] = set()
_entries: dict[str, str] = {}


def on_config(config: Any) -> Any:
    """Load the taxonomy and reset the state for this build."""
    global _taxonomy, _referenced, _entries
    _taxonomy = _load_taxonomy(Path(config.docs_dir))
    _referenced = set()
    _entries = {}
    return config


def on_page_markdown(
    markdown: str,
    page: Any,
    config: Any,
    files: Any,
) -> str:
    """Validate a library entry and note links made from Learn pages."""
    uri = page.file.src_uri
    if uri.startswith(LEARN_PREFIX):
        _referenced.update(_targets(markdown, uri))
    elif uri.startswith(LIBRARY_PREFIX):
        _check_entry(page, markdown)
    return markdown


def on_post_build(config: Any) -> None:
    """Warn about finished entries that no Learn page links to."""
    for stem, status in sorted(_entries.items()):
        if status in LINKED_STATUSES and stem not in _referenced:
            LOG.warning(
                "library/%s.md: %s entry is not linked from any Learn page",
                stem,
                status,
            )


def _load_taxonomy(docs_dir: Path) -> Mapping[str, Any]:
    """Return the taxonomy, or an empty mapping when it is missing."""
    path = docs_dir / "library" / "taxonomy.yml"
    if not path.is_file():
        LOG.warning("library/taxonomy.yml is missing; skipping checks")
        return {}
    with path.open(encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def _check_entry(page: Any, markdown: str) -> None:
    """Validate one library page against the published contract."""
    name = page.file.src_uri[len(LIBRARY_PREFIX) :]
    if page.file.src_uri == TEMPLATE:
        return
    if not _taxonomy:
        return
    meta = page.meta
    _entries[Path(name).stem] = str(meta.get("review_status", "stub"))
    missing = [key for key in REQUIRED if key not in meta]
    if missing:
        _warn(name, "missing front-matter keys: " + ", ".join(missing))
        return
    _check_identity(meta, name)
    _check_citation(meta, name)
    _check_vocabulary(meta, name)
    _check_links(meta, name)
    _check_body(markdown, name)


def _check_identity(meta: Mapping[str, Any], name: str) -> None:
    """Check the cite key, authors and year."""
    stem = Path(name).stem
    if meta["citekey"] != stem:
        _warn(name, f"citekey {meta['citekey']!r} must equal {stem!r}")
    authors = meta["authors"]
    if not isinstance(authors, list) or not authors:
        _warn(name, "authors must be a non-empty list")
    year = meta["year"]
    if not isinstance(year, int):
        _warn(name, "year must be an integer")
        return
    match = re.match(r"(\d{4})-", str(meta["citekey"]))
    if match and int(match.group(1)) != year:
        _warn(name, f"citekey year {match.group(1)} must equal year {year}")


def _check_citation(meta: Mapping[str, Any], name: str) -> None:
    """Check the in-text citation used as the link anchor."""
    cite = meta["short_cite"]
    if not isinstance(cite, str) or not cite.strip():
        _warn(name, "short_cite must be a non-empty string")
        return
    year = meta["year"]
    if not re.search(rf"\({year}[a-z]?\)", cite):
        _warn(name, f"short_cite must contain '({year})'")
    authors = meta["authors"]
    if not isinstance(authors, list) or not authors:
        return
    if len(authors) >= 3 and "et al." not in cite:
        _warn(name, "short_cite must use 'et al.' for three or more authors")
    if len(authors) <= 2 and "et al." in cite:
        _warn(name, "short_cite must not use 'et al.' for one or two authors")
    tokens = str(authors[0]).replace(",", " ").split()
    head = cite.casefold()
    if not any(head.startswith(token.casefold()) for token in tokens):
        _warn(name, "short_cite must start with the first author's name")


def _check_vocabulary(meta: Mapping[str, Any], name: str) -> None:
    """Check the tier, type, topics and review status."""
    if meta["tier"] not in _taxonomy.get("tiers", {}):
        _warn(name, f"unknown tier {meta['tier']!r}")
    if meta["type"] not in _taxonomy.get("paper_types", []):
        _warn(name, f"unknown type {meta['type']!r}")
    topics = meta["topics"]
    if not isinstance(topics, list) or not topics:
        _warn(name, "topics must be a non-empty list")
        return
    known = _taxonomy.get("topics", {})
    for topic in topics:
        if topic not in known:
            _warn(name, f"unknown topic {topic!r}")
    status = meta.get("review_status")
    if status is not None and status not in _taxonomy.get("review_status", []):
        _warn(name, f"unknown review_status {status!r}")


def _check_links(meta: Mapping[str, Any], name: str) -> None:
    """Check that at least one resolvable link is recorded."""
    links = meta["links"]
    if not isinstance(links, dict) or not links:
        _warn(name, "links must be a non-empty mapping")
        return
    urls = [value for value in links.values() if isinstance(value, str)]
    if not any(url.startswith(("http://", "https://")) for url in urls):
        _warn(name, "links needs at least one http(s) URL")


def _check_body(markdown: str, name: str) -> None:
    """Reject wiki links, ignoring inline and fenced code."""
    text = re.sub(r"```.*?```", "", markdown, flags=re.DOTALL)
    text = re.sub(r"`[^`]*`", "", text)
    if "[[" in text:
        _warn(name, "uses [[wiki]] links; use relative .md links instead")


def _targets(markdown: str, uri: str) -> set[str]:
    """Return the library entries linked from one page."""
    found: set[str] = set()
    for target in LINK.findall(markdown):
        path = target.split("#", 1)[0]
        if not path or path.startswith("/") or SCHEME.match(path):
            continue
        resolved = posixpath.normpath(
            posixpath.join(posixpath.dirname(uri), path)
        )
        if resolved.startswith(LIBRARY_PREFIX) and resolved.endswith(".md"):
            found.add(Path(resolved).stem)
    return found


def _warn(name: str, message: str) -> None:
    """Report a contract breach for one library page."""
    LOG.warning("library/%s: %s", name, message)
