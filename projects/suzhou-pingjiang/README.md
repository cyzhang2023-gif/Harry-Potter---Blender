# 苏州平江路 · 胡厢使桥与沿河街巷

单机位 F1 ｜ 1913 × 1380 ｜ Blender 5.2.3 · Cycles CPU

[原尺寸三联对照](outputs/Suzhou-v2-comparison.png) · [精修成图](outputs/Suzhou-v2.png) · [精修验收报告](outputs/Suzhou-v2-review.md) · [制作路径与复核](work/suzhou/README.md)

[![左为实景，中为第一版，右为精修版。下方为同位置细节。](comparison.jpg)](outputs/Suzhou-v2-comparison.png)

| 版本 | 可编辑工程 | 原图 | 实景对照 | 验收 |
| --- | --- | --- | --- | --- |
| SZ-PJ01 · 第一版 | [直接下载](outputs/Suzhou.blend) | [PNG](outputs/Suzhou.png) | [双联](outputs/Suzhou-comparison.png) | [报告](outputs/Suzhou-review.md) · [90 项记录](work/suzhou/g90.json) |
| SZ-PJ02 · 精修版 | [分卷还原](outputs/parts/) | [PNG](outputs/Suzhou-v2.png) | [三联](outputs/Suzhou-v2-comparison.png) | [报告](outputs/Suzhou-v2-review.md) · [90 项记录](work/suzhou/v2/g90.json) |

## 五轮精修

依次看 [树叶](work/suzhou/v2/leaves.png)、[石岸](work/suzhou/v2/rocks.png)、[墙面雨痕](work/suzhou/v2/wash.png)、[水面与远景](work/suzhou/v2/pool.png)、[木窗与灯笼](work/suzhou/v2/wood.png)。每轮展示当时的局部试渲，最终结果见三联对照。

[复测数据](work/suzhou/v2/metrics.json)显示，树冠、桥与倒影、木窗的局部平均绝对误差降低，石岸与白墙的误差上升。全图 MAE 从 38.38 增至 40.52，灰度 SSIM 从 0.3352 降至 0.3160。两版都保留，便于按区域取舍。

<a id="restore"></a>
## 还原精修工程

下载本目录并保留层级。只取精修工程时，保留 [restore.py](restore.py)、[SHA256SUMS](SHA256SUMS) 和 [outputs/parts/](outputs/parts/) 中的三卷即可。在本目录用 Python 3.8 或更新版本运行下面的命令，无需安装依赖。

```sh
python3 restore.py
```

脚本逐卷校验，合并为 `outputs/Suzhou-v2.blend`，并回读完整文件。已有同名文件时不会覆盖。合并后共 44,598,737 字节，SHA-256 为 `00aeaa80c427f2622fee7adea5d9e4c3ab5cbe239bde091db8efbe267345e52f`。下载整套资料后可运行 `python3 restore.py --check` 核验清单。请在副本中重渲，避免改写同目录成图。

## 范围与署名

- [实景原图](work/suzhou/p3.jpg)由 Kevin A. McGill 拍摄，来自 [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:A_stone_arch_bridge_in_Pingjiang_Road,_Suzhou.jpg)。照片及其在对照图中的裁切、缩放和排版版本依 [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/) 分享。
- [苏州市地方志](https://dfzb.suzhou.gov.cn/dfzb/szdq/201811/93f014f81a794a7292a8b29a427149d0.shtml)与[桥梁多角度资料](http://www.china-qiao.com/ql16/szql/szql190.htm)用于辅助辨形。未确认再发行许可的侧照仅列来源。
- 工程与成图为清理本机路径后的副本。成图与对照板解码像素不变。[两版工程复开记录](work/suzhou/v2/reopen.txt)包含对象数、外部库、图像、字体、缓存文件数量和相对输出路径。制作期报告中的临时文件名和字节数保留作追溯。重复缓存、阶段工程备份及本机配置未收录。
