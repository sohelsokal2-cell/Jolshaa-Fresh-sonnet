import re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'F:\Jolshaa Fresh sonnet\events.html', 'rb') as f:
    corr_bytes = f.read()

corr = corr_bytes[2:].decode('utf-16-le')

# Find all title= attributes
for m in re.finditer(r'title="([^"]+)"', corr):
    val = m.group(1)
    start = max(0, m.start() - 30)
    end = min(len(corr), m.end() + 30)
    context = corr[start:end]
    print(f'pos {m.start()}: title="{val}"  context: ...{context}...')
