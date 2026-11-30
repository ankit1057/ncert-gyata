#!/usr/bin/env python3
"""
Curriculum Data Builder Helper
Generates rich, authentic HTML content for any NCERT chapter with:
- Official NCERT Textbook Header Seal & PDF links
- Physical Page Markers with IDs
- Verbatim Sections, Definitions & Theorems
- Solved Textbook Examples with Step-by-Step Solutions
- In-Text & Chapter Exercises with Expandable Accordions (<details>)
- 3-Step Problem Solving Master Recipes (.ncert-recipe-box)
- Common Exam Traps & Misconceptions (.ncert-pitfall-box)
- Real-World Practical Connections (.ncert-realworld-box)
- Official 'What You Have Learnt' Summary Points
- 3-Language Stories & Mental Models (English, Hinglish, Hindi)
- Pyodide in-browser Python Code
- Concept Checkpoint Quiz (+50 XP)
"""

def make_page_marker(page_num, topic_title):
    return f"""
      <div class="ncert-page-marker" id="ncert-page-{page_num}">
        <span class="page-badge">📖 NCERT Textbook · Page {page_num}</span>
        <span class="page-topic">{topic_title}</span>
      </div>
"""

def make_theorem_box(title, text):
    return f"""
      <div class="ncert-theorem-box">
        <h4>{title}</h4>
        <p style="margin: 0; line-height: 1.8;">{text}</p>
      </div>
"""

def make_activity_box(title, text):
    return f"""
      <div class="ncert-activity-box">
        <h4>🧪 {title}</h4>
        <p style="margin: 0; line-height: 1.8;">{text}</p>
      </div>
"""

def make_example_card(title, question, solution):
    return f"""
      <div class="ncert-example-card">
        <div class="ncert-example-title">📌 {title}</div>
        <p style="color: #fff; font-weight: 600; margin-bottom: 0.5rem;"><strong>Question:</strong> {question}</p>
        <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
          <strong style="color: var(--emerald);">Official NCERT Step-by-Step Solution:</strong><br>
          {solution}
        </div>
      </div>
"""

def make_exercise_accordion(q_title, tag, answer):
    return f"""
      <details class="ncert-exercise-accordion">
        <summary class="ncert-exercise-header">
          <span>{q_title}</span>
          <span style="color: var(--accent); font-size: 0.8rem; font-family: var(--font-mono);">[{tag} · Click to reveal solution ▾]</span>
        </summary>
        <div class="ncert-exercise-body">
          <strong style="color: var(--emerald);">Step-by-Step Solution:</strong><br>
          {answer}
        </div>
      </details>
"""

def make_recipe_box(title, steps):
    steps_html = "".join([f"<li style='margin-bottom: 0.5rem;'><strong style='color: var(--accent);'>{step_title}:</strong> {step_body}</li>" for step_title, step_body in steps])
    return f"""
      <div class="ncert-recipe-box">
        <div class="recipe-badge">🍳 3-STEP PROBLEM-SOLVING RECIPE: {title}</div>
        <p style="color: var(--ink-muted); font-size: 0.88rem; margin: 0.4rem 0 0.8rem;">Follow these 3 foolproof steps to solve any problem in this section:</p>
        <ol class="recipe-steps-list" style="margin-left: 1.25rem; line-height: 1.7;">
          {steps_html}
        </ol>
      </div>
"""

def make_pitfall_box(title, trap, truth, tip=""):
    tip_html = f"<div class='pitfall-pro-tip' style='margin-top: 0.75rem; padding: 0.5rem 0.8rem; background: rgba(56, 189, 248, 0.1); border-left: 3px solid var(--accent); border-radius: 4px; font-size: 0.85rem; color: #bae6fd;'><strong>💡 Exam Pro-Tip:</strong> {tip}</div>" if tip else ""
    return f"""
      <div class="ncert-pitfall-box">
        <div class="pitfall-badge">⚠️ COMMON EXAM TRAP: {title}</div>
        <div class="pitfall-grid">
          <div class="pitfall-item trap">
            <span class="pitfall-label">❌ The Common Trap / Misconception</span>
            <p style="margin: 0.25rem 0 0; color: #fecdd3; font-size: 0.88rem; line-height: 1.6;">{trap}</p>
          </div>
          <div class="pitfall-item truth">
            <span class="pitfall-label">✅ The First Principle / Correct Method</span>
            <p style="margin: 0.25rem 0 0; color: #a7f3d0; font-size: 0.88rem; line-height: 1.6;">{truth}</p>
          </div>
        </div>
        {tip_html}
      </div>
"""

def make_realworld_box(title, description):
    return f"""
      <div class="ncert-realworld-box">
        <div class="realworld-badge">🌍 REAL-WORLD CONNECTION: {title}</div>
        <p style="margin: 0.4rem 0 0; line-height: 1.8; color: #cbd5e1; font-size: 0.92rem;">{description}</p>
      </div>
"""

def make_summary_box(points):
    pts_html = "\n".join([f"<li>{p}</li>" for p in points])
    return f"""
      <div class="ncert-summary-box">
        <h3>📌 What You Have Learnt (Official NCERT Summary)</h3>
        <ul style="color: var(--ink-secondary); line-height: 1.8; margin-left: 1.25rem;">
          {pts_html}
        </ul>
      </div>
"""

def build_ncert_official_html(grade_display, subject, chapter_num, title, pdf_code, pdf_pages, content_blocks):
    seal = f"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">{grade_display} {subject.capitalize()} · {chapter_num}: {title} (Official Code: {pdf_code})</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Physical Book {pdf_pages}</span>
        </div>
        {''.join(content_blocks)}
      </div>
"""
    return seal
