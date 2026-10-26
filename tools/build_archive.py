#!/usr/bin/env python3
import os, sys, json, subprocess, glob, tempfile
from translation_review import check_tags, index
from msbt_sarc import unpack_sarc, pack_sarc, parse_msbt, build_msbt

ROMFS_MSG = "/Volumes/My Data/Development/Games/AnimalCrossing/clean_v2228224/RomFS/Message"
if not os.path.exists(ROMFS_MSG):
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
    
    source_archive = vanilla_path  # Require the actual target game source; never use a mod as baseline.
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
            with open(json_path, 'r', encoding='utf-8') as f:
                jdata = json.load(f)
            items = index(jdata)
            original = dict(orig_entries)
            unknown = set(items) - set(original)
            if unknown:
                raise ValueError(f"Unknown labels in {json_path}: {sorted(unknown)}")
            tag_errors = []
            for lbl, item in items.items():
                dst = item.get('dst', item.get('text', ''))
                if not isinstance(dst, str):
                    raise ValueError(f"Non-string translation: {json_path}:{lbl}")
                if dst:
                    try:
                        check_tags(original[lbl], dst)
                        trans_map[lbl] = dst
                    except ValueError as error:
                        tag_errors.append(f"{json_path}:{lbl}: {error}")
            if tag_errors:
                raise ValueError("Build blocked due to invalid tag translations:\n" + "\n".join(tag_errors))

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
                
        rebuilt = build_msbt(sec_order, sections, new_entries)
        _, _, decoded = parse_msbt(rebuilt)
        if decoded != new_entries:
            raise ValueError(f"MSBT round-trip mismatch: {file_name}")
        out_files[file_name] = rebuilt
        
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_path = os.path.join(OUTPUT_DIR, f"{arc_name}.sarc.zs")
    new_sarc = pack_sarc(out_files)
    if unpack_sarc(new_sarc) != out_files:
        raise ValueError(f"SARC round-trip mismatch: {arc_name}")
    # Publish only after compression and decompression verification succeed.
    with tempfile.TemporaryDirectory(dir=OUTPUT_DIR) as temp_dir:
        staged_path = os.path.join(temp_dir, f"{arc_name}.sarc.zs")
        compress_zstd(new_sarc, staged_path)
        if decompress_zstd(staged_path) != new_sarc:
            raise ValueError(f"Zstd round-trip mismatch: {arc_name}")
        os.replace(staged_path, out_path)
    
    pct = (translated_count / total_strings * 100) if total_strings else 0
    print(f"[{arc_name}] Built {len(out_files)} files: {translated_count}/{total_strings} strings ({pct:.1f}% translated) -> {out_path}")
    return True

if __name__ == '__main__':
    try:
        if len(sys.argv) > 1:
            for arg in sys.argv[1:]:
                target = arg.removesuffix('.sarc.zs')
                if not build_single_archive(target):
                    sys.exit(1)
        else:
            archives = sorted(glob.glob(os.path.join(ROMFS_MSG, "*_USen.sarc.zs")))
            if not archives:
                raise ValueError("No source archives found")
            for path in archives:
                if not build_single_archive(os.path.basename(path).removesuffix('.sarc.zs')):
                    sys.exit(1)
    except (ValueError, OSError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        print(f"BUILD BLOCKED: {error}", file=sys.stderr)
        sys.exit(1)
