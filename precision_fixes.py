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

changes = 0

# ─────────────────────────────────────────────────────────
# Fix landing.html - forgot password link
# ─────────────────────────────────────────────────────────
html = read('landing.html')
# Find the anchor in forgot-row that goes to "#"
if '.forgot-row a' not in html.split('href=')[0][-500:]:
    # Find the HTML link (not CSS)
    # Pattern: <a class="forgot-link" href="#"> or <div class="forgot-row"><a href="#">
    old_patterns = [
        '<div class="forgot-row"><a href="#">',
        '<div class="forgot-row"><a href=\'#\'>',
        'class="forgot-row">\n            <a href="#">',
    ]
    found = False
    for p in old_patterns:
        if p in html:
            new = p.replace('href="#"', 'href="forgot-password.html"').replace("href='#'", "href='forgot-password.html'")
            html = html.replace(p, new, 1)
            found = True
            print(f"  [OK] landing.html forgot link fixed: {repr(p[:60])}")
            break
    if not found:
        # Regex approach - find <a in forgot-row context
        html2 = re.sub(
            r'(class="forgot-row"[^>]*>(?:\s*<[^a][^>]*>)*\s*<a\s+)href="#"',
            r'\1href="forgot-password.html"',
            html
        )
        if html2 != html:
            html = html2
            found = True
            print("  [OK] landing.html forgot link fixed (regex)")
    if not found:
        print("  [WARN] landing.html - forgot link not found, showing context...")
        idx = html.find('forgot-row')
        # Skip CSS section
        html_part = html[3000:]  # skip CSS
        idx2 = html_part.find('forgot')
        print(repr(html_part[max(0,idx2-10):idx2+300]))
    else:
        write('landing.html', html)
        changes += 1

# ─────────────────────────────────────────────────────────
# Fix newsfeed.html - pd-header wrap with <a>
# ─────────────────────────────────────────────────────────
html = read('newsfeed.html')
# Find the HTML pd-header block (not CSS)
# CSS has: .pd-header { display: flex; ...
# HTML has: <div class="pd-header"> or <a class="pd-header"
if '<div class="pd-header">' in html:
    # Replace the div pd-header opening and its closing </div>
    # Strategy: find <div class="pd-header"> ... </div> and replace with <a href>...</a>
    html = re.sub(
        r'<div class="pd-header">(.*?)</div>',
        r'<a href="profile.html" class="pd-header" style="text-decoration:none;">\1</a>',
        html, count=1, flags=re.DOTALL
    )
    print("  [OK] newsfeed.html - pd-header wrapped with <a>")
    write('newsfeed.html', html)
    changes += 1
elif '<a href="profile.html" class="pd-header"' in html:
    print("  [INFO] newsfeed.html - pd-header already linked")
else:
    print("  [WARN] newsfeed.html - pd-header div not found")

# ─────────────────────────────────────────────────────────
# Fix newsfeed.html - story cards onclick (for non-yours cards)
# ─────────────────────────────────────────────────────────
html = read('newsfeed.html')
# Find all <div class="story-card ... that DON'T have onclick already
def add_onclick_story(m):
    tag = m.group(0)
    if 'onclick' in tag:
        return tag
    # Insert onclick before the closing >
    return tag[:-1] + " onclick=\"window.location='stories.html'\">"

html2 = re.sub(r'<div class="story-card[^-][^"]*"[^>]*>', add_onclick_story, html)
if html2 != html:
    cnt = len(re.findall(r"onclick=\"window\.location='stories\.html'\"", html2)) - len(re.findall(r"onclick=\"window\.location='stories\.html'\"", html))
    print(f"  [OK] newsfeed.html - {cnt} story cards got onclick")
    write('newsfeed.html', html2)
    changes += 1

