# 🛠️ Jolshaa — AI Correction Plan (Phase by Phase)

> এই plan AI-কে দিয়ে phase by phase correction করার জন্য।
> প্রতিটি phase-এ exact file, line, এবং কী বদলাতে হবে বলা আছে।

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PHASE 1 — AUTH FLOW FIX
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> **লক্ষ্য:** Login → Signup → Email Verify → Onboarding → Newsfeed পুরো chain কাজ করানো

## ✏️ Fix 1.1 — `landing.html` (Forgot Password Link)

**ফাইল:** `f:\Jolshaa Fresh sonnet\landing.html`
**Line:** 408

**বর্তমান:**
```html
<a href="#" class="forgot-link">
```
**হবে:**
```html
<a href="forgot-password.html" class="forgot-link">
```

---

## ✏️ Fix 1.2 — `landing.html` (Logout points to missing login.html — এটা newsfeed এ আছে)

> **Note:** Navbar logout fix Phase 2-এ করা হবে (newsfeed.html)

---

## ✏️ Fix 1.3 — `signup.html` (Terms of Service Link)

**ফাইল:** `f:\Jolshaa Fresh sonnet\signup.html`
**Line:** 686 (approximately — "শর্তাবলী" লিংক)

**বর্তমান:**
```html
href="#"
```
**হবে:** (terms লিংকের জন্য)
```html
href="terms-of-service.html"
```

---

## ✏️ Fix 1.4 — `signup.html` (Privacy Policy Link)

**ফাইল:** `f:\Jolshaa Fresh sonnet\signup.html`
**Line:** 688 (approximately — "গোপনীয়তা নীতি" লিংক)

**বর্তমান:**
```html
href="#"
```
**হবে:**
```html
href="privacy-policy.html"
```

---

## ✏️ Fix 1.5 — `signup.html` (Submit → email-verification.html)

**ফাইল:** `f:\Jolshaa Fresh sonnet\signup.html`
**Line:** 888

**বর্তমান:**
```javascript
setTimeout(function() { window.location = 'newsfeed.html'; }, 800);
```
**হবে:**
```javascript
setTimeout(function() { window.location = 'email-verification.html'; }, 800);
```

---

## ✏️ Fix 1.6 — `email-verification.html` (Success → onboarding.html)

**ফাইল:** `f:\Jolshaa Fresh sonnet\email-verification.html`
**Line:** 269

**বর্তমান:**
```html
<button class="success-continue-btn" onclick="window.location='newsfeed.html'">শুরু করুন</button>
```
**হবে:**
```html
<button class="success-continue-btn" onclick="window.location='onboarding.html'">শুরু করুন</button>
```

---

## ✏️ Fix 1.7 — `email-verification.html` (verifyCode → onboarding)

**ফাইল:** `f:\Jolshaa Fresh sonnet\email-verification.html`
**Line:** 307 (verifyCode function)

> বর্তমানে verifyCode() শুধু success div দেখায়, "শুরু করুন" বাটনই redirect করে।
> Fix 1.6 করলে এটা automatically ঠিক হয়ে যাবে।

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PHASE 2 — NEWSFEED FIX
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> **লক্ষ্য:** newsfeed.html-এর সব ভাঙা বাটন ঠিক করা

## ✏️ Fix 2.1 — `newsfeed.html` (Logout → landing.html)

**ফাইল:** `f:\Jolshaa Fresh sonnet\newsfeed.html`
**Line:** 1016

**বর্তমান:**
```html
<a href="login.html" class="pd-item pd-logout">
```
**হবে:**
```html
<a href="landing.html" class="pd-item pd-logout">
```

---

## ✏️ Fix 2.2 — `newsfeed.html` (Stories "See All" → stories.html)

**ফাইল:** `f:\Jolshaa Fresh sonnet\newsfeed.html`
**Line:** 1201

