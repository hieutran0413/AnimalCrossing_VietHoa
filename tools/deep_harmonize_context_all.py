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
        return f"\uFFF0TAG_{len(tags)-1}\uFFF1"
    
    t = re.sub(r"\{TAG:[^}]+\}", save_tag, text)
    t = re.sub(r"\{TAG_RESET\}", save_tag, t)
    return t, tags

def restore_tags(text, tags):
    # Punctuation flush against tag
    text = re.sub(r"\s+([.,!?:;])", r"\1", text)
    # Double spaces
    text = re.sub(r"[ ]{2,}", " ", text)
    
    # Restore tags
    for i, tag in enumerate(tags):
        text = text.replace(f"\uFFF0TAG_{i}\uFFF1", tag)
        
    # Word boundary after reset tags
    text = re.sub(r"(\{TAG:0e00000003000200ffff\}|\{TAG:0e000000020002006400\}|\{TAG:0e00000002000200ffff\})([a-zA-ZÀ-ỹ0-9])", r"\1 \2", text)
    # Word boundary after variable/name tags
    text = re.sub(r"(\{TAG:0e0073[^}]+\}|\{TAG:0e006e[^}]+\})([a-zA-ZÀ-ỹ0-9])", r"\1 \2", text)
    # Fix punctuation flush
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
        (r"\bTôi có thể giúp bạn không\b", "Để mình giúp nhé"),
        (r"\bTôi muốn bay\b", "Mình muốn bay!"),
        (r"\bTôi muốn đi\b", "Mình muốn đi!"),
        (r"\bTôi muốn bán\b", "Mình muốn bán đồ"),
        (r"\bTôi muốn mua\b", "Mình muốn mua đồ"),
        (r"\bTôi xong rồi\b", "Mình xong rồi!"),
        (r"\bTôi đồng ý\b", "Mình đồng ý!"),
        (r"\bTôi hiểu rồi\b", "Mình hiểu rồi!"),
        (r"\bMón này tặng bạn đấy\b", "Món này gửi tặng nhé!"),
        (r"\bBạn cần gì\?", "Có chuyện gì thế à?"),
        (r"\bBạn có thể lặp lại điều đó không\?", "Nhắc lại giúp mình được không?"),
        (r"\bNgôi nhà của bạn thế nào rồi\?", "Nhà cửa thế nào rồi?"),
        (r"\bBạn biết đấy!\b", "Chuẩn luôn đấy!"),
        (r"\bBạn biết điều đó\b", "Chuẩn luôn rồi"),
        (r"\bBạn có thể nói như vậy\b", "Cũng có thể nói như vậy"),
        (r"\bMình sẽ bán nó cho bạn\b", "Mình để lại món này nhé"),
        (r"\bTôi có thể nói gì với bạn\b", "Mình biết nói gì bây giờ"),
    ]
    for p, r in replacements:
        t = re.sub(p, r, t, flags=re.IGNORECASE)
    
    # Player self-referential 'Tôi' -> 'Mình'
    t = re.sub(r"\bTôi\b", "Mình", t)
    t = re.sub(r"\btôi\b", "mình", t)
    return restore_tags(t, tags)

