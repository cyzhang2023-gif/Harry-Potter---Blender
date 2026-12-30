# Blender 制作与验收

从 [Skill 入口](.agents/skills/blender-production-90/SKILL.md) 开始。15 个阶段、90 个节点共用一套放行标准。仓库保存可核对的版本，本机全局 Skill 用于执行。修改仓库不会自动同步其他设备。

## 按任务阅读

| 需要解决的问题 | 打开 |
|---|---|
| 新项目或接手旧工程 | [启动顺序与阶段索引](.agents/skills/blender-production-90/SKILL.md) |
| 核查证据、退回、失效与恢复 | [验收规则与记录](.agents/skills/blender-production-90/references/review.md) |
| 查具体方法或旧版 G 编号 | [知识库索引](.agents/skills/blender-production-90/references/library.md) |
| 查技术或原始课程 | [8 个技术专题与 13 个课程条目](.agents/skills/blender-production-90/references/techniques.md) |
| 研究构图、视差、动作与切点 | [6 个镜头案例](.agents/skills/blender-production-90/references/cases.md) |
| 填写证据或交接 | [8 份模板](.agents/skills/blender-production-90/references/templates.md) |

## 每次只读当前节点

在仓库根目录运行下列只读命令。第一行取穿越检查，第二行仅在需要记录动作时使用。

```sh
python3 -B .agents/skills/blender-production-90/scripts/read_node.py 40
python3 -B .agents/skills/blender-production-90/scripts/read_node.py R05
```

从最早缺少有效通过证据的节点恢复。退回、待验证、改动后未复验均不能前进。42 通过才开始精模样板，48 通过才批量扩展，65 通过才锁最终灯光，80 通过才排正式帧，90 通过才宣告整片完成。

[检查程序](.agents/skills/blender-production-90/scripts/check_gate.py) 从标准输入读取当前验收记录，检查编号连续性、版本、状态、证据字段和未关闭项。它不检验画面真实性，也不会操作 Blender。案例与模板仅供参考。项目素材、验收记录和设备权限由具体任务另行确定。
