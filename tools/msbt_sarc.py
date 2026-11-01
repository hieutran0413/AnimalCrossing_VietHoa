#!/usr/bin/env python3
import struct, os, sys, json, subprocess

def sarc_hash(name, key=0x65):
    h = 0
    for c in name.encode('utf-8'):
        h = (h * key + c) & 0xFFFFFFFF
    return h

def unpack_sarc(data):
    magic, hdr_len, bom, file_size, data_offset, version = struct.unpack_from('<4sHHIIH', data, 0)
    assert magic == b'SARC', "Not a SARC archive"
    sfat_magic, sfat_hdr_len, sfat_node_count, sfat_hash_key = struct.unpack_from('<4sHHI', data, hdr_len)
    cur = hdr_len + sfat_hdr_len
    nodes = [struct.unpack_from('<IIII', data, cur + i * 16) for i in range(sfat_node_count)]
    sfnt_start = cur + sfat_node_count * 16 + 8
    
    files = {}
    for name_hash, node_off, start, end in nodes:
        name_offset = (node_off & 0xFFFFFF) * 4
        start_pos = sfnt_start + name_offset
        null_pos = data.find(b'\x00', start_pos)
        name = data[start_pos:null_pos].decode('utf-8')
        files[name] = data[start + data_offset : end + data_offset]
    return files