def classify_file(rel_path):
    p = rel_path.replace("\\", "/")
    
    if "TalkNNpc_USen" in p:
        if "B1_Bo" in p: return "villager_lazy"
        if "B2_Ha" in p: return "villager_jock"
        if "B3_Ko" in p: return "villager_cranky"
        if "B4_Zk" in p: return "villager_smug"
        if "G1_Fu" in p: return "villager_normal"
        if "G2_Ge" in p: return "villager_peppy"
        if "G3_Ot" in p: return "villager_snooty"
        if "G4_An" in p: return "villager_sisterly"
        return "villager_general"
        
    if "TalkSNpc_USen" in p:
        if "/rcm/" in p or p.endswith("SP_rcm.msbt.json"): return "service_junior"
        if "/rct/" in p or p.endswith("SP_rct.msbt.json"): return "service_junior_echo"
        if "/rco/" in p or p.endswith("SP_rco.msbt.json"): return "tom_nook"
        if "/dod/" in p: return "service_orville"
        if "/hgs/" in p: return "mabel"
        if "/hgh/" in p: return "sable"
        if "/hgc/" in p: return "label"
        if "/owl/" in p: return "blathers"
        if "/ows/" in p: return "celeste"
        if "/pge/" in p: return "brewster"
        if "/tkk/" in p or "/tkkB/" in p: return "kk_slider"
        if "/bev/" in p: return "cj_streamer"
        if "/chm/" in p: return "flick_artist"
        if "/fox/" in p: return "redd_dealer"
        if "/slo/" in p: return "leif"
        if "/skk/" in p: return "kicks"
        if "/gul/" in p: return "gulliver"
        if "/ttl/" in p: return "tortimer"
        if "/kpp/" in p: return "kappn"
        if "/kpg/" in p or "/kpm/" in p or "/kps/" in p: return "kappn_family"
        if "/wrl/" in p: return "wardell"
        if "/man/" in p or "/lom/" in p: return "lottie"
        if "/mnc/" in p: return "niko"
        if "/sza/" in p: return "isabelle"
        if "/szo/" in p: return "digby"
        if "/pyn/" in p: return "katrina"
        if "/bey/" in p: return "daisy_mae"
        if "/boc/" in p: return "rover"
        if "/mol/" in p: return "resetti"
        if "/poo/" in p: return "harriet"
        if "/rei/" in p: return "luna"
        if "/alp/" in p or "/alw/" in p or "/spn/" in p: return "reese_cyrus"
        if "/cml/" in p: return "saharah"
        if "/gst/" in p: return "wisp"
        return "special_npc_general"
        
    if "Tutorials_USen" in p:
        if "Prologue4_Orientation2_Rco" in p: return "tom_nook"
        return "service_junior"
        
    if "Mail_USen" in p:
        return "mail"
        
    return "system_ui"

def clean_echo_and_glitches(text):
    # Eliminate duplicate 'ạ ạ!' or 'ạ ạ'
    text = re.sub(r"ạ\s+ạ([!?.])?", r"ạ\1", text)
    # Double spaces
    text = re.sub(r"[ ]{2,}", " ", text)
    return text

