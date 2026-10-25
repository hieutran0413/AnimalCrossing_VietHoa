#!/usr/bin/env python3
import os, sys, json, re, shutil
from msbt_sarc import assemble_msbt_text
from build_archive import build_single_archive

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")
OUTPUT_DIR = os.path.join(REPO_ROOT, "output")
APP_MSG_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing/ac_install/Payload/DmIOS.app/romfs/Message"
ROMFS_MSG_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing/01006F8002326000_build/extract/v2228224/RomFS/Message"

ALL_ARCHIVES = [
    'Dialog_USen',
    'LayoutMsg_USen',
    'Mail_USen',
    'String_USen',
    'System_USen',
    'TalkFtr_USen',
    'TalkNNpc_USen',
    'TalkObj_USen',
    'TalkSNpc_USen',
    'TalkSys_USen',
    'Tutorials_USen'
]

def convert_bell_text(src, dst):
    if not dst:
        return dst
    
    orig = dst
    
    # 1. Idioms: 'Ring a bell?' -> 'Nhớ ra chưa?' or 'Nghe quen không?'
    if re.search(r'\bRing a bell\b', src, re.IGNORECASE):
        dst = re.sub(r'\bRung chuông\?', 'Nhớ ra chưa?', dst, flags=re.IGNORECASE)
        dst = re.sub(r'\brung chuông\?', 'nhớ ra chưa?', dst, flags=re.IGNORECASE)
        
    # 'Bell for your thoughts?' -> 'Một Bell cho suy nghĩ của bạn nhé?'
    if 'Bell for your thoughts' in src:
        dst = re.sub(r'[Cc]huông cho suy nghĩ của bạn\??', 'Một Bell cho suy nghĩ của bạn nhé?', dst)

    # 2. Sắc lệnh Chuông Boom -> Sắc lệnh Bell Boom
    dst = re.sub(r'Sắc lệnh Chuông Boom', 'Sắc lệnh Bell Boom', dst, flags=re.IGNORECASE)
    
    # 3. Voucher Chuông / Phiếu thưởng Chuông -> Phiếu đổi Bells
    dst = re.sub(r'(?:Voucher|Phiếu thưởng|phiếu)\s+Chuông', 'Phiếu đổi Bells', dst, flags=re.IGNORECASE)
    
    # 4. Đồng xu chuông -> Đồng xu Bell
    dst = re.sub(r'[Đđ]ồng xu [Cc]huông', 'Đồng xu Bell', dst)
    
    # 5. Túi chuông -> Túi Bells
    dst = re.sub(r'[Tt]úi [Cc]huông', 'Túi Bells', dst)
    
    # 6. Cây chuông -> Cây Bells
    dst = re.sub(r'[Cc]ây [Cc]huông', 'Cây Bells', dst)
    
    # 7. Physical bell exceptions:
    # 'bell tolls 12' -> keep 'chuông điểm 12'
    # 'doesn\'t ring a bell when they see one' -> physical bell
    if 'bell tolls' in src.lower() or 'ring a bell when they see' in src.lower():
        return dst

    # 8. Currency context when src mentions Bells or Bell:
    if re.search(r'\bBells?\b', src):
        # Number + Chuông/chuông -> Number + Bells
        dst = re.sub(r'(\d+[\d.,]*)\s*[Cc]huông\b', r'\1 Bells', dst)
        # TAG + Chuông -> TAG + Bells
        dst = re.sub(r'(\{TAG:[^}]+\})\s*[Cc]huông\b', r'\1 Bells', dst)
        dst = re.sub(r'\b[Cc]huông(\{TAG:[^}]+\})', r'Bells\1', dst)
        
        # Verb/Adjective combinations
        dst = re.sub(r'\b([Kk]hông đủ)\s*[Cc]huông\b', r'\1 Bells', dst)
        dst = re.sub(r'\b([Đđ]ủ)\s*[Cc]huông\b', r'\1 Bells', dst)
        dst = re.sub(r'\b([Cc]ần thêm)\s*[Cc]huông\b', r'\1 Bells', dst)
        dst = re.sub(r'\b([Kk]iếm)\s*[Cc]huông\b', r'\1 Bells', dst)
        dst = re.sub(r'\b([Vv]ay)\s*[Cc]huông\b', r'\1 Bells', dst)
        dst = re.sub(r'\b([Tt]rả)\s*[Cc]huông\b', r'\1 Bells', dst)
        dst = re.sub(r'\b([Nn]ạp)\s*[Cc]huông\b', r'\1 Bells', dst)
        dst = re.sub(r'\b([Rr]út)\s*[Cc]huông\b', r'\1 Bells', dst)
        dst = re.sub(r'\bđổi Poki (?:vào|sang) [Cc]huông\b', 'đổi Poki sang Bells', dst, flags=re.IGNORECASE)
        dst = re.sub(r'\bđổi [Cc]huông (?:vào|sang) Poki\b', 'đổi Bells sang Poki', dst, flags=re.IGNORECASE)
        dst = re.sub(r'\b[Cc]huông của bạn\b', 'Bells của bạn', dst, flags=re.IGNORECASE)
        dst = re.sub(r'\bcác [Cc]huông\b', 'Bells', dst, flags=re.IGNORECASE)
        dst = re.sub(r'\bnhững [Cc]huông\b', 'Bells', dst, flags=re.IGNORECASE)
        dst = re.sub(r'\btriệu [Cc]huông\b', 'triệu Bells', dst, flags=re.IGNORECASE)
        dst = re.sub(r'\btỷ [Cc]huông\b', 'tỷ Bells', dst, flags=re.IGNORECASE)
        
        # Exact match or standalone
        dst = re.sub(r'^\s*[Cc]huông\s*$', 'Bells', dst)
        
        if re.search(r'\bBells\b', src):
            dst = re.sub(r'\bChuông\b', 'Bells', dst)
            dst = re.sub(r'\bchuông\b', 'Bells', dst)
        elif re.search(r'\bBell\b', src):
            dst = re.sub(r'\bChuông\b', 'Bell', dst)
            dst = re.sub(r'\bchuông\b', 'Bell', dst)
            
    # Clean spacing around tags and punctuation
    dst = re.sub(r'\s+([,.\?!:;])', r'\1', dst)
    dst = re.sub(r'(\{TAG:[0-9a-fA-F]+\})\s+', r'\1', dst)
    dst = re.sub(r'\s+(\{TAG:0f[0-9a-fA-F]+\})', r'\1', dst)
    
    return dst

