import json
import os
import re

tag_regex = re.compile(r'\{TAG:[0-9a-fA-F]+\}')

def get_raw_src(frel, lbl):
    rpath = os.path.join('raw', frel)
    if not os.path.exists(rpath):
        return None
    with open(rpath, 'r', encoding='utf-8') as rf:
        d = json.load(rf)
    for e in d['entries']:
        if e['label'] == lbl:
            return e['src']
    return None

fixes = {
    # B2_Ha
    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitP_Begin.msbt.json", "007"):
        "{TAG:0e0028001500040000cd0000}Được luôn!{TAG:0e000a00000002003200} Thế là{TAG:0e006e0000000000}đi ngay bây giờ luôn hả?",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitP_Begin.msbt.json", "008"):
        "{TAG:0e0028001b00040000cd0000}Thật á?{TAG:0e000a0002000000} Tuyệt. {TAG:0e000a0002000000}Thế thì, {TAG:0e000a0002000000}{TAG:0e0028002600040000cd0000}khi nào tụi mình mới bắt đầu việc này đây, {TAG:0e006e0005000000}?",

    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeD_RumorOP_Action.msbt.json", "026"):
        "{TAG:0e0028003100040000cd0000}Bạn qua thư của tôi trên đảo {TAG:0e0073000500020000cd} suốt ngày\ntấm tắc khen ngợi cơ xô lưng đỉnh cao của\n{TAG:0e0073000000020000cd}. {TAG:0e000a0002000000}LÚC. {TAG:0e000a0002000000}NÀO. {TAG:0e000a0002000000}CŨNG. KHEN.{TAG:0e00000004000000}{TAG:0e0028000b00040000cd0000}Giờ tôi mới biết {TAG:0e0073000000020000cd}\nđã ghé thăm đảo {TAG:0e006e0008000000} vài ngày trước{TAG:0e006e0000000000}{TAG:0e000a00000002002800}\n{TAG:0e0028002700040000cd0000}nhưng tôi lại bỏ lỡ mất!{TAG:0e00000004000000}{TAG:0e0028000e00040000cd0000}Tôi thực sự rất muốn trao đổi vài mẹo tập cơ xô với người ta cơ mà, {TAG:0e006e0005000000}{TAG:0e006e0000000000}",

    ("TalkNNpc_USen/B2_Ha/Free/HA_FreeH_Progress.msbt.json", "003"):
        "{TAG:0e0028001b00040000cd0000}{TAG:0e000a0002000000}Ồ! {TAG:0e000a0002000000}Nhà cậu trông cơ bắp cuồn cuộn hẳn lên rồi nè! {TAG:0e000a0002000000}Kiểu như,\n{TAG:0e000a0002000000}vừa nâng cả quả đồi vừa tu ừng ực bình protein lắc bên bờ sông vậy á.{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Trông nó đô con GẦN BẰNG cậu luôn rồi đấy!{TAG:0e000a00000002002800}\n{TAG:0e0028003600040000cd0000}Nhà mà đô thì chủ cũng phải đô con, đúng không nào bồ tèo, {TAG:0e006e0005000000}?",

    ("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_ChristmasEve.msbt.json", "002_01"):
        "{TAG:0e0028000700040000cd0000}Chúc mừng Ngày Lễ Đồ Chơi nhé!{TAG:0e000a0002000000} Đã sẵn sàng gồng bắp tay\nxé tung mấy hộp quà chưa nào?{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Nhắc đến quà tặng{TAG:0e006e0000000000}{TAG:0e000a0001000000} {TAG:0e0028002600040000cd0000}Cậu đã gặp chú tuần lộc\n{TAG:0e000000030002000300}Jingle{TAG:0e00000003000200ffff} chưa?{TAG:0e000a0002000000} Cậu ấy là một trong những bạn cùng tập thể hình của ông già Noel đấy.{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}Ngầu ghê chưa?",

    ("TalkNNpc_USen/B2_Ha/GEvent/HA_GEvent_ChristmasEve.msbt.json", "005_03"):
        "{TAG:0e0028002900040000cd0000}Tôi vừa chạy bộ thêm mấy vòng quanh đảo để trở thành người đầu tiên nhìn thấy cỗ xe trượt tuyết của ông già Noel đấy, {TAG:0e006e0006000000}.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Nhân tiện,{TAG:0e000a0001000000} {TAG:0e0028002600040000cd0000}cậu đã gặp tuần lộc {TAG:0e000000030002000300}Jingle{TAG:0e00000003000200ffff}\nchưa?{TAG:0e000a0002000000} Cậu ấy là một trong những bạn tập thể hình của ông già Noel đấy.{TAG:0e000a0002000000} {TAG:0e0028002400040000cd0000}Quá đỉnh luôn nhỉ?",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Home.msbt.json", "201"):
        "{TAG:0e0028001b00040000cd0000}Ồ! {TAG:0e000a0002000000}Cơ bắp não bộ của tôi vừa hoạt động rồi nè.{TAG:0e000a00000002002800}\n{TAG:0e0028001500040000cd0000}Tụi mình phải làm một ván game so tài mới được!",

    ("TalkNNpc_USen/B2_Ha/Quest/HA_Quest_VisitN_Trade.msbt.json", "005"):
        "{TAG:0e0028002500040000cd0000}Tôi đang định bán bớt vài món đồ đây, nếu\ncậu có hứng thú.{TAG:0e000a00000002002800}{TAG:0e0028001200040000cd0000} Dĩ nhiên là không phải tất cả đâu nhé.{TAG:0e000a0002000000} Tôi còn phải giữ đồ để nâng tạ chứ!{TAG:0e00000004000000}{TAG:0e0028000200040000cd0000}Cứ nói cho tôi biết nếu có món nào cậu muốn mua nhé, được chứ?",

    # B3_Ko
    ("TalkNNpc_USen/B3_Ko/Approach/KO_ApproachC_Sell.msbt.json", "402"):
        "{TAG:0e0028000200040000cd0000}Phù! {TAG:0e000a0001000000}Cháu thực sự giúp đỡ bác\nmột phen trông thấy đấy, nhóc con. {TAG:0e000a0001000000}{TAG:0e00320003000000}{TAG:0e006e0005000000}!",

    ("TalkNNpc_USen/B3_Ko/Conv/KO_Conv_BO.msbt.json", "109"):
        "{TAG:0e0028003600040000cd0000}Nếu có ai đó bất thình lình nhảy xổ ra trước mặt cháu,{TAG:0e000a0002000000}\ncháu có thể hét toáng lên,{TAG:0e000a0002000000} {TAG:0e0028003b00040000cd0000}{TAG:0e0028001b00040003cd0000}\"Ối giời đất ơi,{TAG:0e000a0002000000}\nlàm người ta giật bắn cả mình!\"",

    ("TalkNNpc_USen/B3_Ko/Conv/KO_Conv_BO.msbt.json", "110"):
        "{TAG:0e0028001300040000cd0000}Được rồi,{TAG:0e000a0002000000} ừm{TAG:0e000a0001000000}{TAG:0e006e0000000000} {TAG:0e0028003900040000cd0000}Ối giời đất ơi,{TAG:0e000a0002000000} làm người ta\ngiật bắn cả mình,{TAG:0e000a0002000000} nhóc con!{TAG:0e0028000b00040002cd0000}{TAG:0e000a0003000000} {TAG:0e0028002400040000cd0000}Kiểu thế hả bác?",

    ("TalkNNpc_USen/B3_Ko/OneRoom/KO_Facility_Hospital.msbt.json", "302_03"):
        "{TAG:0e001400020002000ecd}{TAG:0e0028000800040000cd0000}Được rồi, bác sĩ, cứ nói thẳng cho bác biết đi.{TAG:0e000a0002000000}\nĐừng giấu giếm gì cả.{TAG:0e000a0002000000} Cứ cho bác biết hết mọi sự thật trần trụi đi.{TAG:0e00000004000000}{TAG:0e0028002600040000cd0000}{TAG:0e000a0002000000}Cuốn tiểu thuyết Mưu Kế {TAG:0e00320004000000}{TAG:0e0087000500020000cd}\nkết thúc thế nào vậy?{TAG:0e000a00000002002800} {TAG:0e0028000f00040000cd0000}Bác mua một cuốn sách cũ, ai dè nó bị rách mất tiêu chương cuối rồi!{TAG:0e0028000100040000cd0000}",

    ("TalkNNpc_USen/B3_Ko/React/KO_React_EarlyLate.msbt.json", "002_02"):
        "{TAG:0e0028000500040000cd0000}Bác không phải đi chơi về muộn đâu nhé. Bác chỉ dậy từ sáng sớm tinh mơ thôi. Chào buổi sáng!{TAG:0e000a00000002002800} {TAG:0e0028001400040000cd0000}Khà khà khà!"
}

applied = 0
for (frel, lbl), new_dst in fixes.items():
    raw_src = get_raw_src(frel, lbl)
    if raw_src:
        raw_tags = tag_regex.findall(raw_src)
        new_tags = tag_regex.findall(new_dst)
        if raw_tags != new_tags:
            print(f"TAG MISMATCH in {frel}:{lbl}!")
            print("  RAW:", raw_tags)
            print("  NEW:", new_tags)
            continue
    
    fpath = os.path.join('translated', frel)
    with open(fpath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    for e in data['entries']:
        if e['label'] == lbl:
            e['dst'] = new_dst
            applied += 1
            break
    with open(fpath, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Successfully applied {applied} / {len(fixes)} remaining HA and KO items!")