def polish_entry(text, cat, prev_text="", next_text=""):
    t, tags = protect_tags(text)
    
    # 0. Global glitch cleanup
    t = clean_echo_and_glitches(t)
    
    # Conversational filler
    t = re.sub(r"\bBạn biết đấy,\s*", "Mà này, ", t)
    t = re.sub(r"\bbạn biết đấy,\s*", "mà này, ", t)
    
    # Common regex patterns preserving friend words
    pat_ban = r"(?<!người\s)(?<!kết\s)(?<!những\s)(?<!làm\s)\b([bB])ạn\b(?!\s+bè)(?!\s+thân)(?!\s+đồng hành)"
    def repl_minh(m): return "Mình" if m.group(1).isupper() else "mình"
    def repl_cau(m): return "Cậu" if m.group(1).isupper() else "cậu"
    def repl_chau(m): return "Cháu" if m.group(1).isupper() else "cháu"
    def repl_ban(m): return "Bạn" if m.group(1).isupper() else "bạn"

    # --- CATEGORY: SERVICE & JUNIOR APPRENTICE ---
    # Timmy, Tommy, Orville, Mabel, Niko, Prologue
    if cat in ["service_junior", "service_junior_echo", "service_orville", "mabel", "niko", "lottie"]:
        # 1st person: Chúng tôi -> Tụi em, Tôi -> Em
        t = re.sub(r"\bChúng tôi\b", "Tụi em", t)
        t = re.sub(r"\bchúng tôi\b", "tụi em", t)
        t = re.sub(r"\bTôi\b", "Em", t)
        t = re.sub(r"\btôi\b", "em", t)
        
        # 2nd person: bạn / cậu -> mình
        t = re.sub(r"\b([cC])ậu\b", repl_minh, t)
        t = re.sub(pat_ban, repl_minh, t)
        
        # Smooth repetitive phrases
        phrases = [
            (r"\bông chủ của chúng tôi\b", "bác Tom Nook"),
            (r"\bông chủ của tụi em\b", "bác Tom Nook"),
            (r"\bhãy để chúng ta giới thiệu bản thân\b", "cho tụi em xin tự giới thiệu một chút đã"),
            (r"\bchúng ta đã chờ mình\b", "tụi em đã chờ mình"),
            (r"\bchúng ta đã hoàn thành\b", "tụi em đã hoàn thành"),
            (r"\bchúng ta cần phải tra cứu\b", "tụi em cần tra cứu"),
            (r"\bquá trình di chuyển\b", "thủ tục chuyển nhà"),
            (r"\bchuyến bay thuê bao\b", "chuyến bay riêng"),
            (r"\bgói Du lịch Đảo Hoang vắng\b", "Gói Nghỉ Dưỡng Đảo Hoang"),
            (r"\bGói Du lịch Đảo Hoang vắng\b", "Gói Nghỉ Dưỡng Đảo Hoang"),
            (r"\bcông ty Nook Inc\.\b", "Nook Inc."),
            (r"\bcủa bạn\b", "của mình"),
            (r"\bcho bạn\b", "cho mình"),
            (r"\bvới bạn\b", "với mình"),
            (r"\bgiúp bạn\b", "giúp mình"),
            (r"\bđón tiếp bạn\b", "đón tiếp mình"),
            (r"\bchúc mừng bạn\b", "chúc mừng mình"),
            (r"\bhồ sơ của bạn\b", "hồ sơ của mình"),
            (r"\blều của bạn\b", "lều của mình"),
            (r"\bhòn đảo của bạn\b", "hòn đảo của mình"),
            (r"\bngôi nhà của bạn\b", "ngôi nhà của mình"),
            (r"\bảnh của bạn\b", "ảnh của mình"),
            (r"\bảnh chân dung của bạn\b", "ảnh chân dung cho mình"),
            (r"\bBạn cho em xin\b", "Cho em xin"),
            (r"\bbạn cho em xin\b", "cho em xin"),
            (r"\bMình cho em xin\b", "Cho em xin"),
            (r"\bmình cho em xin\b", "cho em xin"),
            (r"\bBạn có nghĩ rằng bạn đã sẵn sàng\b", "Mình đã sẵn sàng"),
            (r"\bMình có nghĩ rằng mình đã sẵn sàng\b", "Mình đã sẵn sàng"),
            (r"\bÔi bạn đừng lo nha\b", "Cứ yên tâm nha"),
            (r"\bÔi mình đừng lo nha\b", "Cứ yên tâm nha"),
            (r"\bBạn là\s+(\uFFF0TAG_\d+\uFFF1)\s+phải không\b", r"mình là \1 phải không ạ"),
            (r"\bbạn là\s+(\uFFF0TAG_\d+\uFFF1)\s+phải không\b", r"mình là \1 phải không ạ"),
        ]
        for p, r in phrases:
            t = re.sub(p, r, t, flags=re.IGNORECASE)
            
        # Tommy echo cleanup
        if cat == "service_junior_echo":
            t = re.sub(r"ạ\s+ạ!", "ạ!", t)
            
    # --- CATEGORY: TOM NOOK ---
    elif cat == "tom_nook":
        # Tom Nook: Tôi / chúng tôi (công ty) - cậu
        t = re.sub(r"\bchúng em\b", "chúng tôi", t)
        t = re.sub(r"\btụi em\b", "chúng tôi", t)
        t = re.sub(r"\bem\b", "tôi", t)
        t = re.sub(pat_ban, repl_cau, t)
        t = re.sub(r"\bcủa bạn\b", "của cậu", t)
        t = re.sub(r"\bcho bạn\b", "cho cậu", t)
        t = re.sub(r"\bgiúp bạn\b", "giúp cậu", t)
        # Catchphrase
        t = re.sub(r"\bVâng, vâng!\b", "Vâng, vâng!", t)
        t = re.sub(r"\bĐúng vậy, đúng vậy!\b", "Vâng, vâng!", t)

    # --- CATEGORY: CRANKY & SENIORS ---
    # B3_Ko, Tortimer, Kapp'n, Wardell
    elif cat in ["villager_cranky", "tortimer", "kappn", "wardell", "kappn_family"]:
        # 1st person
        if cat in ["tortimer"]:
            t = re.sub(r"\bTôi\b", "Ông", t)
            t = re.sub(r"\btôi\b", "ông", t)
        elif cat in ["kappn"]:
            t = re.sub(r"\bTôi\b", "Chú", t)
            t = re.sub(r"\btôi\b", "chú", t)
        else: # B3_Ko, Wardell
            t = re.sub(r"\bTôi\b", "Bác", t)
            t = re.sub(r"\btôi\b", "bác", t)
        
        # 2nd person -> cháu / nhóc
        t = re.sub(pat_ban, repl_chau, t)
        t = re.sub(r"\b([cC])ậu\b", repl_chau, t)
        t = re.sub(r"\bcủa bạn\b", "của cháu", t)
        t = re.sub(r"\bcủa cậu\b", "của cháu", t)
        t = re.sub(r"\bcho bạn\b", "cho cháu", t)
        t = re.sub(r"\bcho cậu\b", "cho cháu", t)

    # --- CATEGORY: FRIENDS & YOUNG VILLAGERS ---
    # Lazy, Jock, Peppy, Flick, CJ, Celeste, Leif, Kicks, Gulliver, Wisp, Rover
    elif cat in ["villager_lazy", "villager_jock", "villager_peppy", "flick_artist", "cj_streamer", 
                 "celeste", "leif", "kicks", "gulliver", "wisp", "rover"]:
        # 1st person: tớ
        t = re.sub(r"\bTôi\b", "Tớ", t)
        t = re.sub(r"\btôi\b", "tớ", t)
        t = re.sub(r"\bChúng tôi\b", "Bọn tớ", t)
        t = re.sub(r"\bchúng tôi\b", "bọn tớ", t)
        
        # 2nd person: cậu
        t = re.sub(pat_ban, repl_cau, t)
        t = re.sub(r"\bcủa bạn\b", "của cậu", t)
        t = re.sub(r"\bcho bạn\b", "cho cậu", t)
        t = re.sub(r"\bvới bạn\b", "với cậu", t)
        t = re.sub(r"\bgiúp bạn\b", "giúp cậu", t)

    # --- CATEGORY: SMUG ---
    # B4_Zk
    elif cat == "villager_smug":
        t = re.sub(r"\bTớ\b", "Tôi", t)
        t = re.sub(r"\btớ\b", "tôi", t)
        t = re.sub(pat_ban, repl_cau, t)
        t = re.sub(r"\bcủa bạn\b", "của cậu", t)
        t = re.sub(r"\bcho bạn\b", "cho cậu", t)

    # --- CATEGORY: SNOOTY ---
    # G3_Ot
    elif cat == "villager_snooty":
        t = re.sub(r"\bTớ\b", "Tôi", t)
        t = re.sub(r"\btớ\b", "tôi", t)
        t = re.sub(r"\b([cC])ậu\b", repl_ban, t)

    # --- CATEGORY: SISTERLY (UCHI) ---
    # G4_An, Harriet
    elif cat in ["villager_sisterly", "harriet"]:
        # Chị / tớ - em / cậu
        t = re.sub(r"\bTôi\b", "Chị", t)
        t = re.sub(r"\btôi\b", "chị", t)
        t = re.sub(pat_ban, repl_cau, t)

    # --- CATEGORY: NORMAL ---
    # G1_Fu
    elif cat == "villager_normal":
        # Mình - bạn
        t = re.sub(r"\bTôi\b", "Mình", t)
        t = re.sub(r"\btôi\b", "mình", t)
        t = re.sub(r"\b([cC])ậu\b", repl_ban, t)

    # --- CATEGORY: SCHOLARS & ARTISTS ---
    # Blathers, Brewster, KK, Redd, Label, Sable, Katrina, Luna, Saharah
    elif cat in ["blathers", "brewster", "kk_slider", "redd_dealer", "label", "sable", "katrina", "luna", "saharah", "isabelle", "digby"]:
        if cat == "kk_slider":
            t = re.sub(pat_ban, repl_cau, t)
            t = re.sub(r"\bcủa bạn\b", "của cậu", t)
        elif cat == "redd_dealer":
            t = re.sub(r"\bbạn\b", "chú em", t)
            t = re.sub(r"\bcủa bạn\b", "của chú em", t)
        elif cat in ["blathers", "label", "sable", "katrina", "luna", "saharah", "brewster"]:
            t = re.sub(r"\b([cC])ậu\b", repl_ban, t)
            t = re.sub(r"\bcủa cậu\b", "của bạn", t)

    # --- CATEGORY: SYSTEM / UI / TUTORIALS ---
    elif cat in ["system_ui", "mail"]:
        # Modern game tone: use 'mình' for player's things
        t = re.sub(r"\blều của bạn\b", "lều của mình", t)
        t = re.sub(r"\bhòn đảo của bạn\b", "hòn đảo của mình", t)
        t = re.sub(r"\bnhà của bạn\b", "ngôi nhà của mình", t)
        t = re.sub(r"\bNookPhone của bạn\b", "NookPhone của mình", t)
        t = re.sub(r"\btúi đồ của bạn\b", "túi đồ của mình", t)

    # Post-clean: eliminate any lingering double ạ
    t = clean_echo_and_glitches(t)
    
    return restore_tags(t, tags)

