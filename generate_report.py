"""Builds test_report.json from the real pytest results (report.json)."""
import json
import os
from datetime import datetime, timezone

with open("report.json") as f:
    r = json.load(f)

tests = []
for t in r.get("tests", []):
    msg = None
    if t["outcome"] != "passed":
        msg = (t.get("call", {}).get("longrepr") or "failed")[:500]
    tests.append({
        "name": t["nodeid"],
        "result": t["outcome"],
        "failure_message": msg,
    })

s = r.get("summary", {})
failed = s.get("failed", 0) + s.get("error", 0)

report = {
    "job_name": os.environ.get("JOB_NAME"),
    "build_number": os.environ.get("BUILD_NUMBER"),
    "build_url": os.environ.get("BUILD_URL"),
    "commit_sha": os.environ.get("GIT_COMMIT"),
    "branch": os.environ.get("GIT_BRANCH"),
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "total": s.get("total", 0),
    "passed": s.get("passed", 0),
    "failed": failed,
    "overall_status": "PASSED" if failed == 0 and s.get("total", 0) > 0 else "FAILED",
    "tests": tests,
}

with open("test_report.json", "w") as f:
    json.dump(report, f, indent=2)

print("test_report.json created:", report["overall_status"],
      "(total=%s passed=%s failed=%s)" % (report["total"], report["passed"], report["failed"]))
