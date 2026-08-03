import sys, os, re
sys.stdout.reconfigure(encoding='utf-8')
BASE = r"f:\Jolshaa Fresh sonnet"

def read(f):
    with open(os.path.join(BASE, f), 'rb') as fp:
        return fp.read().decode('utf-8', errors='replace')

def write(f, content):
    with open(os.path.join(BASE, f), 'wb') as fp:
        fp.write(content.encode('utf-8'))
    print(f"  [OK] Saved {f}")

# ─── Find forgot link in landing.html ───
html = read('landing.html')
# Skip style section - find <body>
body_idx = html.find('<body')
html_body = html[body_idx:]
idx = html_body.find('forgot')
print("=== landing.html forgot in body ===")
print(repr(html_body[max(0,idx-20):idx+400]))
print()

# ─── Fix it ───
# Try: find <a with href="#" inside a div/p with class containing forgot
# Regex search for forgot-row in body
for m in re.finditer(r'class="forgot-row"', html_body):
    # Get the context from this class to the next </div>
    ctx = html_body[m.start():m.start()+500]
    print("forgot-row HTML context:")
    print(repr(ctx))
    break

print()
# Find all anchors in body with href="#"
for m in re.finditer(r'<a\s[^>]*href="#"[^>]*>', html_body):
    print("anchor:", repr(m.group(0)[:120]))
