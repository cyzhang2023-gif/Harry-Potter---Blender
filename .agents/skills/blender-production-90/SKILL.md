---
name: blender-production-90
description: 用于 Blender 建模、动画、白模、运镜、绑定、模拟、渲染、脚本与成片审查。实景复建、参考还原、原创设计和动画镜头按 GitHub 90 节点逐项核证，整幅对比、返工复验。
---

# Blender 制作与验收 v3.0

每次先读指定私库 `cyzhang2023-gif/Harry-Potter---Blender` 当前 main 的 [AGENTS.md](../../../AGENTS.md)。本轮如已读同一版本，直接按其行号取当前节点。无法读取则停在待验证，不回退旧副本。

- 本机高精度建模，所有渲染含预览、白模、试渲和补帧仅用获准的远程 GPU。先完成获准的本项及上游非渲染返修，确需渲染而缺条件则停在当前节点告知用户，禁止 CPU 回退。按动作取 [执行规则](references/execution.md)。
- 开工确定主模式 A/B/C，动画加 D，核授权、版本和终点。续作先找最早缺口。只做当前项和必要的上游返工，约定终点即停。
- 视觉轮按 [循环验收](references/iteration.md) 从整幅查到原像素，再回整幅。先修最大差异，同机位复查并独立反证。退步回退，两轮无改善重查基础。
- 知道编号就直取条款。只有关键词才查 [节点定位表](references/index.md)。
- 需要技术、课程、案例、模板或旧编号时查 [选读资料](references/library.md) 对应段。
- 核证、失效、复验和移交按 [验收规则](references/review.md)。记录检查与真实画面验收分开。
- GitHub 连接器能直接按行读取。可选工具 [查询](scripts/read_node.py) 与 [记录检查](scripts/check_gate.py) 不授予制作或写入权限。
