# 🚀 Jolshaa — Frontend Build Master Prompt

> **এই ফাইলটা প্রতিটি AI session শুরুতে দাও — সাথে `AI_INSTRUCTIONS.md` ফাইলটাও একই ফোল্ডারে/একই সেশনে দিতে হবে, এটা ছাড়া এই ফাইল একা সম্পূর্ণ না।**
> AI নিজেই বুঝবে কোথা থেকে কাজ শুরু করতে হবে। তোমাকে কিছু বলতে হবে না।

**⚠️ প্রয়োজনীয় ৩টা ফাইল (তিনটাই প্রজেক্ট রুটে থাকতে হবে):**
1. `AI_INSTRUCTIONS.md` — বেস নিয়ম (tech stack, breaking-change policy, অস্পষ্ট হলে প্রশ্ন করার নিয়ম, কোড স্টাইল)
2. `BUILD_PROMPT.md` — এই ফাইল, ৮৪-পেজের phase plan ও route mapping
3. `PROGRESS.md` — কোথায় কাজ থেমে আছে তার ট্র্যাকার

---

## ⚡ SESSION START COMMAND (প্রতিবার এটাই paste করো)

```
তুমি Jolshaa প্রজেক্টের React frontend build করছো।

প্রথমে AI_INSTRUCTIONS.md পড়ো (এটাই চূড়ান্ত বেস নিয়ম — tech stack বদলানো যাবে না,
breaking change হলে আগে জিজ্ঞেস করবে, অস্পষ্ট নির্দেশনায় অনুমান না করে প্রশ্ন করবে)।
তারপর BUILD_PROMPT.md পড়ো (phase plan ও route mapping)।
তারপর PROGRESS.md পড়ো (এখন পর্যন্ত কতটুকু হয়েছে)।

দুই ফাইলের নিয়মে কোনো দ্বন্দ্ব থাকলে AI_INSTRUCTIONS.md-কে priority দেবে
(যেমন ফোল্ডার স্ট্রাকচার নিয়ে — নিশ্চিত না হলে আমাকে জিজ্ঞেস করবে, নিজে থেকে বেছে নেবে না)।

PROGRESS.md না থাকলে নতুন session — Phase 0 থেকে শুরু।
PROGRESS.md থাকলে সেখানে যেটা "next" লেখা সেটা থেকে শুরু করো।

কাজ শুরু করার আগে বলো: "Resuming from: [phase/page name]" বা "Fresh start: Phase 0"।
তারপর কোনো প্রশ্ন ছাড়াই কাজ শুরু করো — তবে breaking change বা অস্পষ্টতা থাকলে
AI_INSTRUCTIONS.md-এর নিয়ম অনুযায়ী আগে জিজ্ঞেস করবে।
```

---

## 📋 প্রজেক্ট পরিচিতি

