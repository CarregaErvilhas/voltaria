#!/usr/bin/env python3
"""Compares the plugin that Claude's directory serves with the head of the `marketplace` branch.

The directory has no status API or webhook for its review: a version that it refuses only shows in
the developer portal, behind a login. What anyone can read, without an account, is the commit it
serves, in the list that Claude Code prints:

    claude plugin list --json --available > listing.json

It compares commits, not release tags: a release that leaves the plugin as it was, or that fails
before it updates the branch, isn't late in the directory.

Prints key=value lines (directory-check.yml sends them to $GITHUB_OUTPUT):

    state      live     the directory serves the head of the branch
               waiting  it doesn't yet, and the commit is younger than --grace-hours
               behind   it doesn't, and the commit is older: refused, held for a reviewer, or
                        waiting for someone to publish it. From here they all look the same
               missing  the directory has other plugins, but not this one
    expected_version, expected_sha, hours   the head of the branch, and its age
    served_version, served_sha              what the directory serves ("none" when missing)

Exits 1, with no state, when the list can't be read or has no directory in it: that says nothing
about the plugin.

Usage: scripts/check-directory.py LISTING.json [--ref FETCH_HEAD] [--grace-hours 2]
       (run from the repo, with the marketplace branch fetched; stdlib only)
"""
import argparse
import json
import re
import subprocess
import sys
import time

MARKETPLACE = "anthropic-plugin-directory"
PLUGIN_ID = f"voltaria@{MARKETPLACE}"
SHA = re.compile(r"[0-9a-f]{40}")
VERSION = re.compile(r"\d+\.\d+\.\d+")


class Unreadable(Exception):
    """The list says nothing about the plugin, one way or the other."""


def served(text):
    """(version, sha) the directory serves, or None when it lists other plugins but not this one."""
    try:
        listing = json.loads(text)
    except ValueError as error:
        raise Unreadable(f"the list isn't JSON: {error}") from error
    available = listing.get("available") if isinstance(listing, dict) else None
    entries = [e for e in available or [] if isinstance(e, dict) and e.get("marketplaceName") == MARKETPLACE]
    if not entries:
        raise Unreadable(f"the list has no plugin from {MARKETPLACE}")
    entry = next((e for e in entries if e.get("pluginId") == PLUGIN_ID), None)
    if entry is None:
        return None
    source = entry.get("source")
    sha = source.get("sha") if isinstance(source, dict) else None
    version = entry.get("version")
    if not isinstance(sha, str) or not SHA.fullmatch(sha):
        raise Unreadable(f"{PLUGIN_ID} has no commit in the list")
    # The version is only for the reader: the commit is what counts.
    return (version if isinstance(version, str) and VERSION.fullmatch(version) else "unknown"), sha


def state(found, expected_sha, hours, grace_hours):
    if found is None:
        return "missing"
    if found[1] == expected_sha:
        return "live"
    return "waiting" if hours < grace_hours else "behind"


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout.strip()


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("listing")
    parser.add_argument("--ref", default="FETCH_HEAD", help="the head of the marketplace branch")
    parser.add_argument("--grace-hours", type=float, default=2)
    args = parser.parse_args()

    expected_sha, committed = git("log", "-1", "--format=%H %ct", args.ref).split()
    expected_version = json.loads(git("show", f"{expected_sha}:.claude-plugin/plugin.json"))["version"]
    if not VERSION.fullmatch(expected_version):
        sys.exit(f"{args.ref}: plugin.json has version {expected_version!r}")
    hours = max(0, time.time() - int(committed)) / 3600
    try:
        with open(args.listing, encoding="utf-8") as f:
            found = served(f.read())
    except Unreadable as error:
        sys.exit(f"{args.listing}: {error}")
    served_version, served_sha = found or ("none", "none")
    print(f"state={state(found, expected_sha, hours, args.grace_hours)}")
    print(f"expected_version={expected_version}\nexpected_sha={expected_sha}\nhours={int(hours)}")
    print(f"served_version={served_version}\nserved_sha={served_sha}")


if __name__ == "__main__":
    main()
