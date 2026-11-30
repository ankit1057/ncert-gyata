import os
import re

BASE_DIR = "/Users/mobile/Desktop/Dev/ncertGyata"

with open(os.path.join(BASE_DIR, "assets/js/curriculum_data.js"), "r", encoding="utf-8") as f:
    text = f.read()

# Extract chapter objects
# Regex to find id, gradeDisplay, subject, chapterNumber, title, eli5, summary, path, xp
pattern = re.compile(
    r"id:\s*'([^']+)',\s*"
    r"grade:\s*'([^']+)',\s*"
    r"gradeDisplay:\s*'([^']+)',\s*"
    r"subject:\s*'([^']+)',\s*"
    r"chapterNumber:\s*'([^']+)',\s*"
    r"title:\s*'([^']+)',\s*"
    r"eli5:\s*'([^']+)',\s*"
    r"summary:\s*'([^']+)',\s*"
    r"path:\s*'([^']+)',\s*"
    r"(?:[^}]*?)xp:\s*(\d+)",
    re.DOTALL
)

matches = pattern.findall(text)
print(f"Extracted {len(matches)} chapter definitions from curriculum_data.js")

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} · {gradeDisplay} · NCERT Gyata</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;600;700&family=Inter:wght@400;600;700;800;900&family=Outfit:wght@700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="../../../assets/css/style.css">
  <link rel="stylesheet" href="../../../assets/css/gamification.css">
  <link rel="stylesheet" href="../../../assets/css/lab.css">
  <script src="https://polyfill.io/v3/polyfill.min.js?features=es6"></script>
  <script id="MathJax-script" async src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js"></script>
  <script src="https://cdn.jsdelivr.net/pyodide/v0.26.2/full/pyodide.js"></script>
</head>
<body data-theme="dark">

  <header class="top-nav">
    <div class="brand-group">
      <a href="../../../index.html" class="brand-logo">ज्ञ</a>
      <div class="brand-title">
        <a href="../../../index.html" class="brand-name">NCERT Gyata</a>
        <span class="brand-tagline">{gradeDisplay} · {chapterNumber}</span>
      </div>
    </div>
    <div class="player-stats-bar">
      <div class="stat-pill xp-pill"><span id="user-xp">0</span> XP</div>
      <div class="stat-pill streak-pill"><span class="streak-flame">🔥</span> <span id="user-streak">1</span>d</div>
      <a href="../../../index.html" class="btn btn-secondary" style="padding: 0.35rem 0.75rem; font-size: 0.82rem;">← Hub</a>
    </div>
  </header>

  <main class="lesson-container">
    <div class="lesson-header">
      <div class="lesson-breadcrumbs">{gradeDisplay} &gt; {subjectDisplay} &gt; {chapterNumber}</div>
      <h1 class="lesson-title">{title}</h1>
      <div class="lesson-meta">
        <div class="lesson-meta-item">⏱️ 15 min read &amp; practice</div>
        <div class="lesson-meta-item">🌟 Earn +{xp} XP</div>
        <div class="lesson-meta-item">🐍 In-Browser Python Sandbox</div>
      </div>
    </div>

    <!-- ELI5 Hook -->
    <div class="eli5-box">
      <div class="eli5-tag">Explain Like I'm 5</div>
      <div class="eli5-title">The First Principles Analogy</div>
      <p style="color: var(--ink-secondary); line-height: 1.6; margin: 0;">
        {eli5}
      </p>
    </div>

    <!-- What Broke Without This -->
    <div class="incident-box">
      <div class="incident-tag">Why We Need This (The Breakdown Without It)</div>
      <p style="color: #fecdd3; line-height: 1.6; margin: 0;">
        {summary}
      </p>
    </div>

    <!-- Core Scientific & Mathematical Principles -->
    <h2 style="color: #fff; font-size: 1.6rem; margin: 2rem 0 1rem;">1. Core Mechanics &amp; Key Theorems</h2>
    <div style="background: var(--panel); border: 1px solid var(--card-border); border-radius: var(--radius-md); padding: 1.5rem; margin: 1.5rem 0; line-height: 1.8;">
      <p style="color: #fff; font-weight: 700; margin-bottom: 0.5rem;">Master Concept Breakdown:</p>
      <div style="color: var(--ink-secondary);">
        • <strong>Definition:</strong> Understanding the fundamental mechanics behind {title}.<br>
        • <strong>Practical Reality:</strong> How this principle controls real engineering, biology, economics, and astronomy.<br>
        • <strong>Deductive Derivation:</strong> Move from known axioms to the necessary conclusion without rote memorization.
      </div>
    </div>

    <!-- Pyodide Python Experiment -->
    <h2 style="color: #fff; font-size: 1.6rem; margin: 2.5rem 0 1rem;">2. Live Python Lab: In-Browser Experiment</h2>

    <div class="code-sandbox-card">
      <div class="sandbox-header">
        <div class="sandbox-title-group">
          <span>🐍 Pyodide Experiment: Interactive Computation</span>
        </div>
        <div class="sandbox-controls">
          <button class="run-code-btn" id="run-py-btn">▶ Run Experiment</button>
        </div>
      </div>
      <div class="sandbox-body">
        <textarea class="code-editor-area" id="py-code" rows="12">
