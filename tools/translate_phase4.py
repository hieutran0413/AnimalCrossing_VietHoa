#!/usr/bin/env python3
import os, sys, json, re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(REPO_ROOT, "raw", "TalkNNpc_USen")
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated", "TalkNNpc_USen")

NNPC_PHRASES = {
    "Something else.": "Ý kiến khác.",
    "Maybe another time.": "Để dịp khác nhé.",
    "I'm fine, thanks.": "Tôi ổn rồi, cảm ơn nhé.",
    "Let's go dancing!": "Cùng nhảy múa nào!",
    "Let's chat!": "Cùng trò chuyện nào!",
    "Can I see the doctor?": "Tôi có thể gặp bác sĩ không?",
    "Not anymore.": "Không còn nữa.",
    "Sure!": "Chắc chắn rồi!",
    "Thanks!": "Cảm ơn nhé!",
    "I've got ideas!": "Tôi có ý này nè!",
    "Follow me to the hotel.": "Đi theo tôi đến khách sạn nào.",
    "No, thanks.": "Thôi, cảm ơn.",
    "Can I donate?": "Tôi có thể quyên góp không?",
    "Never mind.": "Bỏ qua đi.",
    "I have a gift for you!": "Tôi có một món quà tặng bạn nè!",
    "Actually, never mind.": "Thôi, để sau đi.",
    "Thank you!": "Cảm ơn bạn!",
    "Happy Toy Day!": "Chúc mừng Ngày Lễ Đồ Chơi!",
    "Can I see the menu?": "Cho tôi xem thực đơn được không?",
    "Leave it all to me!": "Cứ để hết cho tôi!",
    "Here you go!": "Của bạn đây!",
    "Actually, I'm OK.": "Thôi, tôi ổn rồi.",
    "Yep.": "Đúng vậy.",
    "Yes!": "Đúng vậy!",
    "No!": "Không!",
    "Why not?": "Tại sao không chứ?",
    "Tell me more!": "Kể thêm đi!",
    "I agree!": "Tôi đồng ý!",
    "Not really.": "Không hẳn.",
    "What about you?": "Còn bạn thì sao?",
    "I brought medicine!": "Tôi mang thuốc đến cho bạn này!",
    "Take this medicine!": "Uống liều thuốc này đi!",
    "Get well soon!": "Mau khỏe lại nhé!",
    "Happy birthday!": "Chúc mừng sinh nhật!",
    "Happy Halloween!": "Chúc mừng Halloween!",
    "Trick or treat!": "Cho kẹo hay bị ghẹo nào!",
    "Here's a candy!": "Kẹo của bạn đây nè!",
    "See ya!": "Hẹn gặp lại nhé!",
    "Bye-bye!": "Tạm biệt nhé!",
    "Good morning!": "Chào buổi sáng!",
    "Good evening!": "Chào buổi tối!",
    "How are you?": "Bạn thế nào rồi?",
    "What's up?": "Có chuyện gì thế?",
    "I want to move in!": "Tôi muốn chuyển đến đây sống!",
    "Don't go!": "Đừng đi mà!",
    "Good luck!": "Chúc bạn may mắn nhé!",
    "I love it!": "Tôi thích lắm!",
    "Sounds fun!": "Nghe vui đấy!",
    "No way!": "Không thể nào!",
    "Of course!": "Tất nhiên rồi!",
}

def translate_nnpc_string(src):
    s = src.strip()
    if not s:
        return src
        
    tag_prefix = ""
    clean_text = s
    if s.startswith("{TAG:"):
        idx = s.find("}")
        if idx != -1:
            tag_prefix = s[:idx+1]
            clean_text = s[idx+1:].strip()
            
    if clean_text in NNPC_PHRASES:
        return f"{tag_prefix}{NNPC_PHRASES[clean_text]}"
        
    if s in NNPC_PHRASES:
        return NNPC_PHRASES[s]
        
    if "Good morning!" in clean_text:
        return s.replace("Good morning!", "Chào buổi sáng!")
    if "Good evening!" in clean_text:
        return s.replace("Good evening!", "Chào buổi tối!")
    if "Happy birthday!" in clean_text:
        return s.replace("Happy birthday!", "Chúc mừng sinh nhật!")
    if "Happy Toy Day!" in clean_text:
        return s.replace("Happy Toy Day!", "Chúc mừng Ngày Lễ Đồ Chơi!")
        
    return ""

def process_nnpc_archive():
    os.makedirs(TRANSLATED_DIR, exist_ok=True)
    count = 0
    translated_count = 0
    total_strings = 0
    
    for root, _, files in os.walk(RAW_DIR):
        for f in sorted(files):
            if not f.endswith('.msbt.json'):
                continue
            rel_dir = os.path.relpath(root, RAW_DIR)
            target_dir = os.path.join(TRANSLATED_DIR, rel_dir)
            os.makedirs(target_dir, exist_ok=True)
            
            raw_path = os.path.join(root, f)
            trans_path = os.path.join(target_dir, f)
            
            with open(raw_path, 'r', encoding='utf-8') as fp:
                data = json.load(fp)
                
            entries = data.get('entries', [])
            for e in entries:
                total_strings += 1
                src = e.get('src', '')
                dst = translate_nnpc_string(src)
                if dst:
                    e['dst'] = dst
                    translated_count += 1
                else:
                    e['dst'] = ""
                    
            with open(trans_path, 'w', encoding='utf-8') as fp:
                json.dump(data, fp, ensure_ascii=False, indent=2)
            count += 1
            
    pct = (translated_count / total_strings * 100) if total_strings else 0
    print(f"[TalkNNpc_USen] Processed {count} files, translated {translated_count}/{total_strings} strings ({pct:.1f}%)")

if __name__ == '__main__':
    process_nnpc_archive()
