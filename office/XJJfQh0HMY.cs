
using System;
using System.Security.Cryptography;
using System.Text;

public class XJJfQh0HMY {
    private static byte[] GQObhG(string password) {
        using (SHA256 sha = SHA256.Create())
            return sha.ComputeHash(Encoding.UTF8.GetBytes(password));
    }

    public static string OjLTiE(string input) {
        byte[] b = Encoding.UTF8.GetBytes(input);
        uint k = 0xDEADF00Du;
        uint v = 0xCAFEBEEFu;
        var sb = new StringBuilder();
        for (int i = 0; i < b.Length; i += 4) {
            uint blk = 0u;
            for (int j = 0; j < 4 && (i + j) < b.Length; j++)
                blk |= (uint)b[i + j] << (j * 8);
            blk ^= v;
            blk += k;
            blk  = (blk << 11) | (blk >> 21);
            v    = blk;
            sb.Append(blk.ToString("X8"));
        }
        return sb.ToString();
    }

    private static uint _seed = 0;
    private static byte Ror8(byte b, int n) { return (byte)((b >> n) | (b << (8 - n))); }
    private static byte Rol8(byte b, int n) { return (byte)((b << n) | (b >> (8 - n))); }

    public static string LsXxaQ(string input, uint seed) {
        _seed = seed;
        var sb = new StringBuilder();
        unchecked {
            foreach (char c in input) {
                byte b = Ror8((byte)c, 3);
                b ^= (byte)(_seed & 0xFFu);
                b = Rol8(b, 5);
                sb.Append(b.ToString("X2"));
                _seed = _seed * 0x6C078965u + 0x12345678u;
            }
        }
        return sb.ToString();
    }

    public static string Pia2wRPUo4iX(string input, uint seed) {
        unchecked { _seed ^= seed; }
        var sb = new StringBuilder();
        unchecked {
            foreach (char c in input) {
                byte b = Rol8((byte)c, 5);
                b ^= (byte)(_seed & 0xFFu);
                b = Ror8(b, 3);
                sb.Append(b.ToString("X2"));
                _seed = _seed * 0x6C078965u + 0x12345678u;
            }
        }
        return sb.ToString();
    }

    public static byte[] HUzqMxVCPuxJ(string base64Ciphertext, string password) {
        using (Aes aes = Aes.Create()) {
            aes.Key     = GQObhG(password);
            aes.IV      = new byte[16];
            aes.Mode    = CipherMode.CBC;
            aes.Padding = PaddingMode.PKCS7;
            byte[] cipher = Convert.FromBase64String(base64Ciphertext);
            return aes.CreateDecryptor().TransformFinalBlock(cipher, 0, cipher.Length);
        }
    }
}
