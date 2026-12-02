#!/usr/bin/env python3
"""Translate the website's CV metadata into RenderCV's input schema."""

import argparse
from pathlib import Path

import yaml


def prepare_cv(source: Path, destination: Path) -> None:
    document = yaml.safe_load(source.read_text(encoding="utf-8"))
    cv = document["cv"]

    label = cv.pop("label", None)
    if label and not cv.get("headline"):
        cv["headline"] = label

    summary = cv.pop("summary", None)
    if summary:
        cv.setdefault("sections", {}).setdefault("Summary", [summary.strip()])

    address = cv.pop("address", None)
    if address:
        location = ", ".join(address[key] for key in ("city", "region") if address.get(key))
        if location:
            cv["location"] = location

    if not cv.get("email"):
        cv.pop("email", None)

    destination.write_text(yaml.safe_dump(document, sort_keys=False, allow_unicode=True), encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    prepare_cv(args.source, args.destination)
