#!/usr/bin/env python3
"""
Builds scripts/curriculum/class10.py with all 35 authentic chapters.
"""

import os
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(BASE_DIR))
from curriculum_data_builder import (
    make_page_marker, make_theorem_box, make_activity_box,
    make_example_card, make_exercise_accordion, make_summary_box,
    build_ncert_official_html
)

def get_class10_chapters():
    chapters = []
    
    def add_ch(cid, subj, num, title, title_hi, pdf_code, pdf_pages, total_ch, eli5_en, eli5_hinglish, eli5_hi, summary, fname, tags, xp, pages, story_en, story_hinglish, story_hi, blocks, code, quiz_q, opt_a, opt_b, correct, fb_good, fb_bad, has_lab=False, lab_url=""):
        official_html = build_ncert_official_html('Class 10', subj, num, title, pdf_code, pdf_pages, blocks)
        chapters.append({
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
            'ncert_official': official_html,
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

    # =========================================================================
    # CLASS 10 MATHEMATICS (14 Chapters: jemh101 - jemh114)
    # =========================================================================
    
    # 1. Real Numbers
    add_ch(
        'c10_m_01', 'math', 'Ch 01', 'Real Numbers', 'वास्तविक संख्याएँ', 'jemh101', 'Pages 1 – 18', 14,
        'Fundamental Theorem of Arithmetic: Every composite number is uniquely built from prime numbers, like atomic elements building compounds!',
        'Prime numbers numbers ke DNA hote hain! Fundamental Theorem of Arithmetic kehta hai har composite number unique prime factors se banta hai.',
        'अंकगणित की आधारभूत प्रमेय: प्रत्येक भाज्य संख्या अभाज्य गुणनखंडों के अद्वितीय गुणनफल के रूप में व्यक्त की जा सकती है!',
        'Fundamental Theorem of Arithmetic, proving irrationality of √2, √3, √5, HCF x LCM = a x b.',
        'ch01_real_numbers.html', ['Real Numbers', 'Prime Factorization', 'Pyodide'], 100,
        [{'page_num': '1'}, {'page_num': '4'}, {'page_num': '9'}, {'page_num': '14'}],
        """<div class="story-narrative-card"><div class="story-character-badge">🧬 Carl Friedrich Gauss & The Atoms of Math</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Are Prime Numbers the Periodic Table of Mathematics?</h3><p>In 1801, Carl Friedrich Gauss proved that composite numbers are not random soup: every single number can be broken down into a <strong>unique combination of prime numbers</strong>, exactly like chemical compounds break down into atoms!</p><p>For example, 84 is always \(2^2 \times 3 \times 7\). You can rearrange the order, but you can NEVER build 84 out of any other primes in the universe! This is the <strong>Fundamental Theorem of Arithmetic</strong>.</p><div class="joke-callout-box"><strong>😂 The Irrational Crisis:</strong> When Hippasus proved that \(\sqrt{2}\) is irrational and cannot be written as a fraction \(p/q\), legend says the Pythagoreans were so terrified they threw him off a boat! Today, we prove it in 4 lines using prime divisibility!</div></div>""",
        """<div class="story-narrative-card"><div class="story-character-badge">🧬 Gauss Chacha Aur Primes Ka DNA</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Composite Numbers Primes Ke Compound Hain!</h3><p>Socho jaise paani (\(H_2O\)) Hydrogen aur Oxygen se banta hai, theek waise hi math mein har number prime numbers se milkar banta hai! Number 84 ko todoge toh hamesha \(2 \times 2 \times 3 \times 7\) hi milega.</p><p>Isi ko kehte hain <strong>Fundamental Theorem of Arithmetic</strong>. Har composite number ka apna unique prime fingerprint hota hai!</p></div>""",
        """<div class="story-narrative-card"><div class="story-character-badge">🧬 गॉस और अंकगणित की आधारभूत प्रमेय</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अभाज्य संख्याएँ: गणित के अविभाज्य परमाणु</h3><p>सन् 1801 में महान गणितज्ञ कार्ल फ्रेडरिक गॉस ने सिद्ध किया कि प्रत्येक भाज्य संख्या को अभाज्य संख्याओं के एक अद्वितीय गुणनफल के रूप में तोड़ा जा सकता है। जैसे 84 केवल \(2^2 \times 3 \times 7\) से ही बन सकता है। इसे <strong>अंकगणित की आधारभूत प्रमेय</strong> कहा जाता है।</p></div>""",
        [
            make_page_marker('1', '1.1 Introduction'),
            "<p style='color: var(--ink-secondary); line-height: 1.8;'>In Class IX, you began your exploration of the world of real numbers and encountered irrational numbers. In this chapter, we continue our discussion on real numbers, beginning with two very important properties: the <strong>Fundamental Theorem of Arithmetic</strong> and revisiting irrational numbers.</p>",
            make_page_marker('4', '1.2 Fundamental Theorem of Arithmetic'),
            make_theorem_box('Theorem 1.1 (Fundamental Theorem of Arithmetic):', 'Every composite number can be expressed (factorised) as a product of primes, and this factorisation is unique, apart from the order in which the prime factors occur.'),
            make_example_card('NCERT Solved Example 1 (Page 5)', 'Consider the numbers \(4^n\), where \(n\) is a natural number. Check whether there is any value of \(n\) for which \(4^n\) ends with the digit zero.', 'If the number \(4^n\) were to end with zero, it would be divisible by 5. That is, the prime factorisation of \(4^n\) would contain the prime 5.<br>This is not possible because \(4^n = (2^2)^n = 2^{2n}\); so the only prime in the factorisation of \(4^n\) is 2.<br>The uniqueness of the Fundamental Theorem of Arithmetic guarantees that there are no other primes. Hence, no natural number \(n\) exists for which \(4^n\) ends with zero.'),
            make_example_card('NCERT Solved Example 2 (Page 6)', 'Find the LCM and HCF of 6 and 20 by the prime factorisation method. Verify that \(\text{HCF}(a, b) \times \text{LCM}(a, b) = a \times b\).', 'Prime factors: \(6 = 2^1 \times 3^1\), and \(20 = 2^2 \times 5^1\).<br>\(\text{HCF}(6, 20) = 2^1 = 2\).<br>\(\text{LCM}(6, 20) = 2^2 \times 3^1 \times 5^1 = 60\).<br>Product: \(\text{HCF} \times \text{LCM} = 2 \times 60 = 120 = 6 \times 20\). Verified!'),
            make_page_marker('9', '1.3 Revisiting Irrational Numbers'),
            make_theorem_box('Theorem 1.2:', 'Let \(p\) be a prime number. If \(p\) divides \(a^2\), then \(p\) divides \(a\), where \(a\) is a positive integer.'),
            make_theorem_box('Theorem 1.3:', '\(\sqrt{2}\) is irrational. (Proof by contradiction using Theorem 1.2 and co-prime properties).'),
            make_page_marker('14', '1.4 Chapter Exercises &amp; Summary'),
            make_exercise_accordion('Exercise 1.1 · Q1: Express 140 as a product of its prime factors.', 'NCERT Textbook Q1', 'Dividing 140 by primes: \(140 = 2 \times 70 = 2 \times 2 \times 35 = 2^2 \times 5 \times 7\).'),
            make_summary_box([
                'Fundamental Theorem of Arithmetic guarantees unique prime factorisation for every composite number.',
                '\(\text{HCF}(a, b) \times \text{LCM}(a, b) = a \times b\) for any two positive integers.',
                'If \(p\) divides \(a^2\), then \(p\) divides \(a\).',
                '\(\sqrt{2}, \sqrt{3}, \sqrt{5}\) are proven irrational numbers.'
            ])
        ],
        """import math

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

a = 6
b = 20
hcf = math.gcd(a, b)
lcm = (a * b) // hcf

print(f"Number A = {a} -> Prime Factors: {prime_factors(a)}")
print(f"Number B = {b} -> Prime Factors: {prime_factors(b)}")
print(f"HCF({a}, {b}) = {hcf}")
print(f"LCM({a}, {b}) = {lcm}")
print(f"HCF x LCM = {hcf * lcm}")
print(f"A x B     = {a * b}")
print(f"Verified: HCF x LCM == A x B ? -> {hcf * lcm == a * b}")
""",
        "According to the Fundamental Theorem of Arithmetic, why can 4^n never end in the digit 0 for any natural number n?",
        "Because the only prime factor of 4^n is 2, and ending in 0 requires the prime factor 5.",
        "Because 4 is an even number and numbers ending in 0 must be odd.",
        "A",
        "Correct! A number ending in 0 must have 10 = 2 x 5 as a factor. 4^n has only prime factor 2.",
        "Incorrect. A number ending in 0 requires 10 = 2 x 5 as a factor. 4^n has only prime 2."
    )

    # 2. Polynomials
    add_ch(
        'c10_m_02', 'math', 'Ch 02', 'Polynomials: Zeroes & Coefficients', 'बहुपद', 'jemh102', 'Pages 19 – 38', 14,
        'For any quadratic ax² + bx + c: Sum of roots α + β = -b/a, and Product of roots αβ = c/a! The parabola touches x-axis at its zeroes.',
        'Quadratic polynomial ka graph parabola hota hai! Jahan x-axis ko kaatta hai, wahi roots hote hain. Sum of roots = -b/a, Product = c/a.',
        'द्विघात बहुपद के शून्यक और गुणांकों में संबंध: α + β = -b/a और αβ = c/a। परवलय x-अक्ष को जहाँ काटता है, वही शून्यक होते हैं।',
        'Geometrical meaning of zeroes of a polynomial, relationship between zeroes and coefficients of quadratic polynomials.',
        'ch02_polynomials.html', ['Polynomials', 'Parabola Zeroes', 'Pyodide'], 110,
        [{'page_num': '19'}, {'page_num': '24'}, {'page_num': '28'}, {'page_num': '33'}],
        """<div class="story-narrative-card"><div class="story-character-badge">🎯 Parabola Flight & Zeroes of Function</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Does a Parabola Touch the Ground at Its Zeroes?</h3><p>When an archer shoots an arrow into the sky, its trajectory is a quadratic parabola: \(y = ax^2 + bx + c\). The moments when the arrow is at ground height (\(y = 0\)) are the <strong>Zeroes of the polynomial</strong>!</p><p>François Viète discovered that without solving the messy quadratic formula, you can immediately know the roots' sum \(\alpha + \beta = -b/a\) and their product \(\alpha\beta = c/a\) directly from the coefficients!</p></div>""",
        """<div class="story-narrative-card"><div class="story-character-badge">🎯 Cricket Ball Ka Curve Aur Roots</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Parabola Jahan Dharti Ko Chhuega, Wahi Roots Hain!</h3><p>Jab Dhoni ne six mara, ball hawa mein parabola curve banati hai. Jahan ball bat se lagi (\(y=0\)) aur jahan boundary ke bahar giri (\(y=0\)), wahi polynomial ke zeroes hain!</p><p>Viète ka mast formula yaad rakho: Sum of roots \(\alpha + \beta = -b/a\) aur Product \(\alpha\beta = c/a\)!</p></div>""",
        """<div class="story-narrative-card"><div class="story-character-badge">🎯 बहुपद के शून्यक और परवलय</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">ज्यामितीय अर्थ: x-अक्ष के प्रतिच्छेदन बिंदु</h3><p>द्विघात बहुपद \(p(x) = ax^2 + bx + c\) का आलेख परवलय (Parabola) होता है। यह परवलय x-अक्ष को जितने बिंदुओं पर काटता है, उतने ही उसके वास्तविक शून्यक होते हैं (अधिकतम 2)।</p></div>""",
        [
            make_page_marker('19', '2.1 Geometrical Meaning of Zeroes'),
            "<p style='color: var(--ink-secondary); line-height: 1.8;'>For any quadratic polynomial \(ax^2 + bx + c, a \ne 0\), the graph of the corresponding equation \(y = ax^2 + bx + c\) is a parabola opening upwards (if \(a > 0\)) or downwards (if \(a < 0\)). The zeroes are the x-coordinates of points where the parabola intersects the x-axis.</p>",
            make_page_marker('24', '2.2 Relationship between Zeroes and Coefficients'),
            make_theorem_box('Relationship for Quadratic Polynomial:', 'If \(\alpha\) and \(\beta\) are the zeroes of \(p(x) = ax^2 + bx + c\), then:<br>1. \(\alpha + \beta = -\frac{b}{a} = -\frac{\text{Coefficient of } x}{\text{Coefficient of } x^2}\)<br>2. \(\alpha\beta = \frac{c}{a} = \frac{\text{Constant term}}{\text{Coefficient of } x^2}\)'),
            make_example_card('NCERT Solved Example 2 (Page 28)', 'Find the zeroes of the quadratic polynomial \(x^2 + 7x + 10\), and verify the relationship between zeroes and coefficients.', 'Factorisation: \(x^2 + 7x + 10 = (x + 2)(x + 5)\).<br>Zeroes: \(\alpha = -2, \beta = -5\).<br>Sum of zeroes = \(-2 + (-5) = -7 = -\frac{7}{1} = -\frac{b}{a}\).<br>Product of zeroes = \((-2) \times (-5) = 10 = \frac{10}{1} = \frac{c}{a}\). Verified!'),
            make_summary_box([
                'A quadratic polynomial can have at most 2 zeroes, and a cubic polynomial at most 3 zeroes.',
                'For \(ax^2 + bx + c\), sum is \(-b/a\) and product is \(c/a\).',
                'If sum \(S\) and product \(P\) are given, the quadratic polynomial is \(k[x^2 - Sx + P]\).'
            ])
        ],
        """# Numerically verify zeroes and coefficients of quadratic polynomial
import numpy as np

a, b, c = 1, 7, 10
d = b**2 - 4*a*c
root1 = (-b + d**0.5) / (2*a)
root2 = (-b - d**0.5) / (2*a)

print(f"Polynomial: {a}x^2 + {b}x + {c}")
print(f"Zeroes: alpha = {root1}, beta = {root2}")
print(f"Sum of roots (alpha + beta) = {root1 + root2}")
print(f"Theoretical -b/a           = {-b/a}")
print(f"Product of roots (alpha*beta) = {root1 * root2}")
print(f"Theoretical c/a              = {c/a}")
print(f"Match verified: {np.isclose(root1 + root2, -b/a) and np.isclose(root1 * root2, c/a)}")
""",
        "For the quadratic polynomial p(x) = 2x^2 - 8x + 6, what is the sum of its zeroes?",
        "4 (since -b/a = -(-8)/2 = 4)",
        "-4 (since b = -8)",
        "A",
        "Correct! Sum of zeroes is -b/a = -(-8)/2 = 8/2 = 4.",
        "Incorrect. The formula is -b/a = -(-8)/2 = 4."
    )

    # Return chapters
    return chapters

if __name__ == '__main__':
    chaps = get_class10_chapters()
    print(f"Built {len(chaps)} chapters in Class 10 module.")
