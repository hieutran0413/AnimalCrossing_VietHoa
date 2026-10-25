#!/usr/bin/env python3
import os
import json
import glob
import re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")

def protect_tags(text):
    tags = []
    def save_tag(m):
        tags.append(m.group(0))
        return f"___TAG_{len(tags)-1}___"
    
    t = re.sub(r"\{TAG:[^}]+\}", save_tag, text)
    t = re.sub(r"\{TAG_RESET\}", save_tag, t)
    return t, tags

def restore_tags(text, tags):
    for i, tag in enumerate(tags):
        text = text.replace(f"___TAG_{i}___", tag)
    return text

def clean_spacing(text):
    # Fix double spaces outside tags
    text = re.sub(r"[ ]{2,}", " ", text)
    # Fix space before punctuation
    text = re.sub(r"\s+([.,!?:;])", r"\1", text)
    return text

def is_player_choice(lbl):
    return any(lbl.endswith(s) for s in ["_a", "_b", "_c", "_d", "_e", "_sel", "_ans", "_choice"])

def polish_player_choice(text):
    t, tags = protect_tags(text)
    
    # Natural player responses
    replacements = [
        (r"\bTôi đang chuyển nhà\b", "Mình đang chuyển nhà"),
        (r"\bTôi đã làm rồi\b", "Mình đã làm rồi"),
        (r"\bTôi có thể nghe lại\b", "Cho mình nghe lại"),
        (r"\bLàm sao để làm điều đó\b", "Làm thế nào vậy"),
        (r"\bThật ra, thôi đi\b", "Thôi, để lúc khác"),
        (r"\bVâng, làm ơn\b", "Vâng, nhờ tụi em"),
        (r"\bHủy bỏ nó\b", "Hủy thao tác"),
        (r"\bHãy tiếp tục\b", "Tiếp tục thôi"),
        (r"\bLàm ơn tìm kiếm lại\b", "Tìm kiếm lại giúp mình"),
        (r"\bKhông, cảm ơn\b", "Không cần đâu, cảm ơn"),
        (r"\bKhông, không phải bây giờ\b", "Không, lúc khác nhé"),
        (r"\bĐúng vậy, đó là chính xác\b", "Đúng rồi, chính xác ạ"),
    ]
    for p, r in replacements:
        t = re.sub(p, r, t, flags=re.IGNORECASE)
    
    t = clean_spacing(t)
    return restore_tags(t, tags)

def polish_timmy_tommy(text, is_tommy_echo=False):
    t, tags = protect_tags(text)
    
    # Contextual phrase replacements first
    phrases = [
        (r"\bông chủ của chúng tôi\b", "bác Tom Nook"),
        (r"\bông chủ của tụi em\b", "bác Tom Nook"),
        (r"\bhãy để chúng ta giới thiệu bản thân\b", "cho tụi em xin tự giới thiệu một chút đã"),
        (r"\bgiới thiệu bản thân đã\b", "cho tụi em xin tự giới thiệu một chút đã"),
        (r"\bchúng ta đã chờ bạn\b", "tụi em đã chờ bạn"),
        (r"\bchúng ta đã hoàn thành\b", "tụi em đã hoàn thành"),
        (r"\bTôi hãy tiếp tục quá trình bây giờ\b", "Giờ tụi em xin phép tiếp tục tiến trình nha"),
        (r"\bchúng ta sẽ hủy bỏ\b", "tụi em sẽ hủy"),
        (r"\bchúng ta cần phải tra cứu\b", "tụi em cần tra cứu"),
        (r"\bhãy nói cho tôi biết\b", "bạn cho em biết nhé"),
        (r"\bnói cho tôi biết\b", "cho em biết nhé"),
        (r"\bnói cho tôi\b", "cho em biết"),
        (r"\bTôi tin rằng\b", "Em tin rằng"),
        (r"\btôi tin rằng\b", "em tin rằng"),
        (r"\bTôi không thể\b", "Em không thể"),
        (r"\btôi không thể\b", "em không thể"),
        (r"\bTôi có nên\b", "Em có nên"),
        (r"\btôi có nên\b", "em có nên"),
        (r"\bTôi đã tìm thấy\b", "Em đã tìm thấy"),
        (r"\btôi đã tìm thấy\b", "em đã tìm thấy"),
        (r"\bTôi còn một\b", "Em còn một"),
        (r"\btôi còn một\b", "em còn một"),
        (r"\bTôi sẽ\b", "Em sẽ"),
        (r"\btôi sẽ\b", "em sẽ"),
        (r"\bÝ tôi là\b", "Ý em là"),
        (r"\bý tôi là\b", "ý em là"),
        (r"\bcâu hỏi giả định\b", "câu hỏi vui"),
        (r"\bquá trình di chuyển\b", "thủ tục chuyển nhà"),
        (r"\bchuyến bay thuê bao\b", "chuyến bay riêng"),
        (r"\bchúng tôi sẽ bay\b", "tụi em sẽ bay"),
        (r"\bchúng tôi ở đó\b", "tụi em ở đó"),
        (r"\bchúng tôi sẽ\b", "tụi em sẽ"),
        (r"\bchúng tôi có thể\b", "tụi em có thể"),
        (r"\bchúng tôi cần\b", "tụi em cần"),
        (r"\bchúng tôi rất tự hào\b", "tụi em rất tự hào"),
        (r"\bchúng tôi rất vui\b", "tụi em rất vui"),
        (r"\bchúng tôi khuyến nghị\b", "tụi em khuyến nghị"),
        (r"\bcủa chúng tôi\b", "của tụi em"),
        (r"\bvới chúng tôi\b", "với tụi em"),
        (r"\bcho chúng tôi\b", "cho tụi em"),
        (r"\bHãy để chúng tôi\b", "Để tụi em"),
        (r"\bhãy để chúng tôi\b", "để tụi em"),
    ]
    for p, r in phrases:
        t = re.sub(p, r, t, flags=re.IGNORECASE)

    # Systematic 1st person plural: Chúng tôi / chúng tôi -> Tụi em / tụi em
    t = re.sub(r"\bChúng tôi\b", "Tụi em", t)
    t = re.sub(r"\bchúng tôi\b", "tụi em", t)

    # Systematic 1st person singular: Tôi / tôi -> Em / em
    # Note: don't match if part of "tối" (evening)
    t = re.sub(r"\bTôi\b", "Em", t)
    t = re.sub(r"\btôi\b", "em", t)

    # Systematic 2nd person: cậu / Cậu -> bạn / Bạn
    t = re.sub(r"\bCậu\b", "Bạn", t)
    t = re.sub(r"\bcậu\b", "bạn", t)

    # Eliminate any lingering archaic feudal pronouns
    t = re.sub(r"\bta\b", "mình", t)
    t = re.sub(r"\bTa\b", "Mình", t)
    t = re.sub(r"\bngươi\b", "bạn", t)
    t = re.sub(r"\bNgươi\b", "Bạn", t)

    # Fix spacing and tag boundaries
    t = clean_spacing(t)
    return restore_tags(t, tags)

