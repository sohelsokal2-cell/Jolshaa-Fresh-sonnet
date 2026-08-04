#!/usr/bin/env python3
import os, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
BASE = r"F:\Jolshaa Fresh sonnet"
img_dir = os.path.join(BASE, "images")
existing = set()
for f in os.listdir(img_dir):
    fp = os.path.join(img_dir, f)
    if os.path.isfile(fp):
        key = "images/" + f
        existing.add(key)
        print(f"  Added: {key}")

print(f"\nTotal images: {len(existing)}")
print("\nChecking if references match:")
refs = [
    "images/card_meal_1783598025690.png",
    "images/card_rickshaw_1783598075647.png",
    "images/card_video_call_1783598116850.png",
    "images/card_tea_shop_1783598165220.png",
    "images/post_community_1783606546707.png",
    "images/post_factcheck_1783606561350.png",
    "images/profile_cover_photo_1783610015722.png",
    "images/reel_video_frame_1783608713688.png",
]
for r in refs:
    print(f"  {r} -> {'EXISTS' if r in existing else 'MISSING'}")
