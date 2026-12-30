from pathlib import Path
import json,hashlib,re
out=Path('../../../outputs')
q=json.loads(Path('g90.json').read_text());records=q['records']
assert q['dirty']==[] and len(records)==90 and all(a['status']=='通过' and a['id']==i and a['revision']==q['revision']=='SZ-PJ02' and a['scope'] and a['evidence'] and a['title'] and a['result'] and not a['blockers'] for i,a in enumerate(records,1))
stats=json.loads(Path('metrics.json').read_text())
s="""# 苏州平江路 · 水巷精修

**SZ-PJ02　｜　单镜静帧 F1　｜　1913 × 1380　｜　Cycles CPU**

[可编辑工程](Suzhou-v2.blend)　·　[成图](Suzhou-v2.png)　·　[实景、初版与精修版对照](Suzhou-v2-comparison.png)　·　[回看第一版](Suzhou.png)

## 先看哪里

在对照图中从左至右看实景、第一版、第二版。上面三张图均保留全部像素。下方每个区域均为对应主图的一块 361 × 361 原尺寸裁片。放大到 100% 后看叶缘、沿岸砌石、外机下方、水面的亮线、灯骨与内框。

| 局部 | 本轮做法与回退 | 仍可辨认的差异 |
|---|---|---|
| 树叶 | 近冠重做 46,189 片叶，加入分段脊线、弯曲和卷边，复拍后减少过黄的透光。沿岸补草和垂柳细枝。 | 叶片仍按同类轮廓生成，簇间疏密和反光分布与照片不同。 |
| 石岸 | 错开石层，用三圈轮廓修掉规整直角，加入不同石色、颗粒和孔隙。去掉黑齿状独立苔藓的渲染可见性，按水位生成藻层。 | 个别转角的石色和砂浆比实景均匀，现场每块石头的排列无法从单张照片完整恢复。 |
| 粉墙 | 外机下、檐下与窗台旁分别给定雨痕源点。补齐第一轮漏掉的同名材质副本。检查遮罩，区分表面粉化、返潮和局部掉灰。 | 采用静态程序近似，源点按当前建筑坐标设置，移动线管或窗口后要跟着改。墙上的个别裂纹和题字没有逐一描摹。 |
| 水与远景 | 补桥后河房和栏杆、窗、灯及岸脚。用多尺度法线控制真实射线反射，降低细波强度，避免远窗糊成一片。 | 远处住宅和遮挡是估算，水中高光与倒影的形状和位置仍有偏差。 |
| 木作与灯笼 | 补窗内框、木条嵌板、钉头、藤蔓，收窄灯罩并加灯骨和暖芯。中央凹窗横档退进 0.605 米，消除穿过灯笼的横线。 | 牌匾留空，室内和店铺陈设简化，挂绿比实景更有规律。 |

## 量化对照

用同一幅原图、相同像素坐标比较，未二次对齐或重新调色。MAE 是 RGB 三通道平均绝对误差，单位是 8 位色值，越低越接近。SSIM 按灰度图计算，采用 scikit-image 默认窗口，动态范围 255。对比值只描述像素差异，普通枝叶的位置移动也会改变结果，不能当作写实度百分比。亮度为显示编码 RGB 按 0.2126、0.7152、0.0722 加权后取均值。

|区域|MAE 初版 → 精修|SSIM 初版 → 精修|平均亮度 实景 / 初版 / 精修|
|---|---:|---:|---:|
"""
for name,m in stats.items():s+=f"|{name}|{m[0]:.2f} → {m[1]:.2f}|{m[2]:.4f} → {m[3]:.4f}|{m[4]} / {m[5]} / {m[6]}|\n"
s+="""
测量矩形以左上角为原点，右下端点不计入。树冠 (12,8)–(377,498)，石岸 (912,915)–(1403,1250)，白墙 (1319,160)–(1717,412)，桥与倒影 (253,698)–(770,1280)，木窗 (825,531)–(1169,916)。与第一版复查取相同区域，石岸为本轮新增。对照板底部另取等大的观察窗，便于放大查看。

""" + Path('assessment.md').read_text()+"""
## 工程和重现

在 Blender 5.2.3 LTS 中打开。数字小键盘 0 进入主相机，F12 渲染静帧。工程只使用内置节点，无外部图片纹理、字体、缓存或插件依赖。默认实体预览与最终光线追踪有差别。文件保留 149 个网格对象，其中 Algae / Moss 是已停用的试验件。记录的基础网格数量包含这个试验件。全场另有 7 盏灯和 1 台相机。

- 00 为相机。01 为河道和街巷。02 为桥。03–05 为房屋。06–08 为木作、瓦口与石工。09–11 为树、草及挂绿。12 为灯笼、管线和外机。13 为灯光。14 为保留的空辅助集合。
- 叶片和石块按材料分组。在编辑模式下悬停一个独立部件并按 L 选取相连几何，必要时按 P 分离。由同一材质控制的构件会一起改变颜色。
- 建模以 70 毫米主机位为准。单照估算，桥长 13.2 米、宽 3.7 米、净跨 6 米。没有现场测绘。侧视检查用于查连接和纵深，镜头外的街道尽头和背面未按完整街区制作。
- 水面、墙面、后排窗面和植物使用适量着色器补光，渲染还用区光控制冷暖。此处追求画面匹配，未对照现场测光做辐射标定。可见光形和纹理在渲染中直接产生，未贴用实景照片，也没有在渲染后修图。
- 分辨率为 1913 × 1380，方形像素，Standard、EV 0、sRGB、PNG RGB8，Cycles CPU，自适应 5–16 采样，阈值 0.052，种子 0，OpenImageDenoise。工程范围 1–1 帧。只做静帧，动态、音频和编码条款按单帧实际依赖和无音轨逐项核对，未制作视频。

## 依据与版本

摄影参考为 Kevin A. McGill 的 [A stone arch bridge in Pingjiang Road, Suzhou](https://commons.wikimedia.org/wiki/File:A_stone_arch_bridge_in_Pingjiang_Road,_Suzhou.jpg)，2012 年 1 月 4 日。对照板的实景原图及其裁切沿用 [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0/)。桥名根据桥额、拱眉、[苏州市地方志](https://dfzb.suzhou.gov.cn/dfzb/szdq/201811/93f014f81a794a7292a8b29a427149d0.shtml)及[侧向资料](http://www.china-qiao.com/ql16/szql/szql190.htm)推定为胡厢使桥。

流程按[仓库当前固定版本](https://github.com/cyzhang2023-gif/Harry-Potter---Blender/tree/01c6726bcc63dbb1137cb7f1b66a6e2ad010f1cc/.agents/skills/blender-production-90/references/edinburgh)的样板、扩展、风化、分层试光和复验方法执行。保留苏州首版相机和显示转换。按仓库同字段人工复核并用本轮断言检查连续性，未下载或执行仓库自带脚本。

## 文件校验

"""
for suffix in ['.blend','.png','-comparison.png']:
 p=out/('Suzhou-v2'+suffix);s+=f"- {p.name}　SHA-256 `{hashlib.sha256(p.read_bytes()).hexdigest()}`\n"