**বর্তমান:**
```html
<button class="stories-see-all" aria-label="See all stories" onclick="window.location='reels.html'">See all</button>
```
**হবে:**
```html
<button class="stories-see-all" aria-label="See all stories" onclick="window.location='stories.html'">See all</button>
```

---

## ✏️ Fix 2.3 — `newsfeed.html` (Story cards → stories.html)

**ফাইল:** `f:\Jolshaa Fresh sonnet\newsfeed.html`
**Lines:** 1215, 1223, 1231, 1239, 1247, 1255 (প্রতিটি story-card div)

প্রতিটি `<div class="story-card ...">` এ `onclick="window.location='stories.html'"` যোগ করো।

**বর্তমান (example):**
```html
<div class="story-card fresh" role="listitem" tabindex="0" aria-label="রাহেলা বেগমের স্টোরি — ১ ঘণ্টা আগে">
```
**হবে:**
```html
<div class="story-card fresh" role="listitem" tabindex="0" aria-label="রাহেলা বেগমের স্টোরি — ১ ঘণ্টা আগে" onclick="window.location='stories.html'" style="cursor:pointer;">
```
> ⚠️ এটা ৬টি story card-এ apply করতে হবে।

---

## ✏️ Fix 2.4 — `newsfeed.html` (Profile Dropdown Header → profile.html)

**ফাইল:** `f:\Jolshaa Fresh sonnet\newsfeed.html`
**Lines:** 994-1001 (pd-header div)

**বর্তমান:**
```html
<div class="pd-header">
  <div class="pd-avatar">আ</div>
  <div>
    <div class="pd-name">আমিনুল হক</div>
    <div class="pd-link">প্রোফাইল দেখুন · See your profile</div>
  </div>
</div>
```
**হবে:**
```html
<a href="profile.html" class="pd-header" style="text-decoration:none;">
  <div class="pd-avatar">আ</div>
  <div>
    <div class="pd-name">আমিনুল হক</div>
    <div class="pd-link">প্রোফাইল দেখুন · See your profile</div>
  </div>
</a>
```

---

## ✏️ Fix 2.5 — `newsfeed.html` ("Your Story" card → stories.html)

**ফাইল:** `f:\Jolshaa Fresh sonnet\newsfeed.html`
**Line:** 1206

**বর্তমান:**
```html
<div class="story-card-yours" role="listitem" tabindex="0" ...>
```
**হবে:**
```html
<div class="story-card-yours" role="listitem" tabindex="0" ... onclick="window.location='stories.html'" style="cursor:pointer;">
```

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PHASE 3 — PROFILE PAGE FIX
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> **লক্ষ্য:** profile.html-এর সব ভাঙা chip ও dropdown ঠিক করা

## ✏️ Fix 3.1 — `profile.html` (Followers chip)

**ফাইল:** `f:\Jolshaa Fresh sonnet\profile.html`
**যা খুঁজতে হবে:** `href="#"` যেটার text-এ "ফলোয়ার" আছে

**বর্তমান:**
```html
<a href="#" class="stat-chip">
  <span class="stat-num">৩৬৬</span>
  <span class="stat-label">ফলোয়ার</span>
</a>
```
**হবে:**
```html
<a href="profile-friends.html" class="stat-chip">
  <span class="stat-num">৩৬৬</span>
  <span class="stat-label">ফলোয়ার</span>
</a>
```

---

## ✏️ Fix 3.2 — `profile.html` (Following chip)

**বর্তমান:**
```html
<a href="#" ...> ... ফলো করছেন ...
```
**হবে:**
```html
<a href="profile-friends.html" ...> ... ফলো করছেন ...
```

---

## ✏️ Fix 3.3 — `profile.html` (Friends chip)

**বর্তমান:**
```html
<a href="#" ...> ... বন্ধু ...
```
**হবে:**
```html
<a href="profile-friends.html" ...> ... বন্ধু ...
```

---

## ✏️ Fix 3.4 — `profile.html` (চেক-ইন Dropdown Item)