- **নাম:** Jolshaa
- **ধরন:** বাংলাদেশ-কেন্দ্রিক সোশ্যাল মিডিয়া (Facebook-style)
- **Source:** `f:\Jolshaa Fresh sonnet\` ফোল্ডারে ৮৪টি complete HTML prototype ফাইল আছে
- **Target:** সেই HTML গুলো React component-এ convert করা (design হুবহু একই রাখতে হবে)
- **Total pages:** 84

---

## 🛠️ Tech Stack (পরিবর্তন করা যাবে না)

| Layer | Technology |
|---|---|
| Frontend framework | React 18 + Vite |
| Routing | React Router v6 |
| Styling | Custom CSS (existing style blocks copy করা) |
| State management | React useState / useContext (প্রথমে) |
| Auth | Supabase Auth (Phase শেষে integrate করবো) |
| Database | Supabase (PostgreSQL) |
| Real-time | Supabase Realtime |
| Hosting | Vercel |

---

## 📁 প্রজেক্ট ফোল্ডার স্ট্রাকচার (এই structure তৈরি করবে)

```
jolshaa-frontend/
├── public/
│   └── images/          ← source থেকে copy
├── src/
│   ├── main.jsx
│   ├── App.jsx          ← all routes এখানে
│   ├── styles/
│   │   ├── variables.css    ← f:\Jolshaa Fresh sonnet\variables.css হুবহু copy
│   │   └── global.css       ← body, reset, font imports
│   ├── components/
│   │   ├── Navbar/
│   │   ├── Sidebar/
│   │   └── common/      ← shared small components
│   └── pages/
│       ├── Auth/
│       │   ├── Landing.jsx + Landing.css
│       │   ├── Signup.jsx + Signup.css
│       │   ├── EmailVerification.jsx + EmailVerification.css
│       │   ├── Onboarding.jsx + Onboarding.css
│       │   ├── ForgotPassword.jsx + ForgotPassword.css
│       │   └── ResetPassword.jsx + ResetPassword.css
│       ├── Core/
│       │   ├── Newsfeed.jsx + Newsfeed.css
│       │   ├── Profile.jsx + Profile.css
│       │   ├── Messenger.jsx + Messenger.css
│       │   ├── Notifications.jsx + Notifications.css
│       │   ├── Search.jsx + Search.css
│       │   └── Settings.jsx + Settings.css
│       ├── Social/        ← groups, events, stories, reels, marketplace, etc.
│       ├── ProfileSub/    ← profile-friends, profile-events, etc.
│       ├── Creator/       ← creator studio, earnings, ads, etc.
│       ├── Special/       ← sahajjo, emergency, checkins, etc.
│       ├── Legal/         ← terms, privacy, cookie, etc.
│       ├── Admin/         ← admin panel pages
│       └── Errors/        ← 404, 500
├── package.json
├── vite.config.js
└── PROGRESS.md          ← AI এটা নিজে update করবে
```

---

## 🔄 CSS Strategy (AI সিদ্ধান্ত নিয়েছে)

**Rule:** প্রতিটি page-এর HTML ফাইলের `<style>` block → হুবহু copy → `PageName.css` ফাইল।

```jsx
// PageName.jsx
import './PageName.css';
```

- CSS variables (--teal, --coral, etc.) `variables.css` থেকে আসবে — কোনো change নেই
- Tailwind বা inline style নতুন করে লিখবে না
- Design pixel-perfect রাখতে হবে — নতুন করে ডিজাইন করবে না

---

## 🗺️ HTML → JSX Conversion Rules

1. `class=` → `className=`
2. `for=` → `htmlFor=`
3. Self-closing tags: `<img>`, `<input>`, `<br>`, `<hr>` → trailing `/>`
4. `onclick="fn()"` → `onClick={fn}`
5. `window.location='page.html'` → `navigate('/page')` (React Router)
6. `href="page.html"` → `<Link to="/page">` বা `navigate('/page')`
7. Inline `style="color:red"` → `style={{ color: 'red' }}`
8. Vanilla JS functions → React `useState` / `useEffect` / event handlers
9. `localStorage` usage → প্রথমে রেখে দাও, পরে Supabase দিয়ে replace হবে
10. Hardcoded data → `const mockData = [...]` হিসেবে component-এর উপরে রাখো, comment করো `// TODO: replace with API`

---

## 📦 Phase Plan (৮টি Phase)

### PHASE 0 — Project Setup
**কাজ:**
1. `jolshaa-frontend/` ফোল্ডার তৈরি
2. `npm create vite@latest . -- --template react` run
3. `npm install react-router-dom`
4. `src/styles/variables.css` → `f:\Jolshaa Fresh sonnet\variables.css` হুবহু copy
5. `src/styles/global.css` → Google Fonts import (Hind Siliguri + Inter), body reset
6. `src/main.jsx` → BrowserRouter wrap করো
7. `src/App.jsx` → placeholder routes তৈরি করো (সব route forward করে দাও `/` → Landing, বাকি পরে)
8. `vite.config.js` → port 3000 set করো
9. `PROGRESS.md` তৈরি করো (নিচে format দেওয়া আছে)

**Done signal:** `npm run dev` চালালে blank page না এসে Landing placeholder দেখাবে।

---

### PHASE 1 — Auth Pages (৬টি)
**Pages:** Landing, Signup, EmailVerification, Onboarding, ForgotPassword, ResetPassword

**প্রতিটির জন্য:**
1. Source HTML পড়ো: `f:\Jolshaa Fresh sonnet\[page].html`
2. `<style>` block → `PageName.css` ফাইলে copy
3. `<body>` এর HTML → JSX-এ convert
4. Vanilla JS functions → React state/handlers
5. Navigation → React Router `useNavigate`
6. Route → `App.jsx`-এ add করো

