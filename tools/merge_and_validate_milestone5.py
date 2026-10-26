import json
import re

tag_re = re.compile(r"\{TAG:[^}]+\}")

with open("tools/milestone5_targets.json", "r", encoding="utf-8") as f:
    targets = json.load(f)

fixes = {
    6: (
        targets[5]["src"],
        "{TAG:0e0028003700040000cd0000}Chưa từng có sinh vật nào nằm giữa ranh giới\nkỳ dị và dễ thương tài tình như\nloài {TAG:0e000000030002000100}lợn biển{TAG:0e00000003000200ffff} này cả.\n{TAG:0e0028002900040000cd0000}{TAG:0e000000030002000100}Lợn biển{TAG:0e00000003000200ffff} thực chất là một loài {TAG:0e000000030002000100}hải\nsâm{TAG:0e00000003000200ffff} cư trú sâu thẳm dưới\nđáy đại dương.\nDài khoảng bốn inch, {TAG:0e000a0001000000}{TAG:0e0028002200040000cd0000}những sinh vật màu hồng mềm mại\nkỳ quặc này dùng các ống chân và\nxúc tu để bò đi khắp nơi.\n{TAG:0e0028002900040000cd0000}Chúng lùng sục kiếm ăn trong bùn đất,{TAG:0e000a0001000000}\nhút lấy các mảnh vụn hữu cơ từ\nxác động vật phân hủy.\nTuy nhiên, kẻ săn mồi hãy coi chừng{TAG:0e006e0000000000}\n{TAG:0e0028003900040000cd0000}Chú 'lợn con' này chứa độc tố chết người đấy!"
    ),
    7: (
        targets[6]["src"],
        "{TAG:0e000000030002000100}{TAG:0e0028000600040000cd0000}{TAG:0e00000003000200ffff}Loài {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}mực đom đóm{TAG:0e00000003000200ffff} là một loài mực di cư\nnhỏ bé, chiều dài cơ thể hiếm khi\nvượt quá ba inch.\n{TAG:0e0028002500040000cd0000}Tuy thường sinh sống ở những vùng nước\nsâu thẳm,{TAG:0e000a0001000000} nhưng chúng vẫn bơi vào bờ\nđể sinh sản.\n{TAG:0e0028002900040000cd0000}Đúng như cái tên đom đóm của mình, những\nchú mực lấp lánh này phát ra luồng\nánh sáng sinh học màu xanh lam.\n{TAG:0e0028003100040000cd0000}Ánh sáng này có thể dùng để đe dọa\nkẻ thù, {TAG:0e000a0001000000}giao tiếp cùng đồng loại,\nhoặc{TAG:0e000a0001000000} biết đâu đấy,{TAG:0e000a0001000000} là để nhử mồi tới.\n{TAG:0e0028003a00040000cd0000}Thực lòng mà nói,{TAG:0e000a0001000000} khoa học vẫn chưa thể\nchắc chắn vì sao {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}mực đom đóm{TAG:0e00000003000200ffff} lại phát sáng.{TAG:0e000a0002000000}{TAG:0e0028003600040000cd0000}\nChúng ta vẫn hoàn toàn 'mờ mịt trong bóng đêm', đúng như người ta hay ví von."
    ),
    8: (
        targets[7]["src"],
        "{TAG:0e0028000500040000cd0000}Không sao đâu, {TAG:0e006e001f00020000cd}. {TAG:0e000a0002000000}Em đừng để cái đầu nhỏ xinh xắn ấy phải bận tâm suy nghĩ quá nhiều làm gì."
    ),
    9: (
        targets[8]["src"],
        "{TAG:0e0028002200040000cd0000}A lô, a lô!{TAG:0e000a0002000000} {TAG:0e006e000a000000} nghe đây.{TAG:0e000a0002000000}\nCó chuyện gì thế bạn hiền?{TAG:0e000a0003000000} {TAG:0e0028002000040000cd0000}Hửm!{TAG:0e000a0001000000} Cậu muốn tôi\nở chung nhà nghỉ dưỡng với người khác á?{TAG:0e00000004000000}{TAG:0e0028003700040000cd0000}Tôi không hề phản đối ý tưởng đó đâu{TAG:0e006e0000000000}nhưng phải xem đối phương có đồng điệu tâm hồn không đã!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Để tôi ghé qua đó trò chuyện chi tiết hơn nhé."
    ),
    10: (
        targets[9]["src"],
        "{TAG:0e000a000c000000}Tuyệt cú mèo!{TAG:0e00000004000000}Thật sự. Rất. Tuyệt.{TAG:0e00000004000000}Đấy là lời mỉa mai băng giá kiểu người tuyết đấy, phòng khi cậu thắc mắc.\nCậu biết đấy, lúc cái đầu tròn của tôi cứ lăn lông lốc từng vòng, tôi đã linh cảm kết cục sẽ ra nông nỗi này rồi.\nĐáng lẽ tôi đã lên tiếng can ngăn, ngặt nỗi lúc đó tôi đã có miệng đâu. Còn bây giờ á{TAG:0e006e0000000000}\nGiờ tôi chỉ thấy mình quêeee một cục."
    ),
    19: (
        targets[18]["src"],
        "{TAG:0e0028000000040000cd0000}Được chiêm ngưỡng những {TAG:0e000000030002000100}sinh vật biển{TAG:0e00000003000200ffff} tuyệt vời này quả là một niềm vinh hạnh!{TAG:0e000a0002000000} {TAG:0e0028002500040000cd0000}Cũng như mọi loài cá hay côn trùng bạn bắt gặp, tôi sẽ rất hân hạnh được chăm sóc chu đáo cho chúng."
    ),
    38: (
        targets[37]["src"],
        "{TAG:0e0028002500040000cd0000}Tớ không thể tin nổi là cậu đã kỳ công dựng nên cơ ngơi này chỉ dành riêng cho tớ!{TAG:0e000a0002000000} {TAG:0e0028003500040000cd0000}Từng thớ cơ bắp từ đầu đến chân tớ đang cuồn cuộn gồng lên để thể hiện lòng biết ơn chân thành nhất đấy!"
    ),
    39: (
        targets[38]["src"],
        "{TAG:0e000a000c000000}{TAG:0e000a000a000000}{TAG:0e0028000400040000cd0000}{TAG:0e000a0002000000}{TAG:0e00000002000200c800}Thật kỳ vĩ!{TAG:0e000000020002006400}{TAG:0e00000004000000}{TAG:0e000a0009000000}{TAG:0e0028001500040000cd0000}Được ngắm nhìn những chú đom đóm khiêu vũ trong màn đêm mịt mù, những đốm sáng lập lòe bừng lên lung linh{TAG:0e006e0000000000}{TAG:0e000a0001000000}\nCảnh tượng ấy cứ ngỡ như một giấc mơ hư ảo, phải không nhóc?"
    ),
    59: (
        targets[58]["src"],
        "{TAG:0e0028002000040000cd0000}Này nhóc, {TAG:0e006e0003000000}!{TAG:0e000a0002000000}\n{TAG:0e0028003b00040000cd0000}Trời tối om thế này nhớ đi đứng cho cẩn thận đấy nhé!{TAG:0e000a000f0002000001}"
    ),
    80: (
        targets[79]["src"],
        "{TAG:0e0028000800040000cd0000}Hãy hết sức cảnh giác với loài {TAG:0e000000030002000100}{TAG:0e00320000000400000103cd}bọ hung ba sừng Atlas{TAG:0e00000003000200ffff}!{TAG:0e000a00000002002800} Tôi xin thưa với bạn rằng,{TAG:0e0028000b00040000cd0000}\nloài bọ cánh cứng này khét tiếng bởi\ntính khí vô cùng hung bạo!\n{TAG:0e0028002900040000cd0000}Những con đực dùng ba chiếc sừng đồ sộ\ntrên đầu để húc nhau quyết liệt nhằm\ntranh giành địa vị thống trị.\n{TAG:0e0028001300040000cd0000}Nhưng chính ấu trùng con của chúng mới\nthực sự làm tôi toát cả mồ hôi hột.{TAG:0e00000004000000}{TAG:0e0028000000040000cd0000}Bạn thấy đấy, {TAG:0e000a00000002000d00}ấu trùng của chúng to lớn một cách kinh dị\nvà tệ hại nhất là{TAG:0e006e0000000000}{TAG:0e000a00000002000d00}{TAG:0e0028001a00040000cd0000}chúng biết cắn người!{TAG:0e000a00000002002800}\n{TAG:0e0028001300040000cd0000}{TAG:0e000000020002004b00}Quả đúng là nỗi ám ảnh kinh hoàng nhất trần đời.{TAG:0e000000020002006400}"
    )
}

