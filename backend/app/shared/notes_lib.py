"""Helpers to assemble structured study-note payloads (used by API + seed scripts)."""

from __future__ import annotations

from typing import Any


def note(title: str, summary: str, minutes: int, blocks: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "title": title,
        "summary": summary,
        "reading_time_min": minutes,
        "content_blocks": blocks,
    }


def h(text: str) -> dict:
    return {"type": "heading", "text": text}


def p(text: str) -> dict:
    return {"type": "paragraph", "text": text}


def story(text: str, title: str = "Why this matters") -> dict:
    return {"type": "story", "title": title, "text": text}


def bullets(items: list[str], title: str | None = None) -> dict:
    block: dict[str, Any] = {"type": "list", "style": "bullet", "items": items}
    if title:
        block["title"] = title
    return block


def numbers(items: list[str], title: str | None = None) -> dict:
    block: dict[str, Any] = {"type": "list", "style": "number", "items": items}
    if title:
        block["title"] = title
    return block


def steps(items: list[str], title: str | None = None) -> dict:
    block: dict[str, Any] = {"type": "steps", "items": items}
    if title:
        block["title"] = title
    return block


def timeline(items: list[tuple[str, str]], title: str | None = None) -> dict:
    block: dict[str, Any] = {
        "type": "timeline",
        "items": [{"year": y, "event": e} for y, e in items],
    }
    if title:
        block["title"] = title
    return block


def table(headers: list[str], rows: list[list[str]], title: str | None = None) -> dict:
    block: dict[str, Any] = {"type": "table", "headers": headers, "rows": rows}
    if title:
        block["title"] = title
    return block


def trick(title: str, text: str) -> dict:
    return {"type": "trick", "title": title, "text": text}


def callout(text: str, tone: str = "info") -> dict:
    return {"type": "callout", "tone": tone, "text": text}


def chart(title: str, data: list[tuple[str, int]]) -> dict:
    return {
        "type": "chart",
        "chart_type": "bar",
        "title": title,
        "data": [{"name": n, "value": v} for n, v in data],
    }


def diagram(title: str, labels: list[str], edges: list[tuple[str, str, str | None]] | None = None) -> dict:
    nodes = [{"id": f"n{i}", "label": lab} for i, lab in enumerate(labels)]
    edge_objs = []
    if edges:
        for a, b, lab in edges:
            edge_objs.append({"from": a, "to": b, "label": lab})
    return {"type": "diagram", "title": title, "nodes": nodes, "edges": edge_objs or None}


def learn_more(title: str, summary: str, blocks: list[dict]) -> dict:
    return {"type": "learn_more", "title": title, "summary": summary, "blocks": blocks}


def revise(items: list[str]) -> list[dict]:
    return [
        h("Quick revision checklist"),
        bullets(items),
        callout("Highlight any line you want to revise later — use the Highlight button on this page.", "success"),
    ]


def merge_depth(
    base: dict[str, dict],
    depth: dict[str, list[dict[str, Any]]],
    extra_minutes: int = 12,
    section_title: str = "Go deeper",
) -> dict[str, dict]:
    """Insert depth blocks before the Quick revision checklist (or append)."""
    out: dict[str, dict] = {}
    for topic, payload in base.items():
        blocks = list(payload.get("content_blocks") or [])
        extra = depth.get(topic) or []
        if extra:
            insert_at = len(blocks)
            for i, b in enumerate(blocks):
                if b.get("type") == "heading" and str(b.get("text", "")).startswith("Quick revision"):
                    insert_at = i
                    break
            blocks = blocks[:insert_at] + [h(section_title)] + extra + blocks[insert_at:]
        out[topic] = {
            **payload,
            "content_blocks": blocks,
            "reading_time_min": int(payload.get("reading_time_min") or 10) + (extra_minutes if extra else 0),
        }
    return out