**Route mapping:**
```
landing.html      → /
signup.html       → /signup
email-verification.html → /email-verification
onboarding.html   → /onboarding
forgot-password.html → /forgot-password
reset-password.html  → /reset-password
```

**Auth flow check:** Landing → Signup → EmailVerification → Onboarding → Newsfeed (navigate chain কাজ করছে কিনা test করো)

---

### PHASE 2 — Core Pages (৬টি)
**Pages:** Newsfeed, Profile, Messenger, Notifications, Search, Settings

> ⚠️ এই পেজগুলো সবচেয়ে বড় (৩০০০+ lines)। প্রতিটি আলাদা sub-phase হিসেবে করো।

**Sub-phases:**
- 2a: Newsfeed
- 2b: Profile
- 2c: Messenger
- 2d: Notifications
- 2e: Search
- 2f: Settings

**Route mapping:**
```
newsfeed.html     → /newsfeed
profile.html      → /profile
messenger.html    → /messenger
notifications.html → /notifications
search.html       → /search
settings.html     → /settings
```

**Shared components (extract করো):**
- `Navbar` → সব core পেজে একই navbar আছে, একবার বানাও
- `LeftSidebar` → newsfeed/profile-এ একই left sidebar
- `RightSidebar` → newsfeed-এ right sidebar

---

### PHASE 3 — Social Pages (১৭টি)
**Pages:**

| HTML ফাইল | Route |
|---|---|
| friends.html | /friends |
| groups.html | /groups |
| group-detail.html | /groups/:id |
| group-create.html | /groups/create |
| group-members.html | /groups/:id/members |
| group-settings.html | /groups/:id/settings |
| events.html | /events |
| event-create.html | /events/create |
| stories.html | /stories |
| reels.html | /reels |
| watch.html | /watch |
| marketplace.html | /marketplace |
| saved.html | /saved |
| pages.html | /pages |
| page-analytics.html | /pages/analytics |
| post-detail.html | /posts/:id |
| messenger-search.html | /messenger/search |

---

### PHASE 4 — Profile Sub-pages (৮টি)
**Pages:**

| HTML ফাইল | Route |
|---|---|
| profile-friends.html | /profile/friends |
| profile-events.html | /profile/events |
| profile-groups.html | /profile/groups |
| profile-photos.html | /profile/photos |
| profile-reels.html | /profile/reels |
| profile-reviews.html | /profile/reviews |
| profile-lock.html | /profile/lock |
| profile-manage-sections.html | /profile/manage |

---

### PHASE 5 — Creator Pages (১০টি)
**Pages:**

| HTML ফাইল | Route |
|---|---|
| creator.html | /creator |
| creator-studio.html | /creator/studio |
| creator-earnings.html | /creator/earnings |
| creator-subscribers.html | /creator/subscribers |
| live-stream-dashboard.html | /creator/livestream |
| ad-center.html | /creator/ads |
| audience-manager.html | /creator/audience |
| content-hub.html | /creator/content |
| brand-safety.html | /creator/brand-safety |
| lead-gen-form.html | /creator/lead-gen |

---

### PHASE 6 — Special & Utility Pages (২২টি)
**Pages:**

| HTML ফাইল | Route |
|---|---|
| sahajjo.html | /sahajjo |
| emergency.html | /emergency |
| checkins.html | /checkins |
| birthdays.html | /birthdays |
| memories.html | /memories |
| factcheck.html | /factcheck |
| about.html | /about |
| help-support.html | /help |
| report-center.html | /report |
| privacy-center.html | /privacy-center |
| security-audit.html | /security |
| activity-log.html | /activity |
| notification-settings.html | /settings/notifications |
| language-settings.html | /settings/language |
| download-your-data.html | /settings/download-data |
| deactivate-account.html | /settings/deactivate |
| payment-methods.html | /settings/payment |
| tax-documents.html | /settings/tax |
| billing-payment.html | /billing |
| message-requests.html | /messenger/requests |
| video-call.html | /video-call |
| verification-center.html | /verification |

---

### PHASE 7 — Legal Pages (৭টি)
**Pages:**

| HTML ফাইল | Route |
|---|---|
| terms-of-service.html | /terms |
| privacy-policy.html | /privacy |
| community-guidelines.html | /community-guidelines |
| cookie-policy.html | /cookies |
| sitemap.html | /sitemap |
| 404.html | * (catch-all) |
| 500.html | /500 |

