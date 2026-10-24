#!/usr/bin/env python3
import os, sys, json, re, time, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(REPO_ROOT, "raw")
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")

def polish_acnh_text(text):
    if not text:
        return text
    # Strip whitespace inside {TAG:...}
    text = re.sub(r'\{TAG:([^}]+)\}', lambda m: '{TAG:' + re.sub(r'\s+', '', m.group(1)) + '}', text)
    # Fix spaces around punctuation
    t = re.sub(r'\s+([,.\?!:;])', r'\1', text)
    # Fix spaces right after opening tags
    t = re.sub(r'(\{TAG:[0-9a-fA-F]+\})\s+', r'\1', t)
    # Fix spaces right before closing tags
    t = re.sub(r'\s+(\{TAG:0f[0-9a-fA-F]+\})', r'\1', t)
    # Fix common AC term translations
    t = re.sub(r'\bBells?\b', 'Chuông', t, flags=re.IGNORECASE)
    t = re.sub(r'\bNook miles\b', 'Nook Miles', t, flags=re.IGNORECASE)
    t = re.sub(r'\bNook phone\b', 'NookPhone', t, flags=re.IGNORECASE)
    t = re.sub(r'\bCông thức tự chế\b', 'Công thức DIY', t, flags=re.IGNORECASE)
    t = re.sub(r'\bDịch vụ thường trú\b', 'Văn phòng Dân cư', t, flags=re.IGNORECASE)
    t = re.sub(r'\bĐảo hẻo lánh\b', 'Đảo hoang', t, flags=re.IGNORECASE)
    return t

def translate_gtx(text):
    s = text.strip()
    if not s:
        return text
    # If text is only punctuation, tag, or single glyph, return as is
    if re.fullmatch(r'[\d\s\W]+', s) or s.startswith('{TAG:') and s.endswith('}'):
        return text
        
    url = 'https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=vi&dt=t&q=' + urllib.parse.quote(text)
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=8) as res:
                data = json.loads(res.read().decode('utf-8'))
                raw_trans = ''.join([p[0] for p in data[0] if p[0]])
                return polish_acnh_text(raw_trans)
        except Exception as e:
            time.sleep(0.5 * (attempt + 1))
    return text

def translate_archive(arc_name, max_workers=10):
    raw_arc_dir = os.path.join(RAW_DIR, arc_name)
    trans_arc_dir = os.path.join(TRANSLATED_DIR, arc_name)
    os.makedirs(trans_arc_dir, exist_ok=True)
    
    # Collect all tasks
    tasks = [] # (json_path, entry_index, src_text)
    files_to_save = {}
    
    for root, _, files in os.walk(raw_arc_dir):
        for f in sorted(files):
            if not f.endswith('.msbt.json'):
                continue
            rel_dir = os.path.relpath(root, raw_arc_dir)
            target_dir = os.path.join(trans_arc_dir, rel_dir)
            os.makedirs(target_dir, exist_ok=True)
            
            raw_path = os.path.join(root, f)
            trans_path = os.path.join(target_dir, f)
            
            if os.path.exists(trans_path):
                with open(trans_path, 'r', encoding='utf-8') as fp:
                    data = json.load(fp)
            else:
                with open(raw_path, 'r', encoding='utf-8') as fp:
                    data = json.load(fp)
                    
            files_to_save[trans_path] = data
            
            for idx, e in enumerate(data.get('entries', [])):
                src = e.get('src', '')
                dst = e.get('dst', '').strip()
                # If untranslated or placeholder
                if not dst or dst == src:
                    # check if src has letters
                    if re.search(r'[a-zA-Z]{2,}', src):
                        tasks.append((trans_path, idx, src))
                        
    print(f"[{arc_name}] Total untranslated tasks found: {len(tasks)}")
    if not tasks:
        return
        
    def worker(item):
        path, idx, src = item
        dst = translate_gtx(src)
        return path, idx, dst
        
    t0 = time.time()
    completed = 0
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        for path, idx, dst in executor.map(worker, tasks):
            files_to_save[path]['entries'][idx]['dst'] = dst
            completed += 1
            if completed % 500 == 0 or completed == len(tasks):
                elapsed = time.time() - t0
                rate = completed / elapsed if elapsed > 0 else 0
                print(f"[{arc_name}] Progress: {completed}/{len(tasks)} ({completed/len(tasks)*100:.1f}%) at {rate:.1f} str/s")
                
    # Save all modified files
    for path, data in files_to_save.items():
        with open(path, 'w', encoding='utf-8') as fp:
            json.dump(data, fp, ensure_ascii=False, indent=2)
            
    print(f"[{arc_name}] Completed and saved {len(files_to_save)} files.")

if __name__ == '__main__':
    targets = sys.argv[1:] if len(sys.argv) > 1 else ['LayoutMsg_USen', 'Dialog_USen', 'TalkObj_USen', 'TalkFtr_USen']
    for t in targets:
        translate_archive(t)
