#!/usr/bin/env python3
"""
verify_dois.py - Batch-verify DOIs against Crossref and OpenAlex.

Zero external dependencies (Python 3.9+ standard library only).
Checks whether each DOI resolves in Crossref and OpenAlex, compares title,
publication year, journal/venue, citation count, open-access status, and
retraction flags, and outputs a terminal table, JSON, or CSV report.

Usage:
    python verify_dois.py 10.1038/nature12373 10.1145/3292500.3330701
    python verify_dois.py --file dois.txt --csv verified.csv
    python verify_dois.py --file dois.txt --json verified.json --mailto you@university.edu
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable, Optional

DOI_PREFIX_RE = re.compile(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", re.IGNORECASE)
CROSSREF_BASE = "https://api.crossref.org/works/"
OPENALEX_BASE = "https://api.openalex.org/works/https://doi.org/"


@dataclass
class DoiVerificationResult:
    doi: str
    crossref_found: bool
    openalex_found: bool
    verified: bool
    title: str
    year: Optional[int]
    venue: str
    first_author: str
    cited_by_count: Optional[int]
    is_open_access: Optional[bool]
    is_retracted: Optional[bool]
    oa_url: str
    error: str


def normalize_doi(raw: str) -> str:
    cleaned = raw.strip().strip(".,;)")
    cleaned = DOI_PREFIX_RE.sub("", cleaned)
    return cleaned.strip()


def fetch_json(url: str, user_agent: str, timeout: float = 15.0) -> tuple[Optional[dict], Optional[str]]:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": user_agent,
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            if resp.status != 200:
                return None, f"HTTP {resp.status}"
            return json.loads(resp.read().decode("utf-8")), None
    except urllib.error.HTTPError as exc:
        if exc.code == 404:
            return None, None
        return None, f"HTTP {exc.code}"
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as exc:
        return None, str(exc)


def extract_crossref_year(msg: dict) -> Optional[int]:
    for key in ("published-print", "published-online", "issued", "created"):
        parts = msg.get(key, {}).get("date-parts")
        if parts and parts[0] and isinstance(parts[0][0], int):
            return parts[0][0]
    return None


def verify_single_doi(doi: str, user_agent: str, timeout: float = 15.0) -> DoiVerificationResult:
    encoded = urllib.parse.quote(doi, safe="")
    cr_data, cr_err = fetch_json(f"{CROSSREF_BASE}{encoded}", user_agent, timeout=timeout)
    oa_data, oa_err = fetch_json(f"{OPENALEX_BASE}{encoded}", user_agent, timeout=timeout)

    cr_msg = (cr_data or {}).get("message") if isinstance(cr_data, dict) else None
    crossref_found = bool(cr_msg)
    openalex_found = bool(oa_data and isinstance(oa_data, dict) and oa_data.get("id"))

    title = ""
    year: Optional[int] = None
    venue = ""
    first_author = ""
    cited_by_count: Optional[int] = None
    is_open_access: Optional[bool] = None
    is_retracted: Optional[bool] = None
    oa_url = ""

    if cr_msg:
        titles = cr_msg.get("title") or []
        if titles:
            title = str(titles[0]).strip()
        year = extract_crossref_year(cr_msg)
        containers = cr_msg.get("container-title") or []
        if containers:
            venue = str(containers[0]).strip()
        authors = cr_msg.get("author") or []
        if authors:
            a0 = authors[0]
            first_author = " ".join(
                part for part in (a0.get("given", ""), a0.get("family", "")) if part
            ).strip() or str(a0.get("name", "")).strip()
        if isinstance(cr_msg.get("is-referenced-by-count"), int):
            cited_by_count = cr_msg["is-referenced-by-count"]

    if openalex_found and oa_data:
        if not title and oa_data.get("title"):
            title = str(oa_data["title"]).strip()
        if year is None and isinstance(oa_data.get("publication_year"), int):
            year = oa_data["publication_year"]
        primary_loc = oa_data.get("primary_location") or {}
        source = primary_loc.get("source") or {}
        if not venue and source.get("display_name"):
            venue = str(source["display_name"]).strip()
        if not first_author:
            authorships = oa_data.get("authorships") or []
            if authorships:
                first_author = str((authorships[0].get("author") or {}).get("display_name", "")).strip()
        if isinstance(oa_data.get("cited_by_count"), int):
            cited_by_count = oa_data["cited_by_count"]
        oa_info = oa_data.get("open_access") or {}
        if isinstance(oa_info.get("is_oa"), bool):
            is_open_access = oa_info["is_oa"]
        oa_url = str(oa_info.get("oa_url") or "").strip()
        if isinstance(oa_data.get("is_retracted"), bool):
            is_retracted = oa_data["is_retracted"]

    errors = []
    if cr_err:
        errors.append(f"Crossref: {cr_err}")
    if oa_err:
        errors.append(f"OpenAlex: {oa_err}")

    return DoiVerificationResult(
        doi=doi,
        crossref_found=crossref_found,
        openalex_found=openalex_found,
        verified=crossref_found or openalex_found,
        title=title,
        year=year,
        venue=venue,
        first_author=first_author,
        cited_by_count=cited_by_count,
        is_open_access=is_open_access,
        is_retracted=is_retracted,
        oa_url=oa_url,
        error="; ".join(errors),
    )


def load_dois(cli_dois: Iterable[str], file_path: Optional[Path]) -> list[str]:
    raw_items: list[str] = list(cli_dois)
    if file_path is not None:
        text = file_path.read_text(encoding="utf-8")
        for line in text.splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            raw_items.append(stripped)

    seen: set[str] = set()
    normalized: list[str] = []
    for item in raw_items:
        doi = normalize_doi(item)
        if doi and doi.lower() not in seen:
            seen.add(doi.lower())
            normalized.append(doi)
    return normalized


def print_summary(results: list[DoiVerificationResult]) -> None:
    for r in results:
        status = "VERIFIED" if r.verified else "NOT FOUND"
        if r.is_retracted:
            status = "RETRACTED"
        sources = []
        if r.crossref_found:
            sources.append("Crossref")
        if r.openalex_found:
            sources.append("OpenAlex")
        src_label = "+".join(sources) if sources else "none"
        year_str = str(r.year) if r.year is not None else "n.d."
        title_str = r.title if r.title else "(no title)"
        print(f"[{status}] {r.doi} ({src_label}) | {year_str} | {title_str}")
        if r.error:
            print(f"    Warning: {r.error}")


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Batch-verify DOIs against Crossref and OpenAlex."
    )
    parser.add_argument("dois", nargs="*", help="One or more DOIs or doi.org URLs")
    parser.add_argument("-f", "--file", type=Path, help="Text file with one DOI per line")
    parser.add_argument("--csv", dest="csv_path", type=Path, help="Write results to a CSV file")
    parser.add_argument("--json", dest="json_path", type=Path, help="Write results to a JSON file")
    parser.add_argument(
        "--mailto",
        default="",
        help="Optional contact email for Crossref and OpenAlex polite pools",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=0.2,
        help="Delay in seconds between DOI lookups (default: 0.2)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=15.0,
        help="HTTP request timeout in seconds (default: 15.0)",
    )
    args = parser.parse_args(argv)

    dois = load_dois(args.dois, args.file)
    if not dois:
        parser.error("Provide at least one DOI or pass --file <path>.")

    contact = f" (mailto:{args.mailto})" if args.mailto else ""
    user_agent = f"awesome-verifiable-research-ai/1.0{contact}"

    results: list[DoiVerificationResult] = []
    for idx, doi in enumerate(dois):
        results.append(verify_single_doi(doi, user_agent=user_agent, timeout=args.timeout))
        if idx + 1 < len(dois) and args.delay > 0:
            time.sleep(args.delay)

    print_summary(results)

    if args.csv_path:
        fieldnames = list(asdict(results[0]).keys())
        with args.csv_path.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=fieldnames)
            writer.writeheader()
            for r in results:
                writer.writerow(asdict(r))

    if args.json_path:
        args.json_path.write_text(
            json.dumps([asdict(r) for r in results], indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    unverified = sum(1 for r in results if not r.verified or r.is_retracted)
    return 1 if unverified > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
