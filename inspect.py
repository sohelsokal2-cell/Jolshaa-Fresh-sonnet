import sys, os, re
sys.stdout.reconfigure(encoding='utf-8')
BASE = r"f:\Jolshaa Fresh sonnet"

def read(f):
    with open(os.path.join(BASE, f), 'rb') as fp:
        return fp.read().decode('utf-8', errors='replace')

# 1. landing forgot-row
html = read('landing.html')
idx = html.find('forgot-row')
print("=== landing forgot-row ===")
print(repr(html[idx:idx+400]))
print()

# 2. newsfeed pd-header
html = read('newsfeed.html')
idx = html.find('pd-header')
print("=== newsfeed pd-header ===")
print(repr(html[idx:idx+500]))
print()

# 3. newsfeed story-card HTML
for m in re.finditer(r'<div[^>]*class="story-card', html):
    print("=== newsfeed story-card ===")
    print(repr(html[m.start():m.start()+250]))
    break

# 4. stories.html sidebar
html = read('stories.html')
idx = html.find('sb-nav-item')
print()
print("=== stories sb-nav-item ===")
print(repr(html[max(0,idx-30):idx+300]))

# 5. reels sidebar
html = read('reels.html')
idx = html.find('sb-nav-item')
print()
print("=== reels sb-nav-item ===")
print(repr(html[max(0,idx-30):idx+400]))

# 6. groups create button
html = read('groups.html')
for kw in ['group-create', 'Create Group', 'গ্রুপ তৈরি']:
    idx = html.find(kw)
    if idx >= 0:
        print()
        print(f"=== groups {kw} ===")
        print(repr(html[max(0,idx-100):idx+200]))
        break

# 7. marketplace message seller
html = read('marketplace.html')
for kw in ['messenger.html', 'বিক্রেতাকে', 'Message Seller']:
    idx = html.find(kw)
    if idx >= 0:
        print()
        print(f"=== marketplace {kw} ===")
        print(repr(html[max(0,idx-100):idx+200]))
        break
