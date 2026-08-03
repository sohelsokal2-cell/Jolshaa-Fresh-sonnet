"""Fix profile.html encoding: reverse PowerShell Windows-1252->UTF-8 mojibake"""
path = r"f:\Jolshaa Fresh sonnet\profile.html"

# Build Unicode->byte map for all 256 Windows-1252 code units (including undefined ones)
uni_to_byte = {}
for b in range(256):
    try:
        ch = bytes([b]).decode('cp1252')
    except (UnicodeDecodeError, ValueError):
        ch = chr(b)  # undefined cp1252 bytes map to same C1 control codepoint
    uni_to_byte[ord(ch)] = b

with open(path, "rb") as f:
    raw = f.read()

# Strip BOM
if raw.startswith(b'\xef\xbb\xbf'):
    raw = raw[3:]

s = raw.decode('utf-8')
result = bytearray()
for ch in s:
    cp = ord(ch)
    if cp in uni_to_byte:
        result.append(uni_to_byte[cp])
    else:
        result.extend(ch.encode('utf-8'))

try:
    result.decode('utf-8')
    with open(path, 'wb') as f:
        f.write(result)
    print("SUCCESS: profile.html fixed! Bytes written:", len(result))
except UnicodeDecodeError as e:
    print("FAILED:", e)
