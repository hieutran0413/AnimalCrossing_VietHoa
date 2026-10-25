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
        # Use private use Unicode characters as delimiters so \b word boundaries work!
        return f"\uFFF0TAG_{len(tags)-1}\uFFF1"
    
    t = re.sub(r"\{TAG:[^}]+\}", save_tag, text)
    t = re.sub(r"\{TAG_RESET\}", save_tag, t)
    return t, tags

def restore_tags(text, tags):
    # Spacing Engine 2.0:
    # 1. Punctuation clinging flush against tag
    text = re.sub(r"\s+([.,!?:;])", r"\1", text)
    # 2. Double spaces outside tags
    text = re.sub(r"[ ]{2,}", " ", text)
    
    # Restore tags
    for i, tag in enumerate(tags):
        text = text.replace(f"\uFFF0TAG_{i}\uFFF1", tag)
        
    # Ensure word boundary after reset tag if followed by a word character
    text = re.sub(r"(\{TAG:0e00000003000200ffff\}|\{TAG:0e000000020002006400\}|\{TAG:0e00000002000200ffff\})([a-zA-ZÀ-ỹ0-9])", r"\1 \2", text)
    # Ensure word boundary after variable/name tags if followed by a word character
    text = re.sub(r"(\{TAG:0e0073[^}]+\}|\{TAG:0e006e[^}]+\})([a-zA-ZÀ-ỹ0-9])", r"\1 \2", text)
    # Ensure punctuation flush against tags
    text = re.sub(r"\s+([.,!?:;])", r"\1", text)
    return text

def is_player_choice(lbl):
    return any(lbl.endswith(s) for s in ["_a", "_b", "_c", "_d", "_e", "_f", "_sel", "_ans", "_choice"])

def polish_player_choice(text):
    t, tags = protect_tags(text)
    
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
        (r"\bTôi có thể vui lòng không gặp bạn\b", "Mình không muốn gặp nữa"),
        (r"\bTôi có thể giúp bạn không\b", "Để mình giúp nhé"),
    ]
    for p, r in replacements:
        t = re.sub(p, r, t, flags=re.IGNORECASE)
    
    return restore_tags(t, tags)

def polish_timmy_tommy(text):
    t, tags = protect_tags(text)
    
    # Contextual phrase replacements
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
        (r"\bgói Du lịch Đảo Hoang vắng\b", "Gói Nghỉ Dưỡng Đảo Hoang"),
        (r"\bGói Du lịch Đảo Hoang vắng\b", "Gói Nghỉ Dưỡng Đảo Hoang"),
        (r"\bcông ty Nook Inc\.\b", "Nook Inc."),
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

    # 1st person plural: Chúng tôi / chúng tôi -> Tụi em / tụi em
    t = re.sub(r"\bChúng tôi\b", "Tụi em", t)
    t = re.sub(r"\bchúng tôi\b", "tụi em", t)

    # 1st person singular: Tôi / tôi -> Em / em
    t = re.sub(r"\bTôi\b", "Em", t)
    t = re.sub(r"\btôi\b", "em", t)

    # 2nd person (player): cậu / Cậu -> bạn / Bạn
    t = re.sub(r"\bCậu\b", "Bạn", t)
    t = re.sub(r"\bcậu\b", "bạn", t)

    # Archaic pronouns
    t = re.sub(r"\bta\b", "mình", t)
    t = re.sub(r"\bTa\b", "Mình", t)
    t = re.sub(r"\bngươi\b", "bạn", t)
    t = re.sub(r"\bNgươi\b", "Bạn", t)

    # Suffix for echoes: "...<word>!" -> "...<word> ạ!"
    # Only if it's an echo line (starting with ...)
    t = re.sub(r"(\.{3}[^.!?\n]+)\!(?!\s*ạ)", r"\1 ạ!", t)

    return restore_tags(t, tags)

def polish_tom_nook(text):
    t, tags = protect_tags(text)

    # Tom Nook catchphrase: "Yes, yes!" -> "Vâng, vâng!"
    t = re.sub(r"\bĐúng vậy, đúng vậy!\b", "Vâng, vâng!", t)
    t = re.sub(r"\bPhải rồi, phải rồi!\b", "Vâng, vâng!", t)
    t = re.sub(r"\bỒ vâng, vâng!\b", "Vâng, vâng!", t)
    t = re.sub(r"\bĐúng rồi, đúng rồi!\b", "Vâng, vâng!", t)

    # 2nd person: cậu
    t = re.sub(r"\bngươi\b", "cậu", t)
    t = re.sub(r"\bNgươi\b", "Cậu", t)
    t = re.sub(r"\bta\b", "tôi", t)
    t = re.sub(r"\bTa\b", "Tôi", t)
    
    return restore_tags(t, tags)

