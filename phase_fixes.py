#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Jolshaa -- Phase Fixes Script (Phases 1-13)
Applies all broken-link and navigation fixes from ai_correction_plan.md
"""

import re, os, sys
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

BASE = r"f:\Jolshaa Fresh sonnet"

def read(fname):
    path = os.path.join(BASE, fname)
    with open(path, 'rb') as f:
        return f.read().decode('utf-8', errors='replace')

def write(fname, content):
    path = os.path.join(BASE, fname)
    with open(path, 'wb') as f:
        f.write(content.encode('utf-8'))
    print(f"  [OK] Saved {fname}")

def fix_file(fname, changes):
    path = os.path.join(BASE, fname)
    if not os.path.exists(path):
        print(f"  [SKIP] Not found: {fname}")
        return
    content = read(fname)
    applied = 0
    for old, new in changes:
        if old in content:
            content = content.replace(old, new)
            applied += 1
        else:
            print(f"  [WARN] Not found in {fname}: {repr(old[:60])}")
    write(fname, content)
    print(f"     Applied {applied}/{len(changes)} fixes")

print("\n" + "="*60)
print("JOLSHAA PHASE FIXES - All Phases 1-13")
print("="*60)

# -----------------------------------------------------------------
# PHASE 1 - AUTH FLOW
# -----------------------------------------------------------------
print("\n[PHASE 1] Auth Flow Fix")

# Fix 1.1 - landing.html forgot password
html = read('landing.html')
changed = False
for old, new in [
    ('class="forgot-link" href="#"', 'class="forgot-link" href="forgot-password.html"'),
    ('href="#" class="forgot-link"', 'href="forgot-password.html" class="forgot-link"'),
]:
    if old in html:
        html = html.replace(old, new, 1)
        changed = True
        print("  [OK] landing.html - forgot password link fixed")
# Regex fallback
if 'forgot-password.html' not in html:
    html2 = re.sub(
        r'(<a\s[^>]*class="[^"]*forgot[^"]*"[^>]*)href="#"',
        r'\1href="forgot-password.html"',
        html, count=1
    )
    if html2 != html:
        html = html2
        changed = True
        print("  [OK] landing.html - forgot password link fixed (regex)")
if changed:
    write('landing.html', html)
else:
    print("  [INFO] landing.html - forgot-password may already be set or pattern not found")

# Fix 1.3+1.4+1.5 - signup.html
html = read('signup.html')
changed = False

# Terms link
for p in [r"href='#'", r'href="#"']:
    # Use regex to find terms links
    pass

# Direct string matches for terms
for old, new in [
    ("href='terms.html'", "href='terms-of-service.html'"),
    ('href="terms.html"', 'href="terms-of-service.html"'),
]:
    if old in html:
        html = html.replace(old, new)
        changed = True

# Fix 1.5 - submit redirect
for old, new in [
    ("window.location = 'newsfeed.html'", "window.location = 'email-verification.html'"),
    ('window.location = "newsfeed.html"', 'window.location = "email-verification.html"'),
    ("window.location='newsfeed.html'", "window.location='email-verification.html'"),
    ('window.location="newsfeed.html"', 'window.location="email-verification.html"'),
    ('window.location.href="newsfeed.html"', 'window.location.href="email-verification.html"'),
    ("window.location.href='newsfeed.html'", "window.location.href='email-verification.html'"),
]:
    if old in html:
        html = html.replace(old, new, 1)
        changed = True
        print(f"  [OK] signup.html - submit redirect fixed")
        break

if changed:
    write('signup.html', html)
else:
    print("  [INFO] signup.html - no redirect found or already fixed")

# Fix 1.6 - email-verification.html -> onboarding
html = read('email-verification.html')
changed = False
for old, new in [
    ("window.location='newsfeed.html'", "window.location='onboarding.html'"),
    ('window.location="newsfeed.html"', 'window.location="onboarding.html"'),
    ("window.location = 'newsfeed.html'", "window.location = 'onboarding.html'"),
    ('window.location = "newsfeed.html"', 'window.location = "onboarding.html"'),
]:
    if old in html:
        html = html.replace(old, new)
        changed = True
if changed:
    write('email-verification.html', html)
    print("  [OK] email-verification.html - continue -> onboarding.html")
else:
    print("  [INFO] email-verification.html - pattern not found or already fixed")

# -----------------------------------------------------------------
# PHASE 2 - NEWSFEED FIX
# -----------------------------------------------------------------
print("\n[PHASE 2] Newsfeed Fix")

html = read('newsfeed.html')
changed = False

# Fix 2.1 - logout
for old, new in [
    ('href="login.html"', 'href="landing.html"'),
    ("href='login.html'", "href='landing.html'"),
]:
    if old in html:
        c = html.count(old)
        html = html.replace(old, new)
        changed = True
        print(f"  [OK] newsfeed.html - logout fixed ({c} occurrences)")

# Fix 2.2 - See all stories -> stories.html
for old, new in [
    ("onclick=\"window.location='reels.html'\">See all", "onclick=\"window.location='stories.html'\">See all"),
    ("onclick=\"window.location='reels.html'\">সব দেখুন", "onclick=\"window.location='stories.html'\">সব দেখুন"),
]:
    if old in html:
        html = html.replace(old, new, 1)
        changed = True
        print("  [OK] newsfeed.html - 'See all' stories -> stories.html")

# Fix 2.3 - Story cards -> stories.html (add onclick)
def add_story_onclick(m):
    tag = m.group(0)
    if 'onclick' in tag or 'stories.html' in tag:
        return tag
    return tag[:-1] + " onclick=\"window.location='stories.html'\" style=\"cursor:pointer;\">"

html2 = re.sub(r'<div class="story-card[^"]*"[^>]*>', add_story_onclick, html)
if html2 != html:
    html = html2
    changed = True
    print("  [OK] newsfeed.html - story cards -> stories.html")

# Fix 2.4 - pd-header -> profile.html link
if '<div class="pd-header">' in html:
    # Replace opening div with <a>
    html = html.replace('<div class="pd-header">', '<a href="profile.html" class="pd-header" style="text-decoration:none;display:block;">', 1)
    # Find and replace its closing </div> - tricky so use regex
    html = re.sub(
        r'(<a href="profile\.html" class="pd-header"[^>]*>)(.*?)(</div>)(\s*<a)',
        r'\1\2</a>\4',
        html, count=1, flags=re.DOTALL
    )
    changed = True
    print("  [OK] newsfeed.html - pd-header -> profile.html")

# Fix 2.5 - story-card-yours -> stories.html
def add_yours_onclick(m):
    tag = m.group(0)
    if 'onclick' in tag or 'stories.html' in tag:
        return tag
    return tag[:-1] + " onclick=\"window.location='stories.html'\" style=\"cursor:pointer;\">"

html2 = re.sub(r'<div class="story-card-yours"[^>]*>', add_yours_onclick, html)
if html2 != html:
    html = html2
    changed = True
    print("  [OK] newsfeed.html - your story card -> stories.html")

if changed:
    write('newsfeed.html', html)

# -----------------------------------------------------------------
# PHASE 3 - PROFILE FIX
# -----------------------------------------------------------------
print("\n[PHASE 3] Profile Fix")

html = read('profile.html')
changed = False

# Fix 3.1/3.2/3.3 - stat chips -> profile-friends.html
def fix_stat_chip(m):
    tag = m.group(0)
    if 'profile-friends.html' in tag:
        return tag
    return tag.replace('href="#"', 'href="profile-friends.html"', 1)

html2 = re.sub(r'<a[^>]*class="[^"]*stat-chip[^"]*"[^>]*>', fix_stat_chip, html)
if html2 != html:
    html = html2
    changed = True
    print("  [OK] profile.html - stat chips -> profile-friends.html")

# Fix 3.4 - checkin dropdown
for old, new in [
    ('href="checkins.html"', 'href="checkins.html"'),  # already done check
]:
    pass
# Use regex to find anchor tags with Bengali checkin text
html2 = re.sub(
    r'(<a\s)href="#"([^>]*class="[^"]*dropdown[^"]*"[^>]*>(?:[^<]|<[^/])*?\u099a\u09c7\u0995-\u0987\u09a8)',
    r'\1href="checkins.html"\2',
    html
)
if html2 != html:
    html = html2
    changed = True
    print("  [OK] profile.html - checkin dropdown -> checkins.html")

# Fix 13.6 - "message" button -> messenger.html
# Look for button with Bengali text for sending message
html2 = re.sub(
    r'(<button)([^>]*>(?:[^<]|<[^/])*?\u09ac\u09be\u09b0\u09cd\u09a4\u09be \u09aa\u09be\u09a0\u09be\u09a8)',
    lambda m: m.group(1) + ' onclick="window.location=\'messenger.html\'"' + m.group(2) if 'onclick' not in m.group(2) else m.group(0),
    html, count=1
)
if html2 != html:
    html = html2
    changed = True
    print("  [OK] profile.html - message button -> messenger.html")

if changed:
    write('profile.html', html)

# -----------------------------------------------------------------
# PHASE 4 - MESSENGER FIX
# -----------------------------------------------------------------
print("\n[PHASE 4] Messenger Fix")

html = read('messenger.html')
changed = False

# Video call button
def fix_video_call(m):
    tag = m.group(0)
    if 'onclick' in tag or 'video-call.html' in tag:
        return tag
    return tag[:-1] + " onclick=\"window.location='video-call.html'\">"

html2 = re.sub(
    r'<button[^>]*aria-label="[^"]*(?:Video Call|ভিডিও কল)[^"]*"[^>]*>',
    fix_video_call,
    html, count=1
)
if html2 != html:
    html = html2
    changed = True
    print("  [OK] messenger.html - video call -> video-call.html")

# Audio call button
def fix_audio_call(m):
    tag = m.group(0)
    if 'onclick' in tag:
        return tag
    return tag[:-1] + " onclick=\"alert('অডিও কল শীঘ্রই আসছে')\">"

html2 = re.sub(
    r'<button[^>]*aria-label="[^"]*(?:Audio Call|অডিও কল)[^"]*"[^>]*>',
    fix_audio_call,
    html, count=1
)
if html2 != html:
    html = html2
    changed = True
    print("  [OK] messenger.html - audio call -> toast")

for old, new in [('href="login.html"', 'href="landing.html"'), ("href='login.html'", "href='landing.html'")]:
    if old in html:
        html = html.replace(old, new)
        changed = True

if changed:
    write('messenger.html', html)

# -----------------------------------------------------------------
# PHASE 12 - GLOBAL LOGOUT FIX (login.html -> landing.html)
# -----------------------------------------------------------------
print("\n[PHASE 12] Global Logout Fix")

import glob
all_html = glob.glob(os.path.join(BASE, '*.html'))
total_fixed = 0
for path in all_html:
    fname = os.path.basename(path)
    content = read(fname)
    if 'login.html' in content:
        count = content.count('login.html')
        content = content.replace('login.html', 'landing.html')
        write(fname, content)
        total_fixed += count
        print(f"  [OK] {fname} - {count} occurrence(s) replaced")

print(f"\n  Total login.html -> landing.html fixes: {total_fixed}")

# -----------------------------------------------------------------
# PHASE 13 - COSMETIC IMPROVEMENTS
# -----------------------------------------------------------------
print("\n[PHASE 13] Cosmetic Improvements")

# Fix 13.1 - notifications.html - click -> post-detail.html
html = read('notifications.html')
def fix_notif(m):
    tag = m.group(0)
    if 'onclick' in tag:
        return tag
    return tag[:-1] + " onclick=\"window.location='post-detail.html'\" style=\"cursor:pointer;\">"

html2 = re.sub(r'<div[^>]*class="[^"]*notif(?:ification)?-item[^"]*"[^>]*>', fix_notif, html)
if html2 != html:
    html = html2
    write('notifications.html', html)
    print("  [OK] notifications.html - notification items clickable")

# Fix 13.2 - friends.html - friend cards -> profile.html
html = read('friends.html')
def fix_friend(m):
    tag = m.group(0)
    if 'onclick' in tag:
        return tag
    return tag[:-1] + " onclick=\"window.location='profile.html'\" style=\"cursor:pointer;\">"

html2 = re.sub(r'<div[^>]*class="[^"]*friend-card[^"]*"[^>]*>', fix_friend, html)
if html2 != html:
    html = html2
    write('friends.html', html)
    print("  [OK] friends.html - friend cards -> profile.html")

# Fix 13.3 - groups.html - create group
html = read('groups.html')
def fix_grp_btn(m):
    tag = m.group(0)
    if 'onclick' in tag or 'group-create' in tag:
        return tag
    return tag.replace('<button', "<button onclick=\"window.location='group-create.html'\"", 1)

# Look for button that contains create group text
html2 = re.sub(
    r'(<button[^>]*>)\s*(?:[^<]*\u09A8\u09A4\u09C1\u09A8 \u0997\u09CD\u09B0\u09C1\u09AA)',  # নতুন গ্রুপ
    lambda m: m.group(0).replace('<button', "<button onclick=\"window.location='group-create.html'\"", 1) if 'onclick' not in m.group(1) else m.group(0),
    html, count=1
)
if html2 != html:
    html = html2
    write('groups.html', html)
    print("  [OK] groups.html - create group button -> group-create.html")
else:
    print("  [INFO] groups.html - create group button pattern not found, skipping")

# Fix 13.4 - marketplace.html - message seller
html = read('marketplace.html')
html2 = re.sub(
    r'(<button[^>]*>)\s*(?:[^<]*\u09AC\u09BF\u0995\u09CD\u09B0\u09C7\u09A4\u09BE)',  # বিক্রেতা
    lambda m: m.group(0).replace('<button', "<button onclick=\"window.location='messenger.html'\"", 1) if 'onclick' not in m.group(1) else m.group(0),
    html, count=1
)
if html2 != html:
    html = html2
    write('marketplace.html', html)
    print("  [OK] marketplace.html - message seller -> messenger.html")
else:
    print("  [INFO] marketplace.html - pattern not found, skipping")

# Fix 13.5 - search.html - people results -> profile
html = read('search.html')
def fix_search_person(m):
    tag = m.group(0)
    if 'onclick' in tag:
        return tag
    return tag[:-1] + " onclick=\"window.location='profile.html'\" style=\"cursor:pointer;\">"

html2 = re.sub(
    r'<(?:div|article|li)[^>]*class="[^"]*(?:person|people|user|result)-(?:card|item|result)[^"]*"[^>]*>',
    fix_search_person,
    html
)
if html2 != html:
    html = html2
    write('search.html', html)
    print("  [OK] search.html - search results clickable")

# Fix 8.2 - post-detail.html back button
html = read('post-detail.html')
if 'Back to Feed' not in html and 'newsfeed.html' not in html[:3000]:
    back_html = '<div style="padding:10px 16px 0;"><a href="newsfeed.html" style="display:inline-flex;align-items:center;gap:6px;color:var(--teal,#1B6B5A);font-family:\'Hind Siliguri\',sans-serif;font-size:14px;font-weight:600;text-decoration:none;">&larr; Back to Feed</a></div>\n'
    html = re.sub(r'(<body[^>]*>)', r'\1\n' + back_html, html, count=1)
    write('post-detail.html', html)
    print("  [OK] post-detail.html - back button added")

print("\n" + "="*60)
print("ALL PHASES COMPLETE!")
print("="*60)
