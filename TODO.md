# Joishaa Newsfeed — Create Post Fix Plan

## Task: newsfeed.html - Create Post এর সব অপশন কাজ করানো

### Problems Found (১০টি সমস্যা)
- [x] 1. Audit complete (newsfeed.html fully read)
- [x] 2. AI_INSTRUCTIONS.md read
- [x] 3. Plan created

### Fixes to Apply in newsfeed.html (JS + HTML)
- [x] 1. **Poll Vote রেন্ডার** — পোল অপশন পোস্টে দেখা যাচ্ছে না → `prependPostToFeed`-এ পোল HTML যোগ করতে হবে + `votePoll()` ফাংশন
- [x] 2. **Emergency সাহায্য চাই** — রক্তের গ্রুপ ও ফোন নম্বর পোস্টে দেখানো হয় না → পোস্টে যোগ করতে হবে
- [x] 3. **Background Theme** — থিম পোস্টে প্রয়োগ হয় না → পোস্ট কার্ডে গ্রেডিয়েন্ট ব্যাকগ্রাউন্ড প্রয়োগ
- [x] 4. **Privacy** — পোস্টে সবসময় "Public" হার্ডকোডেড → সিলেক্ট করা প্রাইভেসি পোস্টে দেখানো
- [x] 5. **উপরের Photo/Video বাটন** — কাজ করে না → মোডাল খোলা + মিডিয়া পিক
- [x] 6. **ভিডিও পোস্ট** — `<img>` দিয়ে রেন্ডার হয় → `<video>` দিয়ে রেন্ডার + FileReader data URL
- [x] 7. **GIF গ্রিড** — সব একই ছবি → ৪টি আলাদা GIF/ছবি
- [x] 8. **ডুপ্লিকেট file input ID** — `composerMediaInput` দুইবার → নিচেরটা মুছে ফেলা
- [x] 9. **Bengali/English React কাউন্ট** — `.rx-num` সংখ্যা ভুল → NaN বাগ ফিক্স
- [x] 10. **Composer state রিসেট** — সাবমিটের পর থিম, পোল, ইমার্জেন্সি, প্রাইভেসি রিসেট হয় না → রিসেট ফাংশন

### Additional Improvements
- [x] 11. XSS escape ফাংশন (`esc()`) যোগ — HTML ইনজেকশন সুরক্ষা
- [x] 12. `deletePost`-এ localStorage আপডেট
- [x] 13. Emergency পোস্টে ফোন নম্বর রিকোয়ার্ড ভ্যালিডেশন
- [x] 14. Poll votes localStorage-এ সংরক্ষণ
- [x] 15. Post card instruction অনুযায়ী HTML structure ঠিক রাখা

### Bug Fixes Applied (বাগ ফিক্স)
- [x] `isPollCreator` ডুপ্লিকেট ঘোষণা ঠিক করা হয়েছে
- [x] `submitComment`-এ XSS ঝুঁকি ঠিক (`esc(text)`)
- [x] `votePoll`-এ অপ্রয়োজনীয় `totalEl` ভেরিয়েবল মুছে ফেলা
- [x] মিডিয়া URL-এ XSS ঝুঁকি ঠিক (`esc(post.mediaUrl)`)
- [x] `openShareModal` এখন পূর্ণাঙ্গ শেয়ার মোডাল খোলে (টাইমলাইন, মেসেঞ্জার, লিংক কপি)
- [x] Escape key handler-এ shareModal বন্ধ করার কোড যোগ

### Test Checklist
- [ ] পোল তৈরি + ভোট দেওয়া যায়
- [ ] Emergency পোস্টে রক্তের গ্রুপ + ফোন দেখা যায়
- [ ] ব্যাকগ্রাউন্ড থিম পোস্টে প্রয়োগ হয়
- [ ] Privacy পোস্টে দেখায়
- [ ] Photo/Video ทั้ง উপরে ও মোডালে কাজ করে
- [ ] ভিডিও চলে
- [ ] GIF ৪ রকম
- [ ] React/কমেন্ট কাউন্ট ঠিক
- [ ] সাবমিটের পর সব রিসেট হয়
- [ ] খোলা browser-এ সব কাজ করে
