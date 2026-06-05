import sys
sys.stdout.reconfigure(encoding='utf-8')
import base64
import hashlib
from Crypto.Cipher import AES
import xml.etree.ElementTree as ET
import re

def decrypt(b64_cipher, password):
    key = hashlib.sha256(password.encode('utf-8')).digest()
    iv = b'\x00' * 16
    cipher = base64.b64decode(b64_cipher)
    aes = AES.new(key, AES.MODE_CBC, iv)
    decrypted = aes.decrypt(cipher)
    pad_len = decrypted[-1]
    return decrypted[:-pad_len].decode('utf-8')

tree = ET.parse(r'c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\extracted\xl\sharedStrings.xml')
root = tree.getroot()
ns = {'ns': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
strings = [t.text for t in root.findall('.//ns:t', ns)]

key = 'FB11FE0C146FAC'
stage3_ps1 = decrypt(strings[15], key)
with open('c:/Users/ivand/Documents/Coding/CBDRegionalQuals/Office/stage3.ps1', 'w', encoding='utf-8') as f:
    f.write(stage3_ps1)

print('Stage 3 PowerShell script extracted!')

parts = re.findall(r'"([^"]+)"', stage3_ps1.split('@(')[1].split(')')[0])
b64_string = ''.join(parts)
utf16_text = base64.b64decode(b64_string).decode('utf-16-le')

with open('c:/Users/ivand/Documents/Coding/CBDRegionalQuals/Office/stage4.ps1', 'w', encoding='utf-8') as f:
    f.write(utf16_text)
print('Stage 4 PowerShell script extracted!')
