"""Read a Blender review snapshot from stdin. Never changes evidence or grants approval."""
import argparse
import json
import sys

ENDS = (5, 11, 17, 22, 27, 34, 42, 50, 57, 65, 70, 75, 80, 86, 90)
STATES = ("通过", "退回", "待验证")


def required_text(value):
    return isinstance(value, str) and value.strip().lower() not in {
        "", "-", "ok", "todo", "tbd", "n/a", "无", "通过", "待补", "待验证", "略", "同上"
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


def check(data, revision, target):
    if not isinstance(data, dict) or not required_text(revision) or data.get("revision") != revision:
        raise ValueError("缺少有效快照或版本不匹配，重新核查最早受影响节点")
    records, dirty = data.get("records"), data.get("dirty")
    if not isinstance(records, list) or not isinstance(dirty, list) or not all(map(number, dirty)):
        raise ValueError("records 必须为数组，dirty 必须为未复验节点编号数组")
    by_id = {}
    for row in records:
        if not isinstance(row, dict) or not number(row.get("id")):
            raise ValueError("节点编号须为 1 至 90 的整数")
        i = row["id"]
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
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--revision", required=True)
    parser.add_argument("--through", type=int, choices=range(1, 91), metavar="1..90", required=True)
    args = parser.parse_args()
    try:
        outcome = check(json.load(sys.stdin, object_pairs_hook=unique), args.revision, args.through)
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
