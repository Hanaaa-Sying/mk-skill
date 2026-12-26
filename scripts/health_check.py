"""Read-only structural checks. Semantic review is separate."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import unquote

import yaml


def inspect(root, baseline=None, updates=None):
    root = Path(root).resolve()
    errors, review = [], []
    entry = root / "SKILL.md"
    if not entry.is_file():
        return {"errors": ["missing SKILL.md"], "review": []}
    files = [p for p in root.rglob("*")
             if ".git" not in p.relative_to(root).parts and p.is_file()]
    lines = 0
    for path in files:
        if not path.resolve().is_relative_to(root):
            errors.append(f"external file: {path.name}")
            continue
        if path.suffix.lower() not in {".md", ".json", ".py"}:
            continue
        try:
            body = path.read_text(encoding="utf-8-sig")
            if path == entry:
                lines = len(body.splitlines())
                header = re.match(r"\A---\n(.*?)\n---(?:\n|$)", body, re.S)
                meta = yaml.safe_load(header[1]) if header else None
                if not isinstance(meta, dict) or not all(
                    isinstance(meta.get(k), str) and meta[k].strip()
                    for k in ("name", "description")
                ):
                    errors.append("invalid frontmatter")
            if path.suffix == ".json":
                json.loads(body)
            if path.suffix == ".py":
                compile(body, str(path), "exec")
            if path.suffix == ".md":
                for dest in re.findall(r"\]\(([^)\n]+)\)", body):
                    local = unquote(dest.split("#")[0].strip("<>"))
                    if not local or re.match(r"^[a-zA-Z]+:", local):
                        continue
                    target = (path.parent / local).resolve()
                    if not target.is_relative_to(root) or not target.exists():
                        errors.append(f"{path.name}: invalid link {local}")
        except (ValueError, OSError, SyntaxError, yaml.YAMLError) as exc:
            errors.append(f"{path.name}: {exc}")
    previous = None
    if baseline:
        previous = len(Path(baseline).read_text(encoding="utf-8-sig").splitlines())
        if lines - previous >= 50 and lines > previous * 1.3:
            review.append("growth")
    if lines > 500:
        review.append("check prior structural review")
    if updates is not None and updates >= 5:
        review.append("update count")
    return dict(files=len(files), lines=lines, baseline=previous, updates=updates,
                errors=errors, review=review)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root")
    parser.add_argument("--baseline")
    parser.add_argument("--updates", type=int)
    result = inspect(**vars(parser.parse_args()))
    print(json.dumps(result, ensure_ascii=False))
    raise SystemExit(1 if result["errors"] else 2 if result["review"] else 0)

