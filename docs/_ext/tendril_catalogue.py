"""Render the public registry in memory so Sphinx indexes each entry."""

import re
import tomllib
from pathlib import Path

from sphinx.application import Sphinx
from sphinx.errors import ConfigError
from sphinx.util.rst import escape

MARKER = ".. tendril-catalogue"
FIELDS = {"category", "summary", "pypi", "docs", "legacy_docs", "guide", "api"}


def render(path: Path) -> str:
    try:
        entries = tomllib.loads(path.read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise ConfigError(f"{path}: {exc}") from exc
    if not entries:
        raise ConfigError(f"{path}: empty catalogue")

    groups: dict[str, list[str]] = {}
    for name, entry in entries.items():
        label = f"{path.name} [{name}]"
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or not isinstance(
            entry, dict
        ):
            raise ConfigError(f"{label}: expected a lowercase repository name")
        if unknown := entry.keys() - FIELDS:
            raise ConfigError(f"{label}: unknown fields {sorted(unknown)}")
        if not isinstance(entry.get("pypi", False), bool):
            raise ConfigError(f"{label}: pypi must be a boolean")
        for key in ("category", "summary"):
            value = entry.get(key)
            if (
                not isinstance(value, str)
                or not value.strip()
                or not value.isprintable()
            ):
                raise ConfigError(f"{label}: {key} must be a nonempty line")
        if "docs" in entry and "legacy_docs" in entry:
            raise ConfigError(f"{label}: choose docs or legacy_docs")

        links = {}
        for field, title in (
            ("docs", "Documentation"),
            ("legacy_docs", "Earlier documentation"),
        ):
            if field in entry:
                url = entry[field]
                if (
                    not isinstance(url, str)
                    or not re.fullmatch(r"https://[\w.-]+/[\w./-]*", url)
                    or not url.endswith("/")
                ):
                    raise ConfigError(
                        f"{label}: {field} must be an HTTPS base URL ending in /"
                    )
                links[title] = url
        for field, title in (("guide", "Usage"), ("api", "API reference")):
            if field in entry:
                page = entry[field]
                if (
                    "docs" not in entry
                    or not isinstance(page, str)
                    or not re.fullmatch(r"[\w-][\w./#-]*", page)
                    or ".." in page
                ):
                    raise ConfigError(
                        f"{label}: {field} needs docs and a relative page"
                    )
                links[title] = entry["docs"] + page
        if entry.get("pypi"):
            links["PyPI"] = f"https://pypi.org/project/{name}/"
        links["GitHub"] = f"https://github.com/tendril-framework/{name}"
        row = " · ".join(f"`{text} <{url}>`__" for text, url in links.items())
        body = f"{name}\n{'~' * len(name)}\n\n{escape(entry['summary'])}\n\n{row}"
        groups.setdefault(escape(entry["category"]), []).append(body)

    sections = []
    for category, items in groups.items():
        sections.append(f"{category}\n{'-' * len(category)}")
        sections.extend(items)
    return "\n\n".join(sections)


def populate(app: Sphinx, docname: str, source: list[str]) -> None:
    if docname != "packages":
        return
    if source[0].count(MARKER) != 1:
        raise ConfigError(f"Expected one {MARKER} in packages.rst")
    path = Path(app.srcdir) / "catalogue.toml"
    app.env.note_dependency(path)
    app.env.note_dependency(Path(__file__))
    source[0] = source[0].replace(MARKER, render(path))


def setup(app: Sphinx) -> dict[str, bool]:
    app.connect("source-read", populate)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