import sys
sys.path.append("tools")
import build_milestone5_part1 as p1
import build_milestone5_part2 as p2
import build_milestone5_part3 as p3
import build_milestone5_part4 as p4

# Direct index mappings
p1.tests[5] = fixes[6]
p1.tests[6] = fixes[7]
p1.tests[7] = fixes[8]
p1.tests[8] = fixes[9]
p1.tests[9] = fixes[10]
p1.tests[18] = fixes[19]

p2.tests[12] = fixes[38]
p2.tests[13] = fixes[39]

p3.tests[8] = fixes[59]

p4.tests[4] = fixes[80]

all_tests = []
all_tests.extend(p1.tests)
all_tests.extend(p2.tests)
all_tests.extend(p3.tests)
all_tests.extend(p4.tests)

assert len(all_tests) == 100, f"Expected 100 tests, got {len(all_tests)}"
assert len(targets) == 100, f"Expected 100 targets, got {len(targets)}"

remediations = {}
for i, (src, dst) in enumerate(all_tests):
    t = targets[i]
    src_tags = tag_re.findall(src)
    dst_tags = tag_re.findall(dst)
    raw_tags = tag_re.findall(t["src"])
    
    assert src_tags == dst_tags, f"Test tags mismatch at #{i+1}"
    assert raw_tags == dst_tags, f"Raw tags mismatch at #{i+1}"
    
    fpath = t["file"]
    lbl = t["label"]
    key = f"{fpath}:{lbl}"
    remediations[key] = {
        "file": fpath,
        "label": lbl,
        "category": t.get("category", ""),
        "old_src": t["src"],
        "old_dst": t["dst"],
        "new_text": dst
    }

print(f"Successfully validated all {len(remediations)} remediations against raw targets 100%!")

with open("tools/milestone_round5_remediations_clean.json", "w", encoding="utf-8") as f:
    json.dump(remediations, f, ensure_ascii=False, indent=2)

print("Saved tools/milestone_round5_remediations_clean.json successfully!")
