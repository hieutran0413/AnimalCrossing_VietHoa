#!/usr/bin/env python3
import os, sys, json, re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(REPO_ROOT, "raw", "TalkSNpc_USen")
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated", "TalkSNpc_USen")

NPC_PHRASES = {
    # Dodo Airlines choices
    "Via local play.": "Chơi qua mạng cục bộ.",
    "Via online play.": "Chơi qua Internet.",
    "Actually, I'm good.": "Thôi, tôi ổn rồi.",
    "Fling 'em open!": "Mở cổng luôn đi!",
    "Let's set a code.": "Thiết lập mã Dodo.",
    "Eh, never mind.": "Thôi, bỏ qua đi.",
    "I wanna fly!": "Tôi muốn bay đi chơi!",
    "I want visitors!": "Tôi muốn đón khách!",
    "I'm fine.": "Tôi ổn rồi.",
    "Search for a friend.": "Tìm bạn bè.",
    "Search via Dodo Code™.": "Tìm bằng mã Dodo Code™.",
    
    # Common Special NPC dialogue choices
    "Actually, never mind.": "Thôi, để sau đi.",
    "Leave it all to me!": "Cứ để hết cho tôi!",
    "Never mind.": "Bỏ qua đi.",
    "It's ready!": "Đã sẵn sàng!",
    "How are things?": "Mọi chuyện thế nào rồi?",
    "Let's add an upstairs.": "Thêm tầng lầu nhé.",
    "Let's keep the name.": "Giữ nguyên tên cũ.",
    "Let's use a new name.": "Dùng tên mới nhé.",
    "How's your home?": "Ngôi nhà của bạn thế nào rồi?",
    "I'm heading back.": "Tôi quay về đây.",
    "Just saying hi!": "Chỉ ghé chào thôi!",
    "Let's talk remodeling.": "Bàn về sửa sang nhà nào.",
    "Let's talk moving.": "Bàn về chuyển nhà nào.",
    "Let's talk roommates.": "Bàn về bạn cùng phòng nào.",
    "A one-level home.": "Nhà một tầng.",
    "A big two-level home.": "Nhà hai tầng rộng rãi.",
    "Yes, please!": "Vâng, làm ơn!",
    "Assess fossils.": "Giám định hóa thạch.",
    "Tell me about this!": "Kể cho tôi nghe về món này đi!",
    "These are for you!": "Món này tặng bạn đấy!",
    "Make a donation.": "Quyên góp hiện vật.",
    "Some other time.": "Để dịp khác nhé.",
    "What're the rules?": "Luật chơi như thế nào?",
    "Play a round.": "Chơi một vòng.",
    "I want to sell!": "Tôi muốn bán đồ!",
    "I want a closer look.": "Tôi muốn xem kỹ hơn.",
    "Sign me up!": "Đăng ký cho tôi tham gia!",
    "Redeem points.": "Đổi điểm thưởng.",
    "Sold!": "Đã bán!",
    "Swap my points for swag!": "Đổi điểm lấy quà nào!",
    "Not quite yet.": "Chưa xong hẳn.",
    "I'm all good!": "Tôi ổn rồi!",
    "I'm good.": "Tôi ổn rồi.",
    "What should I do?": "Tôi nên làm gì tiếp theo?",
    "About my home...": "Về ngôi nhà của tôi...",
    "Let's hear it!": "Nói tôi nghe xem nào!",
    "Nah, I'm good.": "Thôi, tôi ổn rồi.",
    "Let's talk homes.": "Bàn về nhà cửa nào.",
    "I'm good for now.": "Hiện tại tôi ổn rồi.",
    "You got a deal!": "Chốt thỏa thuận nhé!",
    "I sure am!": "Chắc chắn rồi!",
    "Discuss a resident.": "Thảo luận về cư dân.",
    "I'll buy it!": "Tôi sẽ mua món này!",
    "Yes, let's do it!": "Được, cùng làm nào!",
    "See you later.": "Hẹn gặp lại sau nhé.",
    "No way!": "Không đời nào!",
    "Yes!": "Đúng vậy!",
    "Yep!": "Ừ!",
    "Nah.": "Thôi.",
    "Not now.": "Để sau.",
    "Not right now.": "Bây giờ chưa tiện.",
    "Not right now...": "Bây giờ chưa tiện...",
    "No, thanks.": "Thôi, cảm ơn.",
    "No, thank you.": "Thôi, cảm ơn bạn.",
    "Let's do it!": "Làm luôn nào!",
    "I've changed my mind.": "Tôi đổi ý rồi.",
    "Actually, I'm good.": "Thôi, tôi ổn rồi.",
    "Hello, everyone!": "Xin chào mọi người!",
    "How may I be of service?": "Tôi có thể giúp gì cho bạn hôm nay?",
    "Maybe another time.": "Để dịp khác nhé.",
    "We can customize the outside of your\nhome for free!": "Chúng tôi có thể tùy chỉnh diện mạo bên ngoài\nngôi nhà của bạn hoàn toàn miễn phí!",
}

def translate_snpc_string(src):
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
            
    if clean_text in NPC_PHRASES:
        return f"{tag_prefix}{NPC_PHRASES[clean_text]}"
        
    # Check exact match with entire s
    if s in NPC_PHRASES:
        return NPC_PHRASES[s]
        
    # Tagged greetings like Good morning, Good evening, Happy New Year
    if "Good morning," in clean_text:
        return s.replace("Good morning,", "Chào buổi sáng,")
    if "Good evening," in clean_text:
        return s.replace("Good evening,", "Chào buổi tối,")
    if "Happy New Year," in clean_text:
        return s.replace("Happy New Year,", "Chúc mừng năm mới,")
    if "How may I be of service?" in clean_text:
        return s.replace("How may I be of service?", "Tôi có thể giúp gì cho bạn hôm nay?")
    if "Welcome back!" in clean_text:
        return s.replace("Welcome back!", "Mừng bạn quay lại!")
    if "Hello, hello!" in clean_text:
        return s.replace("Hello, hello!", "Xin chào, xin chào!")
        
    # Public announcement event starts
    if "The Bug-Off has begun!" in clean_text:
        return s.replace("The Bug-Off has begun!", "Cuộc thi Bắt Côn trùng đã chính thức bắt đầu!")
    if "Bug-Off is on now!" in clean_text:
        return s.replace("Bug-Off is on now!", "Cuộc thi Bắt Côn trùng đang diễn ra!")
    if "Spring Fishing Tourney has begun!" in clean_text:
        return s.replace("Spring Fishing Tourney has begun!", "Giải đấu Câu cá Mùa xuân đã chính thức bắt đầu!")
        
    return ""

def process_snpc_archive():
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
                dst = translate_snpc_string(src)
                if dst:
                    e['dst'] = dst
                    translated_count += 1
                else:
                    e['dst'] = ""
                    
            with open(trans_path, 'w', encoding='utf-8') as fp:
                json.dump(data, fp, ensure_ascii=False, indent=2)
            count += 1
            
    pct = (translated_count / total_strings * 100) if total_strings else 0
    print(f"[TalkSNpc_USen] Processed {count} files, translated {translated_count}/{total_strings} strings ({pct:.1f}%)")

if __name__ == '__main__':
    process_snpc_archive()
