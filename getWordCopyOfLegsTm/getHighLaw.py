# Explanation : https://claude.ai/chat/77def5a5-d681-4444-871e-ddc859e34c82

import json
import re
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

RTL_MARK = "\u200F"
RLM = "\u200F"

def fix_rtl_text(text):
    text = re.sub(r'(\d+)', RLM + r'\1' + RLM, text)
    text = re.sub(r'([-–—:،؛\.!؟()])', RLM + r'\1' + RLM, text)
    return text

def set_rtl_paragraph(paragraph):
    paragraph.paragraph_format.bidi = True
    pPr = paragraph._p.get_or_add_pPr()
    jc = OxmlElement('w:jc')
    jc.set(qn('w:val'), 'right')
    pPr.append(jc)

def set_rtl_run(run):
    run.font.name = 'Arial'
    rPr = run._r.get_or_add_rPr()
    lang = OxmlElement('w:lang')
    lang.set(qn('w:val'), 'ar-JO')
    lang.set(qn('w:eastAsia'), 'ar-JO')
    lang.set(qn('w:bidi'), 'ar-JO')
    rPr.append(lang)


with open(r"Mod_V01.json", 'r', encoding='utf-8-sig') as f:
    data = json.load(f)

for leg in data:
    law_info = leg.get("law_info", {})
    title = law_info.get("title", "")
    
    if title == "قانون رقم 30 لسنة 1987 (قانون المجلس الاعلى للعلوم والتكنولوجيا لسنة 1987) وتعديلاته":
        tm_ln = leg.get("timeline_data", [])
        
        for tm in tm_ln:
            mod_title = tm.get("title", "")
            articles = tm.get("full_text_subjects", [])
            
            safe_name = re.sub(r'[\\/*?:"<>|]', "", mod_title)
            doc = Document()
            
            for art in articles:
                art_title = art.get("title", "")
                art_content = art.get("content", "")

                # ===== Title =====
                p_title = doc.add_paragraph()
                p_title.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                set_rtl_paragraph(p_title)
                
                run_title = p_title.add_run(RTL_MARK + fix_rtl_text(art_title))
                run_title.bold = True
                run_title.font.size = Pt(14)
                set_rtl_run(run_title)

                # ===== Content =====
                p_content = doc.add_paragraph()
                p_content.alignment = WD_ALIGN_PARAGRAPH.RIGHT
                set_rtl_paragraph(p_content)
                
                run_content = p_content.add_run(RTL_MARK + fix_rtl_text(art_content))
                run_content.font.size = Pt(12)
                set_rtl_run(run_content)

                # ===== Empty Line =====
                empty_p = doc.add_paragraph()
                set_rtl_paragraph(empty_p)
            
            doc.save(f"{safe_name}.docx")
            print(f"✅ تم حفظ: {safe_name}.docx")

print("🎉 انتهى!")