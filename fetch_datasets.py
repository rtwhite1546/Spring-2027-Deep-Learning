"""Download the datasets this course's notebooks use into ./datasets/.

Run it from the repository folder (Python 3.9 or newer, nothing to install):

    python fetch_datasets.py              # every dataset
    python fetch_datasets.py --week 5     # only those used in Week 5
    python fetch_datasets.py --list       # what there is, and what is already here
    python fetch_datasets.py --check      # re-verify finished downloads

Datasets are never stored in this git repository. The list of them is
datasets.json, next to this script. Each entry says where a dataset comes from:

- kind "url" or "release": downloaded from that address.
- kind "library": the library downloads it itself the first time a notebook
  runs (torchvision, for example); this script only creates its folder.
- kind "manual": its license does not allow us to pass it on. The script tells
  you where to get it; put the downloaded file into datasets/ and run again.

Every download is checked against its SHA-256 checksum when the list has one.
A finished dataset leaves a small marker file (datasets/.<name>.done), so
running the script again skips it.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import sys
import tarfile
import urllib.request
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "datasets"
MANIFEST = HERE / "datasets.json"


def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def download(url: str, target: Path) -> None:
    """Download to target.part first, so a broken download never looks finished."""
    part = target.with_name(target.name + ".part")
    print(f"  downloading {url}")
    req = urllib.request.Request(url, headers={"User-Agent": "course-fetch-datasets"})
    with urllib.request.urlopen(req) as resp, open(part, "wb") as out:
        total = int(resp.headers.get("Content-Length") or 0)
        done = 0
        while True:
            block = resp.read(1 << 20)
            if not block:
                break
            out.write(block)
            done += len(block)
            if total:
                print(f"\r  {done >> 20} / {total >> 20} MB", end="", flush=True)
    print()
    part.replace(target)


def safe_members_tar(tar: tarfile.TarFile, into: Path):
    """Refuse archive entries that would land outside the target folder."""
    for m in tar.getmembers():
        dest = (into / m.name).resolve()
        if not dest.is_relative_to(into.resolve()) or m.issym() or m.islnk() or m.isdev():
            raise RuntimeError(f"unsafe entry in archive: {m.name}")
        yield m


def unpack(archive: Path, kind: str, into: Path) -> None:
    into.mkdir(parents=True, exist_ok=True)
    print(f"  unpacking {archive.name}")
    if kind == "zip":
        with zipfile.ZipFile(archive) as z:
            for name in z.namelist():
                dest = (into / name).resolve()
                if not dest.is_relative_to(into.resolve()):
                    raise RuntimeError(f"unsafe entry in archive: {name}")
            z.extractall(into)
    elif kind in ("tgz", "tar", "gz"):
        mode = "r:" if kind == "tar" else "r:gz"
        with tarfile.open(archive, mode) as t:
            t.extractall(into, members=safe_members_tar(t, into))
    else:
        raise RuntimeError(f"unknown unpack kind {kind}")


def archive_name(entry: dict) -> str:
    return entry["url"].rstrip("/").split("/")[-1].split("?")[0] or entry["name"]


def fetch(entry: dict) -> bool:
    """Make one dataset ready. True if it is ready afterwards."""
    name, dest = entry["name"], DATA / entry["dest"]
    marker = DATA / f".{name}.done"
    if marker.exists():
        print(f"{name}: already here")
        return True
    print(f"{name}:")
    kind = entry["kind"]
    if kind == "library":
        dest.mkdir(parents=True, exist_ok=True)
        print(f"  the notebook downloads it into {dest.relative_to(HERE)} the first time it runs")
        return True

    unpack_kind = entry.get("unpack", "none")
    # A file that is not unpacked is downloaded straight to its place.
    target = dest if unpack_kind == "none" else DATA / archive_name(entry)
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        if kind == "manual":
            print(f"  cannot be downloaded automatically: {entry.get('license', '')}")
            print(f"  get {archive_name(entry)} from {entry['url']}")
            print(f"  and put it at {target.relative_to(HERE)}")
            if entry.get("note"):
                print(f"  {entry['note']}")
            return False
        download(entry["url"], target)

    expected = entry.get("sha256")
    actual = sha256_of(target)
    if expected and actual != expected:
        print(f"  CHECKSUM MISMATCH: expected {expected}, got {actual}. Delete {target.name} and try again.")
        return False
    if not expected:
        print(f"  (no checksum listed; sha256 is {actual})")

    if unpack_kind != "none":
        staging = DATA / f".{name}.unpacking"
        if staging.exists():
            shutil.rmtree(staging)
        unpack(target, unpack_kind, staging)
        inner = staging / entry["archive_root"] if entry.get("archive_root") else staging
        if not inner.exists():
            print(f"  archive has no folder {entry['archive_root']}; left in {staging}")
            return False
        if dest.exists():
            shutil.rmtree(dest)
        inner.replace(dest)
        shutil.rmtree(staging, ignore_errors=True)
        target.unlink()
    marker.write_text(actual + "\n")
    print(f"  ready: {dest.relative_to(HERE)}")
    return True


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--week", type=int, action="append", help="only datasets used in this week (repeatable)")
    ap.add_argument("--list", action="store_true", help="list the datasets and whether they are here")
    ap.add_argument("--check", action="store_true", help="re-verify finished downloads that are single files")
    args = ap.parse_args()

    manifest = json.loads(MANIFEST.read_text())
    entries = manifest["datasets"]
    if args.week:
        entries = [e for e in entries if set(e.get("weeks", [])) & set(args.week)]
    DATA.mkdir(exist_ok=True)

    if args.list:
        for e in entries:
            state = "here" if (DATA / f".{e['name']}.done").exists() else "missing"
            weeks = ", ".join(str(w) for w in e.get("weeks", []))
            print(f"{e['name']:<20} {state:<8} weeks {weeks:<10} {e['kind']:<8} {e.get('license', '')}")
        return 0
    if args.check:
        bad = 0
        for e in entries:
            path = DATA / e["dest"]
            if e.get("unpack", "none") == "none" and path.exists() and e.get("sha256"):
                ok = sha256_of(path) == e["sha256"]
                bad += not ok
                print(f"{e['name']}: {'ok' if ok else 'CHECKSUM MISMATCH'}")
        return 1 if bad else 0

    missing = [e["name"] for e in entries if not fetch(e)]
    if missing:
        print(f"\nNot ready yet: {', '.join(missing)} (see the messages above).")
        return 1
    print("\nAll datasets ready.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
