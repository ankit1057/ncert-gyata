#!/usr/bin/env python3
"""
Generator for Class 9 Complete Authentic Curriculum Data
Writes scripts/curriculum/data_c9.py with 32 authentic chapters.
"""

import os

OUT_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'curriculum', 'data_c9.py')

def main():
    with open(OUT_FILE, 'w', encoding='utf-8') as f:
        f.write('''#!/usr/bin/env python3
"""
Class 9 Authentic NCERT Curriculum Data (32 Chapters: iemh101-112, iesc101-112, iess1-4)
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

# ==============================================================================
# CLASS 9 MATHEMATICS (12 Chapters: iemh101 - iemh112)
# ==============================================================================
''')

        # 1. Number Systems
        f.write(r'''
add_c9(
    'c9_m_01', 'math', 'Ch 01', 'Number Systems: Real Numbers', 'संख्या पद्धति', 'iemh101', 'Pages 1 – 26', 12,
    'Between any two fractions lie infinitely many rational and irrational numbers! Prove that √2 cannot be expressed as p/q.',
    'Number line par har point ek anokhi Real Number represent karta hai! Rational terminating/repeating hote hain, par √2 jaise irrationals infinite non-repeating hote hain.',
    'संख्या पद्धति: परिमेय और अपरिमेय संख्याओं का संग्रह वास्तविक संख्याएँ (Real Numbers) कहलाता है। संख्या रेखा का प्रत्येक बिंदु एक अद्वितीय वास्तविक संख्या को निरूपित करता है।',
    'Irrational numbers, real numbers and decimal expansions, operations on real numbers, laws of exponents.',
    'ch01_number_systems.html', ['Real Numbers', 'Irrationality', 'Pyodide'], 100,
    [{'page_num': '1'}, {'page_num': '5'}, {'page_num': '11'}, {'page_num': '18'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌌 Dedekind & The Continuous Number Line</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Microscope on the Number Line</h3><p>Between 0 and 1, how many numbers exist? If you say a thousand, you're off by infinity! Even between 0.1 and 0.11 lie infinitely many fractions. And even if you plot every fraction in the universe, the number line is STILL full of holes—points like \(\sqrt{2}, \sqrt{3}, \pi\) that cannot be expressed as any ratio of integers!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌌 Number Line Ka Microscope</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Do Numbers Ke Beech Anant Sankhyaen!</h3><p>0 aur 1 ke beech anant rational aur irrational numbers hain. Rational numbers ka decimal ya toh ruk jata hai (0.5) ya repeat hota hai (0.333...). Par \(\sqrt{2}\) kabhi repeat nahi hota!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌌 वास्तविक संख्या रेखा</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">परिमेय एवं अपरिमेय संख्याएँ</h3><p>अपरिमेय संख्या का दशमलव प्रसार अनवसानी अनावर्ती (non-terminating non-recurring) होता है। वास्तविक संख्या रेखा पर \(\sqrt{2}\) को पाइथागोरस प्रमेय द्वारा निरूपित किया जाता है।</p></div>""",
    [
        make_page_marker('1', '1.1 Rational Numbers'),
        "<p style='color: var(--ink-secondary); line-height: 1.8;'>A number \(s\) is called an <strong>irrational number</strong> if it cannot be written in the form \(p/q\), where \(p\) and \(q\) are integers and \(q \\ne 0\). The collection of all rational numbers and irrational numbers together make up what we call the collection of <strong>real numbers</strong>.</p>",
        make_page_marker('11', '1.3 Real Numbers and their Decimal Expansions'),
        make_theorem_box('Decimal Expansion Criterion:', '• The decimal expansion of a rational number is either terminating or non-terminating recurring.<br>• The decimal expansion of an irrational number is <strong>non-terminating non-recurring</strong>.'),
        make_summary_box([
            'Between any two given rational numbers there are infinitely many rational numbers.',
            'Every real number is represented by a unique point on the number line.',
            'Laws of exponents apply identically to real bases and real powers.'
        ])
    ],
    """import math

# Representing sqrt(2) rational approximations via continued fractions
def sqrt2_approx(depth):
    val = 1.0
    for _ in range(depth):
        val = 1.0 + 1.0 / (1.0 + val)
    return val

print(f"Math library sqrt(2)  = {math.sqrt(2):.15f}")
for d in [1, 3, 5, 10, 20]:
    app = sqrt2_approx(d)
    diff = abs(app - math.sqrt(2))
    print(f"Depth {d:2d} approximation = {app:.15f} | Error = {diff:.2e}")
""",
    "Which of the following decimal representations corresponds to an irrational number?",
    "0.101001000100001... (non-terminating, non-repeating)",
    "0.333333... (non-terminating, repeating)",
    "A",
    "Correct! An irrational number has a non-terminating, non-recurring decimal expansion.",
    "Incorrect. 0.333... is rational (= 1/3) because it repeats.",
    True, '../../../labs/game_number_line_c6.html'
)
''')

        # 2. Polynomials
        f.write(r'''
add_c9(
    'c9_m_02', 'math', 'Ch 02', 'Polynomials: Remainder & Factor Theorems', 'बहुपद', 'iemh102', 'Pages 27 – 48', 12,
    'Roots of a polynomial p(x) are the magic x-values where p(x) = 0! Remainder Theorem computes p(a) without long division.',
    'Remainder Theorem se bina lamba bhag (long division) kiye seedha sheshphal (remainder) nikal jata hai! Factor Theorem batata hai ki (x - a) factor hai ya nahi.',
    'शेषफल प्रमेय (Remainder Theorem): यदि p(x) को (x - a) से भाग दिया जाए तो शेषफल p(a) होता है। यदि p(a) = 0 हो, तो (x - a) p(x) का गुणनखंड होता है।',
    'Polynomials in one variable, zeroes of a polynomial, Remainder Theorem, Factor Theorem, algebraic identities.',
    'ch02_polynomials.html', ['Polynomials', 'Factor Theorem', 'Pyodide'], 110,
    [{'page_num': '27'}, {'page_num': '35'}, {'page_num': '40'}],
    """<div class="story-narrative-card"><div class="story-character-badge">➗ The Remainder Shortcut</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Long Division of Polynomials Is Obsolete</h3><p>Suppose you are asked to divide \(p(x) = x^3 - 3x^2 + 4x - 5\) by \((x - 2)\) to find the remainder. Traditional long polynomial division takes 10 steps! The <strong>Remainder Theorem</strong> proves that the remainder is simply \(p(2)\)! Substitute \(x = 2\): \(2^3 - 3(4) + 4(2) - 5 = 8 - 12 + 8 - 5 = -1\)! Done in 5 seconds!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">➗ Remainder Theorem Ki Super Trick</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Lamba Division Kiye Bina Remainder!</h3><p>Agar kisi polynomial ko (x - a) se divide karna hai, toh lamba bhag mat karo! Seedha x ki jagah 'a' daal do: p(a) hi remainder hoga! Agar p(a) = 0 aa gaya toh (x - a) uska factor hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">➗ शेषफल एवं गुणनखंड प्रमेय</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">बहुपदों का गुणनखंडन</h3><p>गुणनखंड प्रमेय के अनुसार यदि \(p(a) = 0\) है, तो \((x - a)\) बहुपद \(p(x)\) का एक गुणनखंड होता है।</p></div>""",
    [
        make_page_marker('35', '2.3 Remainder Theorem'),
        make_theorem_box('Remainder Theorem Statement:', 'Let \(p(x)\) be any polynomial of degree greater than or equal to one and let \(a\) be any real number. If \(p(x)\) is divided by the linear polynomial \((x - a)\), then the remainder is \(p(a)\).'),
        make_theorem_box('Factor Theorem Statement:', 'If \(p(x)\) is a polynomial of degree \(n \\ge 1\) and \(a\) is any real number, then:<br>1. \((x - a)\) is a factor of \(p(x)\), if \(p(a) = 0\), and<br>2. \(p(a) = 0\), if \((x - a)\) is a factor of \(p(x)\).'),
        make_summary_box([
            'Zero of a polynomial is the value of x for which p(x) = 0.',
            'A linear polynomial has exactly one zero; quadratic has at most two.',
            'Algebraic identity: (x + y + z)^2 = x^2 + y^2 + z^2 + 2xy + 2yz + 2zx.'
        ])
    ],
    """def p(x):
    return x**3 - 3*x**2 + 4*x - 5

# Remainder Theorem when divided by (x - 2)
a = 2
rem = p(a)
print(f"Polynomial p(x) = x^3 - 3x^2 + 4x - 5")
print(f"When divided by (x - {a}), remainder p({a}) = {rem}")
""",
    "By the Remainder Theorem, what is the remainder when p(x) = x^3 - 2x^2 + x + 1 is divided by (x - 1)?",
    "1 (since p(1) = 1^3 - 2(1) + 1 + 1 = 1)",
    "0",
    "A",
    "Correct! Remainder is p(1) = 1 - 2 + 1 + 1 = 1.",
    "Incorrect. Substitute x = 1: p(1) = 1.",
    True, '../../../labs/game_parabola_artillery.html'
)
''')

        # 3. Coordinate Geometry
        f.write(r'''
add_c9(
    'c9_m_03', 'math', 'Ch 03', 'Coordinate Geometry: Cartesian Coordinates', 'निर्देशांक ज्यामिति', 'iemh103', 'Pages 50 – 68', 12,
    'René Descartes linked geometry and algebra with two perpendicular axes: (x, y) pinpoints any spot on Earth or in space!',
    'Descartes ne chhat par ghoomti makkhi dekh kar X aur Y axis ka idea banaya! Har point ko (Abscissa, Ordinate) se locate kiya ja sakta hai.',
    'कार्तीय तल (Cartesian Plane): क्षैतिज रेखा को x-अक्ष और ऊर्ध्वाधर रेखा को y-अक्ष कहते हैं। दोनों अक्ष एक-दूसरे को मूल बिंदु (Origin O(0,0)) पर काटते हैं।',
    'Cartesian system, plotting points in the plane, quadrants and signs of coordinates, abscissa and ordinate.',
    'ch03_coordinate_geometry.html', ['Coordinate Geometry', 'Cartesian Plane', 'Pyodide'], 100,
    [{'page_num': '50'}, {'page_num': '55'}, {'page_num': '62'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📍 René Descartes & The Fly on the Ceiling</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Bed Rest Revolutionized Modern Mathematics</h3><p>In 1637, sickly French philosopher René Descartes was lying in bed watching a fly crawl across his tiled ceiling. He realized he could describe the fly's exact location by giving two distances: distance from the left wall (\(x\)) and distance from the bottom wall (\(y\)). With this simple idea, algebra and geometry united!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📍 Descartes Aur Makkhi Ka GPS</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Chhat Par Chalti Makkhi Se Banta Coordinate System</h3><p>Agar kisi classroom mein tumhara desk pehli line mein teesra hai, toh tumhara address (3, 1) ho gaya! X-coordinate ko <strong>Abscissa</strong> aur Y-coordinate ko <strong>Ordinate</strong> kehte hain. Dono jahan milte hain, wo hai Origin (0, 0)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📍 कार्तीय तल एवं चतुर्थांश</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">निर्देशांकों के चिह्न</h3><p>तल को दो परस्पर लंबवत रेखाओं द्वारा चार भागों में बाँटा जाता है जिन्हें <strong>चतुर्थांश (Quadrants)</strong> कहते हैं: प्रथम (+, +), द्वितीय (-, +), तृतीय (-, -), चतुर्थ (+, -)।</p></div>""",
    [
        make_page_marker('53', '3.2 Cartesian System'),
        make_theorem_box('Cartesian Coordinates Definition:', 'To locate the position of an object or a point in a plane, we require two perpendicular lines. The horizontal line is called the <strong>x-axis</strong> and the vertical line is called the <strong>y-axis</strong>.<br>• The coordinates of a point \(P\) are written as \((x, y)\).<br>• The \(x\)-coordinate is also called the <strong>abscissa</strong>.<br>• The \(y\)-coordinate is also called the <strong>ordinate</strong>.'),
        make_example_card('NCERT Solved Example 1 (Page 55)', 'Locate the quadrant or axis for points: A(4, 3), B(-3, 5), C(-2, -4), D(3, -1), and E(0, -5).', '• A(4, 3): Both positive -> <strong>Quadrant I</strong><br>• B(-3, 5): x negative, y positive -> <strong>Quadrant II</strong><br>• C(-2, -4): Both negative -> <strong>Quadrant III</strong><br>• D(3, -1): x positive, y negative -> <strong>Quadrant IV</strong><br>• E(0, -5): x is 0 -> Lies on the <strong>Negative y-axis</strong>.'),
        make_summary_box([
            'Origin O has coordinates (0, 0).',
            'Coordinates of a point on x-axis are of form (x, 0); on y-axis of form (0, y).',
            'The axes divide the plane into four quadrants.'
        ])
    ],
    """# Point Quadrant Identifier
def get_quadrant(x, y):
    if x == 0 and y == 0:
        return "Origin (0,0)"
    elif x == 0:
        return "Lies on Y-axis"
    elif y == 0:
        return "Lies on X-axis"
    elif x > 0 and y > 0:
        return "Quadrant I (+, +)"
    elif x < 0 and y > 0:
        return "Quadrant II (-, +)"
    elif x < 0 and y < 0:
        return "Quadrant III (-, -)"
    else:
        return "Quadrant IV (+, -)"

points = [(4, 3), (-3, 5), (-2, -4), (3, -1), (0, -5), (5, 0)]
for px, py in points:
    print(f"Point ({px:2d}, {py:2d}) -> {get_quadrant(px, py)}")
""",
    "In which quadrant does the point (-4, 7) lie?",
    "Quadrant II (x is negative, y is positive)",
    "Quadrant IV",
    "A",
    "Correct! (-4, 7) has negative abscissa and positive ordinate, placing it in Quadrant II.",
    "Incorrect. Quadrant IV has positive x and negative y."
)
''')

        # 4. Linear Equations in Two Variables
        f.write(r'''
add_c9(
    'c9_m_04', 'math', 'Ch 04', 'Linear Equations in Two Variables', 'दो चरों वाले रैखिक समीकरण', 'iemh104', 'Pages 69 – 78', 12,
    'Every linear equation ax + by + c = 0 has infinitely many solutions, forming a perfectly straight line across the Cartesian plane!',
    'ax + by + c = 0 ek seedhi line ka equation hai. Iske anant solutions hote hain kyonki line par anant points hote hain!',
    'दो चरों वाले रैखिक समीकरण (ax + by + c = 0): इसके अपरिमित रूप से अनेक हल होते हैं। इसका आलेख (Graph) सदैव एक सरल रेखा होता है।',
    'Linear equations in two variables, solution of a linear equation, graph of a linear equation, equations of lines parallel to axes.',
    'ch04_linear_equations.html', ['Linear Equations', 'Straight Line', 'Pyodide'], 100,
    [{'page_num': '69'}, {'page_num': '73'}, {'page_num': '76'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📏 The Infinite String of Solutions</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why One Equation with Two Variables Has Infinite Solutions</h3><p>Consider the cricket match equation: Rohit and Virat together scored 100 runs: \(x + y = 100\). Could Rohit have scored 40 and Virat 60? Yes. Could Rohit have scored 99 and Virat 1? Yes. There are infinitely many pairs! When you plot all these pairs on graph paper, they connect into an unbroken, straight line!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📏 Rohit Aur Virat Ki Partnership</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Anant Sambhavnayein!</h3><p>Agar do doston ke kul runs 100 hain: x + y = 100. Har ek x ke liye ek y milta hai. Graph par ye sabhi points ek seedhi lakir (straight line) banate hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📏 रैखिक समीकरण का आलेख</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">ax + by + c = 0</h3><p>प्रत्येक बिंदु जिसके निर्देशांक समीकरण को संतुष्ट करते हैं, वह इस रेखा पर स्थित होता है। x-अक्ष का समीकरण y = 0 तथा y-अक्ष का समीकरण x = 0 होता है।</p></div>""",
    [
        make_page_marker('69', '4.1 Linear Equations'),
        make_theorem_box('Standard Form of Linear Equation:', 'An equation of the form $$ax + by + c = 0$$ where \(a, b, c\) are real numbers, and \(a\) and \(b\) are not both zero, is called a linear equation in two variables.<br>• A linear equation in two variables has <strong>infinitely many solutions</strong>.<br>• The geometrical representation of \(ax + by + c = 0\) is a <strong>straight line</strong>.'),
        make_example_card('NCERT Solved Example 2 (Page 71)', 'Find four different solutions of the equation \(x + 2y = 6\).', '1. When \(x = 0\): \(0 + 2y = 6 \\implies y = 3\). Solution: \((0, 3)\)<br>2. When \(y = 0\): \(x + 0 = 6 \\implies x = 6\). Solution: \((6, 0)\)<br>3. When \(x = 2\): \(2 + 2y = 6 \\implies 2y = 4 \\implies y = 2\). Solution: \((2, 2)\)<br>4. When \(x = 4\): \(4 + 2y = 6 \\implies 2y = 2 \\implies y = 1\). Solution: \((4, 1)\)'),
        make_summary_box([
            'Every point on the line satisfies the linear equation.',
            'Equation of a line parallel to x-axis is y = k; parallel to y-axis is x = k.'
        ])
    ],
    """# Generating points on the line: 2x + 3y = 12 -> y = (12 - 2x) / 3
print("Solutions for linear equation 2x + 3y = 12:")
for x in [-3, 0, 3, 6, 9]:
    y = (12 - 2*x) / 3
    print(f"  When x = {x:2d} -> y = {y:4.1f} | Point: ({x}, {y})")
""",
    "How many solutions does a linear equation in two variables (such as 2x + 3y = 5) have?",
    "Infinitely many solutions",
    "Only one unique solution",
    "A",
    "Correct! Any value assigned to x yields a corresponding value for y, giving infinitely many solutions on the line.",
    "Incorrect. A single linear equation in two variables has infinitely many pairs (x, y)."
)
''')

        # 5. Euclid's Geometry
        f.write(r'''
add_c9(
    'c9_m_05', 'math', 'Ch 05', 'Introduction to Euclid’s Geometry', 'यूक्लिड की ज्यामिति का परिचय', 'iemh105', 'Pages 79 – 88', 12,
    'Euclid organized all geometry into 5 postulates and 7 axioms, creating the axiomatic proof method that drives modern computing!',
    'Euclid ne 300 BC mein 5 Postulates diye jinhone puri duniya ki geometry ka foundation banaya. 5th postulate ne modern non-Euclidean geometry ko janam diya!',
    'यूक्लिड के अभिगृहीत (Axioms) और अभिधारणाएँ (Postulates): जो बातें सर्वविदित सत्य होती हैं और जिन्हें सिद्ध नहीं किया जाता, उन्हें अभिगृहीत कहते हैं।',
    'Euclid’s definitions, axioms and postulates, equivalent versions of Euclid’s fifth postulate.',
    'ch05_euclids_geometry.html', ['Euclid Geometry', 'Axioms', 'Postulates', 'Pyodide'], 90,
    [{'page_num': '79'}, {'page_num': '82'}, {'page_num': '86'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📐 Euclid of Alexandria & The Elements</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Book Second Only to the Bible in Printings</h3><p>Around 300 BCE, Euclid of Alexandria wrote <em>The Elements</em> (13 volumes). Instead of just stating facts, he proved every theorem step-by-step starting from only 5 simple Postulates! When King Ptolemy asked if there was an easier shortcut to learn geometry, Euclid famously replied: <em>"There is no royal road to geometry!"</em></p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 Euclid Ke 5 Niyam</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Axiom Aur Postulate Ka Farak</h3><p>Axiom poore math mein universal truth hote hain (e.g., cheezein jo kisi ek ke barabar hain, aapas mein bhi barabar hongi). Postulates khas taur par Geometry ke liye hote hain (jaise do points ke beech ek seedhi line kheenchi ja sakti hai)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 यूक्लिड की 5 अभिधारणाएँ</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अभिधारणा 5 (समांतर रेखाएँ)</h3><p>यदि एक सीधी रेखा दो सीधी रेखाओं पर गिरकर अपने एक ही ओर दो अंतःकोण इस प्रकार बनाए कि इन दोनों कोणों का योग दो समकोणों से कम हो, तो वे रेखाएँ अनिश्चित रूप से बढ़ाए जाने पर उसी ओर मिलती हैं।</p></div>""",
    [
        make_page_marker('81', '5.2 Euclid’s Definitions, Axioms and Postulates'),
        make_theorem_box('Euclid’s 5 Postulates:', '1. A straight line may be drawn from any one point to any other point.<br>2. A terminated line can be produced indefinitely.<br>3. A circle can be described with any centre and any radius.<br>4. All right angles are equal to one another.<br>5. <strong>The Fifth Postulate:</strong> If a straight line falling on two straight lines makes the interior angles on the same side less than two right angles (180°), the lines will meet on that side.'),
        make_summary_box([
            'Things which are equal to the same thing are equal to one another.',
            'The whole is greater than the part.',
            'Two distinct intersecting lines cannot be parallel to the same line.'
        ])
    ],
    """# Verification of Euclid's 5th Postulate (Angle sum test)
angle1 = 85.0  # degrees
angle2 = 90.0  # degrees
total_interior = angle1 + angle2

print(f"Interior angles on one side: {angle1}° and {angle2}°")
print(f"Sum of interior angles: {total_interior}°")
if total_interior < 180.0:
    deficit = 180.0 - total_interior
    print(f"Euclid Postulate 5: Sum is less than 180° by {deficit}°. The lines WILL intersect on this side!")
elif total_interior == 180.0:
    print("Lines are parallel; they will never intersect.")
else:
    print("Lines diverge on this side; they intersect on the opposite side.")
""",
    "According to Euclid's Axiom 1, things which are equal to the same thing are:",
    "Equal to one another",
    "Greater than one another",
    "A",
    "Correct! If A = C and B = C, then A = B (Euclid's Axiom 1).",
    "Incorrect. Euclid's first axiom establishes equality between them."
)
''')

        # 6. Lines and Angles
        f.write(r'''
add_c9(
    'c9_m_06', 'math', 'Ch 06', 'Lines and Angles: Proofs & Lasers', 'रेखाएँ और कोण', 'iemh106', 'Pages 89 – 108', 12,
    'Alternate interior angles are equal when parallel lines are cut by a transversal! The sum of all angles in any triangle is exactly 180°.',
    'Parallel lines ko transversal kaate toh Z-shape mein alternate angles barabar hote hain! Triangle ke teeno angles ka sum hamesha 180° hota hai.',
    'रेखाएँ और कोण: यदि दो समांतर रेखाओं को एक तिर्यक रेखा काटे, तो एकांतर अंतःकोण बराबर होते हैं। त्रिभुज के तीनों अंतःकोणों का योग 180° होता है।',
    'Basic terms and definitions, intersecting and non-intersecting lines, pairs of angles, parallel lines and transversal, angle sum property.',
    'ch06_lines_angles.html', ['Lines and Angles', 'Transversal', 'Angle Sum', 'Pyodide'], 100,
    [{'page_num': '89'}, {'page_num': '95'}, {'page_num': '104'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📐 The Z-Funda & Laser Reflections</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Are Alternate Interior Angles Identical?</h3><p>When you shoot a laser between two parallel mirrors, the beam reflects back and forth forming sharp 'Z' zig-zags. The angle at which it strikes one mirror equals the angle it leaves the other. The <strong>Transversal Theorem</strong> proves that corresponding angles and alternate interior angles are identical twins!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 Z-Wale Angle Aur 180° Ka Triangle</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Triangle Ka Angle Sum 180° Kyon Hota Hai?</h3><p>Triangle ke base ke parallel ek line upar vertex se kheencho. Upar ke teeno angle milkar ek seedhi line (180°) banate hain, aur alternate angle se prove hota hai ki triangle ke teeno angles ka sum 180° hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 शीर्षाभिमुख एवं एकांतर कोण</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">प्रमेय 6.1 और 6.7</h3><p>यदि दो रेखाएँ परस्पर प्रतिच्छेद करती हैं, तो शीर्षाभिमुख कोण बराबर होते हैं। त्रिभुज के तीनों कोणों का योग 180° होता है।</p></div>""",
    [
        make_page_marker('94', '6.3 Pairs of Angles'),
        make_theorem_box('Theorem 6.1 (Vertically Opposite Angles):', 'If two lines intersect each other, then the vertically opposite angles are equal.'),
        make_theorem_box('Theorem 6.7 (Angle Sum Property of Triangle):', 'The sum of the angles of a triangle is \(180^\\circ\).<br>Proof: Draw a line parallel to base through vertex. By alternate angles, \(\\angle 1 + \\angle 2 + \\angle 3 = 180^\\circ\).'),
        make_example_card('NCERT Solved Example 4 (Page 98)', 'In figure, if \(PQ \\parallel RS\), \(\\angle MXQ = 135^\\circ\) and \(\\angle MYR = 40^\\circ\), find \(\\angle XMY\).', 'Draw a line \(AB \\parallel PQ\) through \(M\).<br>• \(\\angle QXM + \\angle XMB = 180^\\circ\) (co-interior angles) \(\\implies 135^\\circ + \\angle XMB = 180^\\circ \\implies \\angle XMB = 45^\\circ\).<br>• \(\\angle BMY = \\angle MYR = 40^\\circ\) (alternate interior angles).<br>• Therefore, \(\\angle XMY = \\angle XMB + \\angle BMY = 45^\\circ + 40^\\circ = \\mathbf{85^\\circ}\).'),
        make_summary_box([
            'Linear pair axiom: If a ray stands on a line, the sum of two adjacent angles is 180°.',
            'If a side of a triangle is produced, the exterior angle equals sum of two opposite interior angles.'
        ])
    ],
    """# Triangle Missing Angle Solver
def solve_triangle(a, b):
    c = 180.0 - (a + b)
    if c <= 0:
        raise ValueError("Angles A and B cannot sum to >= 180° in a Euclidean triangle!")
    return c

a, b = 65.0, 75.0
c = solve_triangle(a, b)
print(f"Triangle Angles: A = {a}°, B = {b}°")
print(f"Third angle C = 180° - ({a}° + {b}°) = {c}°")
""",
    "If two parallel lines are intersected by a transversal, then each pair of alternate interior angles is:",
    "Equal",
    "Supplementary (sum to 180°)",
    "A",
    "Correct! Alternate interior angles are equal when lines are parallel.",
    "Incorrect. Consecutive interior angles are supplementary, but alternate interior angles are equal."
)
''')

        # 7. Triangles
        f.write(r'''
add_c9(
    'c9_m_07', 'math', 'Ch 07', 'Triangles: Congruence Criteria', 'त्रिभुज', 'iemh107', 'Pages 109 – 136', 12,
    'Two triangles are congruent if they are exact carbon copies: SAS, ASA, AAS, SSS, and RHS prove absolute congruence!',
    'Congruent triangles ek doosre par bilkul fit baith jaate hain! SAS, ASA, SSS aur RHS rules se bina saare 6 parts measure kiye congruence prove ho jati hai.',
    'त्रिभुजों की सर्वांगसमता (Congruence): SAS (भुजा-कोण-भुजा), ASA, AAS, SSS तथा RHS (समकोण-कर्ण-भुजा) कसौटियाँ। सर्वांगसम त्रिभुजों के संगत भाग बराबर होते हैं (CPCT)।',
    'Congruence of triangles, criteria for congruence, properties of a triangle, inequalities in a triangle.',
    'ch07_triangles.html', ['Triangles', 'Congruence', 'CPCT', 'Pyodide'], 110,
    [{'page_num': '109'}, {'page_num': '115'}, {'page_num': '125'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📐 The Cookie-Cutter Shapes</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">What Does Congruence Really Mean?</h3><p>If you press a metal cookie-cutter into dough 10 times, all 10 cookies have the exact same shape and exact same size. In geometry, these figures are called <strong>Congruent</strong> (\(\\cong\)). If you cut one out with scissors, it will cover the other completely!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 CPCT Ka Magic</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Corresponding Parts of Congruent Triangles</h3><p>Triangle mein 3 sides aur 3 angles hote hain (kul 6 parts). Congruence criteria (SAS, ASA, SSS, RHS) humein sirf 3 parts check karke guarantee de dete hain ki bache huye 3 parts bhi barabar honge (CPCT)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 समद्विबाहु त्रिभुज के गुण</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">प्रमेय 7.2</h3><p>एक समद्विबाहु त्रिभुज की बराबर भुजाओं के सम्मुख कोण बराबर होते हैं। विलोमतः, बराबर कोणों की सम्मुख भुजाएँ बराबर होती हैं।</p></div>""",
    [
        make_page_marker('112', '7.2 Criteria for Congruence of Triangles'),
        make_theorem_box('The 5 Congruence Criteria:', '1. <strong>SAS (Side-Angle-Side):</strong> Two sides and included angle equal.<br>2. <strong>ASA (Angle-Side-Angle):</strong> Two angles and included side equal.<br>3. <strong>AAS (Angle-Angle-Side):</strong> Two angles and one non-included side equal.<br>4. <strong>SSS (Side-Side-Side):</strong> All three corresponding sides equal.<br>5. <strong>RHS (Right angle-Hypotenuse-Side):</strong> In right triangles, hypotenuse and one side equal.'),
        make_theorem_box('Theorem 7.2 (Isosceles Triangle Theorem):', 'Angles opposite to equal sides of an isosceles triangle are equal.'),
        make_summary_box([
            'Results proved using congruence: CPCT (Corresponding Parts of Congruent Triangles are equal).',
            'Sum of any two sides of a triangle is greater than the third side.'
        ])
    ],
    """# Triangle Inequality Validator: Sum of any two sides must be > third side
def is_valid_triangle(a, b, c):
    cond1 = (a + b) > c
    cond2 = (b + c) > a
    cond3 = (c + a) > b
    return cond1 and cond2 and cond3

test_triplets = [(3, 4, 5), (7, 10, 5), (2, 3, 6), (5, 5, 5)]
for a, b, c in test_triplets:
    valid = is_valid_triangle(a, b, c)
    status = "Valid Triangle" if valid else "IMPOSSIBLE (Triangle Inequality violated!)"
    print(f"Sides ({a}, {b}, {c}) -> {status}")
""",
    "Which of the following is NOT a valid congruence criterion for triangles?",
    "AAA (Angle-Angle-Angle)",
    "RHS (Right angle - Hypotenuse - Side)",
    "A",
    "Correct! AAA guarantees similar triangles (same shape) but NOT congruent triangles (they can have different sizes).",
    "Incorrect. RHS is a valid congruence criterion for right triangles."
)
''')

        # 8. Quadrilaterals
        f.write(r'''
add_c9(
    'c9_m_08', 'math', 'Ch 08', 'Quadrilaterals & The Mid-Point Theorem', 'चतुर्भुज', 'iemh108', 'Pages 137 – 152', 12,
    'The line segment joining the mid-points of two sides of a triangle is always parallel to the third side and half of it!',
    'Mid-Point Theorem: Triangle ke do sides ke midpoints ko jodne wali line teesri side ke parallel hoti hai aur uski aadhi hoti hai!',
    'चतुर्भुज और मध्य-बिंदु प्रमेय (Mid-Point Theorem): किसी त्रिभुज की किन्हीं दो भुजाओं के मध्य-बिंदुओं को मिलाने वाला रेखाखंड तीसरी भुजा के समांतर और उसका आधा होता है।',
    'Angle sum property of a quadrilateral, types of quadrilaterals, properties of a parallelogram, the Mid-point theorem.',
    'ch08_quadrilaterals.html', ['Quadrilaterals', 'Mid-Point Theorem', 'Pyodide'], 100,
    [{'page_num': '137'}, {'page_num': '141'}, {'page_num': '148'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🔷 The Structural Superpower of Parallelograms</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Are Bridge Trusses Made of Triangles and Parallelograms?</h3><p>Push a square frame and it tilts easily into a rhombus! Quadrilaterals have 4 sides and 4 angles summing to \(360^\\circ\). In a parallelogram, opposite sides are equal, opposite angles are equal, and the diagonals bisect each other. But the crowning jewel of Class 9 geometry is the <strong>Mid-Point Theorem</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔷 Mid-Point Theorem Ka Kamal</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Aadha Aur Parallel!</h3><p>Kisi bhi ajeeb se ajeeb triangle ABC ko lo. Side AB ka midpoint D lo, AC ka midpoint E lo. D aur E ko jodo: DE hamesha base BC ke bilkul parallel hogi aur lambai mein BC ki aadhi (DE = 1/2 BC) hogi!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔷 समांतर चतुर्भुज के गुण</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">प्रमेय 8.1 और 8.9</h3><p>किसी समांतर चतुर्भुज का एक विकर्ण उसे दो सर्वांगसम त्रिभुजों में विभाजित करता है। मध्य-बिंदु प्रमेय सभी ज्यामितीय रचनाओं का आधार है।</p></div>""",
    [
        make_page_marker('148', '8.5 The Mid-point Theorem'),
        make_theorem_box('Theorem 8.9 (The Mid-point Theorem):', 'The line segment joining the mid-points of two sides of a triangle is parallel to the third side.<br>In \(\\triangle ABC\), if \(D\) and \(E\) are midpoints of \(AB\) and \(AC\), then: $$DE \\parallel BC \\quad \\text{and} \\quad DE = \\frac{1}{2}BC$$'),
        make_theorem_box('Theorem 8.10 (Converse of Mid-point Theorem):', 'The line drawn through the mid-point of one side of a triangle, parallel to another side, bisects the third side.'),
        make_summary_box([
            'Sum of the four angles of a quadrilateral is 360°.',
            'A quadrilateral is a parallelogram if its opposite sides are equal, or opposite angles are equal, or diagonals bisect each other.'
        ])
    ],
    """# Mid-Point Theorem Calculator
def midpoint_calc(side_bc):
    de = side_bc / 2.0
    return de

base_lengths = [10.0, 14.6, 25.0, 48.0]
for bc in base_lengths:
    de = midpoint_calc(bc)
    print(f"Triangle base BC = {bc:4.1f} cm -> Mid-point segment DE = {de:4.1f} cm (DE || BC)")
""",
    "In triangle ABC, D and E are mid-points of AB and AC respectively. If BC = 12 cm, what is the length of DE?",
    "6 cm (DE = 1/2 BC)",
    "12 cm",
    "A",
    "Correct! By the Mid-point theorem, DE = 1/2 BC = 6 cm.",
    "Incorrect. DE is half of BC."
)
''')

        # 9. Circles
        f.write(r'''
add_c9(
    'c9_m_09', 'math', 'Ch 09', 'Circles: Theorems on Chords & Arcs', 'वृत्त', 'iemh109', 'Pages 153 – 186', 12,
    'The angle subtended by an arc at the center is double the angle subtended by it at any point on the circle! Opposite angles of cyclic quadrilateral sum to 180°.',
    'Center par banne wala angle boundary par banne wale angle ka DOUBLE hota hai: Angle at Center = 2 x Angle at Boundary! Cyclic quadrilateral ke aamne-saamne ke angles 180° banate hain.',
    'वृत्त (Circles): केंद्र पर अंतरित कोण वृत्त के शेष भाग पर अंतरित कोण का दोगुना होता है। चक्रीय चतुर्भुज (Cyclic Quadrilateral) के सम्मुख कोणों का योग 180° होता है।',
    'Circles and related terms, perpendicular from centre to a chord, equal chords and their distances from centre, angle subtended by arc, cyclic quadrilaterals.',
    'ch09_circles.html', ['Circles', 'Angle Subtended by Arc', 'Cyclic Quadrilateral', 'Pyodide'], 120,
    [{'page_num': '153'}, {'page_num': '165'}, {'page_num': '178'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⭕ Thales of Miletus & The Inscribed Angle</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Is an Angle in a Semicircle Always Exactly 90°?</h3><p>Around 600 BCE, Thales of Miletus proved that no matter where you pick a point on a semicircle, the angle connecting it to both ends of the diameter is <strong>ALWAYS exactly 90°</strong>! Why? Because the diameter subtends a straight line of \(180^\\circ\) at the center, and the inscribed angle is always half: \(180^\\circ / 2 = 90^\\circ\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⭕ Center Wala Angle Double Hota Hai!</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Theorem 9.7: Center = 2 x Boundary</h3><p>Agar ek arc center par 80° ka angle banata hai, toh boundary par kahin bhi point lo, wahan wahi arc 40° banayega! Aur agar 4 points circle par hain (Cyclic Quadrilateral), toh aamne-saamne ke angles ka sum hamesha 180° hoga!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⭕ प्रमेय 9.7 और चक्रीय चतुर्भुज</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">प्रमेय 9.11</h3><p>एक चाप द्वारा केंद्र पर अंतरित कोण वृत्त के शेष भाग के किसी बिंदु पर अंतरित कोण का दोगुना होता है। चक्रीय चतुर्भुज के सम्मुख कोणों के प्रत्येक युग्म का योग 180° होता है।</p></div>""",
    [
        make_page_marker('173', '9.4 Angle Subtended by an Arc of a Circle'),
        make_theorem_box('Theorem 9.7 (Angle at Center Theorem):', 'The angle subtended by an arc at the centre is double the angle subtended by it at any point on the remaining part of the circle.<br>$$\\angle AOB = 2 \\angle APB$$'),
        make_theorem_box('Theorem 9.8 (Angles in the Same Segment):', 'Angles in the same segment of a circle are equal.'),
        make_theorem_box('Theorem 9.11 (Cyclic Quadrilateral):', 'The sum of either pair of opposite angles of a cyclic quadrilateral is \(180^\\circ\).'),
        make_summary_box([
            'Perpendicular from the centre of a circle to a chord bisects the chord.',
            'Equal chords of a circle subtend equal angles at the centre.',
            'Angle in a semicircle is a right angle (90°).'
        ])
    ],
    """# Angle at Center vs Angle at Circumference
def inscribed_angle(center_angle):
    boundary_angle = center_angle / 2.0
    return boundary_angle

angles_at_center = [60.0, 90.0, 120.0, 180.0]  # 180 is diameter (semicircle)
for a in angles_at_center:
    b = inscribed_angle(a)
    print(f"Arc subtends {a:5.1f}° at Center -> Subtends {b:5.1f}° on circumference")
print("Notice when center angle = 180° (semicircle), boundary angle is exactly 90° (Thales Theorem)!")
""",
    "If an arc of a circle subtends an angle of 110° at the centre, what angle does it subtend at the circumference?",
    "55° (half of 110°)",
    "220°",
    "A",
    "Correct! Angle at circumference = (1/2) * Angle at centre = 110° / 2 = 55°.",
    "Incorrect. The angle at circumference is half, not double."
)
''')

        # 10. Heron's Formula
        f.write(r'''
add_c9(
    'c9_m_10', 'math', 'Ch 10', 'Heron’s Formula', 'हेरोन का सूत्र', 'iemh110', 'Pages 187 – 202', 12,
    'Heron of Alexandria computed the exact area of ANY triangle using only its three side lengths (a, b, c) with s = (a+b+c)/2!',
    'Bina perpendicular height jaane kisi bhi triangle ka area nikalo: Area = √[s(s-a)(s-b)(s-c)], jahan s = semi-perimeter hai!',
    'हेरोन का सूत्र (Heron’s Formula): जब त्रिभुज की ऊँचाई अज्ञात हो, तो तीनों भुजाओं a, b, c से क्षेत्रफल ज्ञात किया जाता है: Area = √[s(s-a)(s-b)(s-c)] जहाँ s = (a+b+c)/2 अर्ध-परिमाप है।',
    'Area of a triangle by Heron’s formula, application of Heron’s formula in finding areas of quadrilaterals.',
    'ch10_herons_formula.html', ['Herons Formula', 'Triangle Area', 'Pyodide'], 100,
    [{'page_num': '187'}, {'page_num': '190'}, {'page_num': '196'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📐 Heron of Alexandria & The Surveyor's Dilemma</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Measuring Farmland Without Climbing Trees</h3><p>In ancient Egypt, the Nile flooded annually, washing away boundaries. Land surveyors had triangular fields whose lengths \(a, b, c\) they could easily measure with ropes on the ground, but finding perpendicular heights was impossible. Heron of Alexandria (c. 10–70 CE) solved this with pure genius: <strong>\(\\text{Area} = \\sqrt{s(s-a)(s-b)(s-c)}\)</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 Heron Ka Zabardast Formula</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Height Ki Zaroorat Hi Nahi!</h3><p>Normal formula \(\\frac{1}{2} \\times \\text{base} \\times \\text{height}\) tabhi chalta hai jab height pata ho. Heron's formula mein sirf teeno sides ko jodo, semi-perimeter \(s = (a+b+c)/2\) nikalo, aur formula lagao!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 हेरोन के सूत्र की गणना</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अर्ध-परिमाप (s)</h3><p>त्रिभुज की भुजाएँ \(a, b, c\) हों, तो अर्ध-परिमाप \(s = \\frac{a+b+c}{2}\)। क्षेत्रफल \(A = \\sqrt{s(s-a)(s-b)(s-c)}\)।</p></div>""",
    [
        make_page_marker('188', '10.2 Area of a Triangle – by Heron’s Formula'),
        make_theorem_box('Heron’s Formula:', '$$\\text{Area} = \\sqrt{s(s-a)(s-b)(s-c)}$$ where \(a, b, c\) are sides of triangle and \(s = \\frac{a+b+c}{2}\) is the semi-perimeter.'),
        make_example_card('NCERT Solved Example 1 (Page 189)', 'Find the area of a triangle, two sides of which are 8 cm and 11 cm and the perimeter is 32 cm.', 'Let \(a = 8\\text{ cm}\), \(b = 11\\text{ cm}\).<br>Perimeter \(P = 32 \\implies c = 32 - (8 + 11) = 32 - 19 = 13\\text{ cm}\).<br>Semi-perimeter \(s = \\frac{32}{2} = 16\\text{ cm}\).<br>\(s - a = 16 - 8 = 8\\), \(s - b = 16 - 11 = 5\\), \(s - c = 16 - 13 = 3\).<br>$$\\text{Area} = \\sqrt{16 \\times 8 \\times 5 \\times 3} = \\sqrt{16 \\times 4 \\times 2 \\times 15} = 4 \\times 2 \\sqrt{30} = \\mathbf{8\\sqrt{30}\\text{ cm}^2}$$'),
        make_summary_box([
            'Heron’s formula is applicable to all types of triangles (scalene, isosceles, equilateral).',
            'For equilateral triangle of side a: Area = (√3 / 4) a^2.'
        ])
    ],
    """import math

def herons_area(a, b, c):
    s = (a + b + c) / 2.0
    val = s * (s - a) * (s - b) * (s - c)
    if val <= 0:
        return 0.0
    return math.sqrt(val)

# Solved Example: sides 8, 11, 13
a, b, c = 8.0, 11.0, 13.0
area = herons_area(a, b, c)
print(f"Sides: a={a}, b={b}, c={c}")
print(f"Semi-perimeter s = {(a+b+c)/2:.1f}")
print(f"Area = {area:.2f} cm^2 (Exact: 8*sqrt(30) = {8*math.sqrt(30):.2f})")
""",
    "What is the semi-perimeter 's' for a triangle with sides 5 cm, 12 cm, and 13 cm?",
    "15 cm (since (5 + 12 + 13) / 2 = 15)",
    "30 cm",
    "A",
    "Correct! Semi-perimeter s = (5 + 12 + 13) / 2 = 30 / 2 = 15 cm.",
    "Incorrect. 30 cm is the perimeter, semi-perimeter is half of that = 15 cm."
)
''')

        # 11. Surface Areas and Volumes
        f.write(r'''
add_c9(
    'c9_m_11', 'math', 'Ch 11', 'Surface Areas and Volumes', 'पृष्ठीय क्षेत्रफल और आयतन', 'iemh111', 'Pages 203 – 234', 12,
    'Cones and spheres dominate nature! Curved surface area of cone is πrl; volume of sphere is 4/3 πr³.',
    'Cone ki curved surface area = πrl (jahan l = slant height = √(r² + h²)). Sphere ka surface area = 4πr² aur volume = 4/3 πr³!',
    'पृष्ठीय क्षेत्रफल और आयतन: शंकु (Cone) का वक्र पृष्ठीय क्षेत्रफल = πrl, कुल क्षेत्रफल = πr(l + r)। गोले (Sphere) का पृष्ठीय क्षेत्रफल = 4πr² तथा आयतन = 4/3 πr³।',
    'Surface area of a right circular cone, surface area of a sphere and hemisphere, volume of a right circular cone, volume of a sphere.',
    'ch11_surface_areas_volumes.html', ['Surface Areas', 'Cone', 'Sphere', 'Volume', 'Pyodide'], 120,
    [{'page_num': '203'}, {'page_num': '212'}, {'page_num': '225'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🍨 The Geometry of Ice Cream Cones</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Slant Height vs Vertical Height</h3><p>When you hold an ice cream cone, there are TWO heights: the straight drop down the center (\(h\)) and the slope you lick on the outside (\(l\)). Because they form a right triangle with radius \(r\), Pythagoras gives: \(l = \\sqrt{r^2 + h^2}\)! Unroll the paper wrapper around the cone and you get a sector of area \(\\pi r l\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍨 Cone Aur Sphere Ka Formula</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Archimedes Ka Pasandida Theorem</h3><p>Archimedes ne prove kiya tha ki ek sphere ka surface area theek 4 circles ke barabar hota hai: \(4\\pi r^2\)! Aur hemisphere ka curved surface area \(2\\pi r^2\) hota hai par total surface area base circle jod kar \(3\\pi r^2\) ban jata hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍨 शंकु और गोले के सूत्र</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">तिर्यक ऊँचाई l = √(r² + h²)</h3><p>लंब वृत्तीय शंकु का आयतन \(V = \\frac{1}{3}\\pi r^2 h\) होता है। गोले का आयतन \(V = \\frac{4}{3}\\pi r^3\) तथा अर्धगोले का आयतन \(V = \\frac{2}{3}\\pi r^3\) होता है।</p></div>""",
    [
        make_page_marker('205', '11.1 Surface Area of a Right Circular Cone'),
        make_theorem_box('Cone Formulas:', '• Slant height: $$l = \\sqrt{r^2 + h^2}$$<br>• Curved Surface Area: $$\\text{CSA} = \\pi r l$$<br>• Total Surface Area: $$\\text{TSA} = \\pi r (l + r)$$<br>• Volume: $$V = \\frac{1}{3} \\pi r^2 h$$'),
        make_theorem_box('Sphere & Hemisphere Formulas:', '• Sphere Surface Area: $$4\\pi r^2$$, Volume: $$\\frac{4}{3}\\pi r^3$$<br>• Hemisphere CSA: $$2\\pi r^2$$, TSA: $$3\\pi r^2$$, Volume: $$\\frac{2}{3}\\pi r^3$$'),
        make_summary_box([
            'Curved surface area of cone = πrl.',
            'Volume of a cone is one-third the volume of a cylinder with same base and height.',
            'Surface area of a sphere of radius r = 4πr².'
        ])
    ],
    """import math

def cone_metrics(r, h):
    l = math.sqrt(r**2 + h**2)
    csa = math.pi * r * l
    vol = (1.0 / 3.0) * math.pi * (r**2) * h
    return l, csa, vol

r, h = 6.0, 8.0  # cm
l, csa, vol = cone_metrics(r, h)
print(f"Cone with base radius r = {r} cm and height h = {h} cm:")
print(f"  Slant height l = sqrt({r}^2 + {h}^2) = {l:.1f} cm")
print(f"  Curved Surface Area = {csa:.2f} cm^2")
print(f"  Volume = {vol:.2f} cm^3")
""",
    "What is the total surface area of a solid hemisphere of radius r?",
    "3πr² (Curved area 2πr² + flat circular base πr²)",
    "2πr²",
    "A",
    "Correct! A solid hemisphere includes both the curved dome (2πr²) and the flat base circle (πr²), totaling 3πr².",
    "Incorrect. 2πr² is only the curved surface area, not total."
)
''')

        # 12. Statistics
        f.write(r'''
add_c9(
    'c9_m_12', 'math', 'Ch 12', 'Statistics: Grouped Data & Histograms', 'सांख्यिकी', 'iemh112', 'Pages 235 – 260', 12,
    'Histograms turn big messy data tables into intuitive visual landscapes! For variable width classes, frequency density prevents distortion.',
    'Bar graphs discrete data ke liye hote hain, par continuous data ke liye bante hain Histograms (bina kisi gap ke)! Frequency polygon data ki shape batata hai.',
    'सांख्यिकी: बार ग्राफ, आयतचित्र (Histogram) और बारंबारता बहुभुज (Frequency Polygon)। असमान वर्ग-चौड़ाई वाले आयतचित्रों में आयतों की लंबाइयों का समायोजन।',
    'Collection and presentation of data, graphical representation of data (bar graphs, histograms of uniform and varying widths, frequency polygons).',
    'ch12_statistics.html', ['Statistics', 'Histograms', 'Frequency Polygon', 'Pyodide'], 100,
    [{'page_num': '235'}, {'page_num': '242'}, {'page_num': '250'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📊 Florence Nightingale & The Visual Data Revolution</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Charts Saved More Lives Than Medicine</h3><p>In 1854 during the Crimean War, nurse Florence Nightingale realized soldiers were dying not from battlefield wounds, but from preventable hospital infections. She invented polar area diagrams to present raw data to British parliamentarians who hated reading numbers. Seeing the data visually transformed sanitation standards worldwide!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📊 Bar Graph Vs Histogram</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Dono Mein Asli Farak Kya Hai?</h3><p>Bar graph mein bars ke beech barabar gap hota hai kyonki data alag-alag categories ka hota hai. Histogram continuous intervals (0-10, 10-20, 20-30) ke liye hota hai jisme bars ek doosre se bilkul chipke hote hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📊 आयतचित्र एवं बारंबारता बहुभुज</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">आयतचित्र की रचना</h3><p>सतत वर्ग अंतरालों के लिए आयतचित्र बनाया जाता है जिसमें प्रत्येक आयत का क्षेत्रफल उसकी संगत बारंबारता के समानुपाती होता है।</p></div>""",
    [
        make_page_marker('240', '12.3 Graphical Representation of Data'),
        make_theorem_box('Histogram Construction Rules:', '• Used for continuous grouped frequency distributions.<br>• Class intervals are plotted along the horizontal axis.<br>• Frequencies are plotted along the vertical axis.<br>• <strong>Area of each rectangle is proportional to its frequency.</strong>'),
        make_summary_box([
            'Bar graph has equal spacing between bars.',
            'In histogram with variable class widths, adjusted frequency = (Minimum class width / Current width) * Frequency.',
            'Frequency polygons are formed by joining midpoints of the tops of histogram bars.'
        ])
    ],
    """# Computing mean and frequency density for adjusted histogram
data = [12, 15, 18, 22, 25, 28, 30, 32, 35, 40]
mean_val = sum(data) / len(data)
print(f"Data set: {data}")
print(f"Sample count: {len(data)}")
print(f"Mean (Average) = {sum(data)} / {len(data)} = {mean_val:.2f}")

# Histogram class width adjustment
min_width = 10
classes = [(0, 10, 5), (10, 20, 12), (20, 40, 16)]  # (low, high, freq)
print("\nAdjusted Frequencies for Variable Width Histogram:")
for l, h, f in classes:
    w = h - l
    adj_f = (min_width / w) * f
    print(f"Class [{l:2d}-{h:2d}] Width={w:2d} Raw Freq={f:2d} -> Adjusted Height={adj_f:4.1f}")
""",
    "In a histogram, what does the area of each rectangular bar represent?",
    "It is proportional to the frequency of that class interval",
    "It represents the mean of the data",
    "A",
    "Correct! The fundamental principle of a histogram is that the area of each bar is proportional to its class frequency.",
    "Incorrect. The area represents frequency, not mean."
)
''')

        # ==============================================================================
        # CLASS 9 SCIENCE (Remaining Chapters)
        # ==============================================================================
        f.write('''
# ==============================================================================
# CLASS 9 SCIENCE (12 Chapters: iesc101 - iesc112)
# ==============================================================================
''')

        # 1. Matter in Our Surroundings
        f.write(r'''
add_c9(
    'c9_s_01', 'science', 'Ch 01', 'Matter in Our Surroundings', 'हमारे आस-पास के पदार्थ', 'iesc101', 'Pages 1 – 13', 12,
    'Matter is composed of vibrating particles with kinetic energy! Temperature measures particles speed, and latent heat changes states.',
    'Padarth chhote-chhote particles se banta hai. Heat dene par inka kinetic energy badh jata hai, aur solid liquid mein aur liquid gas mein badalta hai.',
    'पदार्थ के कणों के अभिलाक्षणिक गुण: कणों के बीच रिक्त स्थान होता है, वे निरंतर गतिशील रहते हैं तथा एक-दूसरे को आकर्षित करते हैं। वाष्पीकरण से शीतलता होती है।',
    'Physical nature of matter, characteristics of particles, states of matter, change of state, latent heat, evaporation.',
    'ch01_matter_in_surroundings.html', ['States of Matter', 'Latent Heat', 'Evaporation', 'Pyodide'], 100,
    [{'page_num': '1'}, {'page_num': '6'}, {'page_num': '10'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🧊 Robert Brown & The Dance of Pollen</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Brownian Motion: Proof That Atoms Never Sleep</h3><p>In 1827, Scottish botanist Robert Brown looked through his microscope at tiny pollen grains suspended in water. To his astonishment, they were jiggling frantically in random zigzag paths! They weren't alive: invisible, hyperactive water molecules were bombarding them from all sides! This <strong>Brownian Motion</strong> proved that matter is made of particles in constant motion!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧊 Matke Ka Thanda Paani</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Evaporation Thandak Kyon Paida Karta Hai?</h3><p>Garmiyon mein mitti ke matke (earthen pot) mein paani thanda kyon rehta hai? Matke ke microscopic pores se paani bahar nikal kar evaporate hota hai. Evaporate hone ke liye wo paani se <strong>Latent Heat</strong> kheench leta hai, jisse bacha hua paani thanda ho jata hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧊 गुप्त ऊष्मा (Latent Heat)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">तापमान में बिना बदलाव के अवस्था परिवर्तन</h3><p>जब बर्फ पिघलती है, तो 0°C पर तापमान तब तक स्थिर रहता है जब तक सारी बर्फ पिघल न जाए। इस ऊष्मा को <strong>संगलन की गुप्त ऊष्मा (Latent Heat of Fusion)</strong> कहते हैं।</p></div>""",
    [
        make_page_marker('6', '1.4 Can Matter Change its State?'),
        make_theorem_box('Key Definitions:', '• <strong>Melting Point:</strong> The temperature at which a solid melts to become a liquid at atmospheric pressure (Ice = \(0^\\circ\\text{C} = 273.15\\text{ K}\)).<br>• <strong>Latent Heat of Fusion:</strong> The amount of heat energy required to change 1 kg of a solid into liquid at atmospheric pressure at its melting point.<br>• <strong>Sublimation:</strong> Change of state directly from solid to gas without changing into liquid state (e.g. Camphor, Ammonium chloride).'),
        make_summary_box([
            'Matter exists in three physical states: solid, liquid and gas.',
            'Kinetic energy of particles is maximum in gases, minimum in solids.',
            'Evaporation is a surface phenomenon causing cooling.'
        ])
    ],
    """# Temperature conversion: Celsius to Kelvin
def c_to_k(celsius):
    return celsius + 273.15

temps_c = [0.0, 25.0, 37.0, 100.0]  # Ice melting, room, body, water boiling
print("Temperature Scale Conversion (Celsius <-> Kelvin):")
for tc in temps_c:
    tk = c_to_k(tc)
    print(f"  {tc:5.1f} °C = {tk:6.2f} Kelvin")
""",
    "Why does perspiration (sweating) cool down our body during hot summer days?",
    "Because evaporating sweat absorbs latent heat from our skin surface",
    "Because sweat is naturally below 0 degrees Celsius",
    "A",
    "Correct! Evaporation absorbs latent heat of vaporisation from the body, leaving the skin cooler.",
    "Incorrect. The cooling is due to latent heat absorption during evaporation."
)
''')

        # 2. Is Matter Around Us Pure?
        f.write(r'''
add_c9(
    'c9_s_02', 'science', 'Ch 02', 'Is Matter Around Us Pure?', 'क्या हमारे आस-पास के पदार्थ शुद्ध हैं?', 'iesc102', 'Pages 14 – 27', 12,
    'A scientific pure substance consists of only one type of particle! Solutions, colloids, and suspensions behave distinctly under the Tyndall beam.',
    'Market wala "pure milk" science mein mixture hai! True solution, Colloid aur Suspension mein farak Tyndall Effect (light beam ka scattering) se dikhta hai.',
    'मिश्रण (Mixtures): समांगी (Homogeneous) और विषमांगी (Heterogeneous)। टिंडल प्रभाव (Tyndall Effect) कोलाइडल कणों द्वारा प्रकाश की किरण के प्रकीर्णन के कारण होता है।',
    'Mixtures, solutions, concentration of solution, suspensions, colloids, Tyndall effect, separation techniques, physical vs chemical changes.',
    'ch02_is_matter_pure.html', ['Colloids', 'Tyndall Effect', 'Mixtures', 'Pyodide'], 100,
    [{'page_num': '14'}, {'page_num': '18'}, {'page_num': '24'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🔦 John Tyndall & The Forest Light Beams</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Can You See Sunlight Beams Through Dusty Rooms?</h3><p>In 1869, Irish physicist John Tyndall pointed light beams through various liquids. When light passes through salt water, the beam is completely invisible. But when passed through dilute milk, the path lights up brightly! The microscopic colloidal particles in milk are large enough to <strong>scatter photons of light</strong> into your eyes: the famous <strong>Tyndall Effect</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔦 Tyndall Effect Aur Cinema Hall Ki Beam</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Colloid Particle Light Ko Chhitka Dete Hain!</h3><p>Cinema hall ke projector se nikalti roshni dhool ke particles se takra kar poori beam dikhati hai. Solution ke particles 1 nanometer se chhote hote hain isiliye wo light scatter nahi karte, par Colloid (1 to 100 nm) scatter karte hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔦 विलयन, निलंबन और कोलाइड</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">टिंडल प्रभाव</h3><p>कोलाइड एक विषमांगी मिश्रण है जिसके कणों का आकार 1 nm से 100 nm के बीच होता है। ये कण प्रकाश की किरण को फैला देते हैं और उसका मार्ग दृश्य बना देते हैं।</p></div>""",
    [
        make_page_marker('16', '2.2 What is a Solution?'),
        make_theorem_box('Comparison: True Solution vs Colloid vs Suspension:', '• <strong>True Solution:</strong> Particle size < 1 nm. Homogeneous. Stable. Transparent. Does NOT show Tyndall effect.<br>• <strong>Colloid:</strong> Particle size 1 – 100 nm. Heterogeneous. Stable. Translucent. <strong>Shows Tyndall effect</strong> (e.g. Milk, fog).<br>• <strong>Suspension:</strong> Particle size > 100 nm. Heterogeneous. Unstable (particles settle). Shows Tyndall effect until settled.'),
        make_summary_box([
            'A pure substance consists of a single type of particles.',
            'Mass percentage of solution = (Mass of solute / Mass of solution) * 100.',
            'Elements and compounds are pure chemical substances.'
        ])
    ],
    """# Concentration of Solution Calculator
mass_solute = 40.0   # grams of common salt
mass_solvent = 320.0 # grams of water
mass_solution = mass_solute + mass_solvent

mass_percent = (mass_solute / mass_solution) * 100.0
print(f"Solute: {mass_solute} g | Solvent: {mass_solvent} g")
print(f"Total Solution Mass: {mass_solution} g")
print(f"Mass Percentage Concentration = ({mass_solute} / {mass_solution}) * 100 = {mass_percent:.2f}%")
""",
    "Which of the following will exhibit the Tyndall effect when a torch beam is passed through it?",
    "Milk (a colloidal solution)",
    "Clear salt water solution",
    "A",
    "Correct! Milk is a colloid containing microscopic fat droplets that scatter light (Tyndall effect).",
    "Incorrect. Salt water is a true solution with particles too small (< 1 nm) to scatter light."
)
''')

        # 3. Atoms and Molecules
        f.write(r'''
add_c9(
    'c9_s_03', 'science', 'Ch 03', 'Atoms and Molecules: The Mole Concept', 'परमाणु एवं अणु', 'iesc103', 'Pages 28 – 45', 12,
    'Lavoisier’s Law of Conservation of Mass and Proust’s Definite Proportions unlocked Dalton’s atomic theory: 1 Mole = 6.022 × 10²³ particles!',
    'Pani kahin ka bhi ho (Ganga ya Thames), usme Hydrogen aur Oxygen hamesha 1:8 mass ratio mein hote hain! 1 Mole mein 6.022 x 10²³ particles hote hain.',
    'रासायनिक संयोजन के नियम: द्रव्यमान संरक्षण का नियम तथा स्थिर अनुपात का नियम। अवोगाद्रो संख्या (6.022 × 10²³) और मोल संकल्पना।',
    'Laws of chemical combination, Dalton’s atomic theory, atomic mass, molecular mass, formula unit mass, mole concept.',
    'ch03_atoms_and_molecules.html', ['Mole Concept', 'Atomic Mass', 'Avogadro Number', 'Pyodide'], 120,
    [{'page_num': '28'}, {'page_num': '35'}, {'page_num': '40'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ Antoine Lavoisier & The Closed Flask</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Matter Can Neither Be Created Nor Destroyed</h3><p>In 1789, Antoine Lavoisier burned phosphorus in a sealed glass flask. Although the phosphorus transformed completely into white powder smoke, the balance scale did NOT move by even 1 milligram! The <strong>Law of Conservation of Mass</strong> proved that chemical reactions simply rearrange preexisting atoms like LEGO blocks!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ Avogadro Ka Super Number</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1 Mole = 602,200,000,000,000,000,000,000 Atoms!</h3><p>Jaise 1 Dozen = 12 kele, theek waise hi chemists ke liye 1 Mole = \(6.022 \\times 10^{23}\) atoms! Agar tumhare paas 18 gram paani hai, toh usme theek 1 mole paani ke molecules hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ स्थिर अनुपात का नियम</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">जोसेफ प्राउस्ट का नियम</h3><p>किसी भी रासायनिक यौगिक में तत्व सदैव एक निश्चित द्रव्यमान अनुपात में उपस्थित रहते हैं। जैसे जल (\(H_2O\)) में हाइड्रोजन और ऑक्सीजन का द्रव्यमान अनुपात सदैव 1 : 8 होता है।</p></div>""",
    [
        make_page_marker('28', '3.1 Laws of Chemical Combination'),
        make_theorem_box('Law of Constant Proportions:', 'In a chemical substance, the elements are always present in definite proportions by mass.<br>In water (\(H_2O\)), the ratio of mass of hydrogen to the mass of oxygen is always \(1 : 8\), whatever the source of water.'),
        make_theorem_box('Avogadro Constant & The Mole:', '1 mole of any species (atoms, molecules, ions) is that quantity in number having a mass equal to its atomic or molecular mass in grams.<br>$$\\text{Number of particles in 1 mole} = 6.022 \\times 10^{23} \\text{ (Avogadro Constant, } N_A\\text{)}$$'),
        make_summary_box([
            'Law of conservation of mass: Mass can neither be created nor destroyed in a chemical reaction.',
            'Mole connects macroscopic grams with microscopic particle counts: n = Mass / Molar Mass.'
        ])
    ],
    """# Mole to Particle Calculator
N_A = 6.022e23  # Avogadro's number

# 18 grams of Water (H2O: H=2*1, O=16 -> 18 g/mol)
mass_water = 36.0  # grams
molar_mass_h2o = 18.0  # g/mol

moles = mass_water / molar_mass_h2o
num_molecules = moles * N_A

print(f"Sample: {mass_water} g of Water (H2O)")
print(f"Molar mass of H2O: {molar_mass_h2o} g/mol")
print(f"Number of moles: {moles:.2f} mol")
print(f"Total H2O molecules: {num_molecules:.3e} molecules!")
""",
    "How many molecules are present in 1 mole of any substance?",
    "6.022 × 10²³ molecules (Avogadro's constant)",
    "3.00 × 10⁸ molecules",
    "A",
    "Correct! Avogadro's number is 6.022 × 10²³ particles per mole.",
    "Incorrect. 3.00 × 10⁸ m/s is the speed of light, not Avogadro's number."
)
''')

        # 5. Cell: Fundamental Unit of Life
        f.write(r'''
add_c9(
    'c9_s_05', 'science', 'Ch 05', 'The Fundamental Unit of Life: Cell', 'जीवन की मौलिक इकाई: कोशिका', 'iesc105', 'Pages 57 – 68', 12,
    'Robert Hooke discovered microscopic cork cell chambers in 1665! Mitochondria generates ATP power while DNA orchestrates cellular life.',
    'Robert Hooke ne cork mein madhumakkhi ke chhatte jaise cell dekhe! Cell membrane selectively permeable hoti hai, aur Mitochondria cell ka powerhouse (ATP generator) hai.',
    'कोशिका जीवन की संरचनात्मक एवं क्रियात्मक इकाई है। प्रोकैरियोटिक तथा यूकैरियोटिक कोशिका में अंतर। माइटोकॉन्ड्रिया कोशिका का बिजलीघर (Powerhouse) है जो ATP उत्पन्न करता है।',
    'Discovery of cell, plasma membrane, osmosis, cell wall, nucleus, cytoplasm, cell organelles (ER, Golgi, lysosomes, mitochondria, plastids, vacuoles).',
    'ch05_cell_unit_of_life.html', ['Cell Biology', 'Organelles', 'Mitochondria', 'Pyodide'], 120,
    [{'page_num': '57'}, {'page_num': '61'}, {'page_num': '65'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🔬 Robert Hooke & The Cork Chambers</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Are Living Units Named 'Cells'?</h3><p>In 1665, English scientist Robert Hooke examined a thin slice of tree bark (cork) under his self-designed microscope. He saw tiny box-like compartments that reminded him of the small bare rooms ('cells') where Christian monks lived in a monastery! Hooke coined the word <strong>Cell</strong>, unaware that inside each living cell lies an entire bustling metropolis!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔬 Cell Ke Superheroes</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Mitochondria Aur Lysosome Ka Secret</h3><p>Cell ke andar har organelle ka apna kaam hai: <strong>Mitochondria</strong> cell ka powerhouse hai jo ATP (energy currency) banata hai. <strong>Lysosomes</strong> ko 'Suicidal Bags' kehte hain kyonki agar cell damage ho jaye toh ye phat kar apne hi cell ko digest kar lete hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔬 पादप एवं जंतु कोशिका</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">कोशिका भित्ति और लवक (Plastids)</h3><p>पादप कोशिकाओं में प्लाज्मा झिल्ली के अतिरिक्त सेलूलोज की बनी <strong>कोशिका भित्ति (Cell Wall)</strong> तथा प्रकाश संश्लेषण के लिए क्लोरोप्लास्ट (हरितलवक) पाए जाते हैं।</p></div>""",
    [
        make_page_marker('59', '5.2 Structure of a Cell'),
        make_theorem_box('Key Cell Organelles & Functions:', '• <strong>Plasma Membrane:</strong> Selectively permeable lipid-protein bilayer regulating entry and exit of molecules via diffusion and osmosis.<br>• <strong>Mitochondria:</strong> Powerhouse of the cell; produces energy in the form of ATP (Adenosine Triphosphate). Has its own DNA and ribosomes.<br>• <strong>Lysosomes:</strong> Known as "suicide bags" because they contain powerful digestive enzymes.<br>• <strong>Plastids:</strong> Present only in plant cells (Chloroplasts for photosynthesis).'),
        make_summary_box([
            'Cell is the structural and functional unit of life.',
            'Osmosis is the passage of water from a region of high water concentration to low water concentration through a semi-permeable membrane.'
        ])
    ],
    """# Cellular Osmosis Simulator
def osmosis_effect(solute_concentration_outside):
    # Cell internal concentration ~ 0.9% saline
    internal = 0.9
    if solute_concentration_outside < internal:
        return "Hypotonic Solution -> Water enters cell -> Cell SWEELLS and may burst!"
    elif solute_concentration_outside == internal:
        return "Isotonic Solution -> Net water movement is ZERO -> Cell maintains normal size."
    else:
        return "Hypertonic Solution -> Water leaves cell -> Cell SHRIVELS (Plasmolysis)!"

concentrations = [0.1, 0.9, 5.0]  # % salt
for c in concentrations:
    result = osmosis_effect(c)
    print(f"External Solute {c:3.1f}%: {result}")
""",
    "Why is the mitochondrion referred to as the 'powerhouse of the cell'?",
    "Because it synthesizes ATP (cellular energy currency) through cellular respiration",
    "Because it conducts photosynthesis using sunlight",
    "A",
    "Correct! Mitochondria release energy required for chemical activities in the form of ATP molecules.",
    "Incorrect. Chloroplasts conduct photosynthesis; mitochondria generate ATP."
)
''')

        # 6. Tissues
        f.write(r'''
add_c9(
    'c9_s_06', 'science', 'Ch 06', 'Tissues: Plant & Animal Super-Teams', 'ऊतक', 'iesc106', 'Pages 69 – 79', 12,
    'Specialized cell clusters form tissues! Meristematic plant tissues divide continuously while Xylem and Phloem transport sap across 100-meter redwood trees.',
    'Plant mein Xylem paani upar le jata hai aur Phloem bhojan baantta hai! Animal mein blood connective tissue hai aur neurons electric signal bhejte hain.',
    'ऊतक (Tissues): कोशिकाओं का समूह जो एक विशिष्ट कार्य संपन्न करता है। पादप ऊतक: विभज्योतक (Meristematic) और स्थायी (जाइलम एवं फ्लोएम)। जंतु ऊतक: उपकला, संयोजी, पेशीय तथा तंत्रिका।',
    'Plant tissues (meristematic and permanent: simple and complex xylem/phloem), animal tissues (epithelial, connective, muscular, nervous).',
    'ch06_tissues.html', ['Plant Tissues', 'Xylem Phloem', 'Animal Tissues', 'Pyodide'], 100,
    [{'page_num': '69'}, {'page_num': '73'}, {'page_num': '76'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌳 The 100-Meter High Water Elevator</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Do Giant Trees Drink Water Without Pumps?</h3><p>California redwoods grow over 100 meters tall. How does water from the soil reach the top leaves against immense gravity? Plant vascular tissue <strong>Xylem</strong> forms continuous microscopic capillary tubes (tracheids and vessels). Transpiration suction at leaf stomata pulls unbroken water columns to the sky!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌳 Xylem Aur Phloem Ka Delivery Network</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Paani Aur Khane Ka Swiggy-Zomato!</h3><p>Plant mein <strong>Xylem</strong> (Jal = Water) ek-tarfa (unidirectional) raste se paani aur minerals jadon se patton tak bhejta hai. <strong>Phloem</strong> (Food = Bhojan) patton mein bane glucose ko har hisse mein dono taraf (bidirectional) pahunchata hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌳 तंत्रिका ऊतक और न्यूरॉन</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">विद्युत रासायनिक संदेशवाहक</h3><p>तंत्रिका ऊतक की इकाई <strong>न्यूरॉन (Neuron)</strong> है जिसमें कोशिका काय (Cyton), द्रुमाक्ष्य (Dendrites) और तंत्रिकाक्ष (Axon) होते हैं। यह 100 m/s की गति से विद्युत आवेग संचालित करता है।</p></div>""",
    [
        make_page_marker('72', '6.2.2 Complex Permanent Tissue'),
        make_theorem_box('Xylem vs Phloem Comparison:', '• <strong>Xylem:</strong> Transports water and minerals upwards from roots. Components: Tracheids, vessels, xylem parenchyma, xylem fibres. Most cells are DEAD at maturity.<br>• <strong>Phloem:</strong> Transports synthesized food (sucrose) bidirectionally. Components: Sieve tubes, companion cells, phloem parenchyma, phloem fibres. Most cells are LIVING.'),
        make_summary_box([
            'Tissue is a cluster of cells with similar structure and coordinated function.',
            'Blood is a fluid connective tissue with RBCs, WBCs, platelets, and plasma.'
        ])
    ],
    """# Tissue Classification System
tissues = {
    "Xylem": {"type": "Plant Complex", "conducts": "Water & Minerals", "direction": "Unidirectional (Up)"},
    "Phloem": {"type": "Plant Complex", "conducts": "Food (Sucrose)", "direction": "Bidirectional (All parts)"},
    "Blood": {"type": "Animal Connective", "conducts": "Oxygen, Nutrients, Hormones", "direction": "Circulatory Loop"},
    "Neuron": {"type": "Animal Nervous", "conducts": "Electrical Impulses", "direction": "Dendrite -> Axon"}
}

for name, info in tissues.items():
    print(f"Tissue: {name:<8} | Type: {info['type']:<18} | Transports: {info['conducts']} ({info['direction']})")
""",
    "Which plant vascular tissue is responsible for transporting synthesized food from leaves to other parts?",
    "Phloem",
    "Xylem",
    "A",
    "Correct! Phloem translocates food prepared in the leaves to storage organs and growing tips.",
    "Incorrect. Xylem transports water and minerals from the roots."
)
''')

        # 8. Force and Laws of Motion
        f.write(r'''
add_c9(
    'c9_s_08', 'science', 'Ch 08', 'Force and Laws of Motion', 'बल तथा गति के नियम', 'iesc108', 'Pages 114 – 133', 12,
    'Newton’s three laws govern every interaction in the universe: Inertia, F = dp/dt = ma, and Action-Reaction!',
    'Newton ke 3 niyam: 1. Inertia (ruka hua ruka rahega), 2. F = ma (force = mass x acceleration), 3. Har action ka equal aur opposite reaction hota hai!',
    'न्यूटन के गति के तीन नियम: पहला नियम (जड़त्व का नियम), दूसरा नियम (F = ma) तथा तीसरा नियम (क्रिया-प्रतिक्रिया नियम)। संवेग संरक्षण का नियम।',
    'Balanced and unbalanced forces, first law of motion, inertia and mass, second law of motion, momentum, third law of motion, conservation of momentum.',
    'ch08_force_and_laws_of_motion.html', ['Newtons Laws', 'Inertia', 'Momentum', 'Pyodide'], 120,
    [{'page_num': '114'}, {'page_num': '119'}, {'page_num': '125'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🚀 Isaac Newton & The Recoil of Cannons</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Action and Reaction: Why Rockets Work in Vacuum</h3><p>How does a rocket accelerate in deep outer space where there is no air to push against? Newton's Third Law provides the answer: <em>For every action, there is an equal and opposite reaction!</em> The rocket engines push burning gas out the back at 4,000 m/s (Action), and that expelled gas pushes the rocket forward with identical force (Reaction)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🚀 Bus Ka Jhatka Aur Inertia</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Achanak Break Lagane Se Aage Kyon Girte Ho?</h3><p>Jab bus achanak break lagati hai, toh tumhare pair bus ke floor ke sath ruk jaate hain par tumhara sharir <strong>Inertia of Motion</strong> ke karan aage badhta rehta hai! Isi liye seatbelt pehenna zaroori hota hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🚀 न्यूटन का द्वितीय नियम</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">F = ma और संवेग (Momentum)</h3><p>किसी वस्तु के संवेग परिवर्तन की दर उस पर लगाए गए असंतुलित बल के समानुपाती होती है: \(F = \\frac{dp}{dt} = m \\cdot a\)। क्रिकेट खिलाड़ी गेंद पकड़ते समय हाथ पीछे खींचता है ताकि समय (\(t\)) बढ़े और बल (\(F\)) कम लगे।</p></div>""",
    [
        make_page_marker('119', '8.4 Second Law of Motion'),
        make_theorem_box('Mathematical Formulation of Second Law:', 'The rate of change of momentum of an object is proportional to the applied unbalanced force in the direction of force.<br>$$p = mv, \\quad F \\propto \\frac{m(v - u)}{t} \\implies F = k \\cdot ma \\implies \\mathbf{F = ma}$$ (where \(k=1\) defines the SI unit of force: 1 Newton = 1 kg·m/s²).'),
        make_theorem_box('Law of Conservation of Momentum:', 'In an isolated system (no external unbalanced force), the total momentum of two colliding objects remains conserved:<br>$$m_1 u_1 + m_2 u_2 = m_1 v_1 + m_2 v_2$$'),
        make_summary_box([
            'Inertia is the natural tendency of an object to resist a change in its state of rest or motion.',
            'Action and reaction forces act on different bodies simultaneously.'
        ])
    ],
    """# Collision: Law of Conservation of Momentum
# Gun recoil example: Gun mass M, bullet mass m, bullet speed v -> recoil speed V
m_bullet = 0.02   # kg (20g)
v_bullet = 400.0  # m/s
M_gun = 4.0       # kg

# Total initial momentum = 0 -> M*V + m*v = 0 -> V = -(m*v)/M
V_recoil = -(m_bullet * v_bullet) / M_gun

print(f"Bullet mass: {m_bullet*1000} g, Muzzle velocity: {v_bullet} m/s")
print(f"Rifle mass: {M_gun} kg")
print(f"Recoil Velocity of Gun: {V_recoil:.2f} m/s (Negative indicates backwards recoil!)")
""",
    "Why does a cricket fielder pull his hands backwards while catching a fast cricket ball?",
    "To increase the time taken to stop the ball, thereby reducing the impact force on hands",
    "To increase the momentum of the ball",
    "A",
    "Correct! By increasing the time interval t, the rate of change of momentum (F = dp/dt) decreases, preventing injury.",
    "Incorrect. The fielder increases time to decrease the force."
    , True, '../../../labs/game_friction_force_c8.html'
)
''')

        # 10. Work and Energy
        f.write(r'''
add_c9(
    'c9_s_10', 'science', 'Ch 10', 'Work and Energy', 'कार्य तथा ऊर्जा', 'iesc110', 'Pages 146 – 159', 12,
    'Work is done only when force causes displacement: W = F·s! Energy can never be created or destroyed, only transformed between kinetic and potential.',
    'Science mein Work tabhi maana jata hai jab displacement ho: W = F x s! Kinetic Energy = 1/2 mv² aur Potential Energy = mgh. Total energy hamesha constant rehti hai.',
    'कार्य तथा ऊर्जा: कार्य = बल × विस्थापन (W = F·s)। गतिज ऊर्जा (\(E_k = \\frac{1}{2}mv^2\)) तथा स्थितिज ऊर्जा (\(E_p = mgh\))। ऊर्जा संरक्षण का नियम।',
    'Scientific conception of work, work done by constant force, kinetic energy, potential energy, law of conservation of energy, rate of doing work (power).',
    'ch10_work_and_energy.html', ['Work', 'Kinetic Energy', 'Potential Energy', 'Pyodide'], 120,
    [{'page_num': '146'}, {'page_num': '150'}, {'page_num': '154'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⚡ James Prescott Joule & The Mechanical Heat</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Holding a 50 kg Weight for an Hour is 'Zero Work' in Physics</h3><p>If you stand holding a 50 kg heavy suitcase for 2 hours, your arms will burn with exhaustion, but in physics you have done exactly <strong>ZERO Work</strong>! Why? Because Work requires displacement: \(W = F \\cdot s \\cos\\theta\). If displacement \(s = 0\), Work is zero! James Prescott Joule spent 40 years proving that work and heat are interchangeable forms of energy!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚡ Roller Coaster Ka Energy Exchange</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Potential Se Kinetic Ka Endless Jhula</h3><p>Roller coaster jab sabse upar pahunchta hai, toh uske paas maximum Potential Energy (\(mgh\)) hoti hai. Jaise hi wo neeche girta hai, wo sari energy Kinetic Energy (\(\\frac{1}{2}mv^2\)) mein badal jati hai! Total mechanical energy (\(mgh + \\frac{1}{2}mv^2\)) har point par barabar rehti hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚡ ऊर्जा संरक्षण का नियम</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">शक्ति (Power): कार्य करने की दर</h3><p>शक्ति = कार्य / समय (\(P = W/t\))। SI मात्रक वॉट (Watt, 1 W = 1 J/s) है। व्यावसायिक मात्रक किलोवॉट-घंटा (1 kWh = \(3.6 \\times 10^6\\text{ J}\)) होता है।</p></div>""",
    [
        make_page_marker('148', '10.1.3 Work Done by a Constant Force'),
        make_theorem_box('Formulas for Mechanical Energy:', '• Work Done: $$W = F \\cdot s$$ (1 Joule = 1 N · 1 m)<br>• Kinetic Energy: $$E_k = \\frac{1}{2}mv^2$$<br>• Gravitational Potential Energy: $$E_p = mgh$$<br>• Law of Conservation of Energy: Total mechanical energy $$E = E_k + E_p = \\text{constant}$$<br>• Power: $$P = \\frac{W}{t}$$, \\(1\\text{ kW} = 1000\\text{ W}\\), \\(1\\text{ kWh} = 3.6 \\times 10^6\\text{ J}\\).'),
        make_summary_box([
            'Work done on an object is product of force magnitude and displacement in direction of force.',
            'Energy exists in forms: potential, kinetic, thermal, chemical, electrical, nuclear.'
        ])
    ],
    """# Roller Coaster Free Fall Energy Conservation
mass = 500.0  # kg
g = 9.8       # m/s^2
height_initial = 40.0  # meters

total_pe = mass * g * height_initial
print(f"Roller Coaster Car: {mass} kg at height {height_initial} m")
print(f"Total Initial Mechanical Energy = mgh = {total_pe:.0f} Joules\n")

print("At different heights during descent:")
for h in [40.0, 30.0, 20.0, 10.0, 0.0]:
    pe = mass * g * h
    ke = total_pe - pe
    v = (2 * ke / mass)**0.5
    print(f"  Height = {h:4.1f} m | PE = {pe:7.0f} J | KE = {ke:7.0f} J | Speed = {v:5.1f} m/s ({v*3.6:5.1f} km/h)")
""",
    "If the speed of a moving car is doubled, by what factor does its kinetic energy increase?",
    "4 times (since KE is proportional to v²)",
    "2 times",
    "A",
    "Correct! Kinetic energy is (1/2)mv². Doubling velocity multiplies KE by 2² = 4.",
    "Incorrect. KE depends on the square of velocity, so doubling v quadruples energy."
)
''')

        # 11. Sound
        f.write(r'''
add_c9(
    'c9_s_11', 'science', 'Ch 11', 'Sound: Ripples in Air', 'ध्वनि', 'iesc111', 'Pages 160 – 178', 12,
    'Sound is a mechanical longitudinal wave requiring a material medium! Frequency determines pitch, amplitude determines loudness, and v = f·λ.',
    'Sound vacuum mein travel nahi kar sakti! Longitudinal waves mein compressions aur rarefactions bante hain. Speed of sound = Frequency x Wavelength.',
    'ध्वनि का संचरण: यांत्रिक अनुदैर्ध्य तरंगें (Longitudinal Waves)। संपीड़न (Compression) तथा विरलन (Rarefaction)। पराश्रव्य ध्वनि (Ultrasound) और सोनार (SONAR)।',
    'Production of sound, propagation of sound, sound needs a medium, longitudinal waves, characteristics of sound wave, reflection of sound, echo, reverberation, ultrasound, SONAR.',
    'ch11_sound.html', ['Sound Waves', 'Echo', 'Ultrasound', 'SONAR', 'Pyodide'], 120,
    [{'page_num': '160'}, {'page_num': '165'}, {'page_num': '173'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🔊 Robert Boyle & The Bell in the Vacuum Flask</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Outer Space Is Deathly Silent</h3><p>In 1660, Anglo-Irish scientist Robert Boyle placed an alarm clock inside a glass jar connected to a vacuum pump. As the air was sucked out, the ringing sound faded to complete silence, even though the hammer was still violently striking the bell! Because sound is a mechanical wave that ripples through colliding molecules, <strong>in a vacuum, nobody can hear you scream</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔊 Echo Aur Bats Ka SONAR</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Echo Sunne Ke Liye 17.2 Meters Kyon Chahiye?</h3><p>Hamara dimaag do aawaazon ke beech 0.1 second tak farak nahi kar pata. Agar hawa mein aawaaz ki speed 344 m/s hai, toh aane-jaane ka kul distance \(344 \\times 0.1 = 34.4\\text{ m}\) hona chahiye, yaani deewar kam se kam \(34.4 / 2 = 17.2\\text{ meters}\) door honi chahiye!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔊 पराश्रव्य ध्वनि (Ultrasound)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">सोनार (SONAR) कार्यप्रणाली</h3><p>SONAR (Sound Navigation And Ranging) में पराश्रव्य तरंगें समुद्र तल की गहराई मापने (\(2d = v \\times t\)) तथा पनडुब्बियों का पता लगाने के लिए प्रेषित की जाती हैं।</p></div>""",
    [
        make_page_marker('163', '11.2 Propagation of Sound'),
        make_theorem_box('Sound Wave Characteristics & Formula:', '• Speed of Sound relation: $$v = \\nu \\cdot \\lambda \\quad (\\text{Speed} = \\text{Frequency} \\times \\text{Wavelength})$$<br>• Minimum distance for distinct Echo: $$d = \\frac{v \\times t}{2} = \\frac{344 \\times 0.1}{2} = \\mathbf{17.2\\text{ m}}$$<br>• Human hearing range: 20 Hz to 20,000 Hz.<br>• Ultrasound: Frequency > 20 kHz (used in echocardiography, SONAR, kidney stone breakdown).'),
        make_summary_box([
            'Sound is produced due to vibration of different objects.',
            'Sound travels as longitudinal waves (compressions and rarefactions) through solids, liquids, and gases.',
            'Loudness depends on amplitude of vibration; pitch depends on frequency.'
        ])
    ],
    """# SONAR Depth Calculation
speed_sound_water = 1530.0  # m/s in seawater
echo_time = 3.6             # seconds for pulse to bounce back from sea floor

# Total distance = speed * time = 2 * depth
depth = (speed_sound_water * echo_time) / 2.0
print(f"SONAR Ultrasound Pulse in Seawater:")
print(f"  Speed of sound in seawater: {speed_sound_water} m/s")
print(f"  Time to receive echo: {echo_time} seconds")
print(f"  Ocean Depth = (v * t) / 2 = ({speed_sound_water} * {echo_time}) / 2 = {depth:.1f} meters")
""",
    "What is the minimum distance required between the source and obstacle to hear a distinct echo in air (at 22°C)?",
    "17.2 meters",
    "34.4 meters",
    "A",
    "Correct! Persistence of hearing is 0.1 s; total distance is 34.4 m, so one-way distance to reflector is 17.2 m.",
    "Incorrect. 34.4 m is the two-way round trip distance; the barrier must be at 17.2 m."
)
''')

        # 12. Improvement in Food Resources
        f.write(r'''
add_c9(
    'c9_s_12', 'science', 'Ch 12', 'Improvement in Food Resources', 'खाद्य संसाधनों में सुधार', 'iesc112', 'Pages 179 – 195', 12,
    'Crop variety improvement, sustainable nutrient management, and mixed farming double agricultural yield while safeguarding ecological balance!',
    'Green Revolution se anaj badha aur White Revolution se doodh! Intercropping aur crop rotation mitti ki urvarak shakti (fertility) banaye rakhte hain.',
    'खाद्य संसाधनों में सुधार: फसल उत्पादन प्रबंधन, संकरण (Hybridization), वृहत् एवं सूक्ष्म पोषक तत्व (Macronutrients & Micronutrients), तथा पशुपालन।',
    'Improvement in crop yields, crop variety improvement, crop production management (nutrients, manure, fertilizers, irrigation, cropping patterns), crop protection management, animal husbandry.',
    'ch12_food_resources.html', ['Agriculture', 'Nutrients', 'Crop Patterns', 'Animal Husbandry', 'Pyodide'], 100,
    [{'page_num': '179'}, {'page_num': '184'}, {'page_num': '190'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌾 Norman Borlaug & The Semi-Dwarf Wheat</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Green Revolution That Saved One Billion Lives</h3><p>In the 1960s, India faced catastrophic famines. Dr. M.S. Swaminathan and Norman Borlaug bred semi-dwarf, high-yielding wheat varieties that didn't bend over under heavy grain loads. Combined with fertilizers and modern irrigation, India's grain harvest tripled within a decade: the legendary <strong>Green Revolution</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌾 Mitti Ke Poshak Tatva</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Macro Aur Micro Nutrients Ka Balance</h3><p>Plants ko 16 nutrients chahiye hote hain: Hawa aur paani se C, H, O milta hai. Mitti se 6 <strong>Macro-nutrients</strong> (N, P, K, Ca, Mg, S) badi maatra mein aur 7 <strong>Micro-nutrients</strong> (Fe, Mn, B, Zn, Cu, Mo, Cl) thodi maatra mein chahiye hote hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌾 फसल चक्रण और मिश्रित खेती</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">फसल पैटर्न (Cropping Patterns)</h3><p>मिश्रित फसल (Mixed Cropping), अंतरा-फसलीकरण (Intercropping) तथा फसल चक्र (Crop Rotation) द्वारा भूमि की उर्वरता बनी रहती है और कीट-रोगों से सुरक्षा मिलती है।</p></div>""",
    [
        make_page_marker('182', '12.1.2 Crop Production Management'),
        make_theorem_box('Essential Plant Nutrients (16 Total):', '• <strong>From Air & Water:</strong> Carbon, Oxygen, Hydrogen.<br>• <strong>Macronutrients (6):</strong> Nitrogen (N), Phosphorus (P), Potassium (K), Calcium (Ca), Magnesium (Mg), Sulphur (S).<br>• <strong>Micronutrients (7):</strong> Iron (Fe), Manganese (Mn), Boron (B), Zinc (Zn), Copper (Cu), Molybdenum (Mo), Chlorine (Cl).'),
        make_summary_box([
            'Manure adds organic matter to soil and improves water holding capacity.',
            'Fertilizers provide specific nutrients (NPK) for rapid vegetative growth but overuse degrades soil ecology.',
            'Composite fish culture combines 5-6 fish species with different feeding habits in one pond.'
        ])
    ],
    """# Plant Nutrient Inventory
nutrients = {
    "Air & Water": ["Carbon", "Hydrogen", "Oxygen"],
    "Macronutrients (Soil)": ["Nitrogen", "Phosphorus", "Potassium", "Calcium", "Magnesium", "Sulphur"],
    "Micronutrients (Soil)": ["Iron", "Manganese", "Boron", "Zinc", "Copper", "Molybdenum", "Chlorine"]
}

total_count = sum(len(v) for v in nutrients.values())
print(f"Total Essential Plant Nutrients: {total_count}")
for source, items in nutrients.items():
    print(f"  {source} ({len(items)}): {', '.join(items)}")
""",
    "Which of the following is categorized as a plant macronutrient supplied by soil?",
    "Nitrogen (N)",
    "Zinc (Zn)",
    "A",
    "Correct! Nitrogen, along with phosphorus and potassium, is a primary macronutrient needed in large quantities.",
    "Incorrect. Zinc is a micronutrient required only in trace amounts."
)
''')


        # 4. Structure of the Atom
        f.write(r'''
add_c9(
    'c9_s_04', 'science', 'Ch 04', 'Structure of the Atom: Bohr Model', 'परमाणु की संरचना', 'iesc104', 'Pages 46 – 56', 12,
    'Bohr model locks electrons into discrete quantum shells (2n²)! Rutherford alpha-particle gold foil experiment revealed the tiny heavy positive nucleus.',
    'Rutherford ke alpha scattering experiment se nucleus mila, aur Neils Bohr ne bataya ki electrons discrete circular shells (K, L, M, N) mein ghoomte hain (2n² rule).',
    'परमाणु संरचना: रदरफोर्ड का स्वर्ण पत्र प्रयोग (नाभिक की खोज) और नील्स बोर का परमाणु मॉडल। ऊर्जा स्तर (K, L, M, N) और बोर-बरी नियम (अधिकतम 2n² इलेक्ट्रॉन)।',
    'Thomson model, Rutherford gold foil alpha scattering experiment, Bohr model of atom, valency, atomic number and mass number, isotopes.',
    'ch04_structure_of_atom.html', ['Atomic Structure', 'Bohr Model', 'Pyodide'], 150,
    [{'page_num': '46'}, {'page_num': '49'}, {'page_num': '52'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⚛️ Ernest Rutherford & The 15-Inch Shell at Tissue Paper</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Gold Foil Scattering Surprise</h3><p>In 1911, Ernest Rutherford shot heavy alpha particles at a gold foil only 1,000 atoms thick. Most passed straight through, but 1 in 12,000 bounced completely backwards! Rutherford gasped: <em>"It was as if you fired a 15-inch artillery shell at a piece of tissue paper and it came back and hit you!"</em> He concluded that almost all the atom is empty space, with all positive charge concentrated in a microscopic central <strong>Nucleus</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚛️ Rutherford Ka Gold Foil Experiment</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Tissue Paper Se Takra Kar Gola Wapas Aa Gaya!</h3><p>Rutherford ne sone ki patli panni par alpha particles barsaye. Zyadatar aar-paar nikal gaye kyonki parmanu andar se khali hai! Par kuch bilkul piche laut aaye jisse pata chala ki center mein ek bohot chhota aur bhari <strong>Nucleus</strong> hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚛️ बोर का परमाणु मॉडल</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">विविक्त कक्षाएँ (Discrete Orbits)</h3><p>नील्स बोर ने प्रस्तावित किया कि इलेक्ट्रॉन केवल कुछ निश्चित कक्षाओं में ही परिक्रमा कर सकते हैं, जिन्हें ऊर्जा स्तर कहते हैं। इनमें परिक्रमा करते समय इलेक्ट्रॉन ऊर्जा का विकिरण नहीं करते।</p></div>""",
    [
        make_page_marker('49', '4.2.3 Bohr’s Model of Atom'),
        make_theorem_box('Bohr-Bury Rules for Electron Distribution:', '1. The maximum number of electrons in a shell is given by \(2n^2\) (where \(n\) is shell number):<br>• K shell (\(n=1\)): \(2(1)^2 = 2\)<br>• L shell (\(n=2\)): \(2(2)^2 = 8\)<br>• M shell (\(n=3\)): \(2(3)^2 = 18\)<br>• N shell (\(n=4\)): \(2(4)^2 = 32\)<br>2. The outermost orbit can accommodate a maximum of 8 electrons.'),
        make_summary_box([
            'Protons and neutrons reside in the nucleus; electrons revolve in discrete shells.',
            'Atomic number (Z) = number of protons; Mass number (A) = protons + neutrons.',
            'Isotopes have same atomic number but different mass numbers (e.g. 1H, 2H, 3H).'
        ])
    ],
    """# Electron shell capacity calculator: 2n^2
print("Bohr-Bury Shell Maximum Electron Capacities (2n^2):")
shells = ['K', 'L', 'M', 'N', 'O']
for n, s in enumerate(shells, 1):
    capacity = 2 * (n**2)
    print(f"Shell {s} (n={n}) -> Maximum Capacity = 2*({n}^2) = {capacity:2d} electrons")
""",
    "According to the Bohr-Bury rule, what is the maximum number of electrons that can be accommodated in the M-shell (n = 3)?",
    "18 electrons (since 2n^2 = 2 * 3^2 = 18)",
    "8 electrons",
    "A",
    "Correct! For M shell n = 3, capacity = 2 * (3^2) = 18 electrons.",
    "Incorrect. The formula is 2n^2 = 2 * 9 = 18.",
    True, '../../../labs/3d_bohr_atom.html'
)
''')

        # 7. Motion
        f.write(r'''
add_c9(
    'c9_s_07', 'science', 'Ch 07', 'Motion: Kinematics Engine', 'गति', 'iesc107', 'Pages 80 – 98', 12,
    'Galileo’s three kinematics equations: v = u + at, s = ut + 1/2 at², v² - u² = 2as govern every moving vehicle, rocket, and runner!',
    'Motion ke teen sutra: v = u + at, s = ut + 1/2 at², aur v² - u² = 2as! Distance aur displacement ka farak samajhna kinematics ki pehli chabi hai.',
    'गति के तीन समीकरण: v = u + at, s = ut + 1/2 at², तथा v² - u² = 2as। दूरी और विस्थापन में अंतर तथा एकसमान वृत्तीय गति।',
    'Distance and displacement, speed and velocity, acceleration, graphical representation of motion, derivation of equations of motion.',
    'ch07_motion.html', ['Kinematics', 'Equations of Motion', 'Pyodide'], 120,
    [{'page_num': '80'}, {'page_num': '85'}, {'page_num': '90'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🚗 Galileo & The Leaning Tower Incline</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Birth of Constant Acceleration</h3><p>In 1604, Galileo Galilei rolled bronze balls down smooth wooden ramps with water clocks to measure fractions of a second. He noticed that the distance travelled grew not with time, but with the <strong>square of time</strong>: \(s \propto t^2\)! That produced the timeless kinematics formula: \(s = ut + rac{1}{2}at^2\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🚗 Gadi Ki Speed Aur Acceleration</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Brakes Lagane Se Kitni Door Ruko ge?</h3><p>Kinematics equations batati hain ki agar tumhari car 72 km/h (20 m/s) par chal rahi hai aur achanak brake lagao (\(a = -5 	ext{ m/s}^2\)), toh rukne mein kitni doori lagegi: \(v^2 - u^2 = 2as \implies s = 40	ext{ meters}\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🚗 गति के तीन समीकरण</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">वेग-समय ग्राफ से व्युत्पत्ति</h3><p>एकसमान त्वरण से गतिमान पिंड के लिए: \(v = u + at\), \(s = ut + rac{1}{2}at^2\) तथा \(v^2 = u^2 + 2as\)।</p></div>""",
    [
        make_page_marker('90', '7.5 Equations of Motion by Graphical Method'),
        make_theorem_box('The Three Kinematics Equations:', '1. 15965v = u + at15965 (Velocity-time relation)<br>2. 15965s = ut + rac{1}{2}at^215965 (Position-time relation)<br>3. 15965v^2 - u^2 = 2as15965 (Position-velocity relation)'),
        make_summary_box([
            'Distance is actual path length; displacement is shortest straight line from initial to final position.',
            'Acceleration is rate of change of velocity: \(a = (v - u) / t\).',
            'Uniform circular motion has constant speed but continuously changing velocity direction (centripetal acceleration).'
        ])
    ],
    """# Stopping distance calculation using v^2 - u^2 = 2as
u_kmh = 72.0
u_mps = u_kmh * (5 / 18)  # 20 m/s
v_final = 0.0
decel = -5.0  # m/s^2

# s = (v^2 - u^2) / (2a)
stopping_dist = (v_final**2 - u_mps**2) / (2 * decel)
t_stop = (v_final - u_mps) / decel

print(f"Initial Speed: {u_kmh} km/h ({u_mps:.1f} m/s)")
print(f"Deceleration: {decel} m/s^2")
print(f"Time to stop: {t_stop:.1f} seconds")
print(f"Minimum Stopping Distance: {stopping_dist:.1f} meters")
""",
    "A car accelerates uniformly from rest at 2 m/s^2 for 5 seconds. What distance does it cover?",
    "25 meters (since s = 0 + 1/2 * 2 * 5^2 = 25 m)",
    "10 meters",
    "A",
    "Correct! Using s = ut + 1/2 at^2 = 0 + 0.5 * 2 * 25 = 25 meters.",
    "Incorrect. s = ut + 1/2 at^2 = 25 m.",
    True, '../../../labs/game_parabola_artillery.html'
)
''')

        # 9. Gravitation
        f.write(r'''
add_c9(
    'c9_s_09', 'science', 'Ch 09', 'Gravitation & Free Fall', 'गुरुत्वाकर्षण', 'iesc109', 'Pages 117 – 138', 12,
    'Every object attracts every other object with F = G m1 m2 / d²! Archimedes principle explains why 50,000-ton steel ships float while small pebbles sink.',
    'Universal Law of Gravitation: F = G m1 m2 / r². Archimedes principle batata hai ki buoyant force hataye gaye paani ke wajan ke barabar hota hai, isiliye vishalkay jahaz tairte hain!',
    'गुरुत्वाकर्षण का सार्वत्रिक नियम: F = G (m₁m₂)/d²। मुक्त पतन और गुरुत्वीय त्वरण (g = 9.8 m/s²)। आर्किमिडीज का सिद्धांत और उत्प्लावकता।',
    'Universal Law of Gravitation, free fall, value of g, mass vs weight, thrust and pressure, Archimedes Principle, buoyancy.',
    'ch09_gravitation.html', ['Gravitation', 'Archimedes Principle', 'Pyodide'], 150,
    [{'page_num': '117'}, {'page_num': '122'}, {'page_num': '130'}, {'page_num': '135'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🍏 Isaac Newton & The Universal Gravitation Constant</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Cosmic Apple and the Moon</h3><p>In 1687, Isaac Newton published the <em>Principia</em>. He proved that the exact same invisible force that drops an apple to the grass in England keeps the Moon in orbit around the Earth: \(F = G rac{m_1 m_2}{d^2}\)! In 1798, Henry Cavendish built a sensitive torsion balance to measure \(G = 6.67 	imes 10^{-11} 	ext{ N}\cdot	ext{m}^2/	ext{kg}^2\), effectively 'weighing the Earth'!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍏 Newton Chacha Ka Universal Law</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Dharti Seb Ko Aur Chand Ko Ek Hi Formula Se Kheenchti Hai!</h3><p>Universe ka har particle har doosre particle ko mass ke product ke proportional aur distance ke square ke inversely proportional kheenchta hai: \(F = G rac{m_1 m_2}{d^2}\)! Aur Archimedes ka principle kehta hai jab kisi cheez ko paani mein dubaate hain, toh uspe upar ki taraf lagne wala buoyant force uske hataye gaye paani ke barabar hota hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍏 गुरुत्वाकर्षण और आर्किमिडीज सिद्धांत</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">सार्वत्रिक नियम और उत्प्लावन बल</h3><p>विश्व का प्रत्येक पिंड प्रत्येक अन्य पिंड को एक बल से आकर्षित करता है। आर्किमिडीज के सिद्धांत के अनुसार, जब कोई वस्तु किसी तरल में पूर्ण या आंशिक रूप से डुबोई जाती है, तो वह ऊपर की दिशा में एक बल का अनुभव करती है जो वस्तु द्वारा विस्थापित तरल के भार के बराबर होता है।</p></div>""",
    [
        make_page_marker('117', '9.1 Universal Law of Gravitation'),
        make_theorem_box('Universal Law of Gravitation Statement:', 'Every object in the universe attracts every other object with a force which is proportional to the product of their masses and inversely proportional to the square of the distance between them.<br>15965F = G rac{M \cdot m}{d^2}, \quad G = 6.673 	imes 10^{-11} 	ext{ N}\cdot	ext{m}^2/	ext{kg}^215965'),
        make_page_marker('122', '9.2 Free Fall and Acceleration Due to Gravity (g)'),
        make_theorem_box('Calculation of g on Earth’s Surface:', '15965g = rac{G \cdot M}{R^2} = rac{6.67 	imes 10^{-11} 	imes 6 	imes 10^{24}}{(6.4 	imes 10^6)^2} = 9.8 	ext{ m/s}^215965'),
        make_page_marker('135', '9.5 Archimedes’ Principle & Buoyancy'),
        make_theorem_box('Archimedes’ Principle:', 'When a body is immersed fully or partially in a fluid, it experiences an upward force (buoyant force) that is equal to the weight of the fluid displaced by it.'),
        make_summary_box([
            'Universal law of gravitation explains solar planetary orbits, tides due to moon, and falling apples.',
            'Mass is constant everywhere; weight (W = mg) varies with gravity.',
            'Relative density = Density of substance / Density of water (no units).'
        ])
    ],
    """import math

G = 6.674e-11
M_earth = 6.0e24     # kg
R_earth = 6.4e6      # meters
m_apple = 0.2        # kg (200g apple)

# Acceleration due to gravity
g = (G * M_earth) / (R_earth**2)
f_grav = m_apple * g

print(f"Universal Constant G: {G:.3e} N m^2/kg^2")
print(f"Earth's Mass: {M_earth:.1e} kg | Radius: {R_earth:.1e} m")
print(f"Computed g on Earth surface: {g:.2f} m/s^2 (Standard: 9.8 m/s^2)")
print(f"Weight of 200g apple (W = mg): {f_grav:.2f} Newtons")
""",
    "If the mass of the Earth is M and its radius is R, what is the acceleration due to gravity g on its surface?",
    "g = GM / R^2",
    "g = GM / R",
    "A",
    "Correct! From F = G M m / R^2 = m g, we get g = GM / R^2.",
    "Incorrect. g is inversely proportional to R^2, so g = GM / R^2.",
    True, '../../../labs/3d_solar_gravitation.html'
)
''')

        f.write(r'''
# ==============================================================================
# CLASS 9 SOCIAL SCIENCE (8 Chapters: iess301-303, iess101-102, iess401-402, iess201)
# ==============================================================================
''')

        # 1. French Revolution
        f.write(r'''
add_c9(
    'c9_ss_01', 'social', 'History 01', 'The French Revolution', 'फ्रांसीसी क्रांति', 'iess301', 'Pages 1 – 28', 5,
    'On 14 July 1789, Parisians stormed the Bastille prison, overthrowing feudal privilege and proclaiming Liberty, Equality, Fraternity!',
    '1789 mein France ke Third Estate (aam janta) ne raja Louis XVI ke tax aur feudal system ke khilaf baghawat karke Bastille ka kila tod diya!',
    '14 जुलाई 1789 को बास्तील के पतन से फ्रांसीसी क्रांति का प्रारंभ हुआ। स्वतंत्रता, समानता और बंधुत्व (Liberty, Equality, Fraternity) के आदर्शों ने आधुनिक लोकतंत्र की नींव रखी।',
    'French society in late 18th century, outbreak of revolution, constitutional monarchy, reign of terror, directory, abolition of slavery, rise of Napoleon.',
    'ch01_french_revolution.html', ['French Revolution', 'Bastille', 'Democracy', 'Pyodide'], 120,
    [{'page_num': '1'}, {'page_num': '8'}, {'page_num': '16'}, {'page_num': '22'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🏰 The Fall of the Bastille Fortress</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">14 July 1789: The Dawn of Modern Human Rights</h3><p>On the morning of 14 July 1789, thousands of armed citizens stormed the medieval fortress-prison of the Bastille in Paris. It wasn't about freeing prisoners (there were only 7 inmates); the Bastille was the hated symbol of absolute royal despotism! When King Louis XVI asked: <em>"Is it a revolt?"</em>, Duke de La Rochefoucauld answered: <em>"No, Sire, it is a Revolution!"</em></p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏰 Teen Estates Aur Tax Ka Bojh</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Ameer Tax-Free, Gareeb Pe Saara Bojh!</h3><p>France mein First Estate (Clergy/Padri) aur Second Estate (Nobility/Raja-Zamindar) koi tax nahi dete the. Saara tax (Tithe aur Taille) akela Third Estate (kisan, majdoor, vakil) bharta tha! Isi be-insafi ne kranti ki aag bhadkai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏰 मानव एवं नागरिक अधिकारों की घोषणा</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">स्वतंत्रता, समानता, बंधुत्व</h3><p>नेशनल असेंबली ने संविधान तैयार किया और कानून के समक्ष सबकी समानता घोषित की। रोबेस्पिएर का आतंक का राज (Reign of Terror) और अंततः 1804 में नेपोलियन बोनापार्ट का उदय हुआ।</p></div>""",
    [
        make_page_marker('4', '1.1 French Society During the Late Eighteenth Century'),
        make_theorem_box('The Three Estates of the Ancien Régime:', '• <strong>First Estate (Clergy):</strong> Owned 10% land, paid ZERO taxes, extracted church tithes.<br>• <strong>Second Estate (Nobility):</strong> Held 25% land and senior military/civil offices, paid ZERO taxes.<br>• <strong>Third Estate (Commoners):</strong> 97% of population (peasants, artisans, merchants, lawyers), bore the ENTIRE tax burden (Tithe to church + Taille to state).'),
        make_summary_box([
            'Tennis Court Oath (20 June 1789) drafted a constitution limiting monarchical powers.',
            'Declaration of the Rights of Man and Citizen established freedom of speech, equality before law.',
            'Abolition of feudalism and slavery marked turning points in global human rights.'
        ])
    ],
    """# Demographic and Tax Burden in 18th Century France
estates = {
    "1st Estate (Clergy)": {"pop_pct": 0.5, "land_pct": 10.0, "tax_pct": 0.0},
    "2nd Estate (Nobility)": {"pop_pct": 1.5, "land_pct": 25.0, "tax_pct": 0.0},
    "3rd Estate (Commoners)": {"pop_pct": 98.0, "land_pct": 65.0, "tax_pct": 100.0}
}

print(f"{'Estate':<24} | {'Population %':<12} | {'Land Owned %':<12} | {'Tax Burden %'}")
print("-" * 65)
for est, data in estates.items():
    print(f"{est:<24} | {data['pop_pct']:>10.1f}% | {data['land_pct']:>10.1f}% | {data['tax_pct']:>10.1f}%")
""",
    "Which estate in 18th century France bore the entire burden of state taxes (Taille)?",
    "The Third Estate (peasants, workers, and bourgeoisie)",
    "The Second Estate (Nobility)",
    "A",
    "Correct! The clergy and nobility enjoyed exemptions while the Third Estate paid all direct and indirect taxes.",
    "Incorrect. The nobility was completely exempt from paying taxes."
)
''')

        # 2. Russian Revolution
        f.write(r'''
add_c9(
    'c9_ss_02', 'social', 'History 02', 'Socialism in Europe & Russian Revolution', 'यूरोप में समाजवाद एवं रूसी क्रांति', 'iess302', 'Pages 29 – 52', 5,
    'In October 1917, Vladimir Lenin and the Bolsheviks seized power in Petrograd, establishing the world’s first socialist workers’ republic!',
    'Tsar Nicholas II ke shashan ke khilaf Lenin ke netritva mein Bolsheviks ne 1917 mein October Revolution kiya aur banks aur factories ko nationalise kiya.',
    '1917 की रूसी क्रांति: फरवरी क्रांति द्वारा ज़ार निकोलस द्वितीय का पतन और अक्टूबर क्रांति द्वारा व्लादिमीर लेनिन के नेतृत्व में बोल्शेविक सत्ता की स्थापना।',
    'Age of social change, liberals radicals and conservatives, industrial society, Russian empire in 1914, 1905 revolution, February revolution, October revolution, civil war, collectivization.',
    'ch02_russian_revolution.html', ['Russian Revolution', 'Bolsheviks', 'Socialism', 'Pyodide'], 120,
    [{'page_num': '29'}, {'page_num': '38'}, {'page_num': '45'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🚩 The Aurora Cruiser & The Winter Palace</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">October 1917: The Red October Shockwave</h3><p>On 24 October 1917, the cruiser <em>Aurora</em> fired a blank shot over the Neva River in Petrograd. At this prearranged signal, Bolshevik Red Guards stormed the Winter Palace and arrested the Provisional Government ministers. Led by Vladimir Lenin and Leon Trotsky, the Soviets seized power under the slogan: <strong>"Peace, Land, and Bread!"</strong></p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🚩 Lenin Ki April Theses</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Zameen Kisano Ko, Banks Sarkar Ko!</h3><p>April 1917 mein exile se laut kar Lenin ne teen badi maangein rakhi jise 'April Theses' kehte hain: World War I se turant bahaar niklo, zameen kisano ko baanto, aur saare banks ko nationalise karo!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🚩 स्टालिन का सामूहिकीकरण (Collectivization)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">कोलखोज़ (Kolkhoz) सामूहिक खेत</h3><p>अनाज की कमी दूर करने के लिए 1929 में स्टालिन ने कुलकों (Kulaks) के फार्म जब्त करके सामूहिक फार्म (कोलखोज़) अनिवार्य किए। रूस में नियोजित अर्थव्यवस्था (Five-Year Plans) की शुरुआत हुई।</p></div>""",
    [
        make_page_marker('36', '2.3 The 1905 Revolution & Bloody Sunday'),
        make_theorem_box('Chronology of Russian Revolution:', '• <strong>1905 Bloody Sunday:</strong> Workers led by Father Gapon fired upon at Winter Palace; creation of Duma.<br>• <strong>February 1917:</strong> Women textile workers strike; soldiers mutiny; Tsar Nicholas II abdicates.<br>• <strong>October 1917:</strong> Bolshevik insurrection takes power; land decree nationalizes private estates.<br>• <strong>1918–1920:</strong> Russian Civil War (Reds vs Whites and Greens).'),
        make_summary_box([
            'Socialists opposed private property and saw it as the root of all social ills.',
            'Lenin replaced private profit with five-year centralized economic planning (Gosplan).'
        ])
    ],
    """# Timeline of Russian Revolution (1905 - 1924)
events = [
    (1905, "Bloody Sunday massacre; Tsar concedes creation of elected Duma"),
    (1914, "Russia enters World War I against Germany and Austria-Hungary"),
    (1917, "February: Tsar Nicholas II abdicates; Provisional Government formed"),
    (1917, "October: Bolsheviks under Lenin storm Winter Palace and seize power"),
    (1918, "Treaty of Brest-Litovsk ends Russia's participation in WWI"),
    (1922, "Formation of the Soviet Union (USSR)")
]

for year, desc in events:
    print(f"[{year}] {desc}")
""",
    "What were the three key demands of Vladimir Lenin's 'April Theses' in 1917?",
    "War be ended, land transferred to peasants, and banks nationalised",
    "Expansion of the Russian empire and privatization of factories",
    "A",
    "Correct! Lenin's April Theses demanded ending the war, transferring land to the peasants, and nationalizing banks.",
    "Incorrect. Socialists opposed privatization and foreign territorial wars."
)
''')

        # 3. Nazism and the Rise of Hitler
        f.write(r'''
add_c9(
    'c9_ss_03', 'social', 'History 03', 'Nazism and the Rise of Hitler', 'नात्सीवाद और हिटलर का उदय', 'iess303', 'Pages 53 – 76', 5,
    'The humiliating Versailles Treaty and the 1929 Great Depression fueled Hitler’s propaganda, transforming democracy into totalitarian fascism.',
    'Versailles ki sandhi aur 1929 ke Great Depression ne Germany ko barbad kiya, jiska fayda utha kar Hitler ne 1933 mein Enabling Act se tanashahi (dictatorship) qayam ki.',
    'वाइमर गणराज्य (Weimar Republic) की विफलता और आर्थिक महामंदी। 1933 का विशेषाधिकार अधिनियम (Enabling Act)। द्वितीय विश्व युद्ध और होलोकॉस्ट (Holocaust)।',
    'Birth of Weimar Republic, effects of war, political radicalism, economic crises, Hitler’s rise to power, destruction of democracy, Nazi worldview, Holocaust.',
    'ch03_nazism_hitler.html', ['Nazism', 'World War II', 'Holocaust', 'Pyodide'], 120,
    [{'page_num': '53'}, {'page_num': '58'}, {'page_num': '68'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⚠️ The Wheelbarrow of Money</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Hyperinflation in Weimar Germany (1923)</h3><p>In 1923, Germany printed money recklessly to pay war reparations. The Mark collapsed so astronomically that a loaf of bread cost 200 billion Marks! Workers were paid wages twice a day and carried money in wheelbarrows before it lost value. This economic catastrophe destroyed the middle class and opened the gates for extreme fascist demagogues.</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚠️ Enabling Act Aur Democray Ka Khatma</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">3 March 1933: Dictatorship Ka Kanoon</h3><p>Hitler ne Reichstag fire ke baad 3 March 1933 ko Enabling Act pass karwaya. Is kanoon ne Parliament ko bypass karke Hitler ko saare powers de diye, sabhi political parties ban kar di, aur Germany ek brutal police state ban gaya.</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚠️ होलोकॉस्ट और नात्सी विचारधारा</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">मानवता के विरुद्ध अपराध</h3><p>नात्सी विचारधारा नस्लीय पदानुक्रम (Racial Hierarchy) पर आधारित थी। यातना शिविरों (Concentration Camps) में 60 लाख यहूदियों का नरसंहार आधुनिक इतिहास का सबसे वीभत्स अध्याय है।</p></div>""",
    [
        make_page_marker('54', '3.1 Birth of the Weimar Republic & Treaty of Versailles'),
        make_theorem_box('The Punitive Treaty of Versailles (1919):', 'Germany was forced to accept war guilt and severe penalties:<br>• Lost 13% of its European territory and 10% of its population.<br>• Lost 75% of its iron and 26% of its coal to France and Poland.<br>• Demilitarised Rhineland and forced to pay £6 billion in war reparations.'),
        make_summary_box([
            'Economic crisis of 1929: Industrial production dropped by 40% and 6 million Germans were unemployed.',
            'On 3 March 1933, the Enabling Act established Hitler as dictator.',
            'In September 1939, Germany invaded Poland, starting World War II.'
        ])
    ],
    """# German Mark Hyperinflation Table (1923)
bread_prices = [
    ("Jan 1923", 250),
    ("Jul 1923", 346000),
    ("Sep 1923", 1500000000),
    ("Nov 1923", 201000000000)
]

print("Price of a Loaf of Bread in Weimar Germany (1923):")
for date, price in bread_prices:
    print(f"  {date:<10}: {price:>15,d} Marks")
""",
    "Which legal act passed on 3 March 1933 established Hitler's absolute dictatorship in Germany?",
    "The Enabling Act",
    "The Treaty of Versailles",
    "A",
    "Correct! The Enabling Act allowed Hitler to sideline parliament and rule by dictatorial decree.",
    "Incorrect. The Treaty of Versailles was the 1919 peace treaty ending WWI."
)
''')

        # 4. India: Size and Location
        f.write(r'''
add_c9(
    'c9_ss_04', 'social', 'Geography 01', 'India: Size and Location', 'भारत: आकार और स्थिति', 'iess101', 'Pages 1 – 8', 6,
    "India occupies a strategic central hub in South Asia: latitudinal extent 8°4'N to 37°6'N with 82°30'E as the Standard Meridian (IST).",
    "India 7th largest country hai (3.28 million sq km). Arunachal Pradesh aur Gujarat ke local time mein 2 ghante ka farak hai, isiliye Mirzapur (82°30'E) se IST maana jata hai.",
    "भारत का आकार एवं स्थिति: उत्तरी गोलार्ध में स्थित। 8°4' उत्तर से 37°6' उत्तर अक्षांश तथा 68°7' पूर्व से 97°25' पूर्व देशांतर। 82°30' पूर्व देशांतर को भारत की मानक याम्योत्तर (IST) माना गया है।",
    'Location, size, India and the world, India’s neighbours, strategic importance of Indian Ocean.',
    'ch01_india_size_location.html', ['Geography', 'Standard Meridian', 'India Location', 'Pyodide'], 90,
    [{'page_num': '1'}, {'page_num': '4'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌏 Mirzapur & The Clock of 1.4 Billion People</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Does the Entire Nation Follow Mirzapur Time?</h3><p>Because Earth rotates \(360^\\circ\) in 24 hours, every \(1^\\circ\) of longitude equals 4 minutes of solar time. India stretches across nearly \(30^\\circ\) of longitude from Gujarat (\(68^\\circ 7'\\text{E}\)) to Arunachal Pradesh (\(97^\\circ 25'\\text{E}\)). That creates a <strong>2-hour time lag</strong>! If each state kept its own time, train schedules would collapse into chaos! We chose \(82^\\circ 30'\\text{E}\) passing through Mirzapur (UP) as our single Standard Meridian (IST = GMT + 5:30)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌏 2 Ghante Ka Time Gap!</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Suraj Arunachal Mein Pehle Kyon Ugta Hai?</h3><p>Arunachal mein suraj Gujarat se 2 ghante pehle nikal aata hai kyonki purva (East) mein Earth pehle ghoomti hai. Par dono jagah ki ghadiyan ek hi time dikhati hain kyonki poora desh 82°30'E ka Indian Standard Time (IST) follow karta hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌏 हिंद महासागर में केंद्रीय स्थिति</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">सामरिक महत्व</h3><p>भारत का कुल क्षेत्रफल 32.8 लाख वर्ग किमी है जो विश्व के कुल भौगोलिक क्षेत्रफल का 2.4% है। हिंद महासागर के शीर्ष पर स्थित होने से भारत को पश्चिमी एशिया, यूरोप और पूर्वी एशिया के समुद्री व्यापारिक मार्गों पर केंद्रीय लाभ मिलता है।</p></div>""",
    [
        make_page_marker('2', '1.1 Location and Size'),
        make_theorem_box('India Geographic Facts (Official NCERT Data):', '• <strong>Latitudinal Extent:</strong> 8°4\'N to 37°6\'N<br>• <strong>Longitudinal Extent:</strong> 68°7\'E to 97°25\'E<br>• <strong>Total Area:</strong> 3.28 million sq km (2.4% of total world area; 7th largest nation).<br>• <strong>Land Boundary:</strong> 15,200 km; <strong>Coastline:</strong> 7,516.6 km (including Andaman & Nicobar and Lakshadweep).<br>• <strong>Standard Meridian:</strong> 82°30\'E passing through Mirzapur (Uttar Pradesh).'),
        make_summary_box([
            "Tropic of Cancer (23°30'N) divides the country into almost two equal halves.",
            'Southernmost point of Indian Union (Indira Point) submerged under sea water during 2004 Tsunami.'
        ])
    ],
    """# Solar time difference calculation across longitudes
lon_diff = 97.416 - 68.116  # Arunachal to Gujarat ~ 29.3 degrees
minutes_per_degree = 4.0     # 24h * 60m / 360 deg = 4 min/deg

time_lag_minutes = lon_diff * minutes_per_degree
time_lag_hours = time_lag_minutes / 60.0

print(f"Longitudinal span: {lon_diff:.2f}°")
print(f"Time difference = {lon_diff:.2f}° * 4 min = {time_lag_minutes:.1f} minutes (~ {time_lag_hours:.1f} hours)")
print("Standard Meridian: 82.5°E -> IST is GMT + 5 hours 30 minutes")
""",
    "Through which city does the Standard Meridian of India (82°30'E) pass?",
    "Mirzapur (Uttar Pradesh)",
    "New Delhi",
    "A",
    "Correct! The 82°30'E meridian passing through Mirzapur in UP is taken as the Indian Standard Time for the whole country.",
    "Incorrect. It passes through Mirzapur in Uttar Pradesh."
)
''')

        # 5. Physical Features of India & Drainage
        f.write(r'''
add_c9(
    'c9_ss_05', 'social', 'Geography 02', 'Physical Features of India & Drainage', 'भारत का भौतिक स्वरूप एवं अपवाह', 'iess102', 'Pages 9 – 26', 6,
    'Tectonic collisions created the Himalayas, feeding the perennial Ganga-Brahmaputra river basins that sustain half a billion people.',
    'Himalayas Indo-Australian plate aur Eurasian plate ke takkar se bane young fold mountains hain! Ganga aur Indus perennial rivers hain jo baraf pighalne se behti hain.',
    'भारत के प्रमुख भू-आकृतिक विभाग: हिमालय पर्वत श्रृंखला, उत्तरी मैदान, प्रायद्वीपीय पठार, भारतीय मरुस्थल, तटीय मैदान तथा द्वीप समूह। अपवाह तंत्र (Drainage): हिमालयी नदियाँ और प्रायद्वीपीय नदियाँ।',
    'Plate tectonics, Himalayan mountains, Northern plains, Peninsular plateau, coastal plains, islands, Himalayan vs Peninsular drainage systems.',
    'ch02_physical_features_drainage.html', ['Himalayas', 'Plate Tectonics', 'Drainage', 'Pyodide'], 120,
    [{'page_num': '9'}, {'page_num': '15'}, {'page_num': '20'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🏔️ The Giant Continental Crash</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How India Smashed Into Asia and Raised the Clouds</h3><p>50 million years ago, the landmass of India was an island drifting northwards across the ancient Tethys Sea at 15 cm per year. When it slammed head-on into the massive Eurasian plate, the ancient seabed crumpled and folded upwards into the sky! Today, Mount Everest rises at 8,848.86 m—and is still growing taller by 4 mm every single year!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏔️ Himalayas Aur Ganga Ka Maidan</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Alluvial Soil Ka Bada Bhandaar</h3><p>Himalaya se aane wali teen badi nadiyaan—Indus, Ganga aur Brahmaputra—apne sath upjaau alluvium (mitti) laati hain jisse Northern Plains bane. Ye maidan duniya ke sabse ghani aabadi wale kshetron mein se ek hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏔️ हिमालयी बनाम प्रायद्वीपीय नदियाँ</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">सदा नीरा नदियाँ (Perennial Rivers)</h3><p>हिमालयी नदियाँ (सिंधु, गंगा, ब्रह्मपुत्र) बारहमासी होती हैं क्योंकि उन्हें वर्षा के साथ-साथ ग्लेशियर पिघलने से जल मिलता है। प्रायद्वीपीय नदियाँ (गोदावरी, कृष्णा, कावेरी) मानसूनी वर्षा पर निर्भर मौसमी होती हैं।</p></div>""",
    [
        make_page_marker('10', '2.1 Major Physiographic Divisions'),
        make_theorem_box('The 6 Physiographic Divisions of India:', '1. <strong>The Himalayan Mountains:</strong> Young fold mountains (Himadri, Himachal, Shiwalik).<br>2. <strong>The Northern Plains:</strong> Formed by interplay of Indus, Ganga, Brahmaputra and alluvium.<br>3. <strong>The Peninsular Plateau:</strong> Ancient crystalline rock; Central Highlands & Deccan Plateau.<br>4. <strong>The Indian Desert:</strong> Thar desert, barchans (crescent dunes), river Luni.<br>5. <strong>The Coastal Plains:</strong> Western Coast (Konkan, Malabar) & Eastern Coast (Coromandel).<br>6. <strong>The Islands:</strong> Lakshadweep (coral origin) & Andaman and Nicobar (volcanic origin).'),
        make_summary_box([
            'Himalayas act as climatic divide blocking cold Central Asian winds and trapping monsoon clouds.',
            'Sundarbans delta formed by Ganga and Brahmaputra is the world’s largest and fastest growing delta.'
        ])
    ],
    """# Himalayan Range Elevation Profiles
ranges = [
    ("Greater Himalayas (Himadri)", 6000, "Continuous granite core, perpetual snow, Mt. Everest"),
    ("Lesser Himalayas (Himachal)", 3700, "Highly compressed rocks, Pir Panjal, hill stations"),
    ("Outer Himalayas (Shiwaliks)", 1000, "Unconsolidated river sediments, Duns (Dehradun)")
]

print("Himalayan Longitudinal Subdivisions:")
for name, alt, desc in ranges:
    print(f"  {name:<28} | Avg Altitude: ~{alt}m | {desc}")
""",
    "Why are the Himalayan rivers referred to as 'perennial'?",
    "Because they have water throughout the year from both rain and melting mountain glaciers",
    "Because they dry up during the summer season",
    "A",
    "Correct! Himalayan rivers receive water from rain as well as melting snow from lofty mountains, flowing year-round.",
    "Incorrect. Perennial means flowing continuously year-round."
)
''')

        # 6. What is Democracy? Why Democracy?
        f.write(r'''
add_c9(
    'c9_ss_06', 'social', 'Pol Sci 01', 'What is Democracy? Why Democracy?', 'लोकतंत्र क्या? लोकतंत्र क्यों?', 'iess401', 'Pages 1 – 18', 5,
    'Democracy is a system of government in which rulers are elected by the people, with one person, one vote, one value under the rule of law!',
    'Loktantra sirf election karwana nahi hai: election free aur fair hone chahiye, jahan ruling party ke haarne ka barabar chance ho! Har citizen ka 1 vote aur uski barabar value ho.',
    'लोकतंत्र (Democracy): जनता का, जनता द्वारा, जनता के लिए शासन। मुख्य विशेषताएँ: निर्वाचित नेताओं द्वारा प्रमुख निर्णय, स्वतंत्र एवं निष्पक्ष चुनाव, एक व्यक्ति-एक वोट-एक मोल, तथा कानून का शासन।',
    'Definition of democracy, features of democracy, major decisions by elected leaders, free and fair electoral competition, one person one vote, arguments for and against democracy.',
    'ch01_what_is_democracy.html', ['Democracy', 'Elections', 'Rule of Law', 'Pyodide'], 100,
    [{'page_num': '1'}, {'page_num': '8'}, {'page_num': '14'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🗳️ The General's Referendum Trick</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Holding an Election Does Not Automatically Mean Democracy</h3><p>In 1999, General Pervez Musharraf led a military coup in Pakistan. In 2002, he held a national referendum that granted him a five-year extension as President. Pakistani human rights activists exposed that the referendum was based on widespread fraud and manipulation. A country where the final decision-making power rests with military officers rather than elected representatives is <strong>NOT a democracy</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🗳️ One Person, One Vote, One Value</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Vote Ka Mol Barabar Hona Chahiye!</h3><p>2015 se pehle Saudi Arabia mein mahilaon ko vote dene ka haq nahi tha. Fiji ke electoral system mein indigenous Fijian ke vote ki value Indian-Fijian ke vote se zyada thi! Asli loktantra mein har adult citizen ka ek vote hona chahiye aur har vote ki <strong>equal value</strong> honi chahiye!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🗳️ लोकतंत्र के पक्ष में तर्क</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">लोकतंत्र सर्वोत्तम शासन प्रणाली क्यों है?</h3><p>1. यह अधिक जवाबदेह (Accountable) सरकार है।<br>2. यह मतभेदों और टकरावों को शांतिपूर्ण ढंग से सुलझाने का तरीका प्रदान करता है।<br>3. यह नागरिकों की गरिमा बढ़ाता है।<br>4. यह अपनी गलतियों को सुधारने का अवसर देता है।</p></div>""",
    [
        make_page_marker('6', '1.2 Features of Democracy'),
        make_theorem_box('The 4 Core Features of Real Democracy:', '1. <strong>Major decisions by elected leaders:</strong> Final decision-making power must rest with those elected by the people.<br>2. <strong>Free and fair electoral competition:</strong> Elections must offer a real choice between political alternatives with a fair chance for the ruling party to lose.<br>3. <strong>One person, one vote, one value:</strong> Each adult citizen must have one vote and each vote must have equal value.<br>4. <strong>Rule of law and respect for rights:</strong> Democratic governments must rule within limits set by constitutional law and citizens’ rights.'),
        make_summary_box([
            'Democracy improves the quality of decision making through deliberation.',
            'Amartya Sen noted that no major famine has ever taken place in an independent democratic country with a free press.'
        ])
    ],
    """# Democratic Health Checker Simulator
def evaluate_democracy(features):
    score = sum(features.values())
    total = len(features)
    pct = (score / total) * 100
    return pct

sample_state = {
    "Elected leaders make final decisions": True,
    "Opposition has fair chance to win": True,
    "Universal adult suffrage (1 person = 1 vote)": True,
    "Independent judiciary protects fundamental rights": True,
    "Free press and media without censorship": True
}

print(f"Democracy Compliance Score: {evaluate_democracy(sample_state):.0f}% (Robust Democratic Standards)")
""",
    "In a true democracy, who must hold the final decision-making power?",
    "Representatives elected by the citizens",
    "Military commanders and unelected monarchs",
    "A",
    "Correct! A primary feature of democracy is that final authority rests with leaders elected by the people.",
    "Incorrect. Military rule contradicts fundamental democratic principles."
    , True, '../../../labs/game_federalism_scale.html'
)
''')

        # 7. Constitutional Design & Electoral Politics
        f.write(r'''
add_c9(
    'c9_ss_07', 'social', 'Pol Sci 02', 'Constitutional Design & Electoral Politics', 'संविधान निर्माण एवं चुनावी राजनीति', 'iess402', 'Pages 19 – 38', 5,
    'Dr. B.R. Ambedkar and the Constituent Assembly forged India’s living Constitution, guaranteeing Fundamental Rights and independent Election Commission oversight.',
    'South Africa mein Nelson Mandela ne Apartheid (rangbhed) ke baad reconciliation ka samvidhan banaya. India mein Dr. Ambedkar aur 299 members ne world ka sabse lamba written constitution banaya!',
    'संविधान निर्माण: दक्षिण अफ्रीका का रंगभेद-विरोधी संघर्ष और भारत की संविधान सभा। डॉ. बी.आर. आंबेडकर (प्रारूप समिति के अध्यक्ष)। स्वतंत्र निर्वाचन आयोग और आचार संहिता (Model Code of Conduct)।',
    'Democratic constitution in South Africa, why do we need a constitution, making of the Indian constitution, guiding values of constitution, why elections, electoral system in India, independent Election Commission.',
    'ch02_constitutional_design.html', ['Constitution', 'Dr Ambedkar', 'Elections', 'Pyodide'], 120,
    [{'page_num': '19'}, {'page_num': '26'}, {'page_num': '34'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📜 Nelson Mandela & Robben Island</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">From 27 Years in Prison to the Rainbow Constitution</h3><p>Nelson Mandela spent 27 years imprisoned in a tiny cell on Robben Island fighting racist white Apartheid. When freedom was won in 1994, instead of taking revenge, Mandela invited the white oppressors to sit together and write the most forward-looking constitution in modern history! A constitution is not just paper; it is a treaty of mutual trust between communities!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📜 Dr. Ambedkar Aur Samvidhan Sabha</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">299 Desh-Bhakt Aur 3 Saal Ki Behes</h3><p>India ki Constituent Assembly mein 299 members the jinhone lagbhag 3 saal tak har clause par gahan behes ki. Drafting Committee ke chairman Dr. B.R. Ambedkar the. 26 January 1950 ko hamara Samvidhan laagu hua jisme Preamble hamara guiding soul hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📜 स्वतंत्र चुनाव आयोग (ECI)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">आदर्श आचार संहिता (Model Code of Conduct)</h3><p>भारत का चुनाव आयोग (Election Commission of India) न्यायपालिका जितना ही स्वतंत्र है। चुनाव की घोषणा से लेकर नतीजों तक यह स्वतंत्र रूप से निगरानी करता है तथा मंत्रियों को सरकारी संसाधनों के दुरुपयोग से रोकता है।</p></div>""",
    [
        make_page_marker('28', '2.3 Guiding Values of the Indian Constitution'),
        make_theorem_box('Preamble to the Constitution of India:', '<strong>WE, THE PEOPLE OF INDIA</strong>, having solemnly resolved to constitute India into a <strong>SOVEREIGN SOCIALIST SECULAR DEMOCRATIC REPUBLIC</strong> and to secure to all its citizens:<br>• <strong>JUSTICE</strong>, social, economic and political;<br>• <strong>LIBERTY</strong> of thought, expression, belief, faith and worship;<br>• <strong>EQUALITY</strong> of status and of opportunity;<br>• <strong>FRATERNITY</strong> assuring the dignity of the individual and the unity and integrity of the Nation.'),
        make_summary_box([
            'Universal adult suffrage gives every citizen aged 18 and above the right to vote.',
            'Reserved constituencies ensure representation for Scheduled Castes and Scheduled Tribes.',
            'Model Code of Conduct forbids bribery, intimidation, and appeals to caste or religion during campaigns.'
        ])
    ],
    """# Constitutional Drafting Stats
assembly_members = 299
drafting_days = 114  # Days spent deliberating draft clauses
adoption_date = "26 November 1949"
enactment_date = "26 January 1950 (Republic Day)"

print(f"Constituent Assembly Members: {assembly_members}")
print(f"Days of active deliberation: {drafting_days} days")
print(f"Constitution Adopted: {adoption_date}")
print(f"Constitution Came into Effect: {enactment_date}")
""",
    "Who served as the Chairman of the Drafting Committee of the Indian Constitution?",
    "Dr. B.R. Ambedkar",
    "Dr. Rajendra Prasad",
    "A",
    "Correct! Dr. Bhimrao Ramji Ambedkar chaired the Drafting Committee that formulated India's Constitution.",
    "Incorrect. Dr. Rajendra Prasad was President of the Constituent Assembly; Dr. Ambedkar chaired the Drafting Committee."
)
''')

        # 8. Village Palampur & People as Resource
        f.write(r'''
add_c9(
    'c9_ss_08', 'social', 'Economics 01', 'The Story of Village Palampur & People as Resource', 'पालमपुर गाँव की कहानी एवं संसाधन के रूप में लोग', 'iess201', 'Pages 1 – 16', 4,
    'Land, Labor, Physical Capital, and Human Capital drive production: investing in education and healthcare transforms human population into high-yield capital!',
    'Production ke 4 factors: Land (zameen), Labour (shram), Capital (paisa/machines), aur sabse zaroori Human Capital (padhai aur health jo sabko kaam par lagata hai)!',
    'उत्पादन के चार कारक: भूमि, श्रम, भौतिक पूँजी (स्थायी व कार्यशील), तथा मानव पूँजी। शिक्षा एवं स्वास्थ्य में निवेश से जनसंख्या परिसंपत्ति (Asset) बन जाती है, न कि दायित्व (Liability)।',
    'Organization of production, farming in Palampur, non-farm activities, economic activities by men and women, quality of population, education, health, unemployment.',
    'ch01_village_palampur.html', ['Factors of Production', 'Human Capital', 'Economics', 'Pyodide'], 100,
    [{'page_num': '1'}, {'page_num': '7'}, {'page_num': '12'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌾 The Tale of Sakal and Vilas</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Human Capital Beats All Natural Resources</h3><p>In the village of Semapur lived two friends: Sakal and Vilas. Sakal’s parents invested in his schooling and computer diploma; he became a software engineer, designed software that boosted firm profits, and earned a high salary. Vilas could not study due to arthritis and sold fish like his mother, earning meager income. Countries like Japan have virtually zero natural resources, yet they are wealthy because they heavily invested in <strong>Human Capital</strong> (education and health)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌾 Fixed Capital Vs Working Capital</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Kheti Mein Kis Tarah Ka Paisa Lagta Hai?</h3><p>Tractor, tube-well aur thresher saalon-saal chalte hain, isiliye ye <strong>Fixed Capital</strong> hain. Par beej (seeds), fertilizers aur majdoori dene ke liye jo cash chahiye hota hai, wo har fasal mein khatam ho jata hai, isiliye wo <strong>Working Capital</strong> hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌾 प्रच्छन्न बेरोजगारी (Disguised Unemployment)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">खेती में छिपी हुई बेरोजगारी</h3><p>एक खेत में 5 लोगों की जरूरत है पर पूरा परिवार (8 लोग) काम कर रहा है। यदि 3 लोगों को हटा भी दिया जाए, तो कुल उत्पादन पर कोई फर्क नहीं पड़ेगा। इसे <strong>प्रच्छन्न या छिपी हुई बेरोजगारी</strong> कहते हैं।</p></div>""",
    [
        make_page_marker('2', '1.1 Organisation of Production'),
        make_theorem_box('The 4 Factors of Production:', '1. <strong>Land:</strong> Fixed natural resource including water, forests, minerals.<br>2. <strong>Labour:</strong> People who will do the physical and mental work.<br>3. <strong>Physical Capital:</strong><br>• <em>Fixed Capital:</em> Tools, machines, buildings (reusable for many years).<br>• <em>Working Capital:</em> Raw materials and money in hand (consumed during production).<br>4. <strong>Human Capital:</strong> The knowledge and enterprise needed to put together land, labour, and physical capital to produce output.'),
        make_summary_box([
            'Human resource becomes human capital when investment is made in education, training, and healthcare.',
            'Seasonal and disguised unemployment are two prominent forms of rural Indian unemployment.'
        ])
    ],
    """# Factors of Production Cost Model
fixed_capital = 150000.0   # Tube-well and tractor amortization (annual)
working_capital = 45000.0  # Seeds, fertilizers, diesel, daily labor
yield_quintals = 80.0      # Wheat yield
market_price_per_q = 2600.0 # INR per quintal

gross_revenue = yield_quintals * market_price_per_q
net_profit = gross_revenue - (fixed_capital + working_capital)

print(f"Farm Revenue: {yield_quintals} quintals @ Rs {market_price_per_q}/q = Rs {gross_revenue:,.0f}")
print(f"Total Production Costs (Fixed + Working): Rs {fixed_capital + working_capital:,.0f}")
print(f"Net Farm Profit: Rs {net_profit:,.0f}")
""",
    "What type of unemployment occurs when more people are working on a farm than actually required, such that removing some does not reduce output?",
    "Disguised unemployment (Hidden unemployment)",
    "Frictional unemployment",
    "A",
    "Correct! Disguised unemployment happens when labor is redundant; marginal productivity of excess workers is zero.",
    "Incorrect. Frictional unemployment occurs during transitions between jobs."
)
''')

        f.write('''
print(f"Class 9 complete data successfully generated with {len(C9_DATA)} chapters.")
''')

    print(f"Generator created {OUT_FILE}")

if __name__ == '__main__':
    main()
