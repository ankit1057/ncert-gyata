#!/usr/bin/env python3
"""
Common Template & Rendering Engine for NCERT Authentic Chapters
Builds accessible HTML modules with:
1. Direct Official NCERT PDF download/portal integration
2. Page-by-page extracted authentic NCERT textbook pages with accessible markers
3. Multi-language intuition & stories (English, Hinglish, Hindi) with reactive auto-refresh
4. In-browser Python sandbox (Pyodide)
5. Concept Checkpoint Quiz
"""

import os
import re

CHAPTER_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>__TITLE__ · __GRADE_DISPLAY__ __SUBJECT_TITLE__ · NCERT Gyata</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;600;700&family=Inter:wght@400;600;700;800;900&family=Outfit:wght@700;800;900&family=Noto+Sans+Devanagari:wght@400;600;700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../../../assets/css/style.css">
  <link rel="stylesheet" href="../../../assets/css/gamification.css">
  <link rel="stylesheet" href="../../../assets/css/lab.css">
  <script src="https://polyfill.io/v3/polyfill.min.js?features=es6"></script>
  <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
  <script src="https://cdn.jsdelivr.net/pyodide/v0.26.2/full/pyodide.js"></script>
  <style>
    .ncert-page-jump-bar {
      display: flex;
      align-items: center;
      gap: 0.5rem;
      flex-wrap: wrap;
      background: rgba(15, 23, 42, 0.4);
      border: 1px solid var(--line);
      border-radius: var(--radius-sm);
      padding: 0.6rem 1rem;
      margin: 1.25rem 0;
      font-family: var(--font-mono);
      font-size: 0.82rem;
    }
    .page-jump-chip {
      color: var(--accent);
      background: rgba(56, 189, 248, 0.1);
      border: 1px solid rgba(56, 189, 248, 0.25);
      padding: 0.2rem 0.5rem;
      border-radius: 4px;
      text-decoration: none;
      transition: all 0.15s ease;
    }
    .page-jump-chip:hover {
      background: var(--accent);
      color: #0f172a;
      text-decoration: none;
    }
  </style>
