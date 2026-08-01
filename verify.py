import re, sys
sys.stdout.reconfigure(encoding='utf-8')

with open(r'F:\Jolshaa Fresh sonnet\events.html', 'rb') as f:
    corr_bytes = f.read()

corr = corr_bytes[2:].decode('utf-16-le')

# Verify key Bengali terms exist in the file
key_terms = {
    'ইভেন্ট': 'Event',
    'জলশা': 'Jolshaa',
    'সব দেখুন': 'See All',
    'ইভেন্ট আবিষ্কার': 'Discover Events',
    'সংগীত': 'Music',
    'খেলাধুলা': 'Sports',
    'সম্প্রদায়': 'Community',
    'শিক্ষা': 'Education',
    'শিল্পকলা': 'Arts & Culture',  # Note: user said 'শিল্প ও সংস্কৃতি' but file has 'শিল্পকলা'
    'প্রযুক্তি': 'Tech',
    'তারিখ': 'Date',
    'জনপ্রিয়': 'Popular',
    'কাছাকাছি': 'Near Me',
    'সব ক্যাটাগরি': 'All Categories',
    'আসন্ন ইভেন্ট': 'Upcoming Events',
    'আপনার ইভেন্ট': 'Your Events',
    'আবিষ্কার': 'Discover',
    'হোস্টিং': 'Hosting',
    'ক্যাটাগরি': 'Category',
    'যাচাইকৃত': 'Verified',
    'অংশগ্রহণ করছে': 'going',
    'আগ্রহী': 'interested',
    'অংশগ্রহণ': 'Attend',
    'টিকিট': 'Ticket',
    'বক্তা': 'Speaker',
    'ভেন্যু': 'Venue',
    'চেক-ইন': 'Check-in',
    'টিম': 'Team',
    'আপডেট': 'Updates',
    'স্পনসর': 'Sponsors',
    'বিস্তারিত': 'Details',
    'ইভেন্ট তৈরি করুন': 'Create Event',
    'ইভেন্ট বিবরণ': 'Event Details',
    'অবস্থান': 'Location',
    'পর্যালোচনা': 'Review',
    'কভার ছবি': 'Cover Photo',
    'গোপনীয়তা': 'Privacy',
    'সার্বজনীন': 'Public',
    'বন্ধু': 'Friends',
    'ব্যক্তিগত': 'Private',
    'ড্যাশবোর্ড': 'Dashboard',
    'ফলো': 'Follow',
    'ফলো করছেন': 'Following',
}

print("=== Bengali Terms Verification ===")
missing = []
found = []
for bn, en in key_terms.items():
    if bn in corr:
        found.append(f"  FOUND: {bn} ({en})")
    else:
        missing.append(f"  MISSING: {bn} ({en})")

for f in found:
    print(f)
for m in missing:
    print(m)

print(f"\nFound: {len(found)}/{len(key_terms)}")
print(f"Missing: {len(missing)}/{len(key_terms)}")

# Check for any garbled/mojibake patterns (like αªçαª¡)
mojibake = re.findall(r'[\u03B1-\u03BF]{2,}', corr)
print(f"\nMojibake patterns found: {len(mojibake)}")
for m in mojibake[:10]:
    print(f"  {m}")

# Check file structure - count HTML tags
title_count = corr.count('<title>')
meta_count = corr.count('<meta')
div_count = corr.count('<div')
section_count = corr.count('<section')
print(f"\n=== Structure ===")
print(f"<title>: {title_count}")
print(f"<meta>: {meta_count}")
print(f"<div>: {div_count}")
print(f"<section>: {section_count}")

# Check if sitemap exists anywhere
if 'সব দেখুন' in corr:
    idx = corr.index('সব দেখুন')
    print(f"\n'সব দেখুন' found at pos {idx}")
    print(f"Context: ...{corr[max(0,idx-50):idx+80]}...")
else:
    print(f"\n'see all' Bengali NOT found")

# Check for English "See All"
see_all_matches = list(re.finditer(r'See All|SEE ALL|see all', corr))
print(f"'See All' English matches: {len(see_all_matches)}")
for m in see_all_matches:
    print(f"  pos {m.start()}: {corr[max(0,m.start()-30):m.end()+30]}")
