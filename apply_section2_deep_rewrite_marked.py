import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import re

ns={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
W='{%s}'%ns['w']

file=Path(r'C:/Users/Haoran Yang/OneDrive/Desktop/CN-Manuscript-3.6-批注精修-20260311.docx')
if not file.exists():
    cands=sorted(Path(r'C:/Users/Haoran Yang/OneDrive/Desktop').glob('CN-Manuscript-3.6-*20260311.docx'), key=lambda p:p.stat().st_mtime, reverse=True)
    if not cands: raise SystemExit('doc not found')
    file=cands[0]

replacements={
'2.1 Structure characterizations': '【修改标记-S2-2.1】为构建“结构—性能”因果链，本节重点比较IM与SP两类Ni/CeO₂催化剂的界面结构差异及其可能的反应学意义。综合XRD、XPS、TEM、Raman与H₂-TPR结果可见，SP样品中Ni物种呈现更高分散度与更强Ni–Ce耦合特征，伴随更丰富的缺陷位与可迁移界面氧。该结构组合为CH₄活化、CO₂吸附/解离以及抗烧结抗积碳提供了统一解释框架。换言之，本节不仅证明“SP样品结构不同”，更要回答“该差异为何足以支撑后续性能跃升”。',
'2.2.1 Catalytic performances of different catalysts': '【修改标记-S2-2.2.1】在统一反应条件下，SP催化剂在活性、稳定性与光热利用效率上均优于IM样品，说明其优势并非单一指标提升，而是跨维度的一致性改进。具体而言，SP样品表现出更高的合成气生成速率与更低表观活化能，并在长时测试中保持更稳定的CH₄/CO₂转化水平。这一结果与2.1节揭示的“高分散Ni物种+强化金属-载体相互作用”结构特征相互印证，表明其对反应路径调控具有实质贡献。由此可将SP体系确定为后续级联实验与工艺放大的优选催化基础。',
'2.2.2 Synergistic catalytic performance of cascade DRM-FTO system': '【修改标记-S2-2.2.2】本小节的核心不是简单展示“串联可行”，而是阐明“前端合成气质量如何决定后端烯烃结果”。实验表明，当前端DRM稳定输出接近目标窗口的H₂/CO比时，后端FTO在250–270 ℃可获得更优的C₂⁺产率与烯烃选择性；同时，随WHSV降低，链增长相关产率提升，但CO₂转化存在阶段性回落，体现出选择性与转化率之间的可调权衡。该结果证明级联策略具备可设计的操作窗口，而非偶然的最佳点命中。工程上，“即产即用”串联路径减少中间调比与分离负担，是其系统效率优势的关键来源。',
'2.3.1 Material Balance Results': '【修改标记-S2-2.3.1】物料衡算用于回答“实验室反应网络能否在流程尺度闭合”。从模拟结果看，前端DRM可持续供给接近目标H₂/CO比的合成气，为后端FTO连续运行提供组成基础；经反应、分离与循环后，系统形成较稳定的气液物流分配与回收路径。值得强调的是，未反应组分的回用与多馏分协同产出共同提升了碳原子利用效率，使流程不再局限于单一产物导向。该结果为后续能耗、经济与环境评价提供了质量守恒层面的可信前提。',
'2.3.2 Energy Consumption Analysis': '【修改标记-S2-2.3.2】能耗分析的重点在于区分“能源结构优化”与“单纯能耗降低”。相较TDRM-FTO，PDRM-FTO通过引入太阳能光热驱动，显著削弱了对高品位电加热的依赖，从而在单位产品综合能耗和等效标煤消耗上均表现更优。该优势并非来自单一设备节能，而是由反应供能方式、流程串联结构与热量梯级利用共同贡献。与CMTO基准对比时，建议在正文明确“比较边界与功能单位一致性”，以进一步增强结论的可比性与学术严谨度。',
'2.3.3 Economic Analysis': '【修改标记-S2-2.3.3】经济分析应服务于“技术是否可部署”的核心问题。结果显示，尽管PDRM-FTO在前期设备集成上存在一定资本投入，但其运行阶段能源成本优势与产品价值结构改善可显著抬升财务表现，体现为更低单位生产成本与更高FIRR。建议在该节强化“成本敏感项”叙述（电价、原料价格、负荷系数、催化剂寿命），并补充关键参数的区间化说明，以提高结论对不同区域与政策情景的外推能力。整体而言，PDRM-FTO已呈现出由技术先进性向经济可行性的转化趋势。',
'2.3.4 Environmental Impact Assessment': '【修改标记-S2-2.3.4】环境评价结果表明，PDRM-FTO在GWP维度显著优于热催化对照路线及传统烯烃路径，其优势来自“低碳供能+CO₂资源化+流程内循环”三重协同。与单纯比较绝对排放值相比，本节更应突出排放来源拆分与边界一致性：即分别讨论反应直接排放、能源间接排放及上游原料属性对结果的贡献比例。通过这种结构化表达，可更清晰说明为何该路线具备近零甚至净负碳潜力。该结论与前述能效、经济结果共同构成工业化推进的环境论据。'
}


def para_text(p):
    return ''.join(t.text or '' for t in p.findall('.//w:t',ns)).strip()

def set_text(p,text):
    pPr=p.find('w:pPr',ns)
    for c in list(p):
        if c is not pPr:
            p.remove(c)
    r=ET.Element(W+'r'); t=ET.Element(W+'t'); t.text=text; r.append(t); p.append(r)

with zipfile.ZipFile(file,'r') as zin:
    root=ET.fromstring(zin.read('word/document.xml'))
body=root.find('w:body',ns)
children=list(body)
heading_re=re.compile(r'^\d+(\.\d+)*\s')

# get paragraph indices in body
pidx=[i for i,c in enumerate(children) if c.tag==W+'p']

for i in pidx:
    htxt=para_text(children[i])
    for h,nt in replacements.items():
        if htxt.startswith(h):
            # find next non-empty para not heading
            target=None
            for j in pidx:
                if j<=i: continue
                t=para_text(children[j])
                if not t: continue
                if heading_re.match(t):
                    break
                target=j; break
            if target is not None:
                set_text(children[target], nt)
            break

new_xml=ET.tostring(root,encoding='utf-8',xml_declaration=True)
tmp=file.with_suffix('.tmp.docx')
with zipfile.ZipFile(file,'r') as zin, zipfile.ZipFile(tmp,'w',zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data=zin.read(item.filename)
        if item.filename=='word/document.xml':
            data=new_xml
        zout.writestr(item, data)
tmp.replace(file)
print(f'UPDATED={file}')