</head>
<body data-theme="dark">
  <header class="top-nav">
    <div class="brand-group">
      <a href="../../../index.html" class="brand-logo">ज्ञ</a>
      <div class="brand-title">
        <a href="../../../index.html" class="brand-name">NCERT Gyata</a>
        <span class="brand-tagline">__GRADE_DISPLAY__ · __SUBJECT_TITLE__</span>
      </div>
    </div>
    <div class="player-stats-bar">
      <!-- Global Language Switcher -->
      <div class="lang-switcher-bar" style="margin: 0; padding: 0.2rem 0.4rem; background: rgba(0,0,0,0.25);">
        <button class="lang-pill-btn active" id="btn-lang-en" onclick="switchLanguage('en')">🇬🇧 EN</button>
        <button class="lang-pill-btn" id="btn-lang-hinglish" onclick="switchLanguage('hinglish')">🇮🇳 Hinglish</button>
        <button class="lang-pill-btn" id="btn-lang-hi" onclick="switchLanguage('hi')">🕉️ हिंदी</button>
      </div>

      <div class="stat-pill xp-pill"><span id="user-xp">0</span> XP</div>
      <div class="stat-pill streak-pill"><span class="streak-flame">🔥</span> <span id="user-streak">1</span>d</div>
      <a href="../../../index.html" class="btn btn-secondary" style="padding: 0.35rem 0.75rem; font-size: 0.82rem;">← Workshop Hub</a>
    </div>
  </header>

  <main class="lesson-container">
    <div class="lesson-header">
      <div class="lesson-breadcrumbs">__GRADE_DISPLAY__ &gt; __SUBJECT_TITLE__ &gt; __CHAPTER_NUMBER__</div>
      <h1 class="lesson-title">__TITLE__</h1>
      
      <!-- Multi-Language Switcher Bar -->
      <div class="lang-switcher-bar">
        <span style="font-size: 0.78rem; font-weight: 800; color: #94a3b8; margin-right: 0.25rem;">INTUITIVE STORY LANGUAGE:</span>
        <button class="lang-pill-btn active" id="sub-lang-en" onclick="switchLanguage('en')">🇬🇧 English</button>
        <button class="lang-pill-btn" id="sub-lang-hinglish" onclick="switchLanguage('hinglish')">🇮🇳 Hinglish</button>
        <button class="lang-pill-btn" id="sub-lang-hi" onclick="switchLanguage('hi')">🕉️ हिंदी</button>
      </div>

      <div class="lesson-meta">
        <div class="lesson-meta-item">⏱️ Full NCERT Textbook Content + Stories</div>
        <div class="lesson-meta-item">🌟 Earn +__XP__ XP</div>
        <div class="lesson-meta-item">🐍 In-Browser Python Sandbox</div>
      </div>
    </div>

    <!-- OFFICIAL NCERT EMBEDDED TEXTBOOK VIEWER (ZERO HYPERLINKS, 100% IN-PAGE) -->
    <div class="ncert-embedded-pdf-container" role="region" aria-label="Official NCERT Embedded Textbook">
      <div class="ncert-pdf-header-bar">
        <div class="ncert-pdf-title-group">
          <span class="ncert-seal-badge">📖 OFFICIAL NCERT TEXTBOOK</span>
          <strong style="color: #fff; font-size: 1.05rem;">__OFFICIAL_BOOK_TITLE__ · __CHAPTER_NUMBER__: __TITLE__</strong>
        </div>
        <div style="display: flex; align-items: center; gap: 0.75rem;">
          <span style="font-family: var(--font-mono); font-size: 0.82rem; color: var(--accent);">Physical Book: __PDF_PAGES__</span>
          <span style="background: rgba(16, 185, 129, 0.15); color: var(--emerald); border: 1px solid rgba(16, 185, 129, 0.3); padding: 0.2rem 0.5rem; border-radius: 4px; font-size: 0.75rem; font-weight: 700;">✓ In-Page Embedded PDF</span>
        </div>
      </div>

      <!-- Live In-Page PDF Frame Embed -->
      <div class="ncert-pdf-viewer-frame-wrap">
        <object data="../../../assets/textbooks/__PDF_CODE__.pdf" type="application/pdf" class="ncert-embedded-pdf-object" width="100%" height="820px">
          <iframe src="../../../assets/textbooks/__PDF_CODE__.pdf" class="ncert-embedded-pdf-iframe" width="100%" height="820px" style="border: none;">
            <p style="padding: 2rem; color: var(--ink-secondary); text-align: center;">Your browser does not support inline PDF rendering. The full textbook curriculum is extracted in detail below.</p>
          </iframe>
        </object>
      </div>
    </div>

    __PAGE_JUMP_BAR__

    __LAB_BANNER__

    <!-- PART 1: THE GYATA STORY & NOVICE INTUITION (3 Languages) -->
    <div class="lang-pane active" id="pane-en">
      <h2 style="color: var(--amber); font-size: 1.4rem; margin: 1.5rem 0 0.5rem;">✨ Part 1: The Intuitive Story &amp; Mental Model (English)</h2>
      __STORY_EN__
    </div>

    <div class="lang-pane" id="pane-hinglish">
      <h2 style="color: var(--amber); font-size: 1.4rem; margin: 1.5rem 0 0.5rem;">✨ Part 1: Desi Kahani &amp; Intuitive Funda (Hinglish)</h2>
      __STORY_HINGLISH__
    </div>

    <div class="lang-pane" id="pane-hi">
      <h2 style="color: var(--amber); font-size: 1.4rem; margin: 1.5rem 0 0.5rem;">✨ भाग 1: सरल कहानी और मौलिक समझ (हिंदी)</h2>
      __STORY_HI__
    </div>

    <!-- PART 2: AUTHENTIC NCERT TEXTBOOK PAGES AS-IS -->
    <h2 style="color: #38bdf8; font-size: 1.45rem; margin: 2.5rem 0 0.75rem;">📖 Part 2: Official NCERT Textbook Curriculum (Page-by-Page Extraction)</h2>
    <p style="color: var(--ink-secondary); font-size: 0.95rem; margin-bottom: 1.5rem;">
      Authentic, verbatim sections extracted directly from the physical NCERT textbook (__PDF_CODE__.pdf), including formal definitions, theorems, mathematical proofs, solved textbook examples, and in-text activities:
    </p>

    __NCERT_OFFICIAL__

    <!-- PART 3: IN-BROWSER PYTHON COMPUTATIONAL LAB -->
    <h2 style="color: var(--emerald); font-size: 1.45rem; margin: 2.5rem 0 0.75rem;">🐍 Part 3: Python In-Browser Computational Verification</h2>
    <p style="color: var(--ink-secondary); font-size: 0.95rem; margin-bottom: 1rem;">
      Numerically verify the chapter equations using live CPython in WebAssembly. Tweak parameters and watch the mathematical laws hold true:
    </p>
    <div class="code-sandbox-card">
      <div class="sandbox-header">
        <div class="sandbox-title-group">
          <span>🐍 Pyodide WebAssembly Execution Engine</span>
        </div>
        <div class="sandbox-controls">
          <button class="run-code-btn" id="run-py-btn">▶ Run Code</button>
        </div>
      </div>
      <div class="sandbox-body">
        <textarea class="code-editor-area" id="py-code" rows="11">__PY_CODE__</textarea>
        <div class="terminal-output-pane" id="py-output">
          <span class="pyodide-status">Click 'Run Code' to execute in browser WebAssembly...</span>
        </div>
      </div>
    </div>

    <!-- PART 4: CONCEPT CHECKPOINT QUIZ -->
    <h2 style="color: #c084fc; font-size: 1.45rem; margin: 2.5rem 0 0.75rem;">🎯 Part 4: Concept Checkpoint Quiz (Earn +50 XP)</h2>
    <div class="quiz-box">
      <div class="quiz-header">
        <span class="quiz-tag">First-Principles Checkpoint</span>
      </div>
      <div class="quiz-question" style="font-size: 1.05rem; font-weight: 700; color: #fff; margin-bottom: 1.25rem;">
        __QUIZ_Q__
      </div>
      <div class="quiz-options">
        <div class="quiz-option" onclick="checkAnswer(this, __IS_A_CORRECT__, '__QUIZ_FB_A__')">
          <strong>A)</strong> __QUIZ_OPT_A__
        </div>
        <div class="quiz-option" onclick="checkAnswer(this, __IS_B_CORRECT__, '__QUIZ_FB_B__')">
          <strong>B)</strong> __QUIZ_OPT_B__
        </div>
      </div>
      <div class="quiz-feedback" id="quiz-fb"></div>
    </div>

    <!-- Lesson Completion Action -->
    <div style="margin-top: 3rem; text-align: center;">
      <button class="btn btn-emerald" id="btn-complete-lesson" style="padding: 0.85rem 2.2rem; font-size: 1.05rem;">
        ✅ Mark Lesson Complete (+__XP__ XP)
      </button>
    </div>
  </main>

  <script src="../../../assets/js/state.js"></script>
  <script src="../../../assets/js/audio.js"></script>
  <script src="../../../assets/js/pyodide_runner.js"></script>
  <script>
    // Record this lesson as the last visited lesson for 1-click resume
    document.addEventListener('DOMContentLoaded', () => {
      if (window.GyataState && window.GyataState.setLastVisitedLesson) {
        window.GyataState.setLastVisitedLesson({
          id: '__ID__',
          title: '__TITLE__',
          gradeDisplay: '__GRADE_DISPLAY__',
          gradeId: '__GRADE_ID__',
          subject: '__SUBJECT__',
          chapterNumber: '__CHAPTER_NUMBER__',
          path: '__PATH__',
          xp: __XP__
        });
      }
    });

    // Multi-Language Switcher Logic with instant auto-refresh
    function switchLanguage(lang) {
      if (!['en', 'hinglish', 'hi'].includes(lang)) lang = 'en';

      document.querySelectorAll('.lang-pill-btn').forEach(b => {
        if (b.id.endsWith(lang)) b.classList.add('active');
        else b.classList.remove('active');
      });

      document.querySelectorAll('.lang-pane').forEach(p => p.classList.remove('active'));
      const activePane = document.getElementById('pane-' + lang);
      if (activePane) activePane.classList.add('active');

      document.documentElement.lang = lang === 'hi' ? 'hi' : 'en';

      if (window.GyataState && window.GyataState.setLanguage) {
        window.GyataState.setLanguage(lang);
      }
      if (window.GyataAudio) window.GyataAudio.playClick();
    }

    // Auto-refresh when language changes globally
    window.addEventListener('gyata:language-changed', (e) => {
      const newLang = e.detail && e.detail.language ? e.detail.language : 'en';
      switchLanguage(newLang);
    });

    // Restore saved language preference on load
    document.addEventListener('DOMContentLoaded', () => {
      const savedLang = (window.GyataState && window.GyataState.getLanguage) ? window.GyataState.getLanguage() : 'en';
      switchLanguage(savedLang);
    });

    let answered = false;
    function checkAnswer(element, isCorrect, feedback) {
      if (answered) return;
      answered = true;
      const fb = document.getElementById('quiz-fb');
      fb.style.display = 'block';
      if (isCorrect) {
        element.classList.add('correct');
        fb.className = 'quiz-feedback correct';
        fb.textContent = '🎉 ' + feedback;
        window.GyataState.addXP(50);
        if (window.GyataAudio) window.GyataAudio.playQuestComplete();
      } else {
        element.classList.add('incorrect');
        fb.className = 'quiz-feedback incorrect';
        fb.textContent = '❌ ' + feedback;
        if (window.GyataAudio) window.GyataAudio.playObstacleHit();
      }
    }

    document.getElementById('btn-complete-lesson').addEventListener('click', () => {
      window.GyataState.completeChapter('__ID__', __XP__);
      const btn = document.getElementById('btn-complete-lesson');
      btn.textContent = '🎉 Completed! +__XP__ XP Recorded';
      btn.disabled = true;
    });
  </script>
