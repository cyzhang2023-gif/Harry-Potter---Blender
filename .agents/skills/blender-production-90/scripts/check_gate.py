"""Read a Blender review snapshot from stdin. Never changes evidence or grants approval."""
import argparse
import json
import sys
import re

ENDS = (5, 11, 17, 22, 27, 34, 42, 50, 57, 65, 70, 75, 80, 86, 90)
STATES = ("通过", "退回", "待验证")


def required_text(value):
    return isinstance(value, str) and value.strip().lower() not in {
        "", "-", "ok", "todo", "tbd", "n/a", "无", "通过", "待补", "待验证", "略", "同上", "待填", "未知", "none", "null", "待确认"
    }


def number(value):
    return type(value) is int and 1 <= value <= 90


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("重复 JSON 键 " + key)
        result[key] = value
    return result


# Minimum checks. Any additional visual work or render must be declared too.
VISUAL = {29, 30, 32, 33, 36, 37, 40, 41, 44, 45, 46, 49, 51, 52, 59, 60,
          61, 62, 63, 64, 84, 85, 89}
RENDER = {26, 31, 34, 42, 47, 48, 50, 54, 55, 56, 57, 65, *range(67, 84)}
MOTION = {20, 22, *range(36, 43), 48, 57, *range(59, 66), 68, 69, 70, 72,
          74, 75, 77, 80, 82, 83, 84, 85, 86, 88, 89}
MODES = ("A", "B", "C", "A+D", "B+D", "C+D")


def missing(obj, names):
    return [key for key in names.split() if not required_text(obj.get(key))]


def proof(row, mode, revision):
    i = row["id"]
    kind = row.get("kind")
    if kind not in ("record", "visual", "render"):
        return "缺少有效证据类型 kind"
    # A documented absence of openings is the only structural exception at 31.
    if i in RENDER and kind != "render":
        if i != 31 or kind != "visual" or not required_text(row.get("no_openings")):
            return "缺少远程 GPU 实渲核验"
    if i in VISUAL and kind == "record":
        return "必须完成视觉循环"
    if "render" in row and kind != "render":
        return "已含渲染，须按 render 核验"
    if kind == "render":
        r = row.get("render")
        if not isinstance(r, dict) or r.get("revision") != revision:
            return "缺本版渲染证明"
        if (r.get("device") != "remote_gpu" or r.get("authorized") is not True
                or r.get("fallback") is not False or r.get("cpu") is not False):
            return "远程 GPU 授权、独占设备或回退核验不合格"
        gaps = missing(r, "job engine gpu log output")
        if gaps:
            return "缺渲染依据 " + ", ".join(gaps)
    if kind != "record" or "review" in row:
        v = row.get("review")
        if not isinstance(v, dict) or v.get("revision") != revision:
            return "缺本版循环记录"
        gaps = missing(v, "reference previous current fixed first regions detail second "
                          "difference measurement cause change final challenge")
        if gaps:
            return "缺循环依据 " + ", ".join(gaps)
        if v["current"].strip() in (v["reference"].strip(), v["previous"].strip()):
            return "当前证据与参考或上版定位重复"
        if v.get("regression") is not False or v.get("open_issues") != []:
            return "未排除整幅退步或仍有未闭环缺陷"
        if v.get("verdict") != "通过":
            return "独立复审未通过"
    if mode.endswith("+D") and (i in MOTION or "motion" in row):
        m = row.get("motion")
        if not isinstance(m, dict) or missing(m, "worst adjacent playback"):
            return "缺最差帧、邻帧或连播依据"
    return None


def check(data, revision, target, manual_sha=None):
    if not isinstance(data, dict) or not required_text(revision) or data.get("revision") != revision:
        raise ValueError("缺少有效快照或版本不匹配，重新核查最早受影响节点")
    records, dirty = data.get("records"), data.get("dirty")
    if not isinstance(records, list) or not isinstance(dirty, list) or not all(map(number, dirty)):
        raise ValueError("records 必须为数组，dirty 必须为未复验节点编号数组")
    if not number(target):
        raise ValueError("核验目标须在 1–90")
    if not all(key in data for key in ("through", "mode", "manual_sha")):
        return 1, "旧记录缺终点、模式或手册版本，按 V07 从 01 复核，不得自动继承"
    end, mode, sha = data["through"], data["mode"], data["manual_sha"]
    if not number(end) or target > end or mode not in MODES:
        raise ValueError("终点、检查范围或任务模式不符")
    if not isinstance(sha, str) or not re.fullmatch("[a-f0-9]{40}", sha):
        raise ValueError("需完整手册提交 SHA")
    if manual_sha is not None and sha != manual_sha:
        return 1, "手册版本变化，核对差异后重建有效快照"
    by_id = {}
    for row in records:
        if not isinstance(row, dict) or not number(row.get("id")):
            raise ValueError("节点编号须为 1 至 90 的整数")
        i = row["id"]
        if i > end:
            raise ValueError("有效记录越过交付终点，历史记录须另存")
        if i in by_id:
            raise ValueError(f"节点 {i:02d} 重复，只接受当前有效快照")
        by_id[i] = row
    for i in range(1, target + 1):
        row = by_id.get(i)
        if i in dirty:
            return i, "上游改动后尚未复验"
        if not row:
            return i, "缺少记录"
        status = row.get("status")
        if status not in STATES:
            return i, "状态无效"
        if status != "通过":
            return i, status
        if row.get("revision") != revision:
            return i, "记录版本失效"
        if not required_text(row.get("scope")) or not required_text(row.get("result")):
            return i, "缺少具体范围或核验结果"
        evidence = row.get("evidence")
        if not isinstance(evidence, list) or not evidence or not all(map(required_text, evidence)):
            return i, "证据缺失或为空"
        if row.get("blockers") != []:
            return i, "未核对阻断项或仍有未关闭项"
        issue = proof(row, mode, revision)
        if issue:
            return i, issue
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--through", type=int, choices=range(1, 91), metavar="1..90", required=True)
    parser.add_argument("--ref", help="当前已核实的手册提交 SHA")
    args = parser.parse_args()
    try:
        outcome = check(json.load(sys.stdin, object_pairs_hook=unique), args.revision, args.through, args.ref)
    except (ValueError, TypeError) as error:
        print("待验证，记录无效。", error, file=sys.stderr)
        return 2
    if outcome:
        i, reason = outcome
        phase = next(n for n, end in enumerate(ENDS, 1) if i <= end)
        print(f"停止于 {i:02d}，{reason}。查 references/{phase:02d}.md，禁止推进。")
        return 1
    print(f"01–{args.through:02d} 记录形式完整。须另核实证据、质量和授权。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