---

### PHASE 8 — Admin Panel (৮টি)
**Pages:**

| HTML ফাইল | Route |
|---|---|
| admin.html | /admin |
| admin-creators.html | /admin/creators |
| admin-ads.html | /admin/ads |
| admin-pages.html | /admin/pages |
| admin-moderation.html | /admin/moderation |
| admin-platform.html | /admin/platform |
| admin-finance.html | /admin/finance |
| admin-system.html | /admin/system |

> ⚠️ Admin routes-এ `AdminGuard` component দিয়ে protect করো (এখন শুধু placeholder — পরে real auth দিয়ে যুক্ত হবে)

---

## 📝 PROGRESS.md Format (AI এটা নিজে maintain করবে)

```markdown
# Jolshaa Build Progress

## Status
last_completed: [phase name + page name]
next: [next phase name + page name]
session_count: [কতোটি session হয়েছে]
updated: [date]

## Completed
- [x] Phase 0 — Project Setup
- [x] Phase 1 — Landing (landing.html)
- [x] Phase 1 — Signup (signup.html)
...

## In Progress
- [ ] Phase 2a — Newsfeed (newsfeed.html)

## Remaining
- [ ] Phase 2b — Profile
- [ ] Phase 2c — Messenger
...

## Notes
[AI কোনো সমস্যা বা সিদ্ধান্ত থাকলে এখানে note করবে]
```

---

## ⚙️ AI-এর কাজের নিয়ম

### প্রতিটি session শুরুতে:
1. `PROGRESS.md` পড়ো
2. `next` field দেখো
3. সেই page/phase থেকে শুরু করো
4. কাজ শুরুর আগে বলো: `"Resuming from Phase X — [PageName]"`

### প্রতিটি page শেষে:
1. `PROGRESS.md` আপডেট করো — completed-এ add করো, next field change করো
2. বলো: `"✅ [PageName] done. Next: [NextPageName]. PROGRESS.md updated."`

### Context limit কাছে আসলে (token শেষ হওয়ার আগে):
1. যে page-এ আছো সেটা শেষ করো (অর্ধেক করে ছেড়ে যেও না)
2. `PROGRESS.md` save করো
3. বলো: `"⚠️ Session limit near. Progress saved. Next session: paste the SESSION START COMMAND from BUILD_PROMPT.md"`

### AI_INSTRUCTIONS.md থেকে এই দুইটা নিয়ম বিশেষভাবে মনে রাখবে:
- কোনো পরিবর্তন আগে থেকে কাজ করা কোনো ফিচার ভাঙতে পারে মনে হলে, কাজ শুরুর আগে স্পষ্টভাবে জানিয়ে নিশ্চিতকরণ চাইবে
- কোনো নির্দেশনা অস্পষ্ট মনে হলে অনুমান করে এগোবে না — একটা স্পষ্ট প্রশ্ন করবে

### কখনো করবে না:
- ❌ Design নতুন করে করবে না — HTML থেকে হুবহু copy
- ❌ Tailwind লিখবে না
- ❌ CSS variables বদলাবে না
- ❌ একটা page অর্ধেক করে ছেড়ে যাবে না
- ❌ `PROGRESS.md` update না করে session শেষ করবে না
- ❌ Source HTML না পড়ে component বানাবে না

---

## 🧩 Shared Component Extraction Guide

নিচের components একাধিক পেজে আছে। প্রথমবার দেখলে extract করো, পরের পেজে import করো:

| Component | কোন পেজে আছে | Path |
|---|---|---|
| `<Navbar>` | সব core/social পেজ | `src/components/Navbar/Navbar.jsx` |
| `<LeftSidebar>` | newsfeed, profile | `src/components/Sidebar/LeftSidebar.jsx` |
| `<RightSidebar>` | newsfeed | `src/components/Sidebar/RightSidebar.jsx` |
| `<ProfileHeader>` | profile + sub-pages | `src/components/common/ProfileHeader.jsx` |
| `<PostCard>` | newsfeed, profile, post-detail | `src/components/common/PostCard.jsx` |
| `<StoryRow>` | newsfeed | `src/components/common/StoryRow.jsx` |
| `<GroupCard>` | groups, profile-groups | `src/components/common/GroupCard.jsx` |
| `<EventCard>` | events, profile-events | `src/components/common/EventCard.jsx` |
| `<AdminSidebar>` | সব admin পেজ | `src/components/Sidebar/AdminSidebar.jsx` |
| `<CreatorSidebar>` | সব creator পেজ | `src/components/Sidebar/CreatorSidebar.jsx` |

