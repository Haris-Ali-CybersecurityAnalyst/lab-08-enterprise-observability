#!/usr/bin/env python3
"""Run every dashboard query against a live Prometheus and fail if one is empty.

Usage: tests/check_dashboard.py http://localhost:9090
"""

import json
import sys
import urllib.parse
import urllib.request
from pathlib import Path


def main(base: str) -> int:
    path = Path(__file__).resolve().parents[1] / "grafana/linux-fleet.json"
    panels = json.loads(path.read_text())["panels"]
    empty = 0
    for panel in panels:
        for target in panel["targets"]:
            query = urllib.parse.urlencode({"query": target["expr"].replace("$node", ".*")})
            with urllib.request.urlopen(f"{base}/api/v1/query?{query}", timeout=10) as reply:
                rows = json.load(reply)["data"]["result"]
            empty += not rows
            print(f"{'ok   ' if rows else 'EMPTY'} {panel['title']}: {len(rows)} series")
    return 1 if empty else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1]))