**ফাইল:** `f:\Jolshaa Fresh sonnet\profile.html`
**যা খুঁজতে হবে:** dropdown item যেটায় "চেক-ইন" লেখা আছে

**বর্তমান:**
```html
<a href="#" class="dropdown-item">
  ... চেক-ইন ...
</a>
```
**হবে:**
```html
<a href="checkins.html" class="dropdown-item">
  ... চেক-ইন ...
</a>
```

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PHASE 4 — MESSENGER FIX
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## ✏️ Fix 4.1 — `messenger.html` (Video Call → video-call.html)

**ফাইল:** `f:\Jolshaa Fresh sonnet\messenger.html`
**Line:** 970 (Video Call button)

**বর্তমান:**
```html
<button class="chat-action-btn" aria-label="ভিডিও কল / Video Call" title="ভিডিও কল / Video Call">
```
**হবে:**
```html
<button class="chat-action-btn" aria-label="ভিডিও কল / Video Call" title="ভিডিও কল / Video Call" onclick="window.location='video-call.html'">
```

---

## ✏️ Fix 4.2 — `messenger.html` (Audio Call → future)

> Audio call page নেই তাই এখন toast দেখাবে:

**বর্তমান:**
```html
<button class="chat-action-btn" aria-label="অডিও কল / Audio Call" ...>
```
**হবে:**
```html
<button class="chat-action-btn" aria-label="অডিও কল / Audio Call" ... onclick="showToast('অডিও কল শীঘ্রই আসছে')">
```

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PHASE 5 — STORIES PAGE FIX
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## ✏️ Fix 5.1 — `stories.html` (Sidebar Nav items)

**ফাইল:** `f:\Jolshaa Fresh sonnet\stories.html`
**Line 409:** প্রথম blank sidebar item
**Line 413:** দ্বিতীয় blank sidebar item

**বর্তমান (L409):**
```html
<a href="#" class="sb-nav-item">
```
**হবে:** (context দেখে কোন পেজে যাবে বুঝে ঠিক করো)
```html
<a href="reels.html" class="sb-nav-item">
```

> AI-কে বলো: stories.html এর line 405-420 দেখে দুটো blank sb-nav-item কোথায় যাওয়া উচিত সেটা context অনুযায়ী ঠিক করো।

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PHASE 6 — REELS PAGE FIX
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## ✏️ Fix 6.1 — `reels.html` (Sidebar Nav 4টি blank)

**ফাইল:** `f:\Jolshaa Fresh sonnet\reels.html`
**Lines:** 525, 538, 552, 565

**AI-কে বলো:**
> `reels.html` ফাইলে ৪টি `href="#"` আছে sidebar nav-এ।
> প্রতিটির content দেখে যেটা "ফর ইউ" তাকে `reels.html`, "ট্রেন্ডিং" তাকে `reels.html#trending`, "সেভ করা" তাকে `saved.html`, "ফলো করা" তাকে `friends.html` link দাও।

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PHASE 7 — PAGES PAGE FIX
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## ✏️ Fix 7.1 — `pages.html` (Sidebar Nav 3টি blank)

**ফাইল:** `f:\Jolshaa Fresh sonnet\pages.html`
**Lines:** 470, 481, 492 (approximately)

**AI-কে বলো:**
> `pages.html` ফাইলে ৩টি sidebar nav item `href="#"` আছে।
> context দেখে যেটা "লাইক করা পেজ" তাকে `pages.html`, "ফলো করা" তাকে `pages.html`, "সুপারিশকৃত" তাকে `pages.html` — অথবা যেটা সঠিক মনে হয় সেটা দাও।

---

## ✏️ Fix 7.2 — `pages.html` ("পেজ তৈরি করুন" বাটন)

**ফাইল:** `f:\Jolshaa Fresh sonnet\pages.html`
**যা খুঁজতে হবে:** "পেজ তৈরি করুন" বাটন `href="#"`

