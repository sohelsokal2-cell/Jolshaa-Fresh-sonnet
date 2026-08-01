import re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'F:\Jolshaa Fresh sonnet\events.html', 'rb') as f:
    corr_bytes = f.read()

with open(r'F:\Jolshaa Fresh sonnet\temp_orig.html', 'rb') as f:
    orig_bytes = f.read()

corr = corr_bytes[2:].decode('utf-16-le')
orig = orig_bytes[2:].decode('utf-16-le')

# Print both files line by line - focusing on Bengali text
# First, let's extract all Bengali text strings from both files
def extract_bengali_segments(text):
    """Find all sequences of Bengali characters"""
    segments = []
    for m in re.finditer(r'[\u0980-\u09FF\u09CD\u09BC\u09BE\u09BF\u09C0\u09C1\u09C2\u09C3\u09C7\u09C8\u09CB\u09CC\u09D7]+', text):
        segments.append((m.start(), m.end(), m.group()))
    return segments

orig_bengali = extract_bengali_segments(orig)
corr_bengali = extract_bengali_segments(corr)

print(f"Original Bengali segments: {len(orig_bengali)}")
print(f"Corrupted Bengali segments: {len(corr_bengali)}")

# Print all Bengali from original
print("\n=== ORIGINAL Bengali segments ===")
for start, end, text in orig_bengali:
    context_before = orig[max(0,start-30):start].replace('\n', ' ').strip()
    context_after = corr[end:min(len(corr),end+30)].replace('\n', ' ').strip() if end < len(corr) else ''
    print(f"  [{text}] (before: ...{context_before[-20:]})")

print("\n=== CORRUPTED Bengali segments (first 50) ===")
for start, end, text in corr_bengali[:50]:
    context_before = corr[max(0,start-30):start].replace('\n', ' ').strip()
    print(f"  [{text}] (before: ...{context_before[-20:]})")
