#!/usr/bin/env python3
import json
import re
import os

TAG_REGEX = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

def get_tags(text):
    return TAG_REGEX.findall(text)

def safe_update_entry(filepath, label, new_dst):
    full_path = os.path.join('/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated', filepath)
    if not os.path.exists(full_path):
        print(f"File not found: {full_path}")
        return False
        
    with open(full_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
        
    found = False
    for entry in data.get('entries', []):
        if entry.get('label') == label:
            orig = entry.get('dst', '')
            orig_tags = get_tags(orig)
            new_tags = get_tags(new_dst)
            
            if orig_tags != new_tags:
                print(f"TAG MISMATCH in {filepath}::{label}!")
                print(f"  Old tags ({len(orig_tags)}): {orig_tags}")
                print(f"  New tags ({len(new_tags)}): {new_tags}")
                return False
                
            entry['dst'] = new_dst
            found = True
            break
            
    if found:
        with open(full_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        print(f"Successfully updated {filepath}::{label}")
        return True
    else:
        print(f"Label not found: {label} in {filepath}")
        return False

# 1. Able Sisters (SP_hgs, SP_hgc)
HGS_061 = 'Và trước đó một thời gian, {TAG:0e000000030002000300}{TAG:0e0014000200020008cd}chị Label {TAG:0e0014000200020004cd}{TAG:0e00000003000200ffff}đang theo học nghề cùng một nhà thiết kế nổi tiếng! {TAG:0e00000004000000}{TAG:0e0028000d00040000cd0000}Đã lâu lắm rồi ba chị em\ntụi em chưa cùng chung sống dưới một mái nhà {TAG:0e006e0000000000}{TAG:0e000a0003000000}{TAG:0e0028000200040000cd0000}nhưng khoảng thời gian ấy\nthực sự rất ấm áp và tuyệt vời!'
HGS_066 = '{TAG:0e000000030002000300}{TAG:0e0028002500040000cd0000}Chị Label {TAG:0e00000003000200ffff}thỉnh thoảng vẫn ghé qua tiệm, {TAG:0e000a0002000000}dù bận rộn đến mấy. {TAG:0e000a00000002002800}{TAG:0e0028000600040000cd0000}Chắc là em\nhơi lo lắng thái quá cho chị ấy {TAG:0e006e0000000000}{TAG:0e0028000400040000cd0000}Em chỉ nghĩ trách nhiệm của em là\nphải đảm bảo chị ấy luôn có một mái ấm\nđể trở về.'
HGS_152 = '{TAG:0e000000030002000300}{TAG:0e0028000600040000cd0000}Chị Label {TAG:0e00000003000200ffff}kể với em là mình đã giúp đỡ\nchị ấy rất nhiều, {TAG:0e000a0002000000}làm người mẫu phối đồ các kiểu nữa. {TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Những việc mình làm thực sự vô cùng quý giá\nđối với gia đình nhỏ của ba chị em tụi em. {TAG:0e000a0002000000}{TAG:0e0028000300040000cd0000}Cảm ơn\nmình nhiều lắm nhé, {TAG:0e006e0001000000}.'
HGC_048 = '{TAG:0e0028002200040000cd0000}{TAG:0e006e0000000000}{TAG:0e00320003000000}{TAG:0e00320002000000}{TAG:0e007d00040002000000},\ncậu thấy thế nào? {TAG:0e000a0002000000}Tôi hy vọng cậu thích phong cách này. {TAG:0e000a00000002000d00}{TAG:0e0028000600040000cd0000}Đó là một thiết kế từ thương hiệu thời trang của tôi đấy.\n {TAG:0e0028003700040000cd0000}Ý tôi là, {TAG:0e000a00000002000d00}thương hiệu của tôi còn mới nên chưa được\nnhiều người biết tới. {TAG:0e000a0002000000}Nó có tên là {TAG:0e000a00000002000d00}{TAG:0e0028000600040000cd0000}{TAG:0e000000030002000100}Labelle{TAG:0e00000003000200ffff}. {TAG:0e00000004000000}{TAG:0e0028002500040000cd0000}Tôi từng dùng nghệ danh đó khi\nlần đầu tiên bước chân vào nghề thiết kế. {TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Nhưng dạo này tôi đã dùng lại\ntên thật của mình—{TAG:0e000000030002000300}{TAG:0e000a00000002000d00}{TAG:0e000a00000002000d00}Label{TAG:0e00000003000200ffff}—{TAG:0e000a00000002000d00}còn cái tên {TAG:0e000000030002000300}{TAG:0e000000030002000100}Labelle{TAG:0e000000030002000300}\n{TAG:0e00000003000200ffff}thì vẫn tiếp tục sống trong, ừm{TAG:0e006e0000000000}{TAG:0e000a00000002000d00}{TAG:0e0028000200040000cd0000}nhãn hiệu thời trang của tôi.\n {TAG:0e0028003200040000cd0000}Ồ. {TAG:0e000a00000002000d00}Tôi hy vọng nghe không quá rối rắm.'

# 2. Gullivarrr (SP_gulB::068)
GUL_068 = '{TAG:0e0028001a00040000cd0000}Ôi! {TAG:0e000a0001000000}Những người bạn mới! {TAG:0e000a00000002002800}{TAG:0e0028003700040000cd0000}Đừng lan truyền\ntin đồn về cái phao bơi cùi bắp của tớ\nliên quan đến bơi lội, cậu hiểu không? {TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Ngoài ra, các cậu nên dẫn dắt\nphi hành đoàn của cậu quẩy cho đã đời đi, {TAG:0e000a0001000000}{TAG:0e0028002700040000cd0000}chứ đừng đứng buôn dưa lê mãi\nvới lão già {TAG:0e000000030002000300}Gullivarrr{TAG:0e00000003000200ffff} này! {TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Dù sao thì {TAG:0e0028001400040000cd0000}tớ chắc chắn cũng đâu có đi đâu\nđược nữa đâu! {TAG:0e000a0002000000}HÁ HÁ! {TAG:0e000a0003000000}{TAG:0e0028000e00040000cd0000}Hây da{TAG:0e006e0000000000}'

# 3. Kapp'n (SP_kpp::005, SP_kpm::004, SP_kpm_Spot_WherearenGarden::008, SP_kpp_Song_Return3::001_02)
KPP_005 = '{TAG:0e0028002000040000cd0000}Chà chà, rung chuyển cả mạn thuyền rồi đấy nhé.{TAG:0e0028000000040000cd0000} Khi nào cháu đổi ý thì cứ quay lại bảo chú một tiếng nhé.'
KPM_004 = '{TAG:0e0028002000040000cd0000}Dô ta! {TAG:0e000a00000002002800}{TAG:0e0028000000040000cd0000}Thế thì, {TAG:0e000a0001000000}cho bác hay {TAG:0e0028002400040000cd0000}nếu cháu có đổi ý nhé.'
KPM_008 = '{TAG:0e0028000500040000cd0000}Được thôi {TAG:0e006e0000000000}{TAG:0e000a00000002003200}{TAG:0e0028000000040000cd0000}Cứ ới bác một tiếng nếu cháu {TAG:0e0028002400040000cd0000}đổi ý nhé.'
KPP_SONG = '{TAG:0e000000020002004b00}{TAG:0e0064000c000000}Chú {TAG:0e0064000c000000}ngủ {TAG:0e0064000c000000}ngon {TAG:0e0064000c000000}hơn {TAG:0e0064000c000000}nhiều {TAG:0e0064000c000000}khi {TAG:0e0064000c000000}cả {TAG:0e0064000c000000}nhà {TAG:0e0064000c000000}đều {TAG:0e0064000c000000}ở {TAG:0e0064000c000000}nhà.\n {TAG:0e0064000c000000}Có {TAG:0e0064000c000000}mọi {TAG:0e0064000c000000}người {TAG:0e0064000c000000}bên {TAG:0e0064000c000000}cạnh {TAG:0e0064000c000000}lòng {TAG:0e0064000c000000}chú {TAG:0e0064000c000000}mới {TAG:0e0064000c000000}thấy {TAG:0e0064000c000000}thảnh thơi,\n {TAG:0e0064000c000000}thấy {TAG:0e0064000c000000}lòng {TAG:0e0064000c000000}thực {TAG:0e0064000c000000}thảnh {TAG:0e0064000c000000}thơi. {TAG:0e000000020002006400}'

# 4. Cyrus & Reese (SP_alw_GEvent_JuneBride::082)
ALW_082 = '{TAG:0e0028003200040000cd0000}Hôm nay chúng mình lại được cùng nhau kỷ niệm tình yêu son sắt mà {TAG:0e000000030002000300}chàng Cy{TAG:0e00000003000200ffff} và em luôn dành trọn cho nhau! {TAG:0e00000004000000}{TAG:0e0028002900040000cd0000}Giá mà lần đầu tiên mọi người cũng có thể cùng chung vui, nhưng em phải công nhận là {TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028000300040000cd0000}buổi lễ hôm nay cũng tuyệt vời không kém chút nào! {TAG:0e00000004000000}{TAG:0e0028000400040000cd0000}Em cảm thấy vô cùng hạnh phúc khi tất cả mọi người có mặt trong khung cảnh lộng lẫy do chính tay {TAG:0e006e0001000000} trang trí. {TAG:0e00000004000000}{TAG:0e0028001000040000cd0000}Ôi, em phải dừng lại thôi kẻo xúc động khóc nhè mất. {TAG:0e000a0004000000}{TAG:0e0028001500040000cd0000}Nào mọi người ơi, hãy bung xõa hết mình và vui chơi thật đã nhé!'

# 5. Pascal (SP_seo_word::003, 281, 285, 288, 290)
SEO_003 = '{TAG:0e000000030002000100}Người ta hay bảo "nhắm đến đích lớn" với lại\n"chơi hết mình tới bến," nhưng mà, {TAG:0e000a0002000000}nghĩ xem, {TAG:0e000a0002000000}ngộ nhỡ cậu đâu có chơi bóng chày thì tính sao?{TAG:0e00000003000200ffff}'
SEO_281 = '{TAG:0e000000030002000100}Mọi người hay hỏi đạo đức và luân lý\nkhác nhau ở chỗ nào.{TAG:0e000a0002000000} Thì cũng chỉ\nkhác nhau có vài con chữ thôi mà, mannn!{TAG:0e00000003000200ffff}'
SEO_285 = '{TAG:0e000000030002000100}Đôi khi tôi mơ về việc tổ chức một bữa tiệc\nquẩy tưng bừng nhất trần đời, mannn.{TAG:0e000a0002000000}\nNgười ta sẽ gọi nó là Bữa Tiệc Siêu Cuồng của Pascal.{TAG:0e00000003000200ffff}'
SEO_288 = '{TAG:0e000000030002000100}Cậu. {TAG:0e000a0001000000}Tôi. {TAG:0e000a0001000000}Tất cả mọi người. {TAG:0e000a0001000000}Ai trong chúng ta cũng đều có\nnỗi niềm riêng.{TAG:0e000a0002000000} Nhưng mà, bồ tèo à, {TAG:0e000a0001000000}thật nhẹ lòng\nkhi biết rằng chúng ta đều có chung điều đó.{TAG:0e00000003000200ffff}'
SEO_290 = '{TAG:0e000000030002000100}{TAG:0e000a000c000000}Cú tiếp nước bằng bụng thực ra chỉ là một cú nhảy thiên nga\nđang trong quá trình thử nghiệm thôi mà.{TAG:0e00000003000200ffff}'

# 6. Blathers (SP_owl_Comment_DiveFish::DiveFish_07203)
OWL_VAMPIRE = '{TAG:0e0028000f00040000cd0000}Hãy coi chừng {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}mực ma cà rồng{TAG:0e00000003000200ffff}, tôi nói trước đấy! {TAG:0e000a0002000000}Quái vật tám xúc tu nơi biển sâu này\nchực chờ hút máu bạn đấy!\n {TAG:0e0028001400040000cd0000}Hô hô, {TAG:0e000a0001000000}ha ha! {TAG:0e000a0002000000}Tôi chỉ đùa chút thôi! {TAG:0e00000004000000}{TAG:0e0028003900040000cd0000}Khụ! {TAG:0e000a00000002002800}{TAG:0e0028002900040000cd0000}Mực ma cà rồng {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}{TAG:0e00000003000200ffff}thực chất sinh sống ở những vùng biển sâu thẳm,\nnơi hầu như chẳng có chút ánh sáng nào lọt tới.\n {TAG:0e0028003a00040000cd0000}Dù trông như thể nó có thể ngoạm vào cổ bạn đến nơi, {TAG:0e006e0000000000}{TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000}thực ra nó chỉ nhấm nháp chút\nsinh vật phù du và xác tảo mà thôi.\n {TAG:0e0028000300040000cd0000}Xét theo mọi khía cạnh, {TAG:0e000a0001000000}loài mực ma cà rồng {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}{TAG:0e00000003000200ffff}vô cùng hiền lành, chỉ biết phun chất nhầy\nphát quang sinh học vào kẻ thù để tự vệ.\nVậy {TAG:0e0028002600040000cd0000}sao nó lại mang cái tên khoa học rùng rợn\nlà "Vampyroteuthis infernalis"? {TAG:0e000a00000002002800}{TAG:0e0028003900040000cd0000}{TAG:0e000000020002004b00}Tên đó có nghĩa là "mực ma cà rồng đến từ địa ngục" đấy bạn ạ. {TAG:0e000000020002006400}{TAG:0e0028000b00040000cd0000}Mọi chuyện bắt nguồn từ "chiếc áo choàng" của nó. {TAG:0e000a00000002002800}{TAG:0e0028001300040000cd0000}Các xúc tu của nó nối với nhau bằng lớp màng đỏ thẫm như nhung\nvà viền đầy gai nhọn tựa răng nanh!\nNói một cách ngắn gọn, {TAG:0e000a0002000000}{TAG:0e0028001200040000cd0000}loài mực hiền lành này trông\nchẳng khác nào một con ma cà rồng\nđang bơi lội dưới nước vậy.'

UPDATES = [
    ("TalkSNpc_USen/hgs/SP_hgs.msbt.json", "061", HGS_061),
    ("TalkSNpc_USen/hgs/SP_hgs.msbt.json", "066", HGS_066),
    ("TalkSNpc_USen/hgs/SP_hgs.msbt.json", "152", HGS_152),
    ("TalkSNpc_USen/hgc/SP_hgc.msbt.json", "048", HGC_048),
    ("TalkSNpc_USen/gul/SP_gulB.msbt.json", "068", GUL_068),
    ("TalkSNpc_USen/kpp/SP_kpp.msbt.json", "005", KPP_005),
    ("TalkSNpc_USen/kpm/SP_kpm.msbt.json", "004", KPM_004),
    ("TalkSNpc_USen/kpm/SP_kpm_Spot_WherearenGarden.msbt.json", "008", KPM_008),
    ("TalkSNpc_USen/kpp/Song/SP_kpp_Song_Return3.msbt.json", "001_02", KPP_SONG),
    ("TalkSNpc_USen/alw/GEvent/SP_alw_GEvent_JuneBride.msbt.json", "082", ALW_082),
    ("TalkSNpc_USen/seo/SP_seo_word.msbt.json", "003", SEO_003),
    ("TalkSNpc_USen/seo/SP_seo_word.msbt.json", "281", SEO_281),
    ("TalkSNpc_USen/seo/SP_seo_word.msbt.json", "285", SEO_285),
    ("TalkSNpc_USen/seo/SP_seo_word.msbt.json", "288", SEO_288),
    ("TalkSNpc_USen/seo/SP_seo_word.msbt.json", "290", SEO_290),
    ("TalkSNpc_USen/owl/SP_owl_Comment_DiveFish.msbt.json", "DiveFish_07203", OWL_VAMPIRE),
]

succ = 0
for fp, lbl, text in UPDATES:
    if safe_update_entry(fp, lbl, text):
        succ += 1

print(f"\nModule 1 Special NPCs: {succ}/{len(UPDATES)} succeeded.")
