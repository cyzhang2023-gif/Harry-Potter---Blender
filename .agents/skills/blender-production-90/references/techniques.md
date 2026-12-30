# 教程与技术

[按问题查阅](library.md) · 本页提供技术建议。课程摘要来自《Blender 通用知识库》1.0，使用前核对原始链接、软件版本与适用性。练习仅限已开放的节点，涉及写入的操作须有授权。

## 网站与原始课程

[Blender Studio](https://studio.blender.org/) 适合查真实生产经验与系统课程。[Studio Blog](https://studio.blender.org/blog/) 适合追溯具体制作决策。[Blender Conference](https://conference.blender.org/) 和 [Blender 官方频道](https://www.youtube.com/@BlenderOfficial) 适合查演讲与演示。[官方手册](https://docs.blender.org/manual/en/latest/) 适合核对功能及参数。[生产管线概览](https://studio.blender.org/tools/pipeline-overview/introduction) 适合梳理协作与依赖。

T01–T10 来自用户提供的教程索引，T11–T13 是正文直接引用的技术文档。下表最后一列为建议练习。部分课程完整内容或工程可能需要登录或订阅。手册的 latest 链接会变化，执行前按实际 Blender 版本核对节点名称、接口和渲染器支持。

| 编号 | 原始资料 | 类型 | 核心内容 | 建议练习 |
|---|---|---|---|---|
| T01 | [Animation Previs/Layout Workshop](https://www.youtube.com/watch?v=XZtJ64g5VQQ) | Blender Conference 2024 · Hjalti Hjálmarsson | 从镜头表达出发做预演与布局。 | 同一动作做远、中、近三种调度，静音比较观众先看哪里。 |
| T02 | [Ice Cream Parlour · Previs and Layout](https://studio.blender.org/training/ice-cream-parlour-previs-and-layout/) | Blender Studio · 约两小时扩展课 | 把故事板放进三维场景，比较机位与剪辑方案。 | 用同一组代理物剪两版，标注每个切点为何保留。 |
| T03 | [Charge Previsualization](https://studio.blender.org/blog/charge-previsualization/) | Blender Studio · 制作复盘 | 研究前期视觉化、探索与剪辑的关系。 | 删掉一镜，检查动作因果是否仍清楚。 |
| T04 | [Modeling](https://studio.blender.org/tools/pipeline-overview/asset-creation/modeling) | Blender Studio · 资产规范 | 设计确认后，规划能支撑材质、绑定和动画的拓扑。 | 交付转台、线框、尺寸表和极限姿势。 |
| T05 | [Procedural Fantasy City Creation Using Geometry Nodes](https://www.youtube.com/watch?v=7aP_QAypcBM) | Blender Conference 2022 · 技术演讲 | 理解地形、布局、模块与程序生成之间的关系。 | 先建一个街区，再改变种子、边界和道路宽度，检查穿插。 |
| T06 | [Geometry Nodes from Scratch](https://studio.blender.org/training/geometry-nodes-from-scratch/) | Blender Studio · 系统课程 | 从字段、属性和几何操作建立可调整的生成器。 | 完成可控制密度、朝向、种子和禁布区域的散布器。 |
| T07 | [Procedural Shading](https://studio.blender.org/training/procedural-shading/) | Blender Studio · 系统课程 | 把程序化纹理、遮罩与节点运算组合成材料。 | 在近景、远景及侧光下检查同一材质。 |
| T08 | [Sprite Fright · Set Dressing Tips](https://studio.blender.org/blog/sprite-fright-set-dressing-tips/) | Blender Studio · 场景美术 | 按镜头组织可见资产，用临时灯光检查视觉层次。 | 关闭一个装饰集合，判断叙事信息和主体辨识度有何变化。 |
| T09 | [Lighting · From Concept to Render](https://studio.blender.org/blog/wing-it-from-concept-to-render/) | Blender Studio · 灯光复盘 | 早期试光、概念反馈与合成如何共同塑造画面。 | 分别保存单主光、补光、气氛及合成结果，比较灰阶层次。 |
| T10 | [Design Principles](https://studio.blender.org/tools/pipeline-overview/design-principles) | Blender Studio · 生产管线 | 了解协作、工具选择、资产共享与工作流的设计原则。 | 画出资产到镜头的依赖图，演练回退一个母件版本。 |
| T11 | [Instances](https://docs.blender.org/manual/en/latest/modeling/geometry_nodes/instances.html) | Blender Manual · 实例 | 理解实例引用与实体几何的区别。 | 比较实例化与实体化后的内存、修改范围和网格需求。 |
| T12 | [Follow Path Constraint](https://docs.blender.org/manual/en/5.2/animation/constraints/relationship/follow_path.html) | Blender Manual · 路径约束 | 沿曲线移动并选择是否让朝向跟随路径。 | 同一路径分别测试自动朝向和独立注视目标。 |
| T13 | [Render Passes](https://docs.blender.org/manual/en/latest/render/layers/passes.html) | Blender Manual · 渲染通道 | 按合成任务选择需要的数据。 | 从一张多层测试帧分离对象、深度及发光区域。 |

**交叉查阅**　T02 是 T01 的扩展教学，可先看演讲再做练习。T05 另有[会议页面](https://conference.blender.org/2022/presentations/1385/)。T08 可配合[灯光与场景布置复盘](https://studio.blender.org/blog/sprite-fright-workflow-lighting-set-dressing/)阅读。

## K01 参考、透视与尺度

先把主图分成轮廓、留白、遮挡、地标、尺度锚点、光影六类。标注来源、视角和能证明的内容。依据优先级取决于问题。尺寸优先看带尺度的实测资料，外观优先看目标版本主图，深度优先看侧后角度，节奏优先看连续视频。

- 从地平线、平行线汇聚、画幅和镜头偏移估算机位。单张图通常无法唯一确定绝对尺寸和焦距。
- 先定一个可信尺寸，再画平面、剖面与空间连接。给不确定尺寸设置区间，用第二角度排除错误方案。
- 固定一台对照相机和一台拍摄相机。比较轮廓占画宽比例、地标顺序与空白区域。留一个未用于拟合的地标做独立验证。
- **失败信号**　从正面像、侧面塌，或靠改焦距才能遮住比例错误。回节点 12–15 或 33。

## K02 建模与可编辑性

先识别结构类型，再决定工具。下列工具同时包含教程提及的修改器与补充操作建议。修改器按堆栈顺序求值，排列会改变结果。参考[修改器手册](https://docs.blender.org/manual/en/latest/modeling/modifiers/introduction.html)。

| 方法 | 适合解决 | 先验什么 |
|---|---|---|
| Mirror、Array | 对称体与等距模块 | 镜像面、原点、首尾拼接与转角 |
| Boolean、Solidify | 真实开口和薄壳厚度 | 切口、背面、内外法线、非均匀缩放 |
| Bevel、Weighted Normal | 边缘高光与部分硬表面阴影 | 倒角宽度、极窄面和掠射角阴影 |
| Subdivision Surface、Shrinkwrap | 连续曲面与表面贴合 | 控制线、曲率、极区和变形 |
| Curve、Screw、Lattice | 曲线构件、旋转体和整体变形 | 局部轴向、截面、接缝、扭转 |
| Displace、Decimate | 几何起伏和远景简化 | 轮廓、碰撞、UV 与运动时闪烁 |

**可复用样板**　以一段拱廊为例，先做柱轴、拱脚、净高和墙厚，再做一跨及转角，最后测试连续排布和不同跨度。保留母件，修改柱距后验证端点和支撑。只在交付、导出或下游处理确有需要时对副本应用修改器。

**按资产分支**　建筑重点看平剖面和连通性。机械先放轴心、限位与传动件。有机体先看骨性标志、轮廓与关节活动范围。需要变形的网格先验证极限姿势，再确定布线与细分。

## K03 Geometry Nodes 与场景布置

**散布练习**　地形输入 → 计算坡度及区域权重 → 排除道路与通道 → 表面布点 → 按点选择实例 → 控制高度、旋转和比例 → 与地形合并。参照 T05、T06、T11。

| 任务 | 节点或数据 | 常见误判 |
|---|---|---|
| 读取数据 | Position、Normal、Object Info、Collection Info | 混用局部与世界空间，或误把向量当作标量 |
| 计算规则 | Field、Attribute、Domain、Selection、Geometry Proximity、Raycast | 在错误的数据域读取字段，漏掉无命中的射线 |
| 布局重复件 | Distribute Points on Faces、Instance on Points、Random Value | 随机数未绑定稳定标识，拓扑变化引发跳动 |
| 曲线生成 | Mesh Line、Resample Curve、Curve to Mesh | 采样不足、截面法线翻转、转角自交 |
| 几何组合 | Set Position、Join Geometry、Realize Instances | 过早实体化，重复几何导致内存增长 |
| 可复用及动态逻辑 | Node Groups、Simulation Zone | 组输入缺尺度说明，缓存未随上游改动更新 |

**场景美术**　前景提供遮挡和速度参照，中景承载动作，背景提供方向与尺度。按功能拆集合，先关掉装饰看主构图，再分组加回。测试低密度、默认、高密度及另一随机种子。合格条件是主体仍清楚、通道可用、边界没有明显穿插。

## K04 摄影机、动画与视差

建议将控制拆为曲线路径、Travel 位移、Aim 朝向、Look Target 注视目标、Bank 侧倾和 Camera 镜头参数。控制层是搭建设计，可用 Empty 和约束实现。先单独测试每层，再组合。

| 操作 | 工具 | 检查 |
|---|---|---|
| 路线和速度 | Bézier Curve、Follow Path、Graph Editor | 采样实际世界位移，参数匀速未必代表空间匀速 |
| 视线与侧倾 | Track To、Damped Track、Empty | 朝向轴、上方轴、翻转和地平线 |
| 时间与联动 | Dope Sheet、Drivers、Child Of | 接触时刻、依赖循环、切换前后姿态 |
| 运动审查 | Motion Paths、NLA Editor、F 曲线 | 轨迹弧线、动作叠加、速度与加速度突变 |

**视差估算**　固定焦距、相机只做横向平移、物体静止且深度近似不变时，屏幕速度大小约为 f × V ÷ Z。f 按像素，V 为每秒横向位移，Z 为同单位的相机空间深度。2 米处参照物的屏幕速度约为 10 米处的 5 倍。大幅旋转、变焦或沿光轴推进时应直接看投影轨迹。

**穿越试验**　先标入口、出口和视线目标，再查主体完整外形、附件、相机近裁面及高速子帧。分别看屏幕投影、三维通过顺序和常速连播，三项独立记录。

## K05 PBR 与程序化材质

| 信息层 | 典型工具 | 验证 |
|---|---|---|
| 颜色与图案 | Base Color、Texture Coordinate、Mapping、Noise、Voronoi | 中性照明下看尺度、拉伸与重复，避免把固定光影烘进底色 |
| 镜面响应 | Principled BSDF、Roughness、Metallic、IOR | 大柔光与硬侧光下各转一次，观察高光范围和材质边界 |
| 表面起伏 | Normal Map、Bump、Height、Displacement | 法线与凹凸主要改变着色，实际几何置换才改变轮廓。确认细分与渲染选项 |
| 特殊材料 | Transmission、Subsurface、Emission | 对照真实厚度、透射背景、强光溢出和主体可辨识度 |
| 环境痕迹 | AO、Mask、Color Ramp、Mix、Math、Vector Math、Map Range | 磨损、积尘、水渍与结构受力、朝向和水流一致 |

**操作顺序**　先查 UV、棋盘格和纹素密度。色彩图按文件编码读取，法线、粗糙度和高度等数据图通常使用 Non-Color。先调单一材料，再按物理原因混合。最后在近景、远景和运动状态下核对。参考[法线贴图说明](https://docs.blender.org/manual/en/latest/render/shader_nodes/displacement/normal_map.html)。

## K06 动作、绑定与模拟

关键姿态 → 时间与间距 → 轨迹和曲线 → 接触、重心与惯性 → 次级运动。绑定前检查枢轴、局部坐标与活动范围。机械件测试极限位，角色测试关节挤压和伸展，布料与毛发检查碰撞厚度和快速转向。

物理特效先小范围试算。记录单位、时间步长、碰撞体、随机种子、缓存区间和预热帧。上游动作变化后检查缓存依赖，抽查复开结果、首尾帧及分段边界。

## K07 灯光、渲染与合成

- **灯光**　早期用简易灯光检查构图。正式阶段锁视图变换与曝光，分主光、补光、轮廓、局部光源、环境和体积逐次对照。灰阶缩图看主体，原像素看溢出、噪声和边缘。
- **引擎**　Workbench 适合看几何和粗动作。EEVEE 可快速检查实时着色。Cycles 适合需要路径追踪的画面。渲染器差异可能改变透明、反射与光影，最终测试使用目标引擎。
- **测试**　固定机位、帧号和照明，比较采样、Adaptive Sampling、Denoising、Motion Blur 和景深的影响。在反射、毛发及暗部连续检查多帧。
- **通道**　Combined 看主画面。Z 提供深度，Mist 提供映射后的距离信息。Normal 与 Vector 提供法线和运动信息。Diffuse、Glossy、Emission 按合成目的选取。Cryptomatte 用于按对象或材质生成遮罩。引擎与版本决定可选项。
- **交接**　按需使用 View Layers、OpenEXR Multilayer 与 Compositor。试写一帧再读回，核对通道、线性数据、透明边和色彩管理。参照 T13、[文件输出节点](https://docs.blender.org/manual/en/5.1/compositing/types/output/file_output.html)和 [Cryptomatte](https://docs.blender.org/manual/en/4.5/compositing/types/mask/cryptomatte.html)。

## K08 资产管理、声音与交付

母件与镜头装配分离。记录资产版本、镜头引用、可覆写参数、修改影响和可回退版。复杂场景按集合管理前中后景。更换母件后检查所有引用它的镜头。

用 Video Sequencer 或同类剪辑工具先做带临时声音的动态分镜。分开检查音乐、环境、拟音、运动声、冲击和空间混响。静音验动作，带声验节奏，音效不能掩盖动作缺帧。

用 FFmpeg 或同类工具核对编码和可解码性。核对首尾、帧数、时间基、时长、声道、音画同步与段落接缝。对恒定帧率视频，帧数等于末帧减首帧加一，时长等于帧数除以帧率。变帧率媒体按时间戳审查。
