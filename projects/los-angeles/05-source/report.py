from pathlib import Path
import json,hashlib
out=Path('../../outputs')
logs=json.load(open('gate90.json'))
assert not logs['dirty'] and len(logs['records'])==90
doc="""# 洛杉矶市中心 · 潘兴广场街角

**LA-P01　|　单机位建筑重建　|　Blender 5.2.3 LTS　|　Cycles CPU　|　F1**

![实拍与重建](LosAngeles-comparison.png)

## 对照结论

以 Levi Clancy 2013 年拍摄的街角为基准。左侧棕榈斜干与红砖酒店三翼叠合，中央玻璃塔楼从两根路灯间升起，右侧为红灯、广场入口和台阶。这是围绕指定机位制作的可编辑街景。未做地籍测绘、整城覆盖或可游览的室内。

- 还原较好的是两处檐角的高度差、两根路灯之间的构图、门廊位置和街角尺度。用反向实拍检查三翼关系，在 Blender 里另设临时侧视、顶视和反打查看。
- 差距最大的是楼间负形、玻璃反射和植物。实拍的酒店后方和右侧楼缝更窄，树冠更密。远楼为按透视估算的外壳。实拍左上近处还切入了一段信号灯，重建未单独制作。
- 车身、行人、招牌、栏墙和店面按画面占比简化，没有复刻具体人物、品牌和车牌。台阶数与街宽为估值。窗后仅有遮光深腔。车身轮廓及树皮仍带有明显的三维插画感。
- 默认使用公制单位。打开 LosAngeles.blend 后按数字键盘 0 切换相机视图，F12 渲染。01 至 11 集合按街道、广场、酒店、塔楼、棕榈、阔叶树、车辆、灯具、相机、日光和行人分组。00 为已清空的代理集合。网格按构件组和材质合并，编辑模式用 L 可选连通部件。改动机位后需重新检查遮挡和背景。
- 画外有三个仅用于阴影的面，模拟街区遮光。左远楼的投影开关已关闭，以保留中央幕墙的亮部。部分材质带弱冷色补光，远处加入按观察距离变化的颜色混合。未把照片贴入场景。改变这些设置会改变重建光照。

## 机位检查

以主照片等比缩至约 1200 × 798 的画面量取，左上角为原点。相机在街面上方 1.63 米，水平看向 +Y。36 毫米水平适配、等效 60 毫米，Shift Y 为 +0.240833。照片的 EXIF 为 D3200、40 毫米。楼间距、机位高度及移轴是估算。以下为结构基点的投影差值，向右与向下为正。建模时使用的锚点不构成独立精度证明，伸出的檐口和可见像素轮廓也会偏离基点。

| 参照 | 照片 x, y | Δx | Δy |
|---|---:|---:|---:|
| 中翼檐角基点 | 304, 239 | 0.00 | +1.50 |
| 右翼檐角基点 | 536, 299 | 0.00 | +0.19 |
| 左灯分叉 | 408, 190 | +1.67 | +1.93 |
| 右灯分叉 | 895, 212 | −0.33 | +0.26 |
| 粉色门架内角 | 516, 573 | +1.71 | +1.04 |
| 消防栓顶部 | 1018, 748 | +0.02 | −5.71 |
| 另核红灯中心 | 880, 570 | +1.18 | −0.11 |

## 像素差异

原片用 Lanczos 缩至 2400 × 1596，两图直接对齐，无二次拉伸配准、遮罩或局部修图。MAE 为 RGB 三通道每档 0–255 的平均绝对差，越低越好。SSIM 用灰度图默认 7 × 7 窗口计算，对位移、细叶和重复窗格敏感。它不等于还原百分比。亮度为 8 位灰度均值。局部按固定矩形取样，可能同时包含其他景物。

|区域及矩形 x₀,y₀,x₁,y₁|MAE|SSIM|照片亮度|重建亮度|
|---|---:|---:|---:|---:|
"""
names=['整图','酒店 306,432,1240,1050','玻璃幕墙 884,0,1450,438','树冠 0,0,740,438','街面 0,1350,2400,1596']
for n,line in zip(names,Path('test/finalmetrics').read_text().splitlines()[1:6]):
 doc+='|'+n+'|'+'|'.join(line.split()[1:])+'|\n'