def polish_isabelle(text):
    t, tags = protect_tags(text)
    
    # Isabelle: cheerful, sweet, polite
    t = re.sub(r"\bngươi\b", "bạn", t)
    t = re.sub(r"\bNgươi\b", "Bạn", t)
    t = re.sub(r"\bta\b", "mình", t)
    t = re.sub(r"\bTa\b", "Mình", t)
    t = re.sub(r"\bchúng tôi\b", "tụi mình", t)
    t = re.sub(r"\bChúng tôi\b", "Tụi mình", t)
    
    return restore_tags(t, tags)

def polish_blathers(text):
    t, tags = protect_tags(text)
    
    # Blathers: formal, academic, polite
    t = re.sub(r"\bngươi\b", "bạn", t)
    t = re.sub(r"\bNgươi\b", "Bạn", t)
    t = re.sub(r"\bta\b", "tôi", t)
    t = re.sub(r"\bTa\b", "Tôi", t)
    t = re.sub(r"\bcậu\b", "bạn", t)
    t = re.sub(r"\bCậu\b", "Bạn", t)
    
    return restore_tags(t, tags)

def polish_villager(text, archetype):
    t, tags = protect_tags(text)
    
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
        # Cranky (grumpy old man): bác / chú - cháu / nhóc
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

    return restore_tags(t, tags)

def polish_general(text):
    t, tags = protect_tags(text)
    
    # Universal cleanup: eliminate archaic ta/ngươi
    t = re.sub(r"\bta\b", "tôi", t)
    t = re.sub(r"\bTa\b", "Tôi", t)
    t = re.sub(r"\bngươi\b", "bạn", t)
    t = re.sub(r"\bNgươi\b", "Bạn", t)
    t = re.sub(r"\bcác hạ\b", "bạn", t)
    t = re.sub(r"\bCác hạ\b", "Bạn", t)
    
    # Universal DIY terminology
    t = re.sub(r"\bbí quyết tự làm\b", "công thức DIY", t, flags=re.IGNORECASE)
    t = re.sub(r"\bbàn làm việc tự làm\b", "bàn chế tạo DIY", t, flags=re.IGNORECASE)
    t = re.sub(r"\bbàn làm việc chế tạo\b", "bàn chế tạo DIY", t, flags=re.IGNORECASE)

    # Awkward translations
    t = re.sub(r"\bKhông có áp lực\b", "Đừng lo nhé", t)
    t = re.sub(r"\bkhông có áp lực\b", "đừng lo nhé", t)
    t = re.sub(r"\bChúng ta quay lại thôi nào\b", "Quay lại thôi nào", t)
    t = re.sub(r"\bHọ trông RẤT TRƯỚC\b", "Họ mong chờ LẮM ĐẤY", t)
    t = re.sub(r"\bgói Du lịch Đảo Hoang vắng\b", "Gói Nghỉ Dưỡng Đảo Hoang", t, flags=re.IGNORECASE)
    t = re.sub(r"\bchuyến bay thuê bao\b", "chuyến bay riêng", t, flags=re.IGNORECASE)

    return restore_tags(t, tags)

def process_file(filepath):
    rel = os.path.relpath(filepath, TRANSLATED_DIR)
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    changed = 0
    entries = data.get("entries", [])
    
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
    is_sza = "/sza/" in rel
    is_bpt = "/bpt/" in rel
    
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
        
        # Check player choices first
        if is_player_choice(lbl):
            dst = polish_player_choice(dst)
        elif is_orientation1:
            if lbl in ["001", "002", "003", "004", "005", "006", "101"]:
                dst = polish_timmy_tommy(dst)
            else:
                dst = polish_tom_nook(dst)
        elif is_rcm or is_rct:
            dst = polish_timmy_tommy(dst)
        elif is_rco:
            dst = polish_tom_nook(dst)
        elif is_sza:
            dst = polish_isabelle(dst)
        elif is_bpt:
            dst = polish_blathers(dst)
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
            dst = polish_general(dst)

        if dst != old_dst:
            e["dst"] = dst
            changed += 1

    if changed > 0:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            
    return changed

def main():
    all_jsons = glob.glob(os.path.join(TRANSLATED_DIR, "**/*.json"), recursive=True)
    print(f"Deep harmonizing 100% of strings across {len(all_jsons)} files in the entire game...")
    
    total_files = len(all_jsons)
    modified_files = 0
    total_strings = 0
    
    for fpath in sorted(all_jsons):
        changed = process_file(fpath)
        if changed > 0:
            modified_files += 1
            total_strings += changed
            if "Tutorials" in fpath or "/rcm/" in fpath:
                rel = os.path.relpath(fpath, TRANSLATED_DIR)
                print(f"  [MODIFIED] {rel}: {changed} strings")
                
    print(f"\nSUCCESS! 100% Game Strings Harmonization Complete:")
    print(f"  Total files scanned: {total_files}")
    print(f"  Files modified: {modified_files}")
    print(f"  Total strings updated: {total_strings}")

if __name__ == "__main__":
    main()