</body>
</html>
"""

def render_chapter_html(ch_data):
    """Fills the CHAPTER_TEMPLATE with authentic NCERT chapter metadata and contents."""
    lab_banner = ""
    if ch_data.get('has_lab') and ch_data.get('lab_url'):
        lab_banner = f"""
    <div style="background: rgba(56, 189, 248, 0.12); border: 1px solid var(--accent); border-radius: var(--radius-md); padding: 1rem 1.25rem; margin: 1.5rem 0; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 1rem;">
      <div>
        <strong style="color: #38bdf8; font-size: 1rem;">🚀 Interactive 3D Simulation Available!</strong>
        <div style="color: var(--ink-secondary); font-size: 0.85rem; margin-top: 0.2rem;">Run real-time numerical simulations with 3D vector fields, collisions, and trajectory curves.</div>
      </div>
      <a href="{ch_data['lab_url']}" class="btn btn-primary" style="padding: 0.5rem 1rem; font-size: 0.85rem; white-space: nowrap;">
        Open 3D Lab ➔
      </a>
    </div>
"""

    # Generate page jump bar
    pages_list = ch_data.get('pages', [])
    page_chips = []
    for p in pages_list:
        p_num = p.get('page_num', '')
        page_chips.append(f'<a href="#ncert-page-{p_num}" class="page-jump-chip">Page {p_num}</a>')
    
    page_jump_bar = ""
    if page_chips:
        page_jump_bar = f"""
    <nav class="ncert-page-jump-bar" aria-label="Jump to NCERT Textbook Page">
      <span style="font-size: 0.78rem; font-weight: 700; color: var(--ink-muted); margin-right: 0.5rem;">JUMP TO NCERT PAGE:</span>
      {' '.join(page_chips)}
    </nav>
