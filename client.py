"""Lists users or invoices from the Workspace API."""
import json
import os
import sys
import urllib.request
from pathlib import Path


def settings():
    return json.loads(Path(__file__).with_name("config.json").read_text())


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("users", "invoices"):
        sys.exit("usage: client.py users|invoices")
    s = settings()
    key = os.environ.get("WORKSPACE_API_KEY")
    if not key:
        sys.exit("Set WORKSPACE_API_KEY to your own key. Do not use the key in config.json.")
    request = urllib.request.Request(f"{s['api_base']}/{sys.argv[1]}", headers={"X-Api-Key": key})
    with urllib.request.urlopen(request, timeout=10) as response:
        print(json.dumps(json.load(response), indent=2))


if __name__ == "__main__":
    main()
