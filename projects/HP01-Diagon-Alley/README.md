# HP01 · 对角巷与古灵阁

当前接力点为 **HP01-R2，第 65 项已核，下一项是 66 灯光逻辑**。两幅建筑环境静帧，尚未完成第二版正式布光与出片。先读[仓库规则](../../AGENTS.md)，再核查[第二版验收快照](work/hp01-r2/audit/gate65.json)，按当前节点逐项进行。改动后重查受影响的前序项目。

## 先看这里

- [第二版可编辑工程 · 材质阶段](work/hp01-r2/versions/shade.blend) 和 [无材质几何备份](work/hp01-r2/versions/solid.blend)
- [电影机位 M 试光](work/hp01-r2/cache/neutralM.png) 和 [沿街机位 H 试光](work/hp01-r2/cache/neutralH.png)。两张都是过程预览，后续材质以 shade.blend 为准。
- [原片和两版白模](work/hp01-r2/audit/block.jpg) 与 [精模样件](work/hp01-r2/audit/proof.jpg)
- [第一版工程](outputs/HP01.blend) · [主图](outputs/HP01.png) · [对照图](outputs/HP01-comparison.png) · [复盘](outputs/HP01-review.md)

## 手机或云端续作

在能访问本私库的 Codex Cloud 任务中打开本目录。确认 Blender 后台模式可用，先读工程副本。原版使用 Blender 5.2.3 LTS，F1，Cycles CPU，H 为 2400 × 1600、23 mm，M 为 1917 × 797、29.0913 mm。M 是主要比对机位。两幅图共用一个场景，切机位同时检查分辨率。保留原件，另存试验。云端运行能力尚未实测。使用高性能 GPU 前停下告知用户，上传、消费、写文件及更新仓库遵照用户授权。

工程已包含模型与程序材质。需要复建时，先恢复归档，审阅 work/hp01-r2 内脚本。assemble.py 组装，mats.py 配材质，light.py 为首版衍生的候选灯光，尚未为第二版锁定。脚本包含 macOS 路径和字体名，Linux 环境需重新核对可执行文件、字体、路径和依赖。不要直接跑旧版出片脚本覆盖成果。

## 完整资料

[archive](archive/) 下每个 ZIP 均能单独打开。保留原相对路径，包含两轮参考原图及出处、试渲、日志、历史工程和过程证据。要完整复原，在本目录的可写副本内执行以下命令。脚本仅在获得写入许可后运行。

```sh
for file in archive/HP01-*.zip; do unzip -n "$file"; done
shasum -a 256 -c SHA256SUMS
```

[校验清单](SHA256SUMS) 对应完整恢复后的 585 个项目文件。已排除本机缓存索引和临时发布目录，文本中的本机用户路径已替换。电影画面仅供私下研究与比对，权利归原权利人所有。未包含其他项目。