def main():
    total_modified = 0
    modified_archives = set()
    
    for arc in ALL_ARCHIVES:
        arc_dir = os.path.join(TRANSLATED_DIR, arc)
        if not os.path.exists(arc_dir): continue
        
        arc_modified = 0
        for root, _, files in os.walk(arc_dir):
            for f in sorted(files):
                if not f.endswith('.msbt.json'): continue
                path = os.path.join(root, f)
                with open(path, 'r', encoding='utf-8') as fp:
                    data = json.load(fp)
                entries = data.get('entries', []) if isinstance(data, dict) else data
                
                file_modified = False
                for item in entries:
                    if not isinstance(item, dict): continue
                    src = item.get('src', '')
                    dst = item.get('dst', '')
                    if not dst: continue
                    
                    new_dst = convert_bell_text(src, dst)
                    if new_dst != dst:
                        # Verify assembly
                        try:
                            assemble_msbt_text(new_dst)
                            item['dst'] = new_dst
                            file_modified = True
                            arc_modified += 1
                        except Exception as e:
                            print(f"Assembly error in {f}: {e}")
                            
                if file_modified:
                    with open(path, 'w', encoding='utf-8') as fp:
                        json.dump(data, fp, ensure_ascii=False, indent=2)
                        
        if arc_modified > 0:
            print(f"[{arc}] Updated {arc_modified} strings back to 'Bells'.")
            total_modified += arc_modified
            modified_archives.add(arc)
            
    print(f"\nTotal strings updated across all archives: {total_modified}")
    
    # Rebuild modified archives
    for arc in sorted(modified_archives):
        print(f"\nRebuilding {arc}.sarc.zs...")
        build_single_archive(arc)
        src_path = os.path.join(OUTPUT_DIR, f"{arc}.sarc.zs")
        for target_dir in [APP_MSG_DIR, ROMFS_MSG_DIR]:
            dst_path = os.path.join(target_dir, f"{arc}.sarc.zs")
            if os.path.exists(src_path):
                shutil.copy2(src_path, dst_path)
                print(f"  -> Mirrored to {os.path.basename(target_dir)}")

if __name__ == '__main__':
    main()