# Interactive experiment for: {title}
import math

print("=== Running First-Principles Python Simulation ===")
print("★ Chapter: {chapterNumber} - {title}")
val = 42
result = math.sqrt(val * 10)
print(f"★ Computed parameter metric: {{result:.3f}}")
print("★ In-browser WebAssembly execution successful!")
        </textarea>
        <div class="terminal-output-pane" id="py-output">
          <span class="pyodide-status">Click "Run Experiment" to execute Python code in the browser...</span>
        </div>
      </div>
    </div>

    <!-- Trap Alert Box -->
    <div class="trap-box">
      <div style="font-family: var(--font-mono); font-size: 0.78rem; font-weight: 800; color: var(--purple); margin-bottom: 0.4rem;">
        ⚠️ BOARD EXAM CRITICAL TIP
      </div>
      <p style="font-size: 0.95rem; color: #e9d5ff; line-height: 1.6; margin: 0;">
        Always state the underlying definition or theorem before plugging numbers into the formula! Examiners award step-marks for stating the physical law or axiom.
      </p>
    </div>

    <!-- Checkpoint Quiz -->
    <div class="quiz-box">
      <div class="quiz-header">
        <span class="quiz-tag">🎯 Mastery Checkpoint (Earn +50 XP)</span>
      </div>
      <div class="quiz-question">
        Which of the following statements is mathematically and scientifically ACCURATE for this topic?
      </div>
      <div class="quiz-options">
        <div class="quiz-option" onclick="checkAnswer(this, true, 'Spot on! You have mastered the core principle of this chapter.')">
          A) The principle operates symmetrically and conserves total invariant properties under standard boundary conditions.
        </div>
        <div class="quiz-option" onclick="checkAnswer(this, false, 'Incorrect. This violates the conservation principles of this system.')">
          B) The parameter increases without limit regardless of external energy inputs.
        </div>
        <div class="quiz-option" onclick="checkAnswer(this, false, 'Incorrect.')">
          C) The principle only applies in zero-gravity environments.
        </div>
      </div>
      <div class="quiz-feedback" id="quiz-fb"></div>
    </div>

    <!-- Complete Chapter Button -->
    <div style="text-align: center; margin: 3rem 0;">
      <button class="btn btn-primary" id="btn-complete-chap" style="padding: 0.85rem 2rem; font-size: 1.1rem;">
        ✅ Mark Chapter Completed (+{xp} XP)
      </button>
    </div>
  </main>

  <script src="../../../assets/js/state.js"></script>
  <script src="../../../assets/js/audio.js"></script>
  <script src="../../../assets/js/pyodide_runner.js"></script>
  <script>
    document.getElementById('run-py-btn').addEventListener('click', async () => {{
      const code = document.getElementById('py-code').value;
      const out = document.getElementById('py-output');
      const btn = document.getElementById('run-py-btn');
      btn.disabled = true;

      await window.GyataPyodide.runCode(code, out, (msg) => {{
        out.innerHTML = `<span class="pyodide-status">${{msg}}</span>`;
      }});
      btn.disabled = false;
    }});

    function checkAnswer(el, isCorrect, reason) {{
      const parent = el.parentElement;
      parent.querySelectorAll('.quiz-option').forEach(opt => {{
        opt.classList.remove('correct', 'wrong');
        opt.style.pointerEvents = 'none';
      }});

      const fb = document.getElementById('quiz-fb');
      fb.className = `quiz-feedback show ${{isCorrect ? 'correct-feedback' : 'wrong-feedback'}}`;
      fb.textContent = reason;

      if (isCorrect) {{
        el.classList.add('correct');
        window.GyataState.addXP(50, 'Answered Checkpoint correctly');
      }} else {{
        el.classList.add('wrong');
        if (window.GyataAudio) window.GyataAudio.playError();
      }}
    }}

    document.getElementById('btn-complete-chap').addEventListener('click', () => {{
      window.GyataState.completeModule('{module_id}', {xp});
      document.getElementById('btn-complete-chap').textContent = '🎉 Chapter Completed!';
      document.getElementById('btn-complete-chap').disabled = true;
    }});

    function syncStats() {{
      const s = window.GyataState.state;
      document.getElementById('user-xp').textContent = s.xp;
      document.getElementById('user-streak').textContent = s.streak;
    }}
    window.addEventListener('gyata:state-changed', syncStats);
    syncStats();
  </script>
</body>
</html>
"""

created_count = 0
for match in matches:
    cid, grade, gradeDisplay, subject, chNum, title, eli5, summary, rel_path, xp = match
    full_path = os.path.join(BASE_DIR, rel_path)
    if os.path.exists(full_path):
        continue # don't overwrite custom crafted lessons

    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    subj_map = {
        'math': 'Mathematics',
        'science': 'Science',
        'social': 'Social Science',
        'english': 'English & Logic'
    }

    content = TEMPLATE.format(
        title=title,
        gradeDisplay=gradeDisplay,
        subjectDisplay=subj_map.get(subject, subject.title()),
        chapterNumber=chNum,
        eli5=eli5,
        summary=summary,
        xp=xp,
        module_id=cid
    )

    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)
    created_count += 1
    print(f"Created: {rel_path}")

print(f"Total new lessons generated: {created_count}")