> এই মুহূর্তে page creation flow নেই। বাটনে toast দাও:
```html
onclick="showToast('পেজ তৈরির সুবিধা শীঘ্রই আসছে')"
```

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PHASE 8 — POST DETAIL FIX
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## ✏️ Fix 8.1 — `post-detail.html` (Back to newsfeed)

**ফাইল:** `f:\Jolshaa Fresh sonnet\post-detail.html`

**AI-কে বলো:**
> `post-detail.html` এ navbar বা page top-এ একটি "← ফিরে যাও / Back" বাটন/লিংক যোগ করো যেটা `newsfeed.html` এ নিয়ে যাবে।

---

## ✏️ Fix 8.2 — `post-detail.html` (Sidebar Nav blank items)

**ফাইল:** `f:\Jolshaa Fresh sonnet\post-detail.html`
**Line:** 451, 455

**AI-কে বলো:**
> `post-detail.html` এ line 451 এবং 455-এর কাছে ২টি `href="#"` sidebar nav item আছে। Context দেখে সঠিক page-এ link দাও।

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PHASE 9 — ABOUT PAGE FIX
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## ✏️ Fix 9.1 — `about.html` (Dropdown Items)

**ফাইল:** `f:\Jolshaa Fresh sonnet\about.html`
**Lines:** 577, 581, 585

**AI-কে বলো:**
> `about.html` line 577, 581, 585-এ ৩টি `href="#"` dropdown item আছে।
> প্রতিটির content দেখে সঠিক page link দাও।

---

## ✏️ Fix 9.2 — `about.html` (Contact Links)

**ফাইল:** `f:\Jolshaa Fresh sonnet\about.html`
**Lines:** 917, 926, 935, 946, 955

**AI-কে বলো:**
> `about.html` এ ৫টি contact-link-row `href="#"` আছে।
> প্রতিটির content দেখে (email, phone, address, social media) সঠিক `href="mailto:..."` বা `href="tel:..."` বা real URL দাও। যদি placeholder হয় তাহলে `href="#"` রাখতে পারো কিন্তু `target="_blank"` যোগ করো।

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PHASE 10 — PROFILE SUB-PAGES FIX
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> **৮টি পেজ** — প্রতিটিতে ১টি করে blank dropdown item

**পেজগুলো:**
- `profile-friends.html` (Line 381)
- `profile-events.html`
- `profile-groups.html`
- `profile-photos.html`
- `profile-reels.html`
- `profile-reviews.html`
- `profile-lock.html`
- `profile-manage-sections.html`

**AI-কে বলো (প্রতিটি পেজের জন্য):**
> `[পেজ নাম]` ফাইলে একটি `<a class="dropdown-item" href="#">` আছে।
> Line 381 (বা কাছাকাছি) এ। Content দেখে সঠিক page এ link দাও অথবা যদি action হওয়ার কথা হয় তাহলে onclick যোগ করো।

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PHASE 11 — FACTCHECK FIX
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━

## ✏️ Fix 11.1 — `factcheck.html` (Source links)

**ফাইল:** `f:\Jolshaa Fresh sonnet\factcheck.html`
**Lines:** 451, 455, 528, 592, 665, 725

> এগুলো modal-opener links — `href="#"` এ `onclick="openSourceModal(this);return false"` আছে।
> এগুলো intentional — **fix করার দরকার নেই।** ✅ Already working.

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PHASE 12 — LOGOUT FIX (সব পেজে)
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> `login.html` নামে কোনো ফাইল নেই — `landing.html` ব্যবহার করতে হবে

**AI-কে বলো:**
> নিচের সব পেজে `href="login.html"` বা `window.location='login.html'` খুঁজে `landing.html` দিয়ে replace করো:

```
newsfeed.html
profile.html
messenger.html
notifications.html
settings.html
groups.html
events.html
reels.html
marketplace.html
watch.html
friends.html
saved.html
search.html
post-detail.html
stories.html
pages.html
sahajjo.html
```

