#!/usr/bin/env python3
"""Turn an event's limited-time packages into folders that tstodlc can compile.

For every package in EA's event folder whose name contains one of the --match
texts, creates <output>/<package name without revision>/ with its files.
Existing folders are skipped, and EA's packages are never changed."""
import argparse, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from unpack_dlc import package_files

NAME = re.compile(r"^(.+-(?:ipad3|ipad|retina|iphone|100|50|25))-r(\d+)-[^-]+\.zip$", re.I)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", help="EA's event folder with the package zips")
    p.add_argument("output", help="assets folder of the event, e.g. Resources/dlc/THOH2018")
    p.add_argument("--match", nargs="+", default=["_LTD"], help="texts to look for (default: _LTD)")
    p.add_argument("--dry-run", action="store_true", help="only list the packages")
    a = p.parse_args()
    newest = {}
    for f in os.listdir(a.source):
        m = NAME.match(f)
        if m and any(t.lower() in f.lower() for t in a.match):
            newest[m[1]] = max(newest.get(m[1], (0, "")), (int(m[2]), f))
    if not newest:
        sys.exit("no matching packages found")
    for folder, (_, f) in sorted(newest.items()):
        target = os.path.join(a.output, folder)
        if a.dry_run or os.path.exists(target):
            print(f"{folder}  <- {f}" + ("" if a.dry_run else "  (already there, skipped)"))
            continue
        files = list(package_files(os.path.join(a.source, f)))
        os.makedirs(target)
        for name, data in files:
            with open(os.path.join(target, name), "wb") as out:
                out.write(data)
        print(f"{folder}  <- {f}  ({len(files)} files)")


if __name__ == "__main__":
    main()
