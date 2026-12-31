"""Optional GitHub-only reader. The GitHub connector can use AGENTS.md directly.

In an authorized tool environment with authenticated gh:
    python3 -B read_node.py 34 I02 R04
    python3 -B read_node.py --mode C+D
    python3 -B read_node.py --find 穿越
    python3 -B read_node.py --next --revision v003 --through 34  # review JSON on stdin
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


PIN = None


@lru_cache(maxsize=1)
def version():
    sha = PIN if PIN is not None else api("commits/main", ".sha")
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
    hits = [chunk.strip() for chunk in chunks if chunk.split() and chunk.split()[0] == code]
    if len(hits) != 1:
        raise ValueError("条款不存在或重复")
    if code == "48":
        if not all("- " + s + "　" in appendix for s in ("建筑", "机械", "人物与生物", "自然环境", "产品")):
            raise ValueError("节点 48 缺少专项清单")
        hits[0] += "\n\n### 48 专项清单" + appendix.rstrip()
    if code.isdigit():
        for label in ("操作", "证据", "通过", "退回"):
            lines = [s for s in hits[0].splitlines() if s.startswith("- " + label + "　")]
            if len(lines) != 1 or not lines[0][5:].strip():
                raise ValueError("节点字段不完整：" + label)
    if code in ("42", "65", "80") and "条验收线" not in hits[0]:
        raise ValueError("缺少专项验收线")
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


def lookup(code, related=False):
    if re.fullmatch(r"[0-9]{1,2}", code) and 1 <= int(code) <= ENDS[-1]:
        num = int(code)
        phase = next(i for i, end in enumerate(ENDS, 1) if num <= end)
        text = section(f"{phase:02d}", f"{num:02d}")
        result = f"references/{phase:02d}.md · 逐项验收，前序未通过不得执行本项。\n" + text
        if related:
            rows = [line for line in read("index").splitlines()
                    if line.startswith(f"| {num:02d} |")]
            if len(rows) != 1:
                raise ValueError("节点索引缺失或重复")
            result += "\n\n选读编号　" + rows[0].strip("|").split("|")[-1].strip()
        return result
    if re.fullmatch(r"G[1-8]", code):
        rows = [s for s in read("index").splitlines() if s.startswith("| " + code + " |")]
        if len(rows) == 1:
            return "汇总定位，仍须逐项核验。\n" + rows[0]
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
        return section("review", code)
    if re.fullmatch(r"I(?:0[1-9]|10)|M-[ABCD]", code):
        return section("iteration", code)
    raise ValueError("未知编号。可用 M-A 至 M-D、I01–I10、G1–G8、01–90、K01–K08、T01–T13、C01–C06、R01–R08、V01–V07、旧 Gxx.xx")


def search(word):
    query = word.strip().casefold()
    if not query:
        raise ValueError("请输入关键词")
    lines = read("index").splitlines()
    routes = [s for s in lines if re.match(r"^\| (?:M-[A-D]|I\d\d) \|", s)]
    hits = [s for s in routes if any(
        key.casefold() in query or query in key.casefold() for key in s.split("|")[2].split())]
    hits.extend(s for s in lines if re.match(r"^\| \d\d \|", s) and query in s.casefold())
    if not hits:
        hits = [s for s in read("library").splitlines()
                if re.match(r"^\| (?:[CKRTVI]\d\d|G\d\d\.\d\d) \|", s)
                and query in s.casefold()]
    return "仅供定位，不得跳号。\n" + ("\n".join(hits[:8]) or "未命中，换用单个主题词。")


def resolve(argv):
    global PIN
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("codes", nargs="*")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--find")
    mode.add_argument("--next", action="store_true")
    mode.add_argument("--mode", type=str.upper,
                      choices=["A", "B", "C", "A+D", "B+D", "C+D"])
    parser.add_argument("--revision")
    parser.add_argument("--through", type=int, choices=range(1, 91), metavar="1..90")
    parser.add_argument("--ref", help="本轮已核实的完整 main 提交 SHA")
    parser.add_argument("--related", action="store_true", help="额外读取节点索引的选读提示")
    args = parser.parse_args(argv)
    PIN = args.ref
    version.cache_clear()
    read.cache_clear()
    if (args.find is not None or args.next or args.mode) and args.codes:
        parser.error("检索、模式或定位进度时不附加编号")
    if not args.next and (args.revision is not None or args.through is not None):
        parser.error("--revision 和 --through 仅用于 --next")
    if args.related and not (args.next or any(c.isdigit() for c in args.codes)):
        parser.error("--related 需要制作节点或 --next")
    if args.next:
        if not args.revision:
            parser.error("需要当前工程 --revision")
        from check_gate import check, unique
        data = json.load(sys.stdin, object_pairs_hook=unique)
        end = data.get("through") if isinstance(data, dict) else None
        if args.through is not None and end is not None and args.through != end:
            raise ValueError("请求终点与快照不一致，先核对范围")
        target = args.through if args.through is not None else end
        if target is None:
            raise ValueError("缺约定终点，按 V07 复核旧记录")
        outcome = check(data, args.revision, target, version())
        if outcome is None:
            return f"01–{target:02d} 记录形式完整。到约定终点停止，仍须逐项核实证据和授权。"
        node, reason = outcome
        return f"待核 {node:02d}，{reason}。禁止推进。\n" + lookup(str(node), args.related)
    if args.mode:
        return "\n\n".join(lookup("M-" + m) for m in args.mode.split("+"))
    if args.find is not None:
        return search(args.find)
    codes = list(dict.fromkeys(c.strip().upper() for c in args.codes))
    nodes = [c for c in codes if c.isdigit()]
    if not 1 <= len(codes) <= 4 or len(nodes) > 1:
        parser.error("最多四项，其中最多一个制作节点")
    return "\n\n".join(lookup(c, args.related) for c in codes)


if __name__ == "__main__":
    try:
        answer = resolve(sys.argv[1:])
        print("手册提交", version())
        print(answer)
    except (ImportError, ValueError, OSError, subprocess.SubprocessError, TypeError) as error:
        print("待验证，无法可靠读取。", error, file=sys.stderr)
        sys.exit(2)
