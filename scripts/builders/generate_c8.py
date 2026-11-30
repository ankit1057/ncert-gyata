#!/usr/bin/env python3
"""
Generator for Class 8 Complete Authentic Curriculum Data (34 Chapters)
Writes scripts/curriculum/data_c8.py with:
- 13 Math chapters (hemh101 to hemh113)
- 13 Science chapters (hesc101 to hesc113)
- 8 Social chapters (hess302, hess305, hess307, hess308, hess101, hess103, hess401, hess404)
"""

import os
import sys

OUT_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'curriculum', 'data_c8.py')

def build_c8():
    with open(OUT_FILE, 'w', encoding='utf-8') as f:
        f.write('''#!/usr/bin/env python3
"""
Class 8 Authentic NCERT Curriculum Data (34 Chapters)
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from curriculum_data_builder import (
    make_page_marker, make_theorem_box, make_activity_box,
    make_example_card, make_exercise_accordion, make_summary_box,
    build_ncert_official_html
)

C8_DATA = {}

def add_c8(cid, subj, num, title, title_hi, pdf_code, pdf_pages, total_ch, eli5_en, eli5_hinglish, eli5_hi, summary, fname, tags, xp, pages, story_en, story_hinglish, story_hi, blocks, code, quiz_q, opt_a, opt_b, correct, fb_good, fb_bad, has_lab=False, lab_url=""):
    C8_DATA[cid] = {
        'id': cid,
        'grade': 'class8',
        'gradeDisplay': 'Class 8',
        'subject': subj,
        'chapterNumber': num,
        'title': title,
        'title_hi': title_hi,
        'pdf_code': pdf_code,
        'pdf_pages': pdf_pages,
        'official_book_title': f"NCERT Class 8 {subj.capitalize()} (Official Textbook)",
        'total_chapters_in_book': total_ch,
        'eli5': eli5_en,
        'eli5_en': eli5_en,
        'eli5_hinglish': eli5_hinglish,
        'eli5_hi': eli5_hi,
        'summary': summary,
        'fname': fname,
        'path': f"modules/class8/{subj}/{fname}",
        'tags': tags,
        'xp': xp,
        'pages': pages,
        'has_lab': has_lab,
        'lab_url': lab_url,
        'story_en': story_en,
        'story_hinglish': story_hinglish,
        'story_hi': story_hi,
        'ncert_official': build_ncert_official_html('Class 8', subj, num, title, pdf_code, pdf_pages, blocks),
        'code': code,
        'quiz_q': quiz_q,
        'opt_a': opt_a,
        'opt_b': opt_b,
        'correct': correct,
        'fb_good': fb_good,
        'fb_bad': fb_bad
    }

# ==============================================================================
# CLASS 8 MATHEMATICS (13 Chapters: hemh101 - hemh113)
# ==============================================================================
''')

        # 1. Rational Numbers
        f.write(r'''
add_c8(
    'c8_m_01', 'math', 'Ch 01', 'Rational Numbers: Properties', 'परिमेय संख्याएँ', 'hemh101', 'Pages 1 – 20', 13,
    'Rational numbers p/q obey closure, commutativity, and associativity under addition and multiplication, with 0 as additive identity and 1 as multiplicative identity.',
    'p/q form wale numbers ko Rational Numbers kehte hain. 0 additive identity hai (kisi mein bhi 0 jodo wahi number milta hai) aur 1 multiplicative identity hai.',
    'परिमेय संख्याएँ: वे संख्याएँ जिन्हें p/q के रूप में व्यक्त किया जा सकता है (जहाँ p, q पूर्णांक हैं और q ≠ 0)। संवृत, क्रमविनिमेय तथा साहचर्य नियम।',
    'Properties of rational numbers, representation of rational numbers on the number line, rational numbers between two rational numbers.',
    'ch01_rational_numbers.html', ['Rational Numbers', 'Associative Property', 'Pyodide'], 100,
    [{'page_num': '1'}, {'page_num': '6'}, {'page_num': '14'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🍕 The Pizza Fraction Paradox</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Integers Were Not Enough</h3><p>If you have 6 whole pizzas and 3 hungry friends, each friend gets exactly 2 whole pizzas (\(6/3 = 2\)). But what if 4 friends want to share 1 single pizza? There is no integer between 0 and 1! Humanity had to invent fractions: \(1/4, 2/4, 3/4\). Any number written as \(p/q\) (with \(q \ne 0\)) is called a <strong>Rational Number</strong> (from the word <em>Ratio</em>)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍕 Pizza Ka Batwara</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Ratio Se Bana Rational Number</h3><p>Agar 1 pizza ko 4 logon mein baantna hai toh har ek ko 1/4 milega. Inhe Rational Number kehte hain. Additive Inverse kya hai? 5 ka additive inverse -5 hai kyonki dono milkar 0 banate hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍕 योज्य एवं गुणात्मक तत्समक</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">परिमेय संख्याओं के मौलिक गुण</h3><p>शून्य परिमेय संख्याओं के लिए <strong>योज्य तत्समक (Additive Identity)</strong> है तथा 1 <strong>गुणात्मक तत्समक (Multiplicative Identity)</strong> है। किसी परिमेय संख्या a/b का व्युत्क्रम b/a होता है।</p></div>""",
    [
        make_page_marker('2', '1.2 Properties of Rational Numbers'),
        make_theorem_box('Key Algebraic Properties:', '• <strong>Closure Property:</strong> Rational numbers are closed under addition, subtraction, and multiplication (e.g. \(a/b + c/d\) is always rational).<br>• <strong>Commutativity:</strong> \(a + b = b + a\) and \(a \times b = b \times a\).<br>• <strong>Distributivity:</strong> \(a(b + c) = ab + ac\).<br>• <strong>Multiplicative Inverse (Reciprocal):</strong> \(a/b \times b/a = 1\) (Zero has NO reciprocal).'),
        make_summary_box([
            'Between any two given rational numbers there are infinitely many rational numbers.',
            'Rational numbers can be represented as points on the real number line.'
        ])
    ],
    """# Finding rational numbers between two fractions
a = 1 / 3
b = 1 / 2

# Mean method: (a + b) / 2
mid1 = (a + b) / 2
mid2 = (a + mid1) / 2
mid3 = (mid1 + b) / 2

print(f"Interval: [1/3 ({a:.4f}), 1/2 ({b:.4f})]")
print(f"Rational points in between:")
print(f"  Midpoint 1: {mid1:.4f} (5/12)")
print(f"  Midpoint 2: {mid2:.4f} (9/24)")
print(f"  Midpoint 3: {mid3:.4f} (11/24)")
""",
    "What is the multiplicative inverse (reciprocal) of -5/8?",
    "-8/5",
    "5/8",
    "A",
    "Correct! The product of (-5/8) and (-8/5) is 1, making -8/5 the reciprocal.",
    "Incorrect. The sign remains unchanged in reciprocals; only numerator and denominator swap."
    , True, '../../../labs/game_number_line_c6.html'
)
''')

        # 2. Linear Equations in One Variable
        f.write(r'''
add_c8(
    'c8_m_02', 'math', 'Ch 02', 'Linear Equations in One Variable', 'एक चर वाले रैखिक समीकरण', 'hemh102', 'Pages 21 – 36', 13,
    'Balancing the mathematical scale: solving linear equations with variables on both sides using transposition and inverse operations.',
    'Taraju ke dono paldon ki tarah equation balance rehti hai! Jo operation left side mein karo, wahi right side mein bhi karna hota hai.',
    'एक चर वाले रैखिक समीकरण: समीकरण में दोनों पक्षों का मान बराबर होता है। पक्षांतरण (Transposition) विधि से अज्ञात चर x का मान ज्ञात करना।',
    'Solving equations having linear expressions on one side and numbers on other, some applications, solving equations having variables on both sides.',
    'ch02_linear_equations_one_var.html', ['Linear Equations', 'Transposition', 'Balance Scale', 'Pyodide'], 100,
    [{'page_num': '21'}, {'page_num': '27'}, {'page_num': '33'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ The Grocer's Brass Balance Scale</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Keep the Needle Centered!</h3><p>An algebraic equation is an exact balance scale. If you have 3 unknown bags of flour plus 5 kg on the left pan, and 20 kg on the right pan (\(3x + 5 = 20\)), how do you find the weight of one bag? Remove 5 kg from BOTH sides: \(3x = 15\). Then divide both sides by 3: \(x = 5\\text{ kg}\)! The needle never tilted!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ Taraju Ka Niyam</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Plus Udhar Jaakar Minus Ban Jata Hai</h3><p>Transposition ka sidha funda hai: agar equal sign ke left mein koi number '+' hai, toh right mein jaakar '-' ban jayega. Multiply divide ban jata hai, aur equation solve ho jati hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ दोनों पक्षों में चर वाले समीकरण</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">2x - 3 = x + 2 का हल</h3><p>समीकरण हल करते समय चरों को बाईं ओर तथा अचरों (संख्याओं) को दाईं ओर पक्षांतरित किया जाता है: \(2x - x = 2 + 3 \\implies x = 5\)।</p></div>""",
    [
        make_page_marker('23', '2.2 Solving Equations with Variables on Both Sides'),
        make_theorem_box('Transposition Rules:', '• Adding/subtracting the same quantity on both sides maintains equality.<br>• Multiplying/dividing both sides by the same non-zero quantity maintains equality.<br>• When a term moves across the \'=\' sign, its sign reverses: \(+ \\leftrightarrow -, \\quad \\times \\leftrightarrow \\div\).'),
        make_example_card('NCERT Solved Example 5 (Page 24)', 'Solve the equation: \(5x + 9 = 5 + 3x\).', 'Step 1: Transpose \(3x\) to LHS: \(5x - 3x + 9 = 5 \\implies 2x + 9 = 5\).<br>Step 2: Transpose 9 to RHS: \(2x = 5 - 9 \\implies 2x = -4\).<br>Step 3: Divide by 2: \(x = \\frac{-4}{2} = \\mathbf{-2}\).<br>Check: LHS = \(5(-2) + 9 = -1\); RHS = \(5 + 3(-2) = -1\). Verified!'),
        make_summary_box([
            'An algebraic equation is an equality involving variables.',
            'A linear equation in one variable has a unique solution.'
        ])
    ],
    """# Linear Equation Solver: a*x + b = c*x + d
def solve_linear(a, b, c, d):
    # (a - c)*x = (d - b)
    if a == c:
        return "No unique solution"
    x = (d - b) / (a - c)
    return x

# Example: 5x + 9 = 3x + 5
x_sol = solve_linear(5, 9, 3, 5)
print(f"Solving: 5x + 9 = 3x + 5")
print(f"Solution x = {x_sol:.1f}")
""",
    "What is the solution of the linear equation 2x - 3 = 7?",
    "x = 5 (2x = 10 -> x = 5)",
    "x = 2",
    "A",
    "Correct! Adding 3 to both sides gives 2x = 10, so x = 5.",
    "Incorrect. 2x - 3 = 7 implies 2x = 10, x = 5."
)
''')

        # 3. Understanding Quadrilaterals
        f.write(r'''
add_c8(
    'c8_m_03', 'math', 'Ch 03', 'Understanding Quadrilaterals', 'चतुर्भुजों को समझना', 'hemh103', 'Pages 37 – 56', 13,
    'Sum of exterior angles of ANY polygon is always 360°! Parallelograms, rhombuses, rectangles, and squares reveal symmetrical geometry.',
    'Kisi bhi polygon ke sabhi exterior angles ka sum hamesha 360° hota hai chahe 3 side ho ya 100 side! Parallelogram ke opposite sides aur angles barabar hote hain.',
    'बहुभुज (Polygons): उत्तल एवं अवतल बहुभुज। किसी भी n-भुजा वाले बहुभुज के अंतःकोणों का योग (n - 2) × 180° होता है तथा बाह्य कोणों का योग सदैव 360° होता है।',
    'Polygons, classification of polygons, angle sum property, exterior angles of a polygon, kinds of quadrilaterals (trapezium, kite, parallelogram).',
    'ch03_understanding_quadrilaterals.html', ['Polygons', 'Exterior Angles', 'Parallelogram', 'Pyodide'], 100,
    [{'page_num': '37'}, {'page_num': '43'}, {'page_num': '50'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🔷 The 360° Full Turn of Any Polygon</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Ants Always Walk Exactly 360° Around Closed Shapes</h3><p>Imagine an ant walking along the perimeter of any closed polygon (triangle, pentagon, or a 100-sided shape). At each corner vertex, the ant turns through the <strong>exterior angle</strong>. By the time it finishes the entire loop and faces its starting direction, it has made exactly <strong>ONE full 360° rotation</strong>! That is why the sum of exterior angles of EVERY convex polygon in the universe is ALWAYS \(360^\\circ\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔷 360° Ka Poora Chakkar</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Exterior Angle Ka Magic Formula</h3><p>Agar kisi regular polygon mein n sides hain, toh uska har exterior angle \(360^\\circ / n\) hoga! Jaise regular hexagon (6 sides) ka exterior angle \(360/6 = 60^\\circ\) hota hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔷 समांतर चतुर्भुज के विशिष्ट गुण</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">आयत, समचतुर्भुज और वर्ग</h3><p>समचतुर्भुज (Rhombus) के विकर्ण परस्पर लंब समद्विभाजक (Perpendicular Bisectors) होते हैं। आयत (Rectangle) के विकर्ण बराबर लंबाई के होते हैं। वर्ग (Square) में दोनों गुण होते हैं।</p></div>""",
    [
        make_page_marker('41', '3.2 Sum of the Measures of Exterior Angles of a Polygon'),
        make_theorem_box('Polygon Angle Theorems:', '• Sum of interior angles of an \(n\)-sided polygon: $$\\text{Sum} = (n - 2) \\times 180^\\circ$$<br>• Sum of exterior angles of ANY convex polygon: $$\\mathbf{\\text{Sum} = 360^\\circ}$$<br>• For a regular polygon with \(n\) sides: Each exterior angle = \(\\frac{360^\\circ}{n}\).'),
        make_summary_box([
            'Opposite sides and opposite angles of a parallelogram are equal.',
            'Diagonals of a rhombus bisect each other at right angles (90°).'
        ])
    ],
    """# Regular Polygon Angle Calculator
def polygon_angles(n):
    interior_sum = (n - 2) * 180
    interior_each = interior_sum / n
    exterior_each = 360.0 / n
    return interior_sum, interior_each, exterior_each

print(f"{'Sides (n)':<10} | {'Interior Sum':<14} | {'Each Interior':<14} | {'Each Exterior'}")
print("-" * 55)
for n in [3, 4, 5, 6, 8, 10, 12]:
    s, i, e = polygon_angles(n)
    print(f"{n:<10} | {s:>10}° | {i:>12.1f}° | {e:>11.1f}°")
""",
    "What is the measure of each exterior angle of a regular octagon (8 sides)?",
    "45° (since 360° / 8 = 45°)",
    "60°",
    "A",
    "Correct! Each exterior angle of a regular n-sided polygon is 360°/n = 360°/8 = 45°.",
    "Incorrect. 360° / 8 = 45°."
)
''')

        # 4. Data Handling
        f.write(r'''
add_c8(
    'c8_m_04', 'math', 'Ch 04', 'Data Handling: Histograms & Pie Charts', 'आँकड़ों का प्रबंधन', 'hemh104', 'Pages 57 – 78', 13,
    'Organizing data into frequency distributions, visual histograms, and 360° proportional circular pie charts.',
    'Pie chart mein har sector ka central angle uske percentage ke hisab se 360° mein se nikaala jata hai: Sector Angle = (Value / Total) x 360°!',
    'आँकड़ों का प्रबंधन: बारंबारता बंटन सारणी, आयतचित्र (Histogram), तथा वृत्त आलेख (Pie Chart)। केंद्रीय कोण = (घटक का मान / कुल मान) × 360°। प्रायिकता (Probability)।',
    'Organising data, grouping data, bars with a difference (histogram), circle graph or pie chart, chance and probability.',
    'ch04_data_handling.html', ['Data Handling', 'Pie Chart', 'Probability', 'Pyodide'], 100,
    [{'page_num': '57'}, {'page_num': '65'}, {'page_num': '72'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🥧 The 360° Pie of Life</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How to Slice Data into Degrees</h3><p>If you sleep 8 hours a day, study 6 hours, play 2 hours, and spend 8 hours in school, how do you present your day visually? A circle has \(360^\\circ\). Your 24-hour day maps to the circle: Sleep gets \(\\frac{8}{24} \\times 360^\\circ = 120^\\circ\)! That circular graph is called a <strong>Pie Chart</strong>.</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🥧 Central Angle Ka Formula</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Degrees Mein Convert Karna</h3><p>Pie chart banane ke liye har item ka hissa 360° se multiply kiya jata hai: Central Angle = (Item Value / Total) x 360°. Sabhi angles ka sum hamesha 360° aana chahiye!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🥧 प्रायिकता (Chance & Probability)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">संयोग और प्रायिकता</h3><p>एक सिक्के को उछालने पर चित (Head) या पट (Tail) आने की प्रायिकता 1/2 होती है। पासे (Dice) पर सम संख्या आने की अनुकूल परिणाम 3 (2, 4, 6) और कुल परिणाम 6 हैं, अतः प्रायिकता = 3/6 = 1/2।</p></div>""",
    [
        make_page_marker('65', '4.3 Circle Graph or Pie Chart'),
        make_theorem_box('Pie Chart Sector Angle Formula:', '$$\\text{Central Angle of Component} = \\left( \\frac{\\text{Value of Component}}{\\text{Total Value}} \\right) \\times 360^\\circ$$'),
        make_example_card('NCERT Solved Example 2 (Page 66)', 'On a particular day, the sales (in rupees) of different items of a baker\'s shop are: Ordinary bread ₹320, Fruit bread ₹80, Cakes ₹160, Biscuits ₹120, Others ₹40. Total = ₹720. Find central angles.', '• Ordinary bread: \(\\frac{320}{720} \\times 360^\\circ = \\mathbf{160^\\circ}\)<br>• Fruit bread: \(\\frac{80}{720} \\times 360^\\circ = \\mathbf{40^\\circ}\)<br>• Cakes: \(\\frac{160}{720} \\times 360^\\circ = \\mathbf{80^\\circ}\)<br>• Biscuits: \(\\frac{120}{720} \\times 360^\\circ = \\mathbf{60^\\circ}\)<br>• Others: \(\\frac{40}{720} \\times 360^\\circ = \\mathbf{20^\\circ}\)<br>Sum = \(160 + 40 + 80 + 60 + 20 = 360^\\circ\). Verified!'),
        make_summary_box([
            'Data represented using circle graphs is called a pie chart.',
            'Probability of an event P(E) = Number of favourable outcomes / Total outcomes.'
        ])
    ],
    """# Pie Chart Central Angle Generator
items = {
    "Ordinary Bread": 320,
    "Fruit Bread": 80,
    "Cakes & Pastries": 160,
    "Biscuits": 120,
    "Others": 40
}

total = sum(items.values())
print(f"Total Sales: Rs {total}\n{'Item':<20} | {'Sales (Rs)':<10} | {'Percentage':<10} | {'Central Angle'}")
print("-" * 55)
for name, val in items.items():
    pct = (val / total) * 100
    angle = (val / total) * 360
    print(f"{name:<20} | {val:>10} | {pct:>9.1f}% | {angle:>10.1f}°")
""",
    "If an item accounts for 25% of the total in a pie chart, what is its central angle?",
    "90° (since 25% of 360° = 90°)",
    "45°",
    "A",
    "Correct! Central angle = 0.25 * 360° = 90°.",
    "Incorrect. 25% of 360° is 90°."
)
''')

        # 5. Squares and Square Roots
        f.write(r'''
add_c8(
    'c8_m_05', 'math', 'Ch 05', 'Squares and Square Roots', 'वर्ग और वर्गमूल', 'hemh105', 'Pages 79 – 108', 13,
    'Pythagorean triplets (2m, m²-1, m²+1) and the long division method for finding square roots of large numbers and decimals.',
    'Perfect square numbers kabhi 2, 3, 7, 8 par khatam nahi hote! Long division method se bade se bade number ka square root nikal jata hai.',
    'वर्ग और वर्गमूल: पूर्ण वर्ग संख्याओं के गुणधर्म। पाइथागोरस त्रिक (2m, m²-1, m²+1)। अभाज्य गुणनखंडन तथा भाग विधि द्वारा वर्गमूल ज्ञात करना।',
    'Properties of square numbers, patterns in square numbers, finding square of a number, Pythagorean triplets, square roots by prime factorisation and long division.',
    'ch05_squares_and_square_roots.html', ['Square Roots', 'Pythagorean Triplets', 'Long Division', 'Pyodide'], 100,
    [{'page_num': '79'}, {'page_num': '89'}, {'page_num': '100'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🔢 The Rope Stretchers of Egypt</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Magic 3-4-5 Triangle</h3><p>Ancient Egyptian builders carried a rope knotted into 12 equal intervals. When pegged into a triangle with sides 3, 4, and 5 knots, it created a <strong>perfect 90° right angle</strong>! Why? Because \(3^2 + 4^2 = 9 + 16 = 25 = 5^2\)! Any three numbers satisfying \(a^2 + b^2 = c^2\) form a <strong>Pythagorean Triplet</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔢 Pythagorean Triplet Ka Formula</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">(2m, m²-1, m²+1)</h3><p>Kisi bhi even number se triplet banana ho toh 2m = number maan lo. Agar sabse chhota number 6 hai: 2m = 6 -> m = 3. Doosra number \(m^2 - 1 = 9 - 1 = 8\), aur teesra \(m^2 + 1 = 10\). Check karo: \(6^2 + 8^2 = 36 + 64 = 100 = 10^2\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔢 भाग विधि (Long Division Method)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">वर्गमूल ज्ञात करने की सबसे तेज विधि</h3><p>इकाई स्थान से दो-दो अंकों के युग्म (Pairs) बनाकर भाग विधि द्वारा बड़ी से बड़ी संख्याओं तथा दशमलव संख्याओं का यथार्थ वर्गमूल निकाला जा सकता है।</p></div>""",
    [
        make_page_marker('84', '5.2 Patterns in Square Numbers'),
        make_theorem_box('Square Properties & Pythagorean Triplets:', '• A number ending in 2, 3, 7, or 8 is <strong>never</strong> a perfect square.<br>• For any natural number \(m > 1\), $$(2m)^2 + (m^2 - 1)^2 = (m^2 + 1)^2$$ Hence, \((2m, m^2 - 1, m^2 + 1)\) is a <strong>Pythagorean triplet</strong>.'),
        make_summary_box([
            'If a natural number m can be expressed as n², then m is a square number.',
            'The square of an odd number is always odd; square of an even number is always even.'
        ])
    ],
    """# Pythagorean Triplet Generator: (2m, m^2 - 1, m^2 + 1)
print("Pythagorean Triplets for m = 2 to 7:")
for m in range(2, 8):
    a = 2 * m
    b = m**2 - 1
    c = m**2 + 1
    assert a**2 + b**2 == c**2
    print(f"  m = {m} -> ({a}, {b}, {c}) | Check: {a}^2 + {b}^2 = {a**2} + {b**2} = {c**2} = {c}^2")
""",
    "Which of the following forms a valid Pythagorean triplet?",
    "(6, 8, 10) since 6² + 8² = 36 + 64 = 100 = 10²",
    "(5, 7, 9)",
    "A",
    "Correct! 6² + 8² = 36 + 64 = 100 = 10², satisfying Pythagoras' theorem.",
    "Incorrect. 5² + 7² = 25 + 49 = 74 ≠ 81."
)
''')

        # 6. Cubes and Cube Roots
        f.write(r'''
add_c8(
    'c8_m_06', 'math', 'Ch 06', 'Cubes and Cube Roots', 'घन और घनमूल', 'hemh106', 'Pages 109 – 120', 13,
    'Hardy-Ramanujan numbers (1729 = 1³ + 12³ = 9³ + 10³) and finding cube roots using prime factorisation triplets.',
    'Ramanujan ka taxicab number 1729 do cubes ke sum se do alag tareeqon se banta hai! Cube root nikaalne ke liye 3-3 ke groups (triplets) banaye jaate hain.',
    'घन और घनमूल: हार्डी-रामानुजन संख्या (1729 = 1³ + 12³ = 9³ + 10³)। अभाज्य गुणनखंडन में समान गुणनखंडों के त्रिक (Triplets) बनाकर घनमूल (∛x) ज्ञात करना।',
    'Cubes, patterns in cubes, smallest multiple that is a perfect cube, cube roots, cube root through prime factorisation and estimation.',
    'ch06_cubes_and_cube_roots.html', ['Cubes', 'Cube Roots', 'Ramanujan Number', 'Pyodide'], 90,
    [{'page_num': '109'}, {'page_num': '113'}, {'page_num': '118'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🚕 The Taxicab Number 1729</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Ramanujan and Hardy's Hospital Visit</h3><p>In 1918, British mathematician G.H. Hardy took taxicab No. 1729 to visit Srinivasa Ramanujan in a London hospital. Hardy remarked: <em>"The number seemed rather dull."</em> Ramanujan instantly sat up: <em>"No, Hardy! It is a very interesting number! It is the smallest number expressible as the sum of two cubes in two different ways: \(1729 = 1^3 + 12^3 = 9^3 + 10^3\)!"</em></p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🚕 Ramanujan Ka 1729</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Do Cubes Ka Anokha Jod</h3><p>\(1^3 + 12^3 = 1 + 1728 = 1729\), aur \(9^3 + 10^3 = 729 + 1000 = 1729\)! Cube root mein hamesha teen-teen ke jode (triplets) banaye jaate hain: \(2 \times 2 \times 2 = 8 \implies \sqrt[3]{8} = 2\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🚕 अभाज्य गुणनखंडन से घनमूल</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">त्रिक (Triplets) विधि</h3><p>संख्या के अभाज्य गुणनखंड कीजिए। यदि प्रत्येक अभाज्य गुणनखंड तीन बार (त्रिक में) आता है, तो वह पूर्ण घन संख्या है। प्रत्येक त्रिक से एक गुणनखंड लेकर गुणा करने पर घनमूल प्राप्त होता है।</p></div>""",
    [
        make_page_marker('112', '6.2 Cube Roots'),
        make_theorem_box('Cube Properties:', '• A number \(n\) is a perfect cube if \(n = m^3\) for some integer \(m\).<br>• The symbol \(\\sqrt[3]{}\) denotes cube root.<br>• If in prime factorisation of a number, each factor appears in a group of three, the number is a perfect cube.'),
        make_summary_box([
            'Cubes of even natural numbers are even; cubes of odd natural numbers are odd.',
            'Hardy-Ramanujan numbers are expressible as sum of two cubes in two ways (e.g. 1729, 4104).'
        ])
    ],
    """# Hardy-Ramanujan Number 1729 Verification
cube1a = 1**3 + 12**3
cube1b = 9**3 + 10**3
print(f"1^3 + 12^3 = {1} + {12**3} = {cube1a}")
print(f"9^3 + 10^3 = {9**3} + {10**3} = {cube1b}")
assert cube1a == cube1b == 1729

# Finding cube root of 216
n = 216
cr = round(n**(1/3))
print(f"\nCube root of {n} = {cr} (since {cr}^3 = {cr**3})")
""",
    "What is the cube root of 512?",
    "8 (since 8³ = 8 × 8 × 8 = 512)",
    "6",
    "A",
    "Correct! 8 * 8 * 8 = 512, so the cube root of 512 is 8.",
    "Incorrect. 6³ = 216, while 8³ = 512."
)
''')

        # 7. Comparing Quantities
        f.write(r'''
add_c8(
    'c8_m_07', 'math', 'Ch 07', 'Comparing Quantities: Discounts, GST & CI', 'राशियों की तुलना', 'hemh107', 'Pages 121 – 140', 13,
    'Compound Interest grows exponentially: A = P(1 + r/n)^(nt)! Discount, sales tax, and Goods & Services Tax (GST) applied to real finance.',
    'Compound Interest par byaj par bhi byaj lagta hai: A = P(1 + R/100)^n! Simple interest linear hota hai par Compound interest rocket ki tarah badhta hai.',
    'राशियों की तुलना: बट्टा (Discount = Marked Price - Sale Price), वस्तु एवं सेवा कर (GST), तथा चक्रवृद्धि ब्याज (Compound Interest): A = P(1 + R/100)ⁿ, CI = A - P।',
    'Recalling ratios and percentages, finding discounts, profit and loss, tax/VAT/GST, compound interest, formula for compound interest.',
    'ch07_comparing_quantities.html', ['Compound Interest', 'Discounts', 'GST', 'Finance', 'Pyodide'], 110,
    [{'page_num': '121'}, {'page_num': '128'}, {'page_num': '135'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📈 The Eighth Wonder of the World</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Albert Einstein on Compound Interest</h3><p>Albert Einstein famously remarked: <em>"Compound interest is the eighth wonder of the world. He who understands it, earns it; he who doesn't, pays it!"</em> In Simple Interest, you only earn interest on your principal. In <strong>Compound Interest</strong>, your earned interest starts earning its OWN interest! Over 20 years, it turns small savings into an exponential fortune!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📈 Byaj Par Byaj Ka Magic</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Simple Interest Vs Compound Interest</h3><p>Agar ₹10,000 par 10% Simple Interest mile, toh har saal ₹1,000 milenge (3 saal mein ₹3,000). Par Compound Interest mein pehle saal ka ₹1,000 agle saal principal ban jata hai! 3 saal mein kul amount \(10000(1.1)^3 = ₹13,310\) ho jata hai (₹310 extra)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📈 चक्रवृद्धि ब्याज का सूत्र</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">A = P(1 + R/100)ⁿ</h3><p>मिश्रधन (Amount A) = मूलधन P × \((1 + R/100)^n\)। चक्रवृद्धि ब्याज \(CI = A - P\)। यदि ब्याज छमाही संयोजित हो, तो दर आधी (R/2) तथा समय दोगुना (2n) हो जाता है।</p></div>""",
    [
        make_page_marker('132', '7.4 What is Compound Interest?'),
        make_theorem_box('Commercial Mathematics Formulas:', '• <strong>Discount:</strong> $$\\text{Discount} = \\text{Marked Price} - \\text{Sale Price}, \\quad \\text{Discount }\\% = \\left(\\frac{\\text{Discount}}{\\text{MP}}\\right) \\times 100$$<br>• <strong>Compound Interest:</strong> $$A = P \\left(1 + \\frac{R}{100}\\right)^n, \\quad CI = A - P$$<br>• Compounded half-yearly: $$A = P \\left(1 + \\frac{R/2}{100}\\right)^{2n}$$'),
        make_summary_box([
            'Profit % and Loss % are always calculated on the Cost Price (CP).',
            'GST is added to the value of the bill before final payment.'
        ])
    ],
    """# Compound Interest vs Simple Interest Growth
P = 10000.0   # Principal INR
R = 10.0      # Annual interest rate %
years = 5

print(f"Principal: Rs {P:,.0f} | Rate: {R}% per annum\n{'Year':<6} | {'Simple Interest Total':<22} | {'Compound Interest Total'}")
print("-" * 55)
for t in range(1, years + 1):
    si_amount = P + (P * R * t) / 100.0
    ci_amount = P * ((1.0 + R / 100.0)**t)
    print(f"{t:<6} | Rs {si_amount:>16,.2f} | Rs {ci_amount:>18,.2f}")
""",
    "What is the compound interest on ₹10,000 for 2 years at 10% per annum compounded annually?",
    "₹2,100 (A = 10000 * 1.1² = 12,100 -> CI = 2,100)",
    "₹2,000",
    "A",
    "Correct! A = 10000 * (1.1)² = ₹12,100; CI = 12,100 - 10,000 = ₹2,100.",
    "Incorrect. ₹2,000 is simple interest; compound interest earns ₹100 extra."
)
''')

        # 8. Algebraic Expressions & Identities
        f.write(r'''
add_c8(
    'c8_m_08', 'math', 'Ch 08', 'Algebraic Expressions & Standard Identities', 'बीजीय व्यंजक एवं सर्वसमिकाएँ', 'hemh108', 'Pages 141 – 164', 13,
    'The standard algebraic identities: (a+b)² = a² + 2ab + b², (a-b)² = a² - 2ab + b², and (a+b)(a-b) = a² - b² solve arithmetic in seconds!',
    '(a+b)² = a² + 2ab + b² ko geometrically ek bade square ke 4 tukdon mein tod kar samjha ja sakta hai! Isse 105² jaise calculations bina multiplication ke ho jaate hain.',
    'बीजीय व्यंजक: पद, गुणनखंड और गुणांक। समान एवं असमान पद। मानक सर्वसमिकाएँ: (a+b)² = a² + 2ab + b², (a-b)² = a² - 2ab + b², तथा (a+b)(a-b) = a² - b²।',
    'What are expressions, terms factors and coefficients, monomials binomials and polynomials, addition and subtraction of algebraic expressions, multiplication, standard identities.',
    'ch08_algebraic_identities.html', ['Algebra', 'Identities', 'Polynomials', 'Pyodide'], 100,
    [{'page_num': '141'}, {'page_num': '150'}, {'page_num': '158'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📐 The Square of a Sum</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Geometric Proof of (a + b)²</h3><p>Draw a large square with side \((a + b)\). Its total area is \((a + b)^2\). Now draw two lines inside to split each side into \(a\) and \(b\). You get 4 clean rectangular tiles: one large square \(a^2\), one smaller square \(b^2\), and two identical rectangles of area \(ab\)! Put them together: <strong>\((a + b)^2 = a^2 + 2ab + b^2\)</strong>! Pure visual truth!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 105 Ka Square Bina Multiply Kiye</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Identities Ka Mental Math Magic</h3><p>\(105^2\) nikalna hai? Ise likho \((100 + 5)^2 = 100^2 + 2(100)(5) + 5^2 = 10000 + 1000 + 25 = 11,025\)! Bina pen uthaye 2 second mein answer!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 सर्वसमिका (Identity) की परिभाषा</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">समीकरण और सर्वसमिका में अंतर</h3><p>समीकरण चर के केवल कुछ विशिष्ट मानों के लिए सत्य होता है, जबकि <strong>सर्वसमिका (Identity)</strong> चर के प्रत्येक मान के लिए सत्य होती है।</p></div>""",
    [
        make_page_marker('155', '8.7 Standard Identities'),
        make_theorem_box('The Standard Algebraic Identities:', '1. $$(a + b)^2 = a^2 + 2ab + b^2$$<br>2. $$(a - b)^2 = a^2 - 2ab + b^2$$<br>3. $$(a + b)(a - b) = a^2 - b^2$$<br>4. $$(x + a)(x + b) = x^2 + (a + b)x + ab$$'),
        make_summary_box([
            'An identity is an equality which is true for all values of the variables.',
            'Like terms have the same algebraic factors and can be combined.'
        ])
    ],
    """# Computing 103 * 97 using (a + b)(a - b) = a^2 - b^2
# 103 = (100 + 3), 97 = (100 - 3)
a = 100
b = 3
result = a**2 - b**2
print(f"103 * 97 = (100 + 3)(100 - 3) = 100^2 - 3^2")
print(f"       = 10000 - 9 = {result}")
assert 103 * 97 == result
""",
    "Using the identity (a+b)(a-b) = a² - b², what is the value of 52 × 48?",
    "2496 (since 50² - 2² = 2500 - 4 = 2496)",
    "2504",
    "A",
    "Correct! (50 + 2)(50 - 2) = 50² - 2² = 2500 - 4 = 2496.",
    "Incorrect. 2500 - 4 = 2496."
)
''')

        # 9. Mensuration
        f.write(r'''
add_c8(
    'c8_m_09', 'math', 'Ch 09', 'Mensuration: 3D Area & Volume', 'क्षेत्रमिति', 'hemh109', 'Pages 165 – 192', 13,
    'Surface area and volume of trapeziums, general quadrilaterals, cuboids, cubes, and cylinders: V = πr²h.',
    'Trapezium ka area = 1/2 (sum of parallel sides) x height! Cylinder ka total surface area = 2πr(r + h) aur volume = πr²h.',
    'क्षेत्रमिति: समलंब (Trapezium) का क्षेत्रफल = ½(a + b)h। घनाभ (Cuboid), घन (Cube) तथा बेलन (Cylinder) का पृष्ठीय क्षेत्रफल और आयतन (V = πr²h)।',
    'Area of trapezium, area of general quadrilateral and polygon, solid shapes, surface area of cuboid cube and cylinder, volume of cuboid cube and cylinder.',
    'ch09_mensuration.html', ['Mensuration', 'Cylinder', 'Volume', 'Trapezium', 'Pyodide'], 110,
    [{'page_num': '165'}, {'page_num': '175'}, {'page_num': '185'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📦 The Unrolled Soda Can</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Curved Surface Area of Cylinder is 2πrh</h3><p>Take an aluminium soda can of radius \(r\) and height \(h\). Snip the curved metal sheet vertically and unroll it flat on your desk. What shape do you get? A clean rectangle! The height of the rectangle is \(h\), and its length is the perimeter of the circular base: \(2\\pi r\)! Therefore, Curved Surface Area = \\(\\text{Length} \\times \\text{Breadth} = 2\\pi r h\\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📦 Cylinder Ki Sheet</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Rectangle Se Banta Hai Cylinder!</h3><p>Ek rectangular kagaz ko roll karo toh cylinder banta hai. Curved surface area \(2\\pi r h\) hota hai, aur upar-neeche ke do circular dhakkan jod do toh Total Surface Area \(2\\pi r(r + h)\) ban jata hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📦 समलंब और बेलन के सूत्र</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">आयतन और धारिता (Capacity)</h3><p>बेलन का आयतन \(V = \\pi r^2 h\)। 1 लीटर = 1000 \(cm^3\) तथा 1 \(m^3\) = 1000 लीटर।</p></div>""",
    [
        make_page_marker('173', '9.3 Surface Area of Cuboid, Cube and Cylinder'),
        make_theorem_box('3D Mensuration Formulas:', '• <strong>Trapezium Area:</strong> $$\\frac{1}{2}(a + b)h$$ (where \(a, b\) are parallel sides).<br>• <strong>Cuboid:</strong> TSA = \(2(lb + bh + hl)\), Volume = \(l \\times b \\times h\).<br>• <strong>Cylinder:</strong> CSA = \(2\\pi rh\), TSA = \(2\\pi r(r + h)\), Volume = $$\\pi r^2 h$$.'),
        make_summary_box([
            'Capacity refers to the amount of liquid a container can hold (1 m³ = 1000 L).',
            'Volume is the measure of the space occupied by a 3-dimensional solid.'
        ])
    ],
    """import math

def cylinder_metrics(r, h):
    csa = 2 * math.pi * r * h
    tsa = 2 * math.pi * r * (r + h)
    vol = math.pi * (r**2) * h
    litres = vol / 1000.0  # if r, h in cm
    return csa, tsa, vol, litres

r, h = 7.0, 10.0  # cm
csa, tsa, vol, litres = cylinder_metrics(r, h)
print(f"Cylinder (radius={r} cm, height={h} cm):")
print(f"  Curved Surface Area = {csa:.2f} cm^2")
print(f"  Total Surface Area  = {tsa:.2f} cm^2")
print(f"  Volume              = {vol:.2f} cm^3 ({litres:.3f} Litres)")
""",
    "What is the curved surface area of a cylinder of base radius 7 cm and height 10 cm? (use π = 22/7)",
    "440 cm² (2 * 22/7 * 7 * 10 = 440)",
    "220 cm²",
    "A",
    "Correct! CSA = 2πrh = 2 * (22/7) * 7 * 10 = 440 cm².",
    "Incorrect. CSA is 2πrh = 440 cm²."
)
''')

        # 10. Exponents and Powers
        f.write(r'''
add_c8(
    'c8_m_10', 'math', 'Ch 10', 'Exponents and Powers: Negative Exponents', 'घातांक और घात', 'hemh110', 'Pages 193 – 208', 13,
    'Negative exponents represent multiplicative inverses: a^(-m) = 1/a^m! Scientific standard notation expresses microscopic atoms and vast galaxies.',
    'Negative power ka matlab hota hai reciprocal: 10^(-3) = 1/1000 = 0.001! Laws of exponents: a^m x a^n = a^(m+n), a^m / a^n = a^(m-n).',
    'घातांक और घात: ऋणात्मक घातांक a⁻ᵐ = 1/aᵐ। घातांकों के नियम: aᵐ × aⁿ = aᵐ⁺ⁿ, (aᵐ)ⁿ = aᵐⁿ। बहुत छोटी एवं बहुत बड़ी संख्याओं को मानक रूप (Standard Form) में व्यक्त करना।',
    'Powers with negative exponents, laws of exponents, use of exponents to express small numbers in standard form, comparing very large and very small numbers.',
    'ch10_exponents_and_powers.html', ['Exponents', 'Negative Powers', 'Scientific Notation', 'Pyodide'], 100,
    [{'page_num': '193'}, {'page_num': '198'}, {'page_num': '204'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🔬 The Microscopic Universe</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Negative Powers Measure the Size of Atoms</h3><p>The diameter of a red blood cell is 0.000007 meters. Writing six zeroes is tedious and error-prone. With negative powers of 10, each factor of 10 in the denominator flips to a negative exponent: \(\\frac{7}{10^6} = 7 \\times 10^{-6}\\text{ m}\)! Negative powers aren't negative numbers; they are <strong>microscopically small fractions</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔬 Ulta Ghataank (Negative Power)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">a^(-m) = 1 / a^m</h3><p>Negative power dekh kar ghabrao mat, iska matlab sirf reciprocal lena hai: \(2^{-3} = 1 / 2^3 = 1 / 8\)! Kisi bhi number ki power 0 ho toh answer hamesha 1 hota hai: \(a^0 = 1\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔬 घातांक के नियम</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">मानक रूप (Scientific Notation)</h3><p>संख्या को \(k \\times 10^n\) के रूप में लिखा जाता है जहाँ \(1 \\le k < 10\)। प्रकाश की चाल \(300,000,000\\text{ m/s} = 3.0 \\times 10^8\\text{ m/s}\)।</p></div>""",
    [
        make_page_marker('195', '10.2 Laws of Exponents'),
        make_theorem_box('Laws of Exponents for Any Non-Zero Integer a, b:', '1. $$a^m \\times a^n = a^{m+n}$$<br>2. $$\\frac{a^m}{a^n} = a^{m-n}$$<br>3. $$(a^m)^n = a^{mn}$$<br>4. $$a^m \\times b^m = (ab)^m$$<br>5. $$a^0 = 1, \\quad a^{-m} = \\frac{1}{a^m}$$'),
        make_summary_box([
            'Very large and very small numbers can be expressed in standard form using exponents.',
            'Negative exponent indicates reciprocal: (a/b)^(-m) = (b/a)^m.'
        ])
    ],
    """# Scientific Notation Demonstrator
measurements = [
    ("Speed of Light", 300000000.0, "m/s"),
    ("Red Blood Cell Size", 0.000007, "meters"),
    ("Distance to Sun", 149600000000.0, "meters"),
    ("Size of Plant Cell", 0.00001275, "meters")
]

for name, val, unit in measurements:
    sci = f"{val:.2e}"
    print(f"{name:<20}: {val:>18} {unit:<6} -> Standard: {sci} {unit}")
""",
    "What is the value of 2^(-3)?",
    "1/8 (since 1 / 2³ = 1/8)",
    "-8",
    "A",
    "Correct! A negative exponent means reciprocal: 2^(-3) = 1/(2^3) = 1/8.",
    "Incorrect. A negative exponent creates a fraction, not a negative integer."
)
''')

        # 11. Direct and Inverse Proportions
        f.write(r'''
add_c8(
    'c8_m_11', 'math', 'Ch 11', 'Direct and Inverse Proportions', 'सीधा और प्रतिलोम समानुपात', 'hemh111', 'Pages 209 – 224', 13,
    'Direct proportion maintains constant ratio x/y = k, while inverse proportion maintains constant product x·y = k.',
    'Speed badhane par time kam lagta hai (Inverse Proportion: x * y = constant)! Petrol badhane par distance badhta hai (Direct: x / y = constant).',
    'सीधा और प्रतिलोम समानुपात: सीधा समानुपात (x/y = k, एक के बढ़ने पर दूसरा उसी अनुपात में बढ़ता है)। प्रतिलोम समानुपात (x × y = k, एक के बढ़ने पर दूसरा घटता है)।',
    'Introduction, direct proportion, inverse proportion, real-life applications.',
    'ch11_direct_inverse_proportions.html', ['Proportions', 'Direct Proportion', 'Inverse Proportion', 'Pyodide'], 100,
    [{'page_num': '209'}, {'page_num': '214'}, {'page_num': '220'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🚗 The Road Trip Dilemma</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Speed vs Time: The Classic Inverse Inverse</h3><p>If you drive from Delhi to Agra (200 km) at 50 km/h, it takes 4 hours (\(50 \\times 4 = 200\)). If you step on the gas and drive at 100 km/h, the travel time cuts in half to 2 hours (\(100 \\times 2 = 200\))! Speed doubled, so time halved: their <strong>product remains constant</strong>! That is <strong>Inverse Proportion</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🚗 Direct Vs Inverse Ka Asli Farak</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Ratio Constant Hai Ya Product?</h3><p>Agar 5 pens ₹50 ke hain, toh 10 pens ₹100 ke honge (Dono badh rahe hain: \(x/y = 5/50 = 10/100 = 0.1\) -> <strong>Direct Proportion</strong>). Par agar 4 majdoor ek deewar 6 din mein banate hain, toh 8 majdoor 3 din mein hi bana denge (\(x \\times y = 24\) -> <strong>Inverse Proportion</strong>)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🚗 समानुपात के सूत्र</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">x₁ / y₁ = x₂ / y₂ एवं x₁y₁ = x₂y₂</h3><p>सीधे समानुपात में अनुपात अचर रहता है। प्रतिलोम समानुपात में दोनों राशियों का गुणनफल अचर रहता है।</p></div>""",
    [
        make_page_marker('211', '11.2 Direct Proportion'),
        make_theorem_box('Mathematical Relations:', '• <strong>Direct Proportion:</strong> $$\\frac{x_1}{y_1} = \\frac{x_2}{y_2} = k$$<br>• <strong>Inverse Proportion:</strong> $$x_1 \\cdot y_1 = x_2 \\cdot y_2 = k$$'),
        make_example_card('NCERT Solved Example 7 (Page 215)', 'A 14 m high electric pole casts a shadow of 10 m. Find the height of a tree that casts a shadow of 15 m under similar conditions.', 'Let tree height be \(x\). Height and shadow are directly proportional:<br>$$\\frac{14}{10} = \\frac{x}{15} \\implies x = \\frac{14 \\times 15}{10} = \\frac{210}{10} = \\mathbf{21\\text{ meters}}$$.'),
        make_summary_box([
            'Two quantities x and y are in direct proportion if an increase in x causes a proportional increase in y.',
            'In inverse proportion, an increase in x causes a proportional decrease in y.'
        ])
    ],
    """# Proportions Calculator
# Direct: 14m pole -> 10m shadow. Find tree for 15m shadow
h_pole = 14.0
s_pole = 10.0
s_tree = 15.0
h_tree = (h_pole / s_pole) * s_tree
print(f"Direct Proportion: Tree Height = {h_tree:.1f} meters")

# Inverse: 4 workers take 6 days. How many days for 8 workers?
w1, d1 = 4, 6
w2 = 8
d2 = (w1 * d1) / w2
print(f"Inverse Proportion: 8 workers will finish in {d2:.1f} days")
""",
    "If 4 workers can build a wall in 6 days, how many days will 8 workers take to build the same wall?",
    "3 days (since 4 * 6 = 8 * days -> days = 24 / 8 = 3)",
    "12 days",
    "A",
    "Correct! In inverse proportion, workers * days = constant = 24. For 8 workers, 24 / 8 = 3 days.",
    "Incorrect. Doubling workers halves the time required."
)
''')

        # 12. Factorisation
        f.write(r'''
add_c8(
    'c8_m_12', 'math', 'Ch 12', 'Factorisation', 'गुणनखंडन', 'hemh112', 'Pages 225 – 242', 13,
    'Deconstructing polynomials into irreducible factors using common terms, regrouping, standard identities, and splitting middle terms.',
    'Algebraic expressions ko unke building blocks (prime factors) mein todna hi Factorisation hai. Middle term split karke quadratic expressions factor hote hain.',
    'गुणनखंडन: सार्व गुणनखंड विधि, पदों के पुनर्समूहन (Regrouping) द्वारा गुणनखंडन, सर्वसमिकाओं के प्रयोग द्वारा गुणनखंडन, तथा बीजीय व्यंजकों का विभाजन।',
    'What is factorisation, method of common factors, factorisation by regrouping terms, factorisation using identities, division of algebraic expressions.',
    'ch12_factorisation.html', ['Factorisation', 'Splitting Middle Term', 'Algebra', 'Pyodide'], 100,
    [{'page_num': '225'}, {'page_num': '230'}, {'page_num': '238'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🧩 The LEGO Deconstruction</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Running Multiplication in Reverse</h3><p>When you multiply \((x + 2)(x + 3)\), you expand it into \(x^2 + 5x + 6\). <strong>Factorisation</strong> is the exact reverse detective work! Starting from \(x^2 + 5x + 6\), you find two numbers whose product is 6 and sum is 5 (2 and 3), packing it back into \((x + 2)(x + 3)\)! It is the foundational skill for all higher algebra!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧩 Middle Term Ko Split Karo</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Product Aur Sum Ka Puzzle</h3><p>Quadratic expression \(x^2 + bx + c\) ko factor karne ke liye do aise numbers dhundo jinka sum \(b\) ho aur product \(c\) ho. Jaise \(x^2 + 7x + 12\) mein 3 aur 4: sum 7 hai aur product 12, toh factors \((x + 3)(x + 4)\) honge!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧩 सर्वसमिकाओं द्वारा गुणनखंडन</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">a² - b² = (a - b)(a + b)</h3><p>दो वर्गों के अंतर का गुणनखंडन: \(4x^2 - 9 = (2x)^2 - (3)^2 = (2x - 3)(2x + 3)\)।</p></div>""",
    [
        make_page_marker('228', '12.2 Method of Common Factors & Identities'),
        make_theorem_box('Key Factorisation Techniques:', '1. <strong>Common Factor:</strong> \(2x + 4 = 2(x + 2)\).<br>2. <strong>Regrouping:</strong> \(2xy + 3 + 2y + 3x = (2xy + 2y) + (3x + 3) = 2y(x + 1) + 3(x + 1) = (x + 1)(2y + 3)\).<br>3. <strong>Difference of Squares:</strong> $$a^2 - b^2 = (a - b)(a + b)$$<br>4. <strong>Trinomial Splitting:</strong> $$x^2 + (a + b)x + ab = (x + a)(x + b)$$'),
        make_summary_box([
            'When we factorise an expression, we write it as a product of irreducible factors.',
            'Division of a polynomial by a monomial: divide each term individually.'
        ])
    ],
    """# Polynomial Factor Verification
# Factorising x^2 + 7x + 12 -> (x + 3)(x + 4)
for x in [-3, -4, 0, 2, 5]:
    expr = x**2 + 7*x + 12
    factored = (x + 3) * (x + 4)
    assert expr == factored
    print(f"When x = {x:2d} -> x^2 + 7x + 12 = {expr:3d} | (x+3)(x+4) = {factored:3d} (Match!)")
""",
    "What are the factors of x² - 16?",
    "(x - 4)(x + 4) using a² - b²",
    "(x - 8)(x + 2)",
    "A",
    "Correct! x² - 16 = x² - 4² = (x - 4)(x + 4) by difference of squares.",
    "Incorrect. Use the identity a² - b² = (a - b)(a + b)."
)
''')

        # 13. Introduction to Graphs
        f.write(r'''
add_c8(
    'c8_m_13', 'math', 'Ch 13', 'Introduction to Graphs: The Cartesian Grid', 'आलेखों से परिचय', 'hemh113', 'Pages 243 – 258', 13,
    'Reading and plotting continuous linear graphs on Cartesian coordinate axes, interpreting trends, distance-time graphs, and dependent variables.',
    'Line graph continuous data ki kahani batata hai! X-axis par independent variable (jaise Time) hota hai aur Y-axis par dependent variable (jaise Distance).',
    'आलेखों से परिचय: रेखा आलेख (Line Graph), रैखिक आलेख (Linear Graph)। कार्तीय निर्देशांक तल पर बिंदुओं (x, y) की स्थिति का निर्धारण एवं अनुप्रयोग।',
    'A bar graph, a pie graph, a histogram, a line graph, linear graphs, coordinates, some applications.',
    'ch13_introduction_to_graphs.html', ['Graphs', 'Cartesian Grid', 'Coordinates', 'Pyodide'], 100,
    [{'page_num': '243'}, {'page_num': '248'}, {'page_num': '254'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📈 The Heartbeat of Data</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Graphs Turn Blind Numbers into Stories</h3><p>Look at a hospital patient's fever chart. A raw column of temperatures (37°C, 38.5°C, 40°C, 37.2°C) is confusing. But plot it on a <strong>Line Graph</strong> over time, and a doctor can spot the exact hour the infection broke with a single glance! The horizontal axis is the <strong>Independent Variable</strong> (Time), and the vertical axis is the <strong>Dependent Variable</strong> (Temperature)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📈 Hospital Ka Fever Chart</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Slope Batati Hai Kitni Tezi Se Badal Raha Hai</h3><p>Graph par line jitni steep (khadi) hogi, badlaav utna hi tez hoga! Distance-Time graph ki slope seedhi gadi ki Speed batati hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📈 रैखिक आलेख (Linear Graph)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अविच्छिन्न रेखा आलेख</h3><p>एक रेखा आलेख जो एक पूर्ण अखंडित रेखा (Unbroken Line) होता है, उसे <strong>रैखिक आलेख</strong> कहते हैं।</p></div>""",
    [
        make_page_marker('247', '13.2 Linear Graphs'),
        make_theorem_box('Graph Essentials:', '• <strong>Independent Variable:</strong> Plotted along horizontal x-axis (e.g. Time, Quantity).<br>• <strong>Dependent Variable:</strong> Plotted along vertical y-axis (e.g. Distance, Cost).<br>• The coordinates of origin are \((0, 0)\).'),
        make_summary_box([
            'A line graph displays data that changes continuously over periods of time.',
            'A linear graph is a single unbroken line relation between two variables.'
        ])
    ],
    """# Plotting points on linear cost graph: Cost = 5 * Quantity
print("Linear Graph Points (Quantity x, Total Cost y = 5x):")
for qty in range(1, 6):
    cost = 5 * qty
    print(f"  Quantity: {qty} items -> Cost: Rs {cost:2d} | Coordinates: ({qty}, {cost})")
print("All points (1, 5), (2, 10), (3, 15), (4, 20), (5, 25) lie on a single straight line passing through (0,0)!")
""",
    "On a distance-time graph, what does the slope (gradient) of the line represent?",
    "Speed of the object",
    "Acceleration of the object",
    "A",
    "Correct! Slope = change in distance / change in time = Speed.",
    "Incorrect. Distance divided by time gives speed."
)
''')

        # ==============================================================================
        # CLASS 8 SCIENCE (13 Chapters: hesc101 - hesc113)
        # ==============================================================================
        f.write('''
# ==============================================================================
# CLASS 8 SCIENCE (13 Chapters: hesc101 - hesc113)
# ==============================================================================
''')

        # 1. Crop Production
        f.write(r'''
add_c8(
    'c8_s_01', 'science', 'Ch 01', 'Crop Production and Management', 'फसल उत्पादन एवं प्रबंध', 'hesc101', 'Pages 1 – 16', 13,
    'Agricultural practices from soil preparation and seed selection to drip irrigation and silo storage feed billions sustainably.',
    'Kharif crops (monsoon: paddy, maize) aur Rabi crops (winter: wheat, gram) mein farak samjho. Drip irrigation se boond-boond paani jadon tak pahunchta hai.',
    'कृषि पद्धतियाँ: मिट्टी तैयार करना, बुआई, खाद एवं उर्वरक, सिंचाई (ड्रिप एवं स्प्रिंकलर तंत्र), खरपतवार से सुरक्षा, कटाई तथा भंडारण। खरीफ एवं रबी फसलें।',
    'Agricultural practices, basic practices of crop production (soil preparation, sowing, adding manure and fertilisers, irrigation, protection from weeds, harvesting, storage), food from animals.',
    'ch01_crop_production.html', ['Agriculture', 'Irrigation', 'Kharif Rabi', 'Pyodide'], 100,
    [{'page_num': '1'}, {'page_num': '5'}, {'page_num': '12'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌾 The Rain Calendar of Indian Farming</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Kharif vs Rabi: Nature's Two Seasons</h3><p>India's crops dance to the monsoon rhythm. <strong>Kharif crops</strong> (paddy, maize, cotton) are sown in June when heavy monsoon rains begin and harvested in September. <strong>Rabi crops</strong> (wheat, mustard, gram) cannot survive heavy waterlogging; they are sown in the crisp cool of October and harvested in spring!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌾 Drip Irrigation Ki Super Power</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Boond-Boond Se Bachta Hai Paani</h3><p>Registan jaise ilaqon mein jahan paani kam hai, Drip System se paani seedha podhon ki jadon (roots) par girta hai. Isse ek boond paani bhi evaporate hokar waste nahi hota!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌾 खाद बनाम उर्वरक</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">जैविक खाद (Manure) के लाभ</h3><p>खाद एक प्राकृतिक पदार्थ है जो गोबर एवं पौधों के अवशेषों के विघटन से बनता है। यह मिट्टी के गठन (Texture) और जल-धारण क्षमता में सुधार करता है जबकि रासायनिक उर्वरक (Fertilizers) मिट्टी की उर्वरता को दीर्घकाल में घटाते हैं।</p></div>""",
    [
        make_page_marker('3', '1.2 Basic Practices of Crop Production'),
        make_theorem_box('Crop Seasons in India:', '• <strong>Kharif Crops:</strong> Sown during rainy season (June to September). Examples: Paddy, maize, soyabean, groundnut, cotton.<br>• <strong>Rabi Crops:</strong> Grown in winter season (October to March). Examples: Wheat, gram, pea, mustard, linseed.'),
        make_summary_box([
            'Leguminous plants have Rhizobium bacteria in root nodules that fix atmospheric nitrogen.',
            'Drip irrigation is the best technique for watering fruit plants, gardens, and trees with zero wastage.'
        ])
    ],
    """# Crop Season Classifier
crop_database = {
    "Paddy (Rice)": "Kharif (Requires high water / monsoon)",
    "Wheat": "Rabi (Winter season / moderate water)",
    "Cotton": "Kharif (Warm, rainy climate)",
    "Mustard": "Rabi (Cool dry climate)",
    "Soyabean": "Kharif (Rainy season)"
}

for crop, season in crop_database.items():
    print(f"Crop: {crop:<16} -> {season}")
""",
    "Which of the following is an example of a Rabi crop grown in winter?",
    "Wheat",
    "Paddy (Rice)",
    "A",
    "Correct! Wheat is a Rabi crop sown in October-November and harvested in March-April.",
    "Incorrect. Paddy is a Kharif crop requiring abundant monsoon rains."
)
''')

        # 2. Microorganisms: Friend and Foe
        f.write(r'''
add_c8(
    'c8_s_02', 'science', 'Ch 02', 'Microorganisms: Friend and Foe', 'सूक्ष्मजीव: मित्र एवं शत्रु', 'hesc102', 'Pages 17 – 32', 13,
    'Lactobacillus turns milk into curd and Penicillium yields antibiotics! Edward Jenner created vaccines and Alexander Fleming discovered penicillin.',
    'Lactobacillus bacteria doodh ko dahi banata hai aur Yeast fermentation se bread phoolti hai! Alexander Fleming ne pehla antibiotic Penicillin banaya.',
    'सूक्ष्मजीव: जीवाणु (Bacteria), कवक (Fungi), प्रोटोजोआ (Protozoa), तथा शैवाल (Algae)। किण्वन (Fermentation), पेनिसिलिन (प्रथम एंटीबायोटिक), टीका (Vaccine), तथा पाश्चुरीकरण।',
    'Microorganisms, where do microorganisms live, friendly microorganisms, commercial use, medicinal use, vaccine, harmful microorganisms, food preservation, nitrogen cycle.',
    'ch02_microorganisms.html', ['Microbiology', 'Fermentation', 'Antibiotics', 'Vaccines', 'Pyodide'], 100,
    [{'page_num': '17'}, {'page_num': '21'}, {'page_num': '27'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🧫 Alexander Fleming & The Moldy Petri Dish</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1928: The Accidental Miracle of Penicillin</h3><p>In 1928, Scottish biologist Alexander Fleming returned from vacation to find his laboratory petri dishes contaminated with blue-green mold. He was about to throw them away when he noticed something shocking: around the mold <em>Penicillium notatum</em>, a clear halo had formed where all lethal staphylococcus bacteria had dissolved! He had discovered <strong>Penicillin</strong>, the world's first antibiotic!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧫 Yeast Aur Bread Ki Jalebi</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Fermentation Se Chhote Chhote Hawa Ke Bulbule</h3><p>Louis Pasteur ne 1857 mein Fermentation ki khoj ki. Yeast sugar ko digest karke Carbon Dioxide (\(CO_2\)) gas chhodti hai. Jab dough ko garam karte hain, toh \(CO_2\) ke bulbule expand hokar bread aur cake ko spongy aur soft bana dete hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧫 नाइट्रोजन चक्र (Nitrogen Cycle)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">वायुमंडलीय नाइट्रोजन का स्थिरीकरण</h3><p>वायुमंडल में 78% नाइट्रोजन गैस है। राइजोबियम (Rhizobium) जीवाणु तथा नीले-हरे शैवाल वायुमंडलीय नाइट्रोजन को नाइट्रेट्स में बदलते हैं जिसे पौधे अवशोषित करते हैं।</p></div>""",
    [
        make_page_marker('20', '2.2 Friendly Microorganisms'),
        make_theorem_box('Milestones in Microbiology:', '• <strong>1857:</strong> Louis Pasteur discovered fermentation.<br>• <strong>1798:</strong> Edward Jenner discovered smallpox vaccine.<br>• <strong>1928:</strong> Alexander Fleming discovered penicillin.<br>• <strong>1876:</strong> Robert Koch discovered Bacillus anthracis.'),
        make_summary_box([
            'Lactobacillus bacteria promotes formation of curd from milk.',
            'Antibiotics are manufactured using bacteria and fungi to cure microbial infections.',
            'Pasteurisation: Heating milk to 70°C for 15-30 seconds and suddenly chilling prevents bacterial growth.'
        ])
    ],
    """# Nitrogen Cycle Atmospheric Balance Simulator
total_air_pct = 100.0
nitrogen_pct = 78.0
oxygen_pct = 21.0
other_gases = 1.0

print(f"Atmospheric Gas Composition:")
print(f"  Nitrogen (N2) : {nitrogen_pct}% (Maintained constant by Nitrogen Cycle!)")
print(f"  Oxygen (O2)   : {oxygen_pct}%")
print(f"  Other Gases   : {other_gases}%")
""",
    "Who discovered the world's first antibiotic, Penicillin, in 1928?",
    "Alexander Fleming",
    "Louis Pasteur",
    "A",
    "Correct! Alexander Fleming discovered penicillin from Penicillium notatum mold.",
    "Incorrect. Louis Pasteur discovered fermentation and pasteurisation."
)
''')

        # 3. Coal and Petroleum
        f.write(r'''
add_c8(
    'c8_s_03', 'science', 'Ch 03', 'Coal and Petroleum', 'कोयला और पेट्रोलियम', 'hesc103', 'Pages 33 – 42', 13,
    'Fossil fuels formed over 300 million years of subterranean pressure! Fractional distillation of crude petroleum yields petrol, diesel, and bitumen.',
    'Karodon saal pehle dabe ped-podhon par high temperature aur pressure padne se Coal bana (Carbonisation). Crude oil ki fractional distillation se LPG, petrol aur diesel milta hai.',
    'कोयला और पेट्रोलियम: जीवाश्म ईंधन (Fossil Fuels)। कार्बनीकरण (Carbonisation)। प्रभाजी आसवन (Fractional Distillation) द्वारा पेट्रोलियम का परिष्करण (Refining)। CNG और LPG।',
    'Exhaustible and inexhaustible natural resources, coal, coal tar, coal gas, petroleum, refining of petroleum, natural gas, conservation.',
    'ch03_coal_and_petroleum.html', ['Fossil Fuels', 'Petroleum Refining', 'Carbonisation', 'Pyodide'], 90,
    [{'page_num': '33'}, {'page_num': '36'}, {'page_num': '40'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⛏️ 300 Million Years Underground</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Carboniferous Buried Forests</h3><p>300 million years ago, Earth was covered in dense swamp forests. As trees died, they sank under mud and silt. Over millennia, intense tectonic pressure and geothermal heat cooked these organic remains into black coal: a slow geological miracle called <strong>Carbonisation</strong>! Burning fossil fuels in 100 years expels carbon that took 300 million years to sequester!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⛏️ Kala Sona (Black Gold)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Fractional Distillation Ka Kamal</h3><p>Crude oil (kachha tel) ko tall refining tower mein garam kiya jata hai. Alag-alag boiling points par alag-alag cheezein alag hoti hain: sabse upar LPG gas, fir Petrol, Kerosene, Diesel, aur sabse neeche sadak banane wala Bitumen!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⛏️ सीएनजी (CNG) और ऊर्जा संरक्षण</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">स्वच्छ ईंधन</h3><p>संपीडित प्राकृतिक गैस (CNG) एक कम प्रदूषणकारी स्वच्छ ईंधन है। PCRA (Petroleum Conservation Research Association) के अनुसार मध्यम और स्थिर गति से गाड़ी चलाने से ईंधन की बचत होती है।</p></div>""",
    [
        make_page_marker('35', '3.1 Coal Products & Refining'),
        make_theorem_box('Fossil Fuel Processing Products:', '• <strong>Coke:</strong> Tough, porous, black substance; almost pure carbon; used in steel manufacture.<br>• <strong>Coal Tar:</strong> Thick black liquid with unpleasant smell; mixture of 200 substances; used in synthetic dyes and drugs.<br>• <strong>Petroleum Fractions:</strong> LPG, Petrol, Kerosene (jet fuel), Diesel, Lubricating oil, Paraffin wax, Bitumen (surfacing roads).'),
        make_summary_box([
            'Coal and petroleum are exhaustible fossil resources taking millions of years to form.',
            'Burning fossil fuels releases carbon dioxide, a major driver of global warming.'
        ])
    ],
    """# Petroleum Refining Boiling Point Fractions
fractions = [
    ("LPG (Petroleum Gas)", "Below 40°C", "Fuel for home and industry"),
    ("Petrol (Gasoline)", "40°C - 170°C", "Motor fuel, aviation fuel"),
    ("Kerosene", "170°C - 250°C", "Fuel for stoves, lamps, jet aircraft"),
    ("Diesel", "250°C - 350°C", "Heavy motor vehicles, generators"),
    ("Bitumen", "Residue > 400°C", "Paints, road surfacing")
]

print("Fractional Distillation of Crude Oil:")
for name, bp, use in fractions:
    print(f"  {name:<22} | BP: {bp:<16} | Uses: {use}")
""",
    "What substance has replaced coal tar for metalling (surfacing) roads today?",
    "Bitumen (a petroleum product)",
    "Coke",
    "A",
    "Correct! Bitumen, a petroleum refinery residue, is now universally used for road surfacing instead of coal tar.",
    "Incorrect. Coke is used in steel manufacture."
)
''')

        # 4. Combustion and Flame
        f.write(r'''
add_c8(
    'c8_s_04', 'science', 'Ch 04', 'Combustion and Flame', 'दहन और ज्वाला', 'hesc104', 'Pages 43 – 58', 13,
    'The combustion triangle requires fuel, oxygen, and ignition temperature! Candle flames feature luminous, non-luminous, and dark zones.',
    'Aag jalne ke liye 3 cheezein chahiye: Fuel, Oxygen, aur Ignition Temperature! Candle flame ka sabse baahar wala neela hissa sabse garam (hottest) hota hai.',
    'दहन और ज्वाला: ज्वलन ताप (Ignition Temperature)। दहन के प्रकार: तीव्र, स्वतः तथा विस्फोट। मोमबत्ती की ज्वाला के तीन क्षेत्र: सबसे बाहरी अदीप्त (नीला) क्षेत्र सबसे गर्म होता है।',
    'What is combustion, how do we control fire, types of combustion, flame, structure of a flame, fuel efficiency, calorific value.',
    'ch04_combustion_and_flame.html', ['Combustion', 'Flame Structure', 'Calorific Value', 'Pyodide'], 100,
    [{'page_num': '43'}, {'page_num': '48'}, {'page_num': '54'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🔥 Michael Faraday & The Chemistry of a Candle</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Faraday's Christmas Lectures of 1860</h3><p>In 1860, giant of physics Michael Faraday gave six legendary lectures on the science of a simple wax candle. He showed that wax does NOT burn as a liquid: heat vaporises wax into gas, which draws oxygen from room air by convection. The blue outer sheath is so hot (\(1,400^\\circ\\text{C}\)) that goldsmiths blow it with blowpipes to melt gold!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔥 Fire Extinguisher Ka Funda</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Oxygen Ka Contact Todna</h3><p>Aag bujhane ke do tareeqe hain: ya toh temperature ko Ignition Temperature se neeche le aao (paani daal kar), ya Oxygen supply band kar do (\(CO_2\) gas cylinder se aag ko kambal ki tarah cover karke)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔥 ईंधन की दक्षता और कैलोरी मान</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">कैलोरी मान (Calorific Value)</h3><p>1 किग्रा ईंधन के पूर्ण दहन से उत्पन्न ऊष्मा ऊर्जा की मात्रा को उसका कैलोरी मान (kJ/kg) कहते हैं। हाइड्रोजन का कैलोरी मान सर्वाधिक (1,50,000 kJ/kg) होता है।</p></div>""",
    [
        make_page_marker('49', '4.4 Structure of a Flame'),
        make_theorem_box('Flame Zones & Calorific Values:', '• <strong>Outer Zone (Blue):</strong> Non-luminous; complete combustion; <strong>Hottest part</strong>.<br>• <strong>Middle Zone (Yellow):</strong> Luminous; partial combustion; moderately hot.<br>• <strong>Innermost Zone (Black):</strong> Unburnt wax vapours; least hot.<br>• <strong>Calorific Values (kJ/kg):</strong> Cow dung: 6,000-8,000; Wood: 17,000; Petrol: 45,000; LPG: 55,000; <strong>Hydrogen: 150,000</strong>.'),
        make_summary_box([
            'Ignition temperature is the lowest temperature at which a combustible substance catches fire.',
            'Incomplete combustion of fuels produces toxic carbon monoxide (CO) gas.'
        ])
    ],
    """# Fuel Heating Comparison: Energy generated per kg
fuels = {
    "Cow Dung Cake": 7000,
    "Wood": 17000,
    "Coal": 30000,
    "Petrol": 45000,
    "LPG (Cooking Gas)": 55000,
    "Hydrogen": 150000
}

print(f"{'Fuel':<20} | {'Calorific Value (kJ/kg)'}")
print("-" * 40)
for name, val in fuels.items():
    ratio = val / fuels['Wood']
    print(f"{name:<20} | {val:>8,d} kJ/kg ({ratio:.1f}x wood)")
""",
    "Which zone of a candle flame is the hottest and used by goldsmiths to melt gold?",
    "The outer non-luminous blue zone",
    "The middle luminous yellow zone",
    "A",
    "Correct! The outer zone undergoes complete combustion and is the hottest part of the flame.",
    "Incorrect. The middle yellow zone is only moderately hot; the outer blue zone is hottest."
)
''')

        # 5. Conservation of Plants and Animals
        f.write(r'''
add_c8(
    'c8_s_05', 'science', 'Ch 05', 'Conservation of Plants and Animals', 'पौधों एवं जंतुओं का संरक्षण', 'hesc105', 'Pages 59 – 72', 13,
    'Deforestation causes desertification and biodiversity collapse! Biosphere reserves, national parks, and the Red Data Book protect endangered wildlife.',
    'Deforestation se global warming aur desertification (registan banna) hota hai. Endemic species sirf kisi ek khas geographical jagah par milti hain.',
    'जैव विविधता (Biodiversity) का संरक्षण: राष्ट्रीय उद्यान (National Parks), वन्यजीव अभयारण्य (Sanctuaries), तथा जैवमंडल आरक्षित क्षेत्र (Biosphere Reserves)। रेड डेटा बुक (Red Data Book)।',
    'Deforestation and its causes, consequences of deforestation, conservation of forest and wildlife, biosphere reserve, flora and fauna, endemic species, endangered animals, Red Data Book, reforestation.',
    'ch05_conservation_plants_animals.html', ['Biodiversity', 'Biosphere Reserve', 'Red Data Book', 'Pyodide'], 90,
    [{'page_num': '59'}, {'page_num': '63'}, {'page_num': '68'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🐅 Project Tiger & Jim Corbett</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1973: Saving India's Royal Bengal Tiger</h3><p>In 1900, India had an estimated 40,000 royal Bengal tigers. By 1972, ruthless hunting and habitat loss crashed the population to under 1,800! In 1973, India launched <strong>Project Tiger</strong>. Entire ecosystems like Corbett, Ranthambore, and Sundarbans were declared inviolable National Parks. The apex predator was saved, which naturally protected all prey species and water catchments below it!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🐅 Pachmarhi Biosphere Reserve</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Endemic Species Ka Ghar</h3><p>Endemic species wo hoti hain jo poori duniya mein sirf kisi ek specific jagah par milti hain, jaise Pachmarhi mein milne wali Giant Squirrel aur Sal tree! Agar unka habitat nasht ho jaye toh wo hamesha ke liye lupt (extinct) ho sakti hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🐅 रेड डेटा पुस्तक (Red Data Book)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">संकटापन्न प्रजातियों का रिकॉर्ड</h3><p>रेड डेटा बुक IUCN द्वारा प्रकाशित वह दस्तावेज है जिसमें सभी संकटापन्न (Endangered) पौधों एवं जंतुओं की प्रजातियों का अंतरराष्ट्रीय रिकॉर्ड रखा जाता है।</p></div>""",
    [
        make_page_marker('62', '5.4 Biosphere Reserve & Protected Areas'),
        make_theorem_box('Protected Area Hierarchy:', '• <strong>Sanctuary:</strong> Area where animals are protected from disturbance; limited human activities allowed.<br>• <strong>National Park:</strong> Strictly reserved for wildlife; human grazing and resource exploitation completely prohibited (e.g. Satpura National Park).<br>• <strong>Biosphere Reserve:</strong> Large multipurpose protected area preserving biodiversity and tribal culture (e.g. Pachmarhi Biosphere Reserve).'),
        make_summary_box([
            'Deforestation removes topsoil leading to desertification (fertile land turning into desert).',
            'Recycling 1 ton of paper saves 17 fully grown trees and thousands of litres of water.'
        ])
    ],
    """# Biodiversity Protected Areas in India
protected_areas = {
    "National Parks": 106,
    "Wildlife Sanctuaries": 567,
    "Biosphere Reserves": 18,
    "Tiger Reserves": 55
}

for cat, count in protected_areas.items():
    print(f"India Protected Network: {cat:<22} -> {count:>4} sites")
""",
    "What is the official book that keeps a comprehensive record of all endangered plants and animals called?",
    "Red Data Book",
    "Green Species Registry",
    "A",
    "Correct! The Red Data Book is the international source book maintaining records of endangered species.",
    "Incorrect. It is the Red Data Book maintained by IUCN."
)
''')

        # 6. Reproduction in Animals
        f.write(r'''
add_c8(
    'c8_s_06', 'science', 'Ch 06', 'Reproduction in Animals', 'जंतुओं में जनन', 'hesc106', 'Pages 73 – 86', 13,
    'Sexual reproduction unites haploid gametes into a diploid zygote! Metamorphosis transforms tadpoles into frogs, and Dolly the sheep proved cloning.',
    'Sexual reproduction mein sperm aur ovum milkar Zygote banate hain (Fertilisation). Asexual mein Amoeba binary fission se aur Hydra budding se reproduce karta hai.',
    'जंतुओं में जनन: लैंगिक जनन (निषेचन: आंतरिक एवं बाह्य)। युग्मनज (Zygote) और भ्रूण (Embryo) का विकास। अलैंगिक जनन: द्विखंडन (Binary Fission in Amoeba) तथा मुकुलन (Budding in Hydra)।',
    'Modes of reproduction, sexual reproduction, fertilisation (internal vs external), development of embryo, viviparous and oviparous animals, asexual reproduction.',
    'ch06_reproduction_in_animals.html', ['Reproduction', 'Fertilisation', 'Cloning', 'Pyodide'], 100,
    [{'page_num': '73'}, {'page_num': '77'}, {'page_num': '82'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🐑 Dolly the Sheep & The Roslin Institute</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">5 July 1996: The World's First Cloned Mammal</h3><p>In 1996 in Scotland, Ian Wilmut took an udder cell from a 6-year-old Finn Dorset white sheep. He transferred its nucleus into an unfertilised enucleated egg from a Scottish blackface ewe. The egg divided and was implanted into a surrogate mother. On 5 July 1996, <strong>Dolly the sheep</strong> was born: an exact, identical genetic clone created without sperm!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🐑 Internal Vs External Fertilisation</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Mendhak Paani Mein Ande Kyon Dete Hain?</h3><p>Insaano aur kutton mein sperm female body ke andar ovum se milta hai (<strong>Internal Fertilisation</strong>). Par mendhak (frog) aur machhliyon mein female paani mein ande deti hai aur male unpar sperm chhodta hai, jise <strong>External Fertilisation</strong> kehte hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🐑 कायांतरण (Metamorphosis)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">टैडपोल से वयस्क में परिवर्तन</h3><p>लारवा के कुछ विशेष परिवर्तनों द्वारा वयस्क जंतु में बदलने की प्रक्रिया को <strong>कायांतरण (Metamorphosis)</strong> कहते हैं। मेंढक में थायरॉक्सिन हार्मोन (Thyroxine) कायांतरण को नियंत्रित करता है जिसके लिए जल में आयोडीन आवश्यक है।</p></div>""",
    [
        make_page_marker('75', '6.2 Sexual Reproduction & Fertilisation'),
        make_theorem_box('Reproduction Types Comparison:', '• <strong>Internal Fertilisation:</strong> Fusion of male and female gametes takes place inside female body (Humans, cows, hens).<br>• <strong>External Fertilisation:</strong> Fusion occurs outside female body in aquatic medium (Frogs, fish).<br>• <strong>Viviparous:</strong> Animals that give birth to young ones (Humans, cats).<br>• <strong>Oviparous:</strong> Animals that lay eggs (Hens, birds, reptiles).'),
        make_summary_box([
            'Amoeba reproduces asexually by dividing into two daughter individuals (binary fission).',
            'Hydra reproduces by developing small outgrowth buds that detach as new organisms (budding).'
        ])
    ],
    """# Reproductive Characteristics Classifier
organisms = {
    "Human": {"fertilisation": "Internal", "parity": "Viviparous", "mode": "Sexual"},
    "Frog": {"fertilisation": "External (Water)", "parity": "Oviparous (Metamorphosis)", "mode": "Sexual"},
    "Hen": {"fertilisation": "Internal", "parity": "Oviparous (Eggs)", "mode": "Sexual"},
    "Amoeba": {"fertilisation": "None", "parity": "Binary Fission", "mode": "Asexual"},
    "Hydra": {"fertilisation": "None", "parity": "Budding", "mode": "Asexual"}
}

for name, traits in organisms.items():
    print(f"{name:<10}: {traits['mode']} | Fert: {traits['fertilisation']} | {traits['parity']}")
""",
    "What is the single-cell resulting from the fusion of an egg and a sperm called?",
    "Zygote",
    "Embryo",
    "A",
    "Correct! Fertilisation of the ovum by a sperm produces a single-celled diploid zygote.",
    "Incorrect. The embryo develops later after the zygote divides repeatedly."
)
''')

        # 7. Reaching the Age of Adolescence
        f.write(r'''
add_c8(
    'c8_s_07', 'science', 'Ch 07', 'Reaching the Age of Adolescence', 'किशोरावस्था की ओर', 'hesc107', 'Pages 87 – 100', 13,
    'Endocrine glands secrete hormones directly into bloodstream: Pituitary master gland coordinates puberty, thyroid regulates metabolism, and adrenaline controls flight-or-fight.',
    'Pituitary gland dimaag mein hoti hai aur sabhi glands ka master hai! Testis testosterone aur ovary estrogen banati hai. Adrenaline emergency mein heart beat tez karta hai.',
    'किशोरावस्था और यौवनारंभ (Puberty): अंतःस्रावी ग्रंथियाँ (Endocrine Glands) और हार्मोन। पीयूष ग्रंथि (Pituitary Gland) मास्टर ग्रंथि है। थायरॉइड (Thyroxine), अग्न्याशय (Insulin), तथा अधिवृक्क (Adrenaline)।',
    'Adolescence and puberty, changes at puberty, secondary sexual characters, role of hormones, reproductive phase of life, sex determination, hormones other than sex hormones.',
    'ch07_adolescence.html', ['Endocrine System', 'Hormones', 'Puberty', 'Pyodide'], 90,
    [{'page_num': '87'}, {'page_num': '92'}, {'page_num': '96'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🧬 The Master Conductor in the Brain</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Pea-Sized Pituitary Gland</h3><p>Ductless endocrine glands release microscopic chemical messengers called <strong>Hormones</strong> directly into your bloodstream. Right at the base of your brain sits a tiny, pea-sized gland: the <strong>Pituitary Gland</strong>. It is the master conductor of the human orchestra! When puberty arrives, it sends chemical signals that command all other glands to awaken!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧬 Adrenaline Ka Emergency Siren</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Kutta Peeche Pade Toh Taqat Kahan Se Aati Hai?</h3><p>Jab achanak koi khatra samne aata hai, toh Adrenal gland <strong>Adrenaline</strong> hormone chhodti hai. Heart beat tez ho jati hai, saans tezi se aane lagti hai, aur muscles mein extra glucose pahunchta hai taaki tum tezi se bhaag sako (Fight or Flight response)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧬 लिंग निर्धारण (Sex Determination)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">XX और XY गुणसूत्र</h3><p>मानव में 23 जोड़े गुणसूत्र होते हैं। स्त्री में दो X गुणसूत्र (XX) तथा पुरुष में एक X और एक Y (XY) होते हैं। यदि Y-युक्त शुक्राणु अंडे को निषेचित करता है तो लड़का पैदा होता है; अतः पिता का शुक्राणु शिशु के लिंग का निर्धारण करता है।</p></div>""",
    [
        make_page_marker('94', '7.6 Hormones Other than Sex Hormones'),
        make_theorem_box('Endocrine Glands & Major Hormones:', '• <strong>Pituitary:</strong> Growth hormone; coordinates other endocrine organs.<br>• <strong>Thyroid:</strong> Thyroxine (regulates carbohydrate/fat metabolism; requires Iodine; deficiency causes Goitre).<br>• <strong>Pancreas:</strong> Insulin (regulates blood sugar; deficiency causes Diabetes).<br>• <strong>Adrenal:</strong> Adrenaline (maintains salt balance and fight-or-flight emergency responses).'),
        make_summary_box([
            'Puberty brings rapid growth, development of secondary sexual characters, and emotional maturation.',
            'Sex of the unborn baby is determined by the chromosome (X or Y) contributed by the father’s sperm.'
        ])
    ],
    """# Human Endocrine System Registry
glands = {
    "Pituitary": ("Growth Hormone", "Regulates body height & triggers other glands"),
    "Thyroid": ("Thyroxine", "Controls metabolic rate; requires dietary Iodine"),
    "Pancreas": ("Insulin", "Lowers blood glucose levels; prevents diabetes"),
    "Adrenal": ("Adrenaline", "Emergency fight-or-flight hormone"),
    "Testes": ("Testosterone", "Male secondary sexual traits"),
    "Ovaries": ("Estrogen", "Female secondary sexual traits")
}

for gland, (hormone, role) in glands.items():
    print(f"Gland: {gland:<10} | Hormone: {hormone:<16} | Role: {role}")
""",
    "Which mineral is essential in our diet for the thyroid gland to produce thyroxine hormone?",
    "Iodine",
    "Iron",
    "A",
    "Correct! Iodine is required to synthesize thyroxine; its deficiency leads to goitre (swollen neck).",
    "Incorrect. Iron is needed for haemoglobin; Iodine is needed for thyroxine."
)
''')

        # 8. Force and Pressure
        f.write(r'''
add_c8(
    'c8_s_08', 'science', 'Ch 08', 'Force and Pressure', 'बल तथा दाब', 'hesc108', 'Pages 101 – 118', 13,
    'Pressure is force per unit area: P = F/A! Atmospheric pressure exerts 100,000 Pascals on our bodies, balanced by internal blood pressure.',
    'Daab (Pressure) = Force / Area! Sharp suyi (needle) ka area bohot kam hota hai isiliye wo aasaani se chubhti hai. Atmospheric pressure 1 bar hota hai.',
    'बल तथा दाब: संपर्क बल (पेशीय एवं घर्षण) तथा असंपर्क बल (गुरुत्वाकर्षण, चुंबकीय तथा स्थिर वैद्युत)। दाब P = F/A (मात्रक: पास्कल)। वायुमंडलीय दाब।',
    'Force: a push or a pull, forces are due to an interaction, exploring forces, a force can change the state of motion, contact vs non-contact forces, pressure, pressure exerted by fluids, atmospheric pressure.',
    'ch08_force_and_pressure.html', ['Force and Pressure', 'Atmospheric Pressure', 'Hydraulics', 'Pyodide'], 110,
    [{'page_num': '101'}, {'page_num': '108'}, {'page_num': '114'}],
    """<div class="story-narrative-card"><div class="story-character-badge">💨 Otto von Guericke & The Magdeburg Hemispheres</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1654: 16 Horses Cannot Pull Two Bowls Apart!</h3><p>In 1654, German inventor Otto von Guericke joined two hollow copper hemispheres and pumped all the air out from inside. He hitched 8 powerful horses to each side (16 horses total) and whipped them to pull in opposite directions. The horses strained until they collapsed, but the spheres would NOT separate! The invisible weight of 100 km of atmosphere was crushing them together with <strong>100,000 Newtons per square meter</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">💨 Sharp Chhuri Aur Heavy Bag</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Pressure = Force / Area Ka Asli Magic</h3><p>School bag ki straps chaudi (broad) kyon hoti hain? Broad strap se Area badh jata hai, aur \(P = F/A\) ke formula se kandhe par Pressure kam ho jata hai! Theek isi tarah dhaar-daar chaaku ka area bohot kam hota hai, isiliye halka sa force lagane par bhi zabardast pressure generate hota hai aur seb kat jata hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">💨 द्रवों द्वारा लगाया गया दाब</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">गहराई के साथ दाब में वृद्धि</h3><p>तरल पदार्थ (द्रव एवं गैसें) बर्तन की दीवारों पर सभी दिशाओं में दाब डालते हैं। गहराई बढ़ने के साथ द्रव का दाब बढ़ता है, इसीलिए बाँध की दीवारें नीचे से अधिक मोटी बनाई जाती हैं।</p></div>""",
    [
        make_page_marker('109', '8.8 Pressure'),
        make_theorem_box('Definition of Pressure:', 'The force acting on a unit area of a surface is called pressure.<br>$$\\mathbf{\\text{Pressure} (P) = \\frac{\\text{Force} (F)}{\\text{Area} (A)}}$$<br>• SI unit of pressure is <strong>Pascal (Pa)</strong> (1 Pa = 1 N/m²).<br>• Smaller the area, larger the pressure for the same force.'),
        make_summary_box([
            'Forces applied on an object in the same direction add to one another.',
            'Atmospheric pressure at sea level is approximately 101.3 kPa (1 atmosphere).'
        ])
    ],
    """# Pressure vs Contact Area Simulator
force_n = 500.0  # Weight in Newtons (~ 50 kg person)
areas_m2 = {
    "Elephant Foot (broad)": 0.1,
    "Human Sneaker": 0.025,
    "High Heel Stiletto": 0.0001,
    "Sewing Needle Tip": 0.0000001
}

print(f"Force applied: {force_n} Newtons\n{'Contact Surface':<24} | {'Area (m²)':<12} | {'Pressure (Pascals)'}")
print("-" * 55)
for name, a in areas_m2.items():
    p = force_n / a
    print(f"{name:<24} | {a:>10.7f} | {p:>14,.0f} Pa")
""",
    "Why do heavy army tanks move on continuous tracks (caterpillar treads) rather than wheels?",
    "To increase the contact surface area and reduce ground pressure, preventing sinking in mud",
    "To make the tank travel faster",
    "A",
    "Correct! Larger surface area reduces pressure (P = F/A), allowing massive tanks to traverse soft soil.",
    "Incorrect. The tracks distribute heavy weight over a larger area to reduce pressure."
    , True, '../../../labs/game_friction_force_c8.html'
)
''')

        # 9. Friction: The Unsung Hero
        f.write(r'''
add_c8(
    'c8_s_09', 'science', 'Ch 09', 'Friction: The Unsung Hero', 'घर्षण', 'hesc109', 'Pages 119 – 132', 13,
    'Friction arises from microscopic surface irregularities interlocking! Static friction exceeds sliding friction, and ball bearings replace sliding with rolling friction.',
    'Bina friction ke hum zameen par chal bhi nahi sakte, gadi break nahi maar sakti aur pen se kagaz par likh bhi nahi sakte! Rolling friction sliding se hamesha kam hota hai.',
    'घर्षण: संपर्क में आने वाले दो पृष्ठों की अनियमितताओं के अंतर्बंधन (Interlocking) के कारण घर्षण बल उत्पन्न होता है। स्थैतिक (Static) > सर्पी (Sliding) > लोटनिक (Rolling) घर्षण।',
    'Force of friction, factors affecting friction, friction: a necessary evil, increasing and reducing friction, wheels reduce friction, fluid friction (drag).',
    'ch09_friction.html', ['Friction', 'Ball Bearings', 'Drag', 'Pyodide'], 100,
    [{'page_num': '119'}, {'page_num': '124'}, {'page_num': '129'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⛸️ The World Without Friction</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">A Terrifying Thought Experiment</h3><p>What if friction instantly vanished from the Earth? If you took a single step, you would slip and slide uncontrollably forever! Cars could not accelerate or brake. Chalk would not write on blackboards. Nails would slide out of wooden walls and every building would collapse! Friction is often called a <strong>Necessary Evil</strong>: it wears out shoe soles, but life is impossible without it!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⛸️ Ball Bearings Ka Jadu</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Sliding Ko Rolling Mein Badlo</h3><p>Bhaari trolley bag ko ghasitne mein pasina chhoot jata hai, par jab uske neeche chhote wheels laga dete hain, toh ek ungli se bhi bag chal padta hai! Kyonki <strong>Rolling Friction</strong> hamesha <strong>Sliding Friction</strong> se bohot kam hota hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⛸️ तरल घर्षण (Fluid Friction / Drag)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">धारा-रेखी आकृति (Streamlined Shape)</h3><p>हवा और पानी में गति करते समय लगने वाले घर्षण बल को <strong>कर्षण (Drag)</strong> कहते हैं। वायुयानों, पक्षियों और मछलियों का शरीर धारा-रेखी (Streamlined) होता है ताकि घर्षण न्यूनतम हो सके।</p></div>""",
    [
        make_page_marker('123', '9.3 Friction: A Necessary Evil'),
        make_theorem_box('Comparison of Friction Types:', '• <strong>Static Friction:</strong> Friction that resists the start of sliding motion (Highest magnitude).<br>• <strong>Sliding Friction:</strong> Friction between surfaces in relative sliding motion.<br>• <strong>Rolling Friction:</strong> Friction when one body rolls over the surface of another (Lowest magnitude).<br>$$\\mathbf{\\text{Static Friction} > \\text{Sliding Friction} > \\text{Rolling Friction}}$$'),
        make_summary_box([
            'Friction depends on the nature of surfaces in contact and the normal pressing force.',
            'Lubricants (oil, grease, graphite) reduce friction by forming a thin layer between surfaces.'
        ])
    ],
    """# Friction Comparison: Relative resistance
coefficients = {
    "Static Friction (Block at rest)": 1.0,
    "Sliding Friction (Block moving)": 0.7,
    "Rolling Friction (Ball bearings)": 0.05
}

base_force = 100.0  # N
for ftype, ratio in coefficients.items():
    required_force = base_force * ratio
    print(f"{ftype:<34} -> Requires {required_force:5.1f} N to overcome")
""",
    "Why are ball bearings installed in ceiling fans and bicycle wheel hubs?",
    "To convert sliding friction into much smaller rolling friction",
    "To make the motor produce more electricity",
    "A",
    "Correct! Rolling friction is much less than sliding friction, conserving motor energy and preventing wear.",
    "Incorrect. Ball bearings replace sliding with rolling friction to reduce energy loss."
    , True, '../../../labs/game_friction_force_c8.html'
)
''')

        # 10. Sound: Vibrations, Pitch & Amplitude
        f.write(r'''
add_c8(
    'c8_s_10', 'science', 'Ch 10', 'Sound: Vibrations, Pitch & Amplitude', 'ध्वनि', 'hesc110', 'Pages 133 – 148', 13,
    'Sound is created by vibrating objects: Amplitude determines loudness in Decibels (dB), while Frequency determines pitch (shrilness) in Hertz (Hz).',
    'Loudness amplitude ke square par depend karti hai! Agar amplitude double karoge toh loudness 4 guna badh jayegi. Frequency pitch (teekhi aawaaz) decide karti hai.',
    'ध्वनि: कंपन द्वारा ध्वनि की उत्पत्ति। मानव वाकयंत्र (Larynx)। आयाम (Amplitude) से प्रबलता (Loudness, dB) तथा आवृत्ति (Frequency) से तारत्व (Pitch, Hz) का निर्धारण।',
    'Sound is produced by a vibrating body, sound produced by humans, sound needs a medium for propagation, we hear sound through our ears, amplitude time period and frequency, audible and inaudible sounds, noise pollution.',
    'ch10_sound.html', ['Acoustics', 'Decibels', 'Pitch Amplitude', 'Pyodide'], 100,
    [{'page_num': '133'}, {'page_num': '139'}, {'page_num': '144'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🎸 The Oscillating Guitar String</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Mosquitoes Whine While Lions Roar</h3><p>A mosquito’s tiny wings flap at 600 vibrations per second (600 Hz), producing a high-frequency, shrill whine. A lion’s massive vocal cords vibrate at only 40 Hz, producing a deep, low-pitch roar that carries for 8 km! <strong>Frequency determines pitch</strong> (how sharp the sound feels), while <strong>Amplitude determines loudness</strong> (how powerful the wave energy is)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🎸 Loudness Ka Square Law</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Amplitude Double = 4 Guna Aawaaz!</h3><p>Dholak ko halka maroge toh amplitude kam hoga aur aawaaz dheemi hogi. Zor se marne par amplitude badhta hai aur Loudness amplitude ke square (\(L \propto A^2\)) ke hisab se badhti hai! Loudness decibel (dB) mein naapi jati hai (80 dB se upar physical pain hota hai).</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🎸 मानव कर्ण (Human Ear)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">कर्ण-पटह (Eardrum) की क्रियाप्रणाली</h3><p>बाहरी कान ध्वनि एकत्रित कर नलिका द्वारा कर्ण-पटह (Eardrum) तक भेजता है। ध्वनि के कंपन कर्ण-पटह को कंपित करते हैं जो तीन छोटी हड्डियों द्वारा आंतरिक कान तक पहुँचते हैं। श्रव्य सीमा 20 Hz से 20,000 Hz है।</p></div>""",
    [
        make_page_marker('140', '10.5 Amplitude, Time Period and Frequency'),
        make_theorem_box('Acoustic Formulas:', '• <strong>Frequency (\(\\nu\)):</strong> Number of oscillations per second (Unit: Hertz, Hz).<br>• <strong>Time Period (\(T\)):</strong> Time taken for one complete oscillation (\(T = 1 / \\nu\)).<br>• <strong>Loudness:</strong> Proportional to the square of the amplitude ($$\\text{Loudness} \\propto \\text{Amplitude}^2$$).<br>• Human audible range: 20 Hz to 20,000 Hz (20 kHz).'),
        make_summary_box([
            'In humans, sound is produced by the voice box or larynx using vocal cords.',
            'Noise pollution above 80 dB can cause hypertension, lack of sleep, and hearing impairment.'
        ])
    ],
    """# Frequency and Pitch Calculator
frequencies = {
    "Bass Drum": 40,
    "Male Voice": 120,
    "Female Voice": 250,
    "Mosquito Wing Flap": 600,
    "Dog Whistle (Ultrasound)": 25000
}

print(f"{'Source':<24} | {'Frequency (Hz)':<15} | {'Audibility to Humans'}")
print("-" * 60)
for src, freq in frequencies.items():
    t_period = 1.0 / freq
    audible = "Audible (20 - 20k Hz)" if 20 <= freq <= 20000 else "Inaudible (Ultrasound)"
    print(f"{src:<24} | {freq:>8} Hz       | {audible}")
""",
    "If the amplitude of a sound vibration is doubled, by what factor does its loudness increase?",
    "4 times (since loudness is proportional to amplitude squared)",
    "2 times",
    "A",
    "Correct! Loudness is proportional to (Amplitude)², so doubling amplitude multiplies loudness by 4.",
    "Incorrect. Loudness varies with the square of amplitude (2² = 4)."
)
''')

        # 11. Chemical Effects of Electric Current
        f.write(r'''
add_c8(
    'c8_s_11', 'science', 'Ch 11', 'Chemical Effects of Electric Current', 'विद्युत धारा के रासायनिक प्रभाव', 'hesc111', 'Pages 149 – 160', 13,
    'Electrolysis splits water into hydrogen and oxygen! Electroplating deposits shiny protective metals (chromium, gold) onto inexpensive conductive bases.',
    'Distilled water mein electricity pass nahi hoti, par salt ya acid milate hi current daudne lagta hai! Electroplating se saste lohe par chamakdaar chromium chadhaya jata hai.',
    'विद्युत धारा के रासायनिक प्रभाव: विद्युत अपघटन (Electrolysis) तथा विद्युत लेपन (Electroplating)। जल में विद्युत धारा प्रवाहित करने पर एनोड पर ऑक्सीजन तथा कैथोड पर हाइड्रोजन गैस बनती है।',
    'Do liquids conduct electricity, chemical effects of electric current, electroplating and its practical applications.',
    'ch11_chemical_effects_current.html', ['Electrochemistry', 'Electrolysis', 'Electroplating', 'Pyodide'], 100,
    [{'page_num': '149'}, {'page_num': '153'}, {'page_num': '157'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⚡ William Nicholson & The Electrolysis of Water</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1800: Splitting Water with a Voltaic Pile</h3><p>In 1800, English chemist William Nicholson submerged two wires connected to Alessandro Volta's newly invented electric battery into water. To his astonishment, streams of bubbles began rising! Oxygen collected at the positive electrode (Anode), while twice as much Hydrogen accumulated at the negative electrode (Cathode)! Pure electric current had broken chemical water bonds: <strong>Electrolysis</strong> was born!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚡ Electroplating Ki Chamak</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Bicycle Ke Handle Par Chromium Ki Polish</h3><p>Bicycle ke handles aur bathroom ke taps itne shiny kyon hote hain? Pure chromium bohot mehenga hota hai. Isiliye lohe ke handle par <strong>Electroplating</strong> dwara electricity se chromium ki ek microscopic patli layer chadhayi jati hai, jisse wo chamakta hai aur uspe rust (jung) nahi lagta!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚡ कॉपर सल्फेट विलयन का विद्युत लेपन</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">ताँबे का स्थानांतरण</h3><p>कॉपर सल्फेट (\(CuSO_4\)) विलयन में जब विद्युत धारा प्रवाहित की जाती है, तो धनात्मक कॉपर आयन (\(Cu^{2+}\)) ऋणात्मक इलेक्ट्रोड (कैथोड) पर जमा होते हैं।</p></div>""",
    [
        make_page_marker('155', '11.3 Electroplating'),
        make_theorem_box('Electrolysis & Electroplating Principles:', '• <strong>Electrolyte:</strong> A liquid containing free ions that conducts electricity (e.g. Copper sulphate, lemon juice, tap water).<br>• <strong>Water Electrolysis:</strong> $$2H_2O \\xrightarrow{\\text{Electricity}} 2H_2\\uparrow (\\text{Cathode}) + O_2\\uparrow (\\text{Anode})$$<br>• <strong>Electroplating:</strong> Process of depositing a thin layer of any desired metal on another material by means of electricity.'),
        make_summary_box([
            'Pure distilled water is a poor conductor; adding salt, acid or base makes it a good conductor.',
            'Tin cans used for storing food are electroplated with tin over iron because tin is less reactive than iron.'
        ])
    ],
    """# Electrolysis of Water Stoichiometric Gas Ratio
# 2 H2O -> 2 H2 + O2 (2 volumes Hydrogen to 1 volume Oxygen)
total_gas_ml = 30.0  # ml of gas evolved
h2_vol = (2.0 / 3.0) * total_gas_ml
o2_vol = (1.0 / 3.0) * total_gas_ml

print(f"Total Electrolysis Gas Evolved: {total_gas_ml} ml")
print(f"  Hydrogen (at Cathode, -): {h2_vol:.1f} ml (Twice the volume!)")
print(f"  Oxygen   (at Anode,   +): {o2_vol:.1f} ml")
""",
    "During the electrolysis of acidified water, which gas is released at the negative electrode (Cathode)?",
    "Hydrogen gas",
    "Oxygen gas",
    "A",
    "Correct! Positively charged hydrogen ions (H+) migrate to the negative cathode and evolve as H2 gas.",
    "Incorrect. Oxygen gas is released at the positive anode."
    , True, '../../../labs/3d_electric_circuit.html'
)
''')

        # 12. Some Natural Phenomena
        f.write(r'''
add_c8(
    'c8_s_12', 'science', 'Ch 12', 'Some Natural Phenomena: Lightning & Earthquakes', 'कुछ प्राकृतिक परिघटनाएँ', 'hesc112', 'Pages 161 – 176', 13,
    'Benjamin Franklin proved lightning is electric discharge! Gold leaf electroscopes detect static charge, and Richter scales measure seismic energy.',
    'Benjamin Franklin ne patang uba kar prove kiya ki aakaashi bijli static electricity ka zabardast discharge hai! Earthquake ki intensity Richter scale par logarithmic badhti hai.',
    'प्राकृतिक परिघटनाएँ: तड़ित (Lightning) और तड़ित चालक (Lightning Conductor)। रगड़ द्वारा आवेशन (Charging by Rubbing)। भूकंप (Earthquake), सिस्मोग्राफ (Seismograph), तथा रिक्टर पैमाना।',
    'Lightning, charging by rubbing, types of charges and their interaction, transfer of charge, story of lightning, lightning safety, earthquakes.',
    'ch12_natural_phenomena.html', ['Lightning', 'Earthquakes', 'Seismology', 'Electrostatics', 'Pyodide'], 90,
    [{'page_num': '161'}, {'page_num': '167'}, {'page_num': '172'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⚡ Benjamin Franklin & The Thunderstorm Kite</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1752: Taming the Fire of the Gods</h3><p>In June 1752 in Philadelphia, Benjamin Franklin flew a silk kite with a pointed metal wire into a dark thunderstorm cloud. Attached to the silk string was an iron door key. When thunderclouds passed overhead, loose hemp fibres bristled. Franklin touched his knuckle to the key and drew a sharp electric spark! He had proven that terrifying celestial lightning is the <strong>exact same static electricity</strong> as rubbing an amber rod!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚡ Lightning Conductor Ka Suraksha Kavach</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Bijli Seedha Zameen Mein Chali Jati Hai</h3><p>Badi buildings ke upar ek pointed copper rod lagayi jati hai jo moti patti ke sath zameen ke andar gade copper plate se judi hoti hai. Jab aakaashi bijli girti hai, toh wo building ko chhue bina seedha zameen ke andar (Earthing) chali jati hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚡ भूकंप और रिक्टर पैमाना</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">रिक्टर पैमाना एक लॉगरिदमिक पैमाना है</h3><p>भूकंप पृथ्वी की भूपर्पटी (Crust) की टेक्टोनिक प्लेटों के टकराने या खिसकने से उत्पन्न कंपनों के कारण होता है। रिक्टर पैमाने पर 7 की तीव्रता वाले भूकंप की विनाशकारी ऊर्जा 5 की तीव्रता वाले भूकंप से <strong>1000 गुना अधिक</strong> होती है!</p></div>""",
    [
        make_page_marker('165', '12.4 The Story of Lightning'),
        make_theorem_box('Electrostatic Principles & Seismology:', '• <strong>Electrostatic Law:</strong> Like charges repel each other; unlike charges attract each other.<br>• <strong>Lightning Conductor:</strong> A device used to protect buildings from the damage of lightning by safely channeling discharge to the ground.<br>• <strong>Earthquake Measurement:</strong> Recorded by a <strong>Seismograph</strong>; magnitude measured on the open-ended <strong>Richter Scale</strong> (non-linear logarithmic scale).'),
        make_summary_box([
            'Earthing is the process of transferring charge from a charged object to the Earth.',
            'Major earthquakes occur along tectonic fault zones.'
        ])
    ],
    """# Richter Scale Exponential Energy Multiplier
# An increase of 2 on Richter scale means 1000 times more destructive energy (sqrt(1000)^diff)
def energy_ratio(mag1, mag2):
    diff = mag2 - mag1
    # Energy increases by ~ 31.6^diff
    return (31.62)**diff

m5_to_m7 = energy_ratio(5, 7)
print(f"Energy difference between Magnitude 5 and Magnitude 7 Earthquake:")
print(f"  Magnitude 7 releases approximately {m5_to_m7:,.0f} times more seismic energy than Magnitude 5!")
""",
    "What device is installed on tall buildings to safely direct lightning strikes into the earth?",
    "Lightning Conductor",
    "Seismograph",
    "A",
    "Correct! A lightning conductor safely channels electrical discharge from the sky directly into the ground.",
    "Incorrect. A seismograph records earthquake waves."
)
''')

        # 13. Light: Reflection & Multiple Images
        f.write(r'''
add_c8(
    'c8_s_13', 'science', 'Ch 13', 'Light: Reflection & Multiple Images', 'प्रकाश', 'hesc113', 'Pages 177 – 196', 13,
    'Laws of reflection: Angle of incidence = Angle of reflection! Kaleidoscopes use multiple plane mirrors while the human retina’s rods and cones perceive colour.',
    'Reflection ke 2 niyam: 1. Angle of incidence = Angle of reflection (i = r), 2. Incident ray, normal aur reflected ray ek hi plane mein hote hain. Multiple mirrors se anant images banti hain.',
    'प्रकाश: परावर्तन के नियम (∠i = ∠r)। नियमित तथा विसरित परावर्तन। बहु-प्रतिबिंब (कैलिडोस्कोप)। मानव नेत्र की संरचना: कॉर्निया, परितारिका (Iris), पुतली, लेंस, तथा रेटिना (शलाकाएँ एवं शंकु)।',
    'What makes things visible, laws of reflection, regular and diffused reflection, reflected light can be reflected again, multiple images, kaleidoscope, sunlight, what is inside our eyes, care of eyes, visually impaired persons.',
    'ch13_light.html', ['Optics', 'Reflection', 'Human Eye', 'Kaleidoscope', 'Pyodide'], 110,
    [{'page_num': '177'}, {'page_num': '184'}, {'page_num': '190'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🔦 The Infinite Mirror Hall</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Magic Formula for Multiple Reflections</h3><p>When you stand between two mirrors angled at each other, your image multiplies! When two mirrors are placed at an angle \(\\theta\), the number of images formed is \(n = \\frac{360^\\circ}{\\theta} - 1\). At \(90^\\circ\), you see 3 images. At \(60^\\circ\), you see 5 images. And when two mirrors face each other completely parallel (\(\\theta = 0^\\circ\)), they reflect each other back and forth into <strong>infinite visual tunnels</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔦 Kaleidoscope Ka Kamal</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Kanch Ke Tukdon Se Bante Khoobsurat Patterns</h3><p>Kaleidoscope mein 3 rectangular plane mirrors ko 60° ke angle par jod kar prism banate hain. Andar gire huye choodi ke chamakdaar tukde multiple reflections se aisi symmetrical design banate hain jo kabhi dohraayi nahi jaati!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔦 रेटिना की संवेदी कोशिकाएँ</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">शंकु (Cones) और शलाकाएँ (Rods)</h3><p>रेटिना में दो प्रकार की प्रकाश संवेदी कोशिकाएँ होती हैं: <strong>शंकु (Cones)</strong> जो तीव्र प्रकाश और रंगों के प्रति संवेदनशील होते हैं, तथा <strong>शलाकाएँ (Rods)</strong> जो मंद प्रकाश के प्रति संवेदनशील होते हैं। उल्लू रात में देख सकता है क्योंकि उसकी आँखों में शलाकाएँ अत्यधिक होती हैं।</p></div>""",
    [
        make_page_marker('179', '13.2 Laws of Reflection'),
        make_theorem_box('The Two Laws of Reflection:', '1. The angle of incidence is equal to the angle of reflection: $$\\mathbf{\\angle i = \\angle r}$$<br>2. The incident ray, the normal at the point of incidence, and the reflected ray all lie in the <strong>same plane</strong>.<br>• Multiple images formula: $$n = \\left(\\frac{360^\\circ}{\\theta}\\right) - 1$$'),
        make_summary_box([
            'Regular reflection takes place from smooth polished surfaces; diffused reflection from rough surfaces.',
            'Braille system allows visually impaired persons to read and write using raised dot patterns.'
        ])
    ],
    """# Number of Multiple Images Formed by Inclined Mirrors
# Formula: n = (360 / theta) - 1
angles = [120, 90, 72, 60, 45, 30]

print(f"{'Angle Between Mirrors':<25} | {'Number of Images Formed'}")
print("-" * 50)
for th in angles:
    n_images = int(360 / th) - 1
    print(f"{th:>15}°               | {n_images:>10} images")
""",
    "If two plane mirrors are placed mutually perpendicular (at an angle of 90°), how many images of an object are formed?",
    "3 images (n = 360/90 - 1 = 4 - 1 = 3)",
    "4 images",
    "A",
    "Correct! Using n = (360/90) - 1 = 4 - 1 = 3 images.",
    "Incorrect. n = (360/θ) - 1 = 4 - 1 = 3."
    , True, '../../../labs/3d_light_prism.html'
)
''')

        # ==============================================================================
        # CLASS 8 SOCIAL SCIENCE (8 Chapters)
        # ==============================================================================
        f.write('''
# ==============================================================================
# CLASS 8 SOCIAL SCIENCE (8 Chapters)
# ==============================================================================
''')

        # 1. Trade to Territory
        f.write(r'''
add_c8(
    'c8_ss_01', 'social', 'History 02', 'From Trade to Territory: Company Power', 'व्यापार से साम्राज्य तक', 'hess302', 'Pages 9 – 24', 8,
    'From the 1757 Battle of Plassey to the Doctrine of Lapse, the East India Company transitioned from a tea-trading monopoly to an imperial ruler.',
    '1757 mein Battle of Plassey mein Robert Clive ne Sirajuddaulah ko hara kar Bengal par qabza kiya. Subsidiary Alliance aur Doctrine of Lapse se Company ne poore Bharat par kabza kiya.',
    'व्यापार से साम्राज्य तक: ईस्ट इंडिया कंपनी का आगमन। 1757 का प्लासी का युद्ध और 1764 का बक्सर का युद्ध। लॉर्ड वेलेजली की सहायक संधि (Subsidiary Alliance) तथा डलहौजी की विलय नीति (Doctrine of Lapse)।',
    'East India Company comes east, trade leads to battles, Battle of Plassey, company officials become nabobs, company rule expands, tipu sultan, war with Marathas, claim to paramountcy, Doctrine of Lapse.',
    'ch02_trade_to_territory.html', ['Colonial History', 'Battle of Plassey', 'Doctrine of Lapse', 'Pyodide'], 120,
    [{'page_num': '9'}, {'page_num': '14'}, {'page_num': '20'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⚔️ The Battle of Plassey (1757)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Treachery Won an Empire in Mango Groves</h3><p>On 23 June 1757, Robert Clive faced the 50,000-strong army of Nawab Sirajuddaulah at Plassey (Palashi) near the Bhagirathi river. Clive had only 3,000 troops, but he had secretly bribed the Nawab's commander-in-chief, Mir Jafar, promising him the throne. Mir Jafar kept his soldiers idle during the battle, the Nawab was routed, and a private British joint-stock trading company suddenly became the master of Bengal!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚔️ Dalhousie Ki Vilay Neeti</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Doctrine of Lapse: Bina Waris Wali Riyasat Hamaari!</h3><p>Lord Dalhousie ne kanoon banaya ki agar kisi raja ki apni sagi aulad (natural male heir) nahi hai, toh wo kisi ko adopt karke raja nahi bana sakta; uski poori riyasat Company raj mein mila li jayegi! Isise Satara, Sambalpur, Udaipur, Nagpur aur Jhansi ko hadap liya gaya!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚔️ टीपू सुल्तान: मैसूर का शेर</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">चार आंग्ल-मैसूर युद्ध</h3><p>हैदर अली और टीपू सुल्तान ने फ्रांसीसियों की मदद से आधुनिक सेना बनाई और कंपनी के व्यापार पर रोक लगाई। 1799 में चौथे आंग्ल-मैसूर युद्ध (श्रीरंगपट्टनम की लड़ाई) में टीपू सुल्तान लड़ते हुए वीरगति को प्राप्त हुए।</p></div>""",
    [
        make_page_marker('12', '2.2 The Battle of Plassey & Buxar'),
        make_theorem_box('Key Colonial Expansion Mechanisms:', '• <strong>1757 Battle of Plassey:</strong> First major military victory for the Company in India.<br>• <strong>1764 Battle of Buxar:</strong> Treaty of Allahabad (1765) granted the Company the <em>Diwani</em> (right to collect revenue) of Bengal, Bihar, and Orissa.<br>• <strong>Subsidiary Alliance (Wellesley):</strong> Indian rulers had to disband their armies and pay for British subsidiary troops.<br>• <strong>Doctrine of Lapse (Dalhousie):</strong> Kingdoms without direct male heirs annexed by the Company.'),
        make_summary_box([
            'By 1857, the Company exercised direct rule over 63% of India\'s territory and 78% of its population.',
            'Supreme military power and economic drain turned India from a textile exporter into a raw material colony.'
        ])
    ],
    """# Territorial Annexations under Doctrine of Lapse (1848-1856)
annexations = [
    (1848, "Satara"),
    (1850, "Sambalpur"),
    (1852, "Udaipur"),
    (1853, "Nagpur"),
    (1854, "Jhansi (Rani Lakshmibai's kingdom)"),
    (1856, "Awadh (annexed on pretext of 'misgovernance')")
]

print("Chronology of Annexations under Dalhousie's Doctrine of Lapse:")
for year, state in annexations:
    print(f"  [{year}] {state}")
""",
    "Which Governor-General devised the 'Doctrine of Lapse' policy to annex Indian princely states?",
    "Lord Dalhousie",
    "Lord Cornwallis",
    "A",
    "Correct! Lord Dalhousie devised the Doctrine of Lapse, annexing states like Satara, Sambalpur, and Jhansi.",
    "Incorrect. Lord Cornwallis established the Permanent Settlement, not the Doctrine of Lapse."
)
''')

        # 2. When People Rebel: 1857 and After
        f.write(r'''
add_c8(
    'c8_ss_02', 'social', 'History 05', 'When People Rebel: 1857 and After', 'जब जनता बगावत करती है: 1857 और उसके बाद', 'hess305', 'Pages 51 – 66', 8,
    'The 1857 Great Rebellion united sepoys, dispossessed rulers (Rani Lakshmibai, Nana Saheb), and peasants, ending the East India Company and ushering the British Crown.',
    'Meerut ke sepoyon ne greased cartridges ke khilaf b baghawat shuru ki. Bahadur Shah Zafar ko Shahenshah-e-Hindustan chuna gaya. Rani Lakshmibai Jhansi mein veerta se ladi.',
    '1857 का प्रथम स्वतंत्रता संग्राम: 29 मार्च 1857 को बैरकपुर में मंगल पांडे का विद्रोह। 10 मई 1857 को मेरठ छावनी से क्रांति का बिगुल। बहादुर शाह ज़फर, रानी लक्ष्मीबाई, नाना साहेब, और कुँवर सिंह। 1858 का भारत सरकार अधिनियम।',
    'Policies and the people, nawabs lose power, peasants and sepoys, responses to reforms, a mutiny becomes a popular rebellion, from Meerut to Delhi, the rebellion spreads, company fights back, after the rebellion.',
    'ch05_when_people_rebel_1857.html', ['1857 Rebellion', 'Mangal Pandey', 'Rani Lakshmibai', 'Pyodide'], 120,
    [{'page_num': '51'}, {'page_num': '56'}, {'page_num': '62'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🛡️ The Midnight Ride to Delhi</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">10 May 1857: The Spark in Meerut</h3><p>On the sultry evening of 10 May 1857, Indian sepoys in Meerut mutinied, broke open jail doors to free comrades punished for refusing greased cartridges, and galloped all night towards Delhi. At dawn, they crossed the Yamuna bridge, entered the Red Fort, and proclaimed the aging Mughal Emperor Bahadur Shah Zafar as the <strong>Emperor of all Hindustan</strong>! The spark leaped into a raging prairie fire across northern India!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🛡️ Rani Lakshmibai Ka Junoon</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">"Main Meri Jhansi Nahi Doongi!"</h3><p>Jab British army ne Jhansi ko ghera, toh Rani Lakshmibai ne apne chote bete Damodar Rao ko peeth par baandha aur talwar lekar yuddh-kshetra mein kood padi! Gwalior ke pas ladte huye unki veergati ne unhe azadi ke sangharsh ka amar prateek bana diya!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🛡️ 1858 का भारत सरकार अधिनियम</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">ईस्ट इंडिया कंपनी के शासन का अंत</h3><p>1857 के विद्रोह के बाद ब्रिटिश संसद ने 1858 का अधिनियम पारित किया जिसके द्वारा ईस्ट इंडिया कंपनी से सत्ता छीनकर <strong>ब्रिटिश क्राउन (महारानी विक्टोरिया)</strong> के हाथों में सौंप दी गई। गवर्नर-जनरल को 'वायसराय' की उपाधि दी गई।</p></div>""",
    [
        make_page_marker('53', '5.2 A Mutiny Becomes a Popular Rebellion'),
        make_theorem_box('Key Leaders and Centres of the 1857 Rebellion:', '• <strong>Delhi:</strong> Bahadur Shah Zafar & General Bakht Khan.<br>• <strong>Kanpur:</strong> Nana Saheb & Tantia Tope.<br>• <strong>Jhansi:</strong> Rani Lakshmibai.<br>• <strong>Lucknow:</strong> Begum Hazrat Mahal & Birjis Qadr.<br>• <strong>Bihar (Arrah):</strong> Kunwar Singh (80-year-old zamindar).<br>• <strong>Faizabad:</strong> Maulvi Ahmadullah Shah.'),
        make_summary_box([
            'Queen Victoria\'s 1858 Proclamation promised no further territorial annexations.',
            'Proportion of European soldiers in the army was increased to prevent future mutinies.'
        ])
    ],
    """# 1857 Rebellion Epicenters and Leaders
rebellion_map = {
    "Delhi": "Bahadur Shah Zafar & Bakht Khan",
    "Jhansi": "Rani Lakshmibai",
    "Kanpur": "Nana Saheb & Tantia Tope",
    "Lucknow": "Begum Hazrat Mahal",
    "Bihar (Arrah)": "Kunwar Singh",
    "Faizabad": "Maulvi Ahmadullah Shah"
}

print("Major Centers and Leadership of 1857 Uprising:")
for city, leader in rebellion_map.items():
    print(f"  {city:<16} : Led by {leader}")
""",
    "Who was proclaimed as the leader and Emperor of India by the rebellious sepoys in May 1857?",
    "Bahadur Shah Zafar",
    "Nana Saheb",
    "A",
    "Correct! The sepoys rallied around the last Mughal Emperor, Bahadur Shah Zafar, as the symbolic head of India.",
    "Incorrect. Nana Saheb led the rebellion in Kanpur, not Delhi."
)
''')

        # 3. Women, Caste and Reform
        f.write(r'''
add_c8(
    'c8_ss_03', 'social', 'History 07', 'Women, Caste and Reform', 'महिलाएँ, जाति एवं सुधार', 'hess307', 'Pages 79 – 94', 8,
    'Raja Ram Mohan Roy banned Sati in 1829! Ishwar Chandra Vidyasagar championed widow remarriage, and Jyotirao Phule fought Brahmanical caste hegemony.',
    'Raja Ram Mohan Roy ne Sati pratha ban karwayi, Vidyasagar ne vidhwa vivah (widow remarriage) kanoon banwaya, aur Jyotirao Phule ne Gulamgiri kitaab likhi.',
    'सती प्रथा का अंत (1829, राजा राममोहन राय)। ईश्वर चंद्र विद्यासागर और विधवा पुनर्विवाह अधिनियम (1856)। ज्योतिराव फुले (सत्यशोधक समाज और \'गुलामगीरी\')। डॉ. बी.आर. आंबेडकर का मंदिर प्रवेश आंदोलन (1927)।',
    'Working for change, changing the lives of widows, girls begin going to school, women write about women, caste and social reform, non-Brahman movement.',
    'ch07_women_caste_reform.html', ['Social Reformers', 'Abolition of Sati', 'Jyotirao Phule', 'Pyodide'], 110,
    [{'page_num': '79'}, {'page_num': '84'}, {'page_num': '90'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📚 Raja Ram Mohan Roy & The Pyre of Reason</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1829: Ending the Barbarism of Sati</h3><p>In early 19th-century Bengal, young widows were often forced onto their deceased husbands' burning funeral pyres under the religious pretext of 'Sati'. Polymath Raja Ram Mohan Roy was horrified when his own sister-in-law was forced into Sati. He published tracts using ancient Sanskrit scriptures to prove that Sati had zero religious sanction! In 1829, Governor-General William Bentinck officially banned Sati by law!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📚 Jyotirao Aur Savitribai Phule</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Ladkiyon Ke Liye Pehla School</h3><p>Pune mein 1848 mein Jyotirao Phule aur unki patni Savitribai Phule ne lower-caste ladkiyon ke liye school khola. Log unpar gobar aur keechad phenkte the, par wo ruki nahi! Jyotirao ne 1873 mein 'Gulamgiri' likhi aur American Black slaves aur Indian Shudras ke sangharsh ko joda!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📚 जाति उन्मूलन एवं पेरियार</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">आत्मसम्मान आंदोलन (Self-Respect Movement)</h3><p>दक्षिण भारत में ई.वी. रामास्वामी नायकर (पेरियार) ने आत्मसम्मान आंदोलन चलाया। उन्होंने तर्क दिया कि अछूत प्राचीन द्रविड़ संस्कृति के सच्चे उत्तराधिकारी हैं और उन्होंने सामाजिक समानता के लिए संघर्ष किया।</p></div>""",
    [
        make_page_marker('81', '7.2 Changing the Lives of Widows & Women\'s Education'),
        make_theorem_box('Great Social Reform Acts in India:', '• <strong>1829:</strong> Sati Abolition Act passed under William Bentinck.<br>• <strong>1856:</strong> Hindu Widows\' Remarriage Act championed by Ishwar Chandra Vidyasagar.<br>• <strong>1873:</strong> Jyotirao Phule founded <em>Satyashodhak Samaj</em> and wrote <em>Gulamgiri</em>.<br>• <strong>1929:</strong> Child Marriage Restraint Act passed (minimum age 18 for boys, 14 for girls).<br>• <strong>1927–1935:</strong> Dr. B.R. Ambedkar led temple entry movements.'),
        make_summary_box([
            'Begum Rokeya Sakhawat Hossain started schools for Muslim girls in Patna and Calcutta.',
            'Tarabai Shinde published Stripurushtulna (1882) criticizing social differences between men and women.'
        ])
    ],
    """# Timeline of Indian Social Reform Movements
reforms = [
    (1828, "Brahmo Samaj founded by Raja Ram Mohan Roy"),
    (1829, "Sati legally banned and declared culpable homicide"),
    (1848, "First school for girls started in Pune by Phules"),
    (1856, "Widow Remarriage Act legally recognized"),
    (1873, "Satyashodhak Samaj founded by Jyotirao Phule"),
    (1875, "Arya Samaj founded by Swami Dayanand Saraswati"),
    (1927, "Temple Entry Movement led by Dr. B.R. Ambedkar")
]

for year, event in reforms:
    print(f"[{year}] {event}")
""",
    "In which year was the practice of Sati officially banned in British India through the efforts of Raja Ram Mohan Roy?",
    "1829",
    "1857",
    "A",
    "Correct! Regulation XVII of 1829 declared the practice of Sati illegal and punishable by criminal courts.",
    "Incorrect. Sati was abolished in 1829 under Lord William Bentinck."
)
''')

        # 4. Making of National Movement
        f.write(r'''
add_c8(
    'c8_ss_04', 'social', 'History 08', 'The Making of the National Movement', 'राष्ट्रीय आंदोलन का संघटन: 1870 के दशक से 1947 तक', 'hess308', 'Pages 95 – 116', 8,
    'From the founding of the Indian National Congress in 1885 to Mahatma Gandhi’s Non-Cooperation, Dandi Salt March, and Quit India 1942.',
    '1885 mein Congress bani. Moderates (petition wale) aur Radicals (Tilak: Swaraj mera janmasiddha adhikar hai) aaye. Mahatma Gandhi ne Satyagraha, Dandi March aur Bharat Chhodo Andolan se azaadi dilayi.',
    'राष्ट्रीय आंदोलन (1870-1947): 1885 में भारतीय राष्ट्रीय कांग्रेस की स्थापना। 1905 का बंगाल विभाजन और स्वदेशी आंदोलन। महात्मा गांधी का आगमन, असहयोग आंदोलन (1920-22), सविनय अवज्ञा (दांडी मार्च 1930), तथा भारत छोड़ो आंदोलन (1942)।',
    'The emergence of nationalism, a nation in the making, freedom is our birth right, the advent of Mahatma Gandhi, rowlatt satyagraha, non-cooperation movement, civil disobedience, dandi march, quit india, towards partition.',
    'ch08_national_movement.html', ['National Movement', 'Mahatma Gandhi', 'Dandi March', 'Quit India', 'Pyodide'], 120,
    [{'page_num': '95'}, {'page_num': '104'}, {'page_num': '112'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🇮🇳 The Pinch of Salt That Shook an Empire</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">12 March – 6 April 1930: The Dandi March</h3><p>The British salt tax struck the poorest villager: making salt from seawater was a criminal offense! On 12 March 1930, 61-year-old Mahatma Gandhi walked 240 miles from Sabarmati Ashram to the coastal village of Dandi with 78 followers. On the morning of 6 April, he bent down, picked up a handful of natural salt crust, and broke the British monopoly. Millions across India followed, shaking the colonial empire to its foundation!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🇮🇳 Tilak Ka Naara</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">"Swaraj Mera Janmasiddha Adhikar Hai!"</h3><p>Bal Gangadhar Tilak, Bipin Chandra Pal aur Lala Lajpat Rai (Lal-Bal-Pal) ne British sarkar se bheekh maangne ke bajaye Swadeshi aur Boycott ka rasta chuna. Tilak ne garajte huye kaha: <em>"Swaraj is my birthright and I shall have it!"</em></p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🇮🇳 भारत छोड़ो आंदोलन (1942)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">"करो या मरो" (Do or Die)</h3><p>अगस्त 1942 में महात्मा गांधी ने मुंबई के गोवालिया टैंक मैदान से 'भारत छोड़ो' (Quit India) आंदोलन शुरू किया और देशवासियों को "करो या मरो" का अमर मंत्र दिया। 15 अगस्त 1947 को भारत स्वतंत्र हुआ।</p></div>""",
    [
        make_page_marker('102', '8.3 The Advent of Mahatma Gandhi & Major Mass Movements'),
        make_theorem_box('Key Mass Movements of the Indian National Struggle:', '• <strong>1919 Rowlatt Satyagraha:</strong> Protesting detention without trial; followed by Jallianwala Bagh massacre (13 April 1919).<br>• <strong>1920–1922 Non-Cooperation Movement:</strong> Surrender of titles, boycott of foreign cloth and schools; halted after Chauri Chaura.<br>• <strong>1930 Civil Disobedience Movement:</strong> Commenced with historic Dandi Salt March.<br>• <strong>1942 Quit India Movement:</strong> Mass uprising with call "Do or Die".'),
        make_summary_box([
            'Subhas Chandra Bose formed the Indian National Army (INA) with slogan "Delhi Chalo".',
            'Bhagat Singh declared "Inquilab Zindabad" and sacrificed his life at age 23 for liberation of working masses.'
        ])
    ],
    """# Major Landmarks of Indian Independence Struggle
landmarks = [
    (1885, "Indian National Congress formed in Bombay (72 delegates)"),
    (1905, "Partition of Bengal by Lord Curzon triggers Swadeshi Movement"),
    (1915, "Mahatma Gandhi returns to India from South Africa"),
    (1919, "Rowlatt Act and Jallianwala Bagh massacre"),
    (1920, "Non-Cooperation Movement launched"),
    (1930, "Dandi Salt March launches Civil Disobedience"),
    (1942, "Quit India Movement launched ('Do or Die')"),
    (1947, "India achieves Independence on 15 August")
]

for year, event in landmarks:
    print(f"[{year}] {event}")
""",
    "Who gave the famous slogan 'Swaraj is my birthright and I shall have it'?",
    "Bal Gangadhar Tilak",
    "Gopal Krishna Gokhale",
    "A",
    "Correct! Bal Gangadhar Tilak coined the fiery rallying cry of early Indian nationalism.",
    "Incorrect. Gokhale was a moderate leader; Tilak coined the slogan."
)
''')

        # 5. Resources
        f.write(r'''
add_c8(
    'c8_ss_05', 'social', 'Geography 01', 'Resources', 'संसाधन', 'hess101', 'Pages 1 – 8', 6,
    'Anything that satisfies human need has utility and value! Natural, human-made, and human resources drive sustainable development.',
    'Har wo cheez jo insaan ki zaroorat poori kare wo Resource hai. Renewable resources (dhoop, hawa) khatam nahi hote, par Non-renewable (petrol, koyla) limited hain.',
    'संसाधन: प्राकृतिक, मानव-निर्मित तथा मानव संसाधन। नवीकरणीय (सोना, सौर ऊर्जा) एवं अनवीकरणीय (कोयला, पेट्रोलियम)। सतत पोषणीय विकास (Sustainable Development)।',
    'Types of resources, natural resources, potential and actual resources, renewable and non-renewable, human made resources, human resources, conserving resources, sustainable development.',
    'ch01_resources.html', ['Geography', 'Renewable Resources', 'Sustainability', 'Pyodide'], 90,
    [{'page_num': '1'}, {'page_num': '4'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌍 The Value of Raindrops and Wind</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Utility Makes an Object a Resource</h3><p>200 years ago, roaring high-speed coastal winds were simply a nuisance that tore down umbrellas. Today, giant 100-meter wind turbines convert those same gusts into clean electricity to power entire cities! Wind had utility all along, but technology transformed it into an <strong>actual renewable resource</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌍 Sustainable Development Ka Niyam</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Bhavishya Ke Bachon Ka Haq Mat Cheeno!</h3><p>Sustainable Development ka matlab hai: resources ko is tarah use karo ki aaj ki zarooratein bhi poori ho jayein aur aane wali peedhiyon (future generations) ke liye bhi bacha rahe! Reduce, Reuse, Recycle (3 R's) iska basic funda hai.</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌍 मानव संसाधन (Human Resource)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">सर्वोत्तम संसाधन कौन सा है?</h3><p>लोग और उनका ज्ञान, कौशल तथा प्रौद्योगिकी ही अन्य पदार्थों को संसाधन बनाते हैं, अतः मनुष्य स्वयं सबसे महत्वपूर्ण संसाधन (Human Resource) है।</p></div>""",
    [
        make_page_marker('2', '1.1 Types of Resources'),
        make_theorem_box('Resource Classifications:', '• <strong>Renewable Resources:</strong> Those which get renewed or replenished quickly (Solar, wind energy).<br>• <strong>Non-Renewable Resources:</strong> Those which have limited stock; once exhausted may take thousands of years to renew (Coal, petroleum, natural gas).<br>• <strong>Sustainable Development:</strong> Carefully utilizing resources so that besides meeting the requirements of the present, it also takes care of future generations.'),
        make_summary_box([
            'Utility and usability make a substance a resource.',
            'Conserving resources means using them carefully and giving them time to get renewed.'
        ])
    ],
    """# Resource Depletion Model (Non-Renewable vs Renewable)
current_reserves_oil = 1500  # Billion barrels
annual_consumption = 35      # Billion barrels/year

years_left = current_reserves_oil / annual_consumption
print(f"Global Proven Crude Oil Reserves: ~{current_reserves_oil} Billion Barrels")
print(f"Annual Global Consumption: ~{annual_consumption} Billion Barrels/year")
print(f"Years of Reserves Remaining at Current Rate: {years_left:.1f} years!")
print("Conclusion: Urgent necessity of transitioning to Renewable Solar & Wind energy!")
""",
    "What is the concept of balancing our present resource needs while conserving for future generations called?",
    "Sustainable Development",
    "Resource Depletion",
    "A",
    "Correct! Sustainable development meets present requirements without compromising the future.",
    "Incorrect. Depletion means exhausting resources."
)
''')

        # 6. Agriculture and Industries
        f.write(r'''
add_c8(
    'c8_ss_06', 'social', 'Geography 03', 'Agriculture and Industries', 'कृषि एवं उद्योग', 'hess103', 'Pages 20 – 38', 6,
    'Primary farming feeds the nation while secondary industries transform raw iron ore and cotton into automobiles and textiles.',
    'Economic activities ke 3 types: Primary (kheti, machhli), Secondary (factories, manufacturing), aur Tertiary (transport, banking, IT). Jamshedpur steel hub hai aur Silicon Valley IT hub.',
    'आर्थिक क्रियाएँ: प्राथमिक (कृषि), द्वितीयक (उद्योग), तथा तृतीयक (सेवाएँ)। निर्वाह कृषि बनाम वाणिज्यिक कृषि। उद्योगों का वर्गीकरण (कच्चा माल, आकार, स्वामित्व)। जमशेदपुर (इस्पात) और सिलिकॉन वैली।',
    'Economic activities, farm system, types of farming (subsistence, commercial), major crops, agricultural development, classification of industries, factors affecting location, industrial regions, industrial disaster (Bhopal 1984), major industries distribution.',
    'ch03_agriculture_industries.html', ['Agriculture', 'Industries', 'Economic Sectors', 'Pyodide'], 110,
    [{'page_num': '20'}, {'page_num': '28'}, {'page_num': '34'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🏭 The Three Tiers of the Economy</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">From Wheat Grain to Packaged Biscuit</h3><p>Follow a biscuit to your kitchen table. A farmer grows golden wheat in Punjab: that is <strong>Primary Activity</strong> (extracting natural resources). A factory in Kanpur grinds the wheat, adds sugar, and bakes it into biscuits: that is <strong>Secondary Activity</strong> (manufacturing). A logistics truck transports it to stores and a bank processes the digital payment: that is <strong>Tertiary Activity</strong> (services)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏭 Jamshedpur Ka Tata Steel</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Steel Factory Kahan Lagti Hai?</h3><p>1907 mein Jamshedji Tata ne Sakchi (Jamshedpur) mein TISCO banayi. Kyon? Kyonki wahan paas mein hi koyla (Jharia), loha (Mayurbhanj), paani (Subarnarekha river) aur railway line sab aasaani se mil gaya! Factory hamesha raw material aur transport ke paas lagti hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏭 सूचना प्रौद्योगिकी (Information Technology)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">बेंगलुरु और सिलिकॉन वैली (कैलिफ़ोर्निया)</h3><p>ज्ञान आधारित उद्योगों में भौगोलिक दूरी समाप्त हो गई है। जब कैलिफ़ोर्निया में शाम होती है, तो बेंगलुरु में सुबह का कार्य प्रारंभ हो जाता है, जिससे सॉफ्टवेयर विकास 24 घंटे लगातार चलता है।</p></div>""",
    [
        make_page_marker('25', '3.2 Types of Farming & Major Crops'),
        make_theorem_box('Economic Sectors & Industry Classification:', '• <strong>Primary:</strong> Agriculture, fishing, mining.<br>• <strong>Secondary:</strong> Processing, manufacturing (Steel, cotton textiles).<br>• <strong>Tertiary:</strong> Services (Banking, transport, insurance, education).<br>• <strong>Industry Sizing:</strong> Cottage (handicrafts), Small-Scale (capital < ₹1 crore), Large-Scale (Automobiles, Iron & Steel).'),
        make_summary_box([
            'Subsistence farming satisfies family needs with low technology; commercial farming produces for global sale.',
            'Information Technology hubs are located in Silicon Valley (California) and Bengaluru (India).'
        ])
    ],
    """# Three Sectors of the Economy Model
sectors = {
    "Primary (Agriculture/Extraction)": ["Wheat farming", "Iron ore mining", "Dairy fishing"],
    "Secondary (Manufacturing/Industry)": ["Steel smelting", "Cloth weaving", "Car assembly"],
    "Tertiary (Services & Trade)": ["Railway freight", "Retail banking", "Software engineering"]
}

for sec, examples in sectors.items():
    print(f"{sec}:")
    for ex in examples:
        print(f"  • {ex}")
""",
    "In which economic sector is the manufacturing of steel and cotton textile classified?",
    "Secondary sector",
    "Primary sector",
    "A",
    "Correct! Manufacturing and processing raw materials into finished goods constitutes the secondary sector.",
    "Incorrect. Farming and mining belong to the primary sector."
)
''')

        # 7. The Indian Constitution & Secularism
        f.write(r'''
add_c8(
    'c8_ss_07', 'social', 'Civics 01', 'The Indian Constitution & Secularism', 'भारतीय संविधान एवं धर्मनिरपेक्षता', 'hess401', 'Pages 1 – 18', 6,
    'The Indian Constitution curbs majoritarian tyranny through Fundamental Rights, separation of powers, federalism, and principled secularism.',
    'Samvidhan kisi bhi majority community ko minority par dabdaba banane se rokta hai! Secularism ka matlab hai ki desh ka koi sarkari religion nahi hoga, sabhi dharm barabar honge.',
    'भारतीय संविधान: संघवाद (Federalism), शक्तियों का बँटवारा (विधायिका, कार्यपालिका, न्यायपालिका), मौलिक अधिकार (समानता, स्वतंत्रता, शोषण के विरुद्ध अधिकार, धार्मिक स्वतंत्रता)। धर्मनिरपेक्षता (Secularism)।',
    'Why does a country need a constitution, key features of Indian constitution (federalism, parliamentary form, separation of powers, fundamental rights, secularism), what is secularism, Indian secularism.',
    'ch01_indian_constitution.html', ['Constitution', 'Fundamental Rights', 'Secularism', 'Pyodide'], 100,
    [{'page_num': '1'}, {'page_num': '8'}, {'page_num': '14'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ The Rules of the Football Game</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Every Society Needs Written Rules</h3><p>Imagine playing football without rules. If a defender picks up the ball with their hands and runs into the goal, the game degenerates into a riot! A <strong>Constitution</strong> is the fundamental rulebook of a nation. It prevents the tyranny of the majority over minorities, restrains leaders from abusing police power, and guarantees individual human dignity!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ Shaktio Ka Batwara (Separation of Powers)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Teen Khambhe: Legislature, Executive, Judiciary</h3><p>Koi ek insaan dictator na ban jaye, isiliye powers 3 hisson mein baanti gayi hain: <strong>Legislature</strong> kanoon banata hai (Parliament), <strong>Executive</strong> kanoon laagu karta hai (PM, Ministers, Police), aur <strong>Judiciary</strong> (Courts) dekhti hai ki kanoon Samvidhan ke mutabiq hai ya nahi!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ भारतीय धर्मनिरपेक्षता (Secularism)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">सैद्धांतिक दूरी (Principled Distance)</h3><p>भारतीय राज्य का अपना कोई आधिकारिक धर्म नहीं है। राज्य किसी एक धर्म को बढ़ावा नहीं देता और न ही नागरिकों में धर्म के आधार पर भेदभाव करता है।</p></div>""",
    [
        make_page_marker('11', '1.3 Fundamental Rights in the Indian Constitution'),
        make_theorem_box('The 6 Fundamental Rights in Indian Constitution:', '1. <strong>Right to Equality:</strong> Equality before law; abolition of untouchability.<br>2. <strong>Right to Freedom:</strong> Speech, assembly, movement, occupation.<br>3. <strong>Right against Exploitation:</strong> Prohibits trafficking, forced labor, and child labor.<br>4. <strong>Right to Freedom of Religion:</strong> Practice and propagate any religion.<br>5. <strong>Cultural and Educational Rights:</strong> Minorities can preserve culture and set up institutions.<br>6. <strong>Right to Constitutional Remedies:</strong> Right to move High Court or Supreme Court to protect rights (Heart and soul of Constitution).'),
        make_summary_box([
            'Federalism refers to the existence of more than one level of government (Centre, State, Panchayats).',
            'Indian secularism practices principled distance, intervening when necessary (e.g. banning untouchability).'
        ])
    ],
    """# Fundamental Rights Catalog
rights = [
    ("Right to Equality", "Articles 14-18", "No discrimination on religion, caste, sex"),
    ("Right to Freedom", "Articles 19-22", "Speech, expression, peaceful assembly"),
    ("Right against Exploitation", "Articles 23-24", "Prohibits child labor under age 14"),
    ("Freedom of Religion", "Articles 25-28", "Conscience and free profession of faith"),
    ("Cultural & Educational", "Articles 29-30", "Minority cultural preservation"),
    ("Constitutional Remedies", "Article 32", "Enforcement of rights via Supreme Court writs")
]

for name, arts, desc in rights:
    print(f"{name:<28} | {arts:<14} | {desc}")
""",
    "Which article of the Indian Constitution was described by Dr. B.R. Ambedkar as the 'heart and soul of the Constitution'?",
    "Right to Constitutional Remedies (Article 32)",
    "Right to Equality (Article 14)",
    "A",
    "Correct! Article 32 gives citizens the right to petition the Supreme Court directly if Fundamental Rights are violated.",
    "Incorrect. Article 32 (Constitutional Remedies) is the heart and soul of the Constitution."
    , True, '../../../labs/game_federalism_scale.html'
)
''')

        # 8. Judiciary and Social Justice
        f.write(r'''
add_c8(
    'c8_ss_08', 'social', 'Civics 04', 'Judiciary and Social Justice', 'न्यायपालिका एवं सामाजिक न्याय', 'hess404', 'Pages 45 – 60', 6,
    'The integrated independent judiciary: Supreme Court, High Courts, Subordinate courts, and Public Interest Litigation (PIL) protecting human rights.',
    'Judiciary sarkar se bilkul aazad hoti hai taaki nishpaksh faisla de sake! PIL (Public Interest Litigation) ke zariye aam janta gareebon ke adhikar ke liye seedha court ja sakti hai.',
    'न्यायपालिका: स्वतंत्र न्यायपालिका की भूमिका। एकीकृत न्यायिक व्यवस्था (सर्वोच्च न्यायालय, उच्च न्यायालय, अधीनस्थ न्यायालय)। जनहित याचिका (PIL - Public Interest Litigation)। आपराधिक न्याय प्रणाली।',
    'What is the role of the judiciary, what is an independent judiciary, structure of courts in India, different branches of the legal system (civil vs criminal), does everyone have access to the courts, Public Interest Litigation.',
    'ch04_judiciary_justice.html', ['Judiciary', 'Supreme Court', 'PIL', 'Rule of Law', 'Pyodide'], 100,
    [{'page_num': '45'}, {'page_num': '50'}, {'page_num': '56'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ The Midnight Postcard to the Chief Justice</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1980s: The Revolution of Public Interest Litigation (PIL)</h3><p>Until 1980, only a person who was personally wronged could approach a court. If bonded laborers were locked in stone quarries without pay, they could never afford lawyers to file petitions. In the 1980s, the Supreme Court introduced <strong>Public Interest Litigation (PIL)</strong>: any public-spirited citizen can file a petition on behalf of victims! Even an ordinary postcard or letter addressed to the Chief Justice is treated as a valid writ petition!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ Mid-Day Meal Ka Adalat Faisla</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Article 21: Right to Life Ka Matlab Right to Food!</h3><p>2001 mein Rajasthan mein sookha pada aur godam anaj se bhare the jabki log bhookhe mar rahe the. PUCL ne Supreme Court mein PIL dali. Court ne faisla diya ki Article 21 (Right to Life) mein <strong>Right to Food</strong> shamil hai aur sabhi sarkari schools mein bacchon ko garam paka hua Mid-Day Meal dena anivarya kiya!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ एकीकृत न्यायिक व्यवस्था (Integrated Judiciary)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अपील की व्यवस्था (Appellate System)</h3><p>भारत में एकीकृत न्यायिक ढाँचा है। यदि किसी व्यक्ति को लगता है कि अधीनस्थ न्यायालय का फैसला सही नहीं है, तो वह उच्च न्यायालय (High Court) और अंततः सर्वोच्च न्यायालय (Supreme Court) में अपील कर सकता है। सर्वोच्च न्यायालय का फैसला सभी निचली अदालतों पर बाध्यकारी होता है।</p></div>""",
    [
        make_page_marker('48', '4.2 Structure of Courts in India'),
        make_theorem_box('Three-Tier Court Pyramid in India:', '1. <strong>Supreme Court of India (New Delhi):</strong> Headed by Chief Justice of India; decisions binding on all courts.<br>2. <strong>High Courts:</strong> Top court of each State.<br>3. <strong>District & Subordinate Courts:</strong> Located in districts and tehsils presided over by District Judges.<br>• <strong>Civil Law:</strong> Deals with harm or injury to rights of individuals (property disputes, divorce).<br>• <strong>Criminal Law:</strong> Deals with conduct that law defines as offences (theft, murder, harassment). Begins with FIR.'),
        make_summary_box([
            'Independent judiciary is guaranteed because judges are difficult to remove and their salaries are charged to Consolidated Fund.',
            'Article 39A obligates the State to provide free legal aid to poor citizens.'
        ])
    ],
    """# Structure of Indian Judiciary
court_structure = [
    ("Supreme Court", "Apex Court (New Delhi)", "Decisions binding on all Indian courts"),
    ("High Courts (25 total)", "State Apex Courts", "Jurisdiction over states and union territories"),
    ("District Courts", "District Level", "Civil & Criminal trials; District & Sessions Judge"),
    ("Subordinate Courts", "Tehsil/Munsif Level", "First-instance local adjudication")
]

print("Pyramidal Hierarchy of Indian Judiciary:")
for level, jurisdiction, note in court_structure:
    print(f"  {level:<22} | {jurisdiction:<24} | {note}")
""",
    "What legal innovation introduced in the 1980s allowed any citizen or organization to approach courts on behalf of the poor?",
    "Public Interest Litigation (PIL)",
    "First Information Report (FIR)",
    "A",
    "Correct! Public Interest Litigation (PIL) democratized access to justice for disadvantaged sections.",
    "Incorrect. FIR is a police report; PIL is the judicial innovation."
)
''')

        f.write('''
print(f"Class 8 complete data successfully generated with {len(C8_DATA)} chapters.")
''')

    print(f"Generator created {OUT_FILE}")

if __name__ == '__main__':
    build_c8()
