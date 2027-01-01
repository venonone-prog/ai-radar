#!/usr/bin/env python3
"""Fetch configured RSS/Atom feeds and maintain the static site's news.json."""

from __future__ import annotations

import argparse
import email.utils
import hashlib
import html
import json
import logging
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
USER_AGENT = "AI-Radar-NewsBot/1.0 (+https://venonone-prog.github.io/ai-radar/)"
MAX_ARTICLES = 200
MAX_SUMMARY_LENGTH = 600


class TextExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        self.parts.append(data)


def clean_text(value: str | None) -> str:
    if not value:
        return ""
    parser = TextExtractor()
    try:
        parser.feed(value)
        parser.close()
        text = " ".join(parser.parts)
    except Exception:
        text = re.sub(r"<[^>]+>", " ", value)
    return re.sub(r"\s+", " ", html.unescape(text)).strip()


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1].lower()


def child_text(element: ET.Element, *names: str) -> str:
    wanted = {name.lower() for name in names}
    for child in element.iter():
        if child is element:
            continue
        if local_name(child.tag) in wanted:
            if child.text and child.text.strip():
                return child.text.strip()
            href = child.attrib.get("href")
            if href:
                return href.strip()
    return ""


def entry_link(entry: ET.Element) -> str:
    for child in list(entry):
        if local_name(child.tag) == "link":
            href = child.attrib.get("href")
            value = href or (child.text or "").strip()
            if value.startswith("http://") or value.startswith("https://"):
                return value
    return ""


def parse_date(value: str) -> str:
    if value:
        try:
            parsed = email.utils.parsedate_to_datetime(value)
            if parsed.tzinfo is None:
                parsed = parsed.replace(tzinfo=timezone.utc)
            return parsed.astimezone(timezone.utc).date().isoformat()
        except (TypeError, ValueError, OverflowError):
            try:
                normalized = value.replace("Z", "+00:00")
                parsed = datetime.fromisoformat(normalized)
                if parsed.tzinfo is None:
                    parsed = parsed.replace(tzinfo=timezone.utc)
                return parsed.astimezone(timezone.utc).date().isoformat()
            except ValueError:
                pass
    return datetime.now(timezone.utc).date().isoformat()


def parse_feed(xml_bytes: bytes, feed: dict[str, str]) -> list[dict[str, Any]]:
    root = ET.fromstring(xml_bytes)
    entries = [node for node in root.iter() if local_name(node.tag) in {"item", "entry"}]
    results: list[dict[str, Any]] = []

    for entry in entries:
        title = clean_text(child_text(entry, "title"))
        link = entry_link(entry) or child_text(entry, "guid", "id")
        if not link.startswith(("http://", "https://")) or not title:
            continue

        summary_raw = child_text(entry, "description", "summary", "content", "encoded")
        summary = clean_text(summary_raw)[:MAX_SUMMARY_LENGTH]
        date_raw = child_text(entry, "pubdate", "published", "updated", "date")
        category = feed.get("category", "AI")
        stable_key = urlunsplit((*urlsplit(link)[:3], "", ""))
        article_id = hashlib.sha256(stable_key.encode("utf-8")).hexdigest()[:16]

        results.append({
            "id": article_id,
            "category": category,
            "date": parse_date(date_raw),
            "source": feed.get("name", urlsplit(link).netloc),
            "url": link,
            "title": {"en": title},
            "summary": {"en": summary or title}
        })
    return results


def fetch_feed(feed: dict[str, str], timeout: int = 25) -> list[dict[str, Any]]:
    request = urllib.request.Request(
        feed["url"],
        headers={"User-Agent": USER_AGENT, "Accept": "application/rss+xml, application/atom+xml, application/xml, text/xml"}
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return parse_feed(response.read(), feed)


def deduplicate(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    unique: dict[str, dict[str, Any]] = {}
    for item in items:
        url = item.get("url", "").strip()
        title = item.get("title", {}).get("en", "").strip().lower()
        key = url or title
        if key and key not in unique:
            unique[key] = item
    return sorted(
        unique.values(),
        key=lambda item: (item.get("date", ""), item.get("id", "")),
        reverse=True
    )[:MAX_ARTICLES]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--feeds", type=Path, default=ROOT / "data/feeds.json")
    parser.add_argument("--output", type=Path, default=ROOT / "data/news.json")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    config = json.loads(args.feeds.read_text(encoding="utf-8"))
    feeds = config.get("feeds", [])
    if not feeds:
        logging.error("No RSS feeds are configured.")
        return 1

    previous: dict[str, Any] = {"articles": []}
    if args.output.exists():
        try:
            previous = json.loads(args.output.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            logging.warning("Could not read previous news file; starting a fresh one.")

    fetched: list[dict[str, Any]] = []
    successful = 0
    for feed in feeds:
        try:
            articles = fetch_feed(feed)
            fetched.extend(articles)
            successful += 1
            logging.info("%s: fetched %d entries", feed["name"], len(articles))
        except (KeyError, urllib.error.URLError, TimeoutError, ET.ParseError, OSError, ValueError) as exc:
            logging.warning("%s: feed unavailable (%s)", feed.get("name", "Unnamed feed"), exc)

    if successful == 0:
        logging.error("Every feed failed; preserving the existing news file.")
        return 0

    combined = deduplicate(fetched + previous.get("articles", []))
    output = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
        "articles": combined
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    logging.info("Saved %d unique articles from %d/%d feeds.", len(combined), successful, len(feeds))
    return 0


if __name__ == "__main__":
    sys.exit(main())
