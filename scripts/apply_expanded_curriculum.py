import os
import re
import json

BASE_DIR = '/Users/mobile/Desktop/Dev/ncertGyata'

with open(os.path.join(BASE_DIR, 'assets/js/curriculum_data.js'), 'r', encoding='utf-8') as f:
    text = f.read()

# Read the chapters array from existing curriculum_data.js
# We can find existing chapters for class9 and class10
# Let's extract the array slice
match = re.search(r'chapters:\s*\[([\s\S]*?)\]\s*\};', text)
if not match:
    raise ValueError("Could not find chapters array in curriculum_data.js")

existing_chapters_raw = match.group(1)

# Import the new chapters from expand_curriculum
from expand_curriculum import C6_CHAPTERS, C7_CHAPTERS, C8_CHAPTERS

def chapter_to_js(ch):
    has_lab = "true" if ch.get("hasLab") else "false"
    lab_link = f",\n      labLink: '{ch['labLink']}'" if ch.get("labLink") else ""
    return f"""    {{
      id: '{ch['id']}',
      grade: '{ch['grade']}',
      gradeDisplay: '{ch['gradeDisplay']}',
      subject: '{ch['subject']}',
      chapterNumber: '{ch['chapterNumber']}',
      title: '{ch['title'].replace("'", "\\'")}',
      eli5: '{ch['eli5'].replace("'", "\\'")}',
      summary: '{ch['summary'].replace("'", "\\'")}',
      path: '{ch['path']}',
      tags: {json.dumps(ch['tags'])},
      xp: {ch['xp']},
      hasLab: {has_lab}{lab_link}
    }}"""

all_new_js = []
all_new_js.append("    /* ==========================================================================\n       CLASS 6 CURRICULUM\n       ========================================================================== */")
for c in C6_CHAPTERS:
    all_new_js.append(chapter_to_js(c))

all_new_js.append("    /* ==========================================================================\n       CLASS 7 CURRICULUM\n       ========================================================================== */")
for c in C7_CHAPTERS:
    all_new_js.append(chapter_to_js(c))

all_new_js.append("    /* ==========================================================================\n       CLASS 8 CURRICULUM\n       ========================================================================== */")
for c in C8_CHAPTERS:
    all_new_js.append(chapter_to_js(c))

new_chapters_code = ",\n".join(all_new_js) + ",\n" + existing_chapters_raw.strip()

FULL_CURRICULUM_JS = f"""/**
 * NCERT Gyata - Master Curriculum Dataset (Class 6 through Class 10)
 * Covers Mathematics, Science (Physics/Chem/Bio), Social Science, and English/Logic across Grades 6 to 10.
 */

window.GYATA_CURRICULUM = {{
  subjects: [
    {{ id: 'all', name: 'All Subjects', icon: '📚' }},
    {{ id: 'math', name: 'Mathematics', icon: '📐', color: '#a855f7' }},
    {{ id: 'science', name: 'Science', icon: '🔬', color: '#10b981' }},
    {{ id: 'social', name: 'Social Science', icon: '🏛️', color: '#6366f1' }},
    {{ id: 'english', name: 'English & Logic', icon: '✍️', color: '#f59e0b' }}
  ],
  grades: [
    {{ id: 'all', name: 'All Grades' }},
    {{ id: 'class6', name: 'Class 6' }},
    {{ id: 'class7', name: 'Class 7' }},
    {{ id: 'class8', name: 'Class 8' }},
    {{ id: 'class9', name: 'Class 9' }},
    {{ id: 'class10', name: 'Class 10' }}
  ],
  chapters: [
{new_chapters_code}
  ]
}};
"""

with open(os.path.join(BASE_DIR, 'assets/js/curriculum_data.js'), 'w', encoding='utf-8') as f:
    f.write(FULL_CURRICULUM_JS)

print("Updated assets/js/curriculum_data.js with Classes 6, 7, 8, 9, 10 successfully!")