def polish_tom_nook(text):
    t, tags = protect_tags(text)

    # Tom Nook:
    # 1st person: tôi / chúng tôi (company)
    # 2nd person: cậu
    # Catchphrase: "Vâng, vâng!" (Yes, yes!)
    t = re.sub(r"\bĐúng vậy, đúng vậy!\b", "Vâng, vâng!", t)
    t = re.sub(r"\bPhải rồi, phải rồi!\b", "Vâng, vâng!", t)
    t = re.sub(r"\bỒ vâng, vâng!\b", "Vâng, vâng!", t)
    
    # Address player as "cậu"
    t = re.sub(r"\bngươi\b", "cậu", t)
    t = re.sub(r"\bNgươi\b", "Cậu", t)
    t = re.sub(r"\bta\b", "tôi", t)
    t = re.sub(r"\bTa\b", "Tôi", t)
    
    t = clean_spacing(t)
    return restore_tags(t, tags)

def polish_villager(text, archetype):
    t, tags = protect_tags(text)
    
    # Common cleanup: eliminate ta/ngươi
    if archetype in ["B1_Bo", "B2_Ha", "G2_Ge"]:
        # Lazy, Jock, Peppy: tớ - cậu
        t = re.sub(r"\bchúng tôi\b", "bọn tớ", t)
        t = re.sub(r"\bChúng tôi\b", "Bọn tớ", t)
        t = re.sub(r"\btôi\b", "tớ", t)
        t = re.sub(r"\bTôi\b", "Tớ", t)
        t = re.sub(r"\bngươi\b", "cậu", t)
        t = re.sub(r"\bNgươi\b", "Cậu", t)
        t = re.sub(r"\bta\b", "tớ", t)
        t = re.sub(r"\bTa\b", "Tớ", t)
    elif archetype in ["G1_Fu"]:
        # Normal (sweet, bookish): mình - bạn
        t = re.sub(r"\bchúng tôi\b", "tụi mình", t)
        t = re.sub(r"\bChúng tôi\b", "Tụi mình", t)
        t = re.sub(r"\btôi\b", "mình", t)
        t = re.sub(r"\bTôi\b", "Mình", t)
        t = re.sub(r"\bcậu\b", "bạn", t)
        t = re.sub(r"\bCậu\b", "Bạn", t)
        t = re.sub(r"\bngươi\b", "bạn", t)
        t = re.sub(r"\bNgươi\b", "Bạn", t)
        t = re.sub(r"\bta\b", "mình", t)
        t = re.sub(r"\bTa\b", "Mình", t)
    elif archetype in ["B3_Ko"]:
        # Cranky (old man): bác / chú - cháu / nhóc
        t = re.sub(r"\bchúng tôi\b", "bọn ta", t)
        t = re.sub(r"\bngươi\b", "nhóc", t)
        t = re.sub(r"\bNgươi\b", "Nhóc", t)
    elif archetype in ["B4_Zk", "G3_Ot"]:
        # Smug, Snooty: tôi - cậu / bạn
        t = re.sub(r"\bngươi\b", "cậu", t)
        t = re.sub(r"\bNgươi\b", "Cậu", t)
        t = re.sub(r"\bta\b", "tôi", t)
        t = re.sub(r"\bTa\b", "Tôi", t)
    elif archetype in ["G4_An"]:
        # Sisterly (big sister): chị/tớ - em/cậu
        t = re.sub(r"\bngươi\b", "cậu", t)
        t = re.sub(r"\bNgươi\b", "Cậu", t)
        t = re.sub(r"\bta\b", "tôi", t)
        t = re.sub(r"\bTa\b", "Tôi", t)

    t = clean_spacing(t)
    return restore_tags(t, tags)

