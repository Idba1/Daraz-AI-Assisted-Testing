"""Write privacy-preserving records for the offline foundation suite."""

import json
import re
from datetime import UTC, datetime
from pathlib import Path
from uuid import uuid4


RESULTS_DIR = Path(__file__).resolve().parents[2] / "results" / "runs"
IDENTIFIER = re.compile(r"(?:FW|TC|AC|F|AUTH|API|EV)_[A-Z0-9_]+")


def utc_now():
    return datetime.now(UTC)


class RunRecorder:
    def __init__(self, target="offline"):
        self.target = target
        self.started = utc_now()
        self.run_id = f"{target}-{self.started:%Y%m%dT%H%M%SZ}-{uuid4().hex[:8]}"
        self.directory = RESULTS_DIR / self.run_id
        self.scenarios = []

    def record(self, tags, started, status, blocked_reason=None, evidence=(), observation=None):
        finished = utc_now()
        native_status = status.name
        academic_status = {
            "passed": "PASSED",
            "skipped": "SKIPPED",
            "untested": "NOT EXECUTED",
        }.get(native_status, "FAILED")
        failure_category = None
        reason = None
        if academic_status == "FAILED":
            failure_category = "assertion" if native_status == "failed" else "execution"
            reason = "See the offline Behave output."
        if blocked_reason:
            academic_status = "BLOCKED"
            failure_category = "configuration"
            reason = blocked_reason
        self.scenarios.append(
            {
                "run_id": self.run_id,
                "identifiers": sorted(tag for tag in set(tags) if IDENTIFIER.fullmatch(tag)),
                "target": self.target,
                "started_at": started.isoformat(),
                "finished_at": finished.isoformat(),
                "duration_seconds": round((finished - started).total_seconds(), 3),
                "native_status": native_status,
                "academic_status": academic_status,
                "failure_category": failure_category,
                "reason": reason,
                "evidence_ids": list(evidence),
                "observation": observation,
            }
        )

    def write(self):
        directory = self.directory
        directory.mkdir(parents=True, exist_ok=True)
        counts = dict.fromkeys(
            ("PASSED", "FAILED", "BLOCKED", "SKIPPED", "NOT EXECUTED"), 0
        )
        for scenario in self.scenarios:
            counts[scenario["academic_status"]] += 1
        payload = {
            "run_id": self.run_id,
            "started_at": self.started.isoformat(),
            "finished_at": utc_now().isoformat(),
            "counts": counts,
            "scenarios": self.scenarios,
        }
        (directory / "run.json").write_text(
            json.dumps(payload, indent=2) + "\n", encoding="utf-8"
        )
        lines = [f"# {self.run_id}", "", f"Target: {self.target}", ""]
        lines.extend(f"- {status}: {count}" for status, count in counts.items())
        (directory / "summary.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(f"Results: results/runs/{self.run_id}")
