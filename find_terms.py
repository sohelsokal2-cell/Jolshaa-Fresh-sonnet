import re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'F:\Jolshaa Fresh sonnet\events.html', 'rb') as f:
    corr_bytes = f.read()

corr = corr_bytes[2:].decode('utf-16-le')

# Search for partial matches of missing terms
missing_terms = [
    ('সব দেখুন', 'See All'),
    ('প্রযুক্তি', 'Tech'),
    ('কাছাকাছি', 'Near Me'),
    ('সব ক্যাটাগরি', 'All Categories'),
    ('আসন্ন ইভেন্ট', 'Upcoming Events'),
    ('আপনার ইভেন্ট', 'Your Events'),
    ('হোস্টিং', 'Hosting'),
    ('ক্যাটাগরি', 'Category'),
    ('যাচাইকৃত', 'Verified'),
    ('অংশগ্রহণ করছে', 'going'),
    ('টিকিট', 'Ticket'),
    ('বক্তা', 'Speaker'),
    ('ইভেন্ট তৈরি করুন', 'Create Event'),
    ('ইভেন্ট বিবরণ', 'Event Details'),
    ('অবস্থান', 'Location'),
    ('কভার ছবি', 'Cover Photo'),
    ('সার্বজনীন', 'Public'),
    ('ড্যাশবোর্ড', 'Dashboard'),
]

print("=== Searching for missing terms ===")
for bn, en in missing_terms:
    if bn in corr:
        idx = corr.index(bn)
        context = corr[max(0,idx-30):idx+len(bn)+30]
        print("FOUND: " + bn + " (" + en + ") -> ..." + context + "...")
    else:
        parts = bn.split()
        found_partial = False
        if len(parts) > 1:
            for part in parts:
                if len(part) >= 3 and part in corr:
                    idx = corr.index(part)
                    context = corr[max(0,idx-30):idx+len(part)+30]
                    print("  PARTIAL: '" + part + "' from '" + bn + "' (" + en + ") -> ..." + context + "...")
                    found_partial = True
                    break
        if not found_partial:
            print("MISSING: " + bn + " (" + en + ")")

# Let's also look at what Bengali text IS in the sidebar area
print("\n=== Bengali text in sidebar (left side) ===")
sb_start = corr.find('sidebar-left')
if sb_start >= 0:
    sb_content = corr[sb_start:sb_start+5000]
    bengali_in_sb = re.findall(r'[\u0980-\u09FF]+', sb_content)
    for b in bengali_in_sb:
        print("  " + b)

# Check what English text patterns exist for context
print("\n=== English patterns ===")
patterns = ['All Categories', 'Near Me', 'Upcoming', 'Your Events', 'Create Event', 'See All', 'Hosting', 'Verified', 'Ticket', 'Speaker', 'Dashboard', 'Cover Photo', 'Public']
for p in patterns:
    if p.lower() in corr.lower():
        idx = corr.lower().index(p.lower())
        context = corr[max(0,idx-30):idx+len(p)+50]
        print("  FOUND: '" + p + "' -> ..." + context + "...")

# Also look at all Bengali around English "See All" or "see all"
print("\n=== Search for any 'see' patterns ===")
for m in re.finditer(r'[Ss]ee', corr):
    context = corr[max(0,m.start()-50):m.end()+50]
    print("  pos " + str(m.start()) + ": ..." + context + "...")