def process_file(filepath):
    rel = os.path.relpath(filepath, TRANSLATED_DIR)
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    changed = 0
    entries = data.get("entries", [])
    
    # Determine speaker rules for this file
    is_airport = "Tutorials_Prologue1_Airport" in rel
    is_area_select = "Tutorials_Prologue1_AreaSelect" in rel
    is_arrival = "Tutorials_Prologue2_Arrival" in rel
    is_orientation1 = "Tutorials_Prologue3_Orientation1" in rel
    is_orientation2_rcm = "Tutorials_Prologue3_Orientation2_Rcm" in rel
    is_orientation2_rco = "Tutorials_Prologue4_Orientation2_Rco" in rel
    is_orientation2_an = "Orientation2_AN" in rel or "FreeTalk_AN" in rel
    is_orientation2_ha = "Orientation2_HA" in rel or "FreeTalk_HA" in rel
    is_orientation3 = "Tutorials_Prologue4_Orientation3" in rel
    
    is_rcm = "/rcm/" in rel or is_airport or is_area_select or is_arrival or is_orientation2_rcm
    is_rct = "/rct/" in rel
    is_rco = "/rco/" in rel or is_orientation2_rco or is_orientation3
    
    is_lazy = "/B1_Bo/" in rel
    is_jock = "/B2_Ha/" in rel or is_orientation2_ha
    is_cranky = "/B3_Ko/" in rel
    is_smug = "/B4_Zk/" in rel
    is_normal = "/G1_Fu/" in rel
    is_peppy = "/G2_Ge/" in rel
    is_snooty = "/G3_Ot/" in rel
    is_sisterly = "/G4_An/" in rel or is_orientation2_an

    for e in entries:
        lbl = e.get("label", "")
        dst = e.get("dst", "")
        if not dst:
            continue
            
        old_dst = dst
        
        # Check if player choice
        if is_player_choice(lbl):
            dst = polish_player_choice(dst)
        elif is_orientation1:
            # Orientation 1: 001-006 is Timmy/Tommy, 007-011 is Tom Nook
            if lbl in ["001", "002", "003", "004", "005", "006", "101"]:
                dst = polish_timmy_tommy(dst)
            else:
                dst = polish_tom_nook(dst)
        elif is_rcm or is_rct:
            dst = polish_timmy_tommy(dst)
        elif is_rco:
            dst = polish_tom_nook(dst)
        elif is_lazy:
            dst = polish_villager(dst, "B1_Bo")
        elif is_jock:
            dst = polish_villager(dst, "B2_Ha")
        elif is_cranky:
            dst = polish_villager(dst, "B3_Ko")
        elif is_smug:
            dst = polish_villager(dst, "B4_Zk")
        elif is_normal:
            dst = polish_villager(dst, "G1_Fu")
        elif is_peppy:
            dst = polish_villager(dst, "G2_Ge")
        elif is_snooty:
            dst = polish_villager(dst, "G3_Ot")
        elif is_sisterly:
            dst = polish_villager(dst, "G4_An")
        else:
            # General polish: eliminate ta/ngươi
            t, tags = protect_tags(dst)
            t = re.sub(r"\bta\b", "tôi", t)
            t = re.sub(r"\bTa\b", "Tôi", t)
            t = re.sub(r"\bngươi\b", "bạn", t)
            t = re.sub(r"\bNgươi\b", "Bạn", t)
            dst = restore_tags(clean_spacing(t), tags)

        if dst != old_dst:
            e["dst"] = dst
            changed += 1

    if changed > 0:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
    return changed

def main():
    total_files = 0
    total_changed_files = 0
    total_strings_changed = 0

    all_jsons = glob.glob(os.path.join(TRANSLATED_DIR, "**/*.json"), recursive=True)
    print(f"Starting persona harmonization across {len(all_jsons)} files...")

    for fpath in sorted(all_jsons):
        total_files += 1
        changed = process_file(fpath)
        if changed > 0:
            total_changed_files += 1
            total_strings_changed += changed
            if total_changed_files <= 25 or "Tutorials" in fpath or "/rcm/" in fpath:
                rel = os.path.relpath(fpath, TRANSLATED_DIR)
                print(f"  [MODIFIED] {rel}: {changed} strings updated")

    print(f"\nHarmonization complete!")
    print(f"Total files processed: {total_files}")
    print(f"Files modified: {total_changed_files}")
    print(f"Total strings standardized: {total_strings_changed}")

if __name__ == "__main__":
    main()
