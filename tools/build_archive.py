#!/usr/bin/env python3
import os, sys, json, subprocess, glob
from msbt_sarc import unpack_sarc, pack_sarc, parse_msbt, build_msbt

ROMFS_MSG = "/Volumes/My Data/Development/Games/AnimalCrossing/01006F8002326000_build/extract/v2228224/RomFS/Message"
MODS_MSG = "/Volumes/My Data/Development/Games/AnimalCrossing/mods/Message"
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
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

def build_single_archive(arc_name):
    vanilla_path = os.path.join(ROMFS_MSG, f"{arc_name}.sarc.zs")
    mod_path = os.path.join(MODS_MSG, f"{arc_name}.sarc.zs")
    
    source_archive = vanilla_path if os.path.exists(vanilla_path) else mod_path
    if not os.path.exists(source_archive):
        print(f"Error: Archive source not found for {arc_name}")
        return False
        
    raw_sarc_data = decompress_zstd(source_archive)
    sarc_files = unpack_sarc(raw_sarc_data)
    
    trans_arc_dir = os.path.join(TRANSLATED_DIR, arc_name)
    
    translated_count = 0
    total_strings = 0
    out_files = {}
    
    for file_name, raw_bytes in sarc_files.items():
        if not file_name.endswith('.msbt'):
            out_files[file_name] = raw_bytes
            continue
            
        sec_order, sections, orig_entries = parse_msbt(raw_bytes)
        
        json_path = os.path.join(trans_arc_dir, file_name + '.json')
        trans_map = {}
        if os.path.exists(json_path):
            try:
                with open(json_path, 'r', encoding='utf-8') as f:
                    jdata = json.load(f)
                    for item in jdata.get('entries', []):
                        lbl = item.get('label')
                        dst = item.get('dst', item.get('text', '')).strip()
                        if dst:
                            trans_map[lbl] = dst
            except Exception as e:
                print(f"Warning: Failed to load {json_path}: {e}")
                
        new_entries = []
        for lbl, orig_text in orig_entries:
            total_strings += 1
            dst_text = trans_map.get(lbl)
            if dst_text:
                new_entries.append((lbl, dst_text))
                if dst_text != orig_text:
                    translated_count += 1
            else:
                new_entries.append((lbl, orig_text))
                
        out_files[file_name] = build_msbt(sec_order, sections, new_entries)
        
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, f"{arc_name}.sarc.zs")
    new_sarc = pack_sarc(out_files)
    compress_zstd(new_sarc, out_path)
    
    pct = (translated_count / total_strings * 100) if total_strings else 0
    print(f"[{arc_name}] Built {len(out_files)} files: {translated_count}/{total_strings} strings ({pct:.1f}% translated) -> {out_path}")
    return True

if __name__ == '__main__':
    if len(sys.argv) > 1:
        target = sys.argv[1].replace('.sarc.zs', '')
        build_single_archive(target)
    else:
        for p in sorted(glob.glob(os.path.join(ROMFS_MSG, "*_USen.sarc.zs"))):
            arc = os.path.basename(p).replace('.sarc.zs', '')
            build_single_archive(arc)
