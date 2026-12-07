"""Retrieve and verify the original files underlying the November 2026 RDC tables."""

import argparse
import csv
import hashlib
import io
from pathlib import Path
import sys
import tempfile
from urllib.error import URLError
from urllib.request import Request, urlopen
from zipfile import ZipFile, BadZipFile


MANIFEST = Path(__file__).with_name("sources.csv")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def get_source(row, directory):
    destination = (directory / row["file"]).resolve()
    if directory not in destination.parents:
        raise ValueError("Source path is outside the specified output directory")
    if destination.exists():
        if digest(destination.read_bytes()) != row["sha256"]:
            raise ValueError(f"Existing file differs from snapshot: {destination}")
        return

    request = Request(row["url"], headers={"User-Agent": "Appendix-A-RDC-data/1.0"})
    with urlopen(request, timeout=90) as response:
        data = response.read()
    if row["url"].endswith("/supplementaryFiles"):
        with ZipFile(io.BytesIO(data)) as bundle:
            members = [name for name in bundle.namelist() if Path(name).name == destination.name]
            if len(members) != 1:
                raise ValueError(f"Expected one archive member named {destination.name}")
            data = bundle.read(members[0])
    if digest(data) != row["sha256"]:
        raise ValueError(f"Response differs from the November 2026 snapshot: {row['url']}")

    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=destination.parent, delete=False) as handle:
        temporary = Path(handle.name)
    try:
        temporary.write_bytes(data)
        temporary.replace(destination)
    finally:
        temporary.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="directory for downloaded raw source files")
    parser.add_argument("source_ids", nargs="*", help="source IDs to retrieve (default: all 50)")
    args = parser.parse_args()
    with MANIFEST.open(encoding="utf-8", newline="") as stream:
        sources = {row["source_id"]: row for row in csv.DictReader(stream)}
    unknown = sorted(set(args.source_ids) - sources.keys())
    if unknown:
        parser.error("Unknown source IDs: " + ", ".join(unknown))
    directory = args.directory.resolve()
    failed = False
    for source_id in args.source_ids or sources:
        try:
            get_source(sources[source_id], directory)
        except (OSError, URLError, ValueError, BadZipFile) as error:
            print(f"{source_id}: {error}", file=sys.stderr)
            failed = True
        else:
            print(f"{source_id}: verified")
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
