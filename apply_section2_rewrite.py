from docx import Document
from docx.oxml import OxmlElement
from docx.text.paragraph import Paragraph
from pathlib import Path
import re

file = Path(r"C:/Users/Haoran Yang/OneDrive/Desktop/CN-Manuscript-3.6-批注精修-20260311.docx")
if not file.exists():
    cands = sorted(Path(r"C:/Users/Haoran Yang/OneDrive/Desktop").glob("CN-Manuscript-3.6-*20260311.docx"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not cands:
        raise SystemExit("target doc not found")
    file = cands[0]

doc = Document(str(file))

text_2_intro = (
"本章围绕“结构调控—反应性能—系统耦合—工业可行性”的逻辑主线展开，旨在建立从催化材料设计到工程放大的完整证据链。"
"首先，基于XRD、XPS、TEM、Raman、EPR及电化学测试等多维表征，明确了SP法诱导形成的Ni–Ce界面耦合、氧空位富集与Ni物种高分散结构特征；"
"其次，通过光热DRM活性、稳定性及动力学参数比较，验证该界面结构对CH₄/CO₂协同活化与合成气定向调控的促进作用；"
"进一步，在串联DRM-FTO体系中阐明前端合成气组成与后端烯烃选择性之间的匹配关系及其操作窗口；"
"最后，通过流程模拟、TEA与LCA评估该技术在能效、经济性与减碳效益方面的放大潜力。"
"上述结果共同表明，所提出的光热级联路线不仅在催化层面具备可验证的性能优势，也在系统层面呈现出面向工业应用的可行性。"
)

text_22_intro = (
"为实现CH₄与CO₂向低碳烯烃的高效协同转化，本研究构建了“前端光热DRM + 后端热催化FTO”的级联反应体系。"
"该体系的核心在于：通过前端光热场实现对DRM产物H₂/CO比的可控输出，并与后端FTO的动力学需求进行匹配，从而在常压与相对温和条件下提高C₂⁺烯烃选择性。"
"基于这一目标，本节按“催化剂本征能力—操作窗口调控—级联协同表现”三层逻辑展开：首先比较不同制备方法催化剂的活性与稳定性差异，明确SP催化剂的性能优势；"
"随后考察光强、空速与反应温度对DRM产率及H₂/CO比的影响，建立可操作窗口；"
"最终结合串联实验结果，揭示前端合成气定制与后端烯烃生成之间的耦合关系。"
"该分析不仅回答“哪种催化剂更优”，更回答“为何在级联系统中更优”。"
)

text_222_intro = (
"在级联DRM-FTO体系中，前端DRM段在优化光热条件下稳定输出H₂/CO≈0.97的合成气，并在常压下直接输入后端FTO反应器，实现“即产即用”的连续耦合。"
"该合成气组成与FTO低碳烯烃生成所需氢碳比高度匹配，使系统在250 ℃附近获得较优的烯烃选择性与C₂⁺产率。"
"进一步地，随着后端WHSV降低（通过增加催化剂装填量实现），C₂⁺与烯烃收率显著提升，表明较长停留时间有利于CO转化与链增长；"
"与此同时，CO₂转化率出现下降，提示体系中逆水煤气变换等竞争路径可能增强。"
"该结果揭示了级联系统的核心权衡关系：即在“高烯烃选择性”与“高CO₂转化率”之间存在可调操作窗口。"
"从工程角度看，该耦合策略通过反应器直接串联，减少了传统分段工艺中气体冷却、调比与中间分离环节，降低了流程复杂度与显热损失，并提高了碳元素在系统内的连续利用效率。"
"结合表1与温度窗口实验可见，当后端维持250–270 ℃且采用较低WHSV时，体系可在稳定运行中兼顾较高烯烃占比与产率，体现出由“催化剂性能优势”向“系统协同优势”的有效传递。"
)

text_23_intro = (
"基于2.2节确定的最优级联反应窗口，本节进一步从工业放大视角评估PDRM-FTO路线的可行性。"
"评价重点不再局限于实验室尺度的转化率与选择性，而是转向“物料平衡—能效结构—经济回报—碳足迹”四个维度，以验证该路线是否能够将催化层面的性能优势转化为工程层面的综合优势。"
"物料衡算结果显示，前端DRM可稳定供给接近目标比值的合成气，为后端FTO连续运行提供了组成基础；"
"能耗分析进一步表明，光热驱动显著降低了对高碳电加热的依赖，使单位产品综合能耗与等效标煤消耗明显下降。"
"经济评价中，PDRM-FTO在总生产成本与内部收益率上优于传统热催化对照路线，说明其在碳约束情景下具备更强财务韧性。"
"LCA结果则从环境维度补充证据，显示该工艺在GWP指标上可实现显著减排。"
"总体而言，2.3节的结果与2.2节形成前后呼应：即“由可控合成气驱动的级联反应策略”不仅在实验层面有效，也具备产业化推进所需的系统性优势。"
)

heading_map = {
    "2 Results and Discussion": (text_2_intro, "insert"),
    "2.2 Catalytic performance of cascade system": (text_22_intro, "replace_next"),
    "2.2.2 Synergistic catalytic performance of cascade DRM-FTO system": (text_222_intro, "replace_next"),
    "2.3 Process simulation and industrial feasibility analysis": (text_23_intro, "replace_next"),
}

heading_pattern = re.compile(r"^\d+(\.\d+)*\s")

paras = doc.paragraphs
for i, p in enumerate(paras):
    t = p.text.strip()
    for h, (new_text, mode) in heading_map.items():
        if t.startswith(h):
            if mode == "insert":
                new_p = OxmlElement("w:p")
                p._p.addnext(new_p)
                para = Paragraph(new_p, p._parent)
                para.add_run(new_text)
            else:
                j = i + 1
                while j < len(doc.paragraphs) and not doc.paragraphs[j].text.strip():
                    j += 1
                if j < len(doc.paragraphs) and not heading_pattern.match(doc.paragraphs[j].text.strip()):
                    doc.paragraphs[j].text = new_text
                else:
                    new_p = OxmlElement("w:p")
                    p._p.addnext(new_p)
                    para = Paragraph(new_p, p._parent)
                    para.add_run(new_text)
            break

doc.save(str(file))
print(f"UPDATED={file}")
