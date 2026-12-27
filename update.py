#!/usr/bin/env python3
"""Accumulate GitHub traffic (kept by GitHub for 14 days only) into traffic.json."""
import json
import os
import sys
import urllib.request
from datetime import datetime, timezone


def merge_traffic(saved, api_response, list_key):
    """Merge one API response ("views" or "clones") into its saved section."""
    # The API value replaces the saved day; days outside the API window stay untouched
    for day in api_response[list_key]:
        saved["daily"][day["timestamp"][:10]] = {"count": day["count"], "uniques": day["uniques"]}
    # All-time total, and GitHub's own unique count for the last 14 days
    saved["total"] = sum(day["count"] for day in saved["daily"].values())
    saved["unique_14d"] = api_response["uniques"]
    return saved


def fetch_traffic(repository, token, list_key):
    """Return the traffic API response for "views" or "clones"."""
    request = urllib.request.Request(
        f"https://api.github.com/repos/{repository}/traffic/{list_key}",
        headers={"Authorization": f"Bearer {token}", "Accept": "application/vnd.github+json"},
    )
    # HTTP errors are raised so that the workflow run fails visibly
    with urllib.request.urlopen(request) as response:
        return json.load(response)


def main():
    """Update traffic.json with the latest views and clones."""
    # The traffic API needs a token the default GITHUB_TOKEN cannot provide
    token = os.environ.get("TRAFFIC_TOKEN")
    if not token:
        sys.exit("Error: the repository secret TRAFFIC_TOKEN is missing.")
    repository = os.environ["GITHUB_REPOSITORY"]

    with open("traffic.json", encoding="utf-8") as traffic_file:
        traffic = json.load(traffic_file)

    # Merge both sections and keep the days in date order
    for list_key in ("views", "clones"):
        section = merge_traffic(traffic[list_key], fetch_traffic(repository, token, list_key), list_key)
        section["daily"] = dict(sorted(section["daily"].items()))
    traffic["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    with open("traffic.json", "w", encoding="utf-8") as traffic_file:
        json.dump(traffic, traffic_file, indent=2)
        traffic_file.write("\n")


if __name__ == "__main__":
    main()
