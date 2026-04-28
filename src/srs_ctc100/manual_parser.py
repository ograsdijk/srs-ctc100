from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable


_COMMAND_HEAD_RE = re.compile(r"^\s*([*#A-Za-z][A-Za-z0-9_./\-*? ]*)")
_TRAILING_PUNCTUATION_RE = re.compile(r"[,:;]+$")
_CHANNEL_INSTANCE_RE = re.compile(r"^(in\d+|out\d+|v\d+|aio[a-z0-9]+|dio)(\..+)?$")
_BARE_COMMAND_ALLOWLIST = {
    "abort",
    "abortmacro",
    "clearerrors",
    "cls",
    "customcal",
    "define",
    "delete",
    "delete.all",
    "description",
    "geterror",
    "getlog",
    "getoutput",
    "getoutput.names",
    "getoutput.units",
    "group",
    "if",
    "kill",
    "kill.all",
    "menu",
    "name",
    "outputenable",
    "pause",
    "popup",
    "popup.close",
    "portholdoff",
    "print",
    "redraw",
    "run",
    "selectnone",
    "standby",
    "systemtime",
    "waitforramp",
    "waitforsample",
    "waitfortune",
    "while",
}
_EXCLUDED_MANUAL_HEADS = {
    "channel.alarm",
    "channel.cal",
    "channel.pid",
    "channel.tune",
    "instruction",
    "if",
    "while",
}


def canonicalize_command_name(command_name: str) -> str:
    text = command_name.strip().lower()
    text = text.replace("\t", " ")
    text = re.sub(r"\s+", " ", text)

    # Program prefix is optional for many flow instructions.
    if text.startswith("program."):
        text = text.removeprefix("program.")

    # Normalize suffix helpers used for discovery docs.
    if text.endswith(".help"):
        text = text.removesuffix(".help")
    if text.endswith(".list"):
        text = text.removesuffix(".list")

    # Normalize common aliases and partial forms from manual snippets.
    if text == "getlog.reset":
        text = "getlog"
    if text == "system.other.a/d":
        text = "system.other.a/d rate"
    if text == "system.com.rs-232":
        text = "system.com.baud"

    channel_match = _CHANNEL_INSTANCE_RE.match(text)
    if channel_match:
        suffix = channel_match.group(2) or ""
        text = f"channel{suffix}"

    return text


def _looks_like_command(head: str) -> bool:
    if not head:
        return False

    if head.startswith(("*", "#")):
        return True

    if "." in head:
        return True

    return canonicalize_command_name(head) in _BARE_COMMAND_ALLOWLIST


def normalize_command_head(raw_line: str) -> str | None:
    line = raw_line.strip()
    if not line:
        return None
    if line.startswith("<!--"):
        return None
    if line.startswith("'"):
        return None

    match = _COMMAND_HEAD_RE.match(line)
    if not match:
        return None

    head = match.group(1).strip()
    head = head.replace("\t", " ")
    head = re.sub(r"\s+", " ", head)

    for separator in (" =", " +=", "?", " {", " ", "("):
        index = head.find(separator)
        if index > 0:
            head = head[:index]
            break

    head = head.strip().rstrip(".")
    head = _TRAILING_PUNCTUATION_RE.sub("", head)
    if not head:
        return None

    # Skip known non-command prose markers.
    if head.lower() in {"bit", "errors:", "response", "example:"}:
        return None

    if not _looks_like_command(head):
        return None

    return head


def extract_command_heads_from_markdown(markdown_text: str) -> set[str]:
    commands: set[str] = set()
    in_fence = False

    for raw_line in markdown_text.splitlines():
        line = raw_line.rstrip("\n")

        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue

        if not in_fence:
            continue

        head = normalize_command_head(line)
        if head is not None:
            commands.add(head)

    return commands


def extract_command_heads_from_file(file_path: str | Path) -> set[str]:
    text = Path(file_path).read_text(encoding="utf-8")
    return extract_command_heads_from_markdown(text)


def catalog_coverage(manual_commands: Iterable[str], catalog_commands: Iterable[str]) -> dict[str, object]:
    manual_set = {canonicalize_command_name(item) for item in manual_commands}
    manual_set = {
        item
        for item in manual_set
        if item and item not in _EXCLUDED_MANUAL_HEADS and not item.startswith("instruction")
    }
    catalog_set = {canonicalize_command_name(item) for item in catalog_commands}

    covered = manual_set & catalog_set
    missing = manual_set - catalog_set
    extra = catalog_set - manual_set

    return {
        "manual_count": len(manual_set),
        "catalog_count": len(catalog_set),
        "covered_count": len(covered),
        "coverage_ratio": (len(covered) / len(manual_set)) if manual_set else 1.0,
        "missing": tuple(sorted(missing)),
        "extra": tuple(sorted(extra)),
    }
