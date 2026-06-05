import struct

# Inisialisasi Konstanta Magic Words (c3)
c3_str = [
    0x33082eb4, 0xdc220d2a, 0xa07965cf, 0x1c8ef5a6, 
    0x698467d2, 0x9bf2e306, 0xe7593332, 0x4cd9a184, 
    0x29e3c269, 0x551795ed, 0x1826e245, 0xf5f70ffe, 
    0x752a6fd7, 0x8b330f08, 0x1eaf14f0, 0x2cfcbc4e, 
    0x228788b6, 0xb278b98b, 0xc8f85649, 0xd07c6850, 
    0x1c54423f, 0x4a51c6ad, 0xcbb811d, 0x2558ff7a, 
    0x797ef6dd, 0x740effe, 0x661fa07a, 0xc1d52a94
]

# Konstanta shift (pergeseran bit) yang diekstrak langsung sebagai integer.
sh = [
    20, 30, 18, 23, 12, 19, 19, 24, 6, 25, 27, 11, 
    13, 21, 26, 12, 30, 10, 13, 23, 7, 25, 22, 28
]

c3 = c3_str

# Fungsi Utilitu Bitwise
# Fungsi untuk memutar bit ke kanan (Rotate Right)
def ror(val, shift):
    shift = shift % 32
    return ((val >> shift) | (val << (32 - shift))) & 0xffffffff

# Fungsi untuk memutar bit ke kiri (Rotate Left)
def rol(val, shift):
    shift = shift % 32
    return ((val << shift) | (val >> (32 - shift))) & 0xffffffff

# Target akhir dari ciphertext (state dari tiap 4 blok enkripsi)
target_W0 = c3[0]
target_W1 = c3[1]
target_W2 = c3[2]
target_W3 = c3[3]

# Nilai XOR rahasia (magic value) yang digunakan pada algoritma
XOR_CONST = 0x8008b00b

# Fungsi untuk membalikkan langkah enkripsi: (Aslinya ROL, kita balik jadi ROR)
def reverse_step_rol(S_next, const_idx, shift):
    S = S_next ^ c3[const_idx] ^ XOR_CONST
    return ror(S, shift)

# Fungsi untuk membalikkan langkah enkripsi: (Aslinya ROR, kita balik jadi ROL)
def reverse_step_ror(S_next, const_idx, shift):
    S = S_next ^ c3[const_idx] ^ XOR_CONST
    return rol(S, shift)

# Dekripsi Blok 0 (Mendapatkan W0)
S6 = target_W0
S5 = reverse_step_rol(S6, 9, sh[5])
S4 = reverse_step_ror(S5, 8, sh[4])
S3 = reverse_step_rol(S4, 7, sh[3])
S2 = reverse_step_ror(S3, 6, sh[2])
S1 = reverse_step_rol(S2, 5, sh[1])
S0 = reverse_step_ror(S1, 4, sh[0])

# XOR untuk inisialisasi awal mendapatkan W0
W0 = S0 ^ 0xb00b800b

# Dekripsi Blok 1 (Mendapatkan W1)
S12 = target_W1
S11 = reverse_step_rol(S12, 15, sh[11])
S10 = reverse_step_ror(S11, 14, sh[10])
S9  = reverse_step_rol(S10, 13, sh[9])
S8  = reverse_step_ror(S9,  12, sh[8])
S7  = reverse_step_rol(S8,  11, sh[7])
S6_block1 = reverse_step_ror(S7, 10, sh[6])

W1_new = S6_block1
# Un-chaining dari blok sebelumnya (mirip dekripsi algoritma CBC)
W1 = W1_new ^ target_W0

# Dekripsi Blok 2 (Mendapatkan W2)

S18 = target_W2
S17 = reverse_step_rol(S18, 21, sh[17])
S16 = reverse_step_ror(S17, 20, sh[16])
S15 = reverse_step_rol(S16, 19, sh[15])
S14 = reverse_step_ror(S15, 18, sh[14])
S13 = reverse_step_rol(S14, 17, sh[13])
S12_block2 = reverse_step_ror(S13, 16, sh[12])

W2_new = S12_block2
# Un-chaining dari blok 1
W2 = W2_new ^ target_W1

# Dekripsi Blok 3 (Mendapatkan W3)
S24 = target_W3
S23 = reverse_step_rol(S24, 27, sh[23])
S22 = reverse_step_ror(S23, 26, sh[22])
S21 = reverse_step_rol(S22, 25, sh[21])
S20 = reverse_step_ror(S21, 24, sh[20])
S19 = reverse_step_rol(S20, 23, sh[19])
S18_block3 = reverse_step_ror(S19, 22, sh[18])

W3_new = S18_block3
# Un-chaining dari blok 2
W3 = W3_new ^ target_W2

# Output Hasil Konversi
# Konversi kembali 4 buah integer 32-bit (little-endian) ke byte string (16 bytes total)
flag = struct.pack('<IIII', W0, W1, W2, W3)
print("Flag bytes:", flag)
try:
    # Decode array byte menjadi teks string ASCII untuk melihat isi flag
    print("Flag:", flag.decode())
except:
    pass
