"""Print exactly one Blender check, reference, template or legacy crosswalk row."""
import argparse
from pathlib import Path
import re
import sys

sys.dont_write_bytecode = True
from check_gate import ENDS

ROOT = Path(__file__).resolve().parents[1] / "references"


def read(name):
    return (ROOT / (name + ".md")).read_text(encoding="utf-8")


def section(name, code):
    body, _, appendix = read(name).partition("\n### 48 专项清单")
    chunks = re.split(r"(?m)^## ", body)[1:]
    hits = [chunk.strip() for chunk in chunks if chunk.split()[0] == code]
    if len(hits) != 1:
        raise ValueError("条款不存在或重复")
    if code == "48":
        if not appendix.strip():
            raise ValueError("节点 48 缺少专项清单")
        return "## " + hits[0] + "\n\n### 48 专项清单" + appendix.rstrip()
    return "## " + hits[0]


def mapping():
    for line in read("library").splitlines():
        if not line.startswith("| G"):
            continue
        old, spans, choices, title = map(str.strip, line.strip("|").split("|"))
        ids = set()
        for span in spans.split("、"):
            numbers = [int(n) for n in span.split("–")]
            ids.update(range(numbers[0], numbers[-1] + 1))
        yield old, ids, spans, choices, title


def lookup(code):
    if re.fullmatch(r"[0-9]{1,2}", code) and 1 <= int(code) <= ENDS[-1]:
        num = int(code)
        phase = next(i for i, end in enumerate(ENDS, 1) if num <= end)
        text = section(f"{phase:02d}", f"{num:02d}")
        choices = dict.fromkeys(c for _, ids, _, refs, _ in mapping()
                                if num in ids for c in refs.split())
        return (f"references/{phase:02d}.md · 逐项验收，前序未通过不得执行本项。\n"
                + text + "\n\n选读编号（按需另查）　" + " ".join(choices))
    if re.fullmatch(r"G[0-9]{2}\.[0-9]{2}", code):
        for old, _, spans, choices, title in mapping():
            if old == code:
                return f"{old} {title} → {spans}。选读 {choices}。仅定位，不能移植通过结论。"
    if re.fullmatch(r"T[0-9]{2}", code):
        rows = [line for line in read("techniques").splitlines()
                if line.startswith("| " + code + " |")]
        if len(rows) == 1:
            return "原库课程索引，使用前核对原链接与版本。\n" + rows[0]
    if re.fullmatch(r"[KCR][0-9]{2}", code):
        name, note = {
            "K": ("techniques", "技术建议。先核对当前节点与 Blender 版本。"),
            "C": ("cases", "原库对样片的观察，只供试验，不能证明工程结构或当前任务通过。"),
            "R": ("templates", "记录模板。写入前核对授权，缺证据标待验证。"),
        }[code[0]]
        return note + "\n" + section(name, code)
    raise ValueError("未知编号。可用 01–90、K01–K08、T01–T13、C01–C06、R01–R08、旧 Gxx.xx")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("code")
    args = parser.parse_args()
    try:
        print(lookup(args.code.strip().upper()))
    except (ValueError, OSError) as error:
        parser.error(str(error))
