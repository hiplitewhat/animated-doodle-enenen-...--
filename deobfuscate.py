#!/usr/bin/env python3

import ast
import re

def deobfuscate_lua(code):
    # This is a heavily obfuscated Lua script
    # The obfuscation uses:
    # 1. Escaped strings with octal codes
    # 2. Complex mathematical operations
    # 3. Table lookups with computed indices
    # 4. Control flow obfuscation

    # First, let's extract the main obfuscated table
    table_match = re.search(r'local j=\{([^}]+)\}', code)
    if not table_match:
        return "Could not find obfuscation table"

    table_content = table_match.group(1)

    # Split the table entries
    entries = table_content.split('\";\"')

    # Convert octal escapes to characters
    def octal_to_char(octal_str):
        try:
            return chr(int(octal_str, 8))
        except:
            return octal_str

    # Process each entry
    deobfuscated = []
    for entry in entries:
        # Remove quotes and split by escaped characters
        parts = entry.replace('\"', '').split('\\')
        result = ""
        for part in parts:
            if part and part[0].isdigit():
                # Octal escape
                result += octal_to_char(part[:3])
                if len(part) > 3:
                    result += part[3:]
            else:
                result += part
        deobfuscated.append(result)

    return deobfuscated

# Read the file
with open('/vercel/sandbox/Hdbd..+#+$-$/Hwhe', 'r') as f:
    code = f.read()

print("Deobfuscating Lua script...")
result = deobfuscate_lua(code)
print("Deobfuscated strings:")
for i, s in enumerate(result):
    print(f"{i}: {repr(s)}")