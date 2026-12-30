import json
from pathlib import Path
records=json.load(open('g90.json'))['records']
assert len(records)==90 and all(a['id']==j+1 and a['status']=='通过' and a['scope'] and a['result'] and a['title'] and a['evidence'] and not a['blockers'] for j,a in enumerate(records))
stages=['目标与边界','参考与尺度','空间拆解','镜头规划','工程设置','白模与标定','静态镜头与通视','代表构件及扩展','材质与表面','正式资产与时域范围','光线与摄影','全场复拍','渲染预算与恢复','成图与输出','交付复核']
report=Path('record.md').read_text()
report+="""

## 逐项记录

以下记录均属于 SZ-PJ01 单镜静帧 F1。证据简称对应本次工作目录 `work/suzhou/` 下的 `cache`、`audit`、`versions`、参考照片或检查输出。早期试版用于追溯，交付版以 Suzhou.blend 为准。

复查中有两次影响画面的回退。上层檐角偏左约 41 像素，调整进深后横差降至 8.2 像素。检查倒影时发现桥后露出过大的空墙，回到第 49 项补远岸砌石与灌木，复核几何、灯光和倒影。表中记录修正后的结论。

"""
for i,t in zip([1,6,12,18,23,28,35,43,51,58,66,71,76,81,87],stages):
 records[i-1]['section']=t
for a in records:
 if 'section' in a:report+='\n### '+a['section']+'\n\n|序号|项目|状态|依据与结果|证据|\n|---:|---|---|---|---|\n'
 report+='|%02d|%s|%s|%s|%s|\n'%(a['id'],a['title'].strip(),a['status'],a['result'].replace('|','／').replace('；','。'),'、'.join(a['evidence']).replace('|','／'))
with open('../../outputs/Suzhou-review.md','x') as f:f.write(report)
