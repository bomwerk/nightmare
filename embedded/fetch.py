#!/usr/bin/env python3
"""Fetch the pinned embedded projects. Nothing from them is copied into this repository.

Usage: python3 embedded/fetch.py [destination]
"""
import json
import subprocess
import sys
from pathlib import Path

DEFAULT_DESTINATION = Path.home() / ".cache" / "bomwerk-nightmare" / "embedded"


def git(directory, *arguments):
    completed = subprocess.run(
        ["git", "-C", str(directory), *arguments], check=True, capture_output=True, text=True
    )
    return completed.stdout.strip()


def main():
    destination = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_DESTINATION
    pins = json.loads((Path(__file__).parent / "pins.json").read_text(encoding="utf-8"))
    for pin in pins:
        checkout = destination / pin["id"]
        if not (checkout / ".git").is_dir():
            checkout.mkdir(parents=True, exist_ok=True)
            git(checkout, "init", "--quiet")
            git(checkout, "fetch", "--quiet", "--depth", "1", pin["repository"], pin["commit"])
            git(checkout, "checkout", "--quiet", "FETCH_HEAD")
        head = git(checkout, "rev-parse", "HEAD")
        if head != pin["commit"]:
            sys.exit(f"fetch: {checkout} is at {head}, expected {pin['commit']}")
        if git(checkout, "status", "--porcelain"):
            sys.exit(f"fetch: {checkout} has local changes; delete it and run again")
        print(f"{pin['id']}: {checkout} at {head}")


if __name__ == "__main__":
    main()
