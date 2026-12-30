"""Export English-only JSON and reject source script in distribution files."""
from pathlib import Path
import json
import re

def english(value):
    if isinstance(value, list):
        return [english(item) for item in value]
    if isinstance(value, dict):
        return {key: english(item) for key, item in value.items()
                if key.lower() not in {"jp", "ja", "japanese"}}
    return value

if __name__ == "__main__":
    root = Path("work/translation/en")
    files = sorted(root.glob("*.en.json"))
    if not files:
        raise SystemExit("No English translation files")
    for path in files:
        original = path.read_text(encoding="utf-8")
        data = json.loads(original)
        export = english(data)
        if re.search(r"[\u3040-\u30ff\u3400-\u9fff\uff66-\uff9f]", json.dumps(export, ensure_ascii=False)):
            raise SystemExit(f"Source text still present in {path}")
        if export != data:
            raise SystemExit(f"Remove source fields from {path} before committing")
        print("English only", path)
