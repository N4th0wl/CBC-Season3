import sys
sys.stdout.reconfigure(encoding='utf-8')
import base64
import re

with open('c:/Users/ivand/Documents/Coding/CBDRegionalQuals/Office/stage5.ps1', 'r', encoding='utf-8') as f:
    stage5_ps1 = f.read()

parts = re.findall(r'"([^"]+)"', stage5_ps1.split('@(')[1].split(')')[0])
b64_string = ''.join(parts)
utf16_text = base64.b64decode(b64_string).decode('utf-16-le')

with open('c:/Users/ivand/Documents/Coding/CBDRegionalQuals/Office/stage6.ps1', 'w', encoding='utf-8') as f:
    f.write(utf16_text)
print('Stage 6 PowerShell script extracted!')
