#!/usr/bin/env python3
import os, sys, json, re
from msbt_sarc import assemble_msbt_text

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")

AUDIT_REPLACEMENTS = [
    # Terminology standardization
    (r'\bDịch vụ thường trú\b', 'Văn phòng Dân cư'),
    (r'\bCông thức tự chế\b', 'Công thức DIY'),
    (r'\bĐảo hẻo lánh\b', 'Đảo hoang'),
    (r'\bĐiện thoại Nook\b', 'NookPhone'),
    (r'\bBells?\b', 'Chuông'),
    (r'\bNook miles\b', 'Nook Miles'),
    (r'\bNook phone\b', 'NookPhone'),
    (r'\bResident Services\b', 'Văn phòng Dân cư'),
    (r'\bDIY Recipes?\b', 'Công thức DIY'),
    (r'\bSlumber Island\b', 'Đảo Giấc Mơ'),
    (r'\bQuần đảo giấc mơ\b', 'Đảo Giấc Mơ'),
    (r'\bDodo Airlines\b', 'Hãng Hàng Không Dodo'),
    (r'\bNook\'s Cranny\b', 'Tiệm Nook\'s Cranny'),
    (r'\bAble Sisters\b', 'Tiệm May Able Sisters'),
    (r'\bDeserted island\b', 'Đảo hoang'),
    
    # Common robotic phrasings
    (r'\bđược lưu lại\b', 'được lưu'),
    (r'\bđược lưu thành công\b', 'đã lưu thành công'),
    
    # Punctuation spacing
    (r'\s+([,.\?!:;])', r'\1'),
    (r'(\{TAG:[0-9a-fA-F]+\})\s+', r'\1'),
    (r'\s+(\{TAG:0f[0-9a-fA-F]+\})', r'\1'),
]

EMOJI_PATTERN = re.compile(
    "["
    "\U0001F600-\U0001F64F"
    "\U0001F300-\U0001F5FF"
    "\U0001F680-\U0001F6FF"
    "\U0001F1E0-\U0001F1FF"
    "\U00002702-\U000027B0"
    "\U000024C2-\U0001F251"
    "\U0001F900-\U0001F9FF"
    "\U0001FA70-\U0001FAFF"
    "]+", flags=re.UNICODE
)

def audit_and_polish_string(text):
    if not text:
        return text, False
    orig = text
    t = text
    for pat, rep in AUDIT_REPLACEMENTS:
        t = re.sub(pat, rep, t, flags=re.IGNORECASE)
    t = EMOJI_PATTERN.sub('', t)
    return t, (t != orig)

def audit_archive(arc_name):
    arc_dir = os.path.join(TRANSLATED_DIR, arc_name)
    if not os.path.exists(arc_dir):
        print(f"Archive dir not found: {arc_dir}")
        return
        
    total_files = 0
    total_entries = 0
    modified_entries = 0
    assembly_errors = 0
    accented_chars = 0
    
    accented_re = re.compile(r'[àáảãạăằắẳẵặâầấẩẫậèéẻẽẹêềếểễệìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵđ]', re.IGNORECASE)
    
    for root, _, files in os.walk(arc_dir):
        for f in sorted(files):
            if not f.endswith('.msbt.json'):
                continue
            path = os.path.join(root, f)
            with open(path, 'r', encoding='utf-8') as fp:
                data = json.load(fp)
            entries = data.get('entries', []) if isinstance(data, dict) else data
            
            file_modified = False
            for item in entries:
                if not isinstance(item, dict):
                    continue
                total_entries += 1
                dst = item.get('dst', '')
                if not dst:
                    continue
                    
                polished, changed = audit_and_polish_string(dst)
                if changed:
                    item['dst'] = polished
                    modified_entries += 1
                    file_modified = True
                    dst = polished
                    
                # Count accented chars
                accented_chars += len(accented_re.findall(dst))
                
                # Check MSBT assembly safety
                try:
                    assemble_msbt_text(dst)
                except Exception as e:
                    print(f"[{arc_name}] Assembly error in {f} ({item.get('label')}): {e}")
                    assembly_errors += 1
                    
            if file_modified:
                with open(path, 'w', encoding='utf-8') as fp:
                    json.dump(data, fp, ensure_ascii=False, indent=2)
            total_files += 1
            
    print(f"[{arc_name}] Audited {total_files} files, {total_entries} strings:")
    print(f"  - Modified/Polished: {modified_entries}")
    print(f"  - Assembly Errors:   {assembly_errors}")
    print(f"  - Accented Chars:    {accented_chars:,}")

if __name__ == '__main__':
    targets = sys.argv[1:] if len(sys.argv) > 1 else [
        'Dialog_USen',
        'LayoutMsg_USen',
        'Mail_USen',
        'System_USen',
        'TalkFtr_USen',
        'TalkObj_USen',
        'TalkSys_USen',
        'Tutorials_USen'
    ]
    for t in targets:
        audit_archive(t)
