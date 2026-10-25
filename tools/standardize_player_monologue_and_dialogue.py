#!/usr/bin/env python3
"""
tools/standardize_player_monologue_and_dialogue.py

Comprehensive rectification across entire Animal Crossing: New Horizons Vietnamese localization:
1. Standardize 100% of Player Self-Talk & Monologue to "Mình" (SYS_Player, SYS_Get_*, TalkFtr, TalkObj, LayoutMsg, String_USen).
2. Restore Tom Nook Persona in Tutorials_Prologue3 and rco files (tôi/chúng tôi - cậu, "Vâng, vâng!").
3. Fix "Vâng, nhờ tụi em!" -> "Vâng, nhờ bạn nhé!" across all 88 occurrences.
4. Restore "ghi-tôi" -> "ghi-ta" across all files.
5. Fix 12+ English idiom translation blunders across all 3,086 files:
   - "I'll pass" / "gonna pass" -> "vượt qua" => "Thôi, để lúc khác nhé." / "từ chối"
   - "works for me" / "work for me" / "worked for me" -> "làm việc cho mình/tôi" => "Được đấy!" / "Hợp lý đấy!" / "hợp với tôi"
   - "on second thought" -> "suy nghĩ thứ hai" => "Nghĩ lại thì..."
   - "rain check" -> "kiểm tra mưa / séc mưa" => "hẹn lần sau nhé / hẹn dịp khác nhé"
   - "ring a bell" -> "rung chuông" => "nghe quen quen"
   - "cold feet" -> "lạnh chân" => "chùn bước"
   - "break a leg" -> "gãy một chân" => "chúc may mắn nhé"
   - "piece of cake" / "piece o' cake" -> "miếng bánh" => "dễ như ăn cháo / chuyện nhỏ / dễ như trở bàn tay"
   - "lay it on me" -> "đặt nó lên tôi" => "Kể mình nghe nào! / Kể đi nào!"
   - "you don't say" -> "Anh không nói" => "Thật vậy sao? / Thế á?"
   - "arm and a leg" -> "một ít tay và chân" => "đắt cắt cổ"
"""

import os
import sys
import json
import re

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")

stats = {
    "files_scanned": 0,
    "files_modified": 0,
    "player_monologue_fixed": 0,
    "tom_nook_fixed": 0,
    "thanks_please_fixed": 0,
    "guitar_fixed": 0,
    "idioms_fixed": 0,
    "tags_cleaned": 0
}

