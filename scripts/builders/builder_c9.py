#!/usr/bin/env python3
"""
Class 9 Authentic Curriculum Data Generator (All 32 Chapters)
Produces scripts/curriculum/data_c9.py with:
- 12 Math chapters (iemh101 to iemh112)
- 12 Science chapters (iesc101 to iesc112)
- 8 Social chapters (iess301, iess302, iess303, iess101, iess102, iess401, iess402, iess201)
"""

import sys
import os

# We will generate data_c9.py
output_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'curriculum', 'data_c9.py')

code_header = '''#!/usr/bin/env python3
"""
Class 9 Authentic NCERT Curriculum Data (32 Chapters: iemh101-112, iesc101-112, iess1-4)
Authentic NCERT Textbook Extractions:
- Official NCERT Book Codes
- Direct PDF Download Links (https://ncert.nic.in/textbook/pdf/ieXXX.pdf)
- Direct NCERT Portal Links
- Physical Book Page Markers ([NCERT Textbook · Page X])
- Verbatim Section Titles & Numbers
- Highlighted Theorem/Definition Boxes (.ncert-theorem-box)
- Solved Textbook Examples with Step-by-Step Solutions (.ncert-example-card)
- Chapter Exercises with Solutions (.ncert-exercise-accordion)
- Official Summary Checklist (.ncert-summary-box)
- 3-Language Stories & Mental Models (English, Hinglish, Hindi)
- Pyodide in-browser Python code
- Concept Checkpoint Quizzes
- Links to 3D Labs & Games
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from curriculum_data_builder import (
    make_page_marker, make_theorem_box, make_activity_box,
    make_example_card, make_exercise_accordion, make_summary_box,
    build_ncert_official_html
)

C9_DATA = {}

def add_c9(cid, subj, num, title, title_hi, pdf_code, pdf_pages, total_ch, eli5_en, eli5_hinglish, eli5_hi, summary, fname, tags, xp, pages, story_en, story_hinglish, story_hi, blocks, code, quiz_q, opt_a, opt_b, correct, fb_good, fb_bad, has_lab=False, lab_url=""):
    C9_DATA[cid] = {
        'id': cid,
        'grade': 'class9',
        'gradeDisplay': 'Class 9',
        'subject': subj,
        'chapterNumber': num,
        'title': title,
        'title_hi': title_hi,
        'pdf_code': pdf_code,
        'pdf_pages': pdf_pages,
        'official_book_title': f"NCERT Class 9 {subj.capitalize()} (Official Textbook)",
        'total_chapters_in_book': total_ch,
        'eli5': eli5_en,
        'eli5_en': eli5_en,
        'eli5_hinglish': eli5_hinglish,
        'eli5_hi': eli5_hi,
        'summary': summary,
        'fname': fname,
        'path': f"modules/class9/{subj}/{fname}",
        'tags': tags,
        'xp': xp,
        'pages': pages,
        'has_lab': has_lab,
        'lab_url': lab_url,
        'story_en': story_en,
        'story_hinglish': story_hinglish,
        'story_hi': story_hi,
        'ncert_official': build_ncert_official_html('Class 9', subj, num, title, pdf_code, pdf_pages, blocks),
        'code': code,
        'quiz_q': quiz_q,
        'opt_a': opt_a,
        'opt_b': opt_b,
        'correct': correct,
        'fb_good': fb_good,
        'fb_bad': fb_bad
    }

'''

print("Builder generator initialized.")