doc+="""
## 调色与复现

原始试渲街面均值 53.1，最终调整到 40.2，对照照片为 39.5。整体灰度均值接近，局部仍有明显差异，尤其是幕墙纹理和棕榈叶。SSIM 较低也反映了这些差异。仅凭灰度或锚点偏差，不能推出照片级一致。

交付工程共有 274 个场景对象，包括 267 个场景网格对象、3 个画外遮光面、2 个可编辑文字对象、1 台相机和 1 个太阳光。使用内置字体和程序材质。默认 F12 仅渲染到结果窗口，若用脚本写出，请留意渲染路径与交付图片同名。工程修改前建议另存。会话工作区的 v/prelight.blend、v/candidate.blend 和 v/graded.blend 分别保留布光前、调色前和最终场景。

## 来源、许可与复查

- [主图 · Levi Clancy，2013 年 6 月 29 日，6016 × 4000，CC BY-SA 4.0](https://commons.wikimedia.org/wiki/File:Pershing_Square_in_Downtown_Los_Angeles_%28DTLA%29_01.jpg)
- [酒店侧向实拍](https://commons.wikimedia.org/wiki/File:Millennium_Biltmore_Hotel,_Los_Angeles.jpg)
- [广场及台阶实拍](https://commons.wikimedia.org/wiki/File:Pershing_Square-6.jpg)
- [酒店立面实拍](https://commons.wikimedia.org/wiki/File:Millennium_Biltmore_Hotel-2.jpg)
- [棕榈形态参考](https://commons.wikimedia.org/wiki/File:Palm_Trees,_Los_Angeles_%2833068944195%29.jpg)
- [SurveyLA 建筑历史资料](https://planning.lacity.gov/odocument/a5151e47-83da-41b7-ae95-dda56667848b/Beaux_Arts_Classicism_Neoclassicism_and_Italian_Rennaissance%20Revival_1895-1940.pdf#page=33)
- [流程版本 01c6726b](https://github.com/cyzhang2023-gif/Harry-Potter---Blender/blob/01c6726bcc63dbb1137cb7f1b66a6e2ad010f1cc/AGENTS.md)　按仓库的爱丁堡案例逐段查阅。
- 对照图对主图做了缩放、裁切与排版，对照图按 [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) 分享。主图 SHA-256 为 `d0fd03cef201557a947dee489a5b652e3a4c7d6f1861d6b38f1aa79ac929dbe6`。

### 复验文件 SHA-256

"""
for ext in ['.blend','.png','-comparison.png']:
 a=out/('LosAngeles'+ext)
 doc+='- '+a.name+'　`'+hashlib.sha256(a.read_bytes()).hexdigest()+'`\n'
doc+="""
## 验收记录

本次范围为静帧 F1。涉及时间、音轨和模拟的条目均按单帧任务核实对象及替代证据，未执行影片播放或动画交付。下面记录各阶段当时的设置，最终以 85 的色彩参数、60 的正式网格和 71 的装配统计为准。未下载运行私库检查脚本，逐条对照条款后按相同字段核对编号、版本、范围、结果、证据和未关闭项，另在 42、48、65、80、90 留检查快照。过程证据路径相对于本次会话的 work/los-angeles，未打包进工程。test 内未注明后缀的图名指 PNG。

"""
for i,a in enumerate(logs['records'],1):
 assert a['id']==i and a['revision']=='LA-P01' and a['status']=='通过' and not a['blockers'] and a['scope'] and a['evidence'] and a['result']
 if i in (1,12,23,28,35,43,51,58,66,71,76,81,87):
  doc+='\n### '+{1:'目标与依据',12:'空间设计与镜头',23:'工程设置',28:'灰模与标定',35:'静态姿态和净空',43:'样板与扩展',51:'拓扑和材质',58:'正式资产和接触',66:'光线与镜头',71:'完整装配',76:'采样与性能',81:'渲染与调色',87:'交付复核'}[i]+'\n\n'
 doc+=f"**{i:02}　{a['title']}　·　{a['status']}**　{a['result']}  \n证据　{a['evidence'][0]}\n\n"
with (out/'LosAngeles-review.md').open('x') as f:f.write(doc)

