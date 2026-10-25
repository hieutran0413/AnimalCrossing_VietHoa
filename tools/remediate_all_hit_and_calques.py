import json
import glob
import re
import os

all_files = glob.glob('translated/**/*.json', recursive=True)

# Define exact contextual replacement patterns
rules = [
    # 1. "Hit the road" (đánh đường -> lên đường / xin phép về trước)
    (r'Có lẽ tôi nên đánh\s*đường,', 'Có lẽ tôi nên xin phép về trước đây,'),
    (r'có lẽ tôi nên đánh\s*đường,', 'có lẽ tôi nên xin phép về trước đây,'),
    
    # 2. "Hit the shops" (đánh nhau hôm nọ đi mua -> hôm nọ cùng nhau đi lượn phố mua sắm)
    (r'đánh nhau\s*hôm nọ đi mua,', 'hôm nọ rủ nhau đi lượn phố mua sắm, siêu vui luôn,'),
    
    # 3. "Hit up SlapClobCon" (để đánh nhau SlapClobCon -> để đi quẩy lễ hội SlapClobCon)
    (r'chuyến đi để đánh nhau\s*(\{TAG:[^}]+\})SlapClobCon', r'chuyến đi để quẩy tung nóc \1SlapClobCon'),
    
    # 4. "Hit it off" (Đánh nhau rồi, Cậu được mời -> Vừa gặp đã hợp cạ ngay, tớ được mời)
    (r'Đánh nhau rồi,\s*Cậu được mời chuyển đi', 'Tụi tớ vừa gặp đã hợp cạ ngay, tớ được mời chuyển đến'),
    (r'Đánh nhau rồi,\s*cháu được mời chuyển đi', 'Hai bác cháu vừa gặp đã hợp cạ ngay, cháu được mời chuyển đến'),
    
    # 5. "Hit me up" (Hãy đánh tớ/tôi -> Hú tớ/tôi một tiếng nhé / Có gì nhắn tớ/tôi nhé)
    (r'Hãy đánh tớ khi cậu có thời gian!', 'Rảnh rỗi thì nhớ hú tớ một tiếng nhé!'),
    (r'Hãy đánh tớ khi cậu có chỗ nhé,\s*\'K\?', 'Khi nào dọn trống túi đồ thì quay lại tìm tớ nhé, chịu không?'),
    (r'hãy đánh\s*tôi sẽ đứng dậy nếu bạn đổi ý\.', 'cứ hú tôi một tiếng nếu bạn đổi ý nhé.'),
    (r'hãy đánh tôi nếu\s*bạn thay đổi ý định\.', 'cứ hú tôi một tiếng nếu bạn đổi ý nhé.'),
    (r'Hãy đánh tôi nếu\s*có điều gì tôi có thể giúp', 'Cứ ới tôi một tiếng nếu có gì tôi có thể giúp'),
    (r'Hãy đánh tớ một lần tớ cảm thấy nhiều hơn\s*tuyệt vời,\s*\'K\?', 'Đợi lúc nào tớ khỏe khoắn lộng lẫy trở lại thì hãy qua tìm tớ buôn chuyện nhé, chịu không?'),
    
    # 6. "Hit me with..." (Hãy đánh tớ/tôi bằng... -> Kể/Cho tớ/tôi nghe... nào)
    (r'Hãy đánh tớ bằng cái tên mới!', 'Cho tớ nghe cái tên mới toanh đi nào!'),
    (r'đánh tôi đi\s*tên mới!', 'cho tôi nghe cái tên mới nào!'),
    (r'đã đánh tớ\s*chủ đề mới đáng kinh ngạc đó!', 'cho tớ biết chủ đề mới đỉnh chóp đó đi nào!'),
    (r'Hãy đánh tớ bằng những điều cậu thích,\s*không thích', 'Hãy kể cho tớ nghe mọi sở thích và những điều cậu ghét đi,'),
    (r'Đánh tớ bằng tin đồn\.', 'Mau kể tớ nghe tin sốt dẻo nào.'),
    (r'đánh tôi đi\s*tên mới whiz-bang\.', 'cho tôi nghe cái tên mới toanh siêu ngầu nào.'),
    (r'hãy đánh tôi bằng vết cắt sâu đó\.', 'hãy cho tôi nghe bản nhạc ruột của bạn nào.'),
    (r'Được rồi, đánh tớ đi!', 'Được rồi, nói tớ nghe xem nào!'),
    (r'Được rồi, đánh tôi!', 'Được rồi, nói tôi nghe xem nào!'),
    
    # 7. "Hit me like a fancy yacht" (Gulliver)
    (r'Hãy đánh tớ đi\s*một chiếc du thuyền ưa thích đang chạy với tốc độ 40 hải lý\.\s*(\{TAG:[^}]+\})Tớ không xấu hổ mà nói,\s*(\{TAG:[^}]+\})Tớ đậu rồi\s*ra ngay!',
     r'Cơn buồn ngủ ập đến nhanh như một chiếc du thuyền xịn xò lướt 40 hải lý vậy. \1Tớ chẳng ngại thừa nhận đâu, \2tớ ngất lịm đi luôn!'),

    # 8. "Take it easy" (lấy nó dễ dàng -> nghỉ ngơi thong thả / tĩnh dưỡng)
    (r'Tôi sẽ lấy nó\s*dễ dàng ở đây', 'Tôi sẽ thong thả nghỉ ngơi ở đây'),
    (r'bác sẽ yêu cầu cháu lấy nó\s*dễ dàng trong khoảng một ngày,', 'bác khuyên cháu nên nghỉ ngơi thong thả một hai hôm,'),
    (r'Tớ nghĩ tớ sẽ lấy nó\s*dễ dàng trong thời gian còn lại trong ngày\.', 'Tớ nghĩ tớ sẽ nghỉ ngơi dưỡng sức hết ngày hôm nay.'),

    # 9. "Take a look" (lấy một cái nhìn / mất một cái nhìn -> xem qua thử / ngắm nhìn)
    (r'Lấy\s*một cái nhìn cho chính mình!', 'Tự chú em ghé mắt thẩm định thử đi!'),
    (r'hãy yêu thương và nhận lấy\s*một cái nhìn vào bên trong cho tôi\.', 'cháu ngoan ngó vào bên trong xem thử giúp bà với.'),
    (r'lấy\s*một cái nhìn (\{TAG:[^}]+\}) Tuyệt vời!', r'xem qua chút nào \1 Tuyệt vời!'),
    (r'lấy\s*một cái nhìn tốt hơn', 'quan sát kỹ hơn'),
    (r'lấy một cái\s*nhìn vào những thứ', 'ngó qua các món đồ'),
    (r'lấy\s*một cái nhìn lén lút', 'nghía trộm một chút'),

    # 10. "Have a look" (có một cái nhìn -> ngắm nghía / xem qua)
    (r'Bạn phải có một cái nhìn tốt\s*tại bộ sưu tập giày của họ nữa!', 'Cưng còn phải nghía kỹ cả bộ sưu tập giày của người ta nữa chứ!'),
    (r'chiếc ô này\s*có một cái nhìn cổ điển thực sự với nó!', 'chiếc ô này mang phong cách cổ điển đỉnh thật đấy!'),
    (r'Tớ đã có một cái nhìn đơn giản với\s*(\{TAG:[^}]+\}) này!', r'Hôm nay tớ đổi sang phong cách giản dị với \1 này đấy!'),
    (r'có một cái nhìn vào cuốn sách', 'ngắm nhìn cuốn sách'),

    # 11. "Give it a look" (Blathers)
    (r'Nhưng hãy để tôi đưa nó cho\s*một cái nhìn bất cứ lúc nào\.', 'Nhưng khi nào muốn, bạn cứ mang đến cho tôi thẩm định nhé.'),

    # 12. "On top of that" (trên đầu của nó -> chưa hết đâu nhé)
    (r'sử dụng một chiếc cốc hút trên đầu của nó\.', 'nhờ vào giác hút ở trên đầu.'),

    # 13. "How does [price] sound?" (phát ra âm thanh như thế nào -> nghe có ổn không / thế nào)
    (r'(\{TAG:[^}]+\}) phát ra âm thanh như thế nào\?', r'\1 nghe có ổn không cậu?'),

    # 14. "Work out" (làm việc ra ngoài -> tập thể hình / tập gym / rèn luyện cơ bắp)
    (r'không phải vì tớ\s*vừa mới làm việc ra\.', 'không phải vì tớ vừa mới tập thể hình đâu nhé.'),
    (r'không phải làm việc\s*ra ngoài\.', 'chứ không phải để hít đất tập gym đâu.'),
    (r'làm việc ra mồ hôi tốt,', 'đổ mồ hôi sảng khoái,'),
    (r'Khi cậu làm việc\s*ra ngoài nhiều như tớ,', 'Khi cậu chăm tập gym như tớ,'),
    (r'thực sự đang làm việc\s*ra ngoài\.\s*(\{TAG:[^}]+\})Gần như tớ rồi!', r'hợp cạ với tớ lắm! \1Chăm tập gym gần bằng tớ rồi đấy!'),
    (r'Tớ muốn thử làm việc\s*ra ngoài ở một nơi thư giãn hơn', 'Tớ muốn đổi gió tập gym ở một nơi thư giãn hơn'),
    (r'Tớ sẽ không bao giờ ngừng làm việc\s*ra ngoài,', 'Tớ sẽ chẳng bao giờ ngừng tập gym mất,'),
    (r'KHÔNG BAO GIỜ ngừng làm việc\s*ra ngoài,', 'KHÔNG BAO GIỜ ngừng bơi luyện cơ bắp,'),
    (r'thực sự mong muốn được làm việc\s*ra ngoài cùng mọi người nhé,', 'rất mong được cùng tập luyện thể thao với mọi người nhé,'),
    (r'hoàn hảo để làm việc ra\.', 'hoàn hảo đến mức chẳng đâu vào đâu.'),
    (r'Tớ hoàn toàn làm việc\s*ra khỏi răng của tớ bằng cách nói lời!', 'Tớ luyện cơ hàm bằng cách nói liên mồm suốt ngày mà!'),

    # 15. "Book a room" (cuốn sách một căn phòng -> đặt một căn phòng)
    (r'"Bản thân,\s*(\{TAG:[^}]+\})cuốn sách\s*một căn phòng!"', r'"Này tôi ơi, \1nhớ đặt phòng nhé!"'),

    # 16. "Go ahead and..." (đi trước và -> tiện tay / cứ tự nhiên)
    (r'Tôi đã đi trước và\s*đặt một số băng đầu gối', 'Tôi đã tiện tay bỏ sẵn ít băng gạc đầu gối'),
    (r'Tôi đã đi trước và\s*đặt một số khăn giấy mũi đôi', 'Tôi đã tiện tay bỏ sẵn ít khăn giấy lau mũi'),
    (r'Tôi đã đi trước và vung tiền\s*đặt phòng này', 'Tôi đã chịu chơi bao trọn căn phòng này'),
    (r'Cậu có thể đi được không\s*đi trước và lấy cho tớ', 'Cậu có thể tìm giúp tớ'),
    (r'Tôi sẽ đi trước và\s*thả bạn ở quảng trường', 'Tôi sẽ đưa bạn thẳng về quảng trường'),
    
    # 17. VIP treatment (Pelican)
    (r'nhận được Pelican rất quan trọng\s*điều trị tại đây\.', 'được tiếp đón chu đáo theo tiêu chuẩn khách VIP thế này.'),
]

modified_count = 0
files_modified = set()

for fp in all_files:
    with open(fp, 'r', encoding='utf-8') as f:
        d = json.load(f)
    
    changed = False
    for e in d.get('entries', []):
        cur_dst = e.get('dst', '')
        if not cur_dst:
            continue
        
        new_dst = cur_dst
        for pat, repl in rules:
            new_dst = re.sub(pat, repl, new_dst)
            
        if new_dst != cur_dst:
            old_tags = re.findall(r'\{TAG:[^}]+\}', cur_dst)
            new_tags = re.findall(r'\{TAG:[^}]+\}', new_dst)
            assert old_tags == new_tags, f"Tag mismatch in {fp}::{e.get('label')}"
            e['dst'] = new_dst
            changed = True
            modified_count += 1
            
    if changed:
        with open(fp, 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
        files_modified.add(fp)

print(f"Applied hit/calque fixes to {modified_count} entries across {len(files_modified)} files.")
