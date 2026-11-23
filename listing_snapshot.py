#!/usr/bin/env python3
"""
listing_snapshot.py — ListingSnapshot (SudarshanTechLabs)

Versions your Play/App Store listing text over time and diffs changes. Point it at a file or
a folder of listing text (title.txt, short.txt, full.txt, whatever). Stdlib only.

Store: ~/Documents/ListingSnapshots/<app>/<timestamp>/

Usage:
  python3 listing_snapshot.py snap <file_or_dir> --app MyApp
  python3 listing_snapshot.py diff --app MyApp          # diff latest two snapshots
  python3 listing_snapshot.py list --app MyApp
  python3 listing_snapshot.py --about
"""
import re
import sys
import shutil
import difflib
import argparse
from pathlib import Path
from datetime import datetime

STORE = Path.home() / "Documents" / "ListingSnapshots"
ABOUT = ("\n  ListingSnapshot v1.0\n  Author:  Sudarshan Chaudhari\n  Company: SudarshanTechLabs\n"
         "  © 2026 SudarshanTechLabs. All rights reserved.\n  sunny.sudarshan@gmail.com\n")


SAFE_APP = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")


def app_dir(app):
    # --app is a single folder name under STORE, never a path
    if not SAFE_APP.fullmatch(app):
        print(f"invalid --app name: {app!r} (letters, digits, . _ - only)"); sys.exit(1)
    return STORE / app


def snaps(app):
    d = app_dir(app)
    return sorted(p for p in d.iterdir() if p.is_dir()) if d.is_dir() else []


def snap(a):
    src = Path(a.path)
    if not src.exists():
        print(f"not found: {src}"); sys.exit(1)
    files = [f for f in sorted(src.rglob("*")) if f.is_file()] if src.is_dir() else [src]
    if not files:
        print(f"no files to snapshot in {src}"); sys.exit(1)
    base = app_dir(a.app) / datetime.now().strftime("%Y%m%d-%H%M%S")
    dest, n = base, 0
    while True:
        try:
            dest.mkdir(parents=True)
            break
        except FileExistsError:
            n += 1
            dest = base.with_name(f"{base.name}-{n}")
    for f in files:
        rel = f.relative_to(src) if src.is_dir() else Path(f.name)
        (dest / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(f, dest / rel)
    print(f"  ✓ snapshot {a.app} → {dest} ({len(files)} files)")


def read_all(d: Path) -> dict:
    return {f.relative_to(d).as_posix(): f.read_text(errors="replace")
            for f in sorted(d.rglob("*")) if f.is_file()}


def diff(a):
    s = snaps(a.app)
    if len(s) < 2:
        print(f"  need 2+ snapshots for {a.app} (have {len(s)})"); return
    old, new = read_all(s[-2]), read_all(s[-1])
    print(f"\n  {a.app}: {s[-2].name} → {s[-1].name}\n")
    changed = False
    for name in sorted(set(old) | set(new)):
        o = old.get(name, "").splitlines()
        n = new.get(name, "").splitlines()
        d = list(difflib.unified_diff(o, n, lineterm="", fromfile=name, tofile=name))
        if d:
            changed = True
            for line in d:
                print("  " + line)
            print()
    if not changed:
        print("  no changes.\n")


def main():
    if "--about" in sys.argv:
        print(ABOUT); return
    ap = argparse.ArgumentParser(description="ListingSnapshot — version listing text")
    sub = ap.add_subparsers(dest="cmd", required=True)
    ps = sub.add_parser("snap"); ps.add_argument("path"); ps.add_argument("--app", required=True)
    pd = sub.add_parser("diff"); pd.add_argument("--app", required=True)
    pl = sub.add_parser("list"); pl.add_argument("--app", required=True)
    a = ap.parse_args()
    if a.cmd == "snap":
        snap(a)
    elif a.cmd == "diff":
        diff(a)
    else:
        for s in snaps(a.app):
            print("  " + s.name)


if __name__ == "__main__":
    main()
