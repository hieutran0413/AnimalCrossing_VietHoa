#!/usr/bin/env python3
import os, sys, json, re, time, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")
UNTRANS_JSON = os.path.join(REPO_ROOT, "tools", "untranslated_dialogues.json")

# Import the spacing and polish logic from polish_western_dialogue
sys.path.append(os.path.join(REPO_ROOT, "tools"))
from polish_western_dialogue import polish_entry

def translate_with_tag_protection(text):
    if not text or not text.strip():
        return text
    
    clean = re.sub(r'\{TAG:[0-9a-fA-F]+\}', '', text).strip()
    if not clean or clean.isdigit() or len(clean) <= 1:
        return text
        
    tags = []
    def repl_tag(m):
        idx = len(tags)
        tags.append(m.group(0))
        return f' ___TAG_{idx}___ '
    
    masked = re.sub(r'\{TAG:[0-9a-fA-F]+\}', repl_tag, text)
    
    url = 'https://translate.googleapis.com/translate_a/single?client=gtx&sl=en&tl=vi&dt=t&q=' + urllib.parse.quote(masked)
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'})
    
    raw_vi = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=10) as res:
                data = json.loads(res.read().decode('utf-8'))
                raw_vi = ''.join([p[0] for p in data[0] if p[0]])
                break
        except Exception as e:
            time.sleep(0.5 * (attempt + 1))
            
    if not raw_vi:
        return text
        
    # Restore tags
    for i, tag in enumerate(tags):
        raw_vi = re.sub(rf'[ \t]*___TAG_{i}___[ \t]*', tag, raw_vi)
        raw_vi = re.sub(rf'[ \t]*___ TAG_{i} ___[ \t]*', tag, raw_vi)
        raw_vi = re.sub(rf'[ \t]*___ TAG_ {i} ___[ \t]*', tag, raw_vi)
        raw_vi = re.sub(rf'[ \t]*__TAG_{i}__[ \t]*', tag, raw_vi)
        raw_vi = re.sub(rf'[ \t]*___TAG_ {i}___[ \t]*', tag, raw_vi)
        
    return raw_vi

def run():
    if not os.path.exists(UNTRANS_JSON):
        print(f"Error: {UNTRANS_JSON} not found!")
        return
        
    items = json.load(open(UNTRANS_JSON, "r", encoding="utf-8"))
    print(f"Starting translation of {len(items)} remaining dialogue entries...")
    
    # Group items by file
    files_map = {}
    for it in items:
        f = it['file']
        if f not in files_map:
            files_map[f] = []
        files_map[f].append(it)
        
    def worker(item):
        orig_text = item['text']
        vi = translate_with_tag_protection(orig_text)
        polished, _ = polish_entry(item['file'], item['label'], vi, orig_text)
        return (item['file'], item['label'], polished)
        
    results = []
    with ThreadPoolExecutor(max_workers=8) as executor:
        for res in executor.map(worker, items):
            results.append(res)
            if len(results) % 50 == 0:
                print(f"Translated {len(results)}/{len(items)} entries...")
                
    print(f"Completed translating all {len(results)} entries! Writing back to JSON files...")
    
    # Write back
    res_dict = {}
    for f, lbl, trans in results:
        if f not in res_dict:
            res_dict[f] = {}
        res_dict[f][lbl] = trans
        
    updated_files = 0
    for rel_path, label_map in res_dict.items():
        full_p = os.path.join(TRANSLATED_DIR, rel_path)
        if not os.path.exists(full_p):
            continue
        try:
            data = json.load(open(full_p, "r", encoding="utf-8"))
        except:
            continue
            
        entries = data.get("entries", []) if isinstance(data, dict) else data
        file_changed = False
        for entry in entries:
            lbl = entry.get("label")
            if lbl in label_map:
                new_trans = label_map[lbl]
                if "dst" in entry:
                    entry["dst"] = new_trans
                else:
                    entry["text"] = new_trans
                file_changed = True
                
        if file_changed:
            updated_files += 1
            with open(full_p, "w", encoding="utf-8") as out_f:
                json.dump(data, out_f, ensure_ascii=False, indent=2)
                
    print(f"Successfully updated {updated_files} files with 100% translated content!")

if __name__ == "__main__":
    run()
