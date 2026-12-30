"""从三卷还原苏州平江路精修工程。Python 3.8+，仅使用标准库。"""
from pathlib import Path
import hashlib
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "outputs" / "Suzhou-v2.blend"
EXPECTED = "00aeaa80c427f2622fee7adea5d9e4c3ab5cbe239bde091db8efbe267345e52f"


def digest(path, dest=None):
    hasher = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            hasher.update(block)
            if dest is not None:
                dest.write(block)
    return hasher.hexdigest()


def main():
    hashes = {}
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        check, name = line.split("  ", 1)
        if Path(name).is_absolute() or ".." in Path(name).parts:
            raise SystemExit("清单路径异常")
        hashes[name] = check
    if sys.argv[1:] == ["--check"]:
        bad = [name for name, check in hashes.items()
               if not (ROOT / name).is_file() or digest(ROOT / name) != check]
        if OUT.exists() and digest(OUT) != EXPECTED:
            bad.append(OUT.name)
        if bad:
            raise SystemExit("缺失或校验不符\n" + "\n".join(bad))
        print(f"已核对清单中 {len(hashes)} 个文件。")
        return
    if sys.argv[1:]:
        raise SystemExit("python3 restore.py [--check]")
    if OUT.exists():
        if digest(OUT) == EXPECTED:
            print("已存在且校验通过", OUT.name)
            return
        raise SystemExit("已有同名文件且内容不同，已停止。请先另存现有工程。")
    with TemporaryDirectory(dir=OUT.parent) as folder:
        copy = Path(folder) / OUT.name
        with copy.open("xb") as dest:
            for i in (1, 2, 3):
                name = f"outputs/parts/{OUT.name}.{i:03d}"
                if digest(ROOT / name, dest) != hashes.get(name):
                    raise SystemExit("分卷校验失败 " + name)
        if digest(copy) != EXPECTED:
            raise SystemExit("完整工程校验失败")
        with OUT.open("xb") as dest:
            if digest(copy, dest) != EXPECTED:
                raise SystemExit("写入校验失败")
    if digest(OUT) != EXPECTED:
        raise SystemExit("回读校验失败")
    print("还原成功", OUT.name, EXPECTED)


if __name__ == "__main__":
    main()
