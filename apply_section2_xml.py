import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path
import re

ns = {'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
W = '{%s}' % ns['w']

file = Path(r'C:/Users/Haoran Yang/OneDrive/Desktop/CN-Manuscript-3.6-批注精修-20260311.docx')
if not file.exists():
    cands = sorted(Path(r'C:/Users/Haoran Yang/OneDrive/Desktop').glob('CN-Manuscript-3.6-*20260311.docx'), key=lambda p: p.stat().st_mtime, reverse=True)
    if not cands:
        raise SystemExit('target not found')
    file = cands[0]

text_2_intro = "本章围绕“结构调控—反应性能—系统耦合—工业可行性”的逻辑主线展开，旨在建立从催化材料设计到工程放大的完整证据链。首先，基于XRD、XPS、TEM、Raman、EPR及电化学测试等多维表征，明确了SP法诱导形成的Ni–Ce界面耦合、氧空位富集与Ni物种高分散结构特征；其次，通过光热DRM活性、稳定性及动力学参数比较，验证该界面结构对CH₄/CO₂协同活化与合成气定向调控的促进作用；进一步，在串联DRM-FTO体系中阐明前端合成气组成与后端烯烃选择性之间的匹配关系及其操作窗口；最后，通过流程模拟、TEA与LCA评估该技术在能效、经济性与减碳效益方面的放大潜力。上述结果共同表明，所提出的光热级联路线不仅在催化层面具备可验证的性能优势，也在系统层面呈现出面向工业应用的可行性。"
text_22_intro = "为实现CH₄与CO₂向低碳烯烃的高效协同转化，本研究构建了“前端光热DRM + 后端热催化FTO”的级联反应体系。该体系的核心在于：通过前端光热场实现对DRM产物H₂/CO比的可控输出，并与后端FTO的动力学需求进行匹配，从而在常压与相对温和条件下提高C₂⁺烯烃选择性。基于这一目标，本节按“催化剂本征能力—操作窗口调控—级联协同表现”三层逻辑展开：首先比较不同制备方法催化剂的活性与稳定性差异，明确SP催化剂的性能优势；随后考察光强、空速与反应温度对DRM产率及H₂/CO比的影响，建立可操作窗口；最终结合串联实验结果，揭示前端合成气定制与后端烯烃生成之间的耦合关系。该分析不仅回答“哪种催化剂更优”，更回答“为何在级联系统中更优”。"
text_222_intro = "在级联DRM-FTO体系中，前端DRM段在优化光热条件下稳定输出H₂/CO≈0.97的合成气，并在常压下直接输入后端FTO反应器，实现“即产即用”的连续耦合。该合成气组成与FTO低碳烯烃生成所需氢碳比高度匹配，使系统在250 ℃附近获得较优的烯烃选择性与C₂⁺产率。进一步地，随着后端WHSV降低（通过增加催化剂装填量实现），C₂⁺与烯烃收率显著提升，表明较长停留时间有利于CO转化与链增长；与此同时，CO₂转化率出现下降，提示体系中逆水煤气变换等竞争路径可能增强。该结果揭示了级联系统的核心权衡关系：即在“高烯烃选择性”与“高CO₂转化率”之间存在可调操作窗口。从工程角度看，该耦合策略通过反应器直接串联，减少了传统分段工艺中气体冷却、调比与中间分离环节，降低了流程复杂度与显热损失，并提高了碳元素在系统内的连续利用效率。结合表1与温度窗口实验可见，当后端维持250–270 ℃且采用较低WHSV时，体系可在稳定运行中兼顾较高烯烃占比与产率，体现出由“催化剂性能优势”向“系统协同优势”的有效传递。"
text_23_intro = "基于2.2节确定的最优级联反应窗口，本节进一步从工业放大视角评估PDRM-FTO路线的可行性。评价重点不再局限于实验室尺度的转化率与选择性，而是转向“物料平衡—能效结构—经济回报—碳足迹”四个维度，以验证该路线是否能够将催化层面的性能优势转化为工程层面的综合优势。物料衡算结果显示，前端DRM可稳定供给接近目标比值的合成气，为后端FTO连续运行提供了组成基础；能耗分析进一步表明，光热驱动显著降低了对高碳电加热的依赖，使单位产品综合能耗与等效标煤消耗明显下降。经济评价中，PDRM-FTO在总生产成本与内部收益率上优于传统热催化对照路线，说明其在碳约束情景下具备更强财务韧性。LCA结果则从环境维度补充证据，显示该工艺在GWP指标上可实现显著减排。总体而言，2.3节的结果与2.2节形成前后呼应：即“由可控合成气驱动的级联反应策略”不仅在实验层面有效，也具备产业化推进所需的系统性优势。"


def para_text(p):
    return ''.join(t.text or '' for t in p.findall('.//w:t', ns)).strip()

def set_para_text(p, text):
    pPr = p.find('w:pPr', ns)
    for child in list(p):
        if child is not pPr:
            p.remove(child)
    r = ET.Element(W+'r')
    t = ET.Element(W+'t')
    if text.startswith(' ') or text.endswith(' '):
        t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
    t.text = text
    r.append(t)
    p.append(r)

def new_para(text):
    p = ET.Element(W+'p')
    r = ET.Element(W+'r')
    t = ET.Element(W+'t')
    t.text = text
    r.append(t)
    p.append(r)
    return p

with zipfile.ZipFile(file, 'r') as zin:
    xml = zin.read('word/document.xml')
root = ET.fromstring(xml)
body = root.find('w:body', ns)
children = list(body)

# collect indices of paragraph elements in body
p_indices = [i for i,c in enumerate(children) if c.tag == W+'p']

def find_heading(prefix):
    for i in p_indices:
        t = para_text(children[i])
        if t.startswith(prefix):
            return i
    return None

def next_nonempty_para_idx(start_i):
    heading_re = re.compile(r'^\d+(\.\d+)*\s')
    for j in p_indices:
        if j <= start_i:
            continue
        t = para_text(children[j])
        if not t:
            continue
        return j, bool(heading_re.match(t))
    return None, True

# insert intro after chapter 2 heading
idx = find_heading('2 Results and Discussion')
if idx is not None:
    body.insert(idx+1, new_para(text_2_intro))
    children = list(body); p_indices = [i for i,c in enumerate(children) if c.tag == W+'p']

for heading, txt in [
    ('2.2 Catalytic performance of cascade system', text_22_intro),
    ('2.2.2 Synergistic catalytic performance of cascade DRM-FTO system', text_222_intro),
    ('2.3 Process simulation and industrial feasibility analysis', text_23_intro),
]:
    idx = find_heading(heading)
    if idx is None:
        continue
    j, is_heading = next_nonempty_para_idx(idx)
    if j is None or is_heading:
        body.insert(idx+1, new_para(txt))
        children = list(body); p_indices = [i for i,c in enumerate(children) if c.tag == W+'p']
    else:
        set_para_text(children[j], txt)

new_xml = ET.tostring(root, encoding='utf-8', xml_declaration=True)

tmp = file.with_suffix('.tmp.docx')
with zipfile.ZipFile(file, 'r') as zin, zipfile.ZipFile(tmp, 'w', zipfile.ZIP_DEFLATED) as zout:
    for item in zin.infolist():
        data = zin.read(item.filename)
        if item.filename == 'word/document.xml':
            data = new_xml
        zout.writestr(item, data)

tmp.replace(file)
print(f'UPDATED={file}')
