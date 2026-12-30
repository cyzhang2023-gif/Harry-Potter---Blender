# 制作与复核

先读[项目总览](../../README.md)。只查某一项时，在相应版本的 g90.json 中按 id 定位。g42、g48、g65、g80 为当时的阶段记录。首版脚本在本目录，精修在 [v2](v2/)。[流程参照](../../../../.agents/skills/blender-production-90/references/edinburgh/)。

## 从机位到成图

1. 对照[实景](p3.jpg)、[平面与剖面](plan.png)、[轮廓](shape.png)。核对桥洞、水线和屋角。[初步对齐](audit/align.jpg)与[构件校验](audit/unit.jpg)可直接看。
2. [main.py](main.py) 生成几何，[end.py](end.py) 批量建网、设相机与白模试渲。[shade.py](shade.py) 分配材质，[light.py](light.py) 调整照明，[shore.py](shore.py) 处理水岸，[quality.py](quality.py) 设置交付质量。[首版终检](audit/quality.jpg)保留前后对照。
3. [精修脚本](v2/build.py) 的阶段顺序为 geo → leafmat → rockmat → wallmat → watermat → timber → return → lighting。前一步的工程作为下一步输入，return 用于修复灯笼前的横档。[局部检查](v2/micro.png)和[验收结论](v2/assessment.md)可单独查看。
4. [首版试渲](trials.zip)和[精修试渲](v2/trials.zip)分别解压到所在目录，得到各自的 cache/。首版 quality.png 与交付成图像素相同，仅保留[交付文件](../../outputs/Suzhou.png)。报告中的历史证据还包括未打包的临时缓存、备份和辅助照片。

## 复算全图与局部指标

在完整项目的工作副本内，进入本说明所在目录。系统 Python 需要 Pillow、NumPy 与 scikit-image。下列命令会解压试渲并重写工作副本中的 metrics.json。

```sh
cd v2
python3 -m zipfile -e trials.zip .
python3 diff.py metrics
```

[每行数据](v2/metrics.json)依次为首版和精修版的 RGB 平均绝对误差、两版的灰度 SSIM、实景及两版的平均亮度。区域坐标在 [diff.py](v2/diff.py) 中。对照板脚本使用 macOS 字体，其他系统需先替换字体路径。

## 追溯建模步骤

以下为各阶段的调用示例。用 Blender 5.2.3 和 Bash，在独立工作副本执行。将 BLENDER_BIN 指向 Blender 可执行文件，默认使用 PATH 中的 blender。各步均会写入工程或渲染文件，执行后先检查日志和试渲，再进行下一步。无需重新建模即可打开已交付工程。

```bash
# work/suzhou
mkdir -p cache audit versions config scripts data
bash run tree open fine side
bash stage touch
bash light afternoon
bash render versions/afternoon.blend shore
bash render versions/shore.blend quality
```

首版候选工程为 versions/quality.blend。下例从交付的首版开始，每一行分别运行。

```bash
cd v2
mkdir -p cache config scripts data
bash b geo ../../../outputs/Suzhou.blend build.py geo
bash b leafmat geo.blend build.py leafmat
bash b rockmat leafmat.blend build.py rockmat
bash b wallmat rockmat.blend build.py wallmat
bash b watermat wallmat.blend build.py watermat
bash b timber watermat.blend build.py timber
bash b return timber.blend build.py return
bash b lighting return.blend build.py lighting
```

精修候选工程为 lighting.blend。交付工程的输出路径以工程所在目录为基准。两版 final.py 都用于制作期渲染，运行前请检查输出路径及已有文件。edit.py 在内存中平移木框一厘米再恢复，可用来检查编辑能力。evidence.py 需要部分未收录的辅助参考，get.py 用于联网选片，均不影响交付工程的打开与渲染。历次试验脚本仅供复盘，未在其他平台做端到端复跑。