def pack_sarc(files_dict, hash_key=0x65):
    try:
        import oead
        writer = oead.SarcWriter(oead.Endianness.Little)
        writer.set_min_alignment(0x100)
        for name, content in files_dict.items():
            writer.files[name] = bytes(content)
        return bytes(writer.write()[1])
    except ImportError:
        pass
        
    # Sort files by hash ascending
    sorted_items = sorted(files_dict.items(), key=lambda item: sarc_hash(item[0], hash_key))
    node_count = len(sorted_items)
    
    # SFNT names block
    names_block = bytearray()
    name_offsets = []
    for name, _ in sorted_items:
        name_offsets.append(len(names_block))
        names_block.extend(name.encode('utf-8') + b'\x00')
        while len(names_block) % 4 != 0:
            names_block.append(0)
            
    sfnt_hdr_len = 8
    sfnt_len = sfnt_hdr_len + len(names_block)
    
    hdr_len = 20
    sfat_hdr_len = 12
    sfat_len = sfat_hdr_len + node_count * 16
    
    headers_len = hdr_len + sfat_len + sfnt_len
    data_offset = (headers_len + 31) & ~31  # align to 32
    
    # Build data section
    data_block = bytearray()
    file_ranges = []
    for name, content in sorted_items:
        # Align each file to 32 or 16 bytes
        while len(data_block) % 16 != 0:
            data_block.append(0)
        start = len(data_block)
        data_block.extend(content)
        end = len(data_block)
        file_ranges.append((start, end))
        
    total_size = data_offset + len(data_block)
    
    # Build SARC Header
    out = bytearray()
    out.extend(struct.pack('<4sHHIIHH', b'SARC', hdr_len, 0xFEFF, total_size, data_offset, 0x0100, 0))
    # SFAT
    out.extend(struct.pack('<4sHHI', b'SFAT', sfat_hdr_len, node_count, hash_key))
    for i, (name, _) in enumerate(sorted_items):
        h = sarc_hash(name, hash_key)
        node_off = (0x01 << 24) | (name_offsets[i] // 4)
        start, end = file_ranges[i]
        out.extend(struct.pack('<IIII', h, node_off, start, end))
    # SFNT
    out.extend(struct.pack('<4sHH', b'SFNT', sfnt_hdr_len, 0))
    out.extend(names_block)
    
    # Pad to data_offset
    while len(out) < data_offset:
        out.append(0)
    out.extend(data_block)
    return bytes(out)

def split_msbt_text(raw_bytes):
    # Splits utf-16le bytes into string with tags encoded as {TAG:hex}
    pos = 0
    parts = []
    while pos < len(raw_bytes) - 1:
        val = raw_bytes[pos] | (raw_bytes[pos+1] << 8)
        if val == 0x000E:
            group = raw_bytes[pos+2] | (raw_bytes[pos+3] << 8)
            ttype = raw_bytes[pos+4] | (raw_bytes[pos+5] << 8)
            plen = raw_bytes[pos+6] | (raw_bytes[pos+7] << 8)
            tag_bytes = raw_bytes[pos : pos + 8 + plen]
            parts.append(f'{{TAG:{tag_bytes.hex()}}}')
            pos += 8 + plen
        elif val == 0x000F:
            tag_bytes = raw_bytes[pos : pos + 6]
            parts.append(f'{{TAG:{tag_bytes.hex()}}}')
            pos += 6
        elif val == 0x0000 and pos >= len(raw_bytes) - 2:
            break
        else:
            char = raw_bytes[pos:pos+2].decode('utf-16le', errors='ignore')
            parts.append(char)
            pos += 2
    return ''.join(parts)

def assemble_msbt_text(text_with_tags):
    out = bytearray()
    pos = 0
    n = len(text_with_tags)
    while pos < n:
        if text_with_tags.startswith('{TAG:', pos):
            end_pos = text_with_tags.find('}', pos)
            if end_pos != -1:
                hex_str = text_with_tags[pos+5 : end_pos].replace(' ', '').replace('\n', '').replace('\t', '')
                try:
                    out.extend(bytes.fromhex(hex_str))
                except Exception as e:
                    print(f"Warning: Invalid tag hex {hex_str}: {e}")
                pos = end_pos + 1
                continue
        # regular char
        ch = text_with_tags[pos]
        out.extend(ch.encode('utf-16le'))
        pos += 1
    out.extend(b'\x00\x00')
    return bytes(out)

def parse_msbt(data):
    magic, bom, pad1, enc, ver, sec_count, pad2, file_size, pad3 = struct.unpack_from('<8sHHBBHHI10s', data, 0)
    assert magic == b'MsgStdBn', "Not an MSBT file"
    pos = 32
    sections = {}
    sec_order = []
    while pos < len(data):
        smagic, ssize = struct.unpack_from('<4sI', data, pos)
        sdata = data[pos + 16 : pos + 16 + ssize]
        sections[smagic] = sdata
        sec_order.append(smagic)
        pos += 16 + ((ssize + 15) & ~15)
        
    # Parse labels
    lbl = sections[b'LBL1']
    num_groups = struct.unpack_from('<I', lbl, 0)[0]
    labels = []
    for g in range(num_groups):
        count, off = struct.unpack_from('<II', lbl, 4 + g * 8)
        p = off
        for _ in range(count):
            slen = lbl[p]
            sname = lbl[p+1 : p+1+slen].decode('latin1')
            idx = struct.unpack_from('<I', lbl, p+1+slen)[0]
            labels.append((idx, sname))
            p += 1 + slen + 4
    labels.sort()
    
    # Parse TXT2
    txt = sections[b'TXT2']
    num_str = struct.unpack_from('<I', txt, 0)[0]
    str_offsets = [struct.unpack_from('<I', txt, 4 + i * 4)[0] for i in range(num_str)]
    strings = []
    for i in range(num_str):
        s_off = str_offsets[i]
        e_off = str_offsets[i+1] if i + 1 < num_str else len(txt)
        strings.append(split_msbt_text(txt[s_off:e_off]))
        
    entries = []
    for (idx, lbl_name), text in zip(labels, strings):
        entries.append((lbl_name, text))
        
    return sec_order, sections, entries

def build_msbt(sec_order, sections, new_entries):
    # new_entries is list of (label, text_with_tags)
    # Assemble new TXT2
    num_str = len(new_entries)
    str_bytes = [assemble_msbt_text(text) for _, text in new_entries]
    
    offsets_table_len = 4 + num_str * 4
    str_offsets = []
    cur_off = offsets_table_len
    for b in str_bytes:
        str_offsets.append(cur_off)
        cur_off += len(b)
        
    new_txt2 = bytearray(struct.pack('<I', num_str))
    for off in str_offsets:
        new_txt2.extend(struct.pack('<I', off))
    for b in str_bytes:
        new_txt2.extend(b)
        
    sections_out = dict(sections)
    sections_out[b'TXT2'] = bytes(new_txt2)
    
    # Compute total size
    total_size = 32
    for magic in sec_order:
        sdata = sections_out[magic]
        total_size += 16 + ((len(sdata) + 15) & ~15)
        
    out = bytearray(b'MsgStdBn\xff\xfe\x00\x00\x01\x03' + struct.pack('<HHI10s', len(sec_order), 0, total_size, b'\x00'*10))
    for magic in sec_order:
        sdata = sections_out[magic]
        out.extend(magic + struct.pack('<I8s', len(sdata), b'\x00'*8))
        out.extend(sdata)
        pad_len = ((len(sdata) + 15) & ~15) - len(sdata)
        out.extend(b'\xab' * pad_len)
    return bytes(out)
