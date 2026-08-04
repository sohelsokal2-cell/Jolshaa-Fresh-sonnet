#!/usr/bin/env python3
"""Comprehensive HTML audit for Jolshaa Fresh sonnet project."""
import os, re, sys, io
from pathlib import Path
from collections import defaultdict

# Fix encoding for Windows console
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

BASE = Path(r"F:\Jolshaa Fresh sonnet")
html_files = sorted(BASE.glob("*.html"))
html_names = {f.name for f in html_files}

# Gather all images in images/
img_dir = BASE / "images"
existing_images = set()
if img_dir.exists():
    for img in img_dir.rglob("*"):
        if img.is_file():
            existing_images.add("images/" + img.relative_to(BASE).as_posix())

issues = defaultdict(list)

def add(file, category, line, msg):
    issues[(file, category)].append((line, msg))

def check_broken_links(content, fname, lines):
    """Find all href="something.html" links and check if target exists."""
    for i, line in enumerate(lines, 1):
        for m in re.finditer(r'href=["\']([^"\']*\.html)["\']', line):
            target = m.group(1)
            if not target.startswith(('http://', 'https://', '#', 'mailto:')):
                # Extract just the filename part
                target_file = target.split('?')[0].split('#')[0]
                if target_file and not (BASE / target_file).exists():
                    add(fname, "BROKEN_LINK", i, f"href=\"{target}\" -> file does not exist")

def check_image_refs(content, fname, lines):
    """Find src="images/..." and check if images exist."""
    for i, line in enumerate(lines, 1):
        for m in re.finditer(r'src=["\']([^"\']*\.(?:png|jpg|jpeg|gif|svg|webp))["\']', line, re.I):
            src = m.group(1)
            if not src.startswith(('http://', 'https://', 'data:')):
                if src not in existing_images:
                    add(fname, "MISSING_IMAGE", i, f"src=\"{src}\" -> image does not exist in images/")

def check_dark_mode(content, fname, lines):
    """Check if file has dark mode support (data-theme="dark" script at bottom)."""
    has_dark_css = '[data-theme="dark"]' in content
    # Check for a script that toggles dark mode (typically sets data-theme)
    has_dark_script = 'data-theme' in content and ('script' in content.lower())
    # Check for toggle button
    has_toggle = 'dark' in content.lower() and ('toggle' in content.lower() or 'theme' in content.lower())
    
    if not has_dark_css:
        add(fname, "NO_DARK_MODE", 0, "No [data-theme=\"dark\"] CSS found")

def check_sidebar_pattern(content, fname, lines):
    """Check for consistent sidebar navigation pattern."""
    has_sb_hdr = '.sb-hdr' in content
    has_sb_user_card = '.sb-user-card' in content or 'sb-user-card' in content
    has_sb_cat = '.sb-cat-section' in content or 'sb-cat-section' in content
    
    # Some pages might use sb-nav-item pattern instead (newsfeed, profile)
    has_sb_nav = '.sb-nav-item' in content or 'sb-nav-item' in content
    has_sb_profile = '.sb-profile-card' in content or 'sb-profile-card' in content
    
    has_any_sidebar = has_sb_hdr or has_sb_nav or has_sb_profile
    
    if not has_any_sidebar:
        add(fname, "NO_SIDEBAR", 0, "No sidebar navigation pattern found (sb-hdr, sb-nav-item, sb-profile-card)")

def check_bilingual(content, fname, lines):
    """Check for Bengali/English bilingual text patterns."""
    has_bn = 'font-bn' in content or 'lang="bn"' in content
    has_en = 'font-en' in content
    
    # Check sidebar items have both BN and EN
    bn_items = len(re.findall(r'sb-nav-text-bn|sb-cat-text-bn|setting-bn|\.card-title-bn', content))
    en_items = len(re.findall(r'sb-nav-text-en|sb-cat-text-en|setting-en|\.card-title-en', content))
    
    if has_bn and not has_en:
        add(fname, "MISSING_BILINGUAL", 0, "Has Bengali but no English (font-en) translations found")

def check_responsive(content, fname, lines):
    """Check for responsive design breakpoints."""
    has_media = '@media' in content
    if not has_media:
        add(fname, "NO_RESPONSIVE", 0, "No @media queries found - missing responsive design")

def check_duplicate_functions(content, fname, lines):
    """Find function declarations and check for duplicates within file."""
    funcs = re.findall(r'function\s+(\w+)\s*\(', content)
    seen = {}
    for i, line in enumerate(lines, 1):
        for m in re.finditer(r'function\s+(\w+)\s*\(', line):
            fname_func = m.group(1)
            if fname_func in seen:
                add(fname, "DUP_FUNCTION", i, f"Duplicate function '{fname_func}' (first at line {seen[fname_func]})")
            else:
                seen[fname_func] = i

def check_unclosed_tags(content, fname, lines):
    """Basic check for obvious JS syntax issues."""
    # Check for unclosed script tags
    script_opens = len(re.findall(r'<script[\s>]', content))
    script_closes = len(re.findall(r'</script>', content))
    if script_opens != script_closes:
        add(fname, "SCRIPT_TAG_MISMATCH", 0, f"Script tag mismatch: {script_opens} opens vs {script_closes} closes")

