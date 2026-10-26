#!/usr/bin/env python3
import os, sys, struct, binascii, subprocess, shutil
import oead

DEFAULT_TABLE_PATH = "/Volumes/My Data/Development/Games/AnimalCrossing/01006F8002326000_build/extract/v2228224/RomFS/System/Resource/ResourceSizeTable.srsizetable"
CLEAN_TABLE_PATH = "/Volumes/My Data/Development/Games/AnimalCrossing/clean_v2228224/RomFS/System/Resource/ResourceSizeTable.srsizetable"
IOS_TABLE_PATH = "/Volumes/My Data/Development/Games/AnimalCrossing/ac_install/Payload/DmIOS.app/romfs/System/Resource/ResourceSizeTable.srsizetable"
OUTPUT_DIR = "/Volumes/My Data/Development/Games/AnimalCrossing_VietHoa/output"

def patch_table(table_path, mod_outputs_dir):
    print(f"Loading RSTC: {table_path}")
    with open(table_path, "rb") as f:
        raw_data = f.read()

    decomp = oead.yaz0.decompress(raw_data)
    magic, n_hash, n_name = struct.unpack("<4sII", decomp[:12])
    assert magic == b"RSTC", f"Invalid magic: {magic}"
    print(f"RSTC header: n_hash={n_hash}, n_name={n_name}")

    entries = {}
    for i in range(n_hash):
        crc, sz, unk = struct.unpack("<III", decomp[12 + i*12 : 12 + (i+1)*12])
        entries[crc] = (sz, unk)

    name_offset = 12 + n_hash * 12
    name_table_bytes = decomp[name_offset : name_offset + n_name * 136]

    # Process all mod archives
    print("Checking mod archives in:", mod_outputs_dir)
    modified_count = 0
    added_count = 0

    for fname in sorted(os.listdir(mod_outputs_dir)):
        if not fname.endswith(".sarc.zs"):
            continue
        arc_rel = "Message/" + fname[:-3] # remove .zs -> Message/Dialog_USen.sarc
        crc = binascii.crc32(arc_rel.encode("utf-8"))

        full_path = os.path.join(mod_outputs_dir, fname)
        decomp_sarc = subprocess.check_output(["zstd", "-d", "-c", full_path])
        actual_size = len(decomp_sarc)
        
        # Add 256KB headroom and align to 256 bytes
        needed_size = ((actual_size + 262144 + 255) // 256) * 256

        if crc in entries:
            old_sz, unk = entries[crc]
            if needed_size > old_sz:
                entries[crc] = (needed_size, unk)
                print(f"  [UPDATED] {arc_rel:30} CRC: 0x{crc:08x} | Old: {old_sz:10,} -> New: {needed_size:10,} (actual: {actual_size:,})")
                modified_count += 1
            else:
                print(f"  [KEEP]    {arc_rel:30} CRC: 0x{crc:08x} | Exists: {old_sz:10,} >= Needed: {needed_size:10,}")
        else:
            entries[crc] = (needed_size, 0)
            print(f"  [ADDED]   {arc_rel:30} CRC: 0x{crc:08x} | Size: {needed_size:10,}")
            added_count += 1

    # Sort entries by CRC32
    sorted_crcs = sorted(entries.keys())
    new_n_hash = len(sorted_crcs)

    # Pack RSTC
    packed = bytearray()
    packed.extend(struct.pack("<4sII", b"RSTC", new_n_hash, n_name))
    for c in sorted_crcs:
        sz, unk = entries[c]
        packed.extend(struct.pack("<III", c, sz, unk))
    packed.extend(name_table_bytes)

    print(f"Compressing RSTC with Yaz0 ({len(packed):,} bytes uncompressed)...")
    comp = oead.yaz0.compress(packed)
    print(f"Compressed size: {len(comp):,} bytes")

    # Backup original
    backup_path = table_path + ".bak"
    if not os.path.exists(backup_path):
        shutil.copy2(table_path, backup_path)
        print(f"Created backup: {backup_path}")

    with open(table_path, "wb") as f:
        f.write(comp)
    print(f"Successfully saved patched RSTC to {table_path} (updated: {modified_count}, added: {added_count})")

if __name__ == "__main__":
    table = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_TABLE_PATH
    out_dir = sys.argv[2] if len(sys.argv) > 2 else OUTPUT_DIR
    patch_table(table, out_dir)
    if table == DEFAULT_TABLE_PATH:
        if os.path.exists(CLEAN_TABLE_PATH):
            patch_table(CLEAN_TABLE_PATH, out_dir)
        if os.path.exists(IOS_TABLE_PATH):
            patch_table(IOS_TABLE_PATH, out_dir)
