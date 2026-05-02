#!/usr/bin/env python3
"""
fetch_figures.py — Idempotently download figures listed in book/figures/manifest.tsv.

Sources:
- ndl                  : ndl image <PID> --page N --size 1200,
- chronicling-america  : chronicling-america meta <page_id> --json → image_url

Each row's `out_path` is relative to repo root (book/figures/<chapter>/<id>.jpg).

Run from repo root: python3 site/scripts/fetch_figures.py
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import subprocess
import sys
from pathlib import Path
import urllib.request

UA = "rosanjin-book-fetch/0.1 (+https://github.com/; contact via repo issues)"


def _get(url: str) -> bytes:
    """GET with UA header. Retries on IncompleteRead by streaming chunks."""
    try:
        import requests  # type: ignore[import-not-found]
        r = requests.get(url, headers={"User-Agent": UA, "Accept": "*/*"}, timeout=60, stream=True)
        r.raise_for_status()
        chunks = []
        for chunk in r.iter_content(chunk_size=65536):
            if chunk:
                chunks.append(chunk)
        return b"".join(chunks)
    except ImportError:
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
        with urllib.request.urlopen(req, timeout=60) as resp:
            buf = bytearray()
            while True:
                chunk = resp.read(65536)
                if not chunk:
                    break
                buf.extend(chunk)
            return bytes(buf)

REPO_ROOT = Path(__file__).resolve().parents[2]
MANIFEST = REPO_ROOT / "book" / "figures" / "manifest.tsv"


def run(cmd: list[str], **kwargs) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, check=True, capture_output=True, text=True, **kwargs)


def verify_ndl_rights(pid: str) -> str:
    proc = run(["ndl", "--json", "meta", pid])
    data = json.loads(proc.stdout)
    rights = data.get("rights", "")
    if rights not in ("PDM", "保護期間満了"):
        raise RuntimeError(f"NDL PID {pid} rights={rights!r} (not PDM/保護期間満了)")
    return rights


def fetch_ndl(pid: str, page: int, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ndl", "image", pid, "--page", str(page), "--size", "1200,", "--out", str(out_path)]
    run(cmd)


def fetch_chronicling_america(page_id: str, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    proc = run(["chronicling-america", "--json", "meta", page_id])
    meta = json.loads(proc.stdout)
    image_url = meta.get("image_url") or meta.get("jp2_url") or meta.get("pdf_url")
    if not image_url:
        raise RuntimeError(f"no image_url in CA meta for {page_id!r}: keys={list(meta.keys())}")
    if image_url.endswith(".pdf"):
        import pypdfium2 as pdfium
        pdf_tmp = out_path.with_suffix(".pdf")
        pdf_tmp.write_bytes(_get(image_url))
        pdf = pdfium.PdfDocument(str(pdf_tmp))
        page = pdf[0]
        bitmap = page.render(scale=200 / 72.0)
        pil = bitmap.to_pil()
        pil.save(out_path, format="JPEG", quality=85, optimize=True)
        pdf.close()
        pdf_tmp.unlink(missing_ok=True)
    else:
        out_path.write_bytes(_get(image_url))


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--dry-run", action="store_true", help="report planned actions without downloading")
    ap.add_argument("--force", action="store_true", help="re-fetch even if out_path exists")
    args = ap.parse_args()

    if not MANIFEST.exists():
        print(f"manifest not found: {MANIFEST}", file=sys.stderr)
        return 1

    rows = list(csv.DictReader(MANIFEST.open(encoding="utf-8"), delimiter="\t"))
    print(f"manifest: {len(rows)} rows")

    errors = 0
    for row in rows:
        out = REPO_ROOT / "book" / row["out_path"]
        skip = out.exists() and not args.force
        marker = "skip" if skip else "fetch"
        print(f"[{marker}] {row['id']} ({row['source_tool']} {row['source_id']}) → {out.relative_to(REPO_ROOT)}")
        if args.dry_run or skip:
            continue
        try:
            if row["source_tool"] == "ndl":
                rights = verify_ndl_rights(row["source_id"])
                if rights != row["rights"]:
                    print(f"  note: manifest rights={row['rights']!r} differs from NDL meta rights={rights!r}")
                fetch_ndl(row["source_id"], int(row["page"]), out)
            elif row["source_tool"] == "chronicling-america":
                fetch_chronicling_america(row["source_id"], out)
            else:
                raise RuntimeError(f"unknown source_tool: {row['source_tool']!r}")
            size = out.stat().st_size
            print(f"  ok ({size:,} bytes)")
        except subprocess.CalledProcessError as e:
            errors += 1
            print(f"  FAIL: {e}\n  stderr: {e.stderr.strip()[:300] if e.stderr else ''}")
        except Exception as e:
            errors += 1
            print(f"  FAIL: {e}")

    if errors:
        print(f"\n{errors} error(s)", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
