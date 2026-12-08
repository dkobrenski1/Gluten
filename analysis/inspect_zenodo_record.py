#!/usr/bin/env python3
"""Inspect and optionally download files from the Jones et al. 2026 Zenodo record.

Default behavior is metadata-only. Large files are never downloaded unless
--download is explicitly supplied. The script records names, sizes and checksums
so downstream parsing can be based on the actual deposited file inventory.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

import requests

RECORD_ID = "20721145"
API_URL = f"https://zenodo.org/api/records/{RECORD_ID}"


def human_size(n: int) -> str:
    value = float(n)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if value < 1024 or unit == "TB":
            return f"{value:.1f} {unit}"
        value /= 1024
    return f"{value:.1f} TB"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true",
                        help="download files after listing them")
    parser.add_argument("--file", action="append", default=[],
                        help="exact file key to download; repeatable; defaults to all files")
    parser.add_argument("--output", type=Path, default=Path("data/raw/jones_2026"),
                        help="download directory (default: data/raw/jones_2026)")
    parser.add_argument("--metadata", type=Path,
                        help="optional path to save the complete Zenodo metadata JSON")
    args = parser.parse_args()

    response = requests.get(API_URL, timeout=60)
    response.raise_for_status()
    record = response.json()

    metadata = {
        "record_id": RECORD_ID,
        "doi": record.get("doi"),
        "title": record.get("metadata", {}).get("title"),
        "publication_date": record.get("metadata", {}).get("publication_date"),
        "creators": record.get("metadata", {}).get("creators", []),
        "related_identifiers": record.get("metadata", {}).get("related_identifiers", []),
        "files": [
            {
                "key": f.get("key"),
                "size": f.get("size"),
                "checksum": f.get("checksum"),
                "download_url": f.get("links", {}).get("self"),
            }
            for f in record.get("files", [])
        ],
    }

    print(f"Record: {metadata['title']}")
    print(f"DOI: {metadata['doi']}")
    print(f"Publication date: {metadata['publication_date']}")
    print("\nDeposited files:")
    for item in metadata["files"]:
        print(f"- {item['key']} | {human_size(item['size'] or 0)} | {item['checksum']}")

    if args.metadata:
        args.metadata.parent.mkdir(parents=True, exist_ok=True)
        args.metadata.write_text(json.dumps(metadata, indent=2), encoding="utf-8")
        print(f"\nMetadata saved to: {args.metadata}")

    if not args.download:
        print("\nMetadata-only inspection complete. Re-run with --download to fetch files.")
        return 0

    available = {f["key"]: f for f in metadata["files"]}
    selected = args.file or list(available)
    unknown = [name for name in selected if name not in available]
    if unknown:
        parser.error("Unknown file key(s): " + ", ".join(unknown))

    args.output.mkdir(parents=True, exist_ok=True)
    for key in selected:
        item = available[key]
        url = item["download_url"]
        if not url:
            print(f"Skipping {key}: no direct download URL", file=sys.stderr)
            continue
        destination = args.output / Path(urlparse(url).path).name
        if destination.exists() and destination.stat().st_size == item["size"]:
            print(f"Already present: {destination}")
            continue
        print(f"Downloading {key} ({human_size(item['size'] or 0)}) ...")
        with requests.get(url, stream=True, timeout=(30, 180)) as download:
            download.raise_for_status()
            with destination.open("wb") as handle:
                for chunk in download.iter_content(chunk_size=1024 * 1024):
                    if chunk:
                        handle.write(chunk)
        actual = destination.stat().st_size
        if item["size"] is not None and actual != item["size"]:
            raise RuntimeError(
                f"Size mismatch for {key}: expected {item['size']}, got {actual}"
            )
        print(f"Saved: {destination} ({human_size(actual)})")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