**Command (AI চালাতে পারবে):**
```powershell
Get-ChildItem "f:\Jolshaa Fresh sonnet\*.html" | ForEach-Object {
    (Get-Content $_.FullName -Raw) -replace 'login\.html', 'landing.html' | Set-Content $_.FullName
}
```

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# PHASE 13 — COSMETIC IMPROVEMENTS
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
> এগুলো optional কিন্তু user experience ভালো করবে

## ✏️ Fix 13.1 — `notifications.html` (Notification clicks)

**AI-কে বলো:**
> `notifications.html` এ notification items click করলে সঠিক page এ যাওয়ার জন্য:
> - Like/Comment notification → `post-detail.html`
> - Friend request notification → `friends.html`
> - Group notification → `group-detail.html`
> Notification items এ onclick যোগ করো।

---

## ✏️ Fix 13.2 — `friends.html` (Friend card → profile)

**AI-কে বলো:**
> `friends.html` এ friend card গুলো click করলে `profile.html` এ যাওয়া উচিত।
> প্রতিটি friend card div বা wrapper এ `onclick="window.location='profile.html'"` যোগ করো।

---

## ✏️ Fix 13.3 — `groups.html` ("নতুন গ্রুপ তৈরি" বাটন)

**AI-কে বলো:**
> `groups.html` এ "নতুন গ্রুপ তৈরি করুন" বাটনটি খুঁজে `onclick="window.location='group-create.html'"` যোগ করো।

---

## ✏️ Fix 13.4 — `marketplace.html` ("বিক্রেতাকে মেসেজ করুন" বাটন)

**AI-কে বলো:**
> `marketplace.html` এর product detail modal এ "বিক্রেতাকে মেসেজ করুন" বাটনে `onclick="window.location='messenger.html'"` যোগ করো।

---

## ✏️ Fix 13.5 — `search.html` (Result items → real pages)

**AI-কে বলো:**
> `search.html` এ People result items click করলে `profile.html` এ, Group items click করলে `group-detail.html` এ যাওয়ার জন্য onclick যোগ করো।

---

## ✏️ Fix 13.6 — `profile.html` (বার্তা পাঠান বাটন)

**AI-কে বলো:**
> `profile.html` এ "বার্তা পাঠান" বাটনে `onclick="window.location='messenger.html'"` যোগ করো।

---

# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━
# 📋 SUMMARY — Phase কী কী Fix করে
# ━━━━━━━━━━━━━━━━━━━━━━━━━━━━

| Phase | ফাইল | কী Fix হবে |
|-------|------|-----------|
| **Phase 1** | `landing`, `signup`, `email-verification` | পুরো Auth Flow chain |
| **Phase 2** | `newsfeed` | Logout, Stories, Profile dropdown |
| **Phase 3** | `profile` | Followers chips, চেক-ইন dropdown |
| **Phase 4** | `messenger` | Video Call বাটন |
| **Phase 5** | `stories` | Sidebar nav 2টি |
| **Phase 6** | `reels` | Sidebar nav 4টি |
| **Phase 7** | `pages` | Sidebar nav 3টি + Create |
| **Phase 8** | `post-detail` | Back button + sidebar 2টি |
| **Phase 9** | `about` | Dropdown 3টি + Contact links 5টি |
| **Phase 10** | Profile sub-pages (৮টি) | Dropdown item 1টি each |
| **Phase 11** | `factcheck` | ✅ কিছু করার নেই |
| **Phase 12** | সব পেজ | login.html → landing.html |
| **Phase 13** | Multiple | Cosmetic improvements |

---

## 🤖 AI-কে কীভাবে দেবে?

**প্রতিটি Phase আলাদাভাবে AI-তে পেস্ট করো।**

Example prompt template:
```
আমার Jolshaa project এ নিচের changes করো:

[Phase X এর content পেস্ট করো]

ফাইল location: f:\Jolshaa Fresh sonnet\
```

---

*Plan তৈরি: Antigravity AI | মোট ৭৯টি HTML পেজ বিশ্লেষণের ভিত্তিতে*
