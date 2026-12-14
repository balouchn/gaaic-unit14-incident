import json
from pathlib import Path


def health():
    return {"service": "Northstar Dispatch Portal", "status": "healthy"}


def load_manifest():
    manifest_path = Path(__file__).with_name("dependency-manifest.json")
    return json.loads(manifest_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    print(json.dumps(health(), sort_keys=True))
