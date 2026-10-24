#!/usr/bin/env python3
import os, sys, json, re, time, random, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor
from msbt_sarc import assemble_msbt_text

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(REPO_ROOT, "raw")
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")
OUTPUT_DIR = os.path.join(REPO_ROOT, "output")

CLIENT_POOLS = [
    'dict-chrome-ex',
    'it'
]

USER_AGENTS = [
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36',
    'Mozilla/5.0 (iPhone; CPU iPhone OS 17_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Mobile/15E148 Safari/604.1',
    'Mozilla/5.0 (iPad; CPU OS 17_4 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Mobile/15E148 Safari/604.1'
]

TERM_REPLACEMENTS = [
    (r'\bBells?\b', 'Chuông'),
    (r'\bNook miles\b', 'Nook Miles'),
    (r'\bNook phone\b', 'NookPhone'),
    (r'\bResident Services\b', 'Văn phòng Dân cư'),
    (r'\bDIY Recipes?\b', 'Công thức DIY'),
    (r'\bSlumber Island\b', 'Đảo Giấc Mơ'),
    (r'\bDodo Airlines\b', 'Hãng Hàng Không Dodo'),
    (r'\bNook\'s Cranny\b', 'Tiệm Nook\'s Cranny'),
    (r'\bAble Sisters\b', 'Tiệm May Able Sisters'),
    (r'\bDeserted island\b', 'Đảo hoang'),
    (r'\bĐảo hẻo lánh\b', 'Đảo hoang'),
    (r'\bDịch vụ thường trú\b', 'Văn phòng Dân cư'),
    (r'\bCông thức tự chế\b', 'Công thức DIY')
]

def strip_emojis(text):
    emoji_pattern = re.compile(
        "["
        "\U0001F600-\U0001F64F"  # emoticons
        "\U0001F300-\U0001F5FF"  # symbols & pictographs
        "\U0001F680-\U0001F6FF"  # transport & map symbols
        "\U0001F1E0-\U0001F1FF"  # flags (iOS)
        "\U00002702-\U000027B0"
        "\U000024C2-\U0001F251"
        "\U0001F900-\U0001F9FF"  # supplemental symbols
        "\U0001FA70-\U0001FAFF"
        "]+", flags=re.UNICODE
    )
    return emoji_pattern.sub('', text)

def polish_vietnamese(text):
    if not text:
        return text
    t = text
    # Clean whitespace around punctuation
    t = re.sub(r'\s+([,.\?!:;])', r'\1', t)
    # Clean spacing around tags
    t = re.sub(r'(\{TAG:[0-9a-fA-F]+\})\s+', r'\1', t)
    t = re.sub(r'\s+(\{TAG:0f[0-9a-fA-F]+\})', r'\1', t)
    # Apply terms
    for pattern, repl in TERM_REPLACEMENTS:
        t = re.sub(pattern, repl, t, flags=re.IGNORECASE)
    # Strip emojis
    t = strip_emojis(t)
    return t

def translate_online(tokenized_text):
    for attempt in range(4):
        client = CLIENT_POOLS[attempt % len(CLIENT_POOLS)]
        ua = USER_AGENTS[attempt % len(USER_AGENTS)]
        url = f'https://translate.googleapis.com/translate_a/single?client={client}&sl=en&tl=vi&dt=t&q=' + urllib.parse.quote(tokenized_text)
        req = urllib.request.Request(url, headers={'User-Agent': ua})
        try:
            with urllib.request.urlopen(req, timeout=7) as res:
                data = json.loads(res.read().decode('utf-8'))
                res_text = ''.join([p[0] for p in data[0] if p[0]])
                return res_text
        except Exception as e:
            time.sleep(0.3 * (attempt + 1) + random.uniform(0.1, 0.4))
    return tokenized_text

def translate_entry(src):
    s = src.strip()
    if not s:
        return src
        
    # Extract tags
    tags = []
    def repl_tag(m):
        idx = len(tags)
        tags.append(m.group(0))
        return f' [T{idx}] '
        
    tokenized = re.sub(r'\{TAG:[0-9a-fA-F]+\}', repl_tag, src)
    
    # Check if there are real English words to translate
    clean_no_tags = re.sub(r'\[T\d+\]', '', tokenized).strip()
    if not re.search(r'[a-zA-Z]{2,}', clean_no_tags):
        return src
        
    trans_raw = translate_online(tokenized)
    
    # Restore tags
    res = trans_raw
    for idx, tag in enumerate(tags):
        tag_pat = re.compile(rf'\[\s*[Tt]\s*{idx}\s*\]')
        res = tag_pat.sub(tag, res)
        
    # Safety: if any tag wasn't restored because translation dropped it, append it
    for tag in tags:
        if tag not in res:
            res += tag
            
    res = polish_vietnamese(res)
    
    # Verify assembling MSBT binary
    try:
        assemble_msbt_text(res)
    except Exception as e:
        # If assembly fails, return src as safe fallback
        print(f"Warning: assembly check failed for text: {res[:40]}...: {e}")
        return src
        
    return res