"""

    is_a_correct = "true" if ch_data.get('correct') == 'A' else "false"
    is_b_correct = "true" if ch_data.get('correct') == 'B' else "false"
    fb_a = ch_data.get('fb_good', 'Correct!') if ch_data.get('correct') == 'A' else ch_data.get('fb_bad', 'Incorrect.')
    fb_b = ch_data.get('fb_good', 'Correct!') if ch_data.get('correct') == 'B' else ch_data.get('fb_bad', 'Incorrect.')

    # Compute portal url
    book_code = ch_data.get('book_code', ch_data.get('pdf_code', '')[:5])
    ch_num_raw = re.sub(r'[^0-9]', '', ch_data.get('chapterNumber', '1')) or '1'
    ch_num_int = int(ch_num_raw)
    portal_url = f"https://ncert.nic.in/textbook.php?{book_code}={ch_num_int}-{ch_data.get('total_chapters_in_book', 14)}"

    html = CHAPTER_TEMPLATE
    replacements = {
        '__ID__': ch_data['id'],
        '__TITLE__': ch_data['title'],
        '__GRADE_DISPLAY__': ch_data['gradeDisplay'],
        '__GRADE_ID__': ch_data['grade'],
        '__SUBJECT__': ch_data['subject'],
        '__SUBJECT_TITLE__': ch_data['subject'].capitalize(),
        '__CHAPTER_NUMBER__': ch_data['chapterNumber'],
        '__PATH__': ch_data['path'],
        '__XP__': str(ch_data.get('xp', 100)),
        '__PDF_CODE__': ch_data.get('pdf_code', ''),
        '__PDF_PAGES__': ch_data.get('pdf_pages', 'Pages 1-20'),
        '__OFFICIAL_BOOK_TITLE__': ch_data.get('official_book_title', f"NCERT {ch_data['gradeDisplay']} {ch_data['subject'].capitalize()} Textbook"),
        '__PORTAL_URL__': portal_url,
        '__PAGE_JUMP_BAR__': page_jump_bar,
        '__LAB_BANNER__': lab_banner,
        '__STORY_EN__': ch_data.get('story_en', ''),
        '__STORY_HINGLISH__': ch_data.get('story_hinglish', ''),
        '__STORY_HI__': ch_data.get('story_hi', ''),
        '__NCERT_OFFICIAL__': ch_data.get('ncert_official', ''),
        '__PY_CODE__': ch_data.get('code', '# Python simulation code').strip(),
        '__QUIZ_Q__': ch_data.get('quiz_q', 'What is the core principle of this chapter?'),
        '__QUIZ_OPT_A__': ch_data.get('opt_a', 'Option A'),
        '__QUIZ_OPT_B__': ch_data.get('opt_b', 'Option B'),
        '__IS_A_CORRECT__': is_a_correct,
        '__IS_B_CORRECT__': is_b_correct,
        '__QUIZ_FB_A__': fb_a.replace("'", "\\'"),
        '__QUIZ_FB_B__': fb_b.replace("'", "\\'")
    }

    for k, v in replacements.items():
        html = html.replace(k, v)

    return html
