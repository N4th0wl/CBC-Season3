import struct

# Constants dari c[3]
c3_data = bytes.fromhex(
    "b42e08332a0ddc22cf6579a0a6f58e1c"
    "d267846906e3f29b323359e784a1d94c"
    "69c2e329ed95175545e22618fe0ff7f5"
    "d76f2a75080f338bf014af1e4ebcfc2c"
    "b68887228bb978b24956f8c850687cd0"
    "3f42541cadc6514a1d81bb0c7aff5825"
    "ddf67e79feef40077aa01f66942ad5c1"
    "141e12170c13131806191b0b0d151a0c"
    "1e0a0d170719161c"
)

c3 = [struct.unpack_from('<I', c3_data, i)[0] for i in range(0, 112, 4)]
sh = list(c3_data[112:])

def ror(val, shift):
    shift = shift % 32
    return ((val >> shift) | (val << (32 - shift))) & 0xffffffff

def rol(val, shift):
    shift = shift % 32
    return ((val << shift) | (val >> (32 - shift))) & 0xffffffff

# Target Value nantinya
target_W0 = c3[0] # S6
target_W1 = c3[1] # S12
target_W2 = c3[2] # S18
target_W3 = c3[3] # S24

XOR_CONST = 0x8008b00b

def reverse_step_rol(S_next, const_idx, shift):
    # S_next = ROL(S, shift) ^ c3[idx] ^ XOR_CONST
    S = S_next ^ c3[const_idx] ^ XOR_CONST
    return ror(S, shift)

def reverse_step_ror(S_next, const_idx, shift):
    # S_next = ROR(S, shift) ^ c3[idx] ^ XOR_CONST
    S = S_next ^ c3[const_idx] ^ XOR_CONST
    return rol(S, shift)

# Reverse dari block 0 (S6 back ke W0)
S6 = target_W0
S5 = reverse_step_rol(S6, 9, sh[5])  # Ingat kalau, const_idx is 9 (0x24)
S4 = reverse_step_ror(S5, 8, sh[4])  # 8 (0x20)
S3 = reverse_step_rol(S4, 7, sh[3])  # 7 (0x1c)
S2 = reverse_step_ror(S3, 6, sh[2])  # 6 (0x18)
S1 = reverse_step_rol(S2, 5, sh[1])  # 5 (0x14)
S0 = reverse_step_ror(S1, 4, sh[0])  # 4 (0x10)

W0 = S0 ^ 0xb00b800b

# Reverse dari block 1 (S12 back ke W1)
S12 = target_W1
S11 = reverse_step_rol(S12, 15, sh[11]) # 15 (0x3c)
S10 = reverse_step_ror(S11, 14, sh[10]) # 14 (0x38)
S9  = reverse_step_rol(S10, 13, sh[9])  # 13 (0x34)
S8  = reverse_step_ror(S9,  12, sh[8])  # 12 (0x30)
S7  = reverse_step_rol(S8,  11, sh[7])  # 11 (0x2c)
S6_block1 = reverse_step_ror(S7, 10, sh[6]) # 10 (0x28)

W1_new = S6_block1
W1 = W1_new ^ target_W0

# Reverse block 2 (S18 back ke W2)
S18 = target_W2
S17 = reverse_step_rol(S18, 21, sh[17]) # 21 (0x54)
S16 = reverse_step_ror(S17, 20, sh[16]) # 20 (0x50)
S15 = reverse_step_rol(S16, 19, sh[15]) # 19 (0x4c)
S14 = reverse_step_ror(S15, 18, sh[14]) # 18 (0x48)
S13 = reverse_step_rol(S14, 17, sh[13]) # 17 (0x44)
S12_block2 = reverse_step_ror(S13, 16, sh[12]) # 16 (0x40)

W2_new = S12_block2
W2 = W2_new ^ target_W1

# Reverse block 3 (S24 back to W3)
S24 = target_W3
S23 = reverse_step_rol(S24, 27, sh[23]) # 27 (0x6c)
S22 = reverse_step_ror(S23, 26, sh[22]) # 26 (0x68)
S21 = reverse_step_rol(S22, 25, sh[21]) # 25 (0x64)
S20 = reverse_step_ror(S21, 24, sh[20]) # 24 (0x60)
S19 = reverse_step_rol(S20, 23, sh[19]) # 23 (0x5c)
S18_block3 = reverse_step_ror(S19, 22, sh[18]) # 22 (0x58)

W3_new = S18_block3
W3 = W3_new ^ target_W2

print(f"W0: {hex(W0)}")
print(f"W1: {hex(W1)}")
print(f"W2: {hex(W2)}")
print(f"W3: {hex(W3)}")

# Convert ke Bytes dan coba decode sebagai ASCII
flag = struct.pack('<IIII', W0, W1, W2, W3)
print("Flag bytes:", flag)
try:
    print("Flag:", flag.decode())
except:
    pass
