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

print("="*60)
print("STATUS CHECK - What is already done vs still needed")
print("="*60)

# 1. newsfeed pd-header
html = read('newsfeed.html')
body = html[html.find('<body'):]
idx = body.find('pd-header')
# Find first HTML element with pd-header (not CSS)
for m in re.finditer(r'<(a|div)[^>]*class="[^"]*pd-header[^"]*"', body):
    print(f"\nnewsfeed pd-header element: <{m.group(1)}> -> {repr(m.group(0)[:120])}")
    break

# 2. newsfeed story-card onclick
cards = re.findall(r'<div[^>]*class="story-card[^-][^"]*"[^>]*>', body)
print(f"\nnewsfeed story-card divs: {len(cards)}")
for c in cards[:3]:
    print(f"  {repr(c[:120])}")

# 3. profile stat chips
html = read('profile.html')
body = html[html.find('<body'):]
chips = re.findall(r'<a[^>]*class="[^"]*stat-chip[^"]*"[^>]*>', body)
print(f"\nprofile stat-chips: {len(chips)}")
for c in chips:
    print(f"  {repr(c[:120])}")

# 4. profile.html - message button
for kw in ['বার্তা পাঠান', 'Send Message', 'message-btn']:
    idx = body.find(kw)
    if idx >= 0:
        print(f"\nprofile message button context ({kw}):")
        # Find the button
        btn = body.rfind('<button', 0, idx+len(kw))
        print(repr(body[btn:idx+len(kw)+20]))
        break

# 5. profile checkin dropdown
for kw in ['চেক-ইন', 'checkins']:
    idx = body.find(kw)
    if idx >= 0:
        print(f"\nprofile checkin context ({kw}):")
        print(repr(body[max(0,idx-100):idx+120]))
        break

# 6. marketplace message seller button
html = read('marketplace.html')
body = html[html.find('<body'):]
for kw in ['বিক্রেতাকে', 'seller-contact', 'chat-seller', 'মেসেজ করুন']:
    idx = body.find(kw)
    if idx >= 0:
        print(f"\nmarketplace seller context ({kw}):")
        btn = body.rfind('<button', 0, idx+len(kw))
        print(repr(body[max(0,btn):idx+len(kw)+30]))
        break

# 7. about.html dropdown items
html = read('about.html')
body = html[html.find('<body'):]
idx = 0
about_dropdowns = []
while True:
    idx = body.find('<a', idx)
    if idx < 0: break
    tag_end = body.find('>', idx)
    tag = body[idx:tag_end+1]
    if 'dropdown-item' in tag and 'href="#"' in tag:
        about_dropdowns.append((idx, tag, body[tag_end+1:tag_end+80]))
    idx = tag_end + 1
print(f"\nabout.html dropdown items with href='#': {len(about_dropdowns)}")
for pos, tag, after in about_dropdowns[:5]:
    print(f"  {repr(tag[:80])} -> {repr(after[:60])}")

# 8. post-detail back button check
html = read('post-detail.html')
print(f"\npost-detail back button present: {'Back to Feed' in html or 'ফিরে যাও' in html}")

print("\n" + "="*60)
print("STATUS CHECK COMPLETE")
print("="*60)
