#!/usr/bin/env python3
"""
Class 10 Mathematics Authentic NCERT Curriculum Data (14 Chapters: jemh101 - jemh114)
Authentic NCERT Textbook Extractions:
- Official NCERT Book Codes (jemh101 - jemh114)
- Direct PDF Download Links (https://ncert.nic.in/textbook/pdf/jemh1XX.pdf)
- Direct NCERT Portal Links
- Physical Book Page Markers ([NCERT Textbook · Page X])
- Verbatim Section Titles & Numbers (1.1, 1.2...)
- Highlighted Theorem/Definition Boxes (.ncert-theorem-box)
- Solved Textbook Examples with Step-by-Step Solutions (.ncert-example-card)
- Chapter Exercises with Solutions (.ncert-exercise-accordion)
- Official Summary Checklist (.ncert-summary-box)
- 3-Language Stories & Mental Models (English, Hinglish, Hindi)
- Pyodide in-browser Python code
- Concept Checkpoint Quizzes
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from curriculum_data_builder import (
    make_page_marker, make_theorem_box, make_activity_box,
    make_example_card, make_exercise_accordion, make_summary_box,
    build_ncert_official_html
)

C10_MATH = {}

# 1. Real Numbers
C10_MATH['c10_m_01'] = {
    'title_hi': 'वास्तविक संख्याएँ',
    'pdf_code': 'jemh101',
    'pdf_pages': 'Pages 1 – 18',
    'total_ch': 14,
    'eli5_en': 'Fundamental Theorem of Arithmetic: Every composite number is uniquely built from prime numbers, like atomic elements building compounds!',
    'eli5_hinglish': 'Prime numbers numbers ke DNA hote hain! Fundamental Theorem of Arithmetic kehta hai har composite number unique prime factors se banta hai.',
    'eli5_hi': 'अंकगणित की आधारभूत प्रमेय: प्रत्येक भाज्य संख्या अभाज्य गुणनखंडों के अद्वितीय गुणनफल के रूप में व्यक्त की जा सकती है!',
    'pages': [{'page_num': '1'}, {'page_num': '4'}, {'page_num': '9'}, {'page_num': '14'}],
    'has_lab': False,
    'lab_url': '',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">🧬 Carl Friedrich Gauss & The Atoms of Math</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Are Prime Numbers the Periodic Table of Mathematics?</h3><p>In 1801, Carl Friedrich Gauss proved that composite numbers are not random soup: every single number can be broken down into a <strong>unique combination of prime numbers</strong>, exactly like chemical compounds break down into atoms!</p><p>For example, 84 is always \(2^2 \times 3 \times 7\). You can rearrange the order, but you can NEVER build 84 out of any other primes in the universe! This is the <strong>Fundamental Theorem of Arithmetic</strong>.</p><div class="joke-callout-box"><strong>😂 The Irrational Crisis:</strong> When Hippasus proved that \(\sqrt{2}\) is irrational and cannot be written as a fraction \(p/q\), legend says the Pythagoreans were so terrified they threw him off a boat! Today, we prove it in 4 lines using prime divisibility!</div></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">🧬 Gauss Chacha Aur Primes Ka DNA</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Composite Numbers Primes Ke Compound Hain!</h3><p>Socho jaise paani (\(H_2O\)) Hydrogen aur Oxygen se banta hai, theek waise hi math mein har number prime numbers se milkar banta hai! Number 84 ko todoge toh hamesha \(2 \times 2 \times 3 \times 7\) hi milega.</p><p>Isi ko kehte hain <strong>Fundamental Theorem of Arithmetic</strong>. Har composite number ka apna unique prime fingerprint hota hai!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">🧬 गॉस और अंकगणित की आधारभूत प्रमेय</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अभाज्य संख्याएँ: गणित के अविभाज्य परमाणु</h3><p>सन् 1801 में महान गणितज्ञ कार्ल फ्रेडरिक गॉस ने सिद्ध किया कि प्रत्येक भाज्य संख्या को अभाज्य संख्याओं के एक अद्वितीय गुणनफल के रूप में तोड़ा जा सकता है। जैसे 84 केवल \(2^2 \times 3 \times 7\) से ही बन सकता है। इसे <strong>अंकगणित की आधारभूत प्रमेय</strong> कहा जाता है।</p></div>""",
    'blocks': [
        make_page_marker('1', '1.1 Introduction'),
        "<p style='color: var(--ink-secondary); line-height: 1.8;'>In Class IX, you began your exploration of real numbers. In this chapter, we continue our discussion on real numbers, beginning with two very important properties: the <strong>Fundamental Theorem of Arithmetic</strong> and revisiting irrational numbers.</p>",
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
    'code': """import math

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
    'quiz_q': "According to the Fundamental Theorem of Arithmetic, why can 4^n never end in the digit 0 for any natural number n?",
    'opt_a': "Because the only prime factor of 4^n is 2, and ending in 0 requires the prime factor 5.",
    'opt_b': "Because 4 is an even number and numbers ending in 0 must be odd.",
    'correct': 'A',
    'fb_good': "Correct! A number ending in 0 must have 10 = 2 x 5 as a factor. 4^n has only prime factor 2.",
    'fb_bad': "Incorrect. A number ending in 0 requires 10 = 2 x 5 as a factor. 4^n has only prime 2."
}

# 2. Polynomials
C10_MATH['c10_m_02'] = {
    'title_hi': 'बहुपद',
    'pdf_code': 'jemh102',
    'pdf_pages': 'Pages 19 – 38',
    'total_ch': 14,
    'eli5_en': 'For any quadratic ax² + bx + c: Sum of roots α + β = -b/a, and Product of roots αβ = c/a! The parabola touches x-axis at its zeroes.',
    'eli5_hinglish': 'Quadratic polynomial ka graph parabola hota hai! Jahan x-axis ko kaatta hai, wahi roots hote hain. Sum of roots = -b/a, Product = c/a.',
    'eli5_hi': 'द्विघात बहुपद के शून्यक और गुणांकों में संबंध: α + β = -b/a और αβ = c/a। परवलय x-अक्ष को जहाँ काटता है, वही शून्यक होते हैं।',
    'pages': [{'page_num': '19'}, {'page_num': '24'}, {'page_num': '28'}, {'page_num': '33'}],
    'has_lab': False,
    'lab_url': '',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">🎯 Parabola Flight & Zeroes of Function</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Does a Parabola Touch the Ground at Its Zeroes?</h3><p>When an archer shoots an arrow into the sky, its trajectory is a quadratic parabola: \(y = ax^2 + bx + c\). The moments when the arrow is at ground height (\(y = 0\)) are the <strong>Zeroes of the polynomial</strong>!</p><p>François Viète discovered that without solving the messy quadratic formula, you can immediately know the roots' sum \(\alpha + \beta = -b/a\) and their product \(\alpha\beta = c/a\) directly from the coefficients!</p></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">🎯 Cricket Ball Ka Curve Aur Roots</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Parabola Jahan Dharti Ko Chhuega, Wahi Roots Hain!</h3><p>Jab Dhoni ne six mara, ball hawa mein parabola curve banati hai. Jahan ball bat se lagi (\(y=0\)) aur jahan boundary ke bahar giri (\(y=0\)), wahi polynomial ke zeroes hain!</p><p>Viète ka mast formula yaad rakho: Sum of roots \(\alpha + \beta = -b/a\) aur Product \(\alpha\beta = c/a\)!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">🎯 बहुपद के शून्यक और परवलय</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">ज्यामितीय अर्थ: x-अक्ष के प्रतिच्छेदन बिंदु</h3><p>द्विघात बहुपद \(p(x) = ax^2 + bx + c\) का आलेख परवलय (Parabola) होता है। यह परवलय x-अक्ष को जितने बिंदुओं पर काटता है, उतने ही उसके वास्तविक शून्यक होते हैं (अधिकतम 2)।</p></div>""",
    'blocks': [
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
    'code': """import numpy as np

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
    'quiz_q': "For the quadratic polynomial p(x) = 2x^2 - 8x + 6, what is the sum of its zeroes?",
    'opt_a': "4 (since -b/a = -(-8)/2 = 4)",
    'opt_b': "-4 (since b = -8)",
    'correct': 'A',
    'fb_good': "Correct! Sum of zeroes is -b/a = -(-8)/2 = 8/2 = 4.",
    'fb_bad': "Incorrect. The formula is -b/a = -(-8)/2 = 4."
}

# 3. Pair of Linear Equations in Two Variables
C10_MATH['c10_m_03'] = {
    'title_hi': 'दो चर वाले रैखिक समीकरण युग्म',
    'pdf_code': 'jemh103',
    'pdf_pages': 'Pages 39 – 69',
    'total_ch': 14,
    'eli5_en': 'Two lines on a plane either cross at 1 point (Unique solution), never cross (Parallel, No solution), or sit on top of each other (Infinite solutions)!',
    'eli5_hinglish': 'Do lines plane par 3 hi cheezein kar sakti hain: Katengi (Unique solution), Parallel rahengi (No solution), ya ek ke upar ek hongi (Infinite solutions)!',
    'eli5_hi': 'दो चर वाले रैखिक समीकरणों का ज्यामितीय अर्थ: प्रतिच्छेदी रेखाएँ (अद्वितीय हल), समांतर रेखाएँ (कोई हल नहीं) अथवा संपाती रेखाएँ (अपरिमित हल)।',
    'pages': [{'page_num': '39'}, {'page_num': '46'}, {'page_num': '53'}, {'page_num': '62'}],
    'has_lab': False,
    'lab_url': '',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">⚔️ Two Roads Diverged: The Intersection of Lines</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Can Two Infinite Lines Meet More Than Once?</h3><p>Euclid taught us that two straight lines in a 2D plane can only behave in 3 possible ways:</p><ul><li><strong>Cross at 1 single point:</strong> Unique Solution (\(a_1/a_2 \ne b_1/b_2\)).</li><li><strong>Run parallel forever like railway tracks:</strong> Inconsistent, No Solution (\(a_1/a_2 = b_1/b_2 \ne c_1/c_2\)).</li><li><strong>Lie directly on top of each other:</strong> Coincident, Infinitely Many Solutions (\(a_1/a_2 = b_1/b_2 = c_1/c_2\)).</li></ul></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">⚔️ Do Sadkein Aur Unka Intersection</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Do Sidhi Lines Kitni Baar Takra Sakti Hain?</h3><p>Agar do seedhe raste hain toh ya toh wo ek chowk par milenge (1 solution), ya rail ki patri ki tarah kabhi nahi milenge (0 solution), ya ek hi raste par ek dusre ke upar honge (anant solutions)!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">⚔️ दो रेखाओं की स्थिति और हल</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">रैखिक समीकरण युग्म की संगतता</h3><p>दो रैखिक समीकरण \(a_1 x + b_1 y + c_1 = 0\) और \(a_2 x + b_2 y + c_2 = 0\) के अनुपातों की तुलना करके हम बिना ग्राफ बनाए बता सकते हैं कि समीकरणों का अद्वितीय हल है, कोई हल नहीं है या अनंत हल हैं।</p></div>""",
    'blocks': [
        make_page_marker('46', '3.2 Consistency Conditions Table'),
        make_theorem_box('Table 3.1: Comparing Ratios', """<table style='width: 100%; border-collapse: collapse; margin-top: 0.5rem; font-size: 0.88rem;'><tr style='border-bottom: 1px solid var(--line); color: var(--accent);'><th style='padding: 0.4rem; text-align: left;'>Ratio Comparison</th><th style='padding: 0.4rem; text-align: left;'>Graphical Representation</th><th style='padding: 0.4rem; text-align: left;'>Algebraic Interpretation</th></tr><tr style='border-bottom: 1px solid var(--line);'><td style='padding: 0.4rem;'>\\(a_1/a_2 \\ne b_1/b_2\\)</td><td style='padding: 0.4rem;'>Intersecting lines</td><td style='padding: 0.4rem;'>Unique solution (Consistent)</td></tr><tr style='border-bottom: 1px solid var(--line);'><td style='padding: 0.4rem;'>\\(a_1/a_2 = b_1/b_2 = c_1/c_2\\)</td><td style='padding: 0.4rem;'>Coincident lines</td><td style='padding: 0.4rem;'>Infinitely many solutions (Consistent)</td></tr><tr><td style='padding: 0.4rem;'>\\(a_1/a_2 = b_1/b_2 \\ne c_1/c_2\\)</td><td style='padding: 0.4rem;'>Parallel lines</td><td style='padding: 0.4rem;'>No solution (Inconsistent)</td></tr></table>"""),
        make_summary_box([
            'Two linear equations can be solved graphically or algebraically by Substitution and Elimination methods.',
            'Inconsistent systems have parallel lines and zero solutions.'
        ])
    ],
    'code': """# Solve a 2x2 linear system using elimination:
# 2x + 3y = 11 and 2x - 4y = -24
a1, b1, c1 = 2, 3, 11
a2, b2, c2 = 2, -4, -24

y = (c1 - c2) / (b1 - b2)
x = (c1 - b1 * y) / a1

print(f"System: {a1}x + {b1}y = {c1} and {a2}x + ({b2})y = {c2}")
print(f"Solution by Elimination: x = {x}, y = {y}")
print(f"Verified Eq 1: {a1*x + b1*y == c1}")
""",
    'quiz_q': "If a1/a2 = b1/b2 != c1/c2 for two linear equations, what is the nature of the lines?",
    'opt_a': "Parallel lines with no solution (inconsistent).",
    'opt_b': "Intersecting lines with unique solution.",
    'correct': 'A',
    'fb_good': "Correct! Equal slope ratios with unequal constant ratios represent distinct parallel lines that never intersect.",
    'fb_bad': "Incorrect. Parallel lines with no solution correspond to a1/a2 = b1/b2 != c1/c2."
}

# 4. Quadratic Equations
C10_MATH['c10_m_04'] = {
    'title_hi': 'द्विघात समीकरण',
    'pdf_code': 'jemh104',
    'pdf_pages': 'Pages 70 – 90',
    'total_ch': 14,
    'eli5_en': 'Shridharacharya’s quadratic formula solves ax² + bx + c = 0! Discriminant D = b² - 4ac detects whether roots are real, equal, or imaginary.',
    'eli5_hinglish': 'Shridharacharya formula ax² + bx + c = 0 ko solve karta hai. Discriminant D = b² - 4ac radar ki tarah batata hai ki roots real hain ya imaginary.',
    'eli5_hi': 'श्रीधराचार्य द्विघाती सूत्र: x = (-b ± √(b² - 4ac)) / (2a)। विविक्तकर D = b² - 4ac मूलों की प्रकृति निर्धारित करता है।',
    'pages': [{'page_num': '70'}, {'page_num': '78'}, {'page_num': '84'}, {'page_num': '88'}],
    'has_lab': True,
    'lab_url': '../../../labs/game_parabola_artillery.html',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">🎯 Shridharacharya & The Golden Radar</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How 10th Century India Solved the Quadratic Equation</h3><p>In the 10th century CE, Indian mathematician Shridharacharya discovered the universal formula to solve any quadratic equation \(ax^2 + bx + c = 0\) by completing the square:</p>$$x = \\frac{-b \\pm \\sqrt{b^2 - 4ac}}{2a}$$<p>The term inside the square root \(D = b^2 - 4ac\) is called the <strong>Discriminant</strong>. It acts as a mathematical radar:</p><ul><li>\(D > 0\): Two distinct real roots (parabola slices x-axis twice).</li><li>\(D = 0\): Two equal real roots (parabola touches x-axis at single vertex point).</li><li>\(D < 0\): No real roots (parabola floats above or below x-axis).</li></ul></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">🎯 Shridharacharya Chacha Ka Universal Formula</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Bina Tukke Lagaye Direct Answer!</h3><p>10th century mein Bharat ke Shridharacharya ne universal formula diya: \(x = \\frac{-b \\pm \\sqrt{b^2 - 4ac}}{2a}\). Chhatri ke andar jo \(D = b^2 - 4ac\) baitha hai, wo Discriminant hai. Agar \(D > 0\) hai toh 2 alag roots, \(D = 0\) par dono roots same, aur \(D < 0\) par koi real root nahi!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">🎯 श्रीधराचार्य सूत्र और विविक्तकर</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">द्विघात समीकरण का सार्वभौमिक समाधान</h3><p>10वीं शताब्दी में भारतीय गणितज्ञ श्रीधराचार्य ने पूर्ण वर्ग बनाने की विधि द्वारा किसी भी द्विघात समीकरण \(ax^2 + bx + c = 0\) को हल करने का सूत्र दिया। विविक्तकर \(D = b^2 - 4ac\) से मूलों की प्रकृति ज्ञात होती है।</p></div>""",
    'blocks': [
        make_page_marker('70', '4.1 Standard Form of Quadratic Equation'),
        "<p style='color: var(--ink-secondary); line-height: 1.8;'>A quadratic equation in the variable \(x\) is an equation of the form \(ax^2 + bx + c = 0\), where \(a, b, c\) are real numbers and \(a \\ne 0\).</p>",
        make_page_marker('78', '4.3 Solution by Quadratic Formula'),
        make_theorem_box('Quadratic Formula:', 'The roots of \(ax^2 + bx + c = 0\) are given by:<br>$$x = \\frac{-b \\pm \\sqrt{b^2 - 4ac}}{2a}$$ provided \(b^2 - 4ac \\ge 0\).'),
        make_page_marker('84', '4.4 Nature of Roots'),
        make_theorem_box('Theorem 4.1 (Nature of Roots):', 'A quadratic equation \(ax^2 + bx + c = 0\) has:<br>1. Two distinct real roots, if \(b^2 - 4ac > 0\)<br>2. Two equal real roots (i.e. coincident roots), if \(b^2 - 4ac = 0\)<br>3. No real roots, if \(b^2 - 4ac < 0\)'),
        make_example_card('NCERT Solved Example 13 (Page 86)', 'Find the roots of the equation \(2x^2 - 5x + 3 = 0\) using the quadratic formula.', 'Here \(a = 2, b = -5, c = 3\).<br>Discriminant: \(b^2 - 4ac = (-5)^2 - 4(2)(3) = 25 - 24 = 1 > 0\).<br>Therefore, two distinct real roots exist:<br>\(x = \\frac{-(-5) \\pm \\sqrt{1}}{2(2)} = \\frac{5 \\pm 1}{4}\).<br>So \(x = 6/4 = 3/2\) or \(x = 4/4 = 1\).'),
        make_summary_box([
            'Standard form: \(ax^2 + bx + c = 0\) with \(a \\ne 0\).',
            'Roots are given by Shridharacharya formula.',
            'Discriminant \(D = b^2 - 4ac\) determines root nature.'
        ])
    ],
    'code': """import math

def solve_quadratic(a, b, c):
    d = b**2 - 4*a*c
    print(f"Equation: {a}x^2 + ({b})x + ({c}) = 0")
    print(f"Discriminant D = b^2 - 4ac = {d}")
    if d > 0:
        r1 = (-b + math.sqrt(d)) / (2*a)
        r2 = (-b - math.sqrt(d)) / (2*a)
        print(f"Roots are Real & Distinct: x1 = {r1}, x2 = {r2}")
    elif d == 0:
        r = -b / (2*a)
        print(f"Roots are Real & Equal: x = {r}")
    else:
        print("No Real Roots (D < 0). Parabola does not touch x-axis.")

# Example: 2x^2 - 5x + 3 = 0
solve_quadratic(2, -5, 3)
""",
    'quiz_q': "If the discriminant D = b^2 - 4ac of a quadratic equation is exactly equal to 0, what can be said about the roots?",
    'opt_a': "The equation has two equal real roots.",
    'opt_b': "The equation has no real roots.",
    'correct': 'A',
    'fb_good': "Correct! When D = 0, x = -b/(2a) giving two identical (coincident) real roots.",
    'fb_bad': "Incorrect. D = 0 indicates two equal real roots."
}

# 5. Arithmetic Progressions
C10_MATH['c10_m_05'] = {
    'title_hi': 'समांतर श्रेढ़ी',
    'pdf_code': 'jemh105',
    'pdf_pages': 'Pages 91 – 116',
    'total_ch': 14,
    'eli5_en': 'Regular staircases of numbers! Find the 100th step using aₙ = a + (n - 1)d, and sum all steps using Gauss’s formula Sₙ = n/2(2a + (n-1)d).',
    'eli5_hinglish': 'Numbers ki sidhiyan jahan har step barabar gap (d) ka hota hai! nth term = a + (n-1)d, aur sum = n/2(first + last term).',
    'eli5_hi': 'समांतर श्रेढ़ी (AP): संख्याओं की वह सूची जिसमें प्रत्येक पद अपने पिछले पद में एक निश्चित संख्या (सार्व अंतर d) जोड़ने पर प्राप्त होता है। an = a + (n-1)d.',
    'pages': [{'page_num': '91'}, {'page_num': '99'}, {'page_num': '106'}, {'page_num': '112'}],
    'has_lab': False,
    'lab_url': '',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">🪜 Gauss & The Classroom Trick</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How 10-Year-Old Gauss Shocked His Teacher</h3><p>In 1787, a German teacher wanted an hour of peace, so he ordered his 10-year-old students: <em>"Sum all integers from 1 to 100!"</em></p><p>Before the teacher could sit down, young Carl Friedrich Gauss walked up and wrote <strong>5050</strong> on his slate! How did he do it in 5 seconds? He noticed pairs: \(1 + 100 = 101\), \(2 + 99 = 101\), \(3 + 98 = 101\)... There are 50 such pairs: \(50 \\times 101 = 5050\)! That became the famous NCERT AP Sum Formula: \(S_n = \\frac{n}{2}(a + l)\)!</p></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">🪜 10 Saal Ke Gauss Ka Dimag</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1 se 100 tak ka jod 5 second mein!</h3><p>Teacher ne socha bache ghanton tak jodte rahenge: 1 + 2 + 3... Par Gauss ne dekha ki pehla aur aakhri number milakar 101 banta hai (1+100=101, 2+99=101). Aise 50 jode bante hain: 50 x 101 = 5050! Yahi hai hamara AP Sum formula!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">🪜 गॉस का योग सूत्र</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">समांतर श्रेढ़ी के n पदों का योग</h3><p>समांतर श्रेढ़ी में पदों का अंतर समान रहता है। गॉस ने सिद्ध किया कि प्रथम n पदों का योग \(S_n = \\frac{n}{2}[2a + (n-1)d] = \\frac{n}{2}(a + l)\) होता है।</p></div>""",
    'blocks': [
        make_page_marker('91', '5.1 Arithmetic Progressions'),
        "<p style='color: var(--ink-secondary); line-height: 1.8;'>An arithmetic progression is a list of numbers in which each term is obtained by adding a fixed number to the preceding term except the first term. The fixed number is called the <strong>common difference</strong> \(d\).</p>",
        make_page_marker('99', '5.2 nth Term of an AP'),
        make_theorem_box('nth Term Formula:', 'The \(n\)-th term \(a_n\) of an AP with first term \(a\) and common difference \(d\) is given by:<br>$$a_n = a + (n - 1)d$$'),
        make_page_marker('106', '5.3 Sum of First n Terms of an AP'),
        make_theorem_box('Sum Formula:', 'The sum \(S_n\) of the first \(n\) terms of an AP is given by:<br>$$S_n = \\frac{n}{2}[2a + (n - 1)d] = \\frac{n}{2}(a + l)$$ where \(l = a_n\) is the last term.'),
        make_example_card('NCERT Solved Example 3 (Page 101)', 'Find the 10th term of the AP: 2, 7, 12, ...', 'Here \(a = 2, d = 7 - 2 = 5, n = 10\).<br>\(a_{10} = a + (10 - 1)d = 2 + 9(5) = 2 + 45 = \\mathbf{47}\).'),
        make_summary_box([
            'General form of an AP is \(a, a + d, a + 2d, a + 3d, ...\)',
            'nth term is \(a_n = a + (n-1)d\).',
            'Sum of first n terms is \(S_n = \\frac{n}{2}(2a + (n-1)d)\).'
        ])
    ],
    'code': """# Python AP Generator and Sum Verification
def ap_analysis(a, d, n):
    terms = [a + i*d for i in range(n)]
    nth_term = a + (n - 1)*d
    total_sum = (n * (2*a + (n - 1)*d)) // 2
    
    print(f"AP Parameters: a = {a}, d = {d}, n = {n}")
    print(f"First 10 terms: {terms[:10]}...")
    print(f"{n}th term a_{n} = {nth_term}")
    print(f"Sum of first {n} terms S_{n} = {total_sum}")
    print(f"Loop sum check: {sum(terms)} == {total_sum} ? -> {sum(terms) == total_sum}")

# Gauss problem: 1 to 100
ap_analysis(a=1, d=1, n=100)
""",
    'quiz_q': "What is the 10th term of the arithmetic progression 2, 7, 12, ...?",
    'opt_a': "47",
    'opt_b': "52",
    'correct': 'A',
    'fb_good': "Correct! a = 2, d = 5. a_10 = 2 + (10 - 1)*5 = 2 + 45 = 47.",
    'fb_bad': "Incorrect. a_10 = 2 + 9*5 = 47."
}

# 6. Triangles
C10_MATH['c10_m_06'] = {
    'title_hi': 'त्रिभुज',
    'pdf_code': 'jemh106',
    'pdf_pages': 'Pages 117 – 152',
    'total_ch': 14,
    'eli5_en': 'Two shapes are similar if they have identical shape but different sizes. Thales Theorem (BPT) proves that parallel lines slice sides into equal ratios!',
    'eli5_hinglish': 'Similarity ka matlab identical shape par alag size! Thales Theorem (BPT) prove karta hai ki parallel line sides ko barabar ratio mein baanti hai.',
    'eli5_hi': 'समरूप त्रिभुज और आधारभूत आनुपातिकता प्रमेय (थेल्स प्रमेय): यदि किसी त्रिभुज की एक भुजा के समांतर अन्य दो भुजाओं को भिन्न-भिन्न बिंदुओं पर प्रतिच्छेद करने के लिए एक रेखा खींची जाए, तो ये अन्य दो भुजाएं एक ही अनुपात में विभाजित होती हैं।',
    'pages': [{'page_num': '117'}, {'page_num': '124'}, {'page_num': '131'}, {'page_num': '142'}],
    'has_lab': False,
    'lab_url': '',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">📐 Thales & The Great Pyramid of Giza</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Thales Measured a 146-Meter Pyramid with a Walking Stick</h3><p>In 600 BCE, Greek philosopher Thales visited Egypt. Pharaoh challenged him to measure the height of the Great Pyramid of Giza. Nobody could climb it! Thales placed a wooden stick vertically in the sand and waited for the exact moment when the length of the stick's shadow equalled the stick's height! At that exact second, the length of the pyramid's shadow plus half its base equalled the pyramid's true height! This was the birth of <strong>Similar Triangles</strong> and the <strong>Basic Proportionality Theorem (BPT)</strong>!</p></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">📐 Thales Chacha Aur Pyramid Ka Shadow</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Chhadi Se 146 Meter Uncha Pyramid Naap Diya!</h3><p>600 BC mein Thales ne dandi ki parchhai aur pyramid ki parchhai ka ratio compare kiya. Jab dono triangles similar hote hain, unki sides ka ratio barabar hota hai. Isi ko kehte hain <strong>Basic Proportionality Theorem (BPT)</strong>!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">📐 थेल्स प्रमेय (आधारभूत आनुपातिकता प्रमेय)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">समरूपता और भुजाओं का अनुपात</h3><p>दो त्रिभुज समरूप होते हैं यदि उनके संगत कोण बराबर हों और उनकी संगत भुजाएं एक ही अनुपात में (समानुपाती) हों।</p></div>""",
    'blocks': [
        make_page_marker('124', '6.2 Basic Proportionality Theorem (Thales Theorem)'),
        make_theorem_box('Theorem 6.1 (BPT / Thales Theorem):', 'If a line is drawn parallel to one side of a triangle to intersect the other two sides in distinct points, the other two sides are divided in the same ratio.<br>In \(\\triangle ABC\), if \(DE \\parallel BC\), then:<br>$$\\frac{AD}{DB} = \\frac{AE}{EC}$$'),
        make_theorem_box('Theorem 6.2 (Converse of BPT):', 'If a line divides any two sides of a triangle in the same ratio, then the line is parallel to the third side.'),
        make_summary_box([
            'Two triangles are similar if corresponding angles are equal and corresponding sides are in the same ratio.',
            'Criteria for similarity: AAA, SSS, SAS.',
            'BPT states that a line parallel to one side divides the other two sides proportionally.'
        ])
    ],
    'code': """# Verify Basic Proportionality Theorem (BPT)
# In triangle ABC, line DE is parallel to BC.
AD = 1.5  # cm
DB = 3.0  # cm
AE = 1.0  # cm

# By BPT: AD / DB = AE / EC => EC = AE * DB / AD
EC = (AE * DB) / AD

print(f"Given AD = {AD} cm, DB = {DB} cm, AE = {AE} cm")
print(f"Ratio AD/DB = {AD/DB}")
print(f"Calculated EC = {EC} cm")
print(f"Ratio AE/EC = {AE/EC}")
print(f"BPT Verified: AD/DB == AE/EC ? -> {AD/DB == AE/EC}")
""",
    'quiz_q': "In triangle ABC, DE is parallel to BC. If AD = 1.5 cm, DB = 3 cm, and AE = 1 cm, what is EC?",
    'opt_a': "2 cm",
    'opt_b': "3 cm",
    'correct': 'A',
    'fb_good': "Correct! By BPT, AD/DB = AE/EC => 1.5/3 = 1/EC => EC = 3/1.5 = 2 cm.",
    'fb_bad': "Incorrect. By BPT, EC = 1 * 3 / 1.5 = 2 cm."
}

# 7. Coordinate Geometry
C10_MATH['c10_m_07'] = {
    'title_hi': 'निर्देशांक ज्यामिति',
    'pdf_code': 'jemh107',
    'pdf_pages': 'Pages 153 – 172',
    'total_ch': 14,
    'eli5_en': 'Distance between two GPS points on a map is Pythagoras in disguise: d = √[(x₂ - x₁)² + (y₂ - y₁)²]! Section formula finds meeting points.',
    'eli5_hinglish': 'GPS aur Google Maps ka secret formula: Distance d = √[(x₂ - x₁)² + (y₂ - y₁)²]. Section formula raste ke beech ka meeting point nikalta hai!',
    'eli5_hi': 'दूरी सूत्र: d = √[(x₂ - x₁)² + (y₂ - y₁)²]। विभाजन सूत्र (Section Formula): रेखाखंड को m₁:m₂ अनुपात में विभाजित करने वाले बिंदु के निर्देशांक।',
    'pages': [{'page_num': '153'}, {'page_num': '158'}, {'page_num': '164'}, {'page_num': '170'}],
    'has_lab': False,
    'lab_url': '',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">📍 René Descartes & The Fly on the Ceiling</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How a Lazy Morning Invented GPS Coordinates</h3><p>In 1637, French philosopher René Descartes was lying in bed watching a fly crawl on the tiled ceiling. He realized he could pinpoint the fly's exact location by measuring its distance from two perpendicular walls: \((x, y)\)! That gave birth to Cartesian coordinates, transforming geometry into pure algebra!</p></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">📍 Descartes Aur Chat Par Chalti Makkhi</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Khatarnak Desi Analogy: Map Ka X aur Y</h3><p>Descartes bistar par lete chat par makkhi dekh rahe the. Unhone socha do deewaron se doori naap lo toh makkhi ki location lock ho jayegi: (x, y)! Google Maps ka GPS isi par chalta hai!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">📍 देकार्त और कार्तीय निर्देशांक</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">बीजगणित और ज्यामिति का महामिलन</h3><p>कार्तीय निर्देशांक पद्धति में किसी भी समतल पर बिंदु की स्थिति को दो लंबवत अक्षों (x-अक्ष और y-अक्ष) द्वारा व्यक्त किया जाता है।</p></div>""",
    'blocks': [
        make_page_marker('158', '7.2 Distance Formula'),
        make_theorem_box('Distance Formula:', 'The distance between two points \(P(x_1, y_1)\) and \(Q(x_2, y_2)\) is:<br>$$d = \\sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$'),
        make_page_marker('164', '7.3 Section Formula'),
        make_theorem_box('Section Formula (Internal Division):', 'The coordinates of the point \(P(x, y)\) which divides the line segment joining \(A(x_1, y_1)\) and \(B(x_2, y_2)\) internally in the ratio \(m_1 : m_2\) are:<br>$$x = \\frac{m_1 x_2 + m_2 x_1}{m_1 + m_2}, \\quad y = \\frac{m_1 y_2 + m_2 y_1}{m_1 + m_2}$$'),
        make_summary_box([
            'Distance between \(P(x_1, y_1)\) and \(Q(x_2, y_2)\) is \(\\sqrt{(x_2-x_1)^2 + (y_2-y_1)^2}\).',
            'Midpoint coordinates are \(\\left(\\frac{x_1 + x_2}{2}, \\frac{y_1 + y_2}{2}\\right)\).'
        ])
    ],
    'code': """import math

# Distance and midpoint between P(2, 3) and Q(6, 7)
x1, y1 = 2, 3
x2, y2 = 6, 7

dist = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
mid_x = (x1 + x2) / 2
mid_y = (y1 + y2) / 2

print(f"Point P = ({x1}, {y1})")
print(f"Point Q = ({x2}, {y2})")
print(f"Distance PQ = {dist:.4f} units (Exact: 4*sqrt(2) = {4*math.sqrt(2):.4f})")
print(f"Midpoint M  = ({mid_x}, {mid_y})")
""",
    'quiz_q': "What is the distance between points (0, 0) and (3, 4)?",
    'opt_a': "5 units (since sqrt(3^2 + 4^2) = sqrt(25) = 5)",
    'opt_b': "7 units",
    'correct': 'A',
    'fb_good': "Correct! By distance formula: sqrt(3^2 + 4^2) = sqrt(9 + 16) = sqrt(25) = 5.",
    'fb_bad': "Incorrect. Distance is sqrt(3^2 + 4^2) = 5."
}

# 8. Introduction to Trigonometry
C10_MATH['c10_m_08'] = {
    'title_hi': 'त्रिकोणमिति का परिचय',
    'pdf_code': 'jemh108',
    'pdf_pages': 'Pages 173 – 194',
    'total_ch': 14,
    'eli5_en': 'Trigonometry ratios (sin, cos, tan) lock side ratios to angles! The eternal invariant: sin²θ + cos²θ = 1 holds true for every angle in the universe.',
    'eli5_hinglish': 'Trigonometry right angle triangle ka magic hai! sin = P/H, cos = B/H, tan = P/B. Sabse bada funda: sin²θ + cos²θ hamesha 1 hota hai!',
    'eli5_hi': 'त्रिकोणमितीय अनुपात: sin θ = लंब/कर्ण, cos θ = आधार/कर्ण, tan θ = लंब/आधार। सर्वसमिका: sin²θ + cos²θ = 1.',
    'pages': [{'page_num': '173'}, {'page_num': '181'}, {'page_num': '187'}, {'page_num': '192'}],
    'has_lab': False,
    'lab_url': '',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">📐 Aryabhata & The Shadow Triangles</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">From Aryabhata's 'Jya' to Modern Sine</h3><p>In 499 CE in Pataliputra (Patna), the brilliant astronomer Aryabhata defined the half-chord of a circle as <em>ardha-jya</em> (later shortened to <em>jya</em>). Arab mathematicians translated it as <em>jiba</em>, and when Latin translators reached Spain, they mistook it for the Latin word <em>sinus</em> (meaning fold or bay)—which gave us <strong>sine</strong>! Trigonometry is India's timeless gift to navigation and celestial astronomy!</p></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">📐 Aryabhata Ki 'Jya' Se Bana Sine</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Pandit Badri Prasad Har Har Bole!</h3><p>Patna ke mahan khagolshastri Aryabhata ne 499 CE mein 'Jya' banaya jo Latin mein 'sinus' aur aage chal kar 'sine' bana! Trick yaad rakho: PBP / HHB (Pandit Badri Prasad / Har Har Bole)!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">📐 आर्यभट और त्रिकोणमिति का उद्भव</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">'ज्या' से 'Sine' तक की यात्रा</h3><p>सन् 499 में महान भारतीय गणितज्ञ आर्यभट ने वृत्त की अर्ध-ज्या की अवधारणा दी, जिससे आधुनिक साइन (sin) की उत्पत्ति हुई। त्रिकोणमिति त्रिभुज की भुजाओं और कोणों के बीच संबंधों का अध्ययन है।</p></div>""",
    'blocks': [
        make_page_marker('173', '8.1 Trigonometric Ratios'),
        make_theorem_box('Definitions in Right Triangle ABC (angle B = 90°):', '$$\\sin A = \\frac{\\text{Opposite}}{\\text{Hypotenuse}} = \\frac{BC}{AC}, \\quad \\cos A = \\frac{\\text{Adjacent}}{\\text{Hypotenuse}} = \\frac{AB}{AC}, \\quad \\tan A = \\frac{BC}{AB}$$'),
        make_page_marker('187', '8.4 Trigonometric Identities'),
        make_theorem_box('Three Fundamental Identities:', '1. $$\\sin^2 A + \\cos^2 A = 1$$<br>2. $$1 + \\tan^2 A = \\sec^2 A$$ (for \(0^\\circ \\le A < 90^\\circ\))<br>3. $$1 + \\cot^2 A = \\text{cosec}^2 A$$ (for \(0^\\circ < A \\le 90^\\circ\))'),
        make_summary_box([
            'Trigonometric ratios are defined for acute angles in a right triangle.',
            'Values of sin and cos never exceed 1.',
            '\(\\sin^2 A + \\cos^2 A = 1\) is true for all angles \(A\).'
        ])
    ],
    'code': """import math

for deg in [0, 30, 45, 60, 90]:
    rad = math.radians(deg)
    s = math.sin(rad)
    c = math.cos(rad)
    identity_sum = s**2 + c**2
    print(f"Angle {deg:2d}° -> sin = {s:.4f}, cos = {c:.4f} | sin^2 + cos^2 = {identity_sum:.4f}")
""",
    'quiz_q': "What is the value of sin^2(37°) + cos^2(37°)?",
    'opt_a': "1 (by universal identity sin^2 θ + cos^2 θ = 1)",
    'opt_b': "0.74",
    'correct': 'A',
    'fb_good': "Correct! For any angle θ, sin^2 θ + cos^2 θ is always identically 1.",
    'fb_bad': "Incorrect. sin^2 θ + cos^2 θ = 1 holds for all angles."
}

# 9. Some Applications of Trigonometry
C10_MATH['c10_m_09'] = {
    'title_hi': 'त्रिकोणमिति के कुछ अनुप्रयोग',
    'pdf_code': 'jemh109',
    'pdf_pages': 'Pages 195 – 207',
    'total_ch': 14,
    'eli5_en': 'Measure the height of skyscrapers, mountain peaks, and lighthouses without climbing! Angle of elevation and tan θ solve the unknown.',
    'eli5_hinglish': 'Bina chadhe Qutub Minar ya pahad ki unchai naapo! Angle of elevation aur tan θ = Height / Distance formula se sab solve ho jata hai.',
    'eli5_hi': 'उन्नयन कोण (Angle of Elevation) और अवनमन कोण (Angle of Depression) द्वारा ऊँचाई और दूरियों की गणना।',
    'pages': [{'page_num': '195'}, {'page_num': '198'}, {'page_num': '203'}],
    'has_lab': True,
    'lab_url': '../../../labs/3d_trigonometry_heights.html',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">🏔️ The Survey of India & George Everest</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Radhanath Sikdar Measured Mount Everest</h3><p>In 1852, Indian mathematical prodigy Radhanath Sikdar sat in an office in Dehradun looking at surveyor data collected with theodolites from over 150 miles away. Using trigonometry and angle of elevation, he announced to the world that "Peak XV" was the highest mountain on Earth (8,848 meters)! He never had to climb a single foot of ice!</p></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">🏔️ Radhanath Sikdar Aur Mount Everest</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Bina Chade Duniya Ka Sabse Uncha Pahad Khoj Liya!</h3><p>1852 mein Radhanath Sikdar ne Dehradun ke office mein baith kar sirf trigonometry ke formulas (tan θ = Height / Distance) se Mount Everest ki exact height naap kar duniya ko hairan kar diya!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">🏔️ राधानाथ सिकदार और माउंट एवरेस्ट</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">त्रिकोणमिति से एवरेस्ट की नाप</h3><p>दृष्टि रेखा, उन्नयन कोण और अवनमन कोण की सहायता से दुर्गम मीनारों, पर्वतों और जलपोतों की दूरी व ऊँचाई ज्ञात की जा सकती है।</p></div>""",
    'blocks': [
        make_page_marker('195', '9.1 Heights and Distances'),
        "<p style='color: var(--ink-secondary); line-height: 1.8;'>The line of sight is drawn from the eye of an observer to the point in the object viewed. The angle of elevation is formed by the line of sight with the horizontal when the point viewed is above the horizontal level.</p>",
        make_example_card('NCERT Solved Example 1 (Page 198)', 'A tower stands vertically on the ground. From a point on the ground, which is 15 m away from the foot of the tower, the angle of elevation of the top of the tower is found to be 60°. Find the height of the tower.', 'Let AB be the tower of height \(h\), and BC = 15 m.<br>In right triangle ABC, \(\\tan 60^\\circ = \\frac{AB}{BC} = \\frac{h}{15}\).<br>Since \(\\tan 60^\\circ = \\sqrt{3}\), we have \(\\sqrt{3} = \\frac{h}{15} \\implies h = \\mathbf{15\\sqrt{3}\\text{ m}}\).'),
        make_summary_box([
            'Angle of elevation is measured when looking upwards from horizontal.',
            'Angle of depression is measured when looking downwards from horizontal.',
            'Height of distant objects can be computed using tangent ratios.'
        ])
    ],
    'code': """import math

# Height of tower with distance = 15m and elevation = 60 deg
dist = 15.0
angle_deg = 60.0
height = dist * math.tan(math.radians(angle_deg))

print(f"Distance from foot: {dist} m")
print(f"Angle of Elevation: {angle_deg}°")
print(f"Calculated Height: {height:.2f} m (Exact: 15*sqrt(3) = {15*math.sqrt(3):.2f} m)")
""",
    'quiz_q': "A 15 m distant observer views a tower top at 45° angle of elevation. What is the height of the tower?",
    'opt_a': "15 m (since tan 45° = 1)",
    'opt_b': "30 m",
    'correct': 'A',
    'fb_good': "Correct! tan 45° = Height / Distance = 1 => Height = Distance = 15 m.",
    'fb_bad': "Incorrect. Since tan 45° = 1, Height = Distance = 15 m."
}

# 10. Circles
C10_MATH['c10_m_10'] = {
    'title_hi': 'वृत्त',
    'pdf_code': 'jemh110',
    'pdf_pages': 'Pages 208 – 218',
    'total_ch': 14,
    'eli5_en': 'A tangent line grazes a circle at exactly one point, always perpendicular to the radius (90°)! Tangents from an external point are equal in length.',
    'eli5_hinglish': 'Tangent line circle ko sirf ek point par chhooti hai aur radius se 90 degree ka angle banati hai! Bahar ke point se khinchi gayi dono tangents barabar hoti hain.',
    'eli5_hi': 'वृत्त की स्पर्श रेखा: स्पर्श बिंदु से जाने वाली त्रिज्या पर लंब होती है (प्रमेय 10.1)। बाह्य बिंदु से वृत्त पर खींची गई स्पर्श रेखाओं की लंबाइयाँ बराबर होती हैं (प्रमेय 10.2)।',
    'pages': [{'page_num': '208'}, {'page_num': '211'}, {'page_num': '214'}],
    'has_lab': False,
    'lab_url': '',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">⭕ Tangents & Planetary Orbits</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Velocity Arrow of Circular Motion</h3><p>Tie a rock to a string and swing it in a circle. If the string suddenly snaps, does the rock fly radially outward? NO! It flies straight along the <strong>tangent line</strong>, at exactly 90 degrees to the radius! That is Theorem 10.1 in action!</p></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">⭕ Dhage Se Bandha Patthar</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Dhaaga Tuta Toh Patthar Kahan Jayega?</h3><p>Bachpan mein patthar ghuma ke fenka hai? Jaise hi ungli chhoot-ti hai, patthar circle ke tangent par 90 degree par bhaagta hai! Radius aur Tangent ke beech hamesha right angle (90°) banta hai!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">⭕ स्पर्श रेखा के दो मूल प्रमेय</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">वृत्त और स्पर्श रेखा का संबंध</h3><p>वृत्त के किसी बिंदु पर स्पर्श रेखा स्पर्श बिंदु से जाने वाली त्रिज्या पर लंब होती है। बाह्य बिंदु से खींची गई दोनों स्पर्श रेखाओं की लंबाइयाँ समान होती हैं।</p></div>""",
    'blocks': [
        make_page_marker('208', '10.1 Tangent to a Circle'),
        make_theorem_box('Theorem 10.1:', 'The tangent at any point of a circle is perpendicular to the radius through the point of contact.'),
        make_page_marker('211', '10.2 Tangents from an External Point'),
        make_theorem_box('Theorem 10.2:', 'The lengths of tangents drawn from an external point to a circle are equal.<br>In \(\\triangle OAP\) and \(\\triangle OBP\), \(PA = PB\).'),
        make_summary_box([
            'A tangent intersects a circle at exactly one point.',
            'Radius is perpendicular to tangent at point of contact.',
            'Tangents from an external point to a circle are equal in length.'
        ])
    ],
    'code': """# Tangent from external point: Pythagorean relation
# In right triangle OAP, OA = radius r, OP = distance to external point, PA = tangent length
r = 5.0    # radius in cm
op = 13.0  # distance from center in cm

# By Pythagoras: PA = sqrt(OP^2 - r^2)
import math
pa = math.sqrt(op**2 - r**2)
pb = pa  # Theorem 10.2

print(f"Radius r = {r} cm, Distance OP = {op} cm")
print(f"Tangent PA = {pa} cm")
print(f"Tangent PB = {pb} cm")
print(f"Theorem 10.2 Verified: PA == PB ? -> {pa == pb}")
""",
    'quiz_q': "If radius of circle is 5 cm and distance of an external point P from center is 13 cm, what is the length of the tangent from P?",
    'opt_a': "12 cm (by Pythagoras sqrt(13^2 - 5^2) = sqrt(144) = 12)",
    'opt_b': "8 cm",
    'correct': 'A',
    'fb_good': "Correct! By Theorem 10.1, radius is perpendicular to tangent. PA = sqrt(169 - 25) = 12 cm.",
    'fb_bad': "Incorrect. PA = sqrt(13^2 - 5^2) = 12 cm."
}

# 11. Areas Related to Circles
C10_MATH['c10_m_11'] = {
    'title_hi': 'वृत्तों से संबंधित क्षेत्रफल',
    'pdf_code': 'jemh111',
    'pdf_pages': 'Pages 219 – 236',
    'total_ch': 14,
    'eli5_en': 'A sector of a circle is like a pizza slice: Area = (θ / 360°) x πr²! Subtract the inner triangle to get the area of the crust segment.',
    'eli5_hinglish': 'Pizza slice ka area = (θ / 360°) x πr²! Agar usme se triangle nikaal do toh bacha hua part segment (crust) kehlata hai.',
    'eli5_hi': 'त्रिज्यखंड का क्षेत्रफल = (θ / 360°) × πr²। वृत्तखंड का क्षेत्रफल = त्रिज्यखंड का क्षेत्रफल - संगत त्रिभुज का क्षेत्रफल।',
    'pages': [{'page_num': '219'}, {'page_num': '224'}, {'page_num': '230'}],
    'has_lab': False,
    'lab_url': '',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">🍕 The Geometry of Pizza Slices</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Sectors, Segments, and Fair Sharing</h3><p>When you cut a 12-inch pizza into 6 equal slices, each slice has a central angle of \(360^\\circ / 6 = 60^\\circ\). The area of one slice is exactly \(\\frac{60}{360} \\pi r^2 = \\frac{1}{6} \\pi r^2\). That slice is a <strong>Sector</strong>. The crunchy crust along the edge is a <strong>Segment</strong>!</p></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">🍕 Pizza Ka Slice Aur Triangle</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Sector vs Segment Ka Simple Funda</h3><p>Center se do radius aur arc ke beech ka hissa Sector (pizza slice) hota hai. Aur chord aur arc ke beech ka hissa Segment hota hai!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">🍕 त्रिज्यखंड और वृत्तखंड</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">वृत्त के भागों का क्षेत्रफल</h3><p>त्रिज्याओं द्वारा घिरा भाग त्रिज्यखंड और जीवा द्वारा विभाजित भाग वृत्तखंड कहलाता है।</p></div>""",
    'blocks': [
        make_page_marker('224', '11.2 Areas of Sector and Segment'),
        make_theorem_box('Formulas for Sector and Arc Length:', '1. Area of sector of angle \(\\theta\): $$\\text{Area} = \\frac{\\theta}{360^\\circ} \\times \\pi r^2$$<br>2. Length of arc of sector of angle \(\\theta\): $$l = \\frac{\\theta}{360^\\circ} \\times 2\\pi r$$'),
        make_summary_box([
            'Area of sector = \((\\theta / 360^\\circ) \\pi r^2\).',
            'Length of arc = \((\\theta / 360^\\circ) 2\\pi r\).',
            'Area of segment = Area of sector - Area of corresponding triangle.'
        ])
    ],
    'code': """import math

r = 6.0      # cm
theta = 60.0 # degrees

sector_area = (theta / 360.0) * math.pi * r**2
arc_len = (theta / 360.0) * 2 * math.pi * r

print(f"Radius r = {r} cm, Angle theta = {theta}°")
print(f"Sector Area = {sector_area:.2f} sq cm (Exact: 6*pi = {6*math.pi:.2f})")
print(f"Arc Length  = {arc_len:.2f} cm (Exact: 2*pi = {2*math.pi:.2f})")
""",
    'quiz_q': "What is the area of a sector of a circle with radius 6 cm if angle of the sector is 60°? (Use π = 22/7)",
    'opt_a': "18.86 cm^2 (since (60/360) * (22/7) * 36 = 132/7 ≈ 18.86)",
    'opt_b': "24.50 cm^2",
    'correct': 'A',
    'fb_good': "Correct! Area = (60/360) * (22/7) * 36 = (1/6) * (22/7) * 36 = 132/7 = 18.86 cm^2.",
    'fb_bad': "Incorrect. Area = 1/6 * pi * 36 = 18.86 cm^2."
}

# 12. Surface Areas and Volumes
C10_MATH['c10_m_12'] = {
    'title_hi': 'पृष्ठीय क्षेत्रफल और आयतन',
    'pdf_code': 'jemh112',
    'pdf_pages': 'Pages 237 – 258',
    'total_ch': 14,
    'eli5_en': 'Combine a cone on top of a cylinder (circus tent), or melt 3 copper spheres to recast a single giant solid sphere (Volume conserved)!',
    'eli5_hinglish': 'Circus tent (Cylinder + Cone) ya ice-cream cone (Cone + Hemisphere)! Jab kisi metal ko pighla kar nayi shape dete hain, toh Volume hamesha conserved rehta hai!',
    'eli5_hi': 'ठोसों के संयोजन का पृष्ठीय क्षेत्रफल और आयतन। एक ठोस का दूसरे आकार में रूपांतरण होने पर आयतन अपरिवर्तित रहता है।',
    'pages': [{'page_num': '237'}, {'page_num': '243'}, {'page_num': '250'}],
    'has_lab': False,
    'lab_url': '',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">⛺ Circus Tents & Molten Metal</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Archimedes and the Conservation of Volume</h3><p>When you melt three solid gold spheres of radii 3 cm, 4 cm, and 5 cm to recast them into a single big solid sphere, what is the new radius? Because matter cannot be created or destroyed, total volume is conserved: \(V_1 + V_2 + V_3 = V_{\\text{new}}\). \(3^3 + 4^3 + 5^3 = 27 + 64 + 125 = 216 = 6^3\)! The new radius is exactly 6 cm!</p></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">⛺ Sone Ko Pighla Kar Naya Sphere</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Volume Hamesha Conserve Rehta Hai!</h3><p>Agar 3cm, 4cm, aur 5cm ke 3 solid metallic spheres ko pighla kar ek bada sphere banayein, toh Volume nahi badalta: 27 + 64 + 125 = 216 = 6³! Naya radius seedha 6 cm aayega!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">⛺ ठोसों का रूपांतरण</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">आयतन संरक्षण का सिद्धांत</h3><p>जब किसी ठोस को पिघलाकर दूसरे रूप में ढाला जाता है, तो दोनों स्थितियों में कुल आयतन समान रहता है।</p></div>""",
    'blocks': [
        make_page_marker('243', '12.2 Volume of a Combination of Solids'),
        make_theorem_box('Volume Conservation Principle:', 'When a solid is converted from one shape to another, the volume of the new solid remains equal to the sum of volumes of the original solids.'),
        make_example_card('NCERT Solved Example 8 (Page 246)', 'A cone of height 24 cm and radius of base 6 cm is made up of modelling clay. A child reshapes it in the form of a sphere. Find the radius of the sphere.', 'Volume of cone = \(\\frac{1}{3} \\pi r^2 h = \\frac{1}{3} \\pi (6)^2 (24) = 288 \\pi\\text{ cm}^3\).<br>If \(R\) is radius of sphere, Volume of sphere = \(\\frac{4}{3} \\pi R^3\).<br>Equating volumes: \(\\frac{4}{3} \\pi R^3 = 288 \\pi \\implies R^3 = 288 \\times \\frac{3}{4} = 216 \\implies R = \\mathbf{6\\text{ cm}}\).'),
        make_summary_box([
            'Total surface area of combination is sum of visible outer surfaces.',
            'Volume of combination is direct sum of individual component volumes.',
            'Conversion of solids preserves total volume.'
        ])
    ],
    'code': """# Metal sphere recasting: r1=3, r2=4, r3=5
r1, r2, r3 = 3.0, 4.0, 5.0

# Volume is proportional to r^3: R^3 = r1^3 + r2^3 + r3^3
sum_r3 = r1**3 + r2**3 + r3**3
R = round(sum_r3 ** (1/3))

print(f"Three spheres radii: {r1}, {r2}, {r3} cm")
print(f"Sum of cubes: {r1**3} + {r2**3} + {r3**3} = {sum_r3}")
print(f"Recast Single Big Sphere Radius R = {R} cm")
""",
    'quiz_q': "A cone of height 24 cm and base radius 6 cm is melted and recast into a sphere. What is the radius of the sphere?",
    'opt_a': "6 cm",
    'opt_b': "12 cm",
    'correct': 'A',
    'fb_good': "Correct! Vol of cone = 1/3 * pi * 36 * 24 = 288 pi. Vol of sphere = 4/3 * pi * R^3 = 288 pi => R^3 = 216 => R = 6 cm.",
    'fb_bad': "Incorrect. R^3 = 216, so R = 6 cm."
}

# 13. Statistics
C10_MATH['c10_m_13'] = {
    'title_hi': 'सांख्यिकी',
    'pdf_code': 'jemh113',
    'pdf_pages': 'Pages 259 – 294',
    'total_ch': 14,
    'eli5_en': 'For grouped board exam data: Mean via step-deviation, Mode via modal class, and Median via cumulative frequency! 3 Median = Mode + 2 Mean.',
    'eli5_hinglish': 'Grouped data ka central tendency: Mean (average), Mode (sabse popular), Median (beech wala). Empirical formula: 3 Median = Mode + 2 Mean!',
    'eli5_hi': 'वर्गीकृत आँकड़ों का माध्य, बहुलक और माध्यक। आनुभविक संबंध: 3 माध्यक = बहुलक + 2 माध्य।',
    'pages': [{'page_num': '259'}, {'page_num': '270'}, {'page_num': '280'}],
    'has_lab': False,
    'lab_url': '',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">📊 Karl Pearson & The Empirical Golden Rule</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Mystery of the Skewed Bell Curve</h3><p>When English statistician Karl Pearson analyzed millions of biological measurements, he noticed that for moderately skewed frequency distributions, the three measures of central tendency always locked together in a golden ratio: <strong>Mode = 3 Median - 2 Mean</strong>! If you know any two, you can instantly find the third!</p></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">📊 Pearson Ka Golden Relationship</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Board Exam Ka Favorite 1-Mark Formula</h3><p>Board exam mein har saal yeh formula aata hai: <strong>3 Median = Mode + 2 Mean</strong>! Agar median aur mean pata ho, toh bina table banaye mode nikal jata hai!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">📊 केंद्रीय प्रवृत्ति के माप</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">माध्य, माध्यक और बहुलक में संबंध</h3><p>किसी असममित बंटन के लिए: <strong>बहुलक = 3 माध्यक - 2 माध्य</strong>।</p></div>""",
    'blocks': [
        make_page_marker('270', '13.2 Mode of Grouped Data'),
        make_theorem_box('Mode Formula:', '$$\\text{Mode} = l + \\left(\\frac{f_1 - f_0}{2f_1 - f_0 - f_2}\\right) \\times h$$ where \(l\) is lower limit of modal class, \(h\) is class size, \(f_1\) is modal class frequency.'),
        make_page_marker('280', '13.3 Median of Grouped Data'),
        make_theorem_box('Median Formula & Empirical Relation:', '$$\\text{Median} = l + \\left(\\frac{\\frac{n}{2} - cf}{f}\\right) \\times h$$<br><strong>Empirical Relationship:</strong> $$\\text{Mode} = 3\\text{Median} - 2\\text{Mean}$$'),
        make_summary_box([
            'Mean can be computed by Direct, Assumed Mean, or Step-deviation methods.',
            'Mode is the value inside the modal class with highest frequency.',
            '3 Median = Mode + 2 Mean connects all three measures.'
        ])
    ],
    'code': """# Empirical relationship: Mode = 3*Median - 2*Mean
mean = 20.0
median = 22.0

mode = 3 * median - 2 * mean

print(f"Given Mean = {mean}, Median = {median}")
print(f"Calculated Mode = 3*({median}) - 2*({mean}) = {mode}")
print(f"Check: 3*Median ({3*median}) == Mode + 2*Mean ({mode + 2*mean}) -> {3*median == mode + 2*mean}")
""",
    'quiz_q': "If for a given frequency distribution, Mean = 20 and Median = 22, what is the Mode?",
    'opt_a': "26 (since Mode = 3*Median - 2*Mean = 3*22 - 2*20 = 66 - 40 = 26)",
    'opt_b': "21",
    'correct': 'A',
    'fb_good': "Correct! By empirical formula: Mode = 3(22) - 2(20) = 66 - 40 = 26.",
    'fb_bad': "Incorrect. Mode = 3*22 - 2*20 = 26."
}

# 14. Probability
C10_MATH['c10_m_14'] = {
    'title_hi': 'प्रायिकता',
    'pdf_code': 'jemh114',
    'pdf_pages': 'Pages 295 – 312',
    'total_ch': 14,
    'eli5_en': 'Probability is strictly bounded: 0 ≤ P(E) ≤ 1! Sum of probabilities of all elementary outcomes of an experiment is ALWAYS exactly 1.',
    'eli5_hinglish': 'Probability hamesha 0 se 1 ke beech hoti hai! Impossible event ki 0, pakka sure event ki 1. Sabhi outcomes ki probability ka sum hamesha 1 hota hai.',
    'eli5_hi': 'प्रायिकता P(E) = अनुकूल परिणामों की संख्या / सभी संभव परिणामों की संख्या। 0 ≤ P(E) ≤ 1 तथा P(E) + P(not E) = 1.',
    'pages': [{'page_num': '295'}, {'page_num': '300'}, {'page_num': '306'}],
    'has_lab': False,
    'lab_url': '',
    'story_en': """<div class="story-narrative-card"><div class="story-character-badge">🎲 Blaise Pascal, Pierre de Fermat & The Unfinished Game</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Gamblers Created the Mathematics of Certainty</h3><p>In 1654, a French gambler named Chevalier de Méré asked Blaise Pascal a puzzle: if two players must interrupt a dice game before finishing, how should the prize money be divided fairly? Pascal wrote letters to Pierre de Fermat, and together they invented <strong>Probability Theory</strong>! Today, quantum physics, AI, and insurance algorithms run on their equations!</p></div>""",
    'story_hinglish': """<div class="story-narrative-card"><div class="story-character-badge">🎲 Pascal Aur Fermat Ka Dice Game</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Chance Ka Ganit</h3><p>1654 mein Pascal aur Fermat ne socha ki agar khel beech mein ruk jaye toh jeetne ka chance kiska kitna hai? Wahan se shuru hui Probability! Probability 0 (namumkin) se 1 (pakka) ke beech hi rehti hai!</p></div>""",
    'story_hi': """<div class="story-narrative-card"><div class="story-character-badge">🎲 पास्कल, फर्मा और प्रायिकता सिद्धांत</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">संभावनाओं का गणित</h3><p>किसी घटना E की प्रायिकता \(P(E) = \\frac{n(E)}{n(S)}\) होती है। असंभव घटना की प्रायिकता 0 तथा निश्चित घटना की प्रायिकता 1 होती है।</p></div>""",
    'blocks': [
        make_page_marker('295', '14.1 Classical Definition of Probability'),
        make_theorem_box('Theoretical (Classical) Probability:', '$$P(E) = \\frac{\\text{Number of outcomes favourable to } E}{\\text{Number of all possible outcomes of the experiment}}$$'),
        make_theorem_box('Key Properties:', '1. For any event \(E\), \(0 \\le P(E) \\le 1\).<br>2. The sum of probabilities of all elementary events is 1.<br>3. For complementary event \(\\bar{E}\): $$P(E) + P(\\bar{E}) = 1$$'),
        make_summary_box([
            'Probability is bounded between 0 and 1 inclusive.',
            'P(Sure event) = 1; P(Impossible event) = 0.',
            'P(E) + P(not E) = 1.'
        ])
    ],
    'code': """# Coin toss simulation verifying P(Heads) + P(Tails) = 1
import random

trials = 100000
heads = sum(1 for _ in range(trials) if random.random() < 0.5)
tails = trials - heads

p_heads = heads / trials
p_tails = tails / trials

print(f"Total Trials: {trials}")
print(f"Heads count: {heads} -> P(H) = {p_heads:.4f}")
print(f"Tails count: {tails} -> P(T) = {p_tails:.4f}")
print(f"P(H) + P(T) = {p_heads + p_tails:.4f} (Exact: 1.0)")
""",
    'quiz_q': "If P(E) = 0.05, what is the probability of 'not E'?",
    'opt_a': "0.95 (since P(not E) = 1 - 0.05 = 0.95)",
    'opt_b': "0.05",
    'correct': 'A',
    'fb_good': "Correct! P(not E) = 1 - P(E) = 1 - 0.05 = 0.95.",
    'fb_bad': "Incorrect. P(E) + P(not E) = 1, so P(not E) = 0.95."
}

print(f"Class 10 Math module loaded with all {len(C10_MATH)} chapters.")