s+="""
## 90 项记录

01–42 是在第一版原证据和机位复核基础上保留的基线。43 起重新验收，49–55 在内框修复后复查。不同轮次的原像素局部只用于查看当时的单项变更，全部变更合并后以最终对照图为准。审查简称对应本会话 work/suzhou 以及 v2/cache 内的图和日志。根目录第一版可直接回退。v2/lighting.blend 是交付版候选副本。

"""
stages=['目标与风险','高清取证','空间与比例','单幅镜头','工程设置','白模基线','静态机位与净空','样板和整景','拓扑和材质','静态资产与模拟边界','光照与摄影','整景复验','渲染和恢复','输出','交付']
for i,t in zip([1,6,12,18,23,28,35,43,51,58,66,71,76,81,87],stages):records[i-1]['section']=t
for a in records:
 if 'section' in a:s+='\n### '+a['section']+'\n\n|节点|项目|状态|结果|核验依据|\n|---:|---|---|---|---|\n'
 s+='|%02d|%s|%s|%s|%s|\n'%(a['id'],a['title'].strip(),a['status'],a['result'].replace('|','／').replace('；','。'),'、'.join(a['evidence']).replace('|','／'))
assert list(map(int,re.findall(r'^\|(\d\d)\|[^|]+\|通过\|',s,re.M)))==list(range(1,91))
with (out/'Suzhou-v2-review.md').open('x') as f:f.write(s)