---

## 🔗 Route Mapping — সম্পূর্ণ তালিকা (App.jsx-এ যোগ করবে)

```jsx
// App.jsx
import { Routes, Route } from 'react-router-dom';

// Auth
import Landing from './pages/Auth/Landing';
import Signup from './pages/Auth/Signup';
import EmailVerification from './pages/Auth/EmailVerification';
import Onboarding from './pages/Auth/Onboarding';
import ForgotPassword from './pages/Auth/ForgotPassword';
import ResetPassword from './pages/Auth/ResetPassword';

// Core
import Newsfeed from './pages/Core/Newsfeed';
import Profile from './pages/Core/Profile';
import Messenger from './pages/Core/Messenger';
import Notifications from './pages/Core/Notifications';
import Search from './pages/Core/Search';
import Settings from './pages/Core/Settings';

// (বাকি imports phase by phase যোগ হবে)

function App() {
  return (
    <Routes>
      {/* Auth */}
      <Route path="/" element={<Landing />} />
      <Route path="/signup" element={<Signup />} />
      <Route path="/email-verification" element={<EmailVerification />} />
      <Route path="/onboarding" element={<Onboarding />} />
      <Route path="/forgot-password" element={<ForgotPassword />} />
      <Route path="/reset-password" element={<ResetPassword />} />

      {/* Core */}
      <Route path="/newsfeed" element={<Newsfeed />} />
      <Route path="/profile" element={<Profile />} />
      <Route path="/messenger" element={<Messenger />} />
      <Route path="/notifications" element={<Notifications />} />
      <Route path="/search" element={<Search />} />
      <Route path="/settings" element={<Settings />} />

      {/* Social */}
      <Route path="/friends" element={<Friends />} />
      <Route path="/groups" element={<Groups />} />
      <Route path="/groups/:id" element={<GroupDetail />} />
      <Route path="/groups/create" element={<GroupCreate />} />
      <Route path="/groups/:id/members" element={<GroupMembers />} />
      <Route path="/groups/:id/settings" element={<GroupSettings />} />
      <Route path="/events" element={<Events />} />
      <Route path="/events/create" element={<EventCreate />} />
      <Route path="/stories" element={<Stories />} />
      <Route path="/reels" element={<Reels />} />
      <Route path="/watch" element={<Watch />} />
      <Route path="/marketplace" element={<Marketplace />} />
      <Route path="/saved" element={<Saved />} />
      <Route path="/pages" element={<Pages />} />
      <Route path="/pages/analytics" element={<PageAnalytics />} />
      <Route path="/posts/:id" element={<PostDetail />} />
      <Route path="/messenger/search" element={<MessengerSearch />} />

      {/* Profile Sub */}
      <Route path="/profile/friends" element={<ProfileFriends />} />
      <Route path="/profile/events" element={<ProfileEvents />} />
      <Route path="/profile/groups" element={<ProfileGroups />} />
      <Route path="/profile/photos" element={<ProfilePhotos />} />
      <Route path="/profile/reels" element={<ProfileReels />} />
      <Route path="/profile/reviews" element={<ProfileReviews />} />
      <Route path="/profile/lock" element={<ProfileLock />} />
      <Route path="/profile/manage" element={<ProfileManage />} />

      {/* Creator */}
      <Route path="/creator" element={<Creator />} />
      <Route path="/creator/studio" element={<CreatorStudio />} />
      <Route path="/creator/earnings" element={<CreatorEarnings />} />
      <Route path="/creator/subscribers" element={<CreatorSubscribers />} />
      <Route path="/creator/livestream" element={<LiveStreamDashboard />} />
      <Route path="/creator/ads" element={<AdCenter />} />
      <Route path="/creator/audience" element={<AudienceManager />} />
      <Route path="/creator/content" element={<ContentHub />} />
      <Route path="/creator/brand-safety" element={<BrandSafety />} />
      <Route path="/creator/lead-gen" element={<LeadGenForm />} />

      {/* Special */}
      <Route path="/sahajjo" element={<Sahajjo />} />
      <Route path="/emergency" element={<Emergency />} />
      <Route path="/checkins" element={<Checkins />} />
      <Route path="/birthdays" element={<Birthdays />} />
      <Route path="/memories" element={<Memories />} />
      <Route path="/factcheck" element={<Factcheck />} />
      <Route path="/about" element={<About />} />
      <Route path="/help" element={<HelpSupport />} />
      <Route path="/report" element={<ReportCenter />} />
      <Route path="/privacy-center" element={<PrivacyCenter />} />
      <Route path="/security" element={<SecurityAudit />} />
      <Route path="/activity" element={<ActivityLog />} />
      <Route path="/settings/notifications" element={<NotificationSettings />} />
      <Route path="/settings/language" element={<LanguageSettings />} />
      <Route path="/settings/download-data" element={<DownloadData />} />
      <Route path="/settings/deactivate" element={<DeactivateAccount />} />
      <Route path="/settings/payment" element={<PaymentMethods />} />
      <Route path="/settings/tax" element={<TaxDocuments />} />
      <Route path="/billing" element={<Billing />} />
      <Route path="/messenger/requests" element={<MessageRequests />} />
      <Route path="/video-call" element={<VideoCall />} />
      <Route path="/verification" element={<VerificationCenter />} />

      {/* Legal */}
      <Route path="/terms" element={<Terms />} />
      <Route path="/privacy" element={<Privacy />} />
      <Route path="/community-guidelines" element={<CommunityGuidelines />} />
      <Route path="/cookies" element={<CookiePolicy />} />
      <Route path="/sitemap" element={<Sitemap />} />
      <Route path="/500" element={<Error500 />} />
      <Route path="*" element={<Error404 />} />

      {/* Admin */}
      <Route path="/admin" element={<Admin />} />
      <Route path="/admin/creators" element={<AdminCreators />} />
      <Route path="/admin/ads" element={<AdminAds />} />
      <Route path="/admin/pages" element={<AdminPages />} />
      <Route path="/admin/moderation" element={<AdminModeration />} />
      <Route path="/admin/platform" element={<AdminPlatform />} />
      <Route path="/admin/finance" element={<AdminFinance />} />
      <Route path="/admin/system" element={<AdminSystem />} />
    </Routes>
  );
}

export default App;
```

