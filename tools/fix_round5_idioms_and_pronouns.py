import os
import json
import re

REPO_DIR = '/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/translated'

def fix_content(filepath, data):
    modified = False
    filename = os.path.basename(filepath)
    entries = data.get('entries', [])

    for e in entries:
        src = e.get('src', '')
        dst = e.get('dst', '')
        original_dst = dst

        # 1. COOL AS A CUCUMBER
        if 'SP_mol_Spot_WherearenGarden' in filename and e.get('label') == '111_02':
            dst = re.sub(r'Tôi biết mình trông ngầu như một quả dưa chuột,\s*nhưng tôi đã làm việc cật lực suốt thời gian qua\s*năm trong môi trường căng thẳng cao độ\.',
                         'Tôi biết trông tôi lúc nào cũng thản nhiên bất biến, nhưng thực ra tôi đã cày cuốc cật lực bao năm qua trong môi trường áp lực ngút trời.', dst)
            dst = re.sub(r'Còn tôi và tôi\s*anh trai đã được nấu chín cuối cùng!',
                         'Và kết cục là cả hai anh em tôi đều kiệt sức hoàn toàn!', dst)
        if 'KO_React_Anger' in filename and e.get('label') == '102':
            dst = re.sub(r'nói lấy của bác\s*râu ria trong một vòng xoắn!',
                         'làm bác phải bốc hỏa đâu!', dst)
            dst = re.sub(r'Bác sẽ ở lại\s*mát như dưa chuột!',
                         'Bác đây cứ bình chân như vại nhé!', dst)

        # 2. SHOOT THE BREEZE
        if 'AN_React_Sad' in filename and e.get('label') == '001':
            dst = re.sub(r'Chị không sẵn sàng để bắn\s*khoe khoang với bất cứ ai ngay bây giờ\.',
                         'Lúc này chị thực sự chẳng còn tâm trạng đâu mà buôn chuyện với ai cả.', dst)
        if 'KO_Greet_House2' in filename and e.get('label') == '004':
            dst = re.sub(r'Cùng em đón gió trong nhà\s*nhà cũng không tệ chút nào\.',
                         'Ngồi hàn huyên tâm sự với cháu trong nhà bác thế này cũng chẳng tệ chút nào.', dst)
        if 'KO_React_GEvent_Quest' in filename and e.get('label') == '002':
            dst = re.sub(r'có thời gian để chụp ảnh\s*gió với bác già này không\?',
                         'có thời gian ngồi tán gẫu với một lão già như bác không?', dst)
        if 'KO_React_First_Stranger' in filename and e.get('label') == '512_02':
            dst = re.sub(r'cảm giác như đang bắn gió\.',
                         'khi nào cháu muốn ngồi tán gẫu đôi câu.', dst)
        if 'HA_Spot_WherearenOrder' in filename and e.get('label') == '101_01':
            dst = re.sub(r'Đón gió bằng\s*cậu là',
                         'Ngồi tán gẫu với cậu thật là', dst)
        if 'SP_spn_01_MainField' in filename and e.get('label') == '006_01':
            dst = re.sub(r'bạn vấp ngã trên đường đi!',
                         'mình tình cờ bắt gặp trên đường đi!', dst)

        # 3. CHIN-WAG
        if 'SP_kpg_Amiibo' in filename and e.get('label') == '302':
            dst = re.sub(r'nếu họ không thể vẫy cằm\s*với bác ở cửa hàng lưu niệm',
                         'nếu họ không thể ghé vào trò chuyện với bà ở quầy lưu niệm', dst)
            dst = re.sub(r'Em mời anh đến khách sạn', 'Cháu mời bà đến khách sạn', dst)
        if 'KO_FreeF_Easter' in filename and e.get('label') == '100':
            dst = re.sub(r'Bác đã có một cái cằm với', 'Bác vừa ngồi tán gẫu với', dst)
            dst = re.sub(r'Này, em có', 'Này, dạo này cháu có', dst)
            dst = re.sub(r'Anh thề', 'Bác thề đấy', dst)
        if 'KO_Spot_WherearenMainField' in filename and e.get('label') in ('102_01', '105_01'):
            dst = re.sub(r'Bác tự hỏi liệu bọn ta có thể có bọn ta không\s*một câu nói đùa về nhà nghỉ\.',
                         'Bác tự hỏi liệu hai bác cháu mình có thể ngồi đàm đạo một chút về nhà nghỉ dưỡng không.', dst)
        if 'KO_HotelGuest' in filename and e.get('label') == '005_01':
            dst = re.sub(r'Hạnh phúc\s*có thể ngoảnh cằm bất cứ lúc nào',
                         'Bất cứ lúc nào rảnh rỗi cũng có thể qua buôn chuyện với bác nhé', dst)
            dst = re.sub(r'Chúng ta là hai hạt đậu trong một cái vỏ hay sao\?',
                         'Hai bác cháu mình quả là tâm đầu ý hợp nhỉ?', dst)
        if 'KO_React_First_Stranger' in filename and e.get('label') == '414':
            dst = re.sub(r'Chúng ta sẽ có một cái vẫy cằm\.',
                         'Hai bác cháu mình sẽ cùng ngồi hàn huyên tâm sự.', dst)
            dst = re.sub(r'Sự hài hước của bác có\s*cảm thấy hơi lạc lõng',
                         'Sức khỏe của bác dạo này thấy hơi không được khỏe', dst)
        if 'KO_React_Missing30' in filename and e.get('label') == '005_02':
            dst = re.sub(r'kể từ khi bọn ta có một\s*nhất cằm!',
                         'kể từ lần cuối hai bác cháu mình ngồi hàn huyên thế này!', dst)
            dst = re.sub(r'Bác đang ở trên\s*thẳng và hẹp bây giờ!',
                         'Giờ bác sống nề nếp đàng hoàng rồi!', dst)

        # 4. WATER UNDER THE BRIDGE
        if 'FU_React_Anger' in filename and e.get('label') == '205':
            dst = re.sub(r'Bây giờ là nước dưới cầu\.', 'Chuyện cũ cứ bỏ qua đi.', dst)
        if 'ZK_React_Anger' in filename and e.get('label') == '204':
            dst = re.sub(r'đó là nước dưới cầu!', 'mọi chuyện xem như xí xóa nhé!', dst)
        if 'ZK_React_Happy' in filename and e.get('label') == '201':
            dst = re.sub(r'Dưới cầu toàn là nước thôi', 'Chuyện cũ cứ bỏ qua đi nhé', dst)

        # 5. IN THE SAME BOAT
        if 'FU_HotelGuest_NoRoom' in filename and e.get('label') == '015':
            dst = re.sub(r'chúng mình đang ở trên cùng một chiếc thuyền\.',
                         'chúng mình cùng chung hoàn cảnh du khách rồi.', dst)

        # 6. SPILLED MILK
        if 'SP_seo_word' in filename and e.get('label') == '218':
            dst = re.sub(r'Người tôi bảo đừng khóc vì sữa đổ\.',
                         'Người ta bảo chuyện đã qua thì đừng khóc tiếc nuối.', dst)

        # 7. NGUOI TOI BLUNDERS
        if 'SP_PublicAnnouncement_01_Sza' in filename and e.get('label') == '804_09_02':
            dst = re.sub(r'Đôi khi người tôi nói mùa xuân tràn đầy',
                         'Người ta thường nói mùa xuân là mùa của', dst)
        if 'SP_pyn_Spot_WherearenMainField' in filename and e.get('label') == '002':
            dst = re.sub(r'trên người tôi\s*nhà nghỉ!',
                         'cho ngôi nhà nghỉ dưỡng của tôi!', dst)
        if 'DIALOG_Region' in filename and e.get('label') in ('Item_14300', 'Item_14339'):
            dst = re.sub(r'Người tôi nói rằng', 'Tương truyền rằng', dst)
        if 'MAIL_RND_MsgD_ZK' in filename and e.get('label') == '201':
            dst = re.sub(r'Như người tôi vẫn nói', 'Như người ta vẫn thường nói', dst)
        if 'SP_mob_Spot_WherearenGarden' in filename and e.get('label') == '119_03':
            dst = re.sub(r'Đôi khi người tôi ngạc nhiên khi\s*tiễn tôi đi chơi',
                         'Đôi khi mọi người cứ ngạc nhiên khi thấy tôi đi dạo loanh quanh', dst)
        if 'SP_mob_Spot_WherearenGarden' in filename and e.get('label') == '119_02':
            dst = re.sub(r'Như người tôi vẫn nói', 'Như người ta vẫn nói', dst)
        if 'SP_seo_word' in filename and e.get('label') == '233':
            dst = re.sub(r'Người tôi so sánh cá ngừ với thịt gà',
                         'Người ta thường so sánh cá ngừ với thịt gà', dst)
        if 'SP_seo_word' in filename and e.get('label') == '124':
            dst = re.sub(r'Nếu người tôi làm', 'Nếu mọi người làm', dst)
        if 'OT_FreeD_RumorOP_Action' in filename and e.get('label') == '121':
            dst = re.sub(r'Người tôi kể kẻ tội nghiệp rơi',
                         'Người ta kể người tội nghiệp ấy rơi', dst)
        if 'SP_owl_Comment_DiveFish' in filename:
            if e.get('label') == 'DiveFish_02830':
                dst = re.sub(r'Nó khiến người tôi tự hỏi', 'Điều đó khiến người ta tự hỏi', dst)
            elif e.get('label') == 'DiveFish_02833':
                dst = re.sub(r'nơi cuối cùng người tôi sẽ\s*ngủ đi!', 'nơi cuối cùng mà một người muốn chợp mắt!', dst)
            elif e.get('label') == 'DiveFish_07245':
                dst = re.sub(r'Thật vậy, người tôi chỉ cần quan sát', 'Thật vậy, người ta chỉ cần quan sát', dst)
            elif e.get('label') == 'DiveFish_07267':
                dst = re.sub(r'người tôi sẽ\s*nghĩ rằng', 'người ta sẽ nghĩ rằng', dst)
            elif e.get('label') == 'DiveFish_07318':
                dst = re.sub(r'sinh vật ở thế giới khác người tôi sẽ\s*tìm thấy', 'sinh vật ở thế giới khác mà người ta sẽ tìm thấy', dst)
        if 'SP_owl_Comment_Insect' in filename and e.get('label') == 'Insect_00637':
            dst = re.sub(r'Người tôi nói rằng', 'Người ta nói rằng', dst)

        # 8. GENERAL NGUOI TOI CLEANUP (folks/people/they say)
        if 'Như người tôi vẫn nói' in dst:
            dst = dst.replace('Như người tôi vẫn nói', 'Như người ta vẫn thường nói')
        if 'người tôi tự hỏi' in dst:
            dst = dst.replace('người tôi tự hỏi', 'người ta tự hỏi')

        if dst != original_dst:
            e['dst'] = dst
            modified = True

    return modified

count_files = 0
for root, dirs, files in os.walk(REPO_DIR):
    for f in sorted(files):
        if f.endswith('.json'):
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8') as fp:
                data = json.load(fp)
            if fix_content(path, data):
                with open(path, 'w', encoding='utf-8') as fp:
                    json.dump(data, fp, ensure_ascii=False, indent=2)
                count_files += 1

print(f"Round 5: Repaired idioms and 'người tôi' blunders in {count_files} files!")
