import sys
import base64
import hashlib
from Crypto.Cipher import AES
import xml.etree.ElementTree as ET

def decrypt(b64_cipher, password):
    key = hashlib.sha256(password.encode('utf-8')).digest()
    iv = b'\x00' * 16
    cipher = base64.b64decode(b64_cipher)
    aes = AES.new(key, AES.MODE_CBC, iv)
    decrypted = aes.decrypt(cipher)
    pad_len = decrypted[-1]
    return decrypted[:-pad_len]

tree = ET.parse(r'c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\extracted\xl\sharedStrings.xml')
root = tree.getroot()
ns = {'ns': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
strings = [t.text for t in root.findall('.//ns:t', ns)]

# Concatenate strings 7, 8, 9, 10
b64_cipher = strings[7] + strings[8] + strings[9] + strings[10]

key = 'WORK-PC'
try:
    assembly = decrypt(b64_cipher, key)
    with open('c:/Users/ivand/Documents/Coding/CBDRegionalQuals/Office/payload.dll', 'wb') as f:
        f.write(assembly)
    print('Assembly decrypted successfully!')
except Exception as e:
    print('Decryption failed:', e)
