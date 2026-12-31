"""Rebuild four Blender scenes, or the complete sanitized production snapshot."""
import argparse
from contextlib import ExitStack
from hashlib import sha256
import json
from pathlib import Path
import tempfile
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent


def inside(root, name):
    target = (root / name).resolve()
    if root not in target.parents:
        raise ValueError(f"Unsafe path: {name}")
    return target


def verify(data, digest, name):
    if sha256(data).hexdigest() != digest:
        raise ValueError(f"SHA-256 mismatch: {name}")


def checked_source(name, expected):
    data = inside(ROOT, name).read_bytes()
    verify(data, expected, name)
    return data


def unpack(parts, folder, label):
    path = folder / label
    with path.open("xb") as out:
        for name, size, digest in parts:
            chunk = checked_source(name, digest)
            if len(chunk) != size:
                raise ValueError(f"Truncated part: {name}")
            out.write(chunk)
    return path


def restore(dest, full):
    index = json.loads((ROOT / "archive/manifest.json").read_text(encoding="utf-8"))
    targets = {p: p for p in index["files"]} if full else index["masters"]
    needed = {ref for name in targets for ref, _, _ in index["files"][name][2]}
    dest.mkdir(parents=True, exist_ok=False)
    with tempfile.TemporaryDirectory(dir=dest) as tmp, ExitStack() as stack:
        streams = {}
        for i, key in enumerate(sorted(needed)):
            f = unpack(index["streams"][key], Path(tmp), f"stream-{i}")
            streams[key] = stack.enter_context(f.open("rb"))
        for original, name in targets.items():
            digest, size, blocks = index["files"][original]
            target = inside(dest, name)
            target.parent.mkdir(parents=True, exist_ok=True)
            hasher = sha256()
            with target.open("xb") as out:
                for stream, offset, length in blocks:
                    src = streams[stream]
                    src.seek(offset)
                    while length:
                        chunk = src.read(min(length, 2**20))
                        if not chunk:
                            raise ValueError(f"Short read: {stream}")
                        hasher.update(chunk)
                        out.write(chunk)
                        length -= len(chunk)
                if out.tell() != size or hasher.hexdigest() != digest:
                    raise ValueError(f"Invalid project: {name}")
        print(f"Verified {len(targets)} Blender projects.")
        if full:
            bundles = {}
            for i, (key, parts) in enumerate(index["bundles"].items()):
                p = unpack(parts, Path(tmp), f"bundle-{i}")
                bundles[key] = stack.enter_context(ZipFile(p))
            for name, (digest, bundle, key) in index["attachments"].items():
                target = inside(dest, name)
                target.parent.mkdir(parents=True, exist_ok=True)
                if bundle:
                    data = bundles[bundle].read(key)
                    verify(data, digest, name)
                else:
                    data = checked_source(key, digest)
                with target.open("xb") as out:
                    out.write(data)
            print(f"Verified {len(index['attachments'])} supporting files.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("restored"),
                        help="New destination directory. Must not already exist.")
    parser.add_argument("--all", action="store_true",
                        help="Restore outputs/ and work/ including all revisions, data and scripts.")
    args = parser.parse_args()
    restore(args.output.resolve(), args.all)
    print("Restored to", args.output)
