#!/usr/bin/env python3
# Ekstrak file XP3
import struct
import os
import zlib

def extract_xp3(filepath, output_dir='extracted'):
    with open(filepath, 'rb') as f:
        # Skip magic (11 bytes) + additional_offset (8 bytes)
        f.seek(11)
        additional_offset = struct.unpack('<Q', f.read(8))[0]
        
        # Pada additional_offset: flag (1 byte)
        f.seek(additional_offset)
        flag = struct.unpack('<B', f.read(1))[0]
        
        if flag & 0x80:
            # Skip 8 bytes reserved, baca index_offset (8 bytes)
            f.read(8)  # reserved
            index_offset = struct.unpack('<Q', f.read(8))[0]
        else:
            # Index langsung mengikuti
            index_offset = additional_offset
        
        # Baca index
        f.seek(index_offset)
        comp_flag = struct.unpack('<B', f.read(1))[0]
        
        if comp_flag == 1:
            comp_size = struct.unpack('<Q', f.read(8))[0]
            orig_size = struct.unpack('<Q', f.read(8))[0]
            index_data = zlib.decompress(f.read(comp_size))
        else:
            index_size = struct.unpack('<Q', f.read(8))[0]
            index_data = f.read(index_size)
        
        # Parse Entry File
        pos = 0
        os.makedirs(output_dir, exist_ok=True)
        
        while pos < len(index_data):
            if pos + 12 > len(index_data):
                break
            
            chunk_name = index_data[pos:pos+4]
            chunk_size = struct.unpack('<Q', index_data[pos+4:pos+12])[0]
            
            if chunk_name != b'File':
                break
            
            entry_data = index_data[pos+12:pos+12+chunk_size]
            
            # Parse sub-chunks
            sub_pos = 0
            name = ''
            segments = []
            
            while sub_pos < len(entry_data):
                if sub_pos + 12 > len(entry_data):
                    break
                sub_name = entry_data[sub_pos:sub_pos+4]
                sub_size = struct.unpack('<Q', entry_data[sub_pos+4:sub_pos+12])[0]
                sub_data = entry_data[sub_pos+12:sub_pos+12+sub_size]
                
                if sub_name == b'info':
                    flags = struct.unpack('<I', sub_data[0:4])[0]
                    name_len = struct.unpack('<H', sub_data[20:22])[0]
                    name = sub_data[22:22+name_len*2].decode('utf-16-le', errors='replace')
                
                elif sub_name == b'segm':
                    seg_pos = 0
                    while seg_pos + 28 <= len(sub_data):
                        is_comp = struct.unpack('<I', sub_data[seg_pos:seg_pos+4])[0]
                        offset = struct.unpack('<Q', sub_data[seg_pos+4:seg_pos+12])[0]
                        orig_sz = struct.unpack('<Q', sub_data[seg_pos+12:seg_pos+20])[0]
                        comp_sz = struct.unpack('<Q', sub_data[seg_pos+20:seg_pos+28])[0]
                        segments.append((is_comp, offset, orig_sz, comp_sz))
                        seg_pos += 28
                
                sub_pos += 12 + sub_size
            
            # Extract file
            if name and segments:
                # Clean name
                clean_name = name.replace('/', os.sep)
                filepath_out = os.path.join(output_dir, clean_name)
                dir_name = os.path.dirname(filepath_out)
                if dir_name:
                    os.makedirs(dir_name, exist_ok=True)
                
                file_data = b''
                for is_comp, offset, orig_sz, comp_sz in segments:
                    f.seek(offset)
                    raw = f.read(comp_sz)
                    if is_comp:
                        try:
                            file_data += zlib.decompress(raw)
                        except:
                            file_data += raw
                    else:
                        file_data += raw
                
                with open(filepath_out, 'wb') as out:
                    out.write(file_data)
                print(f'Extracted: {name} ({len(file_data)} bytes)')
            
            pos += 12 + chunk_size

if __name__ == '__main__':
    extract_xp3('data.xp3')
