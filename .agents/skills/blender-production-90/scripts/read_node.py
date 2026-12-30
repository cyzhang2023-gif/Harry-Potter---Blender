"""Optional GitHub-only reader. The GitHub connector can use AGENTS.md directly.

In an authorized tool environment with authenticated gh:
    python3 -B read_node.py 40 K04 R05
    python3 -B read_node.py --find 穿越
    python3 -B read_node.py --next --revision v03  # review JSON on stdin
No checkout, disk cache, credentials in arguments, or automatic production actions.
The optional --next mode needs the matching, trusted check_gate module from this repo.
"""
import argparse
import base64
from functools import lru_cache
import json
import os
import re
import subprocess
import sys

sys.dont_write_bytecode = True
REPO = "cyzhang2023-gif/Harry-Potter---Blender"
ROOT = ".agents/skills/blender-production-90/references"
ENDS = (5, 11, 17, 22, 27, 34, 42, 50, 57, 65, 70, 75, 80, 86, 90)


def api(path, field):
    env = dict(os.environ, GH_NO_UPDATE_NOTIFIER="1", GH_NO_EXTENSION_UPDATE_NOTIFIER="1",
               GH_PROMPT_DISABLED="1")
    return subprocess.check_output(
        ["gh", "api", "--hostname", "github.com", "--method", "GET",
         "repos/" + REPO + "/" + path, "--jq", field],
        env=env, timeout=20, text=True).strip()


@lru_cache(maxsize=1)
def version():
    sha = api("commits/main", ".sha")
    if not re.fullmatch("[0-9a-f]{40}", sha):
        raise ValueError("无法确认 main 的当前版本")
    return sha


@lru_cache(maxsize=None)
def read(name):
    content = api(f"contents/{ROOT}/{name}.md?ref={version()}", ".content")
    return base64.b64decode("".join(content.split()), validate=True).decode("utf-8")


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
    if re.fullmatch(r"V0[1-7]", code):
        parts = re.split(r"(?m)^## ", read("review"))[1:]
        if len(parts) != 7:
            raise ValueError("验收小节已变更，请重新核对索引")
        return "## " + parts[int(code[1:]) - 1].strip()
    raise ValueError("未知编号。可用 01–90、K01–K08、T01–T13、C01–C06、R01–R08、V01–V07、旧 Gxx.xx")


def search(word):
    query = word.strip().casefold()
    if not query:
        raise ValueError("请输入关键词")
    matches = []
    for name in ("index", "library"):
        for line in read(name).splitlines():
            if not re.match(r"^\| (?:[CKRTV]?\d\d|G\d\d\.\d\d) \|", line):
                continue
            if query in line.casefold():
                matches.append(line)
    return "\n".join(matches[:8]) or "标题和索引未命中，换用单个主题词。"


def resolve(argv):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("codes", nargs="*")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--find")
    mode.add_argument("--next", action="store_true")
    parser.add_argument("--revision")
    args = parser.parse_args(argv)
    if (args.find is not None or args.next) and args.codes:
        parser.error("检索或定位进度时不附加编号")
    if args.next:
        if not args.revision:
            parser.error("需要当前工程 --revision")
        from check_gate import check, unique
        outcome = check(json.load(sys.stdin, object_pairs_hook=unique), args.revision, 90)
        if outcome is None:
            return "01–90 记录形式完整。仍需实际核查证据，不能据此宣布通过。"
        node, reason = outcome
        return f"待核 {node:02d}，{reason}。若有明确退回项先处理根因。\n" + lookup(str(node))
    if args.revision is not None:
        parser.error("--revision 仅用于 --next")
    if args.find is not None:
        return search(args.find)
    codes = list(dict.fromkeys(c.strip().upper() for c in args.codes))
    nodes = [c for c in codes if c.isdigit()]
    if not 1 <= len(codes) <= 4 or len(nodes) > 1:
        parser.error("最多四项，其中最多一个制作节点")
    return "\n\n".join(lookup(c) for c in codes)


if __name__ == "__main__":
    try:
        print(resolve(sys.argv[1:]))
    except (ImportError, ValueError, OSError, subprocess.SubprocessError, TypeError) as error:
        print("待验证，无法可靠读取。", error, file=sys.stderr)
        sys.exit(2)
