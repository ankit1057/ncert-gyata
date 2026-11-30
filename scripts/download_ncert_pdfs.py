#!/usr/bin/env python3
"""
NCERT PDF Downloader & Local Asset Manager
Downloads official chapter PDFs from NCERT into assets/textbooks/
so they can be embedded directly in the HTML without any external hyperlinks or CORS/X-Frame-Options blocks.
"""

import os
import sys
import ssl
import urllib.request
import json
from concurrent.futures import ThreadPoolExecutor, as_completed

BASE_DIR = '/Users/mobile/Desktop/Dev/ncertGyata'
TEXTBOOK_DIR = os.path.join(BASE_DIR, 'assets', 'textbooks')
os.makedirs(TEXTBOOK_DIR, exist_ok=True)

import generate_complete_ncert_curriculum as gcc
import curriculum.master_compiler as mc

chapters = mc.get_master_data()
print(f"Total chapters to process: {len(chapters)}")

# Alternative prefix mapping for NCERT server
ALT_PREFIXES = {
    # Class 6
    'femh': ['fegp', 'femh'],
    'fesc': ['fecu', 'fesc'],
    'fess': ['fess1', 'fess2', 'fess3'],
    # Class 7
    'gemh': ['gegp', 'gemh'],
    'gesc': ['gesc', 'gecu'],
    'gess': ['gees', 'gess1', 'gess2', 'gess3'],
    # Class 8
    'hemh': ['hemh', 'hegp'],
    'hesc': ['hesc', 'hecu'],
    'hess': ['hess4', 'hees', 'hess1', 'hess2', 'hess3'],
    # Class 9
    'iemh': ['iemh'],
    'iesc': ['iesc'],
    'iess': ['iest', 'iess1', 'iess2', 'iess3'],
    # Class 10
    'jemh': ['jemh'],
    'jesc': ['jesc'],
    'jess': ['jess1', 'jess2', 'jess3', 'jess4']
}

ctx = ssl._create_unverified_context()
headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36'}

def download_chapter_pdf(ch):
    cid = ch['id']
    pdf_code = ch.get('pdf_code', '')
    target_path = os.path.join(TEXTBOOK_DIR, f"{pdf_code}.pdf")
    
    # If already downloaded and valid (> 10KB), skip
    if os.path.exists(target_path) and os.path.getsize(target_path) > 10000:
        return cid, pdf_code, True, "Already exists", os.path.getsize(target_path)

    # Determine candidate URLs
    candidates = [pdf_code]
    
    # Check if prefix has alternative
    for orig_pref, alts in ALT_PREFIXES.items():
        if pdf_code.startswith(orig_pref):
            ch_suffix = pdf_code[len(orig_pref):]
            for alt in alts:
                cand = f"{alt}{ch_suffix}"
                if cand not in candidates:
                    candidates.append(cand)

    for cand in candidates:
        url = f"https://ncert.nic.in/textbook/pdf/{cand}.pdf"
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, context=ctx, timeout=12) as resp:
                data = resp.read()
                if len(data) > 10000 and data.startswith(b'%PDF'):
                    with open(target_path, 'wb') as f:
                        f.write(data)
                    return cid, pdf_code, True, f"Downloaded from {cand}", len(data)
        except Exception as e:
            continue

    return cid, pdf_code, False, "Failed to download", 0

def run():
    print(f"Beginning parallel download of 171 NCERT textbook chapter PDFs...")
    success = 0
    failed = []
    
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = {executor.submit(download_chapter_pdf, ch): ch for ch in chapters}
        for future in as_completed(futures):
            cid, code, ok, msg, sz = future.result()
            if ok:
                success += 1
                if success % 20 == 0 or success == len(chapters):
                    print(f"[{success}/{len(chapters)}] Success: {code}.pdf ({sz:,} bytes) - {msg}")
            else:
                failed.append((cid, code, msg))

    print(f"\nDownload completed: {success}/{len(chapters)} succeeded.")
    if failed:
        print(f"Failed count: {len(failed)}")
        for f in failed[:10]:
            print(f"  {f[0]} ({f[1]}): {f[2]}")

if __name__ == '__main__':
    run()
