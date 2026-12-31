# 新西兰 · 皇后镇与米尔福德峡湾

**精修在制，停在第 73 项。** 两站初版均有完整静帧和 90 项验收记录。精修版通过第 1–72 项，已生成第 73 项的局部试渲，尚未验收。第 74–90 项未放行。没有精修版全分辨率成片。

| 场景 | 初版 F1 | 初版资料 | 精修试渲 · WIP | 精修进度 |
| --- | --- | --- | --- | --- |
| 皇后镇湖滨 | [2400 × 1594](01-Queenstown/v1/NZ.png) | [实景对照](01-Queenstown/v1/NZ-comparison.png) · [报告](01-Queenstown/v1/NZ-review.md) · [90 项](01-Queenstown/v1/gates.json) | [船、建筑与雪山](01-Queenstown/v2-WIP/comparison.png) · [全景小样](01-Queenstown/v2-WIP/light.png) | [72 / 90](01-Queenstown/v2-WIP/gates.json) |
| 米尔福德峡湾 | [3000 × 2000](02-Milford/v1/Milford.png) | [实景对照](02-Milford/v1/Milford-comparison.png) · [报告](02-Milford/v1/Milford-review.md) · [90 项](02-Milford/v1/gates.json) | [森林、岸石、雪坡与水面](02-Milford/v2-WIP/comparison.png) · [全景小样](02-Milford/v2-WIP/light.png) | [72 / 90](02-Milford/v2-WIP/gates.json) |

[两站白模对照](white.png) · [参考来源和授权](SOURCES.md) · [文件校验清单](SHA256SUMS)

## 接着做

1. 先读[仓库入口](../AGENTS.md)，再看对应场景的精修进度和局部对照。仅在需要查原始证据时恢复过程目录。
2. 三栏图从左到右依次为实景、初版、精修测试。实景按初版画幅缩放，三栏按同一位置裁切。坐标原点在左上角。小样只用于判断全景关系。
3. 对照第 73 项检查原尺寸样片。皇后镇看船体与水线、立面构件和远山积雪。峡湾看林冠层次、岸石接水、雪岩边界和倒影。未通过时退回对应节点，记录复验结果再继续。需要高性能 GPU 时先暂停并联系用户。
4. 历史脚本和日志是过程证据。两站当前进度以各自的 `v2-WIP/gates.json` 为准。初版记录和过程目录里较早的检查点都不能替代精修验收。

<a id="restore"></a>
## 恢复工程

下载完整的本目录并保留层级。在本目录中用 Python 3.9 或更高版本任选一条命令。仅用标准库，无需联网。目标目录必须尚不存在。

```sh
# 只取四份可编辑主工程
python3 restore.py --output scenes

# 恢复整套目录，含初版交付、过程文件及精修母版
python3 restore.py --all --output production
```

| 场景 | 四份工程模式 | 完整模式下的路径 |
| --- | --- | --- |
| 皇后镇初版 | NZ.blend | outputs/NZ.blend |
| 皇后镇精修 | NZ-v2-WIP.blend | work/nz-v2/versions/master.blend |
| 峡湾初版 | Milford.blend | outputs/Milford.blend |
| 峡湾精修 | Milford-v2-WIP.blend | work/milford-v2/versions/master.blend |

皇后镇的 [初版](01-Queenstown/v1/NZ.blend) 和 [精修工程](01-Queenstown/v2-WIP/NZ-v2-WIP.blend) 也可单独下载。峡湾工程已分卷，请用 [restore.py](restore.py) 合并，单独一卷无法打开。

完整模式建议预留 4 GiB。脚本先校验分卷，再恢复 75 份工程及 694 份配套文件，不会运行其中的制作脚本。四份主工程均已在 Blender 5.2.3 LTS 重新打开，无外部依赖。第 1 帧为主镜头。

## 按需查过程资料

- 只看脚本、日志和验收历史可下载 [source.zip](archive/source.zip)。重复内容只保存一份，完整路径由恢复程序重建。
- 全量恢复后，`work/nz` 和 `work/milford` 是初版，后缀 `-v2` 对应精修版。精修目录的 `proofs/` 存试渲，`audit/` 存阶段证据，`versions/` 存工程。保留两站的相对位置，部分代码共用。
- [manifest.json](archive/manifest.json) 记录原始相对路径、分卷顺序、共享块偏移和 SHA-256。`assets.zip.*` 存照片、地形和过程图，`intermediate.bin.*` 存中间工程独有的数据块。
- 已清理本机私人路径、相关图片元数据和空锁文件。工程重新压缩，初版报告中的原始校验值仅作历史记录。核验归档文件可在此目录运行 `shasum -a 256 -c SHA256SUMS`。
