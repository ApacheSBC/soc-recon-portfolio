"""Offline checks for documentation structure and Git blob consistency."""
import hashlib
import json
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
HEX = re.compile(r"[0-9a-f]{40}")
EVIDENCE_IDS = {"D01", "D02", *(f"E{i:02}" for i in range(1, 24) if i not in (5, 6)),
                "E05A", "E05B", "E06A", "E06B"}
FINDING_IDS = {f"F{i:02}" for i in range(1, 8)}


def safe_path(root, relative):
    p = Path(relative)
    if p.is_absolute() or ".." in p.parts or not relative:
        raise ValueError(f"Unsafe relative path: {relative}")
    result = (root / p).resolve()
    if not result.is_relative_to(root.resolve()):
        raise ValueError(f"Path outside repository: {relative}")
    return result


def blob_sha(path):
    data = path.read_bytes()
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data,
                        usedforsecurity=False).hexdigest()


def load_list(root, name, key):
    value = json.loads((root / "docs" / name).read_text(encoding="utf-8"))
    if value.get("schema_version") != 1 or not isinstance(value.get(key), list):
        raise ValueError(f"Invalid document schema: {name}")
    return value[key]


def unique_ids(rows, expected, label):
    ids = [row["id"] for row in rows]
    if len(set(ids)) != len(ids) or set(ids) != expected:
        raise ValueError(f"Duplicate or missing {label} IDs")
    return set(ids)


def verify(root):
    root = root.resolve()
    evidence = load_list(root, "evidence-index.json", "evidence")
    evidence_ids = unique_ids(evidence, EVIDENCE_IDS, "evidence")
    paths = set()
    for entry in evidence:
        path = safe_path(root, entry["path"])
        if path in paths or not path.is_file():
            raise ValueError(f"Duplicate or missing evidence file: {entry['id']}")
        paths.add(path)
        if not HEX.fullmatch(entry["git_blob_sha"]) or blob_sha(path) != entry["git_blob_sha"]:
            raise ValueError(f"Evidence hash mismatch: {entry['id']}")
        if "original_git_blob_sha" in entry and not HEX.fullmatch(entry["original_git_blob_sha"]):
            raise ValueError(f"Invalid historical blob ID: {entry['id']}")
        if not all(isinstance(entry.get(k), str) and entry[k] for k in ("kind","status","note")):
            raise ValueError(f"Missing evidence metadata: {entry['id']}")
    actual = {p.resolve() for p in (root / "Recon").rglob("*") if p.is_file()}
    if paths != actual:
        raise ValueError("Evidence inventory does not match the retained source collection")
    findings = load_list(root, "findings.json", "findings")
    unique_ids(findings, FINDING_IDS, "finding")
    covered = set()
    case = (root / "docs/case-study.md").read_text(encoding="utf-8")
    for row in findings:
        fid = row["id"]
        refs = row["evidence_ids"]
        if not isinstance(refs, list) or not refs or len(refs) != len(set(refs)) or not set(refs) <= evidence_ids:
            raise ValueError(f"Invalid evidence reference: {fid}")
        covered.update(refs)
        if row.get("confidence") not in {"higher", "moderate", "limited"}:
            raise ValueError(f"Invalid confidence: {fid}")
        if not all(isinstance(row.get(k), str) and row[k] for k in
                   ("title", "observation", "limitations", "proposed_action")) or fid not in case:
            raise ValueError(f"Incomplete or undocumented finding: {fid}")
    if not {i for i in evidence_ids if i.startswith("E") and i != "E01"} <= covered:
        raise ValueError("Relevant screenshot evidence missing from findings")
    docs = [root / "README.md", *sorted((root / "docs").glob("*.md"))]
    for doc in docs:
        for target in re.findall(r"\]\(([^)]+)\)", doc.read_text(encoding="utf-8")):
            url = urlsplit(target.strip("<>"))
            if url.scheme or url.netloc or not url.path:
                continue
            resolved = safe_path(doc.parent, unquote(url.path))
            if not resolved.is_file():
                raise ValueError(f"Missing local link in {doc.name}: {target}")
    return len(evidence), len(findings)


if __name__ == "__main__":
    try:
        evidence_count, finding_count = verify(ROOT)
    except (ValueError, KeyError, TypeError, OSError) as exc:
        print(f"Validation failed: {exc}", file=sys.stderr)
        sys.exit(1)
    print(f"PASS: {evidence_count} evidence files, {finding_count} findings; local links and Git blob identifiers verified.")
    print("Offline documentation validation only; not a live security assessment or historic secret clearance.")