---

## ✅ Final Checklist (সব Phase শেষে verify করবে)

- [ ] `npm run dev` চালালে কোনো error নেই
- [ ] সব ৮৪টি route কাজ করছে
- [ ] Design source HTML-এর সাথে visually match করছে
- [ ] `variables.css` সব page-এ apply হচ্ছে (teal color, fonts)
- [ ] Dark mode toggle কাজ করছে (যে পেজে আছে)
- [ ] বাংলা font (Hind Siliguri) render হচ্ছে
- [ ] Mobile responsive (যেটুকু source HTML-এ ছিল)
- [ ] `console.error` নেই
- [ ] React Router navigation কাজ করছে (page reload ছাড়া)
- [ ] `PROGRESS.md` সব complete দেখাচ্ছে

---

## 📌 Source Files Location

```
f:\Jolshaa Fresh sonnet\landing.html
f:\Jolshaa Fresh sonnet\signup.html
f:\Jolshaa Fresh sonnet\email-verification.html
f:\Jolshaa Fresh sonnet\onboarding.html
f:\Jolshaa Fresh sonnet\forgot-password.html
f:\Jolshaa Fresh sonnet\reset-password.html
f:\Jolshaa Fresh sonnet\newsfeed.html
f:\Jolshaa Fresh sonnet\profile.html
f:\Jolshaa Fresh sonnet\messenger.html
f:\Jolshaa Fresh sonnet\notifications.html
f:\Jolshaa Fresh sonnet\search.html
f:\Jolshaa Fresh sonnet\settings.html
f:\Jolshaa Fresh sonnet\friends.html
f:\Jolshaa Fresh sonnet\groups.html
f:\Jolshaa Fresh sonnet\group-detail.html
f:\Jolshaa Fresh sonnet\group-create.html
f:\Jolshaa Fresh sonnet\group-members.html
f:\Jolshaa Fresh sonnet\group-settings.html
f:\Jolshaa Fresh sonnet\events.html
f:\Jolshaa Fresh sonnet\event-create.html
f:\Jolshaa Fresh sonnet\stories.html
f:\Jolshaa Fresh sonnet\reels.html
f:\Jolshaa Fresh sonnet\watch.html
f:\Jolshaa Fresh sonnet\marketplace.html
f:\Jolshaa Fresh sonnet\saved.html
f:\Jolshaa Fresh sonnet\pages.html
f:\Jolshaa Fresh sonnet\page-analytics.html
f:\Jolshaa Fresh sonnet\post-detail.html
f:\Jolshaa Fresh sonnet\messenger-search.html
f:\Jolshaa Fresh sonnet\profile-friends.html
f:\Jolshaa Fresh sonnet\profile-events.html
f:\Jolshaa Fresh sonnet\profile-groups.html
f:\Jolshaa Fresh sonnet\profile-photos.html
f:\Jolshaa Fresh sonnet\profile-reels.html
f:\Jolshaa Fresh sonnet\profile-reviews.html
f:\Jolshaa Fresh sonnet\profile-lock.html
f:\Jolshaa Fresh sonnet\profile-manage-sections.html
f:\Jolshaa Fresh sonnet\creator.html
f:\Jolshaa Fresh sonnet\creator-studio.html
f:\Jolshaa Fresh sonnet\creator-earnings.html
f:\Jolshaa Fresh sonnet\creator-subscribers.html
f:\Jolshaa Fresh sonnet\live-stream-dashboard.html
f:\Jolshaa Fresh sonnet\ad-center.html
f:\Jolshaa Fresh sonnet\audience-manager.html
f:\Jolshaa Fresh sonnet\content-hub.html
f:\Jolshaa Fresh sonnet\brand-safety.html
f:\Jolshaa Fresh sonnet\lead-gen-form.html
f:\Jolshaa Fresh sonnet\sahajjo.html
f:\Jolshaa Fresh sonnet\emergency.html
f:\Jolshaa Fresh sonnet\checkins.html
f:\Jolshaa Fresh sonnet\birthdays.html
f:\Jolshaa Fresh sonnet\memories.html
f:\Jolshaa Fresh sonnet\factcheck.html
f:\Jolshaa Fresh sonnet\about.html
f:\Jolshaa Fresh sonnet\help-support.html
f:\Jolshaa Fresh sonnet\report-center.html
f:\Jolshaa Fresh sonnet\privacy-center.html
f:\Jolshaa Fresh sonnet\security-audit.html
f:\Jolshaa Fresh sonnet\activity-log.html
f:\Jolshaa Fresh sonnet\notification-settings.html
f:\Jolshaa Fresh sonnet\language-settings.html
f:\Jolshaa Fresh sonnet\download-your-data.html
f:\Jolshaa Fresh sonnet\deactivate-account.html
f:\Jolshaa Fresh sonnet\payment-methods.html
f:\Jolshaa Fresh sonnet\tax-documents.html
f:\Jolshaa Fresh sonnet\billing-payment.html
f:\Jolshaa Fresh sonnet\message-requests.html
f:\Jolshaa Fresh sonnet\video-call.html
f:\Jolshaa Fresh sonnet\verification-center.html
f:\Jolshaa Fresh sonnet\terms-of-service.html
f:\Jolshaa Fresh sonnet\privacy-policy.html
f:\Jolshaa Fresh sonnet\community-guidelines.html
f:\Jolshaa Fresh sonnet\cookie-policy.html
f:\Jolshaa Fresh sonnet\sitemap.html
f:\Jolshaa Fresh sonnet\404.html
f:\Jolshaa Fresh sonnet\500.html
f:\Jolshaa Fresh sonnet\admin.html
f:\Jolshaa Fresh sonnet\admin-creators.html
f:\Jolshaa Fresh sonnet\admin-ads.html
f:\Jolshaa Fresh sonnet\admin-pages.html
f:\Jolshaa Fresh sonnet\admin-moderation.html
f:\Jolshaa Fresh sonnet\admin-platform.html
f:\Jolshaa Fresh sonnet\admin-finance.html
f:\Jolshaa Fresh sonnet\admin-system.html
f:\Jolshaa Fresh sonnet\variables.css
```

---

*BUILD_PROMPT.md — Jolshaa Project | 84 pages | Vite + React | Generated by Accio AI*
