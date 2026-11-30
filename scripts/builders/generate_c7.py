#!/usr/bin/env python3
"""
Generator for Class 7 Complete Authentic Curriculum Data (34 Chapters)
Writes scripts/curriculum/data_c7.py with:
- 13 Math chapters (gemh101 to gemh113)
- 13 Science chapters (gesc101 to gesc113)
- 8 Social chapters (gess302, gess303, gess304, gess101, gess102, gess104, gess401, gess403)
"""

import os
import sys

OUT_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'curriculum', 'data_c7.py')

def build_c7():
    with open(OUT_FILE, 'w', encoding='utf-8') as f:
        f.write('''#!/usr/bin/env python3
"""
Class 7 Authentic NCERT Curriculum Data (34 Chapters)
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from curriculum_data_builder import (
    make_page_marker, make_theorem_box, make_activity_box,
    make_example_card, make_exercise_accordion, make_summary_box,
    build_ncert_official_html
)

C7_DATA = {}

def add_c7(cid, subj, num, title, title_hi, pdf_code, pdf_pages, total_ch, eli5_en, eli5_hinglish, eli5_hi, summary, fname, tags, xp, pages, story_en, story_hinglish, story_hi, blocks, code, quiz_q, opt_a, opt_b, correct, fb_good, fb_bad, has_lab=False, lab_url=""):
    C7_DATA[cid] = {
        'id': cid,
        'grade': 'class7',
        'gradeDisplay': 'Class 7',
        'subject': subj,
        'chapterNumber': num,
        'title': title,
        'title_hi': title_hi,
        'pdf_code': pdf_code,
        'pdf_pages': pdf_pages,
        'official_book_title': f"NCERT Class 7 {subj.capitalize()} (Official Textbook)",
        'total_chapters_in_book': total_ch,
        'eli5': eli5_en,
        'eli5_en': eli5_en,
        'eli5_hinglish': eli5_hinglish,
        'eli5_hi': eli5_hi,
        'summary': summary,
        'fname': fname,
        'path': f"modules/class7/{subj}/{fname}",
        'tags': tags,
        'xp': xp,
        'pages': pages,
        'has_lab': has_lab,
        'lab_url': lab_url,
        'story_en': story_en,
        'story_hinglish': story_hinglish,
        'story_hi': story_hi,
        'ncert_official': build_ncert_official_html('Class 7', subj, num, title, pdf_code, pdf_pages, blocks),
        'code': code,
        'quiz_q': quiz_q,
        'opt_a': opt_a,
        'opt_b': opt_b,
        'correct': correct,
        'fb_good': fb_good,
        'fb_bad': fb_bad
    }

# ==============================================================================
# CLASS 7 MATHEMATICS (13 Chapters: gemh101 - gemh113)
# ==============================================================================
''')

        # 1. Integers
        f.write(r'''
add_c7(
    'c7_m_01', 'math', 'Ch 01', 'Integers: Multiplication & Division', 'पूर्णांक', 'gemh101', 'Pages 1 – 28', 13,
    'Negative multiplied by negative yields positive! Rules of signs on number lines and distributive property: a x (b + c) = ab + ac.',
    'Dushman ka dushman dost hota hai: (-) x (-) = (+)! Number line par minus se multiply karne ka matlab 180° ghoom jana hota hai.',
    'पूर्णांकों का गुणन एवं भाग: दो ऋणात्मक पूर्णांकों का गुणनफल धनात्मक होता है: (-a) × (-b) = a × b। शून्य से भाग परिभाषित नहीं है (a ÷ 0 अर्थहीन है)। वितरण गुणधर्म।',
    'Recall of integers, properties of addition and subtraction, multiplication of integers, properties of multiplication, division of integers.',
    'ch01_integers.html', ['Integers', 'Rules of Signs', 'Distributive Property', 'Pyodide'], 100,
    [{'page_num': '1'}, {'page_num': '10'}, {'page_num': '21'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🧭 The 180° Direction Flipper</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Does a Negative Times a Negative Equal a Positive?</h3><p>Think of walking along an east-west road. Walking East is \(+\), walking West is \(-\). Walking forward in time is \(+\), rewinding a video backward in time is \(-\). If you walk West (\(-5\\text{ m/s}\)) and play the video in reverse (\(-3\\text{ seconds}\)), on the screen you are moving <strong>EAST into the positive zone</strong>: \((-5) \\times (-3) = +15\\text{ meters}\)! A minus sign is simply an instruction to flip directions 180°!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧭 Minus X Minus = Plus Ka Funda</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Video Ko Reverse Mein Chalao!</h3><p>Minus sign ka matlab hota hai 180° ulat jana. Agar ek baar ulte (Minus), aur fir doosri baar bhi ulte (Minus), toh wapas seedhe ho gaye na (Plus)! Isiliye \((-2) \\times (-3) = +6\) hota hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧭 गुणन का वितरण गुणधर्म</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">a × (b + c) = a × b + a × c</h3><p>पूर्णांकों के लिए गुणन योग पर वितरित होता है। उदाहरण: \((-4) \\times [(-2) + 7] = (-4) \\times (-2) + (-4) \\times 7 = 8 + (-28) = -20\)।</p></div>""",
    [
        make_page_marker('11', '1.4 Multiplication of Integers'),
        make_theorem_box('Integer Sign Rules:', '• Product of a positive and a negative integer is negative: $$(+) \\times (-) = (-)$$<br>• Product of two negative integers is positive: $$(-) \\times (-) = (+)$$<br>• For any integer \(a\): $$a \\times 0 = 0, \\quad a \\div 0 = \\text{Undefined}, \\quad 0 \\div a = 0$$'),
        make_summary_box([
            'Integers are closed under addition, subtraction, and multiplication.',
            'Division of integers is NOT commutative.'
        ])
    ],
    """# Sign multiplication rules verification
cases = [(4, 5), (-4, 5), (4, -5), (-4, -5)]
for a, b in cases:
    prod = a * b
    sign = "+" if prod > 0 else "-"
    print(f"({a:2d}) * ({b:2d}) = {prod:3d} (Sign: {sign})")
""",
    "What is the value of (-8) × (-5)?",
    "+40 (since minus * minus = plus)",
    "-40",
    "A",
    "Correct! The product of two negative integers is positive: (-8) * (-5) = +40.",
    "Incorrect. Two negatives multiply to give a positive."
    , True, '../../../labs/game_number_line_c6.html'
)
''')

        # 2. Fractions and Decimals
        f.write(r'''
add_c7(
    'c7_m_02', 'math', 'Ch 02', 'Fractions and Decimals', 'भिन्न एवं दशमलव', 'gemh102', 'Pages 29 – 54', 13,
    'Multiplying fractions multiplies numerators and denominators; dividing flips the divisor reciprocal! Moving decimal points with powers of 10.',
    'Fraction ko divide karne ka matlab divisor ko ulta karke multiply karna hai! 10 se multiply karne par decimal right mein khisakta hai aur divide karne par left.',
    'भिन्नों एवं दशमलवों का गुणन तथा भाग: भिन्नों का गुणन = (अंशों का गुणनफल) / (हरों का गुणनफल)। भिन्न से भाग करने पर उसके व्युत्क्रम (Reciprocal) से गुणा किया जाता है।',
    'How well have you learnt about fractions, multiplication of fractions, division of fractions, how well have you learnt about decimal numbers, multiplication of decimal numbers, division of decimal numbers.',
    'ch02_fractions_and_decimals.html', ['Fractions', 'Decimals', 'Reciprocal', 'Pyodide'], 100,
    [{'page_num': '29'}, {'page_num': '38'}, {'page_num': '47'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🍰 The Ribbon Cutting Puzzle</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Dividing by 1/2 Doubles the Answer</h3><p>If you have 4 meters of colorful ribbon and cut it into pieces that are \(\\frac{1}{2}\) meter each, how many pieces do you get? \(4 \\div \\frac{1}{2} = 8\\text{ pieces}\)! Dividing by a fraction smaller than 1 makes the answer <strong>LARGER</strong>, because you are asking: <em>"How many halves fit inside four?"</em> There are two halves in each meter, so \(4 \\times 2 = 8\)! That is why dividing flips the fraction!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍰 Division Ko Multiplication Banao</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Ulta Karke Multiply Karo!</h3><p>Fractions mein jab division sign \(\\div\) dikhe, toh use \(\\times\) bana do aur peeche wale fraction ko ulta (reciprocal) kar do! Jaise: \(\\frac{2}{3} \\div \\frac{5}{7} = \\frac{2}{3} \\times \\frac{7}{5} = \\frac{14}{15}\)! Bas itna aasan!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍰 दशमलव का खिसकना</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">10, 100, 1000 से गुणा और भाग</h3><p>दशमलव संख्या को 10 से गुणा करने पर दशमलव बिंदु दाईं ओर (Right) 1 स्थान खिसकता है (2.35 × 10 = 23.5)। 10 से भाग करने पर दशमलव बाईं ओर (Left) 1 स्थान खिसकता है (2.35 ÷ 10 = 0.235)।</p></div>""",
    [
        make_page_marker('36', '2.3 Division of Fractions'),
        make_theorem_box('Fraction Operations Rules:', '• Multiplication: $$\\frac{a}{b} \\times \\frac{c}{d} = \\frac{a \\times c}{b \\times d}$$<br>• Division: $$\\frac{a}{b} \\div \\frac{c}{d} = \\frac{a}{b} \\times \\frac{d}{c}$$ (multiply by reciprocal of divisor).<br>• Proper fraction < 1; Improper fraction > 1; Mixed fraction = Integer + Proper fraction.'),
        make_summary_box([
            'To multiply two decimals, multiply ignoring decimal point, then count total decimal places from right.',
            'Reciprocal of a non-zero fraction a/b is b/a.'
        ])
    ],
    """# Fraction & Decimal Arithmetic
from fractions import Fraction

f1 = Fraction(3, 4)
f2 = Fraction(2, 5)

prod = f1 * f2
quot = f1 / f2

print(f"Fraction 1: {f1} | Fraction 2: {f2}")
print(f"Multiplication: {f1} * {f2} = {prod} ({float(prod):.4f})")
print(f"Division:       {f1} / {f2} = {f1} * {Fraction(5, 2)} = {quot} ({float(quot):.4f})")
""",
    "What is the result of 3/5 ÷ 2/7?",
    "21/10 (or 2.1)",
    "6/35",
    "A",
    "Correct! 3/5 ÷ 2/7 = 3/5 * 7/2 = 21/10.",
    "Incorrect. Invert the second fraction and multiply: 3/5 * 7/2 = 21/10."
)
''')

        # 3. Data Handling: Mean, Median & Mode
        f.write(r'''
add_c7(
    'c7_m_03', 'math', 'Ch 03', 'Data Handling: Mean, Median & Mode', 'आँकड़ों का प्रबंधन', 'gemh103', 'Pages 55 – 76', 13,
    'Central tendency triumvirate: Mean is the arithmetic average, Median is the exact middle ranked value, and Mode is the most frequent winner.',
    'Mean = Sabhi values ka sum / Total count. Median = Line mein lagane par theek beech wala number. Mode = Jo sabse zyada baar repeat ho!',
    'केंद्रीय प्रवृत्ति के माप: माध्य (Mean = प्रेक्षणों का योग / प्रेक्षणों की संख्या), माध्यक (Median = आरोही क्रम में ठीक मध्य का मान), तथा बहुलक (Mode = सर्वाधिक बारंबारता वाला प्रेक्षण)। परिसर (Range = अधिकतम - न्यूनतम)।',
    'Collection of data, organisation of data, representative values, arithmetic mean, range, mode, median, use of bar graphs with a scale, double bar graph, chance and probability.',
    'ch03_data_handling.html', ['Statistics', 'Mean Median Mode', 'Double Bar Graph', 'Pyodide'], 100,
    [{'page_num': '55'}, {'page_num': '62'}, {'page_num': '70'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📊 The Shoe Store Dilemma</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Shoe Stores Never Order the 'Average' Size!</h3><p>Suppose 10 customers buy shoes today: sizes 5, 7, 7, 7, 7, 7, 8, 9, 10, 11. The Mean shoe size is \(7.8\). But nobody has size 7.8 feet! If the shopkeeper stocks size 7.8, zero shoes will sell! The shopkeeper needs the <strong>Mode</strong> (size 7: bought by 5 people)! Mode finds the most popular choice in business!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📊 Mean, Median, Mode Ki Tri-Murti</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Teeno Ka Kaam Alag Alag Hai</h3><p>• <strong>Mean:</strong> Sabhi marks ko jodo aur total subjects se divide karo (Report card ka average).<br>• <strong>Median:</strong> Sabhi bacchon ko height ke hisab se khada karo, theek beech mein jo khada hai wo Median hai!<br>• <strong>Mode:</strong> Class mein sabse zyada bacchon ke jo marks aaye hain, wo Mode hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📊 द्वि-दंड आलेख (Double Bar Graph)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">दो प्रकार के आँकड़ों की तुलना</h3><p>द्वि-दंड आलेख दो सूचनाओं (जैसे पिछले वर्ष और इस वर्ष के परीक्षा परिणाम) को एक साथ प्रदर्शित करके तुलना करने में अत्यंत उपयोगी होता है।</p></div>""",
    [
        make_page_marker('58', '3.3 Arithmetic Mean & Range'),
        make_theorem_box('Measures of Central Tendency:', '• <strong>Mean:</strong> $$\\text{Mean} = \\frac{\\sum x_i}{n} = \\frac{\\text{Sum of all observations}}{\\text{Number of observations}}$$<br>• <strong>Range:</strong> $$\\text{Range} = \\text{Highest observation} - \\text{Lowest observation}$$<br>• <strong>Mode:</strong> Observation that occurs most frequently.<br>• <strong>Median:</strong> Middle observation when data is arranged in ascending or descending order.'),
        make_summary_box([
            'Mean always lies between the lowest and highest value of given data.',
            'A dataset can have more than one mode (bimodal/multimodal).'
        ])
    ],
    """# Calculating Mean, Median, Mode, Range
data = [2, 3, 5, 5, 5, 6, 8, 9, 11]
data.sort()
n = len(data)

mean_val = sum(data) / n
median_val = data[n // 2]
mode_val = max(set(data), key=data.count)
range_val = max(data) - min(data)

print(f"Data set: {data}")
print(f"Mean (Average): {mean_val:.2f}")
print(f"Median (Middle): {median_val}")
print(f"Mode (Most Frequent): {mode_val}")
print(f"Range (Max - Min): {range_val}")
""",
    "What is the median of the scores: 3, 5, 7, 9, 11, 13, 15?",
    "9 (the exact middle number)",
    "8",
    "A",
    "Correct! When ordered, the middle (4th) value out of 7 scores is 9.",
    "Incorrect. In an odd list of 7 numbers, the 4th item (9) is the median."
)
''')

        # 4. Simple Equations
        f.write(r'''
add_c7(
    'c7_m_04', 'math', 'Ch 04', 'Simple Equations', 'सरल समीकरण', 'gemh104', 'Pages 77 – 92', 13,
    'Unravelling algebraic puzzles: systematically stripping away operations to isolate the unknown variable x in ax + b = c.',
    'Pehle sochi gayi sankhya (mind reader trick) math ka simple equation hai! Plus ko udhar bhej kar minus karo, multiply ko divide karo, x nikal aayega.',
    'सरल समीकरण: समीकरण चर पर एक प्रतिबंध है जिसके दोनों पक्ष बराबर होते हैं। चरों को पृथक करने की विधियाँ और व्यावहारिक समस्याओं में समीकरण निर्माण।',
    'Setting up an equation, review of what we know, what equation is, solving an equation, more equations, from solution to equation, applications.',
    'ch04_simple_equations.html', ['Simple Equations', 'Algebraic Puzzles', 'Linear Algebra', 'Pyodide'], 90,
    [{'page_num': '77'}, {'page_num': '83'}, {'page_num': '88'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🔮 The Magician's Mind-Reading Trick</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">"Think of a Number and I Will Tell You Your Secret!"</h3><p>A magician says: <em>"Think of a secret number \(x\). Multiply it by 4. Add 5. What do you have?"</em> You whisper: <em>"29."</em> The magician instantly smiles: <em>"Your secret number was 6!"</em> How did he know? Pure algebra! He set up the equation \(4x + 5 = 29\), subtracted 5 (\(4x = 24\)), and divided by 4 (\(x = 6\))!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔮 Dimaag Padhne Ka Math</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Operation Ka Reverse Karna</h3><p>Kisi ne number ko 3 se multiply kiya aur 4 joda toh 19 aaya: \(3x + 4 = 19\). Pehle 4 ghatao: \(3x = 15\). Fir 3 se divide karo: \(x = 5\)! Equations math ke reverse detective puzzles hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔮 समीकरण निर्माण</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">कथन से समीकरण बनाना</h3><p>"किसी संख्या के एक-तिहाई में 5 जोड़ने पर 8 प्राप्त होता है": समीकरण \(\\frac{x}{3} + 5 = 8 \\implies \\frac{x}{3} = 3 \\implies x = 9\)।</p></div>""",
    [
        make_page_marker('80', '4.2 Solving an Equation'),
        make_theorem_box('Equation Principles:', '• An equation remains unchanged if the same number is added to (or subtracted from) both sides.<br>• An equation remains unchanged if both sides are multiplied (or divided) by the same non-zero number.<br>• Transposing a number has the same effect as adding or subtracting that number from both sides.'),
        make_summary_box([
            'In an equation there is always an equality sign (=).',
            'LHS = RHS holds true only for a particular value of the variable, called its solution.'
        ])
    ],
    """# Linear Equation Mind Reader
def mind_reader_solve(final_result, multiplier, adder):
    # multiplier * x + adder = final_result
    x = (final_result - adder) / multiplier
    return x

# "Multiply secret number by 4, add 5 -> gives 29"
secret = mind_reader_solve(29, 4, 5)
print(f"Equation: 4*x + 5 = 29")
print(f"Step 1: 4*x = 29 - 5 = {29 - 5}")
print(f"Step 2: x = {29 - 5} / 4 = {secret:.0f}")
""",
    "What is the solution of the equation 3n + 7 = 25?",
    "n = 6 (since 3n = 18 -> n = 6)",
    "n = 8",
    "A",
    "Correct! 3n + 7 = 25 -> 3n = 18 -> n = 6.",
    "Incorrect. Subtract 7 from 25 to get 18, then divide by 3 to get 6."
)
''')

        # 5. Lines and Angles
        f.write(r'''
add_c7(
    'c7_m_05', 'math', 'Ch 05', 'Lines and Angles', 'रेखा एवं कोण', 'gemh105', 'Pages 93 – 112', 13,
    'Complementary angles sum to 90°, supplementary angles sum to 180°, and vertically opposite angles created by intersecting scissors are identical.',
    'Complementary angles ka jod 90° hota hai aur Supplementary ka 180°. Kainchi (scissors) ki tarah aamne-saamne ke vertically opposite angles hamesha barabar hote hain.',
    'रेखा एवं कोण: पूरक कोण (Complementary, योग = 90°), संपूरक कोण (Supplementary, योग = 180°), आसन्न कोण, रैखिक युग्म (Linear Pair), तथा शीर्षाभिमुख कोण।',
    'Related angles (complementary, supplementary, adjacent, linear pair, vertically opposite), pairs of lines (intersecting, transversal, angles made by transversal), transversal of parallel lines.',
    'ch05_lines_angles.html', ['Lines and Angles', 'Complementary Angles', 'Supplementary Angles', 'Pyodide'], 90,
    [{'page_num': '93'}, {'page_num': '100'}, {'page_num': '108'}],
    """<div class="story-narrative-card"><div class="story-character-badge">✂️ The Tailor's Scissors</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Vertically Opposite Angles Never Lie</h3><p>Open a pair of tailor's iron shears. As the blades open wide at the front, the finger handles open to the exact same wide angle at the back! When two straight lines intersect, they form two pairs of <strong>Vertically Opposite Angles</strong>. Because each angle forms a \(180^\\circ\) linear pair with its neighbor, the opposite angles are mathematically forced to be <strong>IDENTICAL</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">✂️ Complementary Aur Supplementary Ka Farak</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">90° Aur 180° Ka Rule</h3><p>• <strong>Complementary (C = Corner of a room = 90°):</strong> Do angles jinka jod 90° ho (jaise 30° aur 60°).<br>• <strong>Supplementary (S = Straight line = 180°):</strong> Do angles jinka jod 180° ho (jaise 70° aur 110°)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">✂️ समांतर रेखाएँ और तिर्यक रेखा</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">संगत एवं एकांतर कोण</h3><p>यदि दो समांतर रेखाओं को एक तिर्यक रेखा काटती है, तो संगत कोणों का प्रत्येक युग्म बराबर होता है, तथा एकांतर अंतःकोण बराबर होते हैं।</p></div>""",
    [
        make_page_marker('95', '5.2 Related Angles'),
        make_theorem_box('Angle Definitions & Axioms:', '• <strong>Complementary Angles:</strong> Sum of measures is \(90^\\circ\) (e.g. \(35^\\circ + 55^\\circ = 90^\\circ\)).<br>• <strong>Supplementary Angles:</strong> Sum of measures is \(180^\\circ\) (e.g. \(60^\\circ + 120^\\circ = 180^\\circ\)).<br>• <strong>Linear Pair:</strong> Pair of adjacent angles whose non-common arms are opposite rays; their sum is \(180^\\circ\).<br>• <strong>Vertically Opposite Angles:</strong> Formed when two lines intersect; they are equal.'),
        make_summary_box([
            'When two lines intersect, adjacent angles are supplementary (linear pair).',
            'Transversal intersecting parallel lines makes corresponding angles equal (F-shape).'
        ])
    ],
    """# Angle Relationship Finder
def check_angle_pair(a, b):
    total = a + b
    if total == 90:
        return "Complementary Angles (Sum = 90°)"
    elif total == 180:
        return "Supplementary Angles (Sum = 180°)"
    else:
        return f"Neither (Sum = {total}°)"

pairs = [(35, 55), (70, 110), (45, 45), (100, 80), (40, 60)]
for a, b in pairs:
    print(f"Angles ({a}°, {b}°) -> {check_angle_pair(a, b)}")
""",
    "What is the complement of an angle measuring 65°?",
    "25° (since 90° - 65° = 25°)",
    "115°",
    "A",
    "Correct! Complementary angles sum to 90°, so 90° - 65° = 25°.",
    "Incorrect. 115° is its supplement (180° - 65°); its complement is 25°."
)
''')

        # 6. Triangle and its Properties
        f.write(r'''
add_c7(
    'c7_m_06', 'math', 'Ch 06', 'The Triangle and its Properties', 'त्रिभुज और उसके गुण', 'gemh106', 'Pages 113 – 134', 13,
    'Exterior angle equals sum of interior opposite angles! Medians meet at centroid, altitudes meet at orthocenter, and Pythagoras rules right triangles.',
    'Triangle ka exterior angle uske andar ke dono opposite angles ke jod ke barabar hota hai! Right triangle mein Hypotenuse² = Base² + Altitude².',
    'त्रिभुज और उसके गुण: माध्यिका (Median) एवं शीर्षलंब (Altitude)। बाह्य कोण प्रमेय (Exterior Angle = Sum of two interior opposite angles)। त्रिभुज के तीनों कोणों का योग 180°। पाइथागोरस गुणधर्म (a² + b² = c²)।',
    'Medians of a triangle, altitudes of a triangle, exterior angle of a triangle and its property, angle sum property of a triangle, two special triangles: equilateral and isosceles, sum of the lengths of two sides, right-angled triangles and Pythagoras property.',
    'ch06_triangles_properties.html', ['Triangles', 'Pythagoras Property', 'Exterior Angle', 'Pyodide'], 100,
    [{'page_num': '113'}, {'page_num': '118'}, {'page_num': '128'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📐 The Triangle's Exterior Shield</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Exterior Angle Theorem</h3><p>Draw any triangle ABC and extend side BC forward to point D. Angle ACD on the outside is called an <strong>Exterior Angle</strong>. Measure it with a protractor: it is ALWAYS exactly equal to the sum of the two far-away interior angles A and B: <strong>\(\\angle ACD = \\angle A + \\angle B\)</strong>! Why? Because both \(\\angle ACD\) and the interior angle C must sum to \(180^\\circ\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 Pythagoras Ka Sutra</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Right Triangle Ka Amar Niyam</h3><p>Right-angled triangle mein 90° ke samne wali sabse lambi side ko <strong>Hypotenuse (Karna)</strong> kehte hain. Pythagoras ka niyam kehta hai: \(\\text{Hypotenuse}^2 = \\text{Base}^2 + \\text{Perpendicular}^2\)! Jaise 3, 4 aur 5: \(3^2 + 4^2 = 9 + 16 = 25 = 5^2\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 माध्यिका और शीर्षलंब</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">शीर्ष से सम्मुख भुजा पर लंब</h3><p>शीर्ष को सम्मुख भुजा के मध्य-बिंदु से मिलाने वाला रेखाखंड <strong>माध्यिका (Median)</strong> कहलाता है। शीर्ष से सम्मुख भुजा पर डाला गया लंब <strong>शीर्षलंब (Altitude)</strong> कहलाता है।</p></div>""",
    [
        make_page_marker('116', '6.3 Exterior Angle Property & Angle Sum'),
        make_theorem_box('Triangle Theorems:', '• <strong>Exterior Angle Property:</strong> An exterior angle of a triangle is equal to the sum of its interior opposite angles.<br>• <strong>Angle Sum Property:</strong> The total measure of the three angles of a triangle is \(180^\\circ\).<br>• <strong>Triangle Inequality:</strong> The sum of the lengths of any two sides of a triangle is greater than the length of the third side.<br>• <strong>Pythagoras Property:</strong> In a right-angled triangle, $$\\text{Hypotenuse}^2 = \\text{Base}^2 + \\text{Altitude}^2$$'),
        make_summary_box([
            'A triangle has 3 medians and 3 altitudes.',
            'In an equilateral triangle, each angle measures exactly 60°.'
        ])
    ],
    """# Pythagoras Right Triangle Validator & Hypotenuse Solver
import math

def calc_hypotenuse(base, perp):
    h = math.sqrt(base**2 + perp**2)
    return h

triangles = [(3, 4), (5, 12), (8, 15), (7, 24)]
print("Pythagoras Property (h^2 = a^2 + b^2):")
for a, b in triangles:
    h = calc_hypotenuse(a, b)
    print(f"  Base = {a:2d}, Perpendicular = {b:2d} -> Hypotenuse = {h:4.1f}")
""",
    "In triangle ABC, if angle A = 50° and angle B = 70°, what is the measure of the exterior angle at vertex C?",
    "120° (since exterior angle = 50° + 70° = 120°)",
    "60°",
    "A",
    "Correct! By the exterior angle theorem, Ext ∠C = ∠A + ∠B = 50° + 70° = 120°.",
    "Incorrect. Exterior angle equals the sum of interior opposite angles = 120°."
)
''')

        # 7. Comparing Quantities: Percent & SI
        f.write(r'''
add_c7(
    'c7_m_07', 'math', 'Ch 07', 'Comparing Quantities: Percent & SI', 'राशियों की तुलना', 'gemh107', 'Pages 135 – 154', 13,
    'Percentage means parts per hundred! Calculating profit and loss percentages on cost price, and Simple Interest: I = (P·R·T) / 100.',
    'Percent ka matlab per 100 hota hai. Profit% hamesha Cost Price par calculate hota hai: Profit% = (Profit / CP) x 100. Simple Interest I = PRT / 100.',
    'राशियों की तुलना: प्रतिशतता (Per cent = प्रति सौ)। क्रय मूल्य (Cost Price), विक्रय मूल्य (Selling Price), लाभ एवं हानि प्रतिशत। साधारण ब्याज (Simple Interest): I = (P × R × T) / 100 तथा मिश्रधन A = P + I।',
    'Equivalent ratios, percentage another way of comparing quantities, converting fractional numbers to percentage, converting decimals to percentage, fun with estimation, profit or loss as a percentage, charge given on borrowed money or simple interest.',
    'ch07_comparing_quantities.html', ['Percentages', 'Profit and Loss', 'Simple Interest', 'Pyodide'], 100,
    [{'page_num': '135'}, {'page_num': '144'}, {'page_num': '150'}],
    """<div class="story-narrative-card"><div class="story-character-badge">💰 The Merchant of Venice's Percentage</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Universal Yardstick of 'Per Hundred'</h3><p>If John scored 18 out of 25 in science, and Mary scored 38 out of 50 in math, who performed better? Comparing 18 and 38 is confusing because the maximum marks are different! Convert both to <strong>Per-Cent</strong> (per 100): John scored \(\\frac{18}{25} \\times 100 = 72\\%\), while Mary scored \(\\frac{38}{50} \\times 100 = 76\\%\)! Percentages bring all uneven numbers onto a single universal measuring tape!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">💰 Simple Interest Ka Formula</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">I = PRT / 100</h3><p>Agar tumne bank se ₹5,000 udhaar liye 2 saal ke liye 10% rate par, toh kitna byaj lagega? \(I = \\frac{5000 \\times 10 \\times 2}{100} = ₹1,000\)! Bank ko wapas kitna dena hoga? Principal + Interest = \(5000 + 1000 = ₹6,000\) (Amount)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">💰 लाभ एवं हानि प्रतिशत</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">सदैव क्रय मूल्य (CP) पर गणना</h3><p>यदि विक्रय मूल्य (SP) > क्रय मूल्य (CP) तो लाभ = SP - CP। लाभ प्रतिशत = \(\\frac{\\text{Profit}}{\\text{CP}} \\times 100\)। यदि SP < CP तो हानि = CP - SP।</p></div>""",
    [
        make_page_marker('146', '7.5 Profit or Loss as a Percentage & Simple Interest'),
        make_theorem_box('Commercial Formulas:', '• <strong>Profit %:</strong> $$\\text{Profit }\\% = \\left(\\frac{\\text{Profit}}{\\text{CP}}\\right) \\times 100$$<br>• <strong>Loss %:</strong> $$\\text{Loss }\\% = \\left(\\frac{\\text{Loss}}{\\text{CP}}\\right) \\times 100$$<br>• <strong>Simple Interest:</strong> $$I = \\frac{P \\times R \\times T}{100}, \\quad A = P + I$$'),
        make_summary_box([
            'To convert fraction to percentage, multiply by 100%.',
            'To convert percentage to fraction, divide by 100.'
        ])
    ],
    """# Simple Interest and Amount Calculator
P = 5000.0   # Principal INR
R = 8.0      # Rate % per annum
T = 3.0      # Time in years

interest = (P * R * T) / 100.0
amount = P + interest

print(f"Principal: Rs {P:,.0f} | Rate: {R}% | Time: {T} years")
print(f"Simple Interest (PRT/100) = Rs {interest:,.2f}")
print(f"Total Repayment Amount (P + I) = Rs {amount:,.2f}")
""",
    "An item bought for ₹200 is sold for ₹250. What is the profit percentage?",
    "25% (Profit = ₹50; 50/200 * 100 = 25%)",
    "20%",
    "A",
    "Correct! Profit = 250 - 200 = ₹50. Profit % = (50 / 200) * 100 = 25%.",
    "Incorrect. Profit % is calculated on CP (₹200), giving 50/200 = 25%."
)
''')

        # 8. Rational Numbers
        f.write(r'''
add_c7(
    'c7_m_08', 'math', 'Ch 08', 'Rational Numbers', 'परिमेय संख्याएँ', 'gemh108', 'Pages 155 – 170', 13,
    'Bridging fractions and negative integers: positive, negative, and standard form rational numbers p/q with common denominators.',
    'Rational number p/q form mein hota hai jahan q zero nahi ho sakta. Positive rational numbers (3/4) aur negative rational numbers (-3/4) number line par zero ke dono taraf hote hain.',
    'परिमेय संख्याएँ: धनात्मक एवं ऋणात्मक परिमेय संख्याएँ। मानक रूप (Standard Form: हर धनात्मक और अंश-हर सह-अभाज्य हों)। समतुल्य परिमेय संख्याएँ।',
    'Need for rational numbers, what are rational numbers, positive and negative rational numbers, rational numbers on a number line, rational numbers in standard form, comparison, operations on rational numbers.',
    'ch08_rational_numbers.html', ['Rational Numbers', 'Standard Form', 'Number Line', 'Pyodide'], 90,
    [{'page_num': '155'}, {'page_num': '160'}, {'page_num': '166'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📏 The Submarine's Depth Meter</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Fractions Needed Negative Signs</h3><p>Fractions like \(1/2\) and \(3/4\) represent pieces of a pizza, which can only be positive. But what if a submarine is diving \(\\frac{3}{4}\) kilometers <strong>below sea level</strong>? Natural fractions cannot describe depths below zero! By allowing integers in the numerator (\(p\)), we get <strong>Negative Rational Numbers</strong> like \(-\\frac{3}{4}\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📏 Standard Form Ka Niyam</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Denominator Hamesha Positive Hona Chahiye</h3><p>Rational number ka standard form wo hota hai jisme: 1. Denominator (neeche wala) hamesha positive ho, 2. Numerator aur denominator mein 1 ke alawa koi common factor na ho (jaise \(\\frac{-45}{30}\) ko kaat kar \(\\frac{-3}{2}\) banate hain)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📏 परिमेय संख्याओं की तुलना</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">समान हर (Common Denominator) विधि</h3><p>किन्हीं दो परिमेय संख्याओं की तुलना करने के लिए दोनों के हरों का LCM लेकर समतुल्य भिन्न बनाई जाती है। संख्या रेखा पर दाईं ओर की संख्या सदैव बड़ी होती है।</p></div>""",
    [
        make_page_marker('158', '8.4 Rational Numbers in Standard Form'),
        make_theorem_box('Definition & Standard Form:', 'A number that can be expressed in the form \(\\frac{p}{q}\), where \(p\) and \(q\) are integers and \(q \\ne 0\), is called a <strong>rational number</strong>.<br>• <strong>Standard Form:</strong> Denominator is positive and \(p, q\) have no common factor other than 1.'),
        make_summary_box([
            'Every integer and fraction is a rational number.',
            'Two rational numbers with same denominator are added by adding their numerators directly.'
        ])
    ],
    """# Rational Number Standard Form Reducer
import math

def to_standard_form(p, q):
    if q == 0:
        raise ZeroDivisionError("Denominator cannot be 0!")
    if q < 0:
        p, q = -p, -q
    g = math.gcd(abs(p), q)
    return p // g, q // g

samples = [(-45, 30), (12, -18), (-24, -36), (7, 14)]
for p, q in samples:
    sp, sq = to_standard_form(p, q)
    print(f"Rational {p:>3}/{q:>3} -> Standard Form: {sp:>2}/{sq}")
""",
    "What is the standard form of the rational number -18/24?",
    "-3/4 (dividing numerator and denominator by GCD 6)",
    "-9/12",
    "A",
    "Correct! Dividing -18 and 24 by their greatest common divisor 6 gives -3/4.",
    "Incorrect. -9/12 is not in lowest terms; standard form is -3/4."
)
''')

        # 9. Perimeter and Area: Parallelograms & Circles
        f.write(r'''
add_c7(
    'c7_m_09', 'math', 'Ch 09', 'Perimeter and Area: Parallelograms & Circles', 'परिमाप और क्षेत्रफल', 'gemh109', 'Pages 171 – 190', 13,
    'Perimeter measures boundary length while Area measures flat region! Parallelogram area is b·h, triangle is 1/2 b·h, and circle is πr² with circumference 2πr.',
    'Circle ki boundary ko Circumference kehte hain: C = 2πr. Area = πr². Parallelogram ka area = Base x Height hota hai.',
    'परिमाप और क्षेत्रफल: समांतर चतुर्भुज का क्षेत्रफल = आधार × ऊँचाई (b × h)। त्रिभुज का क्षेत्रफल = ½ × b × h। वृत्त की परिधि (Circumference = 2πr = πd) तथा क्षेत्रफल (Area = πr²)।',
    'Squares and rectangles, triangles as parts of rectangles, generalizing for other congruent parts of rectangles, area of a parallelogram, area of a triangle, circles, circumference, area of circle, conversion of units, applications.',
    'ch09_perimeter_and_area.html', ['Perimeter and Area', 'Circles', 'Parallelogram', 'Pyodide'], 100,
    [{'page_num': '171'}, {'page_num': '178'}, {'page_num': '184'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⭕ Archimedes & The Ratio π (Pi)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Constant Ratio of All Circles</h3><p>Take any circle in the universe: a tea coaster, a bicycle tyre, or the equator of Jupiter. Measure its circumference \(C\) and divide it by its diameter \(d\). No matter how tiny or gargantuan the circle is, you ALWAYS get the exact same magic ratio: \(\\frac{C}{d} = \\pi \\approx 3.14159\\dots\)! That is why <strong>Circumference = \(2\\pi r\)</strong> and <strong>Area = \(\\pi r^2\)</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⭕ Parallelogram Ko Rectangle Banao</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Base X Height Ka Visual Proof</h3><p>Ek slanted parallelogram ko lo. Ek taraf se perpendicular height se right triangle kaat kar doosri taraf chipka do! Wo bilkul ek rectangle ban jata hai jiska length = base aur breadth = height hai! Isiliye Parallelogram ka Area = \(b \\times h\) hota hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⭕ वृत्त का क्षेत्रफल (Area = πr²)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">वृत्त को 16 त्रिज्यखंडों में काटना</h3><p>यदि एक वृत्त को कई छोटे-छोटे त्रिज्यखंडों (Sectors) में काटकर एकांतर क्रम में जोड़ा जाए, तो वह लगभग एक आयत बन जाता है जिसकी लंबाई \(\\pi r\) तथा चौड़ाई \(r\) होती है। अतः क्षेत्रफल = \(\\pi r \\times r = \\pi r^2\)।</p></div>""",
    [
        make_page_marker('176', '9.2 Area of a Parallelogram and Triangle'),
        make_theorem_box('2D Mensuration Formulas:', '• <strong>Parallelogram Area:</strong> $$\\text{Area} = b \\times h$$ (Base \(\\times\) Height).<br>• <strong>Triangle Area:</strong> $$\\text{Area} = \\frac{1}{2} \\times b \\times h$$.<br>• <strong>Circle Circumference:</strong> $$C = 2\\pi r = \\pi d$$.<br>• <strong>Circle Area:</strong> $$A = \\pi r^2$$ (where \(\\pi \\approx \\frac{22}{7} \\approx 3.14\)).'),
        make_summary_box([
            'Perimeter is the distance around a closed figure.',
            'Area is the part of plane or region occupied by the closed figure.'
        ])
    ],
    """import math

def circle_metrics(radius):
    c = 2 * math.pi * radius
    a = math.pi * (radius**2)
    return c, a

r = 7.0  # cm
c, a = circle_metrics(r)
print(f"Circle of Radius r = {r} cm (using pi = {math.pi:.4f}):")
print(f"  Circumference (2*pi*r) = {c:.2f} cm (Exact 22/7 -> {2*(22/7)*r:.1f} cm)")
print(f"  Area (pi*r^2)          = {a:.2f} cm^2 (Exact 22/7 -> {(22/7)*(r**2):.1f} cm^2)")
""",
    "What is the circumference of a circle with a diameter of 14 cm? (use π = 22/7)",
    "44 cm (C = πd = 22/7 * 14 = 44)",
    "88 cm",
    "A",
    "Correct! Circumference C = πd = (22/7) * 14 = 44 cm.",
    "Incorrect. C = πd = 44 cm; radius is 7 cm so 2πr = 44 cm."
)
''')

        # 10. Algebraic Expressions
        f.write(r'''
add_c7(
    'c7_m_10', 'math', 'Ch 10', 'Algebraic Expressions', 'बीजीय व्यंजक', 'gemh110', 'Pages 191 – 208', 13,
    'Expressions combine variables and constants: Monomials (4x), Binomials (2x + 3), and Trinomials added by grouping like terms.',
    'Like terms wo hote hain jinke variable factors bilkul same hote hain (jaise 3xy aur -7xy). Sirf like terms hi aapas mein jud ya ghat sakte hain!',
    'बीजीय व्यंजक: चर एवं अचर। पद, गुणनखंड और गुणांक। समान पद (Like Terms) तथा असमान पद (Unlike Terms)। एकपदी (Monomial), द्विपद (Binomial), तथा त्रिपद (Trinomial)। बीजीय व्यंजक का मान ज्ञात करना।',
    'How are expressions formed, terms of an expression, like and unlike terms, monomials binomials trinomials and polynomials, addition and subtraction of algebraic expressions, finding value of an expression.',
    'ch10_algebraic_expressions.html', ['Algebra', 'Like Terms', 'Polynomials', 'Pyodide'], 90,
    [{'page_num': '191'}, {'page_num': '196'}, {'page_num': '203'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🍎 Apples and Oranges Rule</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why You Can Never Add 3x + 2y</h3><p>If you have 3 apples and someone gives you 2 oranges, do you have 5 "apple-oranges"? No! You have 3 apples and 2 oranges. In algebra, \(3x\) and \(2y\) are <strong>Unlike Terms</strong> because their variable factors are different. You can only combine <strong>Like Terms</strong>: \(3x + 5x = 8x\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍎 Like Terms Ka Family Group</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Variable Fingerprint Same Hona Chahiye!</h3><p>\(7xy\) aur \(-3yx\) like terms hain kyonki order badalne se fark nahi padta (\(xy = yx\)). Par \(7x^2y\) aur \(7xy^2\) unlike terms hain kyonki pehle mein x ka square hai aur doosre mein y ka square hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍎 व्यंजक का मान ज्ञात करना</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">x = 2 रखने पर</h3><p>यदि \(x = 2\) हो, तो व्यंजक \(4x - 3\) का मान: \(4(2) - 3 = 8 - 3 = 5\)।</p></div>""",
    [
        make_page_marker('194', '10.3 Like and Unlike Terms'),
        make_theorem_box('Definitions & Classification:', '• <strong>Like Terms:</strong> Terms having the same algebraic factors (e.g. \(2xy\) and \(-5yx\)).<br>• <strong>Monomial:</strong> An expression containing only one term (e.g. \(7x\)).<br>• <strong>Binomial:</strong> An expression containing two terms (e.g. \(4x + 3y\)).<br>• <strong>Trinomial:</strong> An expression containing three terms (e.g. \(a + b + c\)).'),
        make_summary_box([
            'Only like terms can be added or subtracted.',
            'Value of an expression depends on the values chosen for the variables it contains.'
        ])
    ],
    """# Evaluating Algebraic Expression: 3*x^2 + 5*x - 7
def eval_expr(x):
    return 3 * (x**2) + 5 * x - 7

print("Evaluating 3x^2 + 5x - 7 for different x values:")
for x in [-2, -1, 0, 1, 2, 3]:
    val = eval_expr(x)
    print(f"  When x = {x:2d} -> 3({x})^2 + 5({x}) - 7 = {val:3d}")
""",
    "Which of the following pairs represents 'like terms'?",
    "4x²y and -7x²y",
    "4x²y and 4xy²",
    "A",
    "Correct! Both have identical algebraic factors (x²y).",
    "Incorrect. In the second pair, the powers of x and y differ."
)
''')

        # 11. Exponents and Powers
        f.write(r'''
add_c7(
    'c7_m_11', 'math', 'Ch 11', 'Exponents and Powers', 'घातांक और घात', 'gemh111', 'Pages 209 – 224', 13,
    'Repeated multiplication compressed: 10⁸ is 10 multiplied by itself 8 times! Laws of exponents: aᵐ · aⁿ = aᵐ⁺ⁿ and (aᵐ)ⁿ = aᵐⁿ.',
    '2 x 2 x 2 x 2 x 2 = 2⁵! Base 2 hai aur Exponent 5 hai. Same base multiply ho toh powers jud jaati hain: a^m * a^n = a^(m+n).',
    'घातांक और घात: बड़ी संख्याओं को संक्षेप में व्यक्त करना। घातांकों के नियम: aᵐ × aⁿ = aᵐ⁺ⁿ, aᵐ ÷ aⁿ = aᵐ⁻ⁿ, (aᵐ)ⁿ = aᵐⁿ, aᵐ × bᵐ = (ab)ᵐ, तथा a⁰ = 1। मानक रूप।',
    'Introduction, exponents, laws of exponents, multiplying powers with same base, dividing powers with same base, taking power of a power, decimal number system, expressing large numbers in standard form.',
    'ch11_exponents_and_powers.html', ['Exponents', 'Laws of Exponents', 'Power of Power', 'Pyodide'], 100,
    [{'page_num': '209'}, {'page_num': '214'}, {'page_num': '220'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌌 The King's Chessboard Grain</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Exponential Grain that Emptied an Empire</h3><p>An Indian scholar invented chess. The delighted king offered any reward. The scholar asked: <em>"Just 1 grain of wheat on the 1st square, 2 on the 2nd, 4 on the 3rd, doubling each square (\(2^0, 2^1, 2^2\\dots\))."</em> The king laughed, thinking it cheap. But by the 64th square, the total grains equaled \(2^{64} - 1 \\approx 1.84 \\times 10^{19}\\text{ grains}\)—more wheat than planet Earth has produced in all human history!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌌 Powers Ka Shortcut Niyam</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Multiply Mein Power Judti Hai</h3><p>Jab base same ho: \(2^3 \\times 2^4 = (2 \\times 2 \\times 2) \\times (2 \\times 2 \\times 2 \\times 2) = 2^7\)! Yaani seedha powers ko jodo: \(3 + 4 = 7\)! Aur divide mein powers ghat jati hain: \(2^7 / 2^3 = 2^4\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌌 a⁰ = 1 क्यों होता है?</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">शून्य घातांक का प्रमाण</h3><p>घातांक के नियम से: \(\\frac{a^m}{a^m} = a^{m-m} = a^0\)। परंतु किसी संख्या को उसी संख्या से भाग देने पर 1 प्राप्त होता है (\(\\frac{a^m}{a^m} = 1\)), अतः \(a^0 = 1\) (जहाँ \(a \\ne 0\))।</p></div>""",
    [
        make_page_marker('213', '11.3 Laws of Exponents'),
        make_theorem_box('Laws of Exponents:', '1. $$a^m \\times a^n = a^{m+n}$$<br>2. $$a^m \\div a^n = a^{m-n} \\quad (m > n)$$<br>3. $$(a^m)^n = a^{mn}$$<br>4. $$a^m \\times b^m = (ab)^m$$<br>5. $$\\frac{a^m}{b^m} = \\left(\\frac{a}{b}\\right)^m$$<br>6. $$a^0 = 1$$'),
        make_summary_box([
            'Very large numbers can be written compactly using standard form: k × 10ⁿ where 1 ≤ k < 10.',
            'Exponent tells how many times base is multiplied by itself.'
        ])
    ],
    """# Exponential Growth: King's Chessboard Simulation
squares = 64
total_grains = 0
print("First 8 squares of Chessboard:")
for sq in range(1, 9):
    grains_on_square = 2**(sq - 1)
    total_grains += grains_on_square
    print(f"  Square {sq:2d}: 2^{sq-1} = {grains_on_square:>4} grains | Cumulative: {total_grains:>5}")

full_total = 2**64 - 1
print(f"\nTotal grains on all 64 squares: {full_total:,}")
print(f"Scientific Standard Form: {full_total:.3e} grains!")
""",
    "Simplify: (2³)² × 2⁴",
    "2¹⁰ (since (2³)² = 2⁶, and 2⁶ * 2⁴ = 2¹⁰ = 1024)",
    "2⁹",
    "A",
    "Correct! (2³)² = 2^(3*2) = 2⁶; then 2⁶ * 2⁴ = 2^(6+4) = 2¹⁰.",
    "Incorrect. Multiply exponents in power of power: 3*2 = 6, then add 4 to get 10."
)
''')

        # 12. Symmetry: Rotational Magic
        f.write(r'''
add_c7(
    'c7_m_12', 'math', 'Ch 12', 'Symmetry: Rotational Magic', 'सममिति', 'gemh112', 'Pages 225 – 240', 13,
    'Line symmetry folds figures into mirror twins; rotational symmetry repeats appearance at angles of 90°, 120°, or 180° within a 360° turn.',
    'Mirror line symmetry folding line hoti hai. Rotational symmetry mein figure ghoom kar apne jaisi dikhti hai: Square ka order of rotational symmetry 4 hota hai (har 90° par)!',
    'सममिति: रैखिक सममिति (Line Symmetry) तथा घूर्णन सममिति (Rotational Symmetry)। घूर्णन का केंद्र, घूर्णन का कोण, तथा घूर्णन सममिति का क्रम (Order of Rotational Symmetry)।',
    'Lines of symmetry for regular polygons, rotational symmetry, line symmetry and rotational symmetry.',
    'ch12_symmetry.html', ['Symmetry', 'Rotational Symmetry', 'Order of Symmetry', 'Pyodide'], 90,
    [{'page_num': '225'}, {'page_num': '231'}, {'page_num': '236'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌀 The Ceiling Fan's Dance</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Order of Rotational Symmetry</h3><p>Look up at a 3-blade ceiling fan. When the fan rotates by \(120^\\circ\), it looks completely identical to its starting position! Rotate it another \(120^\\circ\) (total \(240^\\circ\)), and it looks identical again. At \(360^\\circ\), it completes the circle. Because it fits onto itself 3 times in a full turn, its <strong>Order of Rotational Symmetry is 3</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌀 Line Vs Rotational Symmetry</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Square Aur Rectangle Ka Farak</h3><p>Square mein 4 lines of symmetry hoti hain aur rotational symmetry ka order 4 hota hai (har 90° par). Rectangle mein 2 lines of symmetry hoti hain aur order 2 hota hai (har 180° par)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌀 घूर्णन सममिति का कोण</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">घूर्णन कोण = 360° / क्रम</h3><p>यदि किसी आकृति का घूर्णन सममिति क्रम \(n\) है, तो न्यूनतम घूर्णन कोण \(\\frac{360^\\circ}{n}\) होता है। समबाहु त्रिभुज (Equilateral triangle) का क्रम 3 तथा कोण \(120^\\circ\) होता है।</p></div>""",
    [
        make_page_marker('230', '12.2 Rotational Symmetry'),
        make_theorem_box('Symmetry Properties of Regular Polygons:', '• An \(n\)-sided regular polygon has <strong>\(n\) lines of symmetry</strong> and order of rotational symmetry <strong>\(n\)</strong>.<br>• Equilateral Triangle: 3 lines, Order 3 (Angle \(120^\\circ\)).<br>• Square: 4 lines, Order 4 (Angle \(90^\\circ\)).<br>• Regular Hexagon: 6 lines, Order 6 (Angle \(60^\\circ\)).<br>• Circle: <strong>Infinite</strong> lines of symmetry and infinite order of rotational symmetry.'),
        make_summary_box([
            'Rotational symmetry exists if an object looks identical at an angle < 360°.',
            'Every figure has at least rotational symmetry of order 1 (at 360° full turn).'
        ])
    ],
    """# Regular Polygon Symmetry Catalog
polygons = [
    ("Equilateral Triangle", 3, 120),
    ("Square", 4, 90),
    ("Regular Pentagon", 5, 72),
    ("Regular Hexagon", 6, 60),
    ("Regular Octagon", 8, 45)
]

print(f"{'Shape':<22} | {'Lines of Symmetry':<18} | {'Order':<8} | {'Angle of Rotation'}")
print("-" * 65)
for name, n, angle in polygons:
    print(f"{name:<22} | {n:>17} | {n:>6} | {angle:>15}°")
""",
    "What is the order of rotational symmetry and angle of rotation for a square?",
    "Order 4, Angle 90°",
    "Order 2, Angle 180°",
    "A",
    "Correct! A square looks identical at rotations of 90°, 180°, 270°, and 360° (Order 4).",
    "Incorrect. A square repeats every 90°, so its order is 4."
)
''')

        # 13. Visualising Solid Shapes
        f.write(r'''
add_c7(
    'c7_m_13', 'math', 'Ch 13', 'Visualising Solid Shapes', 'ठोस आकारों का चित्रण', 'gemh113', 'Pages 241 – 256', 13,
    'Euler’s Formula for 3D polyhedra: F + V - E = 2! Unfolding 3D boxes into 2D nets, isometric dot paper sketching, and cross-sections.',
    'Euler ka formula har polyhedron par chalta hai: Faces + Vertices - Edges = 2! Cube ka net 6 squares se milkar banta hai.',
    'ठोस आकारों का चित्रण: 2D तथा 3D आकृतियाँ। फलक (Faces F), शीर्ष (Vertices V), तथा किनारे (Edges E)। यूलर सूत्र (Euler’s Formula: F + V - E = 2)। ठोसों के जाल (Nets)। समदूरिक (Isometric) चित्र।',
    'Introduction: plane figures and solid shapes, faces edges and vertices, nets for building 3D shapes, drawing solids on a flat surface (oblique and isometric sketches), viewing different sections of a solid.',
    'ch13_visualising_solid_shapes.html', ['Euler Formula', 'Polyhedra', '3D Nets', 'Isometric', 'Pyodide'], 90,
    [{'page_num': '241'}, {'page_num': '246'}, {'page_num': '252'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📦 Leonhard Euler & The Polyhedron Law</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">F + V - E = 2: The Cosmic Law of All 3D Solids</h3><p>In 1752, Swiss mathematical titan Leonhard Euler discovered something astonishing about all 3-dimensional polyhedra. Count the flat Faces (\(F\)), count the sharp corner Vertices (\(V\)), and count the straight Edges (\(E\)). No matter how bizarre or complex the polyhedron is, <strong>\(F + V - E\) ALWAYS EQUALS 2</strong>! For a cube: \(6 + 8 - 12 = 2\)! For a tetrahedron: \(4 + 4 - 6 = 2\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📦 Dabba Khol Kar Net Banao</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">2D Sheet Se Banta Hai 3D Dabba</h3><p>Kisi bhi cardboard box ko kinaron se kaat kar flat zameen par bichha do, toh jo 2D shape milti hai use <strong>Net</strong> kehte hain. Cube ke net mein theek 6 squares hote hain jinhe fold karke dobara box banaya ja sakta hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📦 समदूरिक (Isometric) चित्र</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">डॉटेड शीट पर 3D का जादू</h3><p>समदूरिक बिंदीदार शीट (Isometric Dot Paper) पर 3D ठोसों के वास्तविक माप के अनुपात में चित्र बनाए जाते हैं जहाँ प्रत्येक बिंदु समबाहु त्रिभुज के जालक में व्यवस्थित होता है।</p></div>""",
    [
        make_page_marker('244', '13.2 Faces, Edges and Vertices'),
        make_theorem_box('Euler’s Formula for Polyhedra:', 'For any convex polyhedron with \(F\) faces, \(V\) vertices, and \(E\) edges: $$\\mathbf{F + V - E = 2}$$'),
        make_summary_box([
            'A net is a 2-dimensional skeleton-outline that can be folded to form a 3D solid.',
            'A cross-section is the two-dimensional surface obtained by slicing a 3D solid.'
        ])
    ],
    """# Euler's Formula Verification (F + V - E = 2)
polyhedra = [
    ("Cube / Cuboid", 6, 8, 12),
    ("Triangular Prism", 5, 6, 9),
    ("Tetrahedron (Triangular Pyramid)", 4, 4, 6),
    ("Square Pyramid", 5, 5, 8),
    ("Octahedron", 8, 6, 12)
]

print(f"{'Polyhedron':<30} | {'F':<3} | {'V':<3} | {'E':<3} | {'F + V - E'}")
print("-" * 55)
for name, f, v, e in polyhedra:
    res = f + v - e
    assert res == 2
    print(f"{name:<30} | {f:>2} | {v:>2} | {e:>2} | {res:>4} (Verified!)")
""",
    "For a square pyramid, count Faces (5) and Vertices (5). By Euler's formula, how many edges does it have?",
    "8 edges (since 5 + 5 - E = 2 -> E = 8)",
    "6 edges",
    "A",
    "Correct! F + V - E = 2 -> 5 + 5 - E = 2 -> 10 - E = 2 -> E = 8 edges.",
    "Incorrect. A square pyramid has 4 base edges and 4 sloping edges = 8 edges."
)
''')

        # ==============================================================================
        # CLASS 7 SCIENCE (13 Chapters: gesc101 - gesc113)
        # ==============================================================================
        f.write('''
# ==============================================================================
# CLASS 7 SCIENCE (13 Chapters: gesc101 - gesc113)
# ==============================================================================
''')

        # 1. Nutrition in Plants
        f.write(r'''
add_c7(
    'c7_s_01', 'science', 'Ch 01', 'Nutrition in Plants', 'पादपों में पोषण', 'gesc101', 'Pages 1 – 10', 13,
    'Photosynthesis: Green leaves convert sunlight, CO₂, and water into glucose and oxygen! Stomata regulate gas exchange and chlorophyll traps solar photons.',
    'Podhe sooraj ki dhoop, hawa se CO2 aur mitti se paani lekar apna khana (glucose) khud banate hain (Photosynthesis). Cuscuta (Amarbel) ek parasite hai.',
    'पादपों में पोषण: स्वपोषी पोषण (Autotrophic Nutrition) तथा प्रकाश-संश्लेषण (Photosynthesis: 6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂)। रंध्र (Stomata) एवं क्लोरोफिल। विषमपोषी (परजीवी अमरबेल, कीटभक्षी घटपर्णी, मृतजीवी कवक, सहजीवी लाइकेन)।',
    'Mode of nutrition in plants, photosynthesis - food making process in plants, other modes of nutrition in plants, saprotrophs, how nutrients are replenished in the soil.',
    'ch01_nutrition_in_plants.html', ['Photosynthesis', 'Chlorophyll', 'Symbiosis', 'Pyodide'], 100,
    [{'page_num': '1'}, {'page_num': '4'}, {'page_num': '8'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌿 Jan Ingenhousz & The Sunlit Bubbles</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1779: The Discovery of Photosynthesis</h3><p>In 1779, Dutch physician Jan Ingenhousz placed aquatic plants in jars of water. In darkness, nothing happened. But when exposed to bright sunlight, streams of microscopic gas bubbles poured from green leaves! He tested the gas: it was pure, life-giving <strong>Oxygen</strong>! Leaves are solar-powered chemical factories turning air and light into organic food!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌿 Amarbel Aur Pitcher Plant</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Shikari Podhe Aur Parasites</h3><p>Sabhi podhe apna khana khud nahi banate: <strong>Amarbel (Cuscuta)</strong> ke paas chlorophyll nahi hota, wo doosre pedon se poshan churaata hai (Parasite). <strong>Pitcher plant</strong> nitrogen ki kami poori karne ke liye keede-makodon ko pakad kar pacha leta hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌿 सहजीविता (Symbiosis) और लाइकेन</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">दोस्ती का अद्भुत उदाहरण</h3><p>लाइकेन (Lichen) में शैवाल (Alga) और कवक (Fungus) साथ-साथ रहते हैं। शैवाल प्रकाश-संश्लेषण से भोजन बनाता है और कवक उसे आश्रय, जल और पोषक तत्व देता है।</p></div>""",
    [
        make_page_marker('3', '1.2 Photosynthesis – Food Making Process in Plants'),
        make_theorem_box('Photosynthesis Chemical Equation:', '$$6CO_2 + 6H_2O \\xrightarrow[\\text{Chlorophyll}]{\\text{Sunlight}} C_6H_{12}O_6 (\\text{Glucose}) + 6O_2\\uparrow$$<br>• <strong>Stomata:</strong> Microscopic pores on leaf surfaces guarded by bean-shaped guard cells.<br>• <strong>Chlorophyll:</strong> Green pigment that captures solar photon energy.'),
        make_summary_box([
            'Solar energy is captured by the leaves and stored in the plant in the form of food.',
            'Lichen is a symbiotic association between an alga (autotroph) and a fungus (saprotroph).'
        ])
    ],
    """# Photosynthesis Chemical Balance Equation
# 6 CO2 (44 g/mol) + 6 H2O (18 g/mol) -> 1 C6H12O6 (180 g/mol) + 6 O2 (32 g/mol)
co2_molar = 44.0
h2o_molar = 18.0
glucose_molar = 180.0
o2_molar = 32.0

reactants = 6 * co2_molar + 6 * h2o_molar
products = glucose_molar + 6 * o2_molar

print(f"Reactants: 6 CO2 + 6 H2O = {6*co2_molar:.0f} + {6*h2o_molar:.0f} = {reactants:.0f} grams")
print(f"Products:  C6H12O6 + 6 O2 = {glucose_molar:.0f} + {6*o2_molar:.0f} = {products:.0f} grams")
print(f"Conservation of Mass verified: {reactants == products}")
""",
    "What are the tiny pores present on the surface of leaves through which gas exchange occurs called?",
    "Stomata",
    "Chlorophyll",
    "A",
    "Correct! Stomata are microscopic pores surrounded by guard cells that regulate CO2 and O2 exchange.",
    "Incorrect. Chlorophyll is the green pigment; stomata are the pore openings."
)
''')

        # 2. Nutrition in Animals
        f.write(r'''
add_c7(
    'c7_s_02', 'science', 'Ch 02', 'Nutrition in Animals', 'प्राणियों में पोषण', 'gesc102', 'Pages 11 – 23', 13,
    'Human digestion pipeline: Mouth salivary amylase, Stomach hydrochloric acid and pepsin, Liver bile emulsification, and Small intestine villi absorption.',
    'Khana pachane ka rasta: Mukh (saliva) -> Oesophagus -> Aamashay (Stomach ka acid) -> Chhoti aant (Small intestine jahan saara poshan absorb hota hai).',
    'प्राणियों में पोषण: अंतर्ग्रहण, पाचन, अवशोषण, स्वांगीकरण तथा निष्कासन। आमाशय में हाइड्रोक्लोरिक अम्ल (HCl)। यकृत (Liver) पित्त रस (Bile) स्रावित करता है। क्षुद्रांत्र (Small intestine) में रसांकुर (Villi)। रोमंथन (Rumination in cows)।',
    'Different ways of taking food, digestion in humans (mouth, food pipe, stomach, small intestine, absorption, large intestine), digestion in grass-eating animals, feeding and digestion in amoeba.',
    'ch02_nutrition_in_animals.html', ['Digestion', 'Alimentary Canal', 'Enzymes', 'Rumination', 'Pyodide'], 110,
    [{'page_num': '11'}, {'page_num': '16'}, {'page_num': '21'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🧪 William Beaumont & The Man with a Hole in His Stomach</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1822: Peeking Directly Inside a Living Stomach!</h3><p>In 1822, Canadian voyageur Alexis St. Martin was accidentally shot in the stomach at close range. US army surgeon Dr. William Beaumont saved his life, but the wound healed leaving an open fistula hole directly into his stomach! For 8 years, Beaumont lowered food tied to silk threads through the hole and watched stomach gastric juices (hydrochloric acid and pepsin) chemically dissolve meat in real time!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧪 Small Intestine Ke Villi</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Tennis Court Jitna Surface Area!</h3><p>Chhoti aant (Small Intestine) lagbhag 7.5 meters lambi hoti hai. Uski deewaron par ungliyon jaise laakhon ubhaar hote hain jinhe <strong>Villi</strong> kehte hain. Ye absorbed digested food ke liye surface area itna badha dete hain ki nutrients seedha blood mein chale jaate hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧪 रोमंथन (Rumination in Cows)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">जुगाली करने वाले पशु</h3><p>घास में प्रचुर मात्रा में सेलूलोज (Cellulose) होता है। गाय घास को जल्दी-जल्दी निगलकर आमाशय के एक भाग <strong>रूमेन (Rumen)</strong> में भंडारित कर लेती हैं। बाद में यह छोटे पिंडकों (Cud) के रूप में मुख में आता है जिसे वे चबाती हैं।</p></div>""",
    [
        make_page_marker('14', '2.2 Digestion in Humans'),
        make_theorem_box('Digestive Organs and Secretions:', '• <strong>Stomach:</strong> Secretes mucous, Hydrochloric acid (pH ~ 1.5-2.0 kills bacteria), and digestive enzymes (pepsin digests proteins).<br>• <strong>Liver:</strong> Largest gland in the body; secretes <strong>Bile juice</strong> stored in Gall bladder (emulsifies fats).<br>• <strong>Pancreas:</strong> Secretes pancreatic juice acting on carbs, fats, and proteins.<br>• <strong>Small Intestine:</strong> Complete digestion occurs here; villi absorb digested nutrients into bloodstream.'),
        make_summary_box([
            'Alimentary canal stretches from mouth cavity to anus (~ 9 meters total).',
            'Amoeba ingests food with finger-like pseudopodia and digests it in a food vacuole.'
        ])
    ],
    """# Human Digestive Pipeline Transit Time
pipeline = [
    ("Mouth & Pharynx", "Salivary Amylase", "Mastication & starch breakdown", "~1 minute"),
    ("Oesophagus", "Peristalsis", "Transport to stomach", "~5 seconds"),
    ("Stomach", "HCl & Pepsin", "Protein breakdown & acid churning", "2 - 4 hours"),
    ("Small Intestine", "Bile & Pancreatic", "Complete digestion & Villi absorption", "3 - 5 hours"),
    ("Large Intestine", "Water reabsorption", "Feces compaction", "10 - 24 hours")
]

for organ, sec, func, time_taken in pipeline:
    print(f"{organ:<16} | Secretion: {sec:<18} | Transit: {time_taken}")
""",
    "Which is the largest gland in the human body, responsible for secreting bile juice?",
    "Liver",
    "Pancreas",
    "A",
    "Correct! The liver is a reddish-brown gland situated on the right side of the abdomen and is the largest gland in the body.",
    "Incorrect. The liver is the largest gland; the pancreas is second."
)
''')

        # 3. Heat: Conduction, Convection & Radiation
        f.write(r'''
add_c7(
    'c7_s_03', 'science', 'Ch 03', 'Heat: Conduction, Convection & Radiation', 'ऊष्मा', 'gesc103', 'Pages 24 – 37', 13,
    'Heat flows from hotter to cooler bodies via Conduction in solids, Convection currents in fluids, and infrared Radiation across empty space!',
    'Solids mein heat Conduction se chalti hai, paani aur hawa mein Convection currents se, aur sooraj ki dhoop bina kisi medium ke Radiation se aati hai!',
    'ऊष्मा का स्थानांतरण: चालन (Conduction - ठोसों में), संवहन (Convection - द्रवों एवं गैसों में), तथा विकिरण (Radiation - बिना किसी माध्यम के)। समुद्री समीर (Sea Breeze) और थल समीर (Land Breeze)।',
    'Hot and cold, measuring temperature (clinical vs laboratory thermometer), transfer of heat (conduction, convection, radiation), sea breeze and land breeze, kinds of clothes we wear in summer and winter.',
    'ch03_heat_and_temperature.html', ['Thermodynamics', 'Conduction', 'Convection', 'Radiation', 'Pyodide'], 110,
    [{'page_num': '24'}, {'page_num': '29'}, {'page_num': '34'}],
    """<div class="story-narrative-card"><div class="story-character-badge">☀️ The Sun's 150-Million-Km Heat Beam</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Does Heat Cross 150 Million Km of Empty Vacuum?</h3><p>Between Earth and the Sun lies empty space: no solid metal, no water, and no air. Yet sunlight warms your face instantly! Neither Conduction nor Convection can work without matter. Heat travels across cosmic vacuum as electromagnetic infrared waves: the process of <strong>Radiation</strong>! All hot bodies radiate infrared energy!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">☀️ Sea Breeze Aur Land Breeze</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Samundar Kinare Din Aur Raat Ki Hawa</h3><p>Din mein zameen samundar ke paani se zyada tezi se garam hoti hai. Zameen ke upar ki hawa garam hokar upar uthti hai aur samundar ki thandi hawa uski jagah lene daudti hai: ise <strong>Sea Breeze</strong> kehte hain! Raat ko zameen jaldi thandi ho jati hai aur hawa ulti disha mein chalti hai (Land Breeze)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">☀️ डॉक्टरी थर्मामीटर (Clinical Thermometer)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">35°C से 42°C का पैमाना</h3><p>मानव शरीर का सामान्य तापमान 37°C (98.6°F) होता है। डॉक्टरी थर्मामीटर में पारे (Mercury) के स्तंभ के पास एक विभंग (Kink) होता है जो पारे के तल को अपने आप नीचे गिरने से रोकता है।</p></div>""",
    [
        make_page_marker('30', '3.5 Transfer of Heat'),
        make_theorem_box('The 3 Modes of Heat Transfer:', '1. <strong>Conduction:</strong> Process by which heat is transferred from hotter end to colder end in solids without bulk movement of particles.<br>2. <strong>Convection:</strong> Mode of heat transfer in liquids and gases where heated fluid rises and cooler fluid sinks in circular convection currents.<br>3. <strong>Radiation:</strong> Heat transfer that does not require any material medium (e.g. Solar radiation).'),
        make_summary_box([
            'Dark surfaces absorb and radiate more heat than light-coloured surfaces.',
            'Woollen clothes keep us warm in winter because wool is a poor conductor and traps air.'
        ])
    ],
    """# Heat Transfer Mechanisms Comparison
mechanisms = [
    ("Conduction", "Solids (Metals)", "Particle collisions without bulk movement", "Frying pan heating"),
    ("Convection", "Fluids (Liquids & Gases)", "Warm fluid rises, cold sinks (currents)", "Boiling water, Sea breeze"),
    ("Radiation", "Empty space / Vacuum", "Infrared electromagnetic waves", "Sun warming Earth, Campfire")
]

for name, medium, mechanism, example in mechanisms:
    print(f"{name:<12} | Medium: {medium:<22} | Eg: {example}")
""",
    "By which mode of heat transfer does energy from the Sun reach the Earth across empty space?",
    "Radiation",
    "Conduction",
    "A",
    "Correct! Radiation requires no material medium and travels across the vacuum of space.",
    "Incorrect. Conduction requires solid matter to transmit heat."
    , True, '../../../labs/3d_heat_convection_c7.html'
)
''')

        # 4. Acids, Bases and Salts
        f.write(r'''
add_c7(
    'c7_s_04', 'science', 'Ch 04', 'Acids, Bases and Salts', 'अम्ल, क्षारक और लवण', 'gesc104', 'Pages 38 – 47', 13,
    'Acids taste sour and turn blue litmus red; bases taste bitter, feel soapy, and turn red litmus blue! Acid + Base neutralizes into Salt + Water.',
    'Amla (Acid) khatte hote hain aur blue litmus ko laal kar dete hain. Base (Ksharak) kadwe hote hain aur red litmus ko neela kar dete hain. Dono milkar Salt aur Paani banate hain.',
    'अम्ल, क्षारक और लवण: प्राकृतिक सूचक (लिटमस - लाइकेन से प्राप्त, हल्दी, गुड़हल की पंखुड़ियाँ)। उदासीनीकरण (Neutralization: अम्ल + क्षारक → लवण + जल + ऊष्मा)। चींटी के डंक में फॉर्मिक अम्ल (कैलामाइन घोल से उपचार)।',
    'Acids and bases, natural indicators around us (litmus, turmeric, china rose), neutralisation, neutralisations in everyday life (indigestion, ant sting, factory wastes).',
    'ch04_acids_bases_salts.html', ['Acids and Bases', 'Litmus', 'Neutralisation', 'Pyodide'], 100,
    [{'page_num': '38'}, {'page_num': '42'}, {'page_num': '45'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🍋 The Lichen Paper Indicator</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Lichen Dye Decodes Chemistry</h3><p>In 1300, Spanish physician Arnaldus de Villa Nova extracted purple dye from coastal lichens. When dipped in sour lemon juice (acid), the paper instantly flashed <strong>BRIGHT RED</strong>! When dipped in bitter soap solution (base), it turned <strong>VIBRANT BLUE</strong>! This <strong>Litmus paper</strong> has been chemistry's most reliable truth-teller for over 700 years!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍋 Cheenti Ka Dank Aur Baking Soda</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Everyday Life Mein Neutralisation!</h3><p>Jab laal cheenti kat-ti hai toh skin mein <strong>Formic Acid</strong> daal deti hai jisse jalan hoti hai. Turant baking soda (base) ya calamine lotion lagane se acid neutralise ho jata hai aur jalan gayab ho jati hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍋 उदासीनीकरण अभिक्रिया (Neutralisation)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अम्ल + क्षारक → लवण + जल</h3><p>हाइड्रोक्लोरिक अम्ल (HCl) और सोडियम हाइड्रॉक्साइड (NaOH) की अभिक्रिया से सामान्य नमक (NaCl) और जल बनता है तथा ऊष्मा मुक्त होती है: \(HCl + NaOH \\to NaCl + H_2O + \\text{Heat}\)।</p></div>""",
    [
        make_page_marker('43', '4.3 Neutralisation'),
        make_theorem_box('Acid-Base Indicator Matrix:', '• <strong>Litmus Test:</strong> Acids turn Blue Litmus -> Red; Bases turn Red Litmus -> Blue.<br>• <strong>Phenolphthalein:</strong> Colourless in acid; turns Pink in base.<br>• <strong>Turmeric:</strong> Yellow in acid/neutral; turns Red in basic solution.<br>• <strong>Neutralisation:</strong> $$\\text{Acid} + \\text{Base} \\to \\text{Salt} + \\text{Water} + \\text{Heat}$$'),
        make_summary_box([
            'Acids are sour in taste; bases are bitter in taste and soapy to touch.',
            'Acidity in the stomach is cured by taking antacids like Milk of Magnesia (Magnesium hydroxide).'
        ])
    ],
    """# Indicator Color Simulation
def test_substance(substance_type):
    if substance_type == "Acid":
        return {"Litmus": "Red", "Turmeric": "Yellow (No change)", "Phenolphthalein": "Colourless"}
    elif substance_type == "Base":
        return {"Litmus": "Blue", "Turmeric": "Reddish-Brown", "Phenolphthalein": "Pink"}
    else:
        return {"Litmus": "Purple (Neutral)", "Turmeric": "Yellow", "Phenolphthalein": "Colourless"}

print("Indicator Color Reactions:")
for st in ["Acid (Lemon Juice)", "Base (Soap Solution)", "Neutral (Pure Water)"]:
    clean_st = st.split()[0]
    res = test_substance(clean_st)
    print(f"  {st:<22} -> Litmus: {res['Litmus']:<16} | Turmeric: {res['Turmeric']}")
""",
    "What colour does moist blue litmus paper turn when dipped into an acidic solution like lemon juice?",
    "Red",
    "Blue",
    "A",
    "Correct! Acids turn blue litmus paper red.",
    "Incorrect. Bases turn red litmus blue; acids turn blue litmus red."
)
''')

        # 5. Physical and Chemical Changes
        f.write(r'''
add_c7(
    'c7_s_05', 'science', 'Ch 05', 'Physical and Chemical Changes', 'भौतिक एवं रासायनिक परिवर्तन', 'gesc105', 'Pages 48 – 57', 13,
    'Physical changes alter shape or state reversibly with no new substance; Chemical changes form new molecular substances irreversibly (rusting, burning, crystallization).',
    'Baraf pighalna physical change hai (paani wapas baraf ban sakta hai). Lohe par jung lagna chemical change hai kyonki naya substance Iron Oxide banta hai.',
    'भौतिक एवं रासायनिक परिवर्तन: भौतिक परिवर्तन में कोई नया पदार्थ नहीं बनता (उत्क्रमणीय)। रासायनिक परिवर्तन में नए पदार्थ बनते हैं। मैग्नीशियम रिबन का दहन, जंग लगना (Rusting: 4Fe + 3O₂ + 2xH₂O → 2Fe₂O₃·xH₂O), तथा क्रिस्टलीकरण।',
    'Physical changes, chemical changes, a chemical change in detail (magnesium ribbon burning, copper sulphate and iron nail, baking soda and vinegar), rusting of iron, galvanisation, crystallisation.',
    'ch05_physical_chemical_changes.html', ['Chemical Reactions', 'Rusting', 'Galvanisation', 'Crystallisation', 'Pyodide'], 100,
    [{'page_num': '48'}, {'page_num': '52'}, {'page_num': '55'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🧪 The Green Iron Nail Magic</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Copper Sulphate Meets an Iron Nail</h3><p>Dissolve blue copper sulphate crystals in water. Drop a shiny iron nail into the beaker. Within 30 minutes, the electric blue solution turns murky light green, and the nail is coated in reddish-brown copper! Iron kicked copper out of solution: \(Fe + CuSO_4 \\to FeSO_4 + Cu\)! This is a true <strong>Chemical Change</strong>: irreversible and generating entirely new chemical compounds!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧪 Lohe Ka Dushman: Jung (Rust)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Galvanisation Se Lohe Ki Suraksha</h3><p>Lohe par jung lagne ke liye do cheezein zaroori hain: Oxygen aur Nami (Water vapour). Samundar kinare jung bohot tezi se lagta hai. Isse bachne ke liye lohe par Zinc ki layer chadhayi jati hai, jise <strong>Galvanisation</strong> kehte hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧪 क्रिस्टलीकरण (Crystallisation)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">शुद्ध ठोस प्राप्त करने का भौतिक प्रक्रम</h3><p>किसी अशुद्ध पदार्थ के संतृप्त विलयन (Saturated solution) को ठंडा करके उसके शुद्ध रवे (Crystals) प्राप्त करना <strong>क्रिस्टलीकरण</strong> कहलाता है। यह एक भौतिक परिवर्तन है।</p></div>""",
    [
        make_page_marker('51', '5.2 Chemical Changes & Rusting'),
        make_theorem_box('Classic Chemical Reactions:', '• <strong>Magnesium Combustion:</strong> $$2Mg + O_2 \\to 2MgO$$ (Dazzling white flame; dissolved in water gives base: \(MgO + H_2O \\to Mg(OH)_2\)).<br>• <strong>Iron Displacement:</strong> $$Fe + CuSO_4 (\\text{blue}) \\to FeSO_4 (\\text{green}) + Cu (\\text{brown})$$<br>• <strong>Rusting:</strong> $$4Fe + 3O_2 + 2xH_2O \\to 2Fe_2O_3 \\cdot xH_2O (\\text{Rust})$$'),
        make_summary_box([
            'Galvanisation is the process of depositing a layer of zinc on iron to prevent rusting.',
            'Crystallisation is a physical change used to purify substances.'
        ])
    ],
    """# Change Classifier: Physical vs Chemical
changes = {
    "Melting of Ice": ("Physical", "Reversible; no new substance formed"),
    "Burning of Candle Wax": ("Chemical & Physical", "Physical melting of wax + Chemical burning to CO2 & H2O"),
    "Rusting of Iron": ("Chemical", "Irreversible; forms new substance Iron Oxide (Fe2O3)"),
    "Digestion of Food": ("Chemical", "Enzymes break down complex food into simple molecules"),
    "Dissolving Sugar in Water": ("Physical", "Sugar can be recovered by evaporation")
}

for change, (ctype, reason) in changes.items():
    print(f"{change:<26} -> {ctype:<20} ({reason})")
""",
    "What is the process of depositing a protective layer of zinc metal on iron to prevent rusting called?",
    "Galvanisation",
    "Crystallisation",
    "A",
    "Correct! Galvanisation coats iron with zinc to shield it from oxygen and moisture.",
    "Incorrect. Crystallisation is a purification method; galvanisation prevents rusting."
)
''')

        # 6. Respiration in Organisms
        f.write(r'''
add_c7(
    'c7_s_06', 'science', 'Ch 06', 'Respiration in Organisms', 'जीवों में श्वसन', 'gesc106', 'Pages 58 – 69', 13,
    'Cellular respiration oxidizes glucose to release energy! Aerobic respiration produces 38 ATP with CO₂ and H₂O; anaerobic yields lactic acid causing muscle cramps.',
    'Aerobic respiration mein oxygen se glucose toot kar energy deta hai. Tez daudne par oxygen kam padne se muscles mein Lactic Acid banta hai jisse dard (cramps) hota hai.',
    'श्वसन: कोशिकीय श्वसन (Cellular Respiration)। वायवीय श्वसन (Aerobic: Glucose → CO₂ + H₂O + Energy) तथा अवायवीय श्वसन (Anaerobic: यीस्ट में एल्कोहॉल, पेशियों में लैक्टिक अम्ल)। मानव श्वसन तंत्र (डायफ्राम एवं पसलियाँ)।',
    'Why do we respire, breathing, how do we breathe, what do we breathe out, breathing in other animals (cockroach spiracles, earthworm skin, fish gills), respiration in plants.',
    'ch06_respiration_in_organisms.html', ['Respiration', 'Aerobic Anaerobic', 'Lactic Acid', 'Lungs', 'Pyodide'], 100,
    [{'page_num': '58'}, {'page_num': '62'}, {'page_num': '66'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🫁 The Sprinter's Sudden Muscle Cramp</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Your Legs Burn After a 100-Meter Sprint</h3><p>When you sprint at maximum speed, your muscle cells burn energy faster than your lungs can supply oxygen. Your muscles switch to emergency <strong>Anaerobic Respiration</strong>! Without oxygen, glucose partially breaks down into <strong>Lactic Acid</strong>. The accumulation of lactic acid crystals inside muscle fibres triggers agonizing muscle cramps! A hot bath increases blood flow and supplies oxygen to break down lactic acid!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🫁 Cockroach Aur Fish Ka Saans Lena</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Har Jeev Ke Paas Lungs Nahi Hote!</h3><p>Insaan lungs se saans lete hain. Par <strong>Cockroach</strong> ke sharir par chhote chhidra hote hain jinhe <strong>Spiracles</strong> kehte hain. <strong>Earthworm</strong> apni geeli skin se saans leta hai, aur <strong>Machhli</strong> apne Gills (galphade) se paani mein ghuli oxygen chhaan leti hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🫁 डायाफ्राम (Diaphragm) की गति</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अंतःश्वसन और उच्छ्वसन</h3><p>अंतःश्वसन (Inhalation) के दौरान पसलियाँ बाहर की ओर तथा डायाफ्राम नीचे की ओर गति करता है, जिससे वक्ष गुहा का आयतन बढ़ता है और हवा फेफड़ों में भर जाती है। उच्छ्वसन में डायाफ्राम ऊपर पूर्व स्थिति में आ जाता है।</p></div>""",
    [
        make_page_marker('60', '6.2 Respiration Pathways'),
        make_theorem_box('Respiration Chemical Pathways:', '• <strong>Aerobic Respiration:</strong> $$\\text{Glucose} \\xrightarrow{\\text{With } O_2} CO_2 + H_2O + \\text{Energy (38 ATP)}$$<br>• <strong>Anaerobic in Yeast:</strong> $$\\text{Glucose} \\xrightarrow{\\text{Without } O_2} \\text{Alcohol} + CO_2 + \\text{Energy}$$<br>• <strong>Anaerobic in Muscle Cells:</strong> $$\\text{Glucose} \\xrightarrow{\\text{Lack of } O_2} \\text{Lactic Acid} + \\text{Energy (causes cramps)}$$'),
        make_summary_box([
            'Breathing rate in a normal adult at rest is 15-18 breaths per minute.',
            'Exhaled air contains 16.4% oxygen and 4.4% carbon dioxide.'
        ])
    ],
    """# Respiration Gas Exchange Comparison (Inhaled vs Exhaled Air)
air_data = {
    "Oxygen (O2)": {"inhaled": 21.0, "exhaled": 16.4},
    "Carbon Dioxide (CO2)": {"inhaled": 0.04, "exhaled": 4.4},
    "Nitrogen & Others": {"inhaled": 78.96, "exhaled": 79.2}
}

print(f"{'Gas':<20} | {'Inhaled Air %':<15} | {'Exhaled Air %'}")
print("-" * 50)
for gas, vals in air_data.items():
    print(f"{gas:<20} | {vals['inhaled']:>10.2f}%    | {vals['exhaled']:>10.2f}%")
""",
    "What substance accumulates in our muscle cells during heavy exercise causing painful cramps?",
    "Lactic acid",
    "Alcohol",
    "A",
    "Correct! Partial breakdown of glucose due to temporary lack of oxygen produces lactic acid, causing cramps.",
    "Incorrect. Yeast produces alcohol; muscle cells produce lactic acid."
)
''')

        # 7. Transportation in Animals and Plants
        f.write(r'''
add_c7(
    'c7_s_07', 'science', 'Ch 07', 'Transportation in Animals and Plants', 'जंतुओं और पादपों में परिवहन', 'gesc107', 'Pages 70 – 81', 13,
    'William Harvey discovered blood circulation in 1628! Four-chambered heart pumps oxygenated blood via arteries and deoxygenated blood via veins.',
    'William Harvey ne prove kiya ki dil (Heart) ek pump hai jo khoon ko circulate karta hai. Arteries mein tez pressure hota hai, veins mein valves hote hain.',
    'परिसंचरण तंत्र (Circulatory System): रक्त (प्लाज्मा, RBC - हीमोग्लोबिन, WBC, प्लेटलेट्स)। धमनी (Artery) एवं शिरा (Vein)। हृदय की संरचना (चार कोष्ठ: दो अलिंद और दो निलय)। मानव उत्सर्जन तंत्र (वृक्क - Kidneys)। पादपों में जल परिवहन (जाइलम और वाष्पोत्सर्जन)।',
    'Circulatory system, blood, blood vessels, heart, heartbeat, excretion in animals, human excretory system, transport of substances in plants.',
    'ch07_transportation_animals_plants.html', ['Circulatory System', 'Heart', 'Kidneys', 'Xylem', 'Pyodide'], 100,
    [{'page_num': '70'}, {'page_num': '74'}, {'page_num': '78'}],
    """<div class="story-narrative-card"><div class="story-character-badge">❤️ William Harvey & The Valves in the Veins</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1628: The Hydraulic Miracle of the Double Loop</h3><p>For 1,400 years, doctors believed Galen's myth that liver creates new blood daily which is consumed by the body like fuel. In 1628, English physician William Harvey tied a tourniquet around a man's arm and proved that veins have one-way valves. The heart beats 100,000 times a day, pumping the exact same 5 litres of blood in a continuous, closed closed-circuit loop!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">❤️ Artery Vs Vein Ka Farak</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Valves Aur Moti Deewarein</h3><p><strong>Arteries (Dhamani):</strong> Dil se pure oxygen-rich khoon tezi se le jaati hain, isiliye inki deewarein moti aur elastic hoti hain.<br><strong>Veins (Shira):</strong> Sharir se impure khoon wapas dil tak laati hain; inke andar <strong>Valves</strong> hote hain taaki khoon ulta na bahe!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">❤️ मानव उत्सर्जन तंत्र (Excretory System)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">वृक्क (Kidneys) द्वारा रक्त का निस्यंदन</h3><p>दो वृक्क (गुर्दे) रक्त को छानकर यूरिया और विषैले अपशिष्ट को अलग करते हैं। मूत्रवाहिनी (Ureters), मूत्राशय (Bladder) तथा मूत्रमार्ग (Urethra) मिलकर उत्सर्जन तंत्र बनाते हैं। वयस्क 24 घंटे में 1 से 1.8 लीटर मूत्र उत्सर्जित करता है।</p></div>""",
    [
        make_page_marker('73', '7.1.3 The Heart and Blood Circulation'),
        make_theorem_box('Heart Chambers & Vessels:', '• <strong>4 Chambers:</strong> Two upper Atria (Right and Left) and two lower Ventricles (Right and Left).<br>• <strong>Pulmonary Artery:</strong> The ONLY artery that carries deoxygenated blood (from Right Ventricle to Lungs).<br>• <strong>Pulmonary Vein:</strong> The ONLY vein that carries oxygenated blood (from Lungs to Left Atrium).<br>• Pulse rate of resting healthy adult: <strong>72 to 80 beats per minute</strong>.'),
        make_summary_box([
            'Platelets in blood form clots to stop bleeding from wounds.',
            'Transpiration creates a suction pull that transports water to great heights in tall trees.'
        ])
    ],
    """# Heartbeat & Blood Volume Output Simulator
beats_per_min = 72
stroke_volume_ml = 70.0  # ml pumped per beat

cardiac_output_l_min = (beats_per_min * stroke_volume_ml) / 1000.0
daily_pump_litres = cardiac_output_l_min * 60 * 24

print(f"Resting Heart Rate: {beats_per_min} beats/min")
print(f"Volume per beat: {stroke_volume_ml} ml")
print(f"Cardiac Output: {cardiac_output_l_min:.2f} Litres per minute (~ entire blood volume circulated every minute!)")
print(f"Total blood pumped per day: {daily_pump_litres:,.0f} Litres!")
""",
    "Which blood vessel is an exception that carries oxygen-rich blood from the lungs back to the heart?",
    "Pulmonary Vein",
    "Pulmonary Artery",
    "A",
    "Correct! The pulmonary vein carries oxygenated blood from the lungs into the left atrium.",
    "Incorrect. The pulmonary artery carries deoxygenated blood to the lungs."
)
''')

        # 8. Reproduction in Plants
        f.write(r'''
add_c7(
    'c7_s_08', 'science', 'Ch 08', 'Reproduction in Plants', 'पादप में जनन', 'gesc108', 'Pages 82 – 93', 13,
    'Flowers are reproductive engines: Stamen bears pollen anthers and Pistil bears ovules! Wind, water, and animals disperse seeds to colonize new ground.',
    'Phool plant ka reproductive organ hai. Male part Stamen (Pollen) hai aur Female part Pistil (Ovary) hai. Seed dispersal hawa, paani aur janwaron se hota hai.',
    'पादप में जनन: कायिक प्रवर्धन (Vegetative Propagation - कलम, मुकुलन, खंडन, बीजाणु निर्माण)। पुष्प की संरचना: पुंकेसर (Stamen - नर जननांग) और स्त्रीकेसर (Pistil - मादा जननांग)। परागण (Pollination: स्व-परागण एवं पर-परागण) तथा बीज प्रकीर्णन।',
    'Modes of reproduction, asexual reproduction (vegetative propagation, budding, fragmentation, spore formation), sexual reproduction (flowers, pollination, fertilisation), fruits and seed formation, seed dispersal.',
    'ch08_reproduction_in_plants.html', ['Plant Reproduction', 'Pollination', 'Seed Dispersal', 'Pyodide'], 100,
    [{'page_num': '82'}, {'page_num': '87'}, {'page_num': '91'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌺 The Bee's Velvet Pollen Basket</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Secret Contract Between Flowers and Insects</h3><p>Why do flowers produce fragrant sweet nectar and vibrant colorful petals? It is an advertising billboard for insects! When a bumblebee lands to sip nectar, sticky yellow pollen grains from the male anther dust its fuzzy velvet legs. When it flies to another flower, that pollen brushes onto the female stigma: <strong>Cross-Pollination</strong>! A brilliant symbiotic partnership!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌺 Kayik Pravardhan (Vegetative Propagation)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Bina Beej Ke Naya Paudha!</h3><p>Gulaab ki daali (stem cutting) kaat kar mitti mein lagao toh naya gulaab ug aata hai! Aloo par bani 'aankhein' (buds) naye aaloo ke podhe paida karti hain, aur <strong>Bryophyllum</strong> ki patti ke kinaron se hi naye podhe nikal aate hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌺 परागण और निषेचन (Fertilisation)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">युग्मनज (Zygote) का निर्माण</h3><p>परागकणों का परागकोश से वर्तिकाग्र (Stigma) पर स्थानांतरण <strong>परागण</strong> कहलाता है। परागकण से निकली पराग नलिका अंडाशय में बीजांड तक पहुँचती है जहाँ नर और मादा युग्मक मिलकर युग्मनज (Zygote) बनाते हैं जो बीज में विकसित होता है।</p></div>""",
    [
        make_page_marker('86', '8.2 Sexual Reproduction in Flowers'),
        make_theorem_box('Flower Anatomy & Seed Dispersal:', '• <strong>Stamen (Male):</strong> Filament + Anther (produces pollen grains).<br>• <strong>Pistil (Female):</strong> Stigma + Style + Ovary (contains ovules).<br>• <strong>Pollination:</strong> Transfer of pollen from anther to stigma (Self or Cross).<br>• <strong>Seed Dispersal Agents:</strong><br>• <em>Wind:</em> Winged seeds (Drumstick, maple), hairy seeds (Madar/Aak).<br>• <em>Water:</em> Fibrous floating coats (Coconut).<br>• <em>Animals:</em> Spiny hooked seeds (Xanthium).'),
        make_summary_box([
            'Vegetative propagation produces exact clones of the parent plant in shorter time.',
            'Ovary develops into the fruit and ovules develop into seeds containing the embryo.'
        ])
    ],
    """# Seed Dispersal Mechanism Catalog
dispersal_modes = {
    "Winged Seeds (Wind)": ["Drumstick", "Maple"],
    "Hairy Seeds (Wind)": ["Madar (Aak)", "Sunflower"],
    "Water Dispersal": ["Coconut (fibrous coat)", "Lotus"],
    "Animal Hooks & Spines": ["Xanthium", "Urena"],
    "Explosive Bursting": ["Balsam", "Castor"]
}

for mode, examples in dispersal_modes.items():
    print(f"{mode:<24}: {', '.join(examples)}")
""",
    "Which plant propagates vegetatively through vegetative buds present on the margins of its leaves?",
    "Bryophyllum",
    "Rose",
    "A",
    "Correct! Bryophyllum leaves bear adventitious buds in the notches of their margins that grow into new plantlets.",
    "Incorrect. Roses propagate through stem cuttings; Bryophyllum propagates through leaves."
)
''')

        # 9. Motion and Time
        f.write(r'''
add_c7(
    'c7_s_09', 'science', 'Ch 09', 'Motion and Time', 'गति एवं समय', 'gesc109', 'Pages 94 – 105', 13,
    'Galileo’s simple pendulum oscillates with constant periodic time period: T = 2π√(L/g)! Speed is distance divided by time (v = d/t).',
    'Galileo ne pendulum ki periodicity khoji: time period sirf dhage ki lambai (length) par depend karta hai! Speed = Distance / Time.',
    'गति एवं समय: चाल = दूरी / समय (Speed = Distance / Time, SI मात्रक m/s)। सरल लोलक (Simple Pendulum) का आवर्तकाल (Time Period)। ऑडोमीटर (दूरी) तथा स्पीडोमीटर (चाल)। दूरी-समय ग्राफ।',
    'Speed, measurement of time, units of time and speed, periodic motion of a pendulum, measuring speed, distance-time graph.',
    'ch09_motion_and_time.html', ['Speed and Velocity', 'Pendulum', 'Galileo', 'Distance Time Graph', 'Pyodide'], 100,
    [{'page_num': '94'}, {'page_num': '98'}, {'page_num': '102'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⏳ Galileo & The Swinging Cathedral Chandelier</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1583: Timing Pendulums with His Own Pulse</h3><p>In 1583 in the cathedral of Pisa, 19-year-old Galileo Galilei watched a bronze chandelier swinging in the breeze. Using his own pulse as a clock, he discovered that whether the swing was wide or tiny, each back-and-forth swing took the <strong>EXACT SAME TIME</strong>! This <em>isochronism</em> led Christiaan Huygens in 1656 to invent the pendulum clock, humanity's first precise timepiece!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⏳ Speedometer Aur Odometer</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Dashboard Ke Do Meters Ka Farak</h3><p>Gadi ke dashboard par do meters hote hain: <strong>Speedometer</strong> us waqt gadi ki chal rahi speed (km/h) batata hai. <strong>Odometer</strong> ye batata hai ki gadi ne shuru se lekar ab tak kul kitne kilometer doori (distance) tay ki hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⏳ सरल लोलक (Simple Pendulum)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">आवर्तकाल (Time Period)</h3><p>लोलक द्वारा एक पूर्ण दोलन (One complete oscillation) पूरा करने में लगे समय को उसका <strong>आवर्तकाल</strong> कहते हैं। लोलक का आवर्तकाल गोलक (Bob) के द्रव्यमान पर निर्भर नहीं करता, केवल लोलक की लंबाई पर निर्भर करता है।</p></div>""",
    [
        make_page_marker('96', '9.2 Simple Pendulum & Time Measurement'),
        make_theorem_box('Kinematic & Pendulum Formulas:', '• <strong>Speed Formula:</strong> $$\\mathbf{\\text{Speed} = \\frac{\\text{Total Distance Covered}}{\\text{Total Time Taken}}}$$<br>• SI unit of speed is <strong>m/s</strong> (meters per second); commercial unit is <strong>km/h</strong> (\(1\\text{ km/h} = \\frac{5}{18}\\text{ m/s}\)).<br>• <strong>Pendulum Time Period:</strong> $$T = 2\\pi \\sqrt{\\frac{L}{g}}$$<br>• Straight line distance-time graph represents <strong>uniform speed</strong>.'),
        make_summary_box([
            'Basic unit of time is second (s); larger units are minute (min) and hour (h).',
            'Speedometer records speed directly in km/h; Odometer measures distance moved in km.'
        ])
    ],
    """# Pendulum Time Period Simulator: T = 2 * pi * sqrt(L / g)
import math

g = 9.8  # m/s^2
lengths = [0.25, 0.5, 1.0, 2.0]  # meters

print(f"{'Pendulum Length (m)':<22} | {'Time Period (Seconds)'}")
print("-" * 45)
for L in lengths:
    T = 2 * math.pi * math.sqrt(L / g)
    print(f"L = {L:4.2f} m                | T = {T:4.2f} seconds")
print("Notice: A 1-meter pendulum takes almost exactly 2.0 seconds for one swing (a 'seconds pendulum')!")
""",
    "What instrument installed in automobiles directly measures and displays the distance traveled in kilometers?",
    "Odometer",
    "Speedometer",
    "A",
    "Correct! The odometer records the total distance moved by the vehicle in kilometers.",
    "Incorrect. The speedometer measures instantaneous speed; the odometer measures distance."
)
''')

        # 10. Electric Current and its Effects
        f.write(r'''
add_c7(
    'c7_s_10', 'science', 'Ch 10', 'Electric Current and its Effects', 'विद्युत धारा और इसके प्रभाव', 'gesc110', 'Pages 106 – 118', 13,
    'Hans Christian Oersted proved electric currents generate magnetic fields! Electromagnets power crane lifters and electric doorbells.',
    'Electric current se do bade effects hote hain: 1. Heating effect (Heater, Geyser, fuse wire), 2. Magnetic effect (Oersted ne khoja; taar ke chaaron taraf magnetic field banti hai).',
    'विद्युत धारा के प्रभाव: तापीय प्रभाव (Heating Effect - निक्रोम हीटिंग एलिमेंट, विद्युत फ्यूज)। विद्युत चुंबक (Electromagnet)। चुंबकीय प्रभाव (हेंस क्रिश्चियन ओरस्टेड 1820)। विद्युत घंटी (Electric Bell)।',
    'Symbols of electric components, heating effect of electric current, electric fuse, magnetic effect of electric current, electromagnet, electric bell.',
    'ch10_electric_current_effects.html', ['Electromagnetism', 'Electric Fuse', 'Heating Effect', 'Pyodide'], 100,
    [{'page_num': '106'}, {'page_num': '110'}, {'page_num': '115'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🧲 Hans Christian Oersted & The Twitching Compass</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1820: The Accidental Birth of Electromagnetism</h3><p>In April 1820 in Copenhagen, Danish professor Hans Christian Oersted was demonstrating an electric battery to students. By sheer coincidence, a magnetic compass lay right beside a copper wire. When Oersted closed the switch, the compass needle violently deflected! Electricity was NOT separate from magnetism: <strong>electric current creates an invisible magnetic field</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧲 Electric Fuse Ka Suraksha Bandhan</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Short Circuit Hone Par Pighal Jata Hai</h3><p>Gharon mein lagne wala Fuse ek aise wire se banta hai jiska melting point bohot kam hota hai. Agar achanak bohot zyada current aa jaye ya short-circuit ho, toh heating effect (\(H = I^2Rt\)) se fuse wire pighal kar toot jata hai aur ghar ke mehenge appliances jalne se bach jaate hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧲 विद्युत चुंबक (Electromagnet)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">लोहे की कील पर तार लपेटना</h3><p>एक लोहे की कील पर विद्युतरोधी ताँबे के तार की कुंडली लपेटकर करंट प्रवाहित करने पर कील एक शक्तिशाली चुंबक की तरह व्यवहार करती है। करंट बंद करते ही उसका चुंबकत्व समाप्त हो जाता है। क्रेन में भारी स्क्रैप उठाने के लिए इनका उपयोग होता है।</p></div>""",
    [
        make_page_marker('112', '10.3 Magnetic Effect of Electric Current'),
        make_theorem_box('Key Electromagnetic Principles:', '• <strong>Heating Effect:</strong> When current flows through a high-resistance wire (Nichrome), it gets intensely hot (Electric irons, toasters, room heaters).<br>• <strong>Electric Fuse:</strong> Safety device containing a wire with low melting point that breaks the circuit under excessive current (Modern houses use MCBs - Miniature Circuit Breakers).<br>• <strong>Magnetic Effect:</strong> Discovered by H.C. Oersted (1820). An electric current flowing in a wire deflects a magnetic compass needle.'),
        make_summary_box([
            'An electromagnet is a temporary magnet powered by electric current.',
            'Electric bells use an electromagnet to rapidly strike a gong.'
        ])
    ],
    """# Joule's Heating Effect Simulator: H = I^2 * R * t
# Current I (Amperes), Resistance R (Ohms), time t (seconds)
currents = [1.0, 2.0, 5.0, 10.0]  # Amperes
R_heater = 20.0                   # Ohms
time_s = 60.0                     # 1 minute

print(f"Heating Effect for Resistance R = {R_heater} Ohms over {time_s} seconds:\n{'Current (Amps)':<15} | {'Heat Energy Produced (Joules)'}")
print("-" * 45)
for I in currents:
    heat = (I**2) * R_heater * time_s
    print(f"I = {I:>4.1f} A        | {heat:>12,.0f} Joules")
""",
    "Who first discovered in 1820 that an electric current produces a magnetic field around it?",
    "Hans Christian Oersted",
    "Michael Faraday",
    "A",
    "Correct! Hans Christian Oersted noticed the deflection of a compass needle near a current-carrying wire.",
    "Incorrect. Faraday discovered electromagnetic induction; Oersted discovered the magnetic effect of current."
    , True, '../../../labs/3d_electric_circuit.html'
)
''')

        # 11. Light: Mirrors and Lenses
        f.write(r'''
add_c7(
    'c7_s_11', 'science', 'Ch 11', 'Light: Mirrors and Lenses', 'प्रकाश', 'gesc111', 'Pages 119 – 136', 13,
    'Light travels in straight lines! Concave mirrors converge light for dentist zoom views; convex mirrors diverge light for rear-view vehicle road coverage.',
    'Plane mirror virtual aur erect image banata hai jisme lateral inversion (left ka right) hota hai. Convex mirror hamesha chhoti seedhi image banata hai isiliye gadiyon ke side mirror mein lagta hai.',
    'प्रकाश: प्रकाश सरल रेखा के अनुदिश गमन करता है। समतल दर्पण (पार्श्व परावर्तन - Lateral Inversion)। गोलीय दर्पण: अवतल दर्पण (Concave - दंत चिकित्सक) तथा उत्तल दर्पण (Convex - वाहनों का पश्च-दृश्य दर्पण)। लेंस: उत्तल (अभिसारी) एवं अवतल (अपसारी)। श्वेत प्रकाश में 7 रंग (न्यूटन की डिस्क)।',
    'Light travels along straight lines, reflection of light, right or left (lateral inversion), playing with spherical mirrors, images formed by lenses, sunlight: white or coloured.',
    'ch11_light.html', ['Optics', 'Concave Convex Mirrors', 'Lenses', 'Newton Disc', 'Pyodide'], 110,
    [{'page_num': '119'}, {'page_num': '125'}, {'page_num': '132'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🔍 Isaac Newton & The Rainbow in the Dark</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1666: Splitting White Sunlight into Seven Splendours</h3><p>In 1666, young Isaac Newton darkened his room in Cambridge, pierced a tiny hole in the shutter to let a sunbeam in, and placed a glass triangular prism in its path. On the opposite wall exploded a breathtaking rainbow: <strong>VIBGYOR</strong> (Violet, Indigo, Blue, Green, Yellow, Orange, Red)! White light was NOT pure: it is a blend of all 7 colors! He confirmed this by spinning a <strong>Newton's Disc</strong>—the spinning colors merged back into white!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔍 AMBULANCE Ulta Kyon Likha Hota Hai?</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Lateral Inversion Ka Asli Reason</h3><p>Plane mirror mein left side right dikhti hai aur right side left dikhti hai (Lateral Inversion). Ambulance gaadi ke aage 'AMBULANCE' ulta likha hota hai taaki aage chal rahi gaadi ka driver apne rearview mirror mein dekhe toh use bilkul <strong>SEEDHA</strong> padhne mein aaye aur wo rasta de sake!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔍 गोलीय दर्पणों का उपयोग</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अवतल बनाम उत्तल दर्पण</h3><p><strong>अवतल दर्पण (Concave):</strong> पास रखने पर आवर्धित (Bigger) आभासी प्रतिबिंब बनाता है, अतः दंत चिकित्सक दाँत देखने के लिए और टॉर्च में परावर्तक के रूप में इसका प्रयोग करते हैं।<br><strong>उत्तल दर्पण (Convex):</strong> सदैव छोटा, सीधा प्रतिबिंब बनाता है और बहुत बड़े क्षेत्र को दिखाता है, अतः वाहनों के रियर-व्यू मिरर में प्रयोग होता है।</p></div>""",
    [
        make_page_marker('124', '11.4 Spherical Mirrors & Lenses'),
        make_theorem_box('Mirror and Lens Summary:', '• <strong>Plane Mirror:</strong> Virtual, erect, same size as object; laterally inverted.<br>• <strong>Concave Mirror:</strong> Converging mirror; forms real/inverted images (and magnified virtual image when close).<br>• <strong>Convex Mirror:</strong> Diverging mirror; always forms virtual, erect, and diminished image (vehicle side mirrors).<br>• <strong>Convex Lens:</strong> Thicker in middle; converging lens; used in magnifying glasses.<br>• <strong>Concave Lens:</strong> Thinner in middle; diverging lens.'),
        make_summary_box([
            'Real image can be caught on a screen; Virtual image cannot be caught on a screen.',
            'White sunlight consists of seven colours (VIBGYOR).'
        ])
    ],
    """# Light Spectrum Frequencies & Wavelengths
spectrum = [
    ("Red", 700, "Lowest frequency, least bent by prism"),
    ("Orange", 620, "Warm color"),
    ("Yellow", 580, "High sensitivity to human eye"),
    ("Green", 530, "Middle spectrum"),
    ("Blue", 470, "Scattered easily in atmosphere"),
    ("Indigo", 430, "Deep spectral blue"),
    ("Violet", 400, "Highest frequency, bent most by prism")
]

print("Visible Light Spectrum (VIBGYOR):")
for col, wl, desc in spectrum:
    print(f"  {col:<8} | Wavelength ~ {wl} nm | {desc}")
""",
    "Why are convex mirrors used as rear-view mirrors in cars and motorcycles?",
    "Because they always form an erect, diminished image and provide a wide field of view",
    "Because they magnify the vehicles behind them",
    "A",
    "Correct! Convex mirrors diverge rays, enabling drivers to view a much wider section of the road.",
    "Incorrect. Convex mirrors diminish the image size to expand the total field of view."
    , True, '../../../labs/3d_light_prism.html'
)
''')

        # 12. Forests: Our Lifeline
        f.write(r'''
add_c7(
    'c7_s_12', 'science', 'Ch 12', 'Forests: Our Lifeline', 'वन: हमारी जीवन रेखा', 'gesc112', 'Pages 137 – 147', 13,
    'Forests act as the green lungs of Earth and natural water purifying sponges: canopy architecture, food webs, and nutrient recycling by decomposers.',
    'Jangal dharti ke hare phephade (green lungs) hain! Canopy sabse upar ki chhat hoti hai. Decomposers mare huye pedon ko humus (mitti ka poshan) mein badalte hain.',
    'वन: हमारी जीवन रेखा। वितान (Canopy) और अधोतल (Understorey)। वन पृथ्वी के हरे फेफड़े (Green Lungs) हैं। अपघटक (Decomposers) सूक्ष्मजीव जो मृत कार्बनिक पदार्थों को ह्यूमस (Humus) में बदलते हैं। वन भू-जल पुनर्भरण और मृदा अपरदन रोकते हैं।',
    'Visit to a forest, canopy and crown, food chains in forest, decomposers and humus, forest as green lungs, water cycle and soil erosion prevention.',
    'ch12_forests_our_lifeline.html', ['Ecology', 'Forest Canopy', 'Green Lungs', 'Humus', 'Pyodide'], 90,
    [{'page_num': '137'}, {'page_num': '141'}, {'page_num': '145'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌲 The Green Lungs of Mother Earth</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Forests Pump Oxygen and Purify Rainfall</h3><p>Step inside a dense tropical rainforest. The massive branches interlock high overhead forming an unbroken green ceiling called the <strong>Canopy</strong>. Heavy torrential raindrops do not slam directly into the earth; the canopy breaks their impact into a gentle mist! Forest roots drink water like an enormous natural sponge, recharging underground aquifers and releasing pure oxygen into the atmosphere!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌲 Decomposers Ka Invisible Safai Abhiyaan</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Jangal Ka Kachra Kahan Gayab Ho Jata Hai?</h3><p>Jangal mein sukhi pattiyan aur mare huye janwar kabhi ikkathe hokar dher nahi bante! Kyon? Kyonki zameen mein laakhon <strong>Decomposers</strong> (microscopic bacteria aur fungi) hote hain jo saare kachre ko kaali upjaau mitti yaani <strong>Humus</strong> mein badal dete hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌲 खाद्य शृंखला (Food Chain)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">घास → कीट → मेंढक → सर्प → गरुड़</h3><p>वन में अनेक खाद्य शृंखलाएँ परस्पर जुड़कर <strong>खाद्य जाल (Food Web)</strong> बनाती हैं। यदि एक शृंखला बाधित होती है तो संपूर्ण पारिस्थितिकी तंत्र प्रभावित होता है।</p></div>""",
    [
        make_page_marker('140', '12.2 Structure of Forest & Ecosystem Functions'),
        make_theorem_box('Forest Canopy Strata & Roles:', '• <strong>Crown:</strong> Branchy part of a tree above the stem.<br>• <strong>Canopy:</strong> Roof formed by the crowns of tall trees over other plants.<br>• <strong>Understorey:</strong> Different horizontal layers formed below canopy (shrubs, herbs, tall grasses).<br>• <strong>Decomposers:</strong> Microorganisms that convert dead plants and animals into nutrient-rich dark <strong>humus</strong>.<br>• <strong>Green Lungs:</strong> Forests balance atmospheric O2 and CO2 ratios through photosynthesis.'),
        make_summary_box([
            'Forests protect soil from erosion by binding soil particles with extensive root networks.',
            'Forests act as natural absorbers of rainwater and maintain the water table.'
        ])
    ],
    """# Forest Ecosystem Trophic Energy Pyramid
# 10% Energy Transfer Law between levels (Joules)
sunlight_energy = 1000000.0  # Joules
plants_producers = sunlight_energy * 0.01   # 1% solar capture = 10,000 J
herbivores = plants_producers * 0.10        # 1,000 J
carnivores = herbivores * 0.10              # 100 J
apex_predator = carnivores * 0.10           # 10 J

print("Trophic Energy Pyramid in Forest Food Chain:")
print(f"  Solar Radiation: {sunlight_energy:,.0f} J")
print(f"  Producers (Trees/Plants): {plants_producers:,.0f} J")
print(f"  Herbivores (Deer/Insects): {herbivores:,.0f} J")
print(f"  Primary Carnivores (Frogs/Foxes): {carnivores:,.0f} J")
print(f"  Apex Predators (Tigers/Eagles): {apex_predator:,.0f} J")
""",
    "What are the microorganisms that convert dead plant and animal tissues into rich dark humus called?",
    "Decomposers",
    "Parasites",
    "A",
    "Correct! Decomposers (bacteria and fungi) break down organic remains into humus, recycling soil nutrients.",
    "Incorrect. Parasites feed on living hosts; decomposers consume dead matter."
)
''')

        # 13. Wastewater Story
        f.write(r'''
add_c7(
    'c7_s_13', 'science', 'Ch 13', 'Wastewater Story', 'अपशिष्ट जल की कहानी', 'gesc113', 'Pages 148 – 158', 13,
    'Sewage treatment cleans dirty water! Wastewater Treatment Plants (WWTP) use physical bar screens, grit settling, aeration digestion, and chlorine disinfection.',
    'Gande paani ko saaf karne ke 3 stages: 1. Bar screens (plastics ko rokna), 2. Grit chamber (ret aur kankad baithna), 3. Aeration tank (bacteria gande kachre ko digest karte hain).',
    'अपशिष्ट जल शोधन संयंत्र (WWTP - Wastewater Treatment Plant): भौतिक, रासायनिक तथा जैविक उपचार। बार स्क्रीन, ग्रिट एवं बालू अलग करना, आपंक (Sludge) से बायोगैस उत्पादन, तथा वातन (Aeration)। रोगाणुनाशन के लिए क्लोरीन या ओजोन।',
    'Water our lifeline, what is sewage, water freshens up an eventful journey, wastewater treatment plant (WWTP), better housekeeping practices, sanitation and disease, alternative arrangement for sewage disposal.',
    'ch13_wastewater_story.html', ['WWTP', 'Water Treatment', 'Sanitation', 'Biogas', 'Pyodide'], 90,
    [{'page_num': '148'}, {'page_num': '152'}, {'page_num': '156'}],
    """<div class="story-narrative-card"><div class="story-character-badge">💧 The Wastewater Rebirth Machine</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Black Sewage Becomes Sparkling Water Again</h3><p>Every flush from city toilets flows into a massive <strong>Wastewater Treatment Plant (WWTP)</strong>. Giant metal bar screens first sift out plastics and rags. Then settling tanks let gravel and human sludge sink to the bottom where anaerobic bacteria digest it into flammable <strong>Biogas fuel</strong>! Finally, powerful air bubblers inject oxygen so aerobic bacteria devour remaining toxins, and chlorine kills microbes!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">💧 Ghar Mein Gandagi Mat Bahaao</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Kitchen Ke Tel Ko Drain Mein Mat Daalo</h3><p>Khana banane wala tel aur ghee sink ke pipe mein jaakar jam jata hai aur drains ko block kar deta hai! Medicines aur chemicals ko sink mein bahane se sewage plants ke helpful bacteria mar jaate hain. Inhe hamesha dustbin mein daalna chahiye!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">💧 बायोगैस और आपंक (Sludge)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अपशिष्ट से ऊर्जा निर्माण</h3><p>तलछट में बैठे ठोस अपशिष्ट (आपंक / Sludge) को अवायवीय जीवाणुओं (Anaerobic bacteria) द्वारा विघटित कर <strong>बायोगैस</strong> उत्पन्न की जाती है जिससे बिजली बनती है, तथा सूखा आपंक उत्तम जैविक खाद बनता है।</p></div>""",
    [
        make_page_marker('151', '13.4 Wastewater Treatment Plant (WWTP)'),
        make_theorem_box('WWTP Treatment Stages:', '1. <strong>Bar Screens:</strong> Large objects like rags, sticks, and plastic packets are removed.<br>2. <strong>Grit and Sand Removal Tank:</strong> Speed of wastewater is decreased to allow sand, grit, and pebbles to settle.<br>3. <strong>Clarifier:</strong> Sludge settles at the bottom and is scraped out for biogas production.<br>4. <strong>Aeration Tank:</strong> Air is pumped to allow aerobic bacteria to consume organic human waste and soaps.<br>5. <strong>Disinfection:</strong> Treated water is disinfected with <strong>Chlorine</strong> or <strong>Ozone</strong> before release into rivers.'),
        make_summary_box([
            'Sewage is liquid waste consisting of point sources, stormwater runoff, and organic contaminants.',
            'Untreated human excreta is a serious health hazard causing cholera, typhoid, and dysentery.'
        ])
    ],
    """# Wastewater Treatment Stages Efficiency
stages = [
    ("Stage 1: Bar Screens", "Macro-debris, plastics, rags", "Physical filtration"),
    ("Stage 2: Grit Settling Chamber", "Sand, pebbles, gravel", "Gravitational settling"),
    ("Stage 3: Primary Clarifier", "Human sludge & floating skimmer oils", "Anaerobic digester to Biogas"),
    ("Stage 4: Aeration Tank", "Organic soluble pollutants", "Aerobic bacterial breakdown"),
    ("Stage 5: Chlorination Chamber", "Pathogenic bacteria & viruses", "Chemical disinfection to safe water")
]

print("Stages of Wastewater Treatment Plant (WWTP):")
for st, target, method in stages:
    print(f"  {st:<32} | Removes: {target:<30} ({method})")
""",
    "Which chemical disinfectant is commonly added to treated wastewater to kill harmful pathogens before discharging into rivers?",
    "Chlorine",
    "Nitrogen gas",
    "A",
    "Correct! Chlorine (or ozone) disinfects treated wastewater, destroying disease-causing pathogens.",
    "Incorrect. Chlorine or ozone is used for disinfection."
)
''')

        # ==============================================================================
        # CLASS 7 SOCIAL SCIENCE (8 Chapters)
        # ==============================================================================
        f.write('''
# ==============================================================================
# CLASS 7 SOCIAL SCIENCE (8 Chapters)
# ==============================================================================
''')

        # 1. New Kings and Kingdoms
        f.write(r'''
add_c7(
    'c7_ss_01', 'social', 'History 02', 'New Kings and Kingdoms (7th–12th Century)', 'नए राजा और उनके राज्य', 'gess302', 'Pages 16 – 31', 8,
    'The emergence of Samantas, the Tripartite Struggle for Kannauj between Gurjara-Pratiharas, Rashtrakutas and Palas, and the maritime Chola Empire.',
    '7th se 12th century mein Samantas (chieftains) ne khud ko Mahasamanta ghoshit kiya. Chola dynasty ke Raja Raja I aur Rajendra I ne vishal navy banayi aur Brihadisvara mandir banwaya.',
    'नए राजा और उनके राज्य: सामंतों का उदय। कन्नौज पर नियंत्रण के लिए त्रिपक्षीय संघर्ष (गुर्जर-प्रतिहार, राष्ट्रकूट और पाल वंश)। चोल साम्राज्य (तंजाइवुर के राजा राज प्रथम और राजेंद्र प्रथम)। चोल कांस्य मूर्तियाँ तथा स्थानीय स्वशासन (उर और सभा)।',
    'Emergence of new dynasties, administration in kingdoms, prashastis and land grants, warfare for wealth (Tripartite struggle, Mahmud of Ghazni), closer look - the Cholas (from Uraiyur to Thanjavur, splendid temples and bronze sculpture, agriculture and irrigation, administration of empire).',
    'ch02_new_kings_kingdoms.html', ['Chola Empire', 'Samantas', 'Tripartite Struggle', 'Bronze Sculptures', 'Pyodide'], 110,
    [{'page_num': '16'}, {'page_num': '22'}, {'page_num': '27'}],
    """<div class="story-narrative-card"><div class="story-character-badge">👑 The Maritime Chola Armada</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">11th Century: When the Bay of Bengal Was a Chola Lake</h3><p>In the 11th century, Chola emperors Raja Raja I and his son Rajendra I built a formidable naval fleet. Rajendra I marched up to the river Ganga in Bengal, founded the grand capital <em>Gangaikondacholapuram</em>, and sailed his warships across the ocean to raid the Srivijaya empire in modern Malaysia and Indonesia! The Cholas mastered not just wars, but supreme bronze sculpture (the iconic dancing <strong>Nataraja</strong>)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">👑 Kannauj Ka Tripartite Sangharsh</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Teen Badi Taqat Aur Ek Shehar</h3><p>Ganga ghati mein sthit Kannauj ek bohot upjaau aur dhanwan shehar tha. Is par qabza karne ke liye teen bade rajvansh—Gurjara-Pratihara (North), Rashtrakuta (Deccan), aur Pala (Bengal)—sadiyon tak aapas mein ladte rahe, jise <strong>Tripartite Struggle</strong> kehte hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">👑 चोल स्थानीय स्वशासन (Local Self-Government)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">उत्तरमेरूर अभिलेख (Uttaramerur Inscription)</h3><p>तमिलनाडु के उत्तरमेरूर अभिलेख से ज्ञात होता है कि चोल साम्राज्य में ब्राह्मणों की सभा की समितियाँ कैसे कार्य करती थीं। समिति के सदस्यों का चुनाव मिट्टी के बर्तनों में पर्चियाँ (लॉटरी) डालकर निष्पक्ष रूप से किया जाता था।</p></div>""",
    [
        make_page_marker('20', '2.3 Warfare for Wealth & The Tripartite Struggle'),
        make_theorem_box('Chola Administrative Structure:', '• <strong>Ur:</strong> Peasant settlements forming prosperous agricultural units.<br>• <strong>Nadu:</strong> Groups of villages forming administrative districts.<br>• <strong>Sabha:</strong> Assembly of prominent Brahmana landholders managing irrigation, gardens, and temples.<br>• <strong>Brihadisvara Temple (Thanjavur):</strong> Built by Raja Raja I; architectural marvel of Dravidian style.'),
        make_summary_box([
            'Samantas were military chiefs who provided kings with soldiers and revenue.',
            'Chola lost-wax bronze sculptures, particularly the Nataraja, are considered among the finest in the world.'
        ])
    ],
    """# Tripartite Struggle Factions (8th - 10th Century)
powers = {
    "Gurjara-Pratiharas": "Western India and Rajasthan",
    "Rashtrakutas": "Deccan Plateau (Maharashtra/Karnataka)",
    "Palas": "Eastern India (Bengal and Bihar)"
}

print("Tripartite Struggle for Control over Fertile Kannauj:")
for dynasty, region in powers.items():
    print(f"  Faction: {dynasty:<20} | Base: {region}")
""",
    "Which majestic Chola temple in Thanjavur was built by the great emperor Raja Raja I?",
    "Brihadisvara Temple",
    "Konark Sun Temple",
    "A",
    "Correct! The monumental Brihadisvara Temple in Thanjavur was consecrated by Raja Raja I around 1010 CE.",
    "Incorrect. Konark is in Odisha; Brihadisvara is the Chola masterpiece in Thanjavur."
)
''')

        # 2. The Delhi Sultans
        f.write(r'''
add_c7(
    'c7_ss_02', 'social', 'History 03', 'The Delhi Sultans', 'दिल्ली के सुलतान', 'gess303', 'Pages 32 – 49', 8,
    'From Qutbuddin Aibak’s Slave Dynasty to Alauddin Khalji’s market price controls and Muhammad Tughluq’s visionary token currency experiments.',
    '1206 mein Delhi Sultanate shuru hui. Raziya Sultan pehli mahila shashak bani. Alauddin Khalji ne Daulatabad tak dakhil hokar market control kiya. Tughluq ne token currency chalayi.',
    'दिल्ली के सुलतान (1206-1526): मामलुक (गुलाम), खिलजी, तुगलक, सैयद और लोदी वंश। रज़िया सुल्तान (प्रथम महिला मुस्लिम शासक 1236)। अलाउद्दीन खिलजी की बाजार नियंत्रण प्रणाली। मुहम्मद तुगलक के प्रशासनिक प्रयोग।',
    'Finding out about the Delhi Sultans, from garrison town to empire (expansion of Delhi sultanate), closer look: administration and consolidation under the Khaljis and Tughluqs, the sultanate in the fifteenth and sixteenth centuries.',
    'ch03_delhi_sultans.html', ['Delhi Sultanate', 'Raziya Sultan', 'Alauddin Khalji', 'Tughluq', 'Pyodide'], 110,
    [{'page_num': '32'}, {'page_num': '38'}, {'page_num': '44'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🏰 Raziya Sultan & The Throne of Delhi</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1236: The First Woman on the Imperial Throne</h3><p>In 1236, Sultan Iltutmish bypassed his incompetent sons and named his brilliant daughter <strong>Raziya</strong> as Sultan of Delhi. Chronicler Minhaj-i Siraj acknowledged that she was more qualified than all her brothers combined! Raziya discarded the veil, rode war elephants into battle with coat and cap, and ruled fearlessly. But conservative Turkish nobles could not accept taking orders from a woman, assassinating her in 1240.</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏰 Alauddin Khalji Ka Market Control</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Mongol Aakraman Aur Sasta Ration</h3><p>Mongolon ke lagatar aakraman se bachne ke liye Alauddin Khalji ko vishal sena chahiye thi. Usne Delhi ke bazaaron mein gehun, cheeni, kapde aur ghodon ke daam kanoonan fix kar diye! Agar koi dukaandar kam wajan tolta tha, toh uske shareer se utna hi maas kaat lene ka kanoon tha!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏰 मुहम्मद तुगलक की सांकेतिक मुद्रा (Token Currency)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">दूरदर्शी योजना पर खराब क्रियान्वयन</h3><p>मुहम्मद तुगलक ने चाँदी के सिक्कों की जगह ताँबे और काँसे के सांकेतिक सिक्के चलाए। परंतु सिक्कों पर कोई विशेष सरकारी मुहर नहीं थी, जिससे लोगों ने घरों में ही नकली सिक्के ढालना शुरू कर दिया और योजना विफल हो गई।</p></div>""",
    [
        make_page_marker('34', '3.2 Expansion of the Delhi Sultanate'),
        make_theorem_box('Dynasties of the Delhi Sultanate (1206–1526):', '1. <strong>Mamluk / Slave Dynasty (1206–1290):</strong> Qutbuddin Aibak, Iltutmish, Raziya, Balban.<br>2. <strong>Khalji Dynasty (1290–1320):</strong> Alauddin Khalji (Southern conquests, price control).<br>3. <strong>Tughluq Dynasty (1320–1414):</strong> Ghiyasuddin, Muhammad bin Tughluq, Firuz Shah Tughluq.<br>4. <strong>Sayyid Dynasty (1414–1451)</strong><br>5. <strong>Lodi Dynasty (1451–1526):</strong> Bahlul, Sikandar, Ibrahim Lodi (defeated at Panipat in 1526).'),
        make_summary_box([
            'Bandagan were special slaves purchased for military service who rose to high governorships.',
            'Iqtadars (Muqtis) collected revenue from assigned territories (Iqta) to maintain military contingents.'
        ])
    ],
    """# Delhi Sultanate Dynasties Timeline
dynasties = [
    ("Mamluk / Early Turkish", 1206, 1290, "Qutbuddin Aibak, Iltutmish, Raziya Sultan"),
    ("Khalji Dynasty", 1290, 1320, "Alauddin Khalji's military and market reforms"),
    ("Tughluq Dynasty", 1320, 1414, "Muhammad Tughluq & Firuz Shah Tughluq"),
    ("Sayyid Dynasty", 1414, 1451, "Khizr Khan"),
    ("Lodi Dynasty", 1451, 1526, "Ibrahim Lodi (ended at Battle of Panipat 1526)")
]

for name, start, end, highlight in dynasties:
    print(f"{name:<24} [{start} - {end}] ({end-start:2d} yrs) -> {highlight}")
""",
    "Who was the first and only woman ruler of the Delhi Sultanate, ascending the throne in 1236?",
    "Raziya Sultan",
    "Noor Jahan",
    "A",
    "Correct! Raziya, daughter of Sultan Iltutmish, ruled Delhi from 1236 to 1240.",
    "Incorrect. Noor Jahan was a Mughal empress; Raziya ruled the Delhi Sultanate."
)
''')

        # 3. The Mughal Empire
        f.write(r'''
add_c7(
    'c7_ss_03', 'social', 'History 04', 'The Mughal Empire', 'मुगल साम्राज्य', 'gess304', 'Pages 50 – 67', 8,
    'From Babur’s 1526 First Battle of Panipat to Akbar’s Mansabdari system, Todar Mal’s Zabt revenue assessment, and the universal peace doctrine of Sulh-i Kul.',
    'Babur ne 1526 mein gunpowder se Panipat jeeta. Akbar ne Mansabdari system banaya, Jizya tax hataya, aur Sulh-i-Kul (sabke sath shanti) ki policy apnayi.',
    'मुगल साम्राज्य (1526-1707): बाबर (पानीपत का प्रथम युद्ध 1526), हुमायूँ, अकबर (महान), जहाँगीर, शाहजहाँ (ताजमहल), तथा औरंगजेब। मनसबदारी प्रथा (जात और सवार)। टोडरमल की ज़ब्त राजस्व प्रणाली। सुलह-ए-कुल (सार्वभौमिक शांति)।',
    'Who were the Mughals, Mughal military campaigns, Mughal traditions of succession, Mughal relations with other rulers, Mansabdars and Jagirdars, Zabt and Zamindars, closer look - Akbar’s policies, the Mughal empire in the seventeenth century and after.',
    'ch04_mughal_empire.html', ['Mughal Empire', 'Akbar', 'Mansabdari System', 'Sulh-i Kul', 'Pyodide'], 120,
    [{'page_num': '50'}, {'page_num': '56'}, {'page_num': '62'}],
    """<div class="story-narrative-card"><div class="story-character-badge">👑 Akbar the Great & The Ibadat Khana</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Fatehpur Sikri: The Quest for Universal Harmony</h3><p>In 1575 at Fatehpur Sikri, Emperor Akbar built the <strong>Ibadat Khana</strong> (House of Worship). He invited scholars of all faiths—Hindu pandits, Muslim ulema, Christian Jesuit priests, Zoroastrians, and Jains—to debate religion freely. Akbar realized that no single religion held a monopoly on truth, and founded the governance philosophy of <strong>Sulh-i Kul</strong>: universal peace, tolerance, and justice for all subjects regardless of creed!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">👑 Mansabdari System Ka Military Machine</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Zat Aur Sawar Ka Ranking System</h3><p>Akbar ne administrative bureaucracy ko army se jod diya. Har officer ko ek <strong>Mansab (Rank)</strong> milta tha jisme do numbers hote the: <strong>Zat</strong> officer ki personal salary aur status tay karta tha, aur <strong>Sawar</strong> ye tay karta tha ki use kitne ghudsawaar fauji (cavalry) maintain karne hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">👑 टोडरमल की ज़ब्त (Zabt) राजस्व व्यवस्था</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">10 साल का वैज्ञानिक सर्वेक्षण</h3><p>अकबर के वित्त मंत्री राजा टोडरमल ने 1570 से 1580 के बीच 10 वर्षों तक फसलों की पैदावार, कीमतों और कृषि भूमि का वैज्ञानिक सर्वेक्षण किया। प्रत्येक फसल पर नकद रूप में कर निश्चित किया गया जिसे <strong>ज़ब्त (Zabt)</strong> कहा गया।</p></div>""",
    [
        make_page_marker('54', '4.2 Mansabdars and Jagirdars'),
        make_theorem_box('Mughal Administrative Terms:', '• <strong>Mansabdar:</strong> An individual holding a mansab (rank); ranked by <em>Zat</em> (status/pay) and <em>Sawar</em> (cavalry quota).<br>• <strong>Jagir:</strong> Revenue assignments granted to mansabdars as salary (like Delhi Sultanate iqtas).<br>• <strong>Zabt:</strong> Revenue system based on meticulous 10-year land measurement and crop yield surveys created by Raja Todar Mal.<br>• <strong>Sulh-i Kul:</strong> Universal peace and tolerance promoted by Akbar and Abul Fazl (author of <em>Akbarnama</em>).'),
        make_summary_box([
            'Babur defeated Ibrahim Lodi at First Battle of Panipat (1526) using firearms and cannons.',
            'Mughal empire reached its maximum territorial extent under Aurangzeb in the late 17th century.'
        ])
    ],
    """# Mughal Emperors Chronology and Reigns
emperors = [
    ("Babur", 1526, 1530, "Won 1st Battle of Panipat; established empire"),
    ("Humayun", 1530, 1556, "Ousted by Sher Shah Suri; regained Delhi in 1555"),
    ("Akbar", 1556, 1605, "Mansabdari, Zabt, Sulh-i-Kul, Ibadat Khana"),
    ("Jahangir", 1605, 1627, "Patron of exquisite miniature paintings"),
    ("Shah Jahan", 1627, 1658, "Built Taj Mahal, Red Fort, Jama Masjid"),
    ("Aurangzeb", 1658, 1707, "Maximum territorial expansion, Deccan wars")
]

for name, s, e, desc in emperors:
    print(f"Emperor {name:<12} [{s} - {e}] ({e-s:2d} yrs) : {desc}")
""",
    "Who was Akbar's finance minister who conducted a 10-year survey of crop yields and introduced the Zabt revenue system?",
    "Raja Todar Mal",
    "Birbal",
    "A",
    "Correct! Raja Todar Mal designed the meticulous Zabt agricultural revenue assessment system.",
    "Incorrect. Birbal was a trusted courtier, but Todar Mal was the finance minister."
)
''')

        # 4. Environment
        f.write(r'''
add_c7(
    'c7_ss_04', 'social', 'Geography 01', 'Environment', 'पर्यावरण', 'gess101', 'Pages 1 – 6', 6,
    'Our life support system: Lithosphere (rocky crust), Hydrosphere (waters), Atmosphere (protective air blanket), and Biosphere (living intersection).',
    'Paryavaran hamaara life support system hai: Lithosphere (zameen), Hydrosphere (paani), Atmosphere (hawa) jahan milte hain wahan Biosphere (jeevan) banta hai.',
    'पर्यावरण: प्राकृतिक पर्यावरण (स्थलमंडल - Lithosphere, जलमंडल - Hydrosphere, वायुमंडल - Atmosphere, तथा जैवमंडल - Biosphere)। पारितंत्र (Ecosystem)। मानवीय पर्यावरण (मानव-पर्यावरण अंतःक्रिया)। 5 जून - विश्व पर्यावरण दिवस।',
    'What is environment, natural environment (lithosphere, hydrosphere, atmosphere, biosphere), what is ecosystem, human environment.',
    'ch01_environment.html', ['Environment', 'Biosphere', 'Ecosystem', 'Pyodide'], 90,
    [{'page_num': '1'}, {'page_num': '4'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌱 The Biosphere: Earth's Living Ribbon</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Microscopic Skin of Planet Earth</h3><p>If Earth were an apple, the <strong>Biosphere</strong>—where all living creatures reside—is thinner than the apple's skin! Life cannot survive deep in molten magma or in outer space. Life thrives ONLY in the narrow contact zone where solid rock (Lithosphere), liquid water (Hydrosphere), and breathable air (Atmosphere) intersect: the magnificent, fragile <strong>Biosphere</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌱 Ecosystem (Paritantra) Kya Hai?</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Pond, Forest Aur Marusthal Ka Paritantra</h3><p>Ecosystem wo system hai jisme sabhi living organisms (plants, animals) aapas mein aur apne aas-paas ke physical environment (mitti, dhoop, paani) ke sath judkar energy aur nutrients exchange karte hain! Ek chhota sa talaab (pond) bhi apna alag ecosystem hota hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌱 5 जून: विश्व पर्यावरण दिवस</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">पर्यावरण संरक्षण</h3><p>पर्यावरण शब्द की उत्पत्ति फ्रेंच शब्द <em>Environer</em> से हुई है जिसका अर्थ है 'पड़ोस'। 5 जून को संपूर्ण विश्व में पर्यावरण दिवस मनाया जाता है ताकि हम अपनी प्राकृतिक जीवन रक्षक प्रणाली की रक्षा कर सकें।</p></div>""",
    [
        make_page_marker('3', '1.1 Components of Environment & Ecosystem'),
        make_theorem_box('Earth’s 4 Environmental Spheres:', '• <strong>Lithosphere:</strong> Solid crust or hard top layer of the Earth composed of rocks and minerals covered by soil.<br>• <strong>Hydrosphere:</strong> Domain of water comprising oceans, seas, rivers, lakes, and glaciers.<br>• <strong>Atmosphere:</strong> Thin blanket of air surrounding the Earth held by gravity; shields against ultraviolet rays.<br>• <strong>Biosphere:</strong> Narrow living zone where land, water, and air interact with each other to support life.'),
        make_summary_box([
            'Ecosystem is a community of interacting organisms and their physical environment.',
            'Barter system was an ancient trade method where goods were exchanged without using money.'
        ])
    ],
    """# Environmental Spheres Interconnection
domains = {
    "Lithosphere": "Solid earth crust, rocks, minerals, landforms",
    "Hydrosphere": "All water bodies covering ~71% of Earth's surface",
    "Atmosphere": "Protective envelope of nitrogen, oxygen, and greenhouse gases",
    "Biosphere": "The narrow living zone (< 20 km thick) where all three interact"
}

for sphere, desc in domains.items():
    print(f"Domain: {sphere:<12} -> {desc}")
""",
    "What is the narrow zone of the Earth where land, water, and air interact with each other to support life called?",
    "Biosphere",
    "Stratosphere",
    "A",
    "Correct! The biosphere is the narrow living realm at the intersection of lithosphere, hydrosphere, and atmosphere.",
    "Incorrect. Stratosphere is an atmospheric layer; the living realm is the biosphere."
)
''')

        # 5. Inside Our Earth & The Rock Cycle
        f.write(r'''
add_c7(
    'c7_ss_05', 'social', 'Geography 02', 'Inside Our Earth & The Rock Cycle', 'हमारी पृथ्वी के अंदर', 'gess102', 'Pages 7 – 17', 6,
    'Earth’s onion-like concentric shells: Crust (SIAL/SIMA), Mantle (2,900 km), and Core (NIFE: Nickel + Iron)! The dynamic Rock Cycle turns molten magma into igneous, sedimentary, and metamorphic rock.',
    'Dharti pyaz ki tarah part-dar-part bani hai: Crust (sabse patli outer layer), Mantle (magma), aur Core (NIFE: Nickel + Iron). Rock cycle mein Igneous rock sediment bankar sedimentary aur fir heat se metamorphic banti hai.',
    'पृथ्वी की आंतरिक संरचना: पर्पटी (Crust - सिलिका एवं एल्युमिना SIAL), मेंटल (Mantle - 2900 किमी गहराई), तथा क्रोड (Core - निकल एवं लोहा NIFE, 3500 किमी त्रिज्या)। शैल चक्र (Rock Cycle): आग्नेय (Igneous), अवसादी (Sedimentary), तथा कायांतरित (Metamorphic) शैलें।',
    'Interior of the earth, rocks and minerals, types of rocks (igneous, sedimentary, metamorphic), rock cycle, minerals and uses.',
    'ch02_inside_our_earth.html', ['Geology', 'Rock Cycle', 'Earth Interior', 'Pyodide'], 100,
    [{'page_num': '7'}, {'page_num': '10'}, {'page_num': '14'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌋 The Endless Loop of the Rock Cycle</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">No Rock on Earth Stays the Same Forever</h3><p>When volcanic lava cools and solidifies, it forms hard <strong>Igneous rock</strong> (Basalt). Over millions of years, rain and wind erode it into sand grains; rivers carry them to lake beds where layers compress into <strong>Sedimentary rock</strong> (Sandstone). Deep underground, colossal tectonic heat and pressure bake sandstone into glittering <strong>Metamorphic rock</strong> (Quartzite)! Melt it again, and the cycle starts anew!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌋 Pyaz Ki Tarah Dharti Ke 3 Layers</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Crust, Mantle Aur Core</h3><p>• <strong>Crust:</strong> Sabse patli layer (Mahadweep par 35 km jise <strong>SIAL</strong> kehte hain: Silica + Alumina; Ocean floor par 5 km jise <strong>SIMA</strong> kehte hain: Silica + Magnesium).<br>• <strong>Mantle:</strong> 2,900 km gehri garam pighli layer.<br>• <strong>Core (NIFE):</strong> Sabse andar ka center jahan temperature \(6,000^\\circ\\text{C}\) hota hai (Nickel + Iron = NIFE)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌋 ताजमहल और लाल किला की शैलें</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">शैल हमारे जीवन में</h3><p>दिल्ली का लाल किला <strong>लाल बलुआ पत्थर (Sedimentary Rock)</strong> से बना है, जबकि आगरा का ताजमहल शुद्ध सफेद <strong>संगमरमर (Marble - Metamorphic Rock)</strong> से बना है जो चूना पत्थर (Limestone) के कायांतरण से बनता है।</p></div>""",
    [
        make_page_marker('8', '2.1 Interior of the Earth & Types of Rocks'),
        make_theorem_box('Earth Layers and Rock Types:', '• <strong>Continental Crust:</strong> SIAL (Silica + Alumina, ~35 km).<br>• <strong>Oceanic Crust:</strong> SIMA (Silica + Magnesium, ~5 km).<br>• <strong>Core:</strong> NIFE (Nickel + Ferrous/Iron, radius ~3500 km, extreme pressure and temperature).<br>• <strong>The Three Rock Families:</strong><br>1. <em>Igneous:</em> Primary rocks cooled from magma (Granite, Basalt).<br>2. <em>Sedimentary:</em> Layered rocks formed by sediment compaction with fossils (Sandstone, Limestone).<br>3. <em>Metamorphic:</em> Changed by intense heat and pressure (Clay -> Slate, Limestone -> Marble).'),
        make_summary_box([
            'The deepest mine in the world is in South Africa, about 4 km deep.',
            'Crust forms only 1% of the volume of the earth, 84% is mantle, and 15% core.'
        ])
    ],
    """# Earth Concentric Shell Volume Breakdown
crust_vol_pct = 1.0
mantle_vol_pct = 84.0
core_vol_pct = 15.0
earth_radius_km = 6371.0

print(f"Earth Radius: {earth_radius_km:,.0f} km")
print(f"Volume Distribution:")
print(f"  Crust  (outer shell) : {crust_vol_pct:>4.1f}% (Continental ~35 km, Oceanic ~5 km)")
print(f"  Mantle (magma layer) : {mantle_vol_pct:>4.1f}% (Extends to 2,900 km depth)")
print(f"  Core   (NIFE metal)  : {core_vol_pct:>4.1f}% (Radius ~3,500 km)")
""",
    "What mineral constituent combination makes up the continental crust, commonly abbreviated as SIAL?",
    "Silica and Alumina",
    "Silica and Magnesium",
    "A",
    "Correct! Continental crust is primarily composed of Silica and Alumina (SIAL).",
    "Incorrect. Silica and Magnesium (SIMA) form the oceanic crust."
)
''')

        # 6. Air and Water Dynamics
        f.write(r'''
add_c7(
    'c7_ss_06', 'social', 'Geography 04', 'Air and Water Dynamics', 'वायु एवं जल', 'gess104', 'Pages 29 – 45', 6,
    'Atmosphere strata (Troposphere weather, Stratosphere ozone) and oceanic dynamics: Waves, 12-hour high tides (gravitational pull of Moon), and warm/cold ocean currents (Gulf Stream).',
    'Atmosphere ke 5 layers: Troposphere (jahan saare weather events hote hain), Stratosphere (jahan flights udti hain aur Ozone layer hai). Chandrama ke gravitational pull se samundar mein Tides aate hain.',
    'वायुमंडल की परतें: क्षोभमंडल (Troposphere - सभी मौसमी घटनाएँ), समतापमंडल (Stratosphere - ओजोन परत, वायुयान उड़ान), मध्यमंडल, बाह्य वायुमंडल, तथा बहिर्मंडल। जल चक्र (Water Cycle)। ज्वार-भाटा (Tides: वसंत एवं लघु ज्वार)। महासागरीय धाराएँ (गल्फ स्ट्रीम - गर्म धारा, लैब्राडोर - ठंडी धारा)।',
    'Composition of the atmosphere, structure of the atmosphere, weather and climate (temperature, air pressure, wind, moisture), distribution of water bodies, ocean circulation (waves, tides, ocean currents).',
    'ch04_air_and_water.html', ['Atmosphere', 'Tides', 'Ocean Currents', 'Ozone Layer', 'Pyodide'], 110,
    [{'page_num': '29'}, {'page_num': '36'}, {'page_num': '42'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌊 The Moon's Invisible Ocean Tug</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why High Tides Rise Twice Every Single Day</h3><p>Twice a day, ocean waters swell up the beaches and retreat. What lifts trillions of tons of seawater? The gravitational tug of the Moon! As Earth rotates, the side facing the Moon experiences maximum gravity, creating a high-tide water bulge. On Full Moon and New Moon days, Sun and Moon align together, producing the highest ocean tides on Earth: the majestic <strong>Spring Tides</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌊 Troposphere Aur Stratosphere Ka Farak</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Aeroplanes Stratosphere Mein Kyon Udte Hain?</h3><p>Saare baadal, barish, aur toofan sabse neeche wali layer <strong>Troposphere (13 km)</strong> mein hote hain. Iske upar aati hai <strong>Stratosphere (50 km)</strong> jisme koi baadal ya toofan nahi hota! Isiliye pilot jet aeroplanes ko shanti se Stratosphere mein udaate hain, jahan Suraj ki UV rays se bachane wali <strong>Ozone Layer</strong> bhi maujood hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌊 महासागरीय धाराएँ (Ocean Currents)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">गल्फ स्ट्रीम (Gulf Stream) और मत्स्य क्षेत्र</h3><p>भूमध्य रेखा से ध्रुवों की ओर बहने वाली धाराएँ <strong>गर्म धाराएँ (जैसे गल्फ स्ट्रीम)</strong> होती हैं। जहाँ गर्म और ठंडी जलधाराएँ मिलती हैं, वह क्षेत्र विश्व का सर्वोत्तम मत्स्यन क्षेत्र (Fishing Ground) बनता है (जैसे जापान का तट)।</p></div>""",
    [
        make_page_marker('31', '4.2 Structure of the Atmosphere & Ocean Dynamics'),
        make_theorem_box('Atmosphere & Ocean Physics:', '• <strong>Troposphere (Avg 13 km):</strong> Most crucial layer; all weather phenomena (rain, fog, hail) occur here.<br>• <strong>Stratosphere (up to 50 km):</strong> Free from clouds; ideal for flying aeroplanes; contains the <strong>Ozone layer</strong>.<br>• <strong>Spring Tides:</strong> Highest tides when Sun, Moon, and Earth are in a straight line (Full moon and New moon).<br>• <strong>Neap Tides:</strong> Lower tides when Sun and Moon pull at right angles (first and third quarter moons).'),
        make_summary_box([
            'Air pressure is highest at sea level and decreases rapidly with elevation.',
            'Ocean currents transfer heat from tropics to poles, moderating regional coastal climates.'
        ])
    ],
    """# Atmospheric Layer Elevation Matrix
layers = [
    ("Troposphere", "0 to 13 km", "All weather (clouds, rain, storms); 75% of air mass"),
    ("Stratosphere", "13 to 50 km", "Ozone layer (shields UV rays); smooth aeroplane flight"),
    ("Mesosphere", "50 to 80 km", "Meteorites burn up on entering from space"),
    ("Thermosphere", "80 to 400 km", "Ionosphere; reflects radio waves back to Earth"),
    ("Exosphere", "> 400 km", "Upper fringe merging into outer space (Helium, Hydrogen)")
]

print("Atmospheric Layers and Phenomena:")
for name, alt, role in layers:
    print(f"  {name:<14} [{alt:<12}] : {role}")
""",
    "In which atmospheric layer do passenger jet aeroplanes prefer to fly due to the complete absence of clouds and storm weather?",
    "Stratosphere",
    "Troposphere",
    "A",
    "Correct! The stratosphere is free from clouds and turbulent weather, making it ideal for flying jet planes.",
    "Incorrect. Troposphere is turbulent with rain and clouds; planes fly in the stratosphere."
)
''')

        # 7. On Equality in Indian Democracy
        f.write(r'''
add_c7(
    'c7_ss_07', 'social', 'Civics 01', 'On Equality in Indian Democracy', 'समानता', 'gess401', 'Pages 1 – 17', 6,
    'Universal adult suffrage establishes political equality: Article 15 bans caste discrimination, and the Mid-Day Meal scheme bridges class disparities in schools.',
    'Universal adult franchise mein 18 saal ke har citizen ka 1 vote barabar hota hai. Article 15 dharms, jaati ya ling ke aadhar par bhedbhav ko rokta hai. Mid-day meal scheme se bacchon ka school aana badha.',
    'समानता: सार्वभौमिक वयस्क मताधिकार (Universal Adult Franchise)। संविधान का अनुच्छेद 15 (धर्म, मूलवंश, जाति, लिंग या जन्मस्थान के आधार पर विभेद का प्रतिषेध)। मध्याह्न भोजन योजना (Mid-Day Meal Scheme - 2001, तमिलनाडु पहला राज्य)। रोजा पार्क्स और नागरिक अधिकार आंदोलन (Civil Rights Movement 1964, USA)।',
    'Equal right to vote, other kinds of equality, recognizing equality, issues of equality in other democracies (African-Americans in USA, Rosa Parks), challenge of democracy.',
    'ch01_on_equality.html', ['Equality', 'Article 15', 'Mid-Day Meal', 'Civil Rights', 'Pyodide'], 100,
    [{'page_num': '1'}, {'page_num': '8'}, {'page_num': '14'}],
    """<div class="story-narrative-card"><div class="story-character-badge">✊ Rosa Parks & The Montgomery Bus Seat</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1 December 1955: A Seated Woman Changed World Law</h3><p>In 1955 Alabama, racist Jim Crow laws forced African-Americans to sit in the back of buses and give up their seats if a white passenger boarded. On 1 December 1955, tired from a long day's work as a seamstress, African-American Rosa Parks quietly said: <em>"No."</em> She was arrested, sparking the year-long Montgomery bus boycott led by Dr. Martin Luther King Jr., culminating in the historic <strong>Civil Rights Act of 1964</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">✊ Mid-Day Meal Scheme Ka Asar</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Tamil Nadu Se Shuru Hui Kranti</h3><p>2001 mein Supreme Court ne sabhi sarkari primary schools mein <strong>Mid-Day Meal Scheme</strong> laagu karne ka aadesh diya (Tamil Nadu ise shuru karne wala pehla state tha). Is kanoon se do bade fayde huye: gareeb bacchon ka school mein enrollment aur attendance zabardast badh gaya, aur alag-alag jaatiyon ke bacche ek sath baith kar khana khane lage jisse caste prejudice kam hua!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">✊ संविधान का अनुच्छेद 15</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">समानता का मौलिक अधिकार</h3><p>अनुच्छेद 15 स्पष्ट रूप से निर्देश देता है कि राज्य किसी नागरिक के विरुद्ध केवल धर्म, मूलवंश, जाति, लिंग, जन्मस्थान या इनमें से किसी के आधार पर कोई विभेद नहीं करेगा। दुकानों, सार्वजनिक होटलों और कुओं के उपयोग पर कोई प्रतिबंध नहीं होगा।</p></div>""",
    [
        make_page_marker('9', '1.2 Recognizing Equality & Government Initiatives'),
        make_theorem_box('Constitutional Guarantees of Equality:', '• <strong>Universal Adult Suffrage:</strong> Every adult citizen (aged 18+) has one vote of equal weight irrespective of wealth or caste.<br>• <strong>Article 15:</strong> Prohibits discrimination on grounds of religion, race, caste, sex or place of birth.<br>• <strong>Abolition of Untouchability (Article 17):</strong> The practice of untouchability is legally abolished and forbidden in all forms.<br>• <strong>Mid-Day Meal Scheme:</strong> Free cooked lunch provided to all children in government primary schools to improve nutrition and break caste taboos.'),
        make_summary_box([
            'Establishing equality in a democratic society is a continuous struggle involving community action.',
            'Disabilities Act 1995 states persons with disabilities have equal rights and barrier-free access.'
        ])
    ],
    """# Universal Adult Franchise Principles
electorate_principles = {
    "Age of Suffrage": "18 years and above",
    "Vote Allocation": "1 person = 1 vote",
    "Vote Valuation": "All votes carry identical mathematical weight (One Value)",
    "Eligibility": "Universal (No wealth, education, caste, gender qualifications)"
}

print("Democratic Pillars of Universal Adult Franchise:")
for pillar, rule in electorate_principles.items():
    print(f"  {pillar:<18} : {rule}")
""",
    "Which Indian state was the first to introduce the cooked Mid-Day Meal scheme in all government primary schools?",
    "Tamil Nadu",
    "Kerala",
    "A",
    "Correct! Tamil Nadu was the pioneer state that introduced the mid-day meal scheme, which the Supreme Court extended nationwide in 2001.",
    "Incorrect. Tamil Nadu was the first state to implement it."
)
''')

        # 8. How the State Government Works
        f.write(r'''
add_c7(
    'c7_ss_08', 'social', 'Civics 03', 'How the State Government Works', 'राज्य शासन कैसे काम करता है', 'gess403', 'Pages 30 – 43', 6,
    'MLAs represent constituencies in the Legislative Assembly: the majority party elects the Chief Minister, who selects the cabinet to run executive departments.',
    'Har state constituencies mein banta hota hai jahan se MLA (Member of Legislative Assembly) chune jaate hain. Majority party ka leader Chief Minister banta hai. Press conference se sarkar janta ko jawab deti hai.',
    'राज्य शासन: विधानसभा (Legislative Assembly) और विधायक (MLA - Member of Legislative Assembly)। बहुमत दल (Ruling Party) और विपक्ष (Opposition)। मुख्यमंत्री (Chief Minister) और मंत्रिपरिषद की नियुक्ति। प्रेस वार्ता (Press Conference)।',
    'Who is an MLA, a debate in the legislative assembly, working of the government, a wallpaper project.',
    'ch03_how_state_govt_works.html', ['State Government', 'MLA', 'Chief Minister', 'Legislative Assembly', 'Pyodide'], 100,
    [{'page_num': '30'}, {'page_num': '35'}, {'page_num': '40'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🏛️ The Heated Hall of the Assembly</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Question Hour: Democracy in Action</h3><p>Inside the State Legislative Assembly, an Opposition MLA rises and brandishes newspaper clippings: <em>"In my constituency of Patalpuram, 15 people have died from acute diarrhoea due to contaminated drinking water! What is the Health Minister doing?"</em> The Health Minister stands up to answer with hospital deployment reports. In a democracy, ministers are not kings; they are <strong>accountable to elected MLAs</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏛️ MLA Se Chief Minister Tak Ka Safar</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Bahumat (Majority) Kaise Banta Hai?</h3><p>Maan lo kisi state mein 68 constituencies hain. Jo party aadhi se zyada seats (kam se kam 35) jeetegi, use <strong>Majority</strong> milti hai. Majority party ke sabhi MLAs milkar apna neta chunte hain, jo <strong>Chief Minister (CM)</strong> banta hai. Governor CM ko shapath dilata hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏛️ कार्यपालिका और विधायिका का भेद</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">विधानसभा में बहस और निर्णय</h3><p>सभी विधायक जो विधानसभा में एकत्र होते हैं, <strong>विधायिका (Legislature)</strong> कहलाते हैं। उनमें से जो मंत्री और मुख्यमंत्री बनते हैं, वे सरकारी विभागों को चलाने वाली <strong>कार्यपालिका (Executive)</strong> कहलाते हैं।</p></div>""",
    [
        make_page_marker('33', '3.2 Who is an MLA & Forming the Government'),
        make_theorem_box('State Governance Machinery:', '• <strong>MLA (Member of Legislative Assembly):</strong> Elected by voters of a single constituency through adult franchise.<br>• <strong>Majority Rule:</strong> A political party winning more than half the total number of constituencies forms the government.<br>• <strong>Cabinet:</strong> Chief Minister selects ministers (Health, Education, Agriculture) heading various government departments.<br>• <strong>Governor:</strong> Constitutional head of the State appointed by Central Government.'),
        make_summary_box([
            'Laws for the entire state are debated and passed in the Legislative Assembly.',
            'Press conference allows ministers to present government initiatives and answer questions from journalists.'
        ])
    ],
    """# State Assembly Majority Calculator
def calculate_majority(total_seats):
    majority_threshold = (total_seats // 2) + 1
    return majority_threshold

state_assemblies = {
    "Himachal Pradesh": 68,
    "Delhi": 70,
    "Gujarat": 182,
    "Uttar Pradesh": 403
}

for state, seats in state_assemblies.items():
    threshold = calculate_majority(seats)
    print(f"State: {state:<18} | Total Seats: {seats:>3} -> Majority Needed: {threshold:>3} seats")
""",
    "What is the elected representative from each legislative constituency of a state called?",
    "MLA (Member of Legislative Assembly)",
    "MP (Member of Parliament)",
    "A",
    "Correct! MLAs represent local constituencies in the State Legislative Assembly; MPs represent constituencies in the national Parliament.",
    "Incorrect. MPs serve in the national Parliament; MLAs serve in State Assemblies."
)
''')

        f.write('''
print(f"Class 7 complete data successfully generated with {len(C7_DATA)} chapters.")
''')

    print(f"Generator created {OUT_FILE}")

if __name__ == '__main__':
    build_c7()
