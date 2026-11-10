"""Shared helpers for the hugo-azulprint scripts.

The scripts ship with the theme (themes/hugo-azulprint/scripts/) and operate on
the Hugo site you run them from, so every site uses the same, up-to-date copy:

    python themes/hugo-azulprint/scripts/build-publications.py

The site root is found by walking up from the current directory to the first
folder that holds a Hugo config file; `--site PATH` overrides that.
"""
from __future__ import annotations

import os
from pathlib import Path

CONFIG_NAMES = [
    f"{stem}.{ext}"
    for stem in ("hugo", "config")
    for ext in ("toml", "yaml", "yml", "json")
]

# CrossRef asks API clients to identify themselves; set CROSSREF_MAILTO to
# your email to be routed to its faster "polite" pool.
_mailto = os.environ.get("CROSSREF_MAILTO", "").strip()
USER_AGENT = "hugo-azulprint (https://github.com/chenyenchung/hugo-azulprint)" + (
    f" mailto:{_mailto}" if _mailto else ""
)


def find_site_root(explicit: str | None = None) -> Path:
    """Return the Hugo site root (see module docstring) or exit with a hint."""
    if explicit:
        root = Path(explicit).expanduser().resolve()
        if not any((root / n).exists() for n in CONFIG_NAMES):
            raise SystemExit(f"--site {explicit}: no Hugo config file found there.")
        return root
    here = Path.cwd().resolve()
    for d in (here, *here.parents):
        if any((d / n).exists() for n in CONFIG_NAMES):
            return d
    raise SystemExit(
        "Could not find a Hugo site (no hugo.yaml / hugo.toml in this folder or "
        "its parents). Run the script from your site, or pass --site PATH."
    )


def add_site_arg(parser) -> None:
    parser.add_argument(
        "--site",
        metavar="PATH",
        help="Hugo site root (default: nearest folder with a Hugo config, from the current directory up)",
    )


def clean_tags(value) -> list[str]:
    """Normalize a YAML `tags:` value (string or list) to a list of strings."""
    if not value:
        return []
    if isinstance(value, str):
        value = [value]
    return [str(t).strip() for t in value if str(t).strip()]