def process_archive(arc_name, max_workers=12):
    raw_arc_dir = os.path.join(RAW_DIR, arc_name)
    trans_arc_dir = os.path.join(TRANSLATED_DIR, arc_name)
    os.makedirs(trans_arc_dir, exist_ok=True)
    
    print(f"\n=======================================================")
    print(f"[*] Processing Archive: {arc_name}")
    print(f"=======================================================")
    
    files_to_process = []
    total_untrans = 0
    
    for root, _, files in os.walk(raw_arc_dir):
        for f in sorted(files):
            if not f.endswith('.msbt.json'):
                continue
            rel_file = os.path.relpath(os.path.join(root, f), raw_arc_dir)
            files_to_process.append(rel_file)
            
    print(f"[{arc_name}] Total files found in raw: {len(files_to_process)}")
    
    all_tasks = [] # (rel_file, entry_idx, src_text)
    file_cache = {}
    
    for rel_file in files_to_process:
        rf_path = os.path.join(raw_arc_dir, rel_file)
        tf_path = os.path.join(trans_arc_dir, rel_file)
        
        with open(rf_path, 'r', encoding='utf-8') as fp:
            rdata = json.load(fp)
        rentries = rdata.get('entries', []) if isinstance(rdata, dict) else rdata
        
        tdata = {'archive': arc_name, 'file': rel_file.replace('.json', ''), 'entries': []}
        if os.path.exists(tf_path):
            with open(tf_path, 'r', encoding='utf-8') as fp:
                tdata = json.load(fp)
        tentries = tdata.get('entries', []) if isinstance(tdata, dict) else tdata
        tdict = {x['label']: x for x in tentries if isinstance(x, dict)}
        
        new_entries = []
        for idx, item in enumerate(rentries):
            lbl = item.get('label', '')
            src = item.get('src', '')
            if lbl in tdict:
                entry = tdict[lbl]
                dst = entry.get('dst', '').strip()
                if not dst:
                    # check if src has letters
                    if re.search(r'[a-zA-Z]{2,}', re.sub(r'\{TAG:[^}]+\}', '', src)):
                        all_tasks.append((rel_file, len(new_entries), src))
                        new_entries.append({'label': lbl, 'src': src, 'dst': ''})
                    else:
                        new_entries.append({'label': lbl, 'src': src, 'dst': src})
                else:
                    new_entries.append(entry)
            else:
                if re.search(r'[a-zA-Z]{2,}', re.sub(r'\{TAG:[^}]+\}', '', src)):
                    all_tasks.append((rel_file, len(new_entries), src))
                    new_entries.append({'label': lbl, 'src': src, 'dst': ''})
                else:
                    new_entries.append({'label': lbl, 'src': src, 'dst': src})
                    
        tdata['entries'] = new_entries
        file_cache[rel_file] = tdata
        
    print(f"[{arc_name}] Total untranslated strings to process: {len(all_tasks)}")
    if not all_tasks:
        print(f"[{arc_name}] Nothing to translate! Saving synchronized JSONs...")
        for rel_file, data in file_cache.items():
            tf_path = os.path.join(trans_arc_dir, rel_file)
            os.makedirs(os.path.dirname(tf_path), exist_ok=True)
            with open(tf_path, 'w', encoding='utf-8') as fp:
                json.dump(data, fp, ensure_ascii=False, indent=2)
        return
        
    # Process tasks with ThreadPoolExecutor
    def worker(task):
        rel_file, idx, src = task
        dst = translate_entry(src)
        return rel_file, idx, dst
        
    completed = 0
    t0 = time.time()
    save_interval = 200
    dirty_files = set()
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        for rel_file, idx, dst in executor.map(worker, all_tasks):
            file_cache[rel_file]['entries'][idx]['dst'] = dst
            dirty_files.add(rel_file)
            completed += 1
            
            if completed % save_interval == 0 or completed == len(all_tasks):
                # Save dirty files
                for f in dirty_files:
                    tf_path = os.path.join(trans_arc_dir, f)
                    os.makedirs(os.path.dirname(tf_path), exist_ok=True)
                    with open(tf_path, 'w', encoding='utf-8') as fp:
                        json.dump(file_cache[f], fp, ensure_ascii=False, indent=2)
                dirty_files.clear()
                
                elapsed = time.time() - t0
                rate = completed / elapsed if elapsed > 0 else 0
                pct = completed / len(all_tasks) * 100
                rem_sec = (len(all_tasks) - completed) / rate if rate > 0 else 0
                print(f"[{arc_name}] {completed}/{len(all_tasks)} ({pct:.1f}%) | {rate:.1f} str/s | ETA: {rem_sec/60:.1f}m")
                
    print(f"[{arc_name}] Translation finished successfully.")

if __name__ == '__main__':
    targets = sys.argv[1:] if len(sys.argv) > 1 else ['TalkSys_USen', 'System_USen']
    workers = 12
    for t in targets:
        process_archive(t, max_workers=workers)
