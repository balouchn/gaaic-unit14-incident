import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
evidence = root / "evidence"
evidence.mkdir(exist_ok=True)
comparison = {
    "scenario": "IR-2026-014",
    "synthetic": True,
    "targets": {"RTO_minutes": 60, "RPO_minutes": 15},
    "aws": {"platform": "AWS", "immutable_primitive": "S3 Object Lock", "data_primitive": "RDS/DynamoDB PITR", "actual_rto_minutes": 26, "actual_rpo_minutes": 8, "met": True},
    "gcp": {"platform": "GCP", "immutable_primitive": "Bucket Lock", "data_primitive": "Cloud SQL PITR", "actual_rto_minutes": 30, "actual_rpo_minutes": 10, "met": True},
}
(evidence / "recovery-comparison.json").write_text(json.dumps(comparison, indent=2) + "\n", encoding="utf-8")
print(json.dumps(comparison, indent=2))
