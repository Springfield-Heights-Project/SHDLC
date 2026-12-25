#!/usr/bin/env python3
"""Unpack an EA DLC package so its files can be read or compared.

The source is a package .zip (holding the files 0 and 1) or a folder with those
two files. File names are lower-cased. The package itself is never changed."""
import argparse, io, os, sys, zipfile


def read_package(src):
    """Return the bytes of the files 0 and 1."""
    if os.path.isdir(src):
        return tuple(open(os.path.join(src, n), "rb").read() for n in "01")
    with zipfile.ZipFile(src) as z:
        names = {os.path.basename(n): n for n in z.namelist()}
        if "0" not in names or "1" not in names:
            raise ValueError(f"{src}: not a DLC package (no 0 and 1 files)")
        return z.read(names["0"]), z.read(names["1"])


def index_entries(data):
    """List (name, size) from file 0; needed only when 1 is not a zip."""
    f = io.BytesIO(data)
    num = lambda n: int.from_bytes(f.read(n), "big")
    text = lambda: f.read(num(1)).rstrip(b"\0").decode()
    if f.read(6) != b"BGrm\x03\x02":
        raise ValueError("unknown index format in file 0")
    f.read(7); text()
    for _ in range(num(2)):
        f.read(2); text(); f.read(5)
    out = []
    for _ in range(num(2)):
        f.read(2); name = text(); text(); f.read(num(1)); size = num(4); f.read(4)
        out.append((name, size))
    return out


def package_files(src):
    """Yield (name, bytes) for every file in the package."""
    index, data = read_package(src)
    if data[:2] == b"PK":
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for i in z.infolist():
                name = os.path.basename(i.filename)
                if name:
                    yield name, z.read(i)
    else:
        pos = 0
        for name, size in index_entries(index):
            yield os.path.basename(name.replace("\\", "/")), data[pos:pos + size]
            pos += size


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", help="package .zip, or folder with files 0 and 1")
    p.add_argument("output", help="new or empty folder")
    a = p.parse_args()
    if os.path.isdir(a.output) and os.listdir(a.output):
        sys.exit(f"{a.output} is not empty, nothing written")
    os.makedirs(a.output, exist_ok=True)
    n = 0
    for name, data in package_files(a.source):
        with open(os.path.join(a.output, name.lower()), "wb") as f:
            f.write(data)
        n += 1
    print(f"{n} files written to {a.output}")


if __name__ == "__main__":
    main()