# Also fix See All button
html = read('newsfeed.html')
for old, new in [
    ("window.location='reels.html'", "window.location='stories.html'"),
]:
    # Only for the See all button near stories section
    if "stories-see-all" in html:
        idx = html.find("stories-see-all")
        segment = html[max(0,idx-10):idx+300]
        if "reels.html" in segment:
            html = html[:max(0,idx-10)] + segment.replace("reels.html", "stories.html", 1) + html[max(0,idx-10)+300:]
            print("  [OK] newsfeed.html - See All -> stories.html")
            write('newsfeed.html', html)
            changes += 1

# ─────────────────────────────────────────────────────────
# Fix stories.html - sidebar nav blank items
# ─────────────────────────────────────────────────────────
html = read('stories.html')
# Find sb-nav-items with href="#"
# Let's see the actual HTML
idx = 0
count = 0
found_contexts = []
while True:
    idx = html.find('<a', idx)
    if idx < 0:
        break
    tag_end = html.find('>', idx)
    tag = html[idx:tag_end+1]
    if 'sb-nav-item' in tag and 'href="#"' in tag:
        found_contexts.append((idx, tag, html[tag_end+1:tag_end+100]))
    idx = tag_end + 1

print(f"\n  stories.html sb-nav-items with href='#': {len(found_contexts)}")
for i, (pos, tag, after) in enumerate(found_contexts):
    print(f"    [{i}] {repr(tag[:120])} -> {repr(after[:60])}")

# Fix based on content - typical stories sidebar: Discover, Friends, Saved, Reels
if found_contexts:
    story_fixes = ['reels.html', 'friends.html']  # fallback mapping
    for i, (pos, tag, after) in enumerate(found_contexts[:2]):
        dest = story_fixes[i] if i < len(story_fixes) else '#'
        new_tag = tag.replace('href="#"', f'href="{dest}"', 1)
        html = html[:pos] + new_tag + html[pos+len(tag):]
        print(f"  [OK] stories.html sb-nav-item {i} -> {dest}")
    write('stories.html', html)
    changes += 1

# ─────────────────────────────────────────────────────────
# Fix reels.html - sidebar nav blank items
# ─────────────────────────────────────────────────────────
html = read('reels.html')
idx = 0
found_contexts = []
while True:
    idx = html.find('<a', idx)
    if idx < 0:
        break
    tag_end = html.find('>', idx)
    tag = html[idx:tag_end+1]
    if 'sb-nav-item' in tag and 'href="#"' in tag:
        found_contexts.append((idx, tag, html[tag_end+1:tag_end+120]))
    idx = tag_end + 1

print(f"\n  reels.html sb-nav-items with href='#': {len(found_contexts)}")
for i, (pos, tag, after) in enumerate(found_contexts):
    print(f"    [{i}] {repr(tag[:80])} -> {repr(after[:80])}")

# Map: For You, Trending, Saved, Following
reels_dests = ['reels.html', 'reels.html', 'saved.html', 'friends.html']
if found_contexts:
    for i, (pos, tag, after) in enumerate(found_contexts):
        dest = reels_dests[i] if i < len(reels_dests) else '#'
        new_tag = tag.replace('href="#"', f'href="{dest}"', 1)
        html = html[:pos] + new_tag + html[pos+len(tag):]
        print(f"  [OK] reels.html sb-nav-item {i} -> {dest}")
    write('reels.html', html)
    changes += 1

# ─────────────────────────────────────────────────────────
# Fix pages.html - sidebar nav blank items  
# ─────────────────────────────────────────────────────────
html = read('pages.html')
idx = 0
found_contexts = []
while True:
    idx = html.find('<a', idx)
    if idx < 0:
        break
    tag_end = html.find('>', idx)
    tag = html[idx:tag_end+1]
    if 'sb-nav-item' in tag and 'href="#"' in tag:
        found_contexts.append((idx, tag, html[tag_end+1:tag_end+120]))
    idx = tag_end + 1

print(f"\n  pages.html sb-nav-items with href='#': {len(found_contexts)}")
for i, (pos, tag, after) in enumerate(found_contexts):
    print(f"    [{i}] {repr(after[:100])}")

