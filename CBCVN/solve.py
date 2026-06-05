import os
import sys
import subprocess
import ast
from PIL import Image
from Crypto.Cipher import AES
from Crypto.Util import Counter
import numpy as np

def main():
    print("SOLVER")
    
    # Constraintnya ada di validator.tjs
    print("Step 1: Solving linear matrix system mod 2^32 untuk cari intermediate targets...")
    
    mat = [
        11,4,5,1,1,12,13,11,6,4,4,15,7,4,9,12,11,
        7,6,15,7,8,7,12,3,14,2,11,4,7,11,9,13,1,
        13,4,4,3,14,8,2,9,11,11,15,9,15,15,3,6,13,
        3,5,12,4,9,9,13,2,5,7,10,15,2,6,2,9,14,
        11,9,13,2,4,12,8,12,10,12,8,15,6,13,3,1,13,
        8,14,11,10,5,9,6,11,2,2,5,1,6,13,1,10,8,
        1,11,1,11,3,8,2,9,8,12,12,15,15,6,3,6,11,
        10,3,12,9,13,4,14,14,9,15,14,11,2,3,3,12,10,
        1,8,1,9,8,5,7,12,4,14,10,14,15,4,15,8,8,
        1,2,14,8,9,7,3,8,15,10,12,6,4,10,6,9,9,
        5,5,14,14,12,8,15,6,11,8,14,8,4,7,13,6,7,
        11,6,8,3,14,10,3,8,14,11,3,7,2,5,3,4,12,
        14,5,10,9,3,12,11,14,13,13,3,3,7,12,2,11,5,
        7,9,10,14,7,15,14,11,12,10,15,5,8,13,13,2,9,
        4,14,14,6,7,10,13,7,8,5,3,10,4,11,11,13,10,
        15,7,11,7,5,3,4,6,6,3,12,2,13,11,11,15,4,
        9,5,9,7,5,15,9,10,5,12,5,6,14,12,1,9,8
    ]

    targets = [
        4280793965, 4291238433, 13584439, 4287674414, 4292618416,
        60757, 13027779, 4292047440, 3201351, 10659351,
        4292182055, 236606, 4285611962, 4294726203, 4281616791,
        8947256, 4289748968
    ]

    M = np.array(mat, dtype=np.int64).reshape(17, 17)
    T = np.array(targets, dtype=np.int64)

    def solve_mod_power_of_2(M, T, bits):
        n = len(T)
        MOD = 2**bits
        if bits == 1:
            aug = [[int(M[i,j]) % 2 for j in range(n)] + [int(T[i]) % 2] for i in range(n)]
            for col in range(n):
                pivot = None
                for row in range(col, n):
                    if aug[row][col] == 1:
                        pivot = row; break
                if pivot is None: return None
                aug[col], aug[pivot] = aug[pivot], aug[col]
                for row in range(n):
                    if row != col and aug[row][col] == 1:
                        for k in range(n + 1): aug[row][k] ^= aug[col][k]
            return [aug[i][n] for i in range(n)]
        
        half = bits // 2 if bits > 1 else 1
        V_half = solve_mod_power_of_2(M, T, half)
        if V_half is None: return None
        
        MOD_half = 2**half
        MOD_full = 2**(2*half) if 2*half <= bits else 2**bits
        
        residual = []
        for i in range(n):
            s = int(T[i])
            for j in range(n): s -= int(M[i,j]) * V_half[j]
            residual.append(s % MOD_full)
            
        r_div = [r // MOD_half for r in residual]
        delta = solve_mod_power_of_2(M, np.array(r_div), half)
        if delta is None: return None
        
        return [(V_half[i] + delta[i] * MOD_half) % MOD_full for i in range(n)]

    V_solution = solve_mod_power_of_2(M, T, 32)
    print(f"Intermediate targets ketemu")

    # Brute-Force Crack Equation
    print("Step 2: Compiling fast C solver untuk the non-linear equations")
    c_code = f"""
    #include <stdio.h>
    #include <stdint.h>
    #include <stdlib.h>

    typedef uint32_t u32;

    u32 fA(u32 a, u32 b, u32 c, u32 d) {{ return (c & (2*a)) + (a*d ^ (a+b)); }}
    u32 fB(u32 a, u32 b, u32 c, u32 d) {{ return ((b|a)*(d&c)) ^ (a | (c&d)); }}
    u32 fC(u32 a, u32 b, u32 c, u32 d) {{ return (c+a-(b&a)) ^ (c+d*a); }}
    u32 fD(u32 a, u32 b, u32 c, u32 d) {{ return a*c*(b^c) + a + d - c; }}
    u32 fE(u32 a, u32 b, u32 c, u32 d) {{ return ((a^b) & c) * ((c|b) | (c^d)); }}
    u32 fF(u32 a, u32 b, u32 c, u32 d) {{ return ((a^d)|(b*a)) + (c-b) + (c*b); }}
    u32 fG(u32 a, u32 b, u32 c, u32 d) {{ return c - a*b*(a+b); }}
    u32 fH(u32 a, u32 b, u32 c, u32 d) {{ return ((b&d)^a) - (b*b ^ (c-d)); }}
    u32 fI(u32 a, u32 b, u32 c, u32 d) {{ return ((d*c)&d) - ((b-a)^(c&a)); }}
    u32 fJ(u32 a, u32 b, u32 c, u32 d) {{ return ((c^d)|(d*c)) ^ (b*a-b); }}
    u32 fK(u32 a, u32 b, u32 c, u32 d) {{ return ((b^d)^c) + d*d*a; }}
    u32 fL(u32 a, u32 b, u32 c, u32 d) {{ return ((c&b)+c) | ((c*d)|(c-a)); }}
    u32 fM(u32 a, u32 b, u32 c, u32 d) {{ return (c-b-a*c) ^ ((d|b)*(c^b)); }}
    u32 fN(u32 a, u32 b, u32 c, u32 d) {{ return (d^a)*2*d + ((c+b)|b); }}
    u32 fO(u32 a, u32 b, u32 c, u32 d) {{ return a*c*(d&a) - (b|c); }}

    u32 V[17] = {{{", ".join(str(v) + "u" for v in V_solution)}}};

    int C[30];
    #define U(i) C[i]
    #define P(i) C[10+(i)]

    void dfs(int depth) {{
        if (depth == 0) {{
            for (int u2=32; u2<=126; u2++) {{
                U(2) = u2;
                for (int u7=32; u7<=126; u7++) {{
                    U(7) = u7;
                    for (int p4=32; p4<=126; p4++) {{
                        P(4) = p4;
                        for (int p5=32; p5<=126; p5++) {{
                            P(5) = p5;
                            if (fC(U(7), U(2), P(5), P(4)) == V[2] && fJ(U(2), U(7), P(4), P(5)) == V[15]) dfs(1);
                        }}
                    }}
                }}
            }}
        }} else if (depth == 1) {{
            for (int p0=32; p0<=126; p0++) {{
                P(0) = p0;
                for (int p19=32; p19<=126; p19++) {{
                    P(19) = p19;
                    if (fI(P(0), U(7), U(2), P(19)) == V[8]) dfs(2);
                }}
            }}
        }} else if (depth == 2) {{
            for (int u6=32; u6<=126; u6++) {{
                U(6) = u6;
                for (int p16=32; p16<=126; p16++) {{
                    P(16) = p16;
                    for (int u9=32; u9<=126; u9++) {{
                        U(9) = u9;
                        if (fM(U(6), P(16), U(9), P(19)) == V[16]) dfs(3);
                    }}
                }}
            }}
        }} else if (depth == 3) {{
            for (int p17=32; p17<=126; p17++) {{
                P(17) = p17;
                for (int p18=32; p18<=126; p18++) {{
                    P(18) = p18;
                    if (fO(P(16), P(17), P(18), P(19)) == V[14]) {{
                        if (fH(P(16), P(17), P(18), U(6)) == V[7]) dfs(4);
                    }}
                }}
            }}
        }} else if (depth == 4) {{
            for (int u4=32; u4<=126; u4++) {{
                U(4) = u4;
                for (int p10=32; p10<=126; p10++) {{
                    P(10) = p10;
                    if (fJ(U(9), U(4), P(5), P(10)) == V[9]) dfs(5);
                }}
            }}
        }} else if (depth == 5) {{
            for (int p8=32; p8<=126; p8++) {{
                P(8) = p8;
                for (int p9=32; p9<=126; p9++) {{
                    P(9) = p9;
                    if (fE(P(8), U(4), P(9), U(9)) == V[4]) dfs(6);
                }}
            }}
        }} else if (depth == 6) {{
            for (int u8=32; u8<=126; u8++) {{
                U(8) = u8;
                for (int p11=32; p11<=126; p11++) {{
                    P(11) = p11;
                    if (fM(P(8), U(8), P(9), P(11)) == V[12]) dfs(7);
                }}
            }}
        }} else if (depth == 7) {{
            for (int p6=32; p6<=126; p6++) {{
                P(6) = p6;
                for (int u3=32; u3<=126; u3++) {{
                    U(3) = u3;
                    for (int p7=32; p7<=126; p7++) {{
                        P(7) = p7;
                        if (fD(P(6), U(8), U(3), P(7)) == V[3]) dfs(8);
                    }}
                }}
            }}
        }} else if (depth == 8) {{
            for (int p13=32; p13<=126; p13++) {{
                P(13) = p13;
                for (int p14=32; p14<=126; p14++) {{
                    P(14) = p14;
                    for (int p15=32; p15<=126; p15++) {{
                        P(15) = p15;
                        if (fG(P(13), P(14), P(15), U(3)) == V[6]) dfs(9);
                    }}
                }}
            }}
        }} else if (depth == 9) {{
            for (int p12=32; p12<=126; p12++) {{
                P(12) = p12;
                if (fN(P(12), P(14), P(13), P(15)) == V[13]) dfs(10);
            }}
        }} else if (depth == 10) {{
            for (int u0=32; u0<=126; u0++) {{
                U(0) = u0;
                if (fF(P(11), U(0), P(10), P(12)) == V[5]) dfs(11);
            }}
        }} else if (depth == 11) {{
            for (int p1=32; p1<=126; p1++) {{
                P(1) = p1;
                for (int u5=32; u5<=126; u5++) {{
                    U(5) = u5;
                    if (fA(P(1), U(0), U(5), P(0)) == V[0]) dfs(12);
                }}
            }}
        }} else if (depth == 12) {{
            for (int u1=32; u1<=126; u1++) {{
                U(1) = u1;
                for (int p2=32; p2<=126; p2++) {{
                    P(2) = p2;
                    if (fK(U(5), U(1), P(1), P(2)) == V[10]) dfs(13);
                }}
            }}
        }} else if (depth == 13) {{
            for (int p3=32; p3<=126; p3++) {{
                P(3) = p3;
                if (fB(U(6), U(1), P(3), P(2)) == V[1]) dfs(14);
            }}
        }} else if (depth == 14) {{
            if (fL(P(6), P(4), P(3), P(7)) == V[11]) {{
                for (int i=0; i<10; i++) printf("%c", U(i));
                printf("\\n");
                for (int i=0; i<20; i++) printf("%c", P(i));
                printf("\\n");
                exit(0);
            }}
        }}
    }}

    int main() {{
        dfs(0);
        return 0;
    }}
    """
    with open("tmp_solve.c", "w") as f:
        f.write(c_code)
    
    subprocess.run(["gcc", "-O3", "tmp_solve.c", "-o", "tmp_solve"])
    print("Process cari credentials...")
    result = subprocess.run(["./tmp_solve"], capture_output=True, text=True)
    lines = result.stdout.strip().split('\n')
    username = lines[0]
    password = lines[1]
    
    print(f"Credentials: ")
    print(f"        Username: {username}")
    print(f"        Password: {password}")

    # 3. Decrypt flag image pakai AES-CTR
    print("Step 3: Decrypting the flag image pakai AES-CTR...")
    key_str = username + password
    key = key_str[:16].encode('ascii')
    print(f"AES Key: {key}")

    with open('extracted/flag_data.tjs', 'r') as f:
        text = f.read()

    flag_enc_str = text.split('var _FLAG_ENC = [')[1].split('];')[0]
    FLAG_ENC_FULL = ast.literal_eval('[' + flag_enc_str + ']')

    ctr = Counter.new(128, initial_value=0)
    cipher = AES.new(key, AES.MODE_CTR, counter=ctr)
    dec = cipher.decrypt(bytes(FLAG_ENC_FULL))

    fw = 160
    fh = 80
    img = Image.new('RGB', (fw, fh))
    pixels = img.load()

    bidx = 0
    for by in range(fh):
        for bx in range(fw):
            if bidx + 2 < len(dec):
                pixels[bx, by] = (dec[bidx], dec[bidx+1], dec[bidx+2])
                bidx += 3

    img.save('flag.png')
    print(f"Flag successfully tersimpan di 'flag.png'")

    # Cleanup temp files
    os.remove("tmp_solve.c")
    os.remove("tmp_solve")

if __name__ == "__main__":
    main()