def check_css_variables(content, fname, lines):
    """Check if CSS variables are used but not defined."""
    # Check for var(--xxx) usage
    used_vars = set(re.findall(r'var\(--([\w-]+)\)', content))
    # Check for :root definitions
    root_match = re.search(r':root\s*\{([^}]+(?:\{[^}]*\}[^}]*)*)\}', content, re.S)
    if root_match:
        defined = set(re.findall(r'--([\w-]+)\s*:', root_match.group(1)))
    else:
        defined = set()
    
    # If file links to variables.css, vars are defined externally
    has_ext_vars = 'variables.css' in content
    if has_ext_vars:
        return
    
    undefined = used_vars - defined
    if undefined and not has_ext_vars:
        for v in sorted(undefined):
            add(fname, "UNDEFINED_CSS_VAR", 0, f"var(--{v}) used but not defined in :root (and no variables.css linked)")

def check_missing_variables_css(content, fname, lines):
    """Check if file links to variables.css for shared styles."""
    if 'variables.css' not in content and ':root' not in content:
        add(fname, "NO_CSS_VARIABLES", 0, "No variables.css link and no local :root CSS variable definitions")

# Cross-file function duplicate check
all_functions = defaultdict(list)

# Run checks
print("Running comprehensive audit...\n")

for f in html_files:
    fname = f.name
    content = f.read_text(encoding='utf-8', errors='ignore')
    lines = content.split('\n')
    
    check_broken_links(content, fname, lines)
    check_image_refs(content, fname, lines)
    check_dark_mode(content, fname, lines)
    check_sidebar_pattern(content, fname, lines)
    check_bilingual(content, fname, lines)
    check_responsive(content, fname, lines)
    check_duplicate_functions(content, fname, lines)
    check_unclosed_tags(content, fname, lines)
    check_css_variables(content, fname, lines)
    
    # Collect all functions for cross-file check
    for m in re.finditer(r'function\s+(\w+)\s*\(', content):
        all_functions[m.group(1)].append(fname)

# Report
print("=" * 80)
print("COMPREHENSIVE HTML AUDIT REPORT — Jolshaa Fresh Sonnet")
print("=" * 80)

categories = defaultdict(list)
for (fname, cat), items in sorted(issues.items()):
    for line, msg in items:
        categories[cat].append((fname, line, msg))

cat_order = [
    "BROKEN_LINK", "MISSING_IMAGE", "NO_DARK_MODE", "NO_SIDEBAR",
    "NO_CSS_VARIABLES", "UNDEFINED_CSS_VAR", "MISSING_BILINGUAL",
    "NO_RESPONSIVE", "SCRIPT_TAG_MISMATCH", "DUP_FUNCTION"
]

cat_descriptions = {
    "BROKEN_LINK": "BROKEN INTERNAL LINKS (href points to non-existent file)",
    "MISSING_IMAGE": "MISSING IMAGE FILES (src references non-existent image)",
    "NO_DARK_MODE": "MISSING DARK MODE SUPPORT (no [data-theme='dark'] CSS)",
    "NO_SIDEBAR": "MISSING SIDEBAR NAVIGATION PATTERN",
    "NO_CSS_VARIABLES": "MISSING CSS VARIABLES (no variables.css link, no local :root)",
    "UNDEFINED_CSS_VAR": "UNDEFINED CSS VARIABLES (var(--x) used but not in :root)",
    "MISSING_BILINGUAL": "MISSING BILINGUAL TEXT (BN without EN translations)",
    "NO_RESPONSIVE": "MISSING RESPONSIVE DESIGN (no @media queries)",
    "SCRIPT_TAG_MISMATCH": "UNCLOSED/MISMATCHED SCRIPT TAGS",
    "DUP_FUNCTION": "DUPLICATE FUNCTION NAMES (within same file)",
}

total_issues = 0
for cat in cat_order:
    items = categories.get(cat, [])
    if not items:
        continue
    desc = cat_descriptions.get(cat, cat)
    print(f"\n{'─' * 80}")
    print(f"  [{len(items)} issues] {desc}")
    print(f"{'─' * 80}")
    for fname, line, msg in items:
        loc = f"Line {line}" if line else "Whole file"
        print(f"  {fname:40s} {loc:12s} {msg}")
        total_issues += 1

# Cross-file duplicate functions
print(f"\n{'─' * 80}")
print(f"  [CROSS-FILE] DUPLICATE FUNCTION NAMES (same name in multiple files)")
print(f"{'─' * 80}")
dup_count = 0
for func_name, files in sorted(all_functions.items()):
    if len(files) > 1 and func_name not in ('function', 'var'):
        file_list = ', '.join(sorted(set(files)))
        print(f"  {func_name:30s} found in: {file_list}")
        dup_count += 1
if dup_count == 0:
    print("  No cross-file duplicate functions found.")
total_issues += dup_count

print(f"\n{'=' * 80}")
print(f"  TOTAL ISSUES FOUND: {total_issues}")
print(f"{'=' * 80}")
