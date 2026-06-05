import base64
import gzip
import re

with open(r'c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\payload.ps1', 'r', encoding='utf-8') as f:
    ps1_code = f.read()

array_content = ps1_code.split('@(')[1].split(')')[0]
parts = re.findall(r'"([^"]+)"', array_content)

# Fragmen-fragmen yang digabung tersebut adalah string base64
# String base64 itu kemudian di-decode
# Hasil decode tersebut berupa teks dengan encoding UTF-16LE

b64_string = ''.join(parts)
utf16_text = base64.b64decode(b64_string).decode('utf-16-le')

print("Decoded UTF-16 text snippet:", utf16_text[:200])

# UTF-16 tersebut adalah sebuah PowerShell script!
with open(r'c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\stage2.ps1', 'w', encoding='utf-8') as f:
    f.write(utf16_text)
print("Saved to stage2.ps1")
