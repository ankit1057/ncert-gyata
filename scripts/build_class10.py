#!/usr/bin/env python3
"""
Class 10 Master NCERT Curriculum Builder
Defines all 35 chapters of Class 10 (14 Math + 13 Science + 8 Social)
with authentic NCERT textbook content, official PDF codes, page ranges,
page-by-page extractions, 3-language stories, Pyodide code, and quizzes.
"""

import os
import json

CHAPTERS = []

def add_ch(cid, subj, num, title, title_hi, pdf_code, pdf_pages, total_ch, eli5_en, eli5_hinglish, eli5_hi, summary, fname, tags, xp, pages, story_en, story_hinglish, story_hi, ncert_official, code, quiz_q, opt_a, opt_b, correct, fb_good, fb_bad, has_lab=False, lab_url=""):
    CHAPTERS.append({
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

# ==============================================================================
# CLASS 10 MATHEMATICS (14 Chapters: jemh101 to jemh114)
# ==============================================================================

# 1. Real Numbers
add_ch(
    cid='c10_m_01',
    subj='math',
    num='Ch 01',
    title='Real Numbers',
    title_hi='वास्तविक संख्याएँ',
    pdf_code='jemh101',
    pdf_pages='Pages 1 – 18',
    total_ch=14,
    eli5_en='Fundamental Theorem of Arithmetic: Every composite number is uniquely built from prime numbers, like atomic elements building compounds!',
    eli5_hinglish='Prime numbers numbers ke DNA hote hain! Fundamental Theorem of Arithmetic kehta hai har composite number unique prime factors se banta hai.',
    eli5_hi='अंकगणित की आधारभूत प्रमेय: प्रत्येक भाज्य संख्या अभाज्य गुणनखंडों के अद्वितीय गुणनफल के रूप में व्यक्त की जा सकती है!',
    summary='Fundamental Theorem of Arithmetic, proving irrationality of √2, √3, √5, HCF x LCM = a x b.',
    fname='ch01_real_numbers.html',
    tags=['Real Numbers', 'Prime Factorization', 'Pyodide'],
    xp=100,
    pages=[{'page_num': '1'}, {'page_num': '4'}, {'page_num': '9'}, {'page_num': '14'}],
    story_en="""
      <div class="story-narrative-card">
        <div class="story-character-badge">🧬 Carl Friedrich Gauss & The Atoms of Math</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Are Prime Numbers the Periodic Table of Mathematics?</h3>
        <p>In 1801, a 24-year-old German genius named Carl Friedrich Gauss published <em>Disquisitiones Arithmeticae</em>. He proved that composite numbers are not random soup: every single number can be broken down into a <strong>unique combination of prime numbers</strong>, exactly like chemical compounds break down into atoms!</p>
        <p>For example, 84 is always \(2^2 \times 3 \times 7\). You can rearrange the order, but you can NEVER build 84 out of any other primes in the universe! This is the <strong>Fundamental Theorem of Arithmetic</strong>.</p>
        <div class="joke-callout-box">
          <strong>😂 The Irrational Crisis:</strong> When the ancient Greek mathematician Hippasus proved that \(\sqrt{2}\) is irrational and cannot be written as a clean fraction \(p/q\), legend says the Pythagoreans were so terrified of this cosmic infinite non-repeating number that they threw him off a boat into the Mediterranean Sea! Today, we prove it in 4 lines using prime divisibility!
        </div>
      </div>
    """,
    story_hinglish="""
      <div class="story-narrative-card">
        <div class="story-character-badge">🧬 Gauss Chacha Aur Primes Ka DNA</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Composite Numbers Primes Ke Compound Hain!</h3>
        <p>Socho jaise paani (\(H_2O\)) do Hydrogen aur ek Oxygen atom se banta hai, theek waise hi math mein har number prime numbers se milkar banta hai! Number 84 ko todoge toh hamesha \(2 \times 2 \times 3 \times 7\) hi milega. Koi bhi dusra prime factor isme ghus hi nahi sakta.</p>
        <p>Isi ko kehte hain <strong>Fundamental Theorem of Arithmetic</strong>. Har composite number ka apna unique prime fingerprint hota hai!</p>
        <div class="joke-callout-box">
          <strong>😂 Mast Mazedaar Fact:</strong> Ancient Greece mein Pythagoras ke chele sochte the duniya ka har number sundar fraction \(p/q\) hota hai. Jab Hippasus ne prove kiya ki \(\sqrt{2}\) ek aisi sankhya hai jo kabhi khatam nahi hoti (irrational), toh unhone usko darya mein fek diya! Par satya ko koi duba nahi sakta!
        </div>
      </div>
    """,
    story_hi="""
      <div class="story-narrative-card">
        <div class="story-character-badge">🧬 गॉस और अंकगणित की आधारभूत प्रमेय</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अभाज्य संख्याएँ: गणित के अविभाज्य परमाणु</h3>
        <p>सन् 1801 में महान गणितज्ञ कार्ल फ्रेडरिक गॉस ने सिद्ध किया कि प्रत्येक भाज्य संख्या को अभाज्य संख्याओं के एक अद्वितीय गुणनफल के रूप में तोड़ा जा सकता है। जैसे पानी केवल हाइड्रोजन और ऑक्सीजन से बनता है, वैसे ही 84 केवल \(2^2 \times 3 \times 7\) से ही बन सकता है।</p>
        <p>इसे <strong>अंकगणित की आधारभूत प्रमेय</strong> (Fundamental Theorem of Arithmetic) कहा जाता है। यह प्रमेय आधुनिक क्रिप्टोग्राफी, सुरक्षा और कंप्यूटर कोड्स की रीढ़ है!</p>
        <div class="joke-callout-box">
          <strong>😂 अपरिमेय संख्याओं का रहस्य:</strong> प्राचीन काल में माना जाता था कि सभी संख्याएं परिमेय (\(p/q\)) होती हैं। जब सिद्ध हुआ कि \(\sqrt{2}\) को कभी भी भिन्न के रूप में नहीं लिखा जा सकता और इसका दशमलव प्रसार अनंत तक बिना दोहराए चलता है, तो गणित की दुनिया में क्रांति आ गई!
        </div>
      </div>
    """,
    ncert_official="""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 10 Mathematics · Chapter 1: Real Numbers (Official Code: jemh101)</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Physical Book Pages: 1 – 18</span>
        </div>

        <!-- Page 1 Marker -->
        <div class="ncert-page-marker" id="ncert-page-1">
          <span class="page-badge">📖 NCERT Textbook · Page 1</span>
          <span class="page-topic">1.1 Introduction</span>
        </div>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          In Class IX, you began your exploration of the world of real numbers and encountered irrational numbers. In this chapter, we continue our discussion on real numbers, beginning with two very important properties: the <strong>Fundamental Theorem of Arithmetic</strong> and revisiting irrational numbers.
        </p>

        <!-- Page 4 Marker -->
        <div class="ncert-page-marker" id="ncert-page-4">
          <span class="page-badge">📖 NCERT Textbook · Page 4</span>
          <span class="page-topic">1.2 Fundamental Theorem of Arithmetic</span>
        </div>
        
        <div class="ncert-theorem-box">
          <h4>Theorem 1.1 (Fundamental Theorem of Arithmetic):</h4>
          <p style="margin: 0; line-height: 1.8;">
            <em>"Every composite number can be expressed (factorised) as a product of primes, and this factorisation is unique, apart from the order in which the prime factors occur."</em>
          </p>
        </div>

        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Solved Example 1 (Page 5)</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.5rem;">
            <strong>Question:</strong> Consider the numbers \(4^n\), where \(n\) is a natural number. Check whether there is any value of \(n\) for which \(4^n\) ends with the digit zero.
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            <strong style="color: var(--emerald);">Official NCERT Working:</strong><br>
            If the number \(4^n\), for any \(n\), were to end with the digit zero, then it would be divisible by 5. That is, the prime factorisation of \(4^n\) would contain the prime 5.<br>
            This is not possible because \(4^n = (2^2)^n = 2^{2n}\); so the only prime in the factorisation of \(4^n\) is 2.<br>
            So, the uniqueness of the Fundamental Theorem of Arithmetic guarantees that there are no other primes in the factorisation of \(4^n\).<br>
            Hence, there is no natural number \(n\) for which \(4^n\) ends with the digit zero.
          </div>
        </div>

        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Solved Example 2 (Page 6)</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.5rem;">
            <strong>Question:</strong> Find the LCM and HCF of 6 and 20 by the prime factorisation method. Verify that \(\text{HCF}(a, b) \times \text{LCM}(a, b) = a \times b\).
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            <strong style="color: var(--emerald);">Official NCERT Working:</strong><br>
            • Prime factors: \(6 = 2^1 \times 3^1\), and \(20 = 2 \times 2 \times 5 = 2^2 \times 5^1\).<br>
            • \(\text{HCF}(6, 20) = 2^1 = 2\) (Product of the smallest power of each common prime factor).<br>
            • \(\text{LCM}(6, 20) = 2^2 \times 3^1 \times 5^1 = 60\) (Product of the greatest power of each prime factor).<br>
            • Verification: \(\text{HCF} \times \text{LCM} = 2 \times 60 = 120\).<br>
            • Product of numbers: \(6 \times 20 = 120\). Thus verified!
          </div>
        </div>

        <!-- Page 9 Marker -->
        <div class="ncert-page-marker" id="ncert-page-9">
          <span class="page-badge">📖 NCERT Textbook · Page 9</span>
          <span class="page-topic">1.3 Revisiting Irrational Numbers</span>
        </div>

        <div class="ncert-theorem-box">
          <h4>Theorem 1.2:</h4>
          <p style="margin: 0; line-height: 1.8;">
            Let \(p\) be a prime number. If \(p\) divides \(a^2\), then \(p\) divides \(a\), where \(a\) is a positive integer.
          </p>
        </div>

        <div class="ncert-theorem-box">
          <h4>Theorem 1.3:</h4>
          <p style="margin: 0; line-height: 1.8;">
            \(\sqrt{2}\) is irrational. (Proof by contradiction: Assume \(\sqrt{2} = r/s\). After eliminating common factors, \(\sqrt{2} = a/b\) where \(a\) and \(b\) are co-prime. Squaring gives \(2b^2 = a^2\), so 2 divides \(a^2\), hence 2 divides \(a\). Let \(a = 2c\), then \(2b^2 = 4c^2 \implies b^2 = 2c^2\), so 2 divides \(b\). Thus 2 is a common factor of \(a\) and \(b\), contradicting that \(a, b\) are co-prime!).
          </p>
        </div>

        <!-- Page 14 Marker -->
        <div class="ncert-page-marker" id="ncert-page-14">
          <span class="page-badge">📖 NCERT Textbook · Page 14</span>
          <span class="page-topic">1.4 Chapter Exercises &amp; Model Solutions</span>
        </div>

        <div class="ncert-exercise-accordion">
          <div class="ncert-exercise-header">
            <span>Exercise 1.1 · Q1: Express 140 as a product of its prime factors.</span>
            <span style="color: var(--accent); font-size: 0.8rem;">[NCERT Textbook Q1]</span>
          </div>
          <div class="ncert-exercise-body">
            <strong>Solution:</strong><br>
            Dividing 140 sequentially by prime numbers:<br>
            \(140 \div 2 = 70\)<br>
            \(70 \div 2 = 35\)<br>
            \(35 \div 5 = 7\)<br>
            \(7 \div 7 = 1\)<br>
            Therefore: \(140 = 2 \times 2 \times 5 \times 7 = \mathbf{2^2 \times 5 \times 7}\).
          </div>
        </div>

        <div class="ncert-summary-box">
          <h3>📌 What You Have Learnt (Official NCERT Summary)</h3>
          <ul style="color: var(--ink-secondary); line-height: 1.8; margin-left: 1.25rem;">
            <li>Fundamental Theorem of Arithmetic states that every composite number can be uniquely factorised into prime factors.</li>
            <li>Given positive integers \(a\) and \(b\), \(\text{HCF}(a, b) \times \text{LCM}(a, b) = a \times b\).</li>
            <li>If \(p\) is a prime and \(p\) divides \(a^2\), then \(p\) divides \(a\) for any positive integer \(a\).</li>
            <li>Numbers like \(\sqrt{2}, \sqrt{3}, \sqrt{5}\) are irrational numbers.</li>
          </ul>
        </div>
      </div>
    """,
    code="""import math

def prime_factors(n):
    factors = []
    d = 2
    temp = n
    while d * d <= temp:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)
    return factors

# Test numbers from NCERT Chapter 1
a = 6
b = 20

factors_a = prime_factors(a)
factors_b = prime_factors(b)

hcf = math.gcd(a, b)
lcm = (a * b) // hcf

print(f"Number A = {a} -> Prime Factors: {factors_a}")
print(f"Number B = {b} -> Prime Factors: {factors_b}")
print(f"Calculated HCF({a}, {b}) = {hcf}")
print(f"Calculated LCM({a}, {b}) = {lcm}")
print(f"HCF x LCM = {hcf * lcm}")
print(f"A x B     = {a * b}")
print(f"Verified: HCF x LCM == A x B ? -> {hcf * lcm == a * b}")
""",
    quiz_q="According to the Fundamental Theorem of Arithmetic, why can 4^n never end in the digit 0 for any natural number n?",
    opt_a="Because the only prime factor of 4^n is 2, and ending in 0 requires the prime factor 5.",
    opt_b="Because 4 is an even number and numbers ending in 0 must be odd.",
    correct="A",
    fb_good="Correct! A number ending in 0 must have 10 = 2 x 5 as a factor. 4^n = (2^2)^n has only prime factor 2, so by the uniqueness theorem it can never end in 0.",
    fb_bad="Incorrect. A number ending in 0 requires 10 = 2 x 5 as a factor. 4^n has only prime 2."
)

print(f"Loaded {len(CHAPTERS)} chapters in Class 10 builder so far...")
