# Blender 通用建模、动画与验收手册

**[Agent 从这里开始](AGENTS.md)**　·　[按任务查 90 个节点](.agents/skills/blender-production-90/references/index.md)　·　[按问题查技术与案例](.agents/skills/blender-production-90/references/library.md)

**本机高精度建模，所有渲染一律使用经授权的远程 GPU。** 白模、预览和试渲同样适用。设备或授权不足就停在当前节点，不回退到 CPU。

本库的 main 只维护通用手册、查询与验收工具、标杆方法和原始知识库。每个项目独立保存工程、素材、验收记录和渲染结果。任何项目都可用同一入口，不用克隆项目历史。

首次接手先核当前工程版本和约定终点，从最早未通过的节点开始。Agent 每次先通过 GitHub 读取根目录 AGENTS.md，锁定手册提交，按编号取当前条款。需要专项知识再展开。其他工作区使用时需有私库读取权限，并在其全局指令中指向本库入口。

## 1　启动与放行

| 想解决的问题 | 入口 |
|---|---|
| Agent 先读什么，如何少读 | [仓库指令与行号速查](AGENTS.md) |
| 本机精度、远程 GPU、异常暂停与复验 | [执行规则](.agents/skills/blender-production-90/references/execution.md) |
| Skill 的范围与使用方法 | [blender-production-90](.agents/skills/blender-production-90/SKILL.md) |
| 核对证据、退回、失效与重验 | [验收规则](.agents/skills/blender-production-90/references/review.md) |

## 2　制作节点

| 打基础 | 制作与运动 | 出片与验收 |
|---|---|---|
| [01–05 立项与制作标准](.agents/skills/blender-production-90/references/01.md) | [28–34 白模与空间搭建](.agents/skills/blender-production-90/references/06.md) | [66–70 灯光、摄影与视觉开发](.agents/skills/blender-production-90/references/11.md) |
| [06–11 高清参考与对象研究](.agents/skills/blender-production-90/references/02.md) | [35–42 全片白模动画与运镜](.agents/skills/blender-production-90/references/07.md) | [71–75 场景装配与全片精模预演](.agents/skills/blender-production-90/references/12.md) |
| [12–17 空间分析与工程设计](.agents/skills/blender-production-90/references/03.md) | [43–50 最难样板与精细建模](.agents/skills/blender-production-90/references/08.md) | [76–80 正式渲染前测试](.agents/skills/blender-production-90/references/13.md) |
| [18–22 分镜与动态预演](.agents/skills/blender-production-90/references/04.md) | [51–57 拓扑、UV、贴图与材质](.agents/skills/blender-production-90/references/09.md) | [81–86 分段渲染与后期制作](.agents/skills/blender-production-90/references/14.md) |
| [23–27 Blender 工程基础](.agents/skills/blender-production-90/references/05.md) | [58–65 绑定、正式动画与物理模拟](.agents/skills/blender-production-90/references/10.md) | [87–90 成片质量检查与交付归档](.agents/skills/blender-production-90/references/15.md) |

## 3　需要时查

| 类型 | 用法 |
|---|---|
| [K01–K08 技术与 T01–T13 课程](.agents/skills/blender-production-90/references/techniques.md) | 先查方法，仍需依据时追溯原始课程 |
| [C01–C06 镜头案例](.agents/skills/blender-production-90/references/cases.md) | 研究遮挡、视差、空间揭示和节奏 |
| [R01–R08 模板](.agents/skills/blender-production-90/references/templates.md) | 取一张表记录本轮证据或交接 |
| [旧版 G 编号对照](.agents/skills/blender-production-90/references/library.md) | 旧版 30 项只能定位，不自动继承通过结论 |

例如查穿越时，先看 [第 40 项所在阶段](.agents/skills/blender-production-90/references/07.md) 第 38–43 行。只在需要时加读 R05 动作记录、K04 运镜方法或 C03 边界案例。

## 4　可选工具

GitHub 连接器可直接按行查文件，不需要本地安装。经授权的工具环境可用 [查询脚本](.agents/skills/blender-production-90/scripts/read_node.py) 组合查询、搜关键词或定位首个缺口。[连续性检查](.agents/skills/blender-production-90/scripts/check_gate.py) 只检查验收记录，不能证明画面质量。

## 5　原始归档

[Blender 通用知识库 1.0 原始 ZIP](archive/Blender通用知识库.zip) 包含 5 份 Markdown 和 1 份图文 HTML。只在需要原始资料或图例时打开。现行流程以本仓库的 90 项为准，归档内旧流程不参与放行。

文件大小 5,294,657 字节 · SHA-256 `0a743d25f25e353c3516c74e2cdad10a9dd66362b7635691f874eb8067cd10ea`

## 6　标杆案例

[01　爱丁堡老城三维重建](.agents/skills/blender-production-90/references/edinburgh/README.md) · [16 步复现工作流](.agents/skills/blender-production-90/references/edinburgh/README.md#复现工作流) · [五点定机位](.agents/skills/blender-production-90/references/edinburgh/01.md) · [14 镜拆解](.agents/skills/blender-production-90/references/edinburgh/05.md) · [53 组试片复盘](.agents/skills/blender-production-90/references/edinburgh/07.md)

从一张桥头照片，到一座可反向观察的街区。先选你要解决的问题，按行查相机、坡度、建筑、风化、运动或交付。

## 7　维护与自检

- 保持入口路径和编号稳定。15 个阶段文件是操作与验收标准的原文，执行分工统一见 execution.md。知识库、案例和历史归档不能覆盖现行规则。
- 调整条款后逐项核 01–90 唯一连续，每项含操作、证据、通过和退回。同步检查 AGENTS.md、index.md、library.md 及脚本的阶段边界和行号，尤其是 42、65、80 的文件末尾与 48 的专项清单。
- 用模拟记录验证缺项、失效、退回和完整记录，再从实际提交回读链接与条款。维护测试不构成任何项目的通过证据。使用可选查询脚本时核对 main 仍指向同一提交。