def fix_tom_nook_prologue3():
    """Restores Tom Nook persona in Tutorials_Prologue3_Orientation1.msbt.json."""
    p = os.path.join(TRANSLATED_DIR, "Tutorials_USen", "Tutorials_Prologue3_Orientation1.msbt.json")
    if not os.path.exists(p):
        return
    with open(p, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    modified = False
    for e in data.get("entries", []):
        lbl = e.get("label", "")
        dst = e.get("dst", "")
        orig_dst = dst
        
        if lbl == "008_01":
            dst = re.sub(r"em nên bắt đầu như thế nào", "tôi nên bắt đầu từ đâu nhỉ", dst)
        elif lbl == "103":
            dst = re.sub(r"mình là cư dân mới của chúng tôi\?", "cậu là cư dân mới của hòn đảo này?", dst)
            dst = re.sub(r"Chào mừng cậu đến với!", "Chào mừng cậu đến với", dst)
        elif lbl == "110_01":
            dst = re.sub(r"mình đã", "cậu đã", dst)
        elif lbl.startswith("112_"):
            dst = re.sub(r"\bnếu em có thể\b", "nếu cậu có thể", dst)
            dst = re.sub(r"\bNếu em có thể\b", "Nếu cậu có thể", dst)
            dst = re.sub(r"\bở sau em\b", "ở sau cậu", dst)
            dst = re.sub(r"\bphía sau em\b", "phía sau cậu", dst)
            dst = re.sub(r"\bphía sau \{TAG:0e006e0000000000\} em\b", "phía sau cậu", dst)
            dst = re.sub(r"\bchuyển sự chú ý của mình\b", "chú ý", dst)
            dst = re.sub(r"\bchuyển \{TAG:[^}]+\}sự chú ý của mình\{TAG:[^}]+\}\b", "chú ý", dst)
            dst = re.sub(r"\bthu hút sự chú ý của mình\b", "chú ý", dst)
            dst = re.sub(r"\bmình sẽ tìm thấy\b", "cậu sẽ tìm thấy", dst)
            dst = re.sub(r"\bNhư mình có thể đoán\b", "Như cậu có thể thấy", dst)
            dst = re.sub(r"\bem e rằng\b", "tôi e rằng", dst)
            dst = re.sub(r"\bEm rất tiếc\b", "Tôi rất tiếc", dst)
            dst = re.sub(r"\bem hy vọng mình hiểu\b", "tôi hy vọng cậu thông cảm", dst)
            dst = re.sub(r"\bEm hy vọng mình hiểu\b", "Tôi hy vọng cậu thông cảm", dst)
            dst = re.sub(r"\bTụi em sẽ\b", "Chúng tôi sẽ", dst)
            dst = re.sub(r"\btụi em sẽ\b", "chúng tôi sẽ", dst)
            dst = re.sub(r"\bcủa tụi em\b", "của chúng tôi", dst)
            dst = re.sub(r"\bcho tụi em\b", "cho chúng tôi", dst)
            dst = re.sub(r"\bghé thăm tụi em\b", "ghé thăm chúng tôi", dst)
        elif lbl in ["1001", "1002", "1003", "1004", "1005", "1007", "1008", "1009", "1010", "1021", "1022"]:
            dst = re.sub(r"\bnơi (\{TAG:[^}]+\})mình sẽ sống\b", r"nơi \1cậu sẽ sinh sống", dst)
            dst = re.sub(r"\bnơi mình sẽ sống\b", "nơi cậu sẽ sinh sống", dst)
            dst = re.sub(r"\bVì mình đã chuyển đến đây\b", "Vì cậu đã chuyển đến đây", dst)
            dst = re.sub(r"\bEm biết! Tại sao tụi em (?:\{TAG:[^}]+\})?không di dời\s*(?:toàn bộ|cả)?\s*(?:\{TAG:[^}]+\})?ngôi nhà của mình\?", 
                         "Tôi biết rồi! Sao chúng tôi không chuyển cả ngôi nhà của cậu sang nhỉ?", dst)
            dst = re.sub(r"\bem (?:\{TAG:[^}]+\})?muốn mình lấy một trong những cái này\b", "tôi muốn gửi cho cậu vật này", dst)
            dst = re.sub(r"\bmình sẽ cần cho quá trình này\b", "cậu sẽ cần cho việc này", dst)
            dst = re.sub(r"\bcái túi\s*của mình dường như đã đầy\b", "túi đồ của cậu dường như đã đầy", dst)
            dst = re.sub(r"\btúi của mình\b", "túi của cậu", dst)
            dst = re.sub(r"\bđồ của mình\b", "đồ của cậu", dst)
            dst = re.sub(r"\bđể em giữ\b", "để tôi giữ giúp", dst)
            dst = re.sub(r"\bđể em giữ giúp mình nhé\b", "để tôi giữ giúp cậu nhé", dst)
            dst = re.sub(r"\bđể tôi giữ giúp giúp mình nhé\b", "để tôi giữ giúp cậu nhé", dst)
            dst = re.sub(r"\bEm hứa sẽ giữ gìn cẩn thận đồ của (?:mình|cậu)\b", "Tôi hứa sẽ giữ gìn cẩn thận đồ của cậu", dst)
            dst = re.sub(r"\bnơi mình muốn tụi em dựng nhà cho mình\b", "nơi cậu muốn chúng tôi dựng nhà cho cậu", dst)
            dst = re.sub(r"\bsao mình không tranh thủ\b", "sao cậu không tranh thủ", dst)
            dst = re.sub(r"\btụi em sẽ (?:\{TAG:[^}]+\})?dựng nhà\s*cho mình trong nháy mắt\b", "chúng tôi sẽ dựng nhà cho cậu trong nháy mắt! Vâng, vâng", dst)
            dst = re.sub(r"\bEm rất tiếc phải nói với mình điều này, nhưng (?:\{TAG:[^}]+\})?tụi em (?:\{TAG:[^}]+\})?thực sự không được thiết lập để lưu trữ loại đồ đó ở đây\.", 
                         "Tôi rất tiếc phải nói điều này, nhưng chúng tôi không thể cất giữ loại đồ đó ở đây.", dst)
            dst = re.sub(r"\bEm có thể lưu trữ thứ gì khác (?:\{TAG:[^}]+\})?cho mình không\? Và nếu (?:\{TAG:[^}]+\})?không, em có thể vứt bỏ\b", 
                         "Tôi có thể giữ món đồ khác cho cậu được không? Còn nếu không, tôi có thể vứt giúp cậu", dst)
            dst = re.sub(r"\bMột lần nữa, em (?:\{TAG:[^}]+\})?rất tiếc\. Em sẽ\s*lấy đồ của (?:mình|cậu)\b", "Một lần nữa, tôi rất tiếc. Tôi xin gửi lại đồ cho cậu", dst)
            dst = re.sub(r"\bVậy là (?:\{TAG:[^}]+\})?tụi em đã\b", "Vậy là chúng ta đã", dst)
            dst = re.sub(r"\bvề nơi (?:\{TAG:[^}]+\})?mình sẽ (?:\{TAG:[^}]+\})?sinh sống rồi\b", "về nơi cậu sẽ sinh sống rồi", dst)
            dst = re.sub(r"\bnhận lại đồ của mình\b", "nhận lại đồ của cậu", dst)
            dst = re.sub(r"\bnhận lại\s*đồ của mình\b", "nhận lại đồ của cậu", dst)
        
        if dst != orig_dst:
            e["dst"] = dst
            modified = True
            stats["tom_nook_fixed"] += 1
            
    if modified:
        with open(p, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

def fix_tom_nook_garden():
    """Fix SP_rco_Spot_WherearenGarden.msbt.json."""
    p = os.path.join(TRANSLATED_DIR, "TalkSNpc_USen", "rco", "SP_rco_Spot_WherearenGarden.msbt.json")
    if not os.path.exists(p):
        return
    with open(p, "r", encoding="utf-8") as f:
        data = json.load(f)
    modified = False
    for e in data.get("entries", []):
        if e.get("label") == "101":
            if "Is there something I can do for you?" in e.get("dst", ""):
                e["dst"] = re.sub(r"Is there something I can\s*do for you\?", "Tôi có thể giúp gì cho cậu nào?", e["dst"])
                modified = True
                stats["tom_nook_fixed"] += 1
        elif e.get("label") == "101_b":
            if "Nhà của tụi em thế nào rồi?" in e.get("dst", ""):
                e["dst"] = "Căn nhà nghỉ dưỡng của tôi thế nào rồi?"
                modified = True
                stats["tom_nook_fixed"] += 1
    if modified:
        with open(p, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

def fix_sys_player():
    """Unifies 100% of player self-talk in SYS_Player.msbt.json to 'Mình'."""
    p = os.path.join(TRANSLATED_DIR, "TalkSys_USen", "SYS_Player.msbt.json")
    if not os.path.exists(p):
        return
    with open(p, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    modified = False
    for e in data.get("entries", []):
        lbl = e.get("label", "")
        dst = e.get("dst", "")
        orig_dst = dst
        
        # Prompts: consider placing tent / house / building
        dst = re.sub(r"Tôi có nên dựng lều ở đây không\?", "Mình có nên dựng lều ở đây không?", dst)
        dst = re.sub(r"Tôi có nên dựng nhà ở đây không\?", "Mình có nên dựng nhà ở đây không?", dst)
        dst = re.sub(r"Tôi có nên đặt lều của (\{TAG:[^}]+\}) ở đây không\?", r"Mình có nên đặt lều của \1 ở đây không nhỉ?", dst)
        dst = re.sub(r"Tôi có nên dành chỗ này\s*cho (\{TAG:[^}]+\})cửa hàng(\{TAG:[^}]+\}) không\?", 
                     r"Mình có nên dành chỗ này cho \1cửa hàng\2 không nhỉ?", dst)
        dst = re.sub(r"Tôi có nên dành chỗ này\s*cho một ngôi nhà mới không\?", 
                     "Mình có nên dành chỗ này cho một ngôi nhà mới không nhỉ?", dst)
        dst = re.sub(r"Tôi có nên dành chỗ này (\{TAG:[^}]+\})cho\s*(\{TAG:[^}]+\}) không\?", 
                     r"Mình có nên dành chỗ này \1cho \2 không nhỉ?", dst)
        dst = re.sub(r"Tôi nên dành chỗ này\s*cho cửa hàng may (\{TAG:[^}]+\})không\?(\{TAG:[^}]+\})", 
                     r"Mình có nên dành chỗ này cho tiệm may \1không nhỉ?\2", dst)
        dst = re.sub(r"Tôi nên dành khu vực này\s*làm (\{TAG:[^}]+\})khu đất một(\{TAG:[^}]+\}) không\?", 
                     r"Mình có nên dành khu vực này làm \1khu đất số 1\2 không nhỉ?", dst)
        dst = re.sub(r"Tôi có nên di chuyển đến đây\?", "Mình có nên chuyển đến đây không?", dst)
        dst = re.sub(r"Nên di chuyển (\{TAG:[^}]+\})bảo tàng(\{TAG:[^}]+\}) đến đây không\?", 
                     r"Có nên chuyển \1bảo tàng\2 đến đây không nhỉ?", dst)
        dst = re.sub(r"Nên di chuyển (\{TAG:[^}]+\})cửa hàng(\{TAG:[^}]+\}) đến đây không\?", 
                     r"Có nên chuyển \1cửa hàng\2 đến đây không nhỉ?", dst)
        dst = re.sub(r"Nên di chuyển (\{TAG:[^}]+\})cửa hàng may(\{TAG:[^}]+\}) đến đây không\?", 
                     r"Có nên chuyển \1tiệm may\2 đến đây không nhỉ?", dst)

        # Buttons
        dst = re.sub(r"Để tôi tưởng tượng\.\.\.", "Để mình tưởng tượng xem...", dst)
        dst = re.sub(r"Để mình tưởng tượng\.\.\.", "Để mình tưởng tượng xem...", dst)

        # Action results / success
        dst = re.sub(r"Tôi đã dựng lều rồi!\s*(\{TAG:[^}]+\})Đó là một bước tiến lớn!", 
                     r"Mình đã dựng lều xong rồi! \1Đó là một bước tiến lớn!", dst)
        dst = re.sub(r"Tôi đã dựng lều rồi!\s*(\{TAG:[^}]+\})Giờ tôi đã có một căn cứ\s*cho cuộc sống đảo mới của tôi!", 
                     r"Mình đã dựng lều xong rồi! \1Giờ mình đã có một căn cứ cho cuộc sống mới trên đảo!", dst)
        dst = re.sub(r"Tôi đã chọn được chỗ xây nhà rồi!\s*(\{TAG:[^}]+\})Giờ tôi đã có căn cứ cho những cuộc phiêu lưu trên đảo của tôi rồi!", 
                     r"Mình đã chọn được chỗ dựng lều rồi! \1Giờ mình đã có một căn cứ cho cuộc sống mới trên đảo!", dst)
        dst = re.sub(r"Tôi đã chọn vị trí cho ngôi nhà của tôi!\s*Bắt đầu từ ngày mai, tôi sẽ có\s*một khởi đầu mới ở một địa điểm mới\.", 
                     "Mình đã chọn được vị trí cho ngôi nhà của mình!\nBắt đầu từ ngày mai, mình sẽ có một khởi đầu mới ở một nơi ở mới.", dst)
        dst = re.sub(r"Tôi đã chọn một nơi mới cho\s*(\{TAG:[^}]+\})\s*ngôi nhà! Tôi chắc chắn\s*hy vọng (\{TAG:[^}]+\})sẽ thích nó\.", 
                     r"Mình đã chọn một vị trí mới cho nhà của \1! Mong là \2sẽ thích nơi này.", dst)
        dst = re.sub(r"Tôi đã chọn chỗ để xây nhà\s*trong tương lai\.\s*(\{TAG:[^}]+\})Một người hàng xóm mới trên đảo\s*có thể là một người bạn mới trên đảo!", 
                     r"Mình đã chọn được chỗ để xây nhà rồi. \1Hàng xóm mới trên đảo sẽ là những người bạn mới của mình!", dst)
        dst = re.sub(r"Tôi đã chọn chỗ để xây nhà trong tương lai\. Hy vọng nó sẽ thành công!", 
                     "Mình đã chọn được chỗ để xây nhà rồi. Hy vọng mọi chuyện suôn sẻ!", dst)
        dst = re.sub(r"Tôi đã chọn chỗ cho (\{TAG:[^}]+\})khu đất 1(\{TAG:[^}]+\})!", 
                     r"Mình đã chọn được chỗ cho \1khu đất số 1\2 rồi!", dst)
        dst = re.sub(r"Tôi đã chọn chỗ cho (\{TAG:[^}]+\})khu cắm trại(\{TAG:[^}]+\})!\s*(\{TAG:[^}]+\})Hy vọng nhiều người sẽ ghé thăm\.", 
                     r"Mình đã chọn được chỗ cho \1khu cắm trại\2! \3Hy vọng sẽ có nhiều khách ghé thăm!", dst)
        dst = re.sub(r"Tôi đã chọn vị trí cho cây cầu (\{TAG:[^}]+\})!(\{TAG:[^}]+\})\s*(\{TAG:[^}]+\})Hãy để đất liền nối liền!", 
                     r"Mình đã chọn được vị trí cho cây cầu \1!\2 \3Đất liền sắp được nối liền rồi!", dst)
        dst = re.sub(r"Tôi đã chọn vị trí cho một (\{TAG:[^}]+\})đường dốc(\{TAG:[^}]+\})!\s*(\{TAG:[^}]+\})Đó là một bước tiến cho hòn đảo này!", 
                     r"Mình đã chọn được vị trí cho con dốc \1!\2 \3Đó là một bước tiến lớn cho hòn đảo này!", dst)

        # Dream transfers
        dst = re.sub(r"Ngôi nhà ở vị trí mới của nó!\s*(\{TAG:[^}]+\})Thật tuyệt vời khi tôi có thể di chuyển\s*ngay cả trong giấc mơ của tôi!", 
                     r"Ngôi nhà đã ở vị trí mới rồi! \1Thật tuyệt khi mình có thể dọn nhà ngay cả trong giấc mơ!", dst)
        dst = re.sub(r"Em lập cầu (\{TAG:[^}]+\})mới(\{TAG:[^}]+\})!\s*(\{TAG:[^}]+\})Hãy để đất\s*kết nối, ngay cả trong giấc mơ của tôi!", 
                     r"Mình vừa dựng thêm một cây cầu \1mới\2! \3Đất liền nối liền, ngay cả trong giấc mơ của mình!", dst)
        dst = re.sub(r"Tôi lập đường nghiêng (\{TAG:[^}]+\})mới(\{TAG:[^}]+\})!\s*(\{TAG:[^}]+\})Đó là một\s*bước lên, ngay cả trong giấc mơ của tôi!", 
                     r"Mình vừa đặt thêm một con dốc \1mới\2! \3Lại thêm một bước tiến, ngay cả trong giấc mơ của mình!", dst)

        # Villager pronouns & fixes
        dst = re.sub(r"lều của hắn rồi!", "lều của bạn ấy rồi!", dst)
        dst = re.sub(r"chỗ của hắn tôi bây giờ!", "chỗ của bạn ấy rồi!", dst)
        dst = re.sub(r"Tôi cần quay lại quảng trường\.", "Mình cần quay lại quảng trường thôi.", dst)

        # Placement obstacles
        dst = re.sub(r"Tôi quá gần nước\.\s*Tôi cần nhiều chỗ hơn\.", "Mình đang đứng quá gần nước. Cần thêm chỗ trống mới được.", dst)
        dst = re.sub(r"Tôi quá gần nước\. Tôi cần thêm chỗ\.", "Mình đang đứng quá gần nước. Cần thêm chỗ trống mới được.", dst)
        dst = re.sub(r"Tôi quá gần vách đá\. Tôi cần thêm chỗ\.", "Mình đang đứng quá gần vách đá. Cần thêm chỗ trống mới được.", dst)
        dst = re.sub(r"Tôi quá gần mép vực\. Tôi cần thêm chỗ\.", "Mình đang đứng quá gần mép vực. Cần thêm chỗ trống mới được.", dst)
        dst = re.sub(r"Nếu tôi đặt các công trình quá gần nhau, nó sẽ chặn dòng lưu thông\. Tốt hơn là chọn một nơi khác!", 
                     "Nếu mình đặt các công trình quá gần nhau thì sẽ chắn lối đi mất. Tốt hơn là nên chọn chỗ khác!", dst)
        dst = re.sub(r"Không có con sông nào gần đây mà tôi có thể đặt cầu qua!", 
                     "Gần đây không có con sông nào để mình có thể bắc cầu qua!", dst)
        dst = re.sub(r"Tôi không thấy một đoạn vách đá bằng phẳng ở đây để có thể xây một con dốc\.", 
                     "Mình không thấy đoạn vách đá bằng phẳng nào ở đây để có thể xây dốc.", dst)
        dst = re.sub(r"Nếu tôi đặt một con dốc ở đây, phần cuối của nó sẽ va vào vách đá\.", 
                     "Nếu mình đặt dốc ở đây, chân dốc sẽ đâm vào vách đá mất.", dst)
        dst = re.sub(r"Chúng tôi sẽ phải làm một chút cảnh quan,\s*nhưng chúng tôi có thể làm được\.\s*Chúng tôi nên tiến hành không\?", 
                     "Chúng mình sẽ phải cải tạo cảnh quan một chút, nhưng chắc chắn làm được. Có nên tiến hành không nhỉ?", dst)
        dst = re.sub(r"Suy nghĩ thứ hai, tôi sẽ chờ đợi điều này\.\s*Điều đó quá nguy hiểm vì có ai đó\s*hiện tại quá gần với địa điểm này\.", 
                     "Nghĩ lại thì, mình nên đợi thêm chút nữa. Chỗ này đang có người đứng quá gần, nguy hiểm lắm.", dst)

        # Pocket full & picking items
        dst = re.sub(r"Túi của tôi đã đầy rồi!", "Túi đồ của mình đã đầy rồi!", dst)
        dst = re.sub(r"Túi của tôi đầy!", "Túi đồ của mình đã đầy!", dst)
        dst = re.sub(r"Túi của tôi đã đầy,", "Túi đồ của mình đã đầy,", dst)
        dst = re.sub(r"túi của tôi đầy,", "túi đồ của mình đã đầy,", dst)
        dst = re.sub(r"túi của tôi đã đầy,", "túi đồ của mình đã đầy,", dst)
        dst = re.sub(r"trong túi của tôi", "trong túi của mình", dst)
        dst = re.sub(r"Ví của tôi không đủ chỗ", "Ví của mình không đủ chỗ", dst)
        dst = re.sub(r"Tôi nên đổi nó với thứ gì đó\?", "Mình có nên đổi lấy món gì khác không nhỉ?", dst)
        dst = re.sub(r"Tôi có nên đổi nó bằng thứ gì đó không\?", "Mình có nên đổi lấy món gì khác không nhỉ?", dst)
        dst = re.sub(r"tôi không thể mang thêm gì nữa!", "mình không thể mang thêm gì nữa!", dst)
        dst = re.sub(r"tôi không thể mang theo thứ gì khác!", "mình không thể mang theo gì thêm!", dst)
        dst = re.sub(r"tôi không thể mang\s*cái (\{TAG:[^}]+\})", r"mình không thể mang theo \1", dst)
        dst = re.sub(r"Nhưng tôi không có chỗ cho nó!\s*(\{TAG:[^}]+\})Thôi vậy\.\s*(\{TAG:[^}]+\})Tôi đoán tôi sẽ bỏ qua nó\.", 
                     r"Nhưng mình không còn chỗ chứa món này! \1Thôi vậy. \2Có lẽ mình sẽ bỏ qua nó.", dst)
        dst = re.sub(r"Nhưng tôi không còn chỗ trống nào cho nó!\s*(\{TAG:[^}]+\})Tôi đoán tôi sẽ quên nó đi vậy\.", 
                     r"Nhưng mình không còn chỗ trống nào cả! \1Có lẽ mình đành bỏ qua vậy.", dst)
        dst = re.sub(r"Tôi sẽ không có chỗ cho cái này", "Mình sẽ không có chỗ chứa món này", dst)
        dst = re.sub(r"vì vậy tôi sẽ để nó như vậy\.", "nên mình sẽ để nguyên như vậy.", dst)
        dst = re.sub(r"vì vậy tôi sẽ để nó ở đây\.", "nên mình sẽ để nó ở đây.", dst)
        dst = re.sub(r"nên tôi sẽ để nó lại\.", "nên mình sẽ để lại vậy.", dst)
        dst = re.sub(r"nên tôi sẽ để nó như vậy\.", "nên mình sẽ để lại vậy.", dst)
        dst = re.sub(r"Tôi định dọn dẹp một\s*chút,", "Mình định dọn dẹp một chút,", dst)
        dst = re.sub(r"Tôi định dọn dẹp một chút,", "Mình định dọn dẹp một chút,", dst)
        dst = re.sub(r"Tôi đoán tôi sẽ để nó ở đây vậy\.", "Có lẽ mình sẽ để nó ở đây vậy.", dst)

        # Bugs, stings, reactions
        dst = re.sub(r"Tôi bị ong chích rồi!", "Ui da! Mình bị ong chích rồi!", dst)
        dst = re.sub(r"Tôi bị muỗi cắn rồi", "Ái chà, ngứa quá! Mình bị muỗi cắn rồi...", dst)
        dst = re.sub(r"Tôi cảm thấy tốt hơn nhiều bây giờ!", "Giờ mình thấy dễ chịu hơn nhiều rồi!", dst)
        dst = re.sub(r"Tôi nhặt được một (\{TAG:[^}]+\})tổ ong bắp cày!", r"Mình nhặt được một \1tổ ong bắp cày!", dst)
        dst = re.sub(r"Tôi có thể sử dụng (\{TAG:[^}]+\})tổ ong bắp cày\s*này cho một cái gì đó thật tuyệt, như (\{TAG:[^}]+\})\s*Vâng!\s*Tôi vừa nghĩ ra một công thức DIY!", 
                     r"Mình có thể dùng \1tổ ong bắp cày\2 này làm món gì đó thật tuyệt... Đúng rồi! Mình vừa nghĩ ra một công thức DIY mới!", dst)
        dst = re.sub(r"Tôi đã đào được\s*(\{TAG:[^}]+\})", r"Mình vừa đào được \1", dst)
        dst = re.sub(r"Tôi tìm thấy kho báu!", "Mình tìm thấy kho báu rồi!", dst)
        dst = re.sub(r"Tôi nhặt được (\{TAG:[^}]+\})!", r"Mình nhặt được \1!", dst)
        dst = re.sub(r"Tôi nên cố gắng\s*trao trả lại cho chủ nhân của nó!", "Mình nên tìm cách trả lại cho chủ nhân của nó mới được!", dst)
        dst = re.sub(r"Tôi cá rằng nó thuộc về", "Chắc là thuộc về", dst)
        dst = re.sub(r"Tôi không muốn vô tình\s*mang nó về nhà, vì vậy tôi sẽ để nó ở đây\.", 
                     "Mình không muốn vô tình mang về nhà, nên sẽ để lại đây.", dst)
        dst = re.sub(r"Tôi tự hỏi ai đã đánh mất nó\.", "Không biết ai đã đánh rơi nó nhỉ.", dst)
        dst = re.sub(r"Tôi không muốn\s*gây thêm rắc rối cho chủ nhân, vì vậy tôi sẽ để nó ở đây\.", 
                     "Mình không muốn gây thêm rắc rối cho bạn ấy, nên sẽ để lại đây.", dst)

        # Designer appraisals
        dst = re.sub(r"Tôi là một (\{TAG:[^}]+\})Nhà thiết kế", r"Mình là một \1Nhà thiết kế", dst)
        dst = re.sub(r"tôi là một (\{TAG:[^}]+\})Nhà thiết kế", r"mình là một \1Nhà thiết kế", dst)
        dst = re.sub(r"Tôi nên làm gì\?", "Mình nên làm gì bây giờ?", dst)
        dst = re.sub(r"Tôi nên đi đâu\?", "Mình nên đi đâu bây giờ?", dst)

        if dst != orig_dst:
            e["dst"] = dst
            modified = True
            stats["player_monologue_fixed"] += 1

    if modified:
        with open(p, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

def fix_catching_monologues():
    """Fix player catching fish/bugs/sea creatures monologue."""
    files = [
        "SYS_Get_Fish.msbt.json", "SYS_Get_Insect.msbt.json", 
        "SYS_Get_DiveFish.msbt.json", "SYS_Get_Fish_BeyDailyQ.msbt.json",
        "SYS_Get_Insect_Fish_Fes.msbt.json", "SYS_Get_ShellFish.msbt.json"
    ]
    for fn in files:
        p = os.path.join(TRANSLATED_DIR, "TalkSys_USen", fn)
        if not os.path.exists(p):
            continue
        with open(p, "r", encoding="utf-8") as f:
            data = json.load(f)
        modified = False
        for e in data.get("entries", []):
            dst = e.get("dst", "")
            orig_dst = dst
            dst = re.sub(r"Tôi đã bắt được một con\s*", "Bắt được một con ", dst)
            dst = re.sub(r"Tôi đã bắt được một\s*", "Bắt được một ", dst)
            dst = re.sub(r"Tôi bắt được một con\s*", "Bắt được một con ", dst)
            dst = re.sub(r"Tôi bắt được một\s*", "Bắt được một ", dst)
            dst = re.sub(r"Tôi đã bắt được\s*", "Bắt được ", dst)
            dst = re.sub(r"Kỹ năng của tôi", "Kỹ năng của mình", dst)
            dst = re.sub(r"giận tôi,", "giận mình,", dst)
            dst = re.sub(r"Hy vọng tôi có đủ chỗ!", "Hy vọng mình có đủ chỗ!", dst)
            if dst != orig_dst:
                e["dst"] = dst
                modified = True
                stats["player_monologue_fixed"] += 1
        if modified:
            with open(p, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

def fix_talk_ftr_obj_layout():
    """Fix player interactive monologues in TalkFtr, TalkObj, LayoutMsg, and String."""
    # FTR_WorkingTable
    p = os.path.join(TRANSLATED_DIR, "TalkFtr_USen", "FTR_WorkingTable.msbt.json")
    if os.path.exists(p):
        with open(p, "r", encoding="utf-8") as f:
            data = json.load(f)
        modified = False
        for e in data.get("entries", []):
            lbl = e.get("label", "")
            dst = e.get("dst", "")
            orig_dst = dst
            if lbl in ["021", "021_01"]:
                dst = "Mình có nên chế tạo món gì ở bàn chế tạo này không nhỉ?"
            elif lbl == "021_b":
                dst = "Tùy biến món đồ."
            elif lbl == "021_c":
                dst = "Lúc khác nhé."
            elif lbl == "023":
                dst = "Mình có nên đổi ốp NookPhone sang mẫu Pocket Camp không nhỉ?\n{TAG:0e000000030002000000}Vật phẩm này sẽ biến mất sau khi dùng.{TAG:0e00000003000200ffff}"
            elif lbl == "024":
                dst = "Mình có nên đổi ốp NookPhone sang mẫu Paradise Planning không nhỉ?\n{TAG:0e000000030002000000}Vật phẩm này sẽ biến mất sau khi dùng.{TAG:0e00000003000200ffff}"
            elif lbl in ["031", "031_01"]:
                dst = "Mình đã chế tạo được {TAG:0e00320002000000}{TAG:0e007d00000002000000} rồi!"
            elif lbl == "031_02":
                dst = "Mình đã chế tạo được {TAG:0e000000030002000100}{TAG:0e007d00000002000000} × {TAG:0e005a00010002000100}{TAG:0e00000003000200ffff} rồi!"
            elif lbl == "031_03":
                dst = "Mình đã chế tạo được {TAG:0e000000030002000100}{TAG:0e005a00010002000100} {TAG:0e00320008002a0000010c0073007400610063006b0073000a0073007400610063006b000c0073007400610063006b007300} {TAG:0e00000003000200ffff}{TAG:0e000000030002000100}{TAG:0e007d00000002000000}{TAG:0e00000003000200ffff} rồi!"
            elif lbl in ["032", "032_01"]:
                dst = "Mình đã tùy biến xong {TAG:0e00320002000000}{TAG:0e007d00000002000000} rồi!"
            if dst != orig_dst:
                e["dst"] = dst
                modified = True
                stats["player_monologue_fixed"] += 1
        if modified:
            with open(p, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

    # LayoutMsg
    for fn in ["CustomHome.msbt.json", "CloudIslandCustomHome.msbt.json", "CustomNpcHome.msbt.json"]:
        p = os.path.join(TRANSLATED_DIR, "LayoutMsg_USen", fn)
        if not os.path.exists(p):
            continue
        with open(p, "r", encoding="utf-8") as f:
            data = json.load(f)
        modified = False
        for e in data.get("entries", []):
            if e.get("dst") == "Để tôi nghĩ đã.":
                e["dst"] = "Để mình nghĩ đã."
                modified = True
                stats["player_monologue_fixed"] += 1
        if modified:
            with open(p, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

    # WherearenInspect & DIYTrade & MsgBottle & OrderList
    layout_fixes = [
        ("WherearenInspect.msbt.json", "0202", "Hồ sơ của mình"),
        ("DIYTrade.msbt.json", "0001", "Mình có nên gửi món gì đó không?"),
        ("MsgBottle.msbt.json", "0001", "Mình nhận được một công thức DIY mới!"),
        ("MsgBottle.msbt.json", "0002", "Mình nhận được một công thức nấu ăn mới!"),
        ("OrderList.msbt.json", "0102", "Trông cậy vào bạn nhé!")
    ]
    for fn, lbl, repl in layout_fixes:
        p = os.path.join(TRANSLATED_DIR, "LayoutMsg_USen", fn)
        if not os.path.exists(p):
            continue
        with open(p, "r", encoding="utf-8") as f:
            data = json.load(f)
        modified = False
        for e in data.get("entries", []):
            if e.get("label") == lbl:
                e["dst"] = repl
                modified = True
                stats["player_monologue_fixed"] += 1
        if modified:
            with open(p, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)

def fix_string_select_talk():
    """Fix STR_Select_Talk.msbt.json."""
    p = os.path.join(TRANSLATED_DIR, "String_USen", "STR_Select_Talk.msbt.json")
    if not os.path.exists(p):
        return
    with open(p, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    mapping = {
        "001": "Hãy nói chuyện nào!\nTrò chuyện chút đi!\nCó tin gì mới không?\nMình muốn trò chuyện!",
        "003": "Trò chuyện với mình nào!\nNói chuyện chút đi!\nKể mình nghe nào!\nMình ghé qua để trò chuyện nè!",
        "004": "Hẹn gặp lại nhé.\nHẹn gặp lại sau.\nLát gặp lại sau nhé.",
        "005": "Bạn muốn gì nào?\nBạn cần gì thế?\nBạn đang tìm gì à?",
        "006": "Mình mang bọ đến nè!\nMình bắt được một con bọ!",
        "007": "Mình mang đồ đến nè!\nMình bắt được món này nè!",
        "008": "Cậu đánh rơi cái này à?\nCậu làm rơi cái này à?\nĐánh rơi đồ hả?",
        "009": "Mình tìm thấy rồi nè!\nCó phải cái này không?\nCậu đánh rơi cái này này.",
        "010": "Cứ để mình lo!\nMình xử lý ngay!\nKhông vấn đề gì!",
        "011": "Tiếc quá.\nGiờ mình bận mất rồi.\nXin lỗi nhé, giờ mình không làm được.",
        "012": "Mình đã giao đồ rồi!\nMình đã giao hàng rồi!\nMình đưa tận tay rồi nhé!",
        "116": "{TAG:0e0028000000040000cd0000}Thật sao?\n {TAG:0e0028000000040000cd0000}Thế á?",
        "117": "Mình biết chứ!\nỪ, mình biết hết mà!",
        "118": "Không biết nữa...\n {TAG:0e0028000000040000cd0000}Hmm, để xem nào...",
        "200": "Mình có quà cho bạn nè!",
        "201": "Chúc mừng ngày Toy Day!"
    }
    modified = False
    for e in data.get("entries", []):
        lbl = e.get("label", "")
        if lbl in mapping:
            e["dst"] = mapping[lbl]
            modified = True
            stats["player_monologue_fixed"] += 1
    if modified:
        with open(p, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

def scan_and_fix_all_files():
    """Iterates through all JSON files in translated/ to fix idioms, guitar, thanks, and monologues."""
    print(f"Scanning and fixing all files in {TRANSLATED_DIR}...")
    
    for root, dirs, files in os.walk(TRANSLATED_DIR):
        for f in sorted(files):
            if not f.endswith(".json"):
                continue
            stats["files_scanned"] += 1
            p = os.path.join(root, f)
            try:
                with open(p, "r", encoding="utf-8") as fp:
                    data = json.load(fp)
            except Exception as ex:
                continue
            
            if not isinstance(data, dict) or "entries" not in data:
                continue
            
            file_modified = False
            for e in data.get("entries", []):
                dst = e.get("dst", "")
                src = e.get("src", "")
                orig_dst = dst
                lbl = e.get("label", "")

                # 1. Fix "Vâng, nhờ tụi em!" -> "Vâng, nhờ bạn nhé!"
                if "nhờ tụi em" in dst:
                    dst = re.sub(r"Vâng,\s*nhờ tụi em[!\.]?", "Vâng, nhờ bạn nhé!", dst)
                    stats["thanks_please_fixed"] += 1

                # 2. Fix "ghi-tôi" -> "ghi-ta"
                if "ghi-tôi" in dst.lower() or "ghitôi" in dst.lower():
                    dst = re.sub(r"ghi-tôi", "ghi-ta", dst, flags=re.I)
                    dst = re.sub(r"ghitôi", "ghita", dst, flags=re.I)
                    stats["guitar_fixed"] += 1

                # 3. Fix "Làm việc cho mình / tôi" -> "Works for me"
                if re.search(r"làm việc cho (?:mình|tôi)", dst, re.I):
                    if re.search(r"work(?:ed|s)?\s+for\s+me", src, re.I):
                        # Option button
                        dst = re.sub(r"Làm việc cho mình[!\.]?", "Được đấy!", dst)
                        dst = re.sub(r"Làm việc cho tôi[!\.]?", "Được đấy!", dst)
                        # Speech
                        dst = re.sub(r"những gì làm việc cho tôi", "những gì phù hợp với tôi", dst)
                        dst = re.sub(r"Đã làm việc cho tôi và", "Hồi đó tôi với", dst)
                        dst = re.sub(r"đã làm việc cho tôi", "hợp với tôi", dst)
                        dst = re.sub(r"khiến họ làm việc cho tôi", "thấy mình mặc hợp chúng", dst)
                        stats["idioms_fixed"] += 1

                # 4. Fix "I'll pass" / "gonna pass" / "hard pass" -> "vượt qua"
                if "vượt qua" in dst:
                    if re.search(r"\b(?:i'll|gonna|need to|have to|going to|hard)\s+pass\b", src, re.I):
                        if lbl.endswith(("_a", "_b", "_c", "_d")) or "\n" in dst:
                            dst = re.sub(r"(?:Thực ra thì )?(?:mình|tôi) sẽ vượt qua[!\.]?", "Thôi, để lần khác nhé.", dst)
                            dst = re.sub(r"Bây giờ mình sẽ vượt qua[!\.]?", "Thôi, để lần khác nhé.", dst)
                        dst = re.sub(r"em sẽ vượt qua\.", "em xin kiếu nhé.", dst)
                        dst = re.sub(r"tôi sẽ vượt qua\.", "tôi xin phép từ chối nhé.", dst)
                        dst = re.sub(r"tớ sẽ vượt qua(?:, ([^!]+!))?", r"tớ đành từ chối vậy\1", dst)
                        dst = re.sub(r"tớ phải vượt qua\.", "tớ đành từ chối vậy.", dst)
                        dst = re.sub(r"tớ cần phải vượt qua\.", "tớ đành xin kiếu nhé.", dst)
                        dst = re.sub(r"Xin lỗi!\s*Vượt qua!", "Xin lỗi! Tớ xin kiếu nhé!", dst)
                        dst = re.sub(r'"vượt qua" các thủ thuật', '"từ chối" mấy trò chơi khăm', dst)
                        stats["idioms_fixed"] += 1

                # 5. Fix "On second thought" -> "suy nghĩ thứ hai"
                if "suy nghĩ thứ hai" in dst.lower():
                    dst = re.sub(r"Suy nghĩ thứ hai,\s*", "Nghĩ lại thì, ", dst)
                    dst = re.sub(r"Suy nghĩ thứ hai\.\.\.", "Nghĩ lại thì...", dst)
                    dst = re.sub(r"Bật\s*suy nghĩ thứ hai,", "Nghĩ lại thì,", dst)
                    dst = re.sub(r"bắt đầu có những suy nghĩ thứ hai", "bắt đầu thấy đắn đo", dst)
                    stats["idioms_fixed"] += 1

                # 6. Fix "Rain check" -> "kiểm tra mưa / séc mưa"
                if any(w in dst.lower() for w in ["kiểm tra mưa", "mưa kiểm tra", "séc mưa", "trời có mưa không"]):
                    if re.search(r"rain\s*check", src, re.I):
                        dst = re.sub(r"chúng tớ sẽ phải mưa kiểm tra nhé\.", "để dịp khác chúng mình cùng đi nhé.", dst)
                        dst = re.sub(r"phải cho em\s*kiểm tra mưa\.", "hẹn em dịp khác vậy nhé.", dst)
                        dst = re.sub(r"chúng chị sẽ cần kiểm tra mưa\.", "chắc chị em mình phải hẹn dịp khác rồi.", dst)
                        dst = re.sub(r"kiểm tra xem trời có mưa không\s*cho năm tới, được chứ\?", "để năm sau chúng mình bù nhé, được chứ?", dst)
                        dst = re.sub(r"xin được một tấm séc mưa không\?", "hẹn cháu vào dịp khác được không?", dst)
                        dst = re.sub(r"chúng ta có thể kiểm tra mưa được không\s*về ý tưởng đó\?", "chúng ta để ý tưởng đó vào dịp khác được không?", dst)
                        dst = re.sub(r"Bác được kiểm tra mưa, ([^?]+\?)", r"Bác hẹn cháu dịp khác được không, \1", dst)
                        dst = re.sub(r"Tôi sẽ có\s*để kiểm tra mưa\.", "Tôi đành hẹn cậu vào dịp khác vậy.", dst)
                        dst = re.sub(r"Tôi sẽ phải đề nghị với cậu\s*kiểm tra mưa,", "Tôi đành phải hẹn cậu dịp khác vậy,", dst)
                        dst = re.sub(r"chấp nhận\s*kiểm tra mưa", "thông cảm hẹn dịp khác", dst)
                        dst = re.sub(r"nên tớ đoán tớ sẽ kiểm tra nó\.", "nên tớ đành hẹn dịp khác vậy.", dst)
                        dst = re.sub(r"có lẽ chúng chị nên đi\s*kiểm tra mưa", "có lẽ chị em mình nên hẹn dịp khác", dst)
                        stats["idioms_fixed"] += 1

                # 7. Fix "Ring a bell" -> "rung chuông"
                if "rung chuông" in dst.lower():
                    if re.search(r"ring\s+a\s+bell", src, re.I):
                        dst = re.sub(r"người không rung chuông\s*khi họ nhìn thấy một cái\?!", 
                                     "ai mà chẳng thấy quen thuộc khi nghe đến nó chứ?!", dst)
                        dst = re.sub(r"bắp tay căng phồng phải rung chuông\.", 
                                     "cơ bắp cuồn cuộn này cũng phải khiến cậu thấy quen quen chứ.", dst)
                        stats["idioms_fixed"] += 1

                # 8. Fix "Cold feet" -> "lạnh chân"
                if "lạnh chân" in dst.lower():
                    if re.search(r"cold\s+feet", src, re.I):
                        dst = re.sub(r"nhưng chị lạnh chân\.", "nhưng chị lại thấy chùn bước.", dst)
                        dst = re.sub(r"cậu thấy lạnh chân rồi à\?", "cậu lại thấy chùn bước rồi à?", dst)
                        stats["idioms_fixed"] += 1

                # 9. Fix "Break a leg" -> "gãy một chân"
                if "gãy một chân" in dst.lower():
                    if re.search(r"break\s+a\s+leg", src, re.I):
                        dst = re.sub(r"Ra ngoài kia đi\s*và gãy một chân!", "Hãy tự tin tỏa sáng và chúc may mắn nhé!", dst)
                        stats["idioms_fixed"] += 1

                # 10. Fix "Piece of cake" -> "miếng bánh"
                if "miếng bánh" in dst.lower() or "mẩu bánh" in dst.lower() or "mảnh" in dst:
                    if re.search(r"piece\s+(?:of|o')\s*cake", src, re.I):
                        dst = re.sub(r"Đây chắc là một miếng bánh thôi!", "Chuyện này dễ như trở bàn tay thôi mà!", dst)
                        dst = re.sub(r"Miếng bánh!", "Dễ như ăn cháo!", dst)
                        dst = re.sub(r"sẽ\s*một miếng bánh,", "sẽ dễ như trở bàn tay thôi,", dst)
                        dst = re.sub(r"cả ngày chỉ là một mảnh\s*của bánh\.", "cả ngày hôm nay thật ngọt ngào như một miếng bánh.", dst)
                        stats["idioms_fixed"] += 1

                # 11. Fix "Lay it on me" -> "đặt nó lên tôi"
                if "đặt nó lên tôi" in dst.lower():
                    if re.search(r"lay\s+it\s+on\s+me", src, re.I):
                        dst = re.sub(r"Thế thì đặt nó lên tôi đi!", "Thế thì kể cho tôi nghe đi nào!", dst)
                        dst = re.sub(r"Đặt nó lên tôi đi!", "Kể cho tôi nghe đi nào!", dst)
                        dst = re.sub(r"Đặt nó lên tôi\.", "Kể tôi nghe đi.", dst)
                        dst = re.sub(r"Đặt nó lên tôi!", "Kể mình nghe nào!", dst)
                        stats["idioms_fixed"] += 1

                # 12. Fix "You don't say" -> "Anh không nói / Cậu không nói"
                if re.search(r"(?:Anh|Cậu|Bạn)\s*không nói", dst):
                    if re.search(r"you\s+don't\s+say", src, re.I):
                        dst = re.sub(r"(?:Anh|Cậu|Bạn)\s*không nói à\?", "Thật vậy sao?", dst)
                        dst = re.sub(r"(?:Anh|Cậu|Bạn)\s*không nói\.", "Thật vậy sao.", dst)
                        dst = re.sub(r"Anh không nói", "Thật vậy sao", dst)
                        stats["idioms_fixed"] += 1

                # 13. Fix "Arm and a leg" -> "ít tay và chân"
                if "ít tay và chân" in dst:
                    if re.search(r"arm\s+and\s+a\s+leg", src, re.I):
                        dst = re.sub(r"rời đi với (\{TAG:[^}]+\})một\s*ít tay và chân hơn cháu có\s*khi cháu bước vào\.", 
                                     r"rời đi mà bị chém đắt \1cắt cổ hơn lúc mới bước vào.", dst)
                        stats["idioms_fixed"] += 1

                # 14. Fix "Cửa hàng Tiệm Nook's Cranny" -> "Tiệm Nook's Cranny"
                if "Cửa hàng Tiệm Nook's Cranny" in dst:
                    dst = dst.replace("Cửa hàng Tiệm Nook's Cranny", "Tiệm Nook's Cranny")
                    stats["idioms_fixed"] += 1

                # 15. Fix "lều của hắn" -> "lều của bạn ấy"
                if "lều của hắn" in dst:
                    dst = dst.replace("lều của hắn", "lều của bạn ấy")
                    stats["idioms_fixed"] += 1

                # 16. In player option buttons, convert lingering "Tôi" to "Mình"
                if lbl.endswith(("_a", "_b", "_c", "_d")) or "STR_Common_Select" in f:
                    dst = re.sub(r"^Tôi muốn bán!$", "Mình muốn bán đồ!", dst)
                    dst = re.sub(r"^Tôi sẽ mua nó!$", "Mình mua món này!", dst)
                    dst = re.sub(r"^Tôi sẽ mua!$", "Mình sẽ mua!", dst)
                    dst = re.sub(r"^Tôi ổn!$", "Mình xong rồi!", dst)
                    dst = re.sub(r"^Tôi ổn\.$", "Mình ổn rồi.", dst)
                    dst = re.sub(r"^Tôi nên làm gì\?$", "Mình nên làm gì đây?", dst)
                    dst = re.sub(r"^Tôi không chắc\.\.\.$", "Mình không chắc lắm...", dst)
                    dst = re.sub(r"^Tôi không biết\.\.\.$", "Mình không biết...", dst)
                    dst = re.sub(r"^Tôi muốn thiết kế này\.$", "Mình muốn thiết kế này.", dst)
                    dst = re.sub(r"^Tôi sẽ mang nó theo\.$", "Mình sẽ mang theo.", dst)
                    dst = re.sub(r"^Tôi không cần nó\.$", "Mình không cần nữa.", dst)
                    dst = re.sub(r"^Tôi sẽ mang nó về nhà\.$", "Mình sẽ mang về nhà.", dst)
                    dst = re.sub(r"^Tôi sẽ xem xét!$", "Để mình xem nhé!", dst)
                    dst = re.sub(r"^Hãy để tôi suy nghĩ về nó\.$", "Để mình suy nghĩ thêm nhé.", dst)
                    dst = re.sub(r"^Tôi muốn thay đổi bố cục\.$", "Mình muốn thay đổi bố cục.", dst)
                    dst = re.sub(r"Về phí chuyển nhà của tôi\.\.\.", "Về phí chuyển nhà của mình...", dst)
                    dst = re.sub(r"^Tôi tìm thấy một sinh vật!$", "Mình tìm thấy một sinh vật!", dst)
                    dst = re.sub(r"^Tôi cần tư vấn tại nhà\.$", "Mình cần tư vấn về nhà cửa.", dst)
                    dst = re.sub(r"^Ừ, tôi xong rồi\.$", "Ừ, mình xong rồi.", dst)
                    dst = re.sub(r"^Không, tôi sẽ tiếp tục\.$", "Không, mình sẽ tiếp tục.", dst)
                    dst = re.sub(r"^Tôi đã đọc xong\.$", "Mình đã đọc xong.", dst)
                    dst = re.sub(r"^Theo tôi về khách sạn\.$", "Cùng mình về khách sạn nhé.", dst)
                    dst = re.sub(r"^Tôi đang quay lại\.$", "Mình quay lại đây.", dst)
                    dst = re.sub(r"^Tôi hiểu rồi\.\.\.$", "Mình hiểu rồi...", dst)
                    dst = re.sub(r"^Chúng tôi hãy suy nghĩ lại điều này\.$", "Để mình suy nghĩ lại nhé.", dst)
                    dst = re.sub(r"^Tôi sẽ chọn một cái tên mới\.$", "Mình sẽ chọn tên mới.", dst)
                    dst = re.sub(r"^Tôi thích cái tên đó\.$", "Mình thích cái tên đó.", dst)
                    dst = re.sub(r"^Tôi cần phải quay lại\.$", "Mình phải quay lại rồi.", dst)

                if dst != orig_dst:
                    e["dst"] = dst
                    file_modified = True

            if file_modified:
                stats["files_modified"] += 1
                with open(p, "w", encoding="utf-8") as fp:
                    json.dump(data, fp, ensure_ascii=False, indent=2)

    print(f"\nScan completed:")
    print(f"  Files scanned: {stats['files_scanned']:,}")
    print(f"  Files modified: {stats['files_modified']:,}")
    print(f"  Player monologue entries updated: {stats['player_monologue_fixed']:,}")
    print(f"  Tom Nook persona entries restored: {stats['tom_nook_fixed']:,}")
    print(f"  Thanks/Please options fixed: {stats['thanks_please_fixed']:,}")
    print(f"  Guitar occurrences restored: {stats['guitar_fixed']:,}")
    print(f"  Idioms & expressions fixed: {stats['idioms_fixed']:,}")

def main():
    print("=== Step 1: Restoring Tom Nook Persona in Prologue3 & Garden ===")
    fix_tom_nook_prologue3()
    fix_tom_nook_garden()

    print("\n=== Step 2: Unifying Player Monologue in SYS_Player ===")
    fix_sys_player()

    print("\n=== Step 3: Unifying Creature Catching Monologues ===")
    fix_catching_monologues()

    print("\n=== Step 4: Unifying Interactive Object & Layout Monologues ===")
    fix_talk_ftr_obj_layout()

    print("\n=== Step 5: Unifying Select Talk Dialogue Options ===")
    fix_string_select_talk()

    print("\n=== Step 6: Full Repository Scan for Idioms, Pronouns, and Blunders ===")
    scan_and_fix_all_files()

    print("\n=== All Tasks Completed Successfully! ===")

if __name__ == "__main__":
    main()
