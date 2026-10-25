#!/usr/bin/env python3
import os, sys, json, subprocess, glob
from msbt_sarc import unpack_sarc, parse_msbt, pack_sarc, build_msbt

ROMFS_MSG = "/Volumes/My Data/Development/Games/AnimalCrossing/01006F8002326000_build/extract/v2228224/RomFS/Message"
MODS_MSG = "/Volumes/My Data/Development/Games/AnimalCrossing/mods/Message"
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(REPO_ROOT, "raw")
TRANSLATED_DIR = os.path.join(REPO_ROOT, "translated")
OUTPUT_DIR = os.path.join(REPO_ROOT, "output")

def decompress_zstd(path):
    return subprocess.check_output(['zstd', '-d', '-c', path])

def compress_zstd(data, out_path):
    tmp_path = out_path + ".tmp.bin"
    with open(tmp_path, "wb") as f:
        f.write(data)
    try:
        subprocess.check_call(["zstd", "-19", "--no-check", "-f", tmp_path, "-o", out_path], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    finally:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)

def dump_archive_to_json(archive_path, dest_dir, is_translated=False):
    arc_name = os.path.basename(archive_path).replace('.sarc.zs', '')
    target_base = os.path.join(dest_dir, arc_name)
    os.makedirs(target_base, exist_ok=True)
    
    data = decompress_zstd(archive_path)
    files = unpack_sarc(data)
    
    count = 0
    total_entries = 0
    for file_path, content in files.items():
        if not file_path.endswith('.msbt'):
            continue
        try:
            sec_order, sections, entries = parse_msbt(content)
        except Exception as e:
            print(f"Error parsing {file_path} in {arc_name}: {e}")
            continue
            
        json_path = os.path.join(target_base, file_path + '.json')
        os.makedirs(os.path.dirname(json_path), exist_ok=True)
        
        entries_data = []
        for lbl, text in entries:
            entry = {
                "label": lbl,
                "src": text if not is_translated else "",
                "dst": text if is_translated else ""
            }
            entries_data.append(entry)
            
        payload = {
            "archive": arc_name,
            "file": file_path,
            "sec_order": [s.decode('latin1') for s in sec_order],
            "entries": entries_data
        }
        
        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
            
        count += 1
        total_entries += len(entries_data)
        
    print(f"[{arc_name}] Dumped {count} files, {total_entries} strings to {target_base}")
    return count, total_entries

if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    if mode == 'raw':
        # Dump vanilla RomFS archives to raw/
        for p in sorted(glob.glob(os.path.join(ROMFS_MSG, "*_USen.sarc.zs"))):
            dump_archive_to_json(p, RAW_DIR, is_translated=False)
    elif mode == 'import_existing':
        # Import translated mods/Message to translated/
        for p in sorted(glob.glob(os.path.join(MODS_MSG, "*_USen.sarc.zs"))):
            dump_archive_to_json(p, TRANSLATED_DIR, is_translated=True)
    elif mode == 'all':
        for p in sorted(glob.glob(os.path.join(ROMFS_MSG, "*_USen.sarc.zs"))):
            dump_archive_to_json(p, RAW_DIR, is_translated=False)
        for p in sorted(glob.glob(os.path.join(MODS_MSG, "*_USen.sarc.zs"))):
            dump_archive_to_json(p, TRANSLATED_DIR, is_translated=True)
    else:
        # specific file
        dump_archive_to_json(mode, RAW_DIR, is_translated=False)
