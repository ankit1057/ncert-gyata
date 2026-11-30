import os
import re

BASE_DIR = '/Users/mobile/Desktop/Dev/ncertGyata'
with open(os.path.join(BASE_DIR, 'assets/js/curriculum_data.js'), 'r', encoding='utf-8') as f:
    text = f.read()

TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} · NCERT Gyata</title>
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
        <span class="brand-tagline">Interactive Lesson</span>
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
      <div class="lesson-breadcrumbs">NCERT Curriculum &gt; Interactive Lesson</div>
      <h1 class="lesson-title">{title}</h1>
      <div class="lesson-meta">
        <div class="lesson-meta-item">⏱️ 15 min read &amp; practice</div>
        <div class="lesson-meta-item">🌟 Earn +{xp} XP</div>
        <div class="lesson-meta-item">🐍 In-Browser Python Sandbox</div>
      </div>
    </div>

    <div class="eli5-box">
      <div class="eli5-tag">Explain Like I'm 5</div>
      <div class="eli5-title">The First Principles Analogy</div>
      <p style="color: var(--ink-secondary); line-height: 1.6; margin: 0;">
        {eli5}
      </p>
    </div>

    <h2 style="color: #fff; font-size: 1.6rem; margin: 2rem 0 1rem;">1. Fundamental Principles</h2>
    <div style="background: var(--panel); border: 1px solid var(--card-border); border-radius: var(--radius-md); padding: 1.5rem; margin: 1.5rem 0; line-height: 1.8;">
      <div style="color: var(--ink-secondary);">
        Master the essential concepts, axioms, and formulas for this chapter with zero rote-memorization.
      </div>
    </div>

    <h2 style="color: #fff; font-size: 1.6rem; margin: 2.5rem 0 1rem;">2. Live Python Lab</h2>
    <div class="code-sandbox-card">
      <div class="sandbox-header">
        <div class="sandbox-title-group">
          <span>🐍 Pyodide Code Sandbox</span>
        </div>
        <div class="sandbox-controls">
          <button class="run-code-btn" id="run-py-btn">▶ Run Simulation</button>
        </div>
      </div>
      <div class="sandbox-body">
        <textarea class="code-editor-area" id="py-code" rows="10">
# Interactive computation for {title}
import math
print("=== Running Python WebAssembly Experiment ===")
print("★ Topic: {title}")
result = [x**2 for x in range(1, 6)]
print("★ Computed sequence:", result)
        </textarea>
        <div class="terminal-output-pane" id="py-output">
          <span class="pyodide-status">Click 'Run Simulation' to execute...</span>
        </div>
      </div>
    </div>

    <div class="quiz-box">
      <div class="quiz-header">
        <span class="quiz-tag">🎯 Checkpoint Quiz (Earn +50 XP)</span>
      </div>
      <div class="quiz-question">
        Which concept represents the core invariant of this system?
      </div>
      <div class="quiz-options">
        <div class="quiz-option" onclick="checkAnswer(this, true, 'Correct! Conservation and symmetry hold.')">
          A) The conservation principle under standard reference conditions.
        </div>
        <div class="quiz-option" onclick="checkAnswer(this, false, 'Incorrect.')">
          B) Arbitrary random unbounded change.
        </div>
      </div>
      <div class="quiz-feedback" id="quiz-fb"></div>
    </div>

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

paths = re.findall(r"path:\s*'([^']+)'", text)
for p in paths:
    full = os.path.join(BASE_DIR, p)
    if not os.path.exists(full):
        escaped_p = re.escape(p)
        block_match = re.search(r'\{[^{}]*?path:\s*\'' + escaped_p + r'\'[^{}]*?\}', text)
        title = 'Interactive Lesson'
        eli5 = 'A first-principles interactive exploration.'
        xp = 120
        cid = 'chap_' + os.path.basename(p).split('.')[0]
        if block_match:
            b = block_match.group(0)
            tm = re.search(r"title:\s*'([^']+)'", b)
            em = re.search(r"eli5:\s*'([^']+)'", b)
            xm = re.search(r"xp:\s*(\d+)", b)
            im = re.search(r"id:\s*'([^']+)'", b)
            if tm: title = tm.group(1)
            if em: eli5 = em.group(1)
            if xm: xp = int(xm.group(1))
            if im: cid = im.group(1)

        os.makedirs(os.path.dirname(full), exist_ok=True)
        rendered = TEMPLATE.format(title=title, eli5=eli5, xp=xp, module_id=cid)
        with open(full, 'w', encoding='utf-8') as f:
            f.write(rendered)
        print('Created:', p)
