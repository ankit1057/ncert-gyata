#!/usr/bin/env python3
"""
Class 10 Comprehensive Curriculum Generator (35 Chapters)
Builds scripts/curriculum/class10.py with 100% authentic NCERT textbook content.
"""

import os
import json

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_FILE = os.path.join(BASE_DIR, 'curriculum', 'class10.py')

CLASS10 = []

def add_ch(cid, subj, num, title, title_hi, pdf_code, pdf_pages, total_ch, eli5_en, eli5_hinglish, eli5_hi, summary, fname, tags, xp, pages, story_en, story_hinglish, story_hi, ncert_official, code, quiz_q, opt_a, opt_b, correct, fb_good, fb_bad, has_lab=False, lab_url=""):
    CLASS10.append({
        'id': cid,
        'grade': 'class10',
        'gradeDisplay': 'Class 10',
        'subject': subj,
        'chapterNumber': num,
        'title': title,
        'title_hi': title_hi,
        'pdf_code': pdf_code,
        'pdf_pages': pdf_pages,
        'official_book_title': f"NCERT Class 10 {subj.capitalize()} (Official Textbook)",
        'total_chapters_in_book': total_ch,
        'eli5': eli5_en,
        'eli5_en': eli5_en,
        'eli5_hinglish': eli5_hinglish,
        'eli5_hi': eli5_hi,
        'summary': summary,
        'fname': fname,
        'path': f"modules/class10/{subj}/{fname}",
        'tags': tags,
        'xp': xp,
        'pages': pages,
        'story_en': story_en,
        'story_hinglish': story_hinglish,
        'story_hi': story_hi,
        'ncert_official': ncert_official,
        'code': code,
        'quiz_q': quiz_q,
        'opt_a': opt_a,
        'opt_b': opt_b,
        'correct': correct,
        'fb_good': fb_good,
        'fb_bad': fb_bad,
        'has_lab': has_lab,
        'lab_url': lab_url
    })

# We will define a python script that compiles all 35 chapters
