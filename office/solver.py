import struct

# Hardcoded target array untuk Flag Part 1 (from decompiled nksCTGRr.aP2xIVo)
aP2xIVo = bytes([
    155, 67, 171, 155, 105, 111, 24, 211, 221, 55, 172, 234, 225, 96, 16, 133,
    21, 200, 143, 43, 232, 226, 75, 98, 34, 19, 128, 215, 122, 185, 124, 75,
    182, 252, 202, 118
])

# Reversing REcPQ3X Algorithm mendapatkan Part 1
def decrypt_part1():
    print("Reversing REcPQ3X Algorithm...")
    
    # Kunci turunan (MachineName & UserName)
    lWC = 0x4b524f57  # "WORK"
    JD_initial = 0x63736946  # "Fisc"

    decrypted_bytes = bytearray()
    
    # Memproses 4 byte sekaligus dari belakang (reverse process)
    # Kita tidak perlu reverse block chaining karena kita bisa simulasikan maju untuk brute-force,
    # atau langsung membalik perhitungannya.
    # Namun cara termudah adalah me-reverse blok per blok dari depan karena JD selalu update.
    
    JD = JD_initial
    for i in range(0, len(aP2xIVo), 4):
        chunk_val = struct.unpack('<I', aP2xIVo[i:i+4])[0]
        
        # Original: 
        # num2 ^= JD
        # num2 = (num2 + lWC) & 0xFFFFFFFF
        # num2 = (num2 << 11) | (num2 >> 21)
        # JD = num2; array[i] = num2
        
        # Kebalikannya:
        # Array value sudah merupakan hasil akhir (num2 akhir)
        final_num2 = chunk_val
        
        # Undo shift: (num2 >> 11) | (num2 << 21)
        orig_num2 = ((final_num2 >> 11) | (final_num2 << 21)) & 0xFFFFFFFF
        
        # Undo addition
        orig_num2 = (orig_num2 - lWC) & 0xFFFFFFFF
        
        # Undo XOR
        orig_num2 = orig_num2 ^ JD
        
        # Update JD for the next block (JD takes the final_num2 value)
        JD = final_num2
        
        decrypted_bytes += struct.pack('<I', orig_num2)

    # String yang kita ekstrak berisi: WORK-PC:Fischer:CBC2026:CBC{b3w4r3
    full_string = decrypted_bytes.decode('utf-8').rstrip('\x00')
    print(f"Decrypted Full Validation String: {full_string}")
    
    # Mengambil bagian flag saja
    flag_part1 = full_string.split(":")[-1]
    print(f"Flag Part 1: {flag_part1}\n")
    return flag_part1

# Decrypting PNG File (Flag Part 2)
def extract_png():
    print("Decrypting Final Payload (PNG) using LCG...")
    
    # Baca file DLL untuk mengambil raw bytes dari MbHGdJbBp96
    # Di dalam file payload.dll, array tersebut terletak di bagian .sdata atau array init
    # Panjangnya adalah 1946 bytes. Kita cari signature header yang terenkripsi.
    
    try:
        with open("payload.dll", "rb") as f:
            dll_data = f.read()
            
        # Karena kita tahu signature PNG (89 50 4E 47), dan LCG XOR pertama:
        # Num3 awal = 0x13d2e31c, mask byte pertama = 0x1C
        # (89 ^ 1C = 95 = 0x95 = 149)
        # Kita bisa langsung mengekstrak array-nya mulai dari 149 212 194...
        
        target_pattern = bytes([149, 212, 194, 243, 113, 110, 246])
        offset = dll_data.find(target_pattern)
        if offset == -1:
            print("Gagal menemukan target array di payload.dll!")
            return
            
        print(f"Ditemukan target obfuscated array pada offset: 0x{offset:x}")
        # Ambil sisa file atau sepanjang 1946 byte
        MbHGdJbBp96 = dll_data[offset:offset+1946]
        
    except FileNotFoundError:
        print("payload.dll tidak ditemukan. Jalankan solver ini di folder yang sama.")
        return

    # Dari proses Part 1, nilai iterasi block pertama menghasilkan 0x13d2e31c
    # Nilai ini diteruskan ke algoritma dekripsi gambar PNG.
    num3 = 0x13d2e31c
    shellcode = bytearray()
    
    for i in range(len(MbHGdJbBp96)):
        b = MbHGdJbBp96[i]
        b ^= (num3 & 0xFF)
        shellcode.append(b)
        # LCG Multiplier dan Increment dari fsGiWrV
        num3 = (num3 * 1812433253 + 305419896) & 0xFFFFFFFF

    with open('flag.png', 'wb') as f:
        f.write(shellcode)
        
    print("Berhasil! Gambar PNG telah diekstrak dan disimpan sebagai 'flag.png'.")
    print("Buka 'flag.png' untuk melihat sisa flag (Part 2) secara visual.")

if __name__ == '__main__':
    print("="*50)
    print(" Solver by N4th0wl")
    print("="*50)
    decrypt_part1()
    extract_png()