# All go to pages.html for now
if found_contexts:
    for i, (pos, tag, after) in enumerate(found_contexts):
        new_tag = tag.replace('href="#"', 'href="pages.html"', 1)
        html = html[:pos] + new_tag + html[pos+len(tag):]
        print(f"  [OK] pages.html sb-nav-item {i} -> pages.html")
    write('pages.html', html)
    changes += 1

# ─────────────────────────────────────────────────────────
# Fix groups.html - create group button
# ─────────────────────────────────────────────────────────
html = read('groups.html')
# Find the sb-create-btn or btn with create group text  
idx = html.find('sb-create-btn')
if idx >= 0:
    # Find the button element
    btn_start = html.rfind('<button', 0, idx + 200)
    btn_end = html.find('>', btn_start)
    tag = html[btn_start:btn_end+1]
    if 'onclick' not in tag or 'group-create' not in tag:
        new_tag = tag.replace('<button', "<button onclick=\"window.location='group-create.html'\"", 1)
        html = html[:btn_start] + new_tag + html[btn_end+1:]
        write('groups.html', html)
        print("  [OK] groups.html - sb-create-btn -> group-create.html")
        changes += 1

# ─────────────────────────────────────────────────────────
# Fix marketplace.html - "message seller" button
# ─────────────────────────────────────────────────────────
html = read('marketplace.html')
# Look for contact seller or message seller button
for kw in ['contact-seller', 'seller-msg', 'বিক্রেতাকে মেসেজ', 'বিক্রেতাকে বার্তা', 'Message Seller']:
    idx = html.find(kw)
    if idx >= 0:
        # find button before
        btn_start = html.rfind('<button', 0, idx + 200)
        if btn_start > 0:
            btn_end = html.find('>', btn_start)
            tag = html[btn_start:btn_end+1]
            if 'messenger.html' not in tag and 'onclick' not in tag:
                new_tag = tag.replace('<button', "<button onclick=\"window.location='messenger.html'\"", 1)
                html = html[:btn_start] + new_tag + html[btn_end+1:]
                write('marketplace.html', html)
                print(f"  [OK] marketplace.html - {kw} button -> messenger.html")
                changes += 1
                break

# ─────────────────────────────────────────────────────────
# Fix profile.html - stat chips & messenger button
# ─────────────────────────────────────────────────────────
html = read('profile.html')
changed = False

# Stat chips -> profile-friends.html
def fix_chip(m):
    tag = m.group(0)
    if 'profile-friends.html' in tag:
        return tag
    return tag.replace('href="#"', 'href="profile-friends.html"', 1)

html2 = re.sub(r'<a[^>]*class="[^"]*stat-chip[^"]*"[^>]*>', fix_chip, html)
if html2 != html:
    html = html2
    changed = True
    print("  [OK] profile.html - stat chips -> profile-friends.html")

# "বার্তা পাঠান" button (Send Message) -> messenger.html
# Find button then check text ahead
for kw in ['বার্তা পাঠান', 'Message']:
    idx = html.find(kw)
    while idx >= 0:
        btn_start = html.rfind('<button', 0, idx)
        if btn_start > 0 and idx - btn_start < 200:
            btn_end = html.find('>', btn_start)
            tag = html[btn_start:btn_end+1]
            if 'messenger.html' not in tag and 'onclick' not in tag:
                new_tag = tag.replace('<button', "<button onclick=\"window.location='messenger.html'\"", 1)
                html = html[:btn_start] + new_tag + html[btn_end+1:]
                changed = True
                print(f"  [OK] profile.html - {kw} button -> messenger.html")
                break
        idx = html.find(kw, idx+1)
    break

if changed:
    write('profile.html', html)
    changes += 1

print(f"\n{'='*60}")
print(f"PRECISION FIXES DONE - {changes} files updated")
print(f"{'='*60}")