def main():
    print("=" * 70)
    print("DEEP CONTEXTUAL HARMONIZER ACROSS 100% OF GAME STRINGS")
    print("=" * 70)
    
    json_files = sorted(glob.glob(os.path.join(TRANSLATED_DIR, "**/*.json"), recursive=True))
    total_files = len(json_files)
    print(f"Total files discovered: {total_files}")
    
    files_modified = 0
    strings_modified = 0
    cat_counts = {}
    
    for idx, fpath in enumerate(json_files):
        rel_path = os.path.relpath(fpath, TRANSLATED_DIR)
        cat = classify_file(rel_path)
        cat_counts[cat] = cat_counts.get(cat, 0) + 1
        
        with open(fpath, "r", encoding="utf-8") as fp:
            data = json.load(fp)
            
        entries = data.get("entries", [])
        file_changed = False
        
        for i, entry in enumerate(entries):
            dst = entry.get("dst", "")
            lbl = entry.get("label", "")
            if not dst:
                continue
                
            prev_dst = entries[i-1].get("dst", "") if i > 0 else ""
            next_dst = entries[i+1].get("dst", "") if i + 1 < len(entries) else ""
            
            if is_player_choice(lbl):
                new_dst = polish_player_choice(dst)
            else:
                new_dst = polish_entry(dst, cat, prev_dst, next_dst)
                
            if new_dst != dst:
                entry["dst"] = new_dst
                file_changed = True
                strings_modified += 1
                
        if file_changed:
            files_modified += 1
            with open(fpath, "w", encoding="utf-8") as fp:
                json.dump(data, fp, ensure_ascii=False, indent=2)
                
        if (idx + 1) % 500 == 0 or (idx + 1) == total_files:
            print(f"Processed {idx+1}/{total_files} files... (Modified: {files_modified} files, {strings_modified} strings)")
            
    print("\n" + "=" * 70)
    print(f"HARMONIZATION SUMMARY:")
    print(f"  Total JSON files processed : {total_files}")
    print(f"  Total JSON files updated   : {files_modified}")
    print(f"  Total strings updated      : {strings_modified}")
    print("Category breakdown:")
    for cat, cnt in sorted(cat_counts.items()):
        print(f"  {cat:25s}: {cnt:4d} files")
    print("=" * 70)

if __name__ == "__main__":
    main()
