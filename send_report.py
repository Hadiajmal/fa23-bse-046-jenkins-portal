"""Sends test_report.json to the local receiver."""
import json
import os
import sys

import requests

with open("test_report.json") as f:
    payload = json.load(f)

url = os.environ.get("RECEIVER_URL", "http://host.docker.internal:5001").rstrip("/") + "/report"

try:
    resp = requests.post(url, json=payload, timeout=30)
    print(resp.status_code, resp.text)
    resp.raise_for_status()
except requests.RequestException as e:
    print("Could not send report to", url, "->", e)
    sys.exit(1)