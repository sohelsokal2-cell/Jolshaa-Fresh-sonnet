#!/usr/bin/env python3
"""Comprehensive HTML audit for Jolshaa Fresh sonnet project - Part 2: Broken Links & More."""
import os, re, sys, io
from pathlib import Path

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

BASE = Path(r"F:\Jolshaa Fresh sonnet")
html_files = sorted(BASE.glob("*.html"))
html_names = {f.name for f in html_files}

print("=" * 80)
print("BROKEN INTERNAL LINKS REPORT")
print("=" * 80)

total_broken = 0
for f in html_files:
    fname = f.name
    content = f.read_text(encoding='utf-8', errors='ignore')
    lines = content.split('\n')
    for i, line in enumerate(lines, 1):
        for m in re.finditer(r'href=["\']([^"\']*\.html)["\']', line):
            target = m.group(1)
            if target.startswith(('http://', 'https://', '#', 'mailto:')):
                continue
            target_clean = target.split('?')[0].split('#')[0]
            if target_clean and target_clean not in html_names:
                print(f"  {fname:40s} Line {i:5d}  href=\"{target}\" -> FILE NOT FOUND")
                total_broken += 1

print(f"\n  Total broken links: {total_broken}")

# Check which files reference login.html
print("\n" + "=" * 80)
print("FILES REFERENCING login.html (DOES NOT EXIST)")
print("=" * 80)
for f in html_files:
    content = f.read_text(encoding='utf-8', errors='ignore')
    if 'login.html' in content:
        for i, line in enumerate(content.split('\n'), 1):
            if 'login.html' in line:
                print(f"  {f.name:40s} Line {i:5d}")

# Check for files that have no @media responsive queries
print("\n" + "=" * 80)
print("FILES WITHOUT @media RESPONSIVE QUERIES")
print("=" * 80)
no_media = 0
for f in html_files:
    content = f.read_text(encoding='utf-8', errors='ignore')
    if '@media' not in content:
        print(f"  {f.name}")
        no_media += 1
print(f"\n  Total: {no_media}")

# Check for files without variables.css and without local :root
print("\n" + "=" * 80)
print("FILES WITHOUT variables.css LINK AND WITHOUT LOCAL :root CSS")
print("=" * 80)
for f in html_files:
    content = f.read_text(encoding='utf-8', errors='ignore')
    has_ext = 'variables.css' in content
    has_root = ':root' in content
    if not has_ext and not has_root:
        print(f"  {f.name}")

# Check which files have the full sidebar pattern (sb-hdr + sb-user-card + sb-cat-section)
print("\n" + "=" * 80)
print("SIDEBAR PATTERN BREAKDOWN")
print("=" * 80)
for f in html_files:
    content = f.read_text(encoding='utf-8', errors='ignore')
    has_hdr = 'sb-hdr' in content
    has_user = 'sb-user-card' in content
    has_cat = 'sb-cat-section' in content
    has_nav_item = 'sb-nav-item' in content
    has_profile_card = 'sb-profile-card' in content
    has_sb_nav = 'sb-nav-group' in content
    
    pattern = []
    if has_hdr: pattern.append('sb-hdr')
    if has_user: pattern.append('sb-user-card')
    if has_cat: pattern.append('sb-cat-section')
    if has_nav_item: pattern.append('sb-nav-item')
    if has_profile_card: pattern.append('sb-profile-card')
    if has_sb_nav: pattern.append('sb-nav-group')
    
    if pattern:
        print(f"  {f.name:40s} {', '.join(pattern)}")

# Check for undefined CSS variables (more detailed)
print("\n" + "=" * 80)
print("UNDEFINED CSS VARIABLES (detailed)")
print("=" * 80)
for f in html_files:
    content = f.read_text(encoding='utf-8', errors='ignore')
    if 'variables.css' in content:
        continue  # External vars file handles it
    
    used = set(re.findall(r'var\(--([\w-]+)\)', content))
    
    root_match = re.search(r':root\s*\{([^}]+(?:\{[^}]*\}[^}]*)*)\}', content, re.S)
    if root_match:
        defined = set(re.findall(r'--([\w-]+)\s*:', root_match.group(1)))
    else:
        defined = set()
    
    undefined = used - defined
    if undefined:
        for v in sorted(undefined):
            print(f"  {f.name:40s} var(--{v})")

# Check for files that use `src="images/..."` with wrong path patterns
print("\n" + "=" * 80)
print("IMAGE REFERENCE PATTERNS (files referencing images)")
print("=" * 80)
for f in html_files:
    content = f.read_text(encoding='utf-8', errors='ignore')
    refs = re.findall(r'src=["\']([^"\']*\.(?:png|jpg|jpeg|gif|svg|webp))["\']', content, re.I)
    if refs:
        unique = set(r for r in refs if not r.startswith(('http://', 'https://', 'data:')))
        if unique:
            print(f"  {f.name:40s} refs: {', '.join(sorted(unique)[:5])}")

# Check for the `profile.html.debug` file
print("\n" + "=" * 80)
print("DEBUG/ORPHAN FILES")
print("=" * 80)
debug_files = list(BASE.glob("*.debug")) + list(BASE.glob("*.bak")) + list(BASE.glob("*.old"))
for df in debug_files:
    print(f"  {df.name}")

# Check for files that are missing the dark mode script toggle
print("\n" + "=" * 80)
print("FILES WITH DARK MODE CSS BUT NO TOGGLE SCRIPT")
print("=" * 80)
for f in html_files:
    content = f.read_text(encoding='utf-8', errors='ignore')
    has_dark_css = '[data-theme="dark"]' in content
    has_toggle = 'toggleDark' in content or 'darkMode' in content or 'data-theme' in content and 'theme' in content.lower() and ('click' in content.lower() or 'toggle' in content.lower())
    if has_dark_css and not has_toggle:
        print(f"  {f.name}")

# Count files per category
print("\n" + "=" * 80)
print("SUMMARY OF FILES WITH DARK MODE SUPPORT")
print("=" * 80)
with_dark = []
without_dark = []
for f in html_files:
    content = f.read_text(encoding='utf-8', errors='ignore')
    if '[data-theme="dark"]' in content:
        with_dark.append(f.name)
    else:
        without_dark.append(f.name)
print(f"  WITH dark mode:    {len(with_dark)} files")
print(f"  WITHOUT dark mode: {len(without_dark)} files")
print(f"\n  Files WITH dark mode:")
for n in sorted(with_dark):
    print(f"    {n}")
