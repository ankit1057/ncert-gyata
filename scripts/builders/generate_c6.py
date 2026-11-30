#!/usr/bin/env python3
"""
Generator for Class 6 Complete Authentic Curriculum Data (36 Chapters)
Writes scripts/curriculum/data_c6.py with:
- 14 Math chapters (femh101 to femh114)
- 12 Science chapters (fesc101 to fesc112)
- 10 Social chapters (fess201-204, fess206, fess101-103, fess107, fess303)
"""

import os
import sys

OUT_FILE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'curriculum', 'data_c6.py')

def build_c6():
    with open(OUT_FILE, 'w', encoding='utf-8') as f:
        f.write('''#!/usr/bin/env python3
"""
Class 6 Authentic NCERT Curriculum Data (36 Chapters)
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from curriculum_data_builder import (
    make_page_marker, make_theorem_box, make_activity_box,
    make_example_card, make_exercise_accordion, make_summary_box,
    build_ncert_official_html
)

C6_DATA = {}

def add_c6(cid, subj, num, title, title_hi, pdf_code, pdf_pages, total_ch, eli5_en, eli5_hinglish, eli5_hi, summary, fname, tags, xp, pages, story_en, story_hinglish, story_hi, blocks, code, quiz_q, opt_a, opt_b, correct, fb_good, fb_bad, has_lab=False, lab_url=""):
    C6_DATA[cid] = {
        'id': cid,
        'grade': 'class6',
        'gradeDisplay': 'Class 6',
        'subject': subj,
        'chapterNumber': num,
        'title': title,
        'title_hi': title_hi,
        'pdf_code': pdf_code,
        'pdf_pages': pdf_pages,
        'official_book_title': f"NCERT Class 6 {subj.capitalize()} (Official Textbook)",
        'total_chapters_in_book': total_ch,
        'eli5': eli5_en,
        'eli5_en': eli5_en,
        'eli5_hinglish': eli5_hinglish,
        'eli5_hi': eli5_hi,
        'summary': summary,
        'fname': fname,
        'path': f"modules/class6/{subj}/{fname}",
        'tags': tags,
        'xp': xp,
        'pages': pages,
        'has_lab': has_lab,
        'lab_url': lab_url,
        'story_en': story_en,
        'story_hinglish': story_hinglish,
        'story_hi': story_hi,
        'ncert_official': build_ncert_official_html('Class 6', subj, num, title, pdf_code, pdf_pages, blocks),
        'code': code,
        'quiz_q': quiz_q,
        'opt_a': opt_a,
        'opt_b': opt_b,
        'correct': correct,
        'fb_good': fb_good,
        'fb_bad': fb_bad
    }

# ==============================================================================
# CLASS 6 MATHEMATICS (14 Chapters: femh101 - femh114)
# ==============================================================================
''')

        # 1. Knowing Our Numbers
        f.write(r'''
add_c6(
    'c6_m_01', 'math', 'Ch 01', 'Knowing Our Numbers', 'अपनी संख्याओं की जानकारी', 'femh101', 'Pages 1 – 26', 14,
    'Comparing large numbers, Indian system (Lakhs, Crores) vs International system (Millions, Billions), and Roman numerals (I, V, X, L, C, D, M).',
    'Indian system mein pehle 3 digits ke baad fir 2-2 digits par comma lagta hai (Lakh = 5 zero, Crore = 7 zero). International system mein har 3 digits par comma lagta hai (Million = 6 zero).',
    'अपनी संख्याओं की जानकारी: बड़ी संख्याओं की तुलना। भारतीय संख्यांकन पद्धति (इकाई, दहाई, सैकड़ा, हजार, लाख, करोड़) तथा अंतर्राष्ट्रीय संख्यांकन पद्धति (Millions, Billions)। रोमन अंक।',
    'Comparing numbers, large numbers in practice, estimation to nearest tens/hundreds, using brackets, Roman numerals.',
    'ch01_knowing_our_numbers.html', ['Place Value', 'Indian System', 'International System', 'Roman Numerals', 'Pyodide'], 100,
    [{'page_num': '1'}, {'page_num': '8'}, {'page_num': '18'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🔢 The King's Treasure Chests</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Lakhs vs Millions: The Comma Code</h3><p>When an Indian accountant wrote 1 Crore rupees, he placed commas as <strong>1,00,00,000</strong> (first 3 digits, then pairs of 2). But a British merchant wrote 10 Million as <strong>10,000,000</strong> (commas strictly every 3 digits)! Both chests contained the exact same 10 million gold coins: 1 Crore = 10 Million! The comma is simply a human speed-reading tool for place values!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔢 Comma Lagane Ka Asli Farak</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Desi Lakh Aur Videshi Million</h3><p>• <strong>Indian System:</strong> 1 Lakh = 1,00,000 (5 zero), 1 Crore = 1,00,00,000 (7 zero).<br>• <strong>International:</strong> 1 Million = 1,000,000 (6 zero), 1 Billion = 1,000,000,000 (9 zero). 1 Million = 10 Lakhs, aur 10 Million = 1 Crore!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔢 रोमन संख्यांक (Roman Numerals)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">I, V, X, L, C, D, M के 7 नियम</h3><p>I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000। V, L और D कभी दोहराए नहीं जाते और न ही घटाए जाते हैं। उदाहरण: 69 = LXIX, 98 = XCVIII।</p></div>""",
    [
        make_page_marker('7', '1.2.4 Large Numbers in Practice: Indian & International Systems'),
        make_theorem_box('Number Systems Comparison Matrix:', '• <strong>Indian System:</strong> Ones, Tens, Hundreds, Thousands, Ten Thousands, Lakhs, Ten Lakhs, Crores, Ten Crores.<br>• <strong>International System:</strong> Ones, Tens, Hundreds, Thousands, Ten Thousands, Hundred Thousands, Millions, Ten Millions, Hundred Millions.<br>• <strong>Conversions:</strong> $$1\\text{ Million} = 10\\text{ Lakhs}, \\quad 1\\text{ Crore} = 10\\text{ Millions}, \\quad 1\\text{ Billion} = 100\\text{ Crores}$$'),
        make_summary_box([
            'To compare two numbers with different numbers of digits, the one with more digits is greater.',
            'Roman numerals: A smaller symbol placed after greater is added; placed before is subtracted.'
        ])
    ],
    """# Number System Place Value Translator
num = 12500000  # 1.25 Crore

# Indian formatting
def format_indian(n):
    s = str(n)
    if len(s) <= 3:
        return s
    last3 = s[-3:]
    rest = s[:-3]
    parts = []
    while len(rest) > 2:
        parts.insert(0, rest[-2:])
        rest = rest[:-2]
    if rest:
        parts.insert(0, rest)
    return ",".join(parts) + "," + last3

print(f"Raw Number: {num}")
print(f"Indian System:        {format_indian(num)} (1 Crore 25 Lakhs)")
print(f"International System: {num:,} (12 Million 500 Thousand)")
""",
    "How many Lakhs make 1 Million in the International Number System?",
    "10 Lakhs",
    "100 Lakhs",
    "A",
    "Correct! 1 Million = 1,000,000 = 10 Lakhs.",
    "Incorrect. 1 Million is 10 Lakhs; 100 Lakhs is 1 Crore."
    , True, '../../../labs/game_number_line_c6.html'
)
''')

        # 2. Whole Numbers
        f.write(r'''
add_c6(
    'c6_m_02', 'math', 'Ch 02', 'Whole Numbers', 'पूर्ण संख्याएँ', 'femh102', 'Pages 27 – 44', 14,
    'Natural numbers start at 1, but India gave the world ZERO to complete the Whole Numbers (0, 1, 2, 3...)! Closure, commutative, and associative laws.',
    'Natural numbers 1 se shuru hote hain. Zero jodne par Whole Numbers (0, 1, 2, 3...) bante hain. Kisi bhi number ko zero se divide karna mathematically impossible (not defined) hai.',
    'पूर्ण संख्याएँ: प्राकृत संख्याएँ (Natural numbers) और शून्य मिलकर पूर्ण संख्याएँ बनाती हैं। पूर्ववर्ती (Predecessor) और परवर्ती (Successor)। संख्या रेखा पर योग एवं गुणन। शून्य से भाग परिभाषित नहीं है।',
    'Introduction, whole numbers, predecessor and successor, number line, properties of whole numbers, patterns in whole numbers.',
    'ch02_whole_numbers.html', ['Whole Numbers', 'Zero', 'Number Line', 'Pyodide'], 90,
    [{'page_num': '27'}, {'page_num': '32'}, {'page_num': '38'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌿 Aryabhata & The Gift of Shunya</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Zero Completed the Universe of Numbers</h3><p>Natural numbers (1, 2, 3...) arise from counting physical sheep or coconuts. But what if all your sheep are stolen? Your basket is empty! In ancient India, mathematician Aryabhata and Brahmagupta gave humanity <strong>Shunya (Zero)</strong>. Adding 0 to natural numbers completed the <strong>Whole Numbers</strong> (0, 1, 2, 3...), creating place-value arithmetic that changed civilization forever!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌿 Zero Se Divide Kyon Nahi Kar Sakte?</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Division by Zero is Undefined!</h3><p>Division ka matlab hota hai repeated subtraction. 6 ko 2 se divide karo: 6 - 2 = 4, 4 - 2 = 2, 2 - 2 = 0 (3 baar mein zero aaya -> 6/2 = 3). Ab 6 ko 0 se divide karo: 6 - 0 = 6, 6 - 0 = 6... Zindagi bhar ghataate raho, 6 kabhi khatam nahi hoga! Isiliye <strong>Division by Zero is NOT DEFINED</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌿 पूर्ण संख्याओं के गुणधर्म</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">क्रमविनिमेय और साहचर्य नियम</h3><p>पूर्ण संख्याएँ योग और गुणन के अंतर्गत संवृत (Closed) तथा क्रमविनिमेय (Commutative) होती हैं: \(a + b = b + a\) और \(a \times b = b \times a\)। परंतु घटाने और भाग में यह नियम लागू नहीं होता।</p></div>""",
    [
        make_page_marker('29', '2.3 Number Line & Properties of Whole Numbers'),
        make_theorem_box('Whole Number Laws:', '• <strong>Predecessor:</strong> \(n - 1\) (Zero has NO predecessor in whole numbers).<br>• <strong>Successor:</strong> \(n + 1\).<br>• <strong>Additive Identity:</strong> Zero is the identity for addition of whole numbers: $$a + 0 = a$$.<br>• <strong>Multiplicative Identity:</strong> 1 is the identity for multiplication: $$a \\times 1 = a$$.<br>• <strong>Division by Zero:</strong> $$a \\div 0 = \\text{Not Defined}$$.'),
        make_summary_box([
            'The natural numbers along with zero form the collection of whole numbers (W = {0, 1, 2, 3...}).',
            'Distributivity of multiplication over addition: a × (b + c) = (a × b) + (a × c).'
        ])
    ],
    """# Properties of Whole Numbers Simulator
a, b, c = 7, 13, 20

# Commutative: a + b == b + a
print(f"Commutativity of Addition: {a} + {b} = {a+b} == {b} + {a} = {b+a}")

# Distributive: a * (b + c) == a*b + a*c
lhs = a * (b + c)
rhs = (a * b) + (a * c)
print(f"Distributivity: {a} * ({b} + {c}) = {lhs} == ({a}*{b}) + ({a}*{c}) = {rhs}")
""",
    "What is the predecessor of the smallest whole number (0) in the set of whole numbers?",
    "Does not exist (0 has no predecessor in whole numbers)",
    "-1",
    "A",
    "Correct! The smallest whole number is 0, which has no predecessor in the collection of whole numbers.",
    "Incorrect. -1 is an integer, but NOT a whole number."
    , True, '../../../labs/game_number_line_c6.html'
)
''')

        # 3. Playing with Numbers
        f.write(r'''
add_c6(
    'c6_m_03', 'math', 'Ch 03', 'Playing with Numbers', 'संख्याओं के साथ खेलना', 'femh103', 'Pages 45 – 66', 14,
    'Sieve of Eratosthenes reveals prime numbers! Divisibility rules for 2, 3, 5, 6, 9, 11 and finding Highest Common Factor (HCF) and Lowest Common Multiple (LCM).',
    'Primes wo hain jinke sirf 2 factors hote hain: 1 aur wo number khud. 1 na prime hai na composite. 2 akela even prime number hai. Divisibility rules se bina divide kiye check karo.',
    'संख्याओं के साथ खेलना: गुणनखंड (Factors) और गुणज (Multiples)। अभाज्य (Prime) एवं भाज्य (Composite) संख्याएँ। 2, 3, 4, 5, 6, 8, 9, 10, 11 की विभाज्यता की जाँच। म.स.प. (HCF) और ल.स.प. (LCM)।',
    'Factors and multiples, prime and composite numbers, divisibility tests, common factors and common multiples, prime factorisation, highest common factor, lowest common multiple.',
    'ch03_playing_with_numbers.html', ['Prime Numbers', 'Divisibility Rules', 'HCF and LCM', 'Pyodide'], 100,
    [{'page_num': '45'}, {'page_num': '52'}, {'page_num': '60'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🏛️ Eratosthenes & The Golden Number Sieve</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Finding the Atoms of All Numbers</h3><p>Around 240 BCE in Alexandria, Greek scholar Eratosthenes invented a genius filter. Write all numbers from 1 to 100. Cross out 1 (neither prime nor composite). Circle 2, and cross out all multiples of 2. Circle 3, cross out multiples of 3. Repeat for 5 and 7. The remaining uncrossed numbers (25 primes) are the <strong>Periodic Table of Mathematics</strong>: numbers that cannot be broken into smaller integer factors!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏛️ Divisibility Test Ki Ninja Tricks</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Bina Divide Kiye Answer!</h3><p>• <strong>3 se divisibility:</strong> Sabhi digits ko jodo. Agar sum 3 ke table mein aata hai toh number divisible hai (e.g. 516 -> 5+1+6=12 -> Divisible by 3)!<br>• <strong>11 se divisibility:</strong> Odd positions ke digits aur Even positions ke digits ke sums ka difference 0 ya 11 ka multiple hona chahiye!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏛️ HCF और LCM का संबंध</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">दो संख्याओं का गुणनफल</h3><p>किन्हीं दो संख्याओं \(a\) और \(b\) के लिए: $$\\mathbf{\\text{HCF}(a, b) \\times \\text{LCM}(a, b) = a \\times b}$$। म.स.प. सबसे बड़ा सार्व गुणनखंड होता है और ल.स.प. सबसे छोटा सार्व गुणज होता है।</p></div>""",
    [
        make_page_marker('49', '3.3 Tests for Divisibility of Numbers'),
        make_theorem_box('Key Divisibility Tests:', '• <strong>Divisible by 2:</strong> Last digit is 0, 2, 4, 6, 8.<br>• <strong>Divisible by 3:</strong> Sum of digits is a multiple of 3.<br>• <strong>Divisible by 6:</strong> Divisible by BOTH 2 and 3.<br>• <strong>Divisible by 9:</strong> Sum of digits is a multiple of 9.<br>• <strong>Divisible by 11:</strong> Difference between sum of odd-place digits and even-place digits is 0 or divisible by 11.'),
        make_summary_box([
            '2 is the smallest prime number and the ONLY even prime number.',
            'Co-prime numbers are two numbers having only 1 as a common factor.'
        ])
    ],
    """# Sieve of Eratosthenes: Finding Primes up to 50
def sieve_of_eratosthenes(limit):
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for p in range(2, int(limit**0.5) + 1):
        if is_prime[p]:
            for multiple in range(p * p, limit + 1, p):
                is_prime[multiple] = False
    return [p for p in range(2, limit + 1) if is_prime[p]]

primes_50 = sieve_of_eratosthenes(50)
print(f"Prime numbers up to 50 ({len(primes_50)} total):")
print(primes_50)
""",
    "Which is the only even prime number in the entire infinite collection of numbers?",
    "2",
    "4",
    "A",
    "Correct! 2 is the only even prime number; all other even numbers are divisible by 2.",
    "Incorrect. 4 has factors 1, 2, 4, so it is composite. 2 is the only even prime."
)
''')

        # 4. Basic Geometrical Ideas
        f.write(r'''
add_c6(
    'c6_m_04', 'math', 'Ch 04', 'Basic Geometrical Ideas', 'आधारभूत ज्यामितीय अवधारणाएँ', 'femh104', 'Pages 67 – 88', 14,
    'Points have zero dimensions, line segments have two fixed endpoints, rays shoot infinitely in one direction, and intersecting lines cross at vertices.',
    'Point ek dot hai jiska koi size nahi hota. Line segment ke 2 endpoints hote hain (fixed length), par Line dono taraf anant extend hoti hai. Ray suraj ki roshni ki tarah ek taraf nikalti hai.',
    'आधारभूत ज्यामितीय अवधारणाएँ: बिंदु (Point), रेखाखंड (Line Segment), रेखा (Line), तथा किरण (Ray)। प्रतिच्छेदी एवं समांतर रेखाएँ। वक्र (Curves), बहुभुज (Polygons), कोण, त्रिभुज, चतुर्भुज तथा वृत्त।',
    'Points, a line segment, a line, intersecting lines, parallel lines, ray, curves, polygons, angles, triangles, quadrilaterals, circles.',
    'ch04_basic_geometrical_ideas.html', ['Geometry Basics', 'Line Segment', 'Ray', 'Polygons', 'Pyodide'], 90,
    [{'page_num': '67'}, {'page_num': '74'}, {'page_num': '82'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📐 The Point with Zero Size</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Euclid's Mind-Bending Definition</h3><p>In 300 BCE, Euclid defined a <strong>Point</strong>: <em>"A point is that which has no part (zero length, zero width, zero thickness)!"</em> A sharpened pencil tip touching paper is an approximation. Stretch a tight string between two points: that is a <strong>Line Segment</strong>. Extend it endlessly both ways: that is a <strong>Line</strong>. Shoot it from one point into eternity: that is a <strong>Ray</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 Line Segment, Line Aur Ray Ka Farak</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Kisko Scale Se Naap Sakte Ho?</h3><p>• <strong>Line Segment (AB):</strong> Iske do fixed endpoints hote hain, isiliye ise scale se naapa ja sakta hai (jaise 5 cm).<br>• <strong>Line (↔):</strong> Dono taraf arrows hote hain, ise naap nahi sakte kyonki ye anant lambi hai.<br>• <strong>Ray (→):</strong> Ek starting point hota hai aur ek taraf anant jati hai (jaise Torch ki light)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 वृत्त के घटक</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">त्रिज्या, व्यास और जीवा</h3><p>केंद्र से परिधि तक की दूरी <strong>त्रिज्या (Radius r)</strong> है। केंद्र से गुजरने वाली सबसे लंबी जीवा <strong>व्यास (Diameter d = 2r)</strong> होती है। वृत्त की सीमा की लंबाई को परिधि कहते हैं।</p></div>""",
    [
        make_page_marker('70', '4.3 Line Segment, Line and Ray'),
        make_theorem_box('Fundamental Geometric Concepts:', '• <strong>Point:</strong> Determines a location; has no dimensions.<br>• <strong>Line Segment:</strong> Shortest join of two points \(A\) and \(B\); denoted as \(\\overline{AB}\); has definite length.<br>• <strong>Line:</strong> Extended indefinitely in both directions; denoted as \(\\overleftrightarrow{AB}\).<br>• <strong>Ray:</strong> Portion of line starting at a point and going endlessly in one direction; denoted as \(\\vec{AB}\).<br>• <strong>Parallel Lines:</strong> Lines in a plane that never meet (e.g. railway tracks).'),
        make_summary_box([
            'A polygon is a simple closed curve made up entirely of line segments.',
            'Diameter of a circle is twice its radius (d = 2r) and divides it into two semicircles.'
        ])
    ],
    """# Geometric Elements Classification
elements = {
    "Point": {"endpoints": 0, "length": "Zero dimensions (location only)"},
    "Line Segment": {"endpoints": 2, "length": "Definite length (measurable with ruler)"},
    "Ray": {"endpoints": 1, "length": "Infinite in one direction"},
    "Line": {"endpoints": 0, "length": "Infinite in both directions"}
}

for name, props in elements.items():
    print(f"{name:<14} | Endpoints: {props['endpoints']} | Length: {props['length']}")
""",
    "How many endpoints does a ray (such as a beam of sunlight) have?",
    "1 endpoint (its initial source point)",
    "2 endpoints",
    "A",
    "Correct! A ray starts at one fixed initial point and extends indefinitely in one direction.",
    "Incorrect. A line segment has 2 endpoints; a ray has only 1."
)
''')

        # 5. Understanding Elementary Shapes
        f.write(r'''
add_c6(
    'c6_m_05', 'math', 'Ch 05', 'Understanding Elementary Shapes', 'प्रारंभिक आकारों को समझना', 'femh105', 'Pages 89 – 112', 14,
    'Measuring line segments using dividers; classifying angles (acute, right, obtuse, straight, reflex, complete) with clock face rotations.',
    'Ghadi ki suyiyan 3 ghante mein 1 right angle (90°) ghoomti hain! Acute angle < 90°, Right = 90°, Obtuse 90°-180°, Straight = 180°, Reflex > 180°.',
    'प्रारंभिक आकारों को समझना: कोणों का वर्गीकरण (न्यूनकोण < 90°, समकोण = 90°, अधिककोण 90°-180°, ऋजुकोण = 180°, प्रतिवर्ती कोण > 180°)। घड़ी की सुइयों द्वारा घूर्णन। लंब रेखाएँ। त्रिभुजों का वर्गीकरण (भुजाओं एवं कोणों के आधार पर)। 3D ठोस आकार।',
    'Measuring line segments, angles: right and straight, angles: acute obtuse and reflex, measuring angles, perpendicular lines, classification of triangles, quadrilaterals, polygons, three dimensional shapes.',
    'ch05_elementary_shapes.html', ['Angles', 'Protractor', 'Clock Face', 'Classifying Triangles', 'Pyodide'], 100,
    [{'page_num': '89'}, {'page_num': '95'}, {'page_num': '104'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⏰ The Clock Face Rotation Engine</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Clock Hands Measure Every Angle</h3><p>Look at a wall clock. At 12:00, both hands overlap. At 3:00, the minute hand has turned through \(\\frac{1}{4}\) of a revolution: exactly <strong>1 Right Angle (90°)</strong>! At 6:00, it forms a straight line across the clock: a <strong>Straight Angle (180°)</strong>! At 9:00, it has swept through 3 right angles (\(270^\\circ\)): a <strong>Reflex Angle</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⏰ Angles Ki Puri Biradari</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">90° Se Chhote Se Lekar 360° Tak</h3><p>• <strong>Acute Angle (Nyun-kon):</strong> 0° se 90° ke beech (chhota aur teekha).<br>• <strong>Right Angle (Samkon):</strong> Theek 90° (L-shape).<br>• <strong>Obtuse Angle (Adhik-kon):</strong> 90° aur 180° ke beech.<br>• <strong>Straight Angle (Riju-kon):</strong> Theek 180° (seedhi line).<br>• <strong>Reflex Angle (Prativarti):</strong> 180° se bada aur 360° se chhota!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⏰ त्रिभुजों का वर्गीकरण</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">भुजाओं के आधार पर 3 प्रकार</h3><p>1. <strong>विषमबाहु (Scalene):</strong> तीनों भुजाएँ असमान।<br>2. <strong>समद्विबाहु (Isosceles):</strong> दो भुजाएँ बराबर।<br>3. <strong>समबाहु (Equilateral):</strong> तीनों भुजाएँ बराबर (प्रत्येक कोण 60°)।</p></div>""",
    [
        make_page_marker('93', '5.3 Angles: Acute, Obtuse and Reflex'),
        make_theorem_box('Angle Classifications by Measure:', '• <strong>Acute Angle:</strong> Less than \(\\frac{1}{4}\) revolution (\(< 90^\\circ\)).<br>• <strong>Right Angle:</strong> Exactly \(\\frac{1}{4}\) revolution (\(= 90^\\circ\)).<br>• <strong>Obtuse Angle:</strong> Between \(\\frac{1}{4}\) and \(\\frac{1}{2}\) revolution (\(90^\\circ\) to \(180^\\circ\)).<br>• <strong>Straight Angle:</strong> Exactly \(\\frac{1}{2}\) revolution (\(= 180^\\circ\)).<br>• <strong>Reflex Angle:</strong> Larger than a straight angle (\(180^\\circ\) to \(360^\\circ\)).<br>• <strong>Complete Angle:</strong> One full revolution (\(= 360^\\circ\)).'),
        make_summary_box([
            'Two intersecting lines are perpendicular if the angle between them is 90°.',
            'A divider gives more accurate line segment comparison than simple ruler inspection.'
        ])
    ],
    """# Clock Hand Revolution and Angle Calculator
# 1 hour on clock = 360 / 12 = 30 degrees
for hours in [1, 3, 6, 8, 12]:
    deg = hours * 30
    rev = hours / 12
    if deg < 90:
        atype = "Acute Angle"
    elif deg == 90:
        atype = "Right Angle (1/4 revolution)"
    elif deg < 180:
        atype = "Obtuse Angle"
    elif deg == 180:
        atype = "Straight Angle (1/2 revolution)"
    elif deg < 360:
        atype = "Reflex Angle"
    else:
        atype = "Complete Revolution (360°)"
    print(f"Time span {hours:>2} hours -> {deg:>3}° ({rev:.2f} rev) -> {atype}")
""",
    "What type of angle is formed when an angle measures between 90° and 180°?",
    "Obtuse angle",
    "Reflex angle",
    "A",
    "Correct! An angle measuring between 90° and 180° is called an obtuse angle.",
    "Incorrect. Reflex angles measure between 180° and 360°; obtuse angles measure 90°-180°."
)
''')

        # 6. Integers
        f.write(r'''
add_c6(
    'c6_m_06', 'math', 'Ch 06', 'Integers', 'पूर्णांक', 'femh106', 'Pages 113 – 132', 14,
    'Negative numbers represent debts, depths below sea level, and below-freezing temperatures! Addition and subtraction on the number line.',
    'Positive numbers right mein badhte hain aur Negative numbers left mein. -10 degree Celsius bohot zyada thanda hota hai -2 degree se! -1 sabse bada negative integer hai.',
    'पूर्णांक: ऋणात्मक संख्याएँ (जैसे तापमान -5°C, ऋण, या समुद्र तल से गहराई)। संख्या रेखा पर निरूपण। पूर्णांकों का योग एवं व्यवकलन (घटाना)। योज्य प्रतिलोम (Additive Inverse)।',
    'Introduction, integers, representation of integers on number line, ordering of integers, addition of integers, subtraction of integers with the help of number line.',
    'ch06_integers.html', ['Integers', 'Negative Numbers', 'Number Line', 'Additive Inverse', 'Pyodide'], 90,
    [{'page_num': '113'}, {'page_num': '120'}, {'page_num': '126'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🏔️ The Sub-Zero Himalayan Thermometer</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why -10°C is Colder than -2°C</h3><p>At Siachen Glacier, the temperature drops far below freezing. Normal positive counting (1, 2, 3...) cannot explain winter frost. We need numbers <strong>below zero</strong>: \(-1^\\circ\\text{C}, -2^\\circ\\text{C}\\dots\) On the number line, the further left you walk, the colder and smaller you become! That is why \(-10 < -2\): having a debt of ₹10 means you have less money than someone with a debt of ₹2!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏔️ Additive Inverse Ka Funda</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Zero Banane Wala Partner!</h3><p>Har integer ka ek 'judwaa bhai' hota hai jo usse milkar 0 bana deta hai: 6 ka additive inverse -6 hai kyonki \(6 + (-6) = 0\)! Theek waise hi -8 ka additive inverse +8 hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏔️ संख्या रेखा पर जोड़ और घटाव</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">दाईं ओर (Right) और बाईं ओर (Left)</h3><p>धनात्मक संख्या जोड़ने के लिए दाईं ओर (Right) चलते हैं। ऋणात्मक संख्या जोड़ने या धनात्मक संख्या घटाने के लिए बाईं ओर (Left) चलते हैं। उदाहरण: \((-3) + 5 = +2\)।</p></div>""",
    [
        make_page_marker('116', '6.2 Representation of Integers on a Number Line'),
        make_theorem_box('Integer Order & Addition Rules:', '• The collection of whole numbers together with negative numbers is called <strong>Integers</strong>: $$\\{\\dots, -3, -2, -1, 0, 1, 2, 3, \\dots\\}$$<br>• Every positive integer is greater than every negative integer.<br>• Zero is smaller than every positive integer, but greater than every negative integer.<br>• <strong>Subtracting an integer</strong> is the same as adding its <strong>additive inverse</strong>: $$a - b = a + (-b)$$'),
        make_summary_box([
            '-1 is the greatest negative integer.',
            'On the number line, a number is greater than any number lying to its left.'
        ])
    ],
    """# Integer Comparison & Addition Simulator
pairs = [(-5, 2), (-3, -7), (0, -4), (-10, -2)]
for a, b in pairs:
    rel = ">" if a > b else "<"
    print(f"Comparing: {a:3d} {rel} {b:3d}")

print("\nAdding integers using additive inverse:")
print(f"  (-8) + 5 = {-8 + 5}")
print(f"  (-4) + (-6) = {-4 + (-6)}")
print(f"  5 - (-3) = 5 + (+3) = {5 - (-3)}")
""",
    "Which of the following is true regarding negative integers?",
    "-2 is greater than -10 (since -2 lies to the right of -10 on the number line)",
    "-10 is greater than -2",
    "A",
    "Correct! On the number line, numbers to the right are greater: -2 > -10.",
    "Incorrect. -2 is warmer (greater) than -10; larger magnitude negatives are smaller."
    , True, '../../../labs/game_number_line_c6.html'
)
''')

        # 7. Fractions
        f.write(r'''
add_c6(
    'c6_m_07', 'math', 'Ch 07', 'Fractions', 'भिन्न', 'femh107', 'Pages 133 – 162', 14,
    'Fractions represent parts of a whole! Proper fractions (< 1), improper fractions (> 1), equivalent fractions, and simplifying to simplest form.',
    'Fraction ka matlab hissa hota hai: 3/4 ka matlab 4 barabar hisson mein se 3 hisse! Equivalent fractions upar aur neeche same number se multiply karke bante hain.',
    'भिन्न: संपूर्ण के एक भाग को भिन्न (Fraction a/b) कहते हैं। उचित भिन्न (Proper: अंश < हर), विषम भिन्न (Improper: अंश ≥ हर), तथा मिश्रित भिन्न (Mixed)। तुल्य भिन्न (Equivalent Fractions) एवं सरलतम रूप।',
    'A fraction, fraction on the number line, proper fractions, improper and mixed fractions, equivalent fractions, simplest form of a fraction, like and unlike fractions, comparing fractions, addition and subtraction of fractions.',
    'ch07_fractions.html', ['Fractions', 'Proper Improper', 'Equivalent Fractions', 'Simplest Form', 'Pyodide'], 100,
    [{'page_num': '133'}, {'page_num': '142'}, {'page_num': '153'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🍕 The Equal Slicing Treaty</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Parts of a Whole: Why Slices Must Be Equal</h3><p>If you break a roti into two unequal chunks and give the tiny crumb to your sister claiming: <em>"We each got 1/2!"</em>, she will rightly protest! A mathematical fraction \(\\frac{a}{b}\) demands that the whole is divided into <strong>EXACTLY EQUAL parts</strong>! The Denominator \(b\) tells how many equal slices exist; the Numerator \(a\) tells how many slices you hold!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍕 Equivalent Fractions Ka Secret</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Alag Chehra, Wahi Swaad!</h3><p>Agar tum 1 pizza ke 2 tukde karke 1 tukda khao (\(1/2\)), ya 4 tukde karke 2 tukde khao (\(2/4\)), ya 8 tukde karke 4 tukde khao (\(4/8\))—tumne theek aadha pizza hi khaya hai! Inhe <strong>Equivalent Fractions</strong> kehte hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍕 सरलतम रूप (Simplest Form)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अंश और हर का HCF 1 होना चाहिए</h3><p>एक भिन्न अपने सरलतम (न्यूनतम) रूप में कही जाती है यदि उसके अंश और हर में 1 के अतिरिक्त कोई अन्य सार्व गुणनखंड न हो। उदाहरण: \(\\frac{36}{54} = \\frac{36 \\div 18}{54 \\div 18} = \\frac{2}{3}\)।</p></div>""",
    [
        make_page_marker('138', '7.4 Proper, Improper and Mixed Fractions'),
        make_theorem_box('Fraction Types & Definitions:', '• <strong>Proper Fraction:</strong> Numerator is strictly less than denominator (\(\\frac{3}{5} < 1\)).<br>• <strong>Improper Fraction:</strong> Numerator is greater than or equal to denominator (\(\\frac{7}{4} > 1\)).<br>• <strong>Mixed Fraction:</strong> Combination of a whole number and a proper fraction (\(1\\frac{3}{4} = \\frac{7}{4}\)).<br>• <strong>Like Fractions:</strong> Fractions having the same denominator (e.g. \(\\frac{2}{7}, \\frac{5}{7}\)).'),
        make_summary_box([
            'To get equivalent fractions, multiply or divide numerator and denominator by the same non-zero number.',
            'To add like fractions, simply add numerators over common denominator.'
        ])
    ],
    """# Fraction Simplification & Equivalent Generator
from fractions import Fraction

orig = Fraction(36, 54)
print(f"Original Fraction: 36/54")
print(f"Simplest Form:    {orig.numerator}/{orig.denominator}")

print("\nEquivalent Fractions of 2/3:")
for mult in [2, 3, 5, 10]:
    print(f"  (2*{mult}) / (3*{mult}) = {2*mult}/{3*mult}")
""",
    "What type of fraction is 7/4, where the numerator is greater than the denominator?",
    "Improper fraction",
    "Proper fraction",
    "A",
    "Correct! A fraction where the numerator is greater than the denominator is an improper fraction.",
    "Incorrect. Proper fractions have numerators smaller than denominators."
)
''')

        # 8. Decimals
        f.write(r'''
add_c6(
    'c6_m_08', 'math', 'Ch 08', 'Decimals', 'दशमलव', 'femh108', 'Pages 163 – 182', 14,
    'Tenths (1/10) and Hundredths (1/100) extend base-10 place value right of the decimal point! Converting money, lengths, and weights.',
    'Decimal dot ke baad pehla digit Tenths (1/10) hota hai aur doosra Hundredths (1/100). ₹5 aur 75 paise = ₹5.75 hota hai.',
    'दशमलव: दशांश (Tenths = 1/10) और शतांश (Hundredths = 1/100)। संख्या रेखा पर दशमलव। दशमलव संख्याओं की तुलना। मुद्रा (रुपये-पैसे), लंबाई (मीटर-सेमी) तथा भार (किग्रा-ग्राम) में दशमलव का अनुप्रयोग।',
    'Introduction, tenths, decimals, representation of decimals on number line, fractions as decimals, decimals as fractions, hundredths, comparing decimals, using decimals (money, length, weight), addition of numbers with decimals, subtraction of decimals.',
    'ch08_decimals.html', ['Decimals', 'Tenths', 'Hundredths', 'Measurement', 'Pyodide'], 90,
    [{'page_num': '163'}, {'page_num': '170'}, {'page_num': '177'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🪙 The Tailor's Centimeter Tape</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Tiny World Beyond the Decimal Dot</h3><p>When measuring a shirt sleeve, 56 cm is too short, but 57 cm is too long. How do you describe the exact length in between? Split 1 centimeter into 10 microscopic millimetres! 1 mm is \(\\frac{1}{10}\\text{ cm} = 0.1\\text{ cm}\)! The dot (decimal point) is the doorway into fractional tenths, hundredths, and thousandths!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🪙 Paise Ko Rupaye Mein Badlo</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1 Rupee = 100 Paise</h3><p>1 paisa = \(\\frac{1}{100}\\text{ Rupee} = ₹0.01\)! Agar tumhare paas ₹5 aur 75 paise hain, toh use seedha ₹5.75 likhenge. Theek waise hi 1 meter = 100 cm hota hai, toh 2 m 45 cm = 2.45 meters hoga!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🪙 दशमलव संख्याओं की तुलना</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">0.5 बड़ा है या 0.05?</h3><p>0.5 का अर्थ है 5 दशांश (5/10), जबकि 0.05 का अर्थ है केवल 5 शतांश (5/100)। अतः 0.5 > 0.05! पहले पूर्ण भाग, फिर दशांश, फिर शतांश की तुलना की जाती है।</p></div>""",
    [
        make_page_marker('166', '8.2 Tenths and Hundredths'),
        make_theorem_box('Decimal Place Value Architecture:', '• The position immediately to the right of the decimal point is the <strong>Tenths</strong> place (\(\\frac{1}{10} = 0.1\)).<br>• The next position to the right is the <strong>Hundredths</strong> place (\(\\frac{1}{100} = 0.01\)).<br>• The third position to the right is the <strong>Thousandths</strong> place (\(\\frac{1}{1000} = 0.001\)).<br>• <strong>Conversions:</strong> $$1\\text{ Rupee} = 100\\text{ Paise}, \\quad 1\\text{ m} = 100\\text{ cm}, \\quad 1\\text{ kg} = 1000\\text{ g}$$'),
        make_summary_box([
            'Every fraction with denominator 10, 100, 1000 can be written in decimal notation.',
            'While adding or subtracting decimals, line up the decimal points vertically.'
        ])
    ],
    """# Measurement Decimal Conversions
conversions = [
    ("75 Paise to Rupees", 75 / 100.0, "Rs"),
    ("35 mm to cm", 35 / 10.0, "cm"),
    ("2 m 45 cm to meters", 2 + 45 / 100.0, "m"),
    ("4 kg 250 g to kilograms", 4 + 250 / 1000.0, "kg")
]

for name, val, unit in conversions:
    print(f"{name:<26} -> {val:.3f} {unit}")
""",
    "Which decimal number is greater: 0.5 or 0.05?",
    "0.5 (since 5 tenths = 50 hundredths > 5 hundredths)",
    "0.05",
    "A",
    "Correct! 0.5 = 5/10 = 50/100, which is ten times larger than 0.05 = 5/100.",
    "Incorrect. 0.5 represents tenths; 0.05 represents hundredths."
)
''')

        # 9. Data Handling
        f.write(r'''
add_c6(
    'c6_m_09', 'math', 'Ch 09', 'Data Handling', 'आँकड़ों का प्रबंधन', 'femh109', 'Pages 183 – 204', 14,
    'Tally marks count in bundles of 5! Pictographs use symbols with scale keys, and bar graphs visualize categorical counts with uniform width bars.',
    'Tally marks mein har 5th mark diagonal cross hota hai taaki 5-5 ke bundles aasaani se gine ja sakein. Pictograph mein ek symbol 10 ya 100 items represent kar sakta hai.',
    'आँकड़ों का प्रबंधन: आँकड़ों का अभिलेखन एवं संगठन। मिलान चिह्न (Tally Marks - 5-5 के बंडल)। चित्रालेख (Pictograph - पैमाना कुँजी के साथ)। दंड आलेख (Bar Graph - समान चौड़ाई के दंड)।',
    'Introduction, recording data, organisation of data, pictograph, interpretation of a pictograph, drawing a pictograph, a bar graph, interpretation of a bar graph, drawing a bar graph.',
    'ch09_data_handling.html', ['Tally Marks', 'Pictograph', 'Bar Graph', 'Pyodide'], 90,
    [{'page_num': '183'}, {'page_num': '190'}, {'page_num': '197'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📊 The Ancient Shepherd's Tally Sticks</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Counting by Bundles of Five</h3><p>Thousands of years before paper, shepherds notched bone sticks to count wandering sheep. Making 40 single notches is hard to read. Grouping them into bundles of 5 (four vertical slashes with a diagonal fifth slash across them: 卌) made counting instant: 8 bundles of 5 = 40! This timeless trick is our modern <strong>Tally Mark</strong> system!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📊 Pictograph Aur Scale Ka Secret</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1 Chhota Chitra = 100 Gaadiyan!</h3><p>Agar kisi factory ne 500 cars banayi hain, toh notebook mein 500 car draw karna impossible hai! Isiliye hum ek <strong>Scale</strong> banate hain: \(\\text{🚗} = 100\\text{ cars}\). Ab bas 5 cars draw karo aur poora data ready!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📊 दंड आलेख (Bar Graph)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">समान चौड़ाई और समान दूरी के दंड</h3><p>दंड आलेख में समान चौड़ाई के ऊर्ध्वाधर या क्षैतिज दंड खींचे जाते हैं जिनके बीच समान दूरी रखी जाती है। प्रत्येक दंड की ऊँचाई उसके संगत मान के समानुपाती होती है।</p></div>""",
    [
        make_page_marker('188', '9.4 Pictograph & Bar Graph Conventions'),
        make_theorem_box('Data Representation Types:', '• <strong>Tally Marks:</strong> Tallies are grouped in bundles of 5 (four vertical bars crossed by a fifth diagonal bar).<br>• <strong>Pictograph:</strong> Represents data through pictures/symbols with a defined key scale.<br>• <strong>Bar Graph:</strong> Representation of numbers using bars of uniform width drawn with equal spacing between them.'),
        make_summary_box([
            'Data is a collection of numbers gathered to give some information.',
            'Scale of a bar graph indicates what value 1 unit length on the axis represents.'
        ])
    ],
    """# Tally Marks Generator for Frequency Counts
def to_tally(count):
    bundles_of_5 = count // 5
    remainder = count % 5
    return ("[卌] " * bundles_of_5) + ("|" * remainder)

survey_data = {"Apples": 17, "Bananas": 12, "Oranges": 9, "Mangoes": 23}
print(f"{'Fruit':<10} | {'Count':<6} | {'Tally Marks'}")
print("-" * 45)
for fruit, count in survey_data.items():
    print(f"{fruit:<10} | {count:>5} | {to_tally(count)}")
""",
    "In a pictograph, if 1 icon of a book represents 20 books, how many book icons represent 100 books?",
    "5 book icons (since 100 / 20 = 5)",
    "10 book icons",
    "A",
    "Correct! 100 books divided by 20 books per symbol = 5 symbols.",
    "Incorrect. 100 / 20 = 5 symbols."
)
''')

        # 10. Mensuration
        f.write(r'''
add_c6(
    'c6_m_10', 'math', 'Ch 10', 'Mensuration', 'क्षेत्रमिति', 'femh110', 'Pages 205 – 220', 14,
    'Perimeter is boundary fence length: P = 2(l + b) for rectangles, 4a for squares! Area is the flat surface grid count: Area = l × b.',
    'Khet ke chaaron taraf fencing karni ho toh Perimeter (Parimap) nikaalo. Khet mein ghaas lagani ho toh Area (Kshetraphal) nikaalo!',
    'क्षेत्रमिति: परिमाप (Perimeter = सीमा रेखा की कुल लंबाई)। आयत का परिमाप = 2(लंबाई + चौड़ाई), वर्ग का परिमाप = 4 × भुजा। क्षेत्रफल (Area = घेरा गया स्थान)। आयत का क्षेत्रफल = l × b, वर्ग का क्षेत्रफल = a²।',
    'Introduction, perimeter, perimeter of a rectangle, perimeter of regular shapes, area, area of a rectangle, area of a square.',
    'ch10_mensuration.html', ['Mensuration', 'Perimeter', 'Area', 'Rectangle Square', 'Pyodide'], 100,
    [{'page_num': '205'}, {'page_num': '210'}, {'page_num': '216'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🏃 The Morning Track Runner</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Fence vs Grass: The Difference Between Perimeter and Area</h3><p>Imagine a rectangular park 100 meters long and 50 meters wide. An athlete jogs around the outer boundary wire fence: she runs the <strong>Perimeter</strong>: \(100 + 50 + 100 + 50 = 2(100 + 50) = 300\\text{ meters}\)! But a gardener mowing the green lawn inside is covering the <strong>Area</strong>: \(100 \\times 50 = 5,000\\text{ square meters}\)! One is a 1D line; the other is a 2D surface!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏃 Taar Ki Fencing Aur Khet Ki Ghaas</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Kisme Meter Lagega Aur Kisme Sq Meter?</h3><p>• <strong>Perimeter:</strong> Boundary ki lambai (Unit: meter ya cm). Rectangle: \(2(l + b)\), Square: \(4 \\times \\text{side}\).<br>• <strong>Area:</strong> Andar ki zameen (Unit: \(m^2\) ya \(cm^2\)). Rectangle: \(l \\times b\), Square: \(\\text{side} \\times \\text{side}\)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏃 सम बहुभुज का परिमाप</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">n × भुजा की लंबाई</h3><p>समबाहु त्रिभुज का परिमाप = \(3 \\times \\text{भुजा}\)। सम पंचभुज का परिमाप = \(5 \\times \\text{भुजा}\)। सम षट्भुज का परिमाप = \(6 \\times \\text{भुजा}\)।</p></div>""",
    [
        make_page_marker('208', '10.2 Perimeter and Area Formulas'),
        make_theorem_box('Mensuration Formulas:', '• <strong>Rectangle:</strong> $$\\text{Perimeter} = 2(l + b), \\quad \\text{Area} = l \\times b$$<br>• <strong>Square:</strong> $$\\text{Perimeter} = 4 \\times a, \\quad \\text{Area} = a^2$$ (where \(a\) is side length).<br>• <strong>Equilateral Triangle Perimeter:</strong> $$3 \\times \\text{side}$$'),
        make_summary_box([
            'Perimeter is the distance around a closed figure along its boundary.',
            'Area is the amount of surface enclosed by a closed figure.'
        ])
    ],
    """# Mensuration Calculator: Rectangle & Square
def calc_rectangle(l, b):
    p = 2 * (l + b)
    a = l * b
    return p, a

l, b = 100.0, 50.0  # meters
p, a = calc_rectangle(l, b)
print(f"Park Dimensions: {l}m x {b}m")
print(f"  Perimeter (Fencing wire needed) = 2*({l} + {b}) = {p:.1f} meters")
print(f"  Area      (Grass turf needed)   = {l} * {b}      = {a:,.1f} sq meters")
""",
    "What is the perimeter of a square plot of land whose side length is 15 meters?",
    "60 meters (since 4 * 15 = 60 m)",
    "225 meters",
    "A",
    "Correct! Perimeter of a square = 4 * side = 4 * 15 = 60 meters.",
    "Incorrect. 225 sq meters is the area (15²); perimeter is 4 * 15 = 60 m."
)
''')

        # 11. Algebra
        f.write(r'''
add_c6(
    'c6_m_11', 'math', 'Ch 11', 'Algebra', 'बीजगणित', 'femh111', 'Pages 221 – 240', 14,
    'Matchstick patterns reveal variable rules: Making \'L\' takes 2n sticks! A variable is an unknown value that can take varying numbers.',
    'Matchsticks se letter \'L\' banane ke liye 2n matches chahiye, letter \'C\' ke liye 3n! Variable (char) wo hai jiska maan badalta rehta hai (x, y, n).',
    'बीजगणित का परिचय: माचिस की तीलियों के प्रतिरूप (Patterns)। चर (Variable: जिसका मान निश्चित नहीं होता)। व्यंजक (Expressions with variables)। समीकरण (Equations) का विचार।',
    'Introduction, matchstick patterns, the idea of a variable, more matchstick patterns, more examples of variables, use of variables in common rules, expressions with variables, using expressions practically, what is an equation, solution of an equation.',
    'ch11_algebra.html', ['Algebra', 'Variables', 'Matchstick Patterns', 'Pyodide'], 90,
    [{'page_num': '221'}, {'page_num': '227'}, {'page_num': '234'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🥢 The Matchstick Architect</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How 2 Matches Created the Language of Algebra</h3><p>Take two matchsticks and arrange them to form the capital letter 'L'. It takes 2 sticks. To make two separate 'L's takes 4 sticks. Three 'L's takes 6 sticks. If you want to make 100 'L's for a stadium display, how many matches do you need? You do NOT need to build it: the rule is <strong>\(2n\)</strong>! For \(n = 100\), you need \(2 \\times 100 = 200\\text{ sticks}\)! That unknown letter \(n\) is a <strong>Variable</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🥢 Char (Variable) Ka Jaadu</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Constant Aur Variable Ka Farak</h3><p>Constant wo number hai jo kabhi nahi badalta (jaise 5 hamesha 5 hi rahega). Par <strong>Variable</strong> (jaise x, y, n) ki value alag-alag situations mein badal sakti hai! Algebra mein hum unhi variables se formula banate hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🥢 समीकरण (Equation) का विचार</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">समानता का तराजू (=)</h3><p>एक समीकरण में सदैव एक समता (समानता) का चिह्न '=' होता है। समीकरण का हल चर का वह मान होता है जो दोनों पक्षों (LHS और RHS) को बराबर कर दे। उदाहरण: \(2n = 10 \\implies n = 5\)।</p></div>""",
    [
        make_page_marker('224', '11.3 The Idea of a Variable'),
        make_theorem_box('Algebraic Concepts:', '• <strong>Variable:</strong> An entity that can take different values; its value is not fixed; represented by letters \(x, y, z, l, m, n\).<br>• <strong>Algebraic Expression:</strong> Formed by operations (+, -, \(\\times\), \(\\div\)) on variables and constants (e.g. \(2n + 3\)).<br>• <strong>Equation:</strong> A condition on a variable stating two expressions are equal (e.g. \(x - 3 = 10\)).'),
        make_summary_box([
            'We use variables to state general arithmetic and geometric formulas concisely.',
            'Solution of an equation is that value of variable for which LHS = RHS.'
        ])
    ],
    """# Matchstick Pattern Rule Calculator
def matchsticks_for_L(n):
    return 2 * n

def matchsticks_for_C(n):
    return 3 * n

for count in [1, 2, 5, 10, 50, 100]:
    sticks_L = matchsticks_for_L(count)
    sticks_C = matchsticks_for_C(count)
    print(f"Making {count:>3} letters: 'L' needs {sticks_L:>3} sticks (2n) | 'C' needs {sticks_C:>3} sticks (3n)")
""",
    "If the rule for making a matchstick pattern of the letter 'C' is 3n, how many matchsticks are needed to make 15 'C's?",
    "45 matchsticks (since 3 * 15 = 45)",
    "30 matchsticks",
    "A",
    "Correct! Using the rule 3n with n = 15: 3 * 15 = 45 matchsticks.",
    "Incorrect. Each 'C' takes 3 sticks; 15 * 3 = 45."
)
''')

        # 12. Ratio and Proportion
        f.write(r'''
add_c6(
    'c6_m_12', 'math', 'Ch 12', 'Ratio and Proportion', 'अनुपात और समानुपात', 'femh112', 'Pages 241 – 260', 14,
    'Comparing by division: Ratio a:b has no units! Four quantities are in proportion if a:b = c:d (Product of Extremes = Product of Means). Unitary method.',
    'Ratio do same units wali cheezon ka division se comparison hota hai (3:4). Proportion mein a/b = c/d hota hai (Extremes ka product = Means ka product).',
    'अनुपात और समानुपात: अनुपात (Ratio a:b = a/b)। समानुपात (Proportion a:b :: c:d जहाँ a × d = b × c)। ऐकिक विधि (Unitary Method: पहले 1 इकाई का मान ज्ञात करना, फिर अभीष्ट मान निकालना)।',
    'Introduction, ratio, proportion, unitary method.',
    'ch12_ratio_and_proportion.html', ['Ratio and Proportion', 'Unitary Method', 'Extremes and Means', 'Pyodide'], 100,
    [{'page_num': '241'}, {'page_num': '248'}, {'page_num': '254'}],
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ The Recipe for the Perfect Chai</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Golden Ratio of Milk to Water</h3><p>To brew delicious tea, a tea-master uses 2 cups of milk for every 1 cup of water: a <strong>Ratio of 2 : 1</strong>! If he needs to brew 6 cups of tea for guests, how much milk does he need? Multiply both by 2: 4 cups of milk and 2 cups of water! The quantities change, but the <strong>ratio \(2 : 1\) remains inviolable</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ Unitary Method Ka Super Trick</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Pehle 1 Ka Daam Nikalo!</h3><p>Agar 6 pen ₹60 ke hain, toh 10 pen kitne ke honge? Pehle 1 pen ka daam nikalo: \(60 / 6 = ₹10\). Ab 10 pen ka daam nikalo: \(10 \\times 10 = ₹100\)! Ise kehte hain <strong>Unitary Method</strong> (Unit = 1)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">⚖️ समानुपात का नियम (Proportion)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">मध्य पदों का गुणनफल = चरम पदों का गुणनफल</h3><p>यदि चार राशियाँ \(a, b, c, d\) समानुपात में हैं (\(a:b :: c:d\)), तो: $$\\mathbf{a \\times d = b \\times c}$$।</p></div>""",
    [
        make_page_marker('245', '12.2 Ratio & Proportion Principles'),
        make_theorem_box('Ratio and Proportion Rules:', '• <strong>Ratio:</strong> Comparing two quantities of the same kind and in the same units by division; denoted as \(a : b\). Ratio has <strong>no units</strong>.<br>• <strong>Proportion:</strong> Equality of two ratios: $$a : b :: c : d \\iff \\frac{a}{b} = \\frac{c}{d} \\iff a \\times d = b \\times c$$ (\(\\text{Product of Extremes} = \\text{Product of Means}\)).<br>• <strong>Unitary Method:</strong> The method in which we first find the value of one unit and then the value of the required number of units.'),
        make_summary_box([
            'Two quantities can be compared only when they are expressed in the same units.',
            'Order of terms in a ratio matters: a : b is NOT the same as b : a.'
        ])
    ],
    """# Unitary Method Solver
# Cost of 6 cans of juice is Rs 210. Find cost of 4 cans.
total_cans = 6
total_cost = 210.0
target_cans = 4

cost_per_unit = total_cost / total_cans
cost_target = cost_per_unit * target_cans

print(f"Step 1: Cost of 1 can of juice = Rs {total_cost} / {total_cans} = Rs {cost_per_unit:.2f}")
print(f"Step 2: Cost of {target_cans} cans = Rs {cost_per_unit:.2f} * {target_cans} = Rs {cost_target:.2f}")
""",
    "Are the ratios 25g : 30g and 40kg : 48kg in proportion?",
    "Yes (both simplify to the ratio 5 : 6)",
    "No",
    "A",
    "Correct! 25/30 = 5/6 and 40/48 = 5/6, so they form a valid proportion.",
    "Incorrect. Both reduce to 5:6, so they are in proportion."
)
''')

        # 13. Symmetry
        f.write(r'''
add_c6(
    'c6_m_13', 'math', 'Ch 13', 'Symmetry', 'सममिति', 'femh113', 'Pages 261 – 272', 14,
    'Line of symmetry folds an image into two identical halves! Mirror reflection preserves distance from axis, and ink-blot butterflies prove bilateral balance.',
    'Line of symmetry wo aaine (mirror) jaisi line hai jo kisi chitra ko do barabar identical hisson mein baant deti hai. Taj Mahal bilateral symmetry ka vishwakhyat prateek hai.',
    'सममिति: सममिति रेखा (Line of Symmetry)। आकृतियों को मोड़कर देखने पर दोनों भाग एक-दूसरे को पूर्णतः ढक लेते हैं। दर्पण परावर्तन और सममिति। स्याही के धब्बे से तितली का चित्र (Ink-blot devis)।',
    'Introduction, making symmetric figures: ink-blot devils, figures with two lines of symmetry, figures with multiple lines of symmetry, reflection and symmetry.',
    'ch13_symmetry.html', ['Symmetry', 'Mirror Line', 'Reflection', 'Pyodide'], 90,
    [{'page_num': '261'}, {'page_num': '266'}, {'page_num': '270'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🦋 The Ink-Blot Butterfly Fold</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Magic of Bilateral Mirror Folding</h3><p>Drop a blob of wet black ink onto one side of a sheet of paper. Fold the paper tightly along the center crease and press. When you unfold it, a stunningly symmetrical butterfly appears! The center fold line is the <strong>Line of Symmetry (Mirror Line)</strong>! Every single point on the left wing has an exact mirror-twin at the identical perpendicular distance on the right!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🦋 English Alphabet Ki Symmetry</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Vertical Aur Horizontal Line of Symmetry</h3><p>• <strong>Letter 'A':</strong> Beech mein se vertical line kheecho (Left aur Right same).<br>• <strong>Letter 'B':</strong> Beech mein se horizontal line kheecho (Upar aur Neeche same).<br>• <strong>Letter 'H' aur 'X':</strong> Dono mein Vertical aur Horizontal dono symmetry hoti hain (2 lines of symmetry)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🦋 दर्पण परावर्तन सममिति</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">दूरी सदैव समान रहती है</h3><p>दर्पण के सामने वस्तु की दर्पण से दूरी और उसके प्रतिबिंब की दर्पण से दूरी सदैव बराबर होती है।</p></div>""",
    [
        make_page_marker('264', '13.3 Lines of Symmetry for Common Geometric Figures'),
        make_theorem_box('Lines of Symmetry Count:', '• <strong>Line Segment:</strong> 1 line of symmetry (its perpendicular bisector).<br>• <strong>Angle:</strong> 1 line of symmetry (its angle bisector).<br>• <strong>Isosceles Triangle:</strong> 1 line of symmetry.<br>• <strong>Equilateral Triangle:</strong> 3 lines of symmetry.<br>• <strong>Rectangle:</strong> 2 lines of symmetry.<br>• <strong>Square:</strong> 4 lines of symmetry.<br>• <strong>Circle:</strong> <strong>Infinitely many</strong> lines of symmetry (any diameter).'),
        make_summary_box([
            'A figure has line symmetry if a line can be drawn dividing it into two identical parts.',
            'In reflection symmetry, left and right orientation is swapped while distances remain equal.'
        ])
    ],
    """# English Capital Letters Symmetry Analyzer
alphabet_symmetry = {
    "Vertical Line Only": ["A", "M", "T", "U", "V", "W", "Y"],
    "Horizontal Line Only": ["B", "C", "D", "E", "K"],
    "Both Vertical and Horizontal (2 lines)": ["H", "I", "X"],
    "No Line of Symmetry": ["F", "G", "J", "L", "N", "P", "Q", "R", "S", "Z"]
}

for cat, letters in alphabet_symmetry.items():
    print(f"{cat:<40}: {', '.join(letters)}")
""",
    "How many lines of symmetry does a regular equilateral triangle have?",
    "3 lines of symmetry",
    "1 line of symmetry",
    "A",
    "Correct! An equilateral triangle has 3 lines of symmetry, passing through each vertex to the midpoint of the opposite side.",
    "Incorrect. An isosceles triangle has 1 line; an equilateral triangle has 3."
)
''')

        # 14. Practical Geometry
        f.write(r'''
add_c6(
    'c6_m_14', 'math', 'Ch 14', 'Practical Geometry', 'प्रायोगिक ज्यामिति', 'femh114', 'Pages 273 – 288', 14,
    'Constructing precision circles with compasses, perpendicular bisectors, and special angles (60°, 90°, 120°, 45°) without a protractor.',
    'Pencil aur compass se bina protractor ke 60° aur 90° ka angle banana geometry ka asli hunar hai! Perpendicular bisector line segment ko theek aadhi lambai par 90° par kaat-ta hai.',
    'प्रायोगिक ज्यामिति: परकार (Compass) और पटरी (Ruler) द्वारा रचनाएँ। वृत्त की रचना। रेखाखंड का लंब समद्विभाजक (Perpendicular Bisector)। कोण का समद्विभाजक (Angle Bisector)। 60°, 90°, 120°, 45° के विशेष कोणों की रचना।',
    'Introduction, the circle, a line segment, perpendiculars, perpendicular to a line through a point on/off it, perpendicular bisector of a line segment, angles, constructing angles of given measure, angle bisector, special angles.',
    'ch14_practical_geometry.html', ['Practical Geometry', 'Compass Constructions', 'Perpendicular Bisector', 'Pyodide'], 90,
    [{'page_num': '273'}, {'page_num': '278'}, {'page_num': '283'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📐 The Compass and Unmarked Straightedge</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Sacred Tools of Ancient Greek Geometers</h3><p>In ancient Greece, mathematicians considered protractors and measured rulers "crude and imprecise." The only tools allowed in true geometry were an <strong>unmarked straightedge</strong> and a <strong>pair of compasses</strong>! With just these two simple tools, you can draw a circle, bisect any angle, and construct a perfect 60° equilateral triangle!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 60° Ka Angle Bina Protractor Ke</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Compass Se Pehla Cut = 60°!</h3><p>Ek line kheencho, point O se compass se ek arc banao jo line ko A par kaate. Ab compass ka radius bina badle A par rakho aur pehle arc par cut lagao (point B). Point O aur B ko jodo: <strong>ye angle hamesha theek 60° hota hai</strong> kyonki ye ek equilateral triangle ka hissa hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📐 लंब समद्विभाजक (Perpendicular Bisector)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">रेखाखंड के आधे से अधिक त्रिज्या लेकर चाप</h3><p>रेखाखंड AB के दोनों सिरों A और B से आधे से अधिक त्रिज्या लेकर ऊपर और नीचे चाप काटते हैं। दोनों प्रतिच्छेदन बिंदुओं को मिलाने वाली रेखा AB को 90° पर ठीक दो बराबर भागों में विभाजित करती है।</p></div>""",
    [
        make_page_marker('280', '14.4 Perpendicular Bisector & Angle Constructions'),
        make_theorem_box('Classic Ruler-and-Compass Constructions:', '• <strong>Perpendicular Bisector:</strong> Locus of points equidistant from both endpoints \(A\) and \(B\); cuts line segment at \(90^\\circ\) into two equal halves.<br>• <strong>Angle Bisector:</strong> Ray dividing an angle into two equal angles.<br>• <strong>60° Construction:</strong> Arc cut with radius equal to original arc radius.<br>• <strong>90° Construction:</strong> Bisecting the angle between \(60^\\circ\) and \(120^\\circ\).<br>• <strong>45° Construction:</strong> Bisecting a \(90^\\circ\) right angle.'),
        make_summary_box([
            'A compass is used to draw circles and arcs, and to mark off equal lengths.',
            'Set-squares (45°-45°-90° and 30°-60°-90°) are used to draw parallel and perpendicular lines.'
        ])
    ],
    """# Angle Bisector Calculation
def bisect_angle(degrees):
    half = degrees / 2.0
    return half

base_angles = [60.0, 90.0, 120.0, 180.0]
print("Compass Angle Bisection Table:")
for ang in base_angles:
    bisected = bisect_angle(ang)
    print(f"  Bisecting {ang:5.1f}° -> Creates two equal {bisected:5.1f}° angles")
""",
    "When constructing angles using a compass, what angle is formed by the very first arc cut made from the initial intersection point without changing the radius?",
    "60°",
    "45°",
    "A",
    "Correct! The chord equal to the radius subtends an angle of exactly 60° at the centre of the circle.",
    "Incorrect. The first arc cut with the same radius always creates a 60° angle."
)
''')

        # ==============================================================================
        # CLASS 6 SCIENCE (12 Chapters: fesc101 - fesc112)
        # ==============================================================================
        f.write('''
# ==============================================================================
# CLASS 6 SCIENCE (12 Chapters: fesc101 - fesc112)
# ==============================================================================
''')

        # 1. Components of Food
        f.write(r'''
add_c6(
    'c6_s_01', 'science', 'Ch 01', 'Components of Food', 'भोजन के घटक', 'fesc101', 'Pages 1 – 14', 12,
    'Nutrients power life: Carbohydrates and fats provide energy, proteins build body tissues, vitamins protect from disease, and roughage aids digestion.',
    'Iodine test se starch ka pata chalta hai (blue-black color). Vitamin C ki kami se Scurvy hoti hai, Vitamin D se Rickets, aur Iron ki kami se Anaemia hota hai.',
    'भोजन के घटक: कार्बोहाइड्रेट (ऊर्जा), वसा (अधिक ऊर्जा), प्रोटीन (शरीर वर्धक भोजन), विटामिन और खनिज लवण (रोगों से रक्षा)। आयोडीन परीक्षण (मंड/स्टार्च - नीला-काला रंग)। कॉपर सल्फेट एवं कास्टिक सोडा (प्रोटीन - बैंगनी रंग)। अभावजन्य रोग (Deficiency Diseases)।',
    'What do different food items contain, what do various nutrients do for our body, balanced diet, deficiency diseases (Night blindness, Beriberi, Scurvy, Rickets, Goitre, Anaemia).',
    'ch01_components_of_food.html', ['Nutrients', 'Vitamins', 'Balanced Diet', 'Deficiency Diseases', 'Pyodide'], 100,
    [{'page_num': '1'}, {'page_num': '5'}, {'page_num': '10'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🍎 James Lind & The Scurvy Sailors</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1747: The First Controlled Clinical Trial</h3><p>In 1747, British naval surgeon James Lind noticed sailors on long sea voyages were dying of bleeding gums, swollen joints, and lethargy (scurvy). He divided 12 sick sailors into pairs and gave them different dietary additions: vinegar, seawater, or two fresh oranges and one lemon a day. Within 6 days, the citrus-eating sailors made a miraculous full recovery! Lind had proven that food contains vital microscopic shields: <strong>Vitamins</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍎 Iodine Aur Starch Ka Blue Magic</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Aaloo Par Iodine Ki Boond</h3><p>Kachhe aaloo ke tukde par do boond dilute Iodine solution daalo. Turant rang <strong>Blue-Black</strong> ho jata hai! Ye blue-black color is baat ka saboot hai ki aaloo mein <strong>Starch (Carbohydrate)</strong> maujood hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🍎 अभावजन्य रोग (Deficiency Diseases)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">विटामिन और खनिज की कमी के परिणाम</h3><p>• विटामिन A: रतौंधी (कमजोरी दृष्टि)<br>• विटामिन B1: बेरी-बेरी (दुर्बल पेशियाँ)<br>• विटामिन C: स्कर्वी (मसूड़ों से खून)<br>• विटामिन D: रिकेट्स (मुड़ी हुई कोमल हड्डियाँ)<br>• आयोडीन: घेंघा/गलगंड (Goitre)<br>• लोहा (Iron): अरक्तता (Anaemia - कमजोरी)।</p></div>""",
    [
        make_page_marker('3', '1.2 Nutrient Tests & Balanced Diet'),
        make_theorem_box('Nutrient Food Tests & Functions:', '• <strong>Carbohydrate (Starch):</strong> Dilute Iodine solution turns food <strong>Blue-Black</strong>.<br>• <strong>Protein:</strong> Copper sulphate + Caustic soda solution turns food <strong>Violet</strong>.<br>• <strong>Fat:</strong> Rubbing food on paper leaves an oily translucent patch.<br>• <strong>Balanced Diet:</strong> A diet containing all nutrients in adequate amounts along with roughage (dietary fibre) and water.'),
        make_summary_box([
            'Carbohydrates and fats are energy giving foods; fats provide more energy than carbohydrates.',
            'Proteins are body building foods essential for growth and tissue repair.'
        ])
    ],
    """# Nutritional Deficiency Disease Catalog
deficiencies = [
    ("Vitamin A", "Night blindness (Poor vision in dark)", "Carrots, Papaya, Milk"),
    ("Vitamin B1", "Beriberi (Weak muscles and low energy)", "Whole grains, Pulses"),
    ("Vitamin C", "Scurvy (Bleeding gums, slow wound healing)", "Amla, Lemon, Orange"),
    ("Vitamin D", "Rickets (Bones become soft and bent)", "Sunlight, Milk, Fish"),
    ("Iodine", "Goitre (Swollen neck thyroid gland)", "Iodised salt, Seafood"),
    ("Iron", "Anaemia (General weakness & fatigue)", "Spinach, Jaggery, Apples")
]

print(f"{'Nutrient':<12} | {'Deficiency Disease':<40} | {'Dietary Sources'}")
print("-" * 75)
for nut, dis, src in deficiencies:
    print(f"{nut:<12} | {dis:<40} | {src}")
""",
    "What colour change indicates the presence of starch when tested with dilute iodine solution?",
    "Blue-Black",
    "Bright Pink",
    "A",
    "Correct! Starch reacts with iodine to form a deep blue-black complex.",
    "Incorrect. Blue-black indicates starch; violet indicates protein."
)
''')

        # 2. Sorting Materials into Groups
        f.write(r'''
add_c6(
    'c6_s_02', 'science', 'Ch 02', 'Sorting Materials into Groups', 'वस्तुओं के समूह बनाना', 'fesc102', 'Pages 15 – 26', 12,
    'Classifying matter by appearance (lustre), hardness, solubility in water, buoyancy (floating vs sinking), and optical transparency (transparent, translucent, opaque).',
    'Lustre (chamak) metals ki pehchan hai. Kanch Transparent hota hai (aar-paar dikhta hai), Butter paper Translucent hota hai (dhoondhla), aur Lakdi Opaque hoti hai.',
    'वस्तुओं के समूह बनाना: दिखावट (द्युति/चमक - धातुएँ), कठोरता, विलेयता (घुलनशीलता), जल में तैरना अथवा डूबना, तथा पारदर्शिता (पारदर्शी - Transparent, पारभासी - Translucent, अपारदर्शी - Opaque)।',
    'Objects around us, properties of materials (appearance, hardness, soluble or insoluble, objects may float or sink in water, transparency).',
    'ch02_sorting_materials.html', ['Materials', 'Transparency', 'Buoyancy', 'Lustre', 'Pyodide'], 90,
    [{'page_num': '15'}, {'page_num': '19'}, {'page_num': '24'}],
    """<div class="story-narrative-card"><div class="story-character-badge">💎 The Supermarket Organizer</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Classification is the Superpower of Science</h3><p>Imagine entering a supermarket with 100,000 items dumped in a single gigantic mountain. Finding a tube of toothpaste would take 3 days! But supermarkets group items logically: toiletries together, grains together, dairy chilled. In science, sorting materials by their physical properties (lustre, hardness, transparency) allows us to predict how ANY material will behave!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">💎 Transparent, Translucent, Opaque</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Light Aar-Paar Jati Hai Ya Nahi?</h3><p>• <strong>Transparent:</strong> Kanch aur saaf paani (light bilkul clear pass hoti hai).<br>• <strong>Translucent:</strong> Butter paper aur tel laga kagaz (light thodi pass hoti hai, dhundhla dikhta hai).<br>• <strong>Opaque:</strong> Lakdi aur loha (light bilkul pass nahi ho sakti, parchhayi banti hai)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">💎 जल में विलेयता और घनत्व</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">तैरना और डूबना</h3><p>नमक और चीनी जल में पूर्णतः विलीन हो जाते हैं (विलेय / Soluble), जबकि चाक पाउडर और बालू अविलेय हैं। सूखी पत्ती और तेल जल पर तैरते हैं जबकि लोहे की कील और पत्थर डूब जाते हैं।</p></div>""",
    [
        make_page_marker('21', '2.2 Properties of Materials & Transparency'),
        make_theorem_box('Optical Transparency Categories:', '• <strong>Transparent:</strong> Substances through which things can be seen clearly (Clear glass, water, air).<br>• <strong>Opaque:</strong> Materials through which you are not able to see at all (Wood, metals, cardboard).<br>• <strong>Translucent:</strong> Materials through which objects can be seen, but not clearly (Frosted glass, butter paper, oily paper patch).'),
        make_summary_box([
            'Materials having shiny appearance on freshly cut surfaces are called lustrous (metals: copper, aluminium, gold).',
            'Materials are grouped based on similarities or differences in their properties.'
        ])
    ],
    """# Material Optical Classification
materials = [
    ("Window Glass Pane", "Transparent", "Light passes completely with zero distortion"),
    ("Oily Sheet of Paper", "Translucent", "Partial scattered light transmission"),
    ("Plywood Board", "Opaque", "Zero light transmission; casts complete shadow"),
    ("Clear Drinking Water", "Transparent", "High clarity optical transmission"),
    ("Frosted Bathroom Window", "Translucent", "Privacy glass transmitting diffused light")
]

for mat, opt, desc in materials:
    print(f"{mat:<24} | {opt:<12} | {desc}")
""",
    "What are materials through which objects can be seen, but not clearly, classified as?",
    "Translucent",
    "Transparent",
    "A",
    "Correct! Translucent materials allow partial light transmission, making objects appear blurred.",
    "Incorrect. Transparent materials give clear vision; translucent gives partial/blurred vision."
)
''')

        # 3. Separation of Substances
        f.write(r'''
add_c6(
    'c6_s_03', 'science', 'Ch 03', 'Separation of Substances', 'पदार्थों का पृथक्करण', 'fesc103', 'Pages 27 – 42', 12,
    'Purifying mixtures through physical principles: Handpicking, threshing grain stalks, winnowing in wind, sedimentation, decantation, filtration, and evaporation.',
    'Khet mein anaaj ko thresher se alag karte hain, hawa se bhusa alag karne ko Winnowing kehte hain. Gande paani ko Filter paper se chhaanna Filtration hai.',
    'पदार्थों का पृथक्करण: हस्त चयन (Handpicking), थ्रेशिंग (Threshing - अनाज अलग करना), निष्पावन (Winnowing - वायु द्वारा भूसा अलग करना), अवसादन (Sedimentation), निस्तारण (Decantation), निस्यंदन (Filtration), तथा वाष्पन (Evaporation)। संतृप्त विलयन (Saturated Solution)।',
    'Methods of separation (handpicking, threshing, winnowing, sieving, sedimentation decantation and filtration, evaporation, use of more than one method of separation), can water dissolve any amount of a substance.',
    'ch03_separation_of_substances.html', ['Separation Techniques', 'Filtration', 'Winnowing', 'Decantation', 'Pyodide'], 100,
    [{'page_num': '27'}, {'page_num': '33'}, {'page_num': '38'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌾 The Wind Dance of Winnowing</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Separating Grain from Chaff with the Breeze</h3><p>Stand on a raised wooden stool in a breezy field. Lift a wicker basket filled with harvested grain mixed with light husk chaff. Gently tilt and shake the basket. The heavy golden wheat grains drop straight down in a clean vertical heap, while the gentle autumn wind carries the feather-light husk blowing away: the timeless art of <strong>Winnowing (Nishpavan)</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌾 Chai Ki Chhanni Aur Filter Paper</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Filtration Ka Daily Life Experiment</h3><p>Chai banate waqt patti ko chhan-ni (strainer) se alag karna Filtration hai. Science lab mein aur bhi microscopic particles ko alag karne ke liye <strong>Filter Paper</strong> use karte hain jisme aisi baareek pores hoti hain jinme se paani nikal jata hai par mitti ya churna upar hi atak jata hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌾 संतृप्त विलयन (Saturated Solution)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">जब और अधिक नमक न घुले</h3><p>एक गिलास पानी में चम्मच-चम्मच नमक घोलते जाएँ। एक स्थिति ऐसी आती है जब पानी में और नमक घुलना बंद हो जाता है और तली में बैठने लगता है। ऐसे विलयन को <strong>संतृप्त विलयन</strong> कहते हैं। गर्म करने पर इसमें और नमक घोला जा सकता है।</p></div>""",
    [
        make_page_marker('31', '3.2 Methods of Separation'),
        make_theorem_box('Separation Techniques Summary:', '• <strong>Threshing:</strong> Process of beating grain stalks to separate grains.<br>• <strong>Winnowing:</strong> Used to separate heavier and lighter components of a mixture by wind.<br>• <strong>Sedimentation:</strong> Heavier component settles down after water is added.<br>• <strong>Decantation:</strong> Water (along with dust) is gently poured off without disturbing the sediment.<br>• <strong>Evaporation:</strong> Conversion of liquid water into vapour by heating; used to obtain common salt from sea water.'),
        make_summary_box([
            'Filtration separates insoluble solids from liquids using a porous medium (filter paper).',
            'More of a substance can be dissolved in a solution by heating it.'
        ])
    ],
    """# Separation Technique Selection Helper
mixtures = {
    "Wheat grains and dried straw husks": "Winnowing (Uses wind to blow away lighter husk)",
    "Pebbles and stones from rice": "Handpicking (Visible difference in colour and size)",
    "Sand and water mixture": "Sedimentation followed by Decantation or Filtration",
    "Common salt dissolved in water": "Evaporation (Water evaporates leaving salt crystals)",
    "Tea leaves from brewed tea liquid": "Filtration (Liquid passes, solid leaves retained)"
}

for mix, tech in mixtures.items():
    print(f"Mixture: {mix:<36} -> Method: {tech}")
""",
    "Which method of separation is used to separate heavier seeds of grain from light husk using blowing wind?",
    "Winnowing",
    "Threshing",
    "A",
    "Correct! Winnowing separates lighter husk from heavier grain using wind or blowing air.",
    "Incorrect. Threshing beats stalks to detach grains; winnowing uses wind."
)
''')

        # 4. Getting to Know Plants
        f.write(r'''
add_c6(
    'c6_s_04', 'science', 'Ch 04', 'Getting to Know Plants', 'पौधों को जानिए', 'fesc104', 'Pages 43 – 62', 12,
    'Herbs, shrubs, and trees: Taproots anchor while fibrous roots spread! Leaf venation (reticulate vs parallel) predicts root architecture.',
    'Podhon ke 3 types: Herbs (chhote komal tana), Shrubs (medium jhaadi), Trees (bade mota tana). Reticulate venation wale podhon mein Taproot hoti hai, parallel venation mein Fibrous root!',
    'पौधों को जानिए: शाक (Herbs), झाड़ी (Shrubs), तथा वृक्ष (Trees)। पत्ती की संरचना (पर्णवृंत Petiole, फलक Lamina, शिरा-विन्यास Venation: जालिका एवं समांतर)। मूसला जड़ (Taproot) और रेशेदार जड़ (Fibrous root)। वाष्पोत्सर्जन (Transpiration)।',
    'Herbs shrubs and trees, stem, leaf (leaf venation, transpiration, photosynthesis), root (taproot and fibrous roots), flower (sepals, petals, stamens, pistil).',
    'ch04_getting_to_know_plants.html', ['Botany', 'Leaf Venation', 'Taproots', 'Transpiration', 'Pyodide'], 100,
    [{'page_num': '43'}, {'page_num': '49'}, {'page_num': '56'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌱 The Secret Code Written on Every Leaf</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Guessing the Roots Without Digging Up the Plant!</h3><p>Did you know you can predict what a plant's hidden roots look like without digging up a single grain of dirt? Look at the veins on its leaf! If the veins form a net-like web (<strong>Reticulate Venation</strong> like mango or mustard), the plant ALWAYS has a deep <strong>Taproot</strong>! If the veins run parallel like train tracks (<strong>Parallel Venation</strong> like grass or wheat), it ALWAYS has a bushy cluster of <strong>Fibrous Roots</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌱 Transpiration Ka Polythene Test</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Patti Se Bahaar Aati Paani Ki Boondein</h3><p>Kisi hari patti wali tehni par ek dry transparent polythene bag baandh do aur dhoop mein rakh do. 2 ghante baad bag ke andar paani ki nanhi boondein dikhayi dengi! Is process ko <strong>Transpiration (Vashpotsarjan)</strong> kehte hain jisse plant thanda rehta hai aur paani upar kheenchta hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌱 मूसला जड़ बनाम रेशेदार जड़</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">जड़ और शिरा-विन्यास का अटूट संबंध</h3><p>• <strong>मूसला जड़ (Taproot):</strong> एक मुख्य जड़ और कई छोटी पार्श्व जड़ें (चना, सरसों, आम)। पत्ती: जालिका शिरा-विन्यास।<br>• <strong>रेशेदार जड़ (Fibrous Root):</strong> तने के आधार से निकलने वाला जड़ों का गुच्छा (घास, गेहूँ, मक्का)। पत्ती: समांतर शिरा-विन्यास।</p></div>""",
    [
        make_page_marker('48', '4.3 Leaf Venation and Root Correlation'),
        make_theorem_box('Botanical Correlation Rule:', '• <strong>Reticulate Venation:</strong> Veins form a net-like pattern on both sides of midrib (Rose, Mango, Pea) \(\\iff\) <strong>Taproot System</strong>.<br>• <strong>Parallel Venation:</strong> Veins run parallel to one another (Grass, Wheat, Maize, Banana) \(\\iff\) <strong>Fibrous Root System</strong>.<br>• <strong>Transpiration:</strong> Water comes out of leaves in the form of vapour through stomata.'),
        make_summary_box([
            'Stem conducts water from roots to leaves and food from leaves to other parts.',
            'Flower parts from outside in: Sepals (calyx), Petals (corolla), Stamens (male), Pistil (female).'
        ])
    ],
    """# Plant Leaf Venation and Root Architecture Predictor
database = {
    "Wheat": "Parallel venation -> Fibrous roots (Cluster from stem base)",
    "Grass": "Parallel venation -> Fibrous roots",
    "Mustard": "Reticulate net-venation -> Taproot (Deep central root)",
    "Mango": "Reticulate net-venation -> Massive deep Taproot",
    "Banana": "Parallel venation -> Fibrous root network"
}

for plant, profile in database.items():
    print(f"Plant: {plant:<8} -> {profile}")
""",
    "What kind of roots does a plant with parallel venation in its leaves (like grass or maize) possess?",
    "Fibrous roots",
    "Taproot",
    "A",
    "Correct! Plants with parallel venation always have fibrous root systems.",
    "Incorrect. Taproots correspond to reticulate venation; parallel venation corresponds to fibrous roots."
)
''')

        # 5. Body Movements
        f.write(r'''
add_c6(
    'c6_s_05', 'science', 'Ch 05', 'Body Movements', 'शरीर में गति', 'fesc105', 'Pages 63 – 78', 12,
    'Skeletal framework: Ball and socket (shoulder, hip), Hinge (elbow, knee), Pivotal (neck), and Fixed cranial joints! Streamlined fish and earthworm bristles.',
    'Shoulder mein Ball-and-Socket joint hota hai jo 360° ghoomta hai. Elbow mein Hinge joint hota hai jo darwaze ki tarah ek hi taraf khulta hai. Saanp s-loops banakar chalta hai.',
    'शरीर में गति: संधियाँ (Joints): कंदुक-खल्लिका (Ball and socket - कंधा/कूल्हा), हिंज (कब्जा - कोहनी/घुटना), धुराग्र (Pivotal - गर्दन), तथा अचल संधि (Fixed - खोपड़ी)। कंकाल (Skeleton), उपास्थि (Cartilage), तथा पेशियों का युगल (Biceps & Triceps)। जंतुओं की चाल (केंचुआ, घोंघा, मछली, पक्षी, सर्प)।',
    'Human body and its movements, joints in human body (ball and socket, pivotal, hinge, fixed), skeleton, gait of animals (earthworm, snail, cockroach, birds, fish, snakes).',
    'ch05_body_movements.html', ['Skeletal System', 'Joints', 'Gait of Animals', 'Muscles', 'Pyodide'], 100,
    [{'page_num': '63'}, {'page_num': '68'}, {'page_num': '74'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🦴 The Bowling Shoulder Ball-and-Socket</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Fast Bowlers Swing 360° Revolutions</h3><p>When a cricket fast bowler swings his arm to bowl at 150 km/h, his shoulder rotates in a full 360° circle! How? The rounded spherical head of the upper arm bone (ball) fits perfectly into the hollow cup cavity of the shoulder blade (socket): a <strong>Ball and Socket Joint</strong>! Your elbow, on the other hand, is a <strong>Hinge Joint</strong> like a door hinge—bending only in one direction!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🦴 Saanp Aur Machhli Ka Chalna</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">S-Shaped Loops Aur Streamlined Body</h3><p>Machhli ka shareer aage aur peeche se patla hota hai (<strong>Streamlined</strong>), jisse paani ka ghaarsan kam hota hai. Saanp (snake) seedha nahi chalta: wo apne shareer ke bohot saare <strong>S-shaped loops</strong> banata hai, aur har loop zameen ko peeche dhakel kar use aage fekta hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🦴 पेशियों की युगल गति (Antagonistic Muscles)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">पेशी केवल खींच सकती है, धक्का नहीं दे सकती</h3><p>हड्डी को गति देने के लिए दो पेशियाँ मिलकर काम करती हैं। जब एक पेशी सिकुड़ती है (Contract), तो वह हड्डी को खींचती है। हड्डी को वापस विपरीत दिशा में लाने के लिए दूसरी पेशी सिकुड़ती है और पहली शिथिल (Relax) हो जाती है।</p></div>""",
    [
        make_page_marker('65', '5.2 Skeletal Joints & Human Bones'),
        make_theorem_box('Skeletal Joints Hierarchy:', '• <strong>Ball and Socket Joint:</strong> Allows movement in ALL directions (Shoulder, Hip).<br>• <strong>Pivotal Joint:</strong> Where our neck joins the head; allows head to bend forward/backward and turn right/left.<br>• <strong>Hinge Joint:</strong> Allows movement back and forth in only one plane (Elbow, Knee).<br>• <strong>Fixed Joints:</strong> Bones cannot move at all (Upper jaw and cranium of the skull).<br>• <strong>Cartilage:</strong> Additional softer skeletal elements (Ear lobe, between vertebrae).'),
        make_summary_box([
            'Muscles work in pairs: when one contracts, the other relaxes.',
            'Earthworm moves by alternate extension and contraction of body segments using tiny bristle-like setae.'
        ])
    ],
    """# Human Joint Types and Degrees of Freedom
joints = [
    ("Shoulder Joint", "Ball and Socket", "3 Degrees of Freedom (Full 360° circular swing)"),
    ("Elbow Joint", "Hinge", "1 Degree of Freedom (Flexion and extension only)"),
    ("Neck-Head Joint", "Pivotal", "Rotation, nodding, sideways tilt"),
    ("Skull Cranial Plates", "Fixed / Immovable", "0 Degrees (Rigid braincase protection)")
]

for name, jtype, dof in joints:
    print(f"{name:<20} | Type: {jtype:<18} | Motion: {dof}")
""",
    "Which joint connects the upper arm to the shoulder, allowing movement in all directions?",
    "Ball and socket joint",
    "Hinge joint",
    "A",
    "Correct! The ball and socket joint allows full multi-directional movement.",
    "Incorrect. Hinge joints (like the elbow) allow movement only in one plane."
)
''')

        # 6. The Living Organisms: Habitats
        f.write(r'''
add_c6(
    'c6_s_06', 'science', 'Ch 06', 'The Living Organisms: Habitats', 'सजीव: विशेषताएँ एवं आवास', 'fesc106', 'Pages 79 – 92', 12,
    'Biotic and abiotic factors shape adaptations! Cactus leaves modify into water-conserving spines, camels store fat in humps, and fish breathe with gills.',
    'Adaptation ka matlab vatavaran mein dhalna: Camel lambe pairo aur kam mootra visarjan se registan mein bachta hai. Cactus ki pattiyan kaante ban jati hain taaki paani na ude.',
    'सजीव: विशेषताएँ एवं आवास। जैविक घटक (Biotic: पौधे, जंतु) तथा अजैविक घटक (Abiotic: चट्टानें, मिट्टी, वायु, जल, प्रकाश)। अनुकूलन (Adaptation: मरुस्थलीय ऊँट और नागफनी, पर्वतीय शंकुधारी चीड़ और हिम तेंदुआ, जलीय मछली और कमल)। सजीवों के लक्षण।',
    'Organisms and surroundings where they live, habitat and adaptation, journey through different habitats (terrestrial: desert, mountain, grasslands; aquatic: oceans, ponds and lakes), characteristics of organisms.',
    'ch06_living_organisms_habitats.html', ['Ecology', 'Adaptation', 'Camel', 'Cactus', 'Pyodide'], 90,
    [{'page_num': '79'}, {'page_num': '84'}, {'page_num': '89'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🐪 The Ship of the Desert</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Engineering the Camel for Sahara Survival</h3><p>How does a 600 kg camel walk over burning desert sand without sinking or collapsing from heat? Its long legs lift its torso far above the scorching ground heat. Wide padded hooves distribute its weight like snowshoes! It excretes only tiny amounts of thick concentrated urine, never sweats, and stores fat in its hump to produce metabolic water when food is scarce!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🐪 Nagphani (Cactus) Ka Kanta</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Patti Kanta Kyon Ban Gayi?</h3><p>Registan mein paani bohot keemti hota hai. Normal patti se dhoop mein paani evaporate (transpire) ho jata. Isiliye Cactus ne apni pattiyon ko <strong>Kanton (Spines)</strong> mein badal liya taaki paani ki bachat ho, aur photosynthesis ka kaam uska hara-bhara mota <strong>Tana (Stem)</strong> karta hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🐪 सजीवों के मौलिक लक्षण</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">सजीव क्या हैं?</h3><p>सभी सजीवों को भोजन की आवश्यकता होती है, वे वृद्धि करते हैं, श्वसन करते हैं, उद्दीपन (Stimuli) के प्रति अनुक्रिया करते हैं, उत्सर्जन करते हैं, जनन करते हैं तथा अंततः गति एवं मृत्यु को प्राप्त होते हैं।</p></div>""",
    [
        make_page_marker('82', '6.2 Habitat and Adaptations'),
        make_theorem_box('Ecosystem Components & Adaptations:', '• <strong>Biotic Components:</strong> Living things such as plants, animals, and microorganisms.<br>• <strong>Abiotic Components:</strong> Non-living things such as rocks, soil, air, water, and sunlight.<br>• <strong>Adaptation:</strong> Specific features or certain habits which enable a plant or an animal to live in its surroundings.<br>• <strong>Cactus Adaptations:</strong> Leaves modified into spines; thick waxy stem stores water and carries out photosynthesis; roots penetrate deep into soil.'),
        make_summary_box([
            'Terrestrial habitats include deserts, mountains, and grasslands; Aquatic habitats include oceans and ponds.',
            'Acclimatisation is small adjustments by an organism over short periods to changes in its surroundings.'
        ])
    ],
    """# Habitat Adaptation Matrix
adaptations = [
    ("Desert Camel", "Terrestrial / Arid", "Long legs, padded hooves, water-conserving urine, fat hump"),
    ("Desert Cactus", "Terrestrial / Arid", "Spines instead of leaves, thick waxy photosynthetic stem"),
    ("Mountain Pine", "Alpine / Cold", "Cone-shaped crown, needle-like leaves shed heavy snow"),
    ("Ocean Fish", "Aquatic / Marine", "Streamlined body, gills extract dissolved O2, fins balance"),
    ("Pond Water Lily", "Aquatic / Freshwater", "Air-filled spongy petioles allow floating on water surface")
]

for org, hab, feat in adaptations:
    print(f"{org:<16} [{hab:<22}] : {feat}")
""",
    "Why are the leaves of desert plants like cactus reduced to spines?",
    "To minimize water loss through transpiration",
    "To capture more sunlight for photosynthesis",
    "A",
    "Correct! Spines have minimal surface area, drastically curtailing water loss in arid deserts.",
    "Incorrect. The green fleshy stem performs photosynthesis; spines reduce water loss."
)
''')

        # 7. Motion and Measurement of Distances
        f.write(r'''
add_c6(
    'c6_s_07', 'science', 'Ch 07', 'Motion and Measurement of Distances', 'गति एवं दूरियों का मापन', 'fesc107', 'Pages 93 – 106', 12,
    'From handspans and paces to the International System of Units (SI: meter)! Types of motion: Rectilinear (straight), Circular, and Periodic.',
    'Pehle log haath (cubit) ya kadam (pace) se naapte the jo sabka alag hota tha. Isiliye 1960 mein SI Unit (Meter) banaya gaya: 1 m = 100 cm = 1000 mm.',
    'गति एवं दूरियों का मापन: मापन के मानक मात्रक (SI मात्रक: लंबाई का मात्रक मीटर m)। गति के प्रकार: सरल रेखीय गति (Rectilinear - सीधी सड़क पर वाहन), वर्तुल गति (Circular - पंखे की पंखुड़ियाँ), तथा आवर्ती गति (Periodic - झूले की गति, लोलक)।',
    'Story of transport, how wide is this desk, some measurements, standard units of measurements, correct measurement of length, measuring the length of a curved line, moving things around us, types of motion.',
    'ch07_motion_and_measurement.html', ['SI Units', 'Metric System', 'Types of Motion', 'Pyodide'], 90,
    [{'page_num': '93'}, {'page_num': '98'}, {'page_num': '103'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📏 The King's Foot vs The Platinum Meter</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1790: The French Revolution Invents the Metric System</h3><p>In medieval times, 1 foot was literally the length of the reigning king's shoe! When the king died, the "foot" changed size, causing riots among cloth merchants! In 1790, French scientists defined the <strong>Meter</strong> as one ten-millionth of the distance from the North Pole to the Equator. They cast a bar of pure platinum-iridium kept in Paris: humanity had a <strong>universal, unchangeable standard unit</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📏 Gati Ke 3 Asli Roop</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Seedha, Gol Aur Baar-Baar</h3><p>• <strong>Rectilinear Motion:</strong> 100m sprint mein runner seedhi line mein daudta hai.<br>• <strong>Circular Motion:</strong> Ceiling fan ya ghadi ki sui gol ghoomti hai (center se doori barabar rehti hai).<br>• <strong>Periodic Motion:</strong> Jhula ya ghante ka pendulum ek nishchit time baad apni position dohrata hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📏 टेढ़ी-मेढ़ी रेखा की लंबाई नापना</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">धागे (Thread) का प्रयोग</h3><p>सीधे स्केल से वक्र रेखा नहीं नापी जा सकती। धागे को वक्र रेखा के अनुदिश रखकर उस पर चिह्न लगाएँ, फिर धागे को सीधा करके स्केल पर नापें।</p></div>""",
    [
        make_page_marker('97', '7.4 Standard Units of Measurement & SI'),
        make_theorem_box('Metric Conversion Hierarchy:', '• SI unit of length is the <strong>meter (m)</strong>.<br>• $$1\\text{ kilometer (km)} = 1000\\text{ meters (m)}$$<br>• $$1\\text{ meter (m)} = 100\\text{ centimeters (cm)}$$<br>• $$1\\text{ centimeter (cm)} = 10\\text{ millimeters (mm)}$$<br>• <strong>Parallax Error:</strong> The eye must be placed exactly vertically above the point being measured.'),
        make_summary_box([
            'Non-standard units (cubit, footstep, handspan) vary from person to person and cause confusion.',
            'Motion is a change in the position of an object with time.'
        ])
    ],
    """# Metric Unit Converter
length_km = 4.25

meters = length_km * 1000.0
cm = meters * 100.0
mm = cm * 10.0

print(f"Given Distance: {length_km} Kilometers")
print(f"  In Meters      : {meters:,.1f} m")
print(f"  In Centimeters : {cm:,.1f} cm")
print(f"  In Millimeters : {mm:,.1f} mm")
""",
    "What type of motion is executed by the pendulum of a clock swinging back and forth?",
    "Periodic motion",
    "Rectilinear motion",
    "A",
    "Correct! Motion that repeats itself after regular intervals of time is periodic motion.",
    "Incorrect. Rectilinear motion is in a straight line; pendulum motion is periodic."
)
''')

        # 8. Light, Shadows and Reflections
        f.write(r'''
add_c6(
    'c6_s_08', 'science', 'Ch 08', 'Light, Shadows and Reflections', 'प्रकाश, छायाएँ एवं परावर्तन', 'fesc108', 'Pages 107 – 116', 12,
    'Light travels in straight lines (rectilinear propagation)! Opaque objects cast dark shadows, and a pinhole camera projects inverted real images without lenses.',
    'Light seedhi line mein travel karti hai. Opaque cheez ke aage aane par Parchhayi (Shadow) banti hai. Pinhole camera bina lens ke ulta (inverted) image banata hai!',
    'प्रकाश, छायाएँ एवं परावर्तन: दीप्त वस्तुएँ (Luminous objects - सूर्य, टॉर्च) जो अपना प्रकाश स्वयं उत्सर्जित करती हैं। छाया निर्माण की तीन शर्तें: प्रकाश स्रोत, अपारदर्शी वस्तु, तथा पर्दा (Screen)। सूची-छिद्र कैमरा (Pinhole Camera - उल्टा प्रतिबिंब)। समतल दर्पण द्वारा परावर्तन।',
    'Transparent opaque and translucent objects, what exactly are shadows, a pinhole camera, mirrors and reflections.',
    'ch08_light_shadows_reflections.html', ['Optics', 'Pinhole Camera', 'Shadows', 'Rectilinear Propagation', 'Pyodide'], 90,
    [{'page_num': '107'}, {'page_num': '111'}, {'page_num': '115'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🔦 Alhazen & The Pinhole Camera Obscura</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1021: The Box that Proved Light Travels in Straight Rays</h3><p>In 1021 in Cairo, Arab scholar Ibn al-Haytham (Alhazen) sat in a pitch-black room with a tiny pinhole pierced in the window curtain. On the opposite white wall, an upside-down, color image of street passers-by appeared! Because light rays travel in perfectly straight lines, rays from the person's head travel through the hole down to the floor, and rays from the feet cross upward to the ceiling! The <strong>Pinhole Camera</strong> was born!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔦 Shadow (Parchhayi) Banne Ka Niyam</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Shadow Hamesha Kaali Kyon Hoti Hai?</h3><p>Chahe shirt laal ho, neeli ho ya peeli, uski parchhayi hamesha kaali hi banti hai! Kyonki Shadow koi rang nahi hai; shadow wo andhera ilaaqa hai jahan light pahunch hi nahi paayi kyonki ek <strong>Opaque</strong> cheez ne rasta block kar diya!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🔦 प्रकाश का सरल रेखीय गमन</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">मुड़े हुए पाइप से मोमबत्ती नहीं दिखती</h3><p>एक सीधे पाइप से मोमबत्ती की लौ साफ दिखाई देती है। परंतु जैसे ही पाइप को बीच से मोड़ते हैं, मोमबत्ती दिखना बंद हो जाती है। यह सिद्ध करता है कि <strong>प्रकाश सदैव सीधी रेखा में गमन करता है</strong>।</p></div>""",
    [
        make_page_marker('110', '8.2 Shadows & The Pinhole Camera'),
        make_theorem_box('Optical Principles:', '• <strong>Luminous Objects:</strong> Objects like the Sun, torch bulb, and candle that emit their own light.<br>• <strong>Shadow Formation Requirements:</strong> 1. A source of light, 2. An opaque object to obstruct light, 3. A screen (ground, wall) behind it.<br>• <strong>Pinhole Camera:</strong> Projects an <strong>inverted</strong> real image; proves light travels in straight lines.<br>• <strong>Reflection:</strong> When light bounces off a shiny plane mirror surface in a new direction.'),
        make_summary_box([
            'Shadow gives only an outline shape of the object, not its color or internal details.',
            'A mirror reflection gives a clear virtual image of the object.'
        ])
    ],
    """# Light Travel and Pinhole Camera Inversion Geometry
# Object height H, object distance D, box length L -> Image height h = H * (L / D)
H_tree = 10.0   # meters
D_tree = 50.0   # meters
L_box = 0.25    # meters (25 cm pinhole box)

h_image = H_tree * (L_box / D_tree)
print(f"Pinhole Camera Optics:")
print(f"  Tree Height: {H_tree} m at distance {D_tree} m")
print(f"  Pinhole Box Depth: {L_box * 100} cm")
print(f"  Image Height on screen: {h_image * 100:.2f} cm (Inverted on tracing paper screen!)")
""",
    "What kind of image is formed on the translucent screen of a pinhole camera?",
    "Inverted real image (upside-down)",
    "Erect enlarged image",
    "A",
    "Correct! Because light rays travel in straight lines and cross at the pinhole, the image is inverted.",
    "Incorrect. Straight-line propagation causes the pinhole image to be upside-down (inverted)."
)
''')

        # 9. Electricity and Circuits
        f.write(r'''
add_c6(
    'c6_s_09', 'science', 'Ch 09', 'Electricity and Circuits', 'विद्युत तथा परिपथ', 'fesc109', 'Pages 117 – 128', 12,
    'Electric cells convert chemicals into power: Positive (+) metal cap and Negative (-) flat disc! A complete closed circuit loop illuminates the filament.',
    'Electric cell mein chemical energy se current banta hai. Bulb ke andar patla tungsten filament glow karta hai. Switch open hone par circuit break ho jata hai.',
    'विद्युत तथा परिपथ: विद्युत सेल (धनात्मक सिरा - धातु की टोपी, ऋणात्मक सिरा - धातु की चकती)। विद्युत बल्ब (तंतु - Filament)। बंद परिपथ (Closed Circuit - बल्ब जलता है) तथा खुला परिपथ (Open Circuit)। विद्युत चालक (Conductors) तथा विद्युत रोधक (Insulators)।',
    'Electric cell, a bulb connected to an electric cell, an electric circuit, electric switch, electric conductors and insulators.',
    'ch09_electricity_and_circuits.html', ['Circuits', 'Filament', 'Conductors Insulators', 'Switch', 'Pyodide'], 100,
    [{'page_num': '117'}, {'page_num': '121'}, {'page_num': '125'}],
    """<div class="story-narrative-card"><div class="story-character-badge">💡 Thomas Edison & The 1,000 Glowing Filaments</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1879: The Glow Inside the Glass Globe</h3><p>In 1879, Thomas Edison tested over 1,000 materials—platinum, fishing line, coconut hair, even beard hair!—searching for a thread that would glow without burning up. Inside a vacuum glass bulb, a thin carbonised bamboo thread survived for 40 continuous hours! When an electric current is forced through that microscopic wire (Filament), intense electrical resistance cooks it white-hot, radiating glorious light!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">💡 Switch Ka Simple Kamal</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Safety Pin Se Banao Apna Switch</h3><p>Do drawing pins aur ek safety pin se switch banta hai. Jab safety pin dono drawing pins ko touch karta hai, toh circuit <strong>Closed</strong> (complete) ho jata hai aur bulb jalta hai. Jab pin hata dete hain, toh beech mein hawa (insulator) aa jati hai aur bulb band ho jata hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">💡 चालक (Conductors) और रोधक (Insulators)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">इलेक्ट्रिशियन के रबर के दस्ताने</h3><p>धातुएँ (ताँबा, एल्युमीनियम) विद्युत की <strong>सुचालक (Conductors)</strong> हैं जिनमें करंट बहता है। रबर, प्लास्टिक और लकड़ी <strong>विद्युत-रोधक (Insulators)</strong> हैं जो करंट को रोकते हैं। इसीलिए पेचकस के हैंडल पर प्लास्टिक चढ़ा होता है।</p></div>""",
    [
        make_page_marker('120', '9.3 Electric Circuit & Switch'),
        make_theorem_box('Circuit Essentials:', '• <strong>Electric Cell:</strong> Has two terminals: a positive (+) metal cap and a negative (-) flat metal disc. Produces electricity from stored chemicals.<br>• <strong>Filament:</strong> The thin glowing wire inside the bulb fixed to two thick supporting wires.<br>• <strong>Electric Circuit:</strong> A complete, unbroken closed loop path for electricity to flow from one cell terminal to the other.<br>• <strong>Current Direction:</strong> Conventional electric current flows from <strong>Positive (+) to Negative (-) terminal</strong>.'),
        make_summary_box([
            'If the filament of a bulb is broken (fused), the circuit is broken and the bulb will not glow.',
            'Our human body is a conductor of electricity; handles of electrical tools must be insulated.'
        ])
    ],
    """# Circuit Conductivity Tester Simulation
materials = {
    "Copper Wire": "Conductor -> Circuit CLOSED -> Bulb GLOWS brightly",
    "Iron Nail": "Conductor -> Circuit CLOSED -> Bulb GLOWS",
    "Rubber Eraser": "Insulator -> Circuit BROKEN -> Bulb OFF",
    "Plastic Ruler": "Insulator -> Circuit BROKEN -> Bulb OFF",
    "Pencil Lead (Graphite)": "Conductor -> Circuit CLOSED -> Bulb GLOWS"
}

print("Testing Materials in Circuit Loop:")
for item, result in materials.items():
    print(f"  {item:<22} : {result}")
""",
    "What is the direction of conventional electric current flow in a closed electrical circuit?",
    "From positive (+) terminal to negative (-) terminal",
    "From negative (-) terminal to positive (+) terminal",
    "A",
    "Correct! By convention, electric current flows from the positive terminal to the negative terminal of the electric cell.",
    "Incorrect. Conventional current flows from positive to negative."
    , True, '../../../labs/3d_electric_circuit.html'
)
''')

        # 10. Fun with Magnets
        f.write(r'''
add_c6(
    'c6_s_10', 'science', 'Ch 10', 'Fun with Magnets', 'चुंबकों द्वारा मनोरंजन', 'fesc110', 'Pages 129 – 140', 12,
    'Magnus the shepherd discovered natural lodestone magnetite! Every magnet has North and South poles: Like poles repel, opposite poles attract.',
    'Magnet mein 2 poles hote hain: North aur South. Magnet ko kitna bhi kaat do, single pole kabhi nahi milta! Like poles repel karte hain aur opposite poles attract.',
    'चुंबकों द्वारा मनोरंजन: मैग्नेटाइट (प्राकृतिक चुंबक)। चुंबकीय पदार्थ (लोहा, निकल, कोबाल्ट) तथा अचुंबकीय पदार्थ। चुंबक के ध्रुव (उत्तरी ध्रुव N और दक्षिणी ध्रुव S)। दिशा निर्धारण (कंपास)। समान ध्रुवों में प्रतिकर्षण, असमान ध्रुवों में आकर्षण।',
    'Magnetic and non-magnetic materials, poles of magnet, a freely suspended magnet always points north-south, finding directions, compass, make your own magnet, attraction and repulsion between magnets.',
    'ch10_fun_with_magnets.html', ['Magnetism', 'Magnetic Poles', 'Compass', 'Lodestone', 'Pyodide'], 90,
    [{'page_num': '129'}, {'page_num': '133'}, {'page_num': '137'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🧭 Magnes the Greek Shepherd & The Black Rock</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Magic Iron Rock of Magnesia</h3><p>According to legend, an ancient Greek shepherd named Magnes was grazing sheep in northern Greece. Suddenly, the iron nails in his sandals and the iron ferrule on his wooden staff stuck fast to a black boulder! He had to pull hard to tear his feet away! The rock was natural magnetic iron ore: <strong>Magnetite</strong> (named after Magnes)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧭 Dhaage Se Latkaya Hua Magnet</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Hamesha North-South Kyon Rukta Hai?</h3><p>Ek bar magnet ko dhaage se baandh kar azaad latka do. Chahe use kisi bhi direction mein ghumao, jab wo shant hoga toh uska ek sira hamesha <strong>North (Uttar)</strong> aur doosra <strong>South (Dakshin)</strong> ki taraf rukega! Kyonki hamari poori Prithvi (Earth) khud ek vishalkay magnet hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🧭 आकर्षण और प्रतिकर्षण का सार्वभौमिक नियम</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">समान ध्रुवों में दुश्मनी, असमान में दोस्ती!</h3><p>जब दो चुंबकों के समान ध्रुव (N-N या S-S) पास लाते हैं, तो वे एक-दूसरे को <strong>प्रतिकर्षित (धकेलते)</strong> हैं। जब असमान ध्रुव (N-S) पास लाते हैं, तो वे <strong>आकर्षित (चिपकते)</strong> हैं। <strong>प्रतिकर्षण ही चुंबकत्व की पक्की जाँच है!</strong></p></div>""",
    [
        make_page_marker('132', '10.2 Poles of a Magnet & Finding Directions'),
        make_theorem_box('Fundamental Laws of Magnetism:', '• <strong>Poles:</strong> Magnetic attraction is strongest at the two ends, called <strong>North pole (N)</strong> and <strong>South pole (S)</strong>.<br>• <strong>Directive Property:</strong> A freely suspended magnet always comes to rest pointing in the <strong>North-South direction</strong>.<br>• <strong>Magnetic Interaction:</strong> Like poles repel; unlike poles attract.<br>• <strong>Monopoles Don’t Exist:</strong> Breaking a magnet in half creates two smaller complete magnets, each with its own N and S pole.'),
        make_summary_box([
            'Magnetic materials: Iron, nickel, cobalt; Non-magnetic: Wood, plastic, aluminium, gold.',
            'Magnets lose their properties if they are heated, hammered, or dropped from heights.'
        ])
    ],
    """# Magnet Pole Interaction Rules
interactions = [
    ("North (N)", "North (N)", "REPEL (Push away with force)"),
    ("South (S)", "South (S)", "REPEL (Push away with force)"),
    ("North (N)", "South (S)", "ATTRACT (Snap together firmly)"),
    ("South (S)", "North (N)", "ATTRACT (Snap together firmly)")
]

print("Magnetic Interaction Matrix:")
for p1, p2, effect in interactions:
    print(f"  {p1:<10} + {p2:<10} -> {effect}")
""",
    "What is considered the surest test of magnetism to identify whether an unknown iron bar is a magnet?",
    "Repulsion with another magnet pole",
    "Attraction to an iron nail",
    "A",
    "Correct! An ordinary unmagnetised iron piece is attracted to both poles, but only a true magnet experiences repulsion.",
    "Incorrect. Attraction occurs even with unmagnetised iron; repulsion is the definitive test."
)
''')

        # 11. Air Around Us
        f.write(r'''
add_c6(
    'c6_s_11', 'science', 'Ch 11', 'Air Around Us', 'हमारे चारों ओर वायु', 'fesc111', 'Pages 141 – 150', 12,
    'Air is a mixture of 78% Nitrogen, 21% Oxygen, carbon dioxide, water vapour, and dust particles! Atmospheric oxygen supports animal and plant respiration.',
    'Hawa khali nahi hoti: 78% Nitrogen, 21% Oxygen aur 1% CO2 aur water vapour. Paani mein bhi ghuli hawa hoti hai jisse machhliyan saans leti hain.',
    'हमारे चारों ओर वायु: वायु का संघटन (नाइट्रोजन 78%, ऑक्सीजन 21%, कार्बन डाइऑक्साइड, जलवाष्प एवं धूल कण)। वायु जल एवं मिट्टी में भी उपस्थित होती है (केंचुए वर्षा में बाहर आते हैं)। पवनचक्की (Windmill)। वायुमंडल में ऑक्सीजन का संतुलन।',
    'Is air present everywhere around us, what is air made up of (water vapour, oxygen, nitrogen, carbon dioxide, dust and smoke), how does oxygen become available to animals and plants living in water and soil, how is oxygen in atmosphere replaced.',
    'ch11_air_around_us.html', ['Atmosphere', 'Oxygen Cycle', 'Air Composition', 'Pyodide'], 90,
    [{'page_num': '141'}, {'page_num': '145'}, {'page_num': '148'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌪️ The Empty Glass that was Full of Air</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Inverted Tumbler Experiment</h3><p>Take an "empty" glass tumbler. Invert it mouth-downwards and push it vertically into a bucket of water. Does water enter? No! The glass refuses water because it is already crammed full of invisible air! Now tilt the tumbler slightly: <em>GLUG-GLUG-GLUG!</em> Giant air bubbles burst out and water rushes in to take their place! Air is real matter that occupies volume!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌪️ Mitti Aur Paani Mein Chhupi Hawa</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Kenchue Barish Mein Bahar Kyon Aate Hain?</h3><p>Mitti ke dhele ko paani mein dalo toh bulbule nikalte hain kyonki mitti ke pores mein hawa hoti hai jisse kisan ke dost <strong>Earthworms (Kenchue)</strong> saans lete hain. Par jab bhaari barish hoti hai, toh saare chhidra paani se bhar jaate hain aur kenchue saans lene ke liye zameen ke upar aa jaate hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌪️ ऑक्सीजन का संतुलन</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">पादप एवं जंतुओं की पारस्परिकता</h3><p>जंतु श्वसन में ऑक्सीजन लेते हैं और CO₂ छोड़ते हैं। हरे पौधे प्रकाश-संश्लेषण में CO₂ लेते हैं और ऑक्सीजन छोड़ते हैं। इस प्रकार पौधे और जंतु मिलकर वायुमंडल में ऑक्सीजन और CO₂ का संतुलन बनाए रखते हैं।</p></div>""",
    [
        make_page_marker('144', '11.2 What is Air Made Up Of?'),
        make_theorem_box('Composition of Air:', '• <strong>Nitrogen (\(N_2\)):</strong> 78% of air; does not support burning; dilutes oxygen.<br>• <strong>Oxygen (\(O_2\)):</strong> 21% of air; essential for respiration and combustion.<br>• <strong>Carbon Dioxide (\(CO_2\)):</strong> 0.04% of air; produced by respiration and burning.<br>• <strong>Water Vapour:</strong> Varies; essential for the water cycle and weather.<br>• <strong>Dust and Smoke:</strong> Tiny hair and mucus in nostrils filter dust.'),
        make_summary_box([
            'Air extends many kilometres above Earth’s surface, becoming thinner with altitude.',
            'Windmills harness moving wind energy to pump water and generate electricity.'
        ])
    ],
    """# Atmospheric Air Composition Pie Breakdown
gases = {
    "Nitrogen (N2)": 78.08,
    "Oxygen (O2)": 20.95,
    "Argon & Rare gases": 0.93,
    "Carbon Dioxide (CO2)": 0.04
}

print(f"{'Atmospheric Component':<24} | {'Volume Percentage %'}")
print("-" * 45)
for gas, pct in gases.items():
    print(f"{gas:<24} | {pct:>8.2f}%")
""",
    "Which gas constitutes approximately 78% of the Earth's atmosphere by volume?",
    "Nitrogen",
    "Oxygen",
    "A",
    "Correct! Nitrogen makes up almost four-fifths (78%) of air volume.",
    "Incorrect. Oxygen is 21%; Nitrogen is 78%."
)
''')

        # 12. Garbage In, Garbage Out
        f.write(r'''
add_c6(
    'c6_s_12', 'science', 'Ch 12', 'Garbage In, Garbage Out', 'कचरा - संग्रहण एवं निपटान', 'fesc112', 'Pages 151 – 162', 12,
    'Vermicomposting with redworms turns kitchen peels into organic black gold! Segregating Blue (recyclable) and Green (biodegradable) bins saves landfills.',
    'Hara dustbin biodegradable kachre (fruits, sabziyan) ke liye hota hai aur Neela dustbin recyclable (plastic, glass) ke liye. Redworms se Vermicomposting banti hai.',
    'कचरा संग्रहण एवं निपटान: जैव निम्नीकरणीय (Biodegradable) तथा अजैव निम्नीकरणीय (Non-biodegradable) अपशिष्ट। लाल केंचुओं द्वारा वर्मीकम्पोस्टिंग (Vermicomposting)। नीले एवं हरे कूड़ेदान। प्लास्टिक के खतरे। 3 R\'s (कम करना, पुनः उपयोग, पुनः चक्रण)।',
    'Dealing with garbage, vermicomposting, think and throw, recycling of paper, plastics - boon or a curse.',
    'ch12_garbage_in_garbage_out.html', ['Vermicomposting', 'Waste Management', 'Recycling', 'Landfills', 'Pyodide'], 90,
    [{'page_num': '151'}, {'page_num': '155'}, {'page_num': '159'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🪱 The Redworm's Super Gizzard</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Redworms Turn Rotten Peels into Black Gold</h3><p>Meet the <strong>Redworm (Eisenia fetida)</strong>. It has no teeth, no eyes, and no lungs. Yet it can eat its own body weight in kitchen vegetable scraps every single day! Inside its muscular digestive system sits a special grinding organ called a <strong>Gizzard</strong>. Using tiny swallowed sand grains, the gizzard pulverizes garbage into the world's most fertile, odorless organic compost: <strong>Vermicompost</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🪱 Neela Aur Hara Dustbin</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Kachra Alag Karo, Shehar Bachao!</h3><p>• <strong>Green Dustbin (Hara):</strong> Geela kachra (sabziyon ke chilke, bacha khana, sukhi pattiyan) jo mitti mein milkar gal jaata hai (Biodegradable).<br>• <strong>Blue Dustbin (Neela):</strong> Sookha kachra (plastic botal, kanch ke tukde, metal cans) jo galta nahi par recycle ho sakta hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🪱 प्लास्टिक: वरदान या अभिशाप?</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">सड़कों पर फेंकी गई थैलियों का खतरा</h3><p>प्लास्टिक कभी अपघटित नहीं होता। नालियों में फंसकर जलभराव करता है। आवारा पशु प्लास्टिक थैलियों में बंधा खाना खाते समय थैली निगल लेते हैं जिससे उनकी आंतें अवरुद्ध होकर मृत्यु हो जाती है। कागज और कपड़े के थैलों का उपयोग करें।</p></div>""",
    [
        make_page_marker('153', '12.2 Vermicomposting & Two Dustbin Segregation'),
        make_theorem_box('Waste Classification & Management:', '• <strong>Biodegradable Waste:</strong> Organic matter decomposed naturally by microorganisms (Vegetable peels, leaves, paper).<br>• <strong>Non-Biodegradable Waste:</strong> Substances not degraded by nature for centuries (Plastics, glass, polythene).<br>• <strong>Vermicomposting:</strong> Method of preparing compost with the help of redworms.<br>• <strong>Landfill:</strong> Low-lying open area outside city where segregated non-recyclable solid garbage is spread and buried with soil.'),
        make_summary_box([
            'Do not burn dried leaves or plastic waste as it produces harmful toxic smoke.',
            'Paper can be recycled 5 to 7 times to manufacture fresh recycled paper.'
        ])
    ],
    """# Kitchen Waste Decomposition Simulator: Normal Composting vs Vermicomposting
waste_kg = 50.0  # kg of fruit and veggie peels

normal_days = 90
vermi_days = 30
compost_output_kg = waste_kg * 0.40  # 40% converted to rich vermicompost

print(f"Processing {waste_kg} kg Organic Kitchen Scraps:")
print(f"  Traditional Pit Composting : Takes ~{normal_days} days")
print(f"  Redworm Vermicomposting   : Takes only ~{vermi_days} days (3x faster!)")
print(f"  Output High-Grade Organic Compost = {compost_output_kg:.1f} kg")
""",
    "Which species of earthworms are specifically used for vermicomposting kitchen organic waste?",
    "Redworms",
    "Leeches",
    "A",
    "Correct! Redworms (such as Eisenia fetida) possess gizzards that rapidly grind and compost organic scraps.",
    "Incorrect. Redworms are the specialized composting worms."
)
''')

        # ==============================================================================
        # CLASS 6 SOCIAL SCIENCE (10 Chapters)
        # ==============================================================================
        f.write('''
# ==============================================================================
# CLASS 6 SOCIAL SCIENCE (10 Chapters: fess201-204, fess206, fess101-103, fess107, fess303)
# ==============================================================================
''')

        # 1. The Earth in the Solar System
        f.write(r'''
add_c6(
    'c6_ss_01', 'social', 'Geography 01', 'The Earth in the Solar System', 'सौरमंडल में पृथ्वी', 'fess201', 'Pages 1 – 8', 6,
    'Our celestial neighborhood: 8 planets orbiting the Sun, Earth as the unique Blue Planet in the Goldilocks habitable zone, and the Moon.',
    'Earth 3rd planet hai aur akele Earth par jeevan (life) hai kyonki paani aur oxygen hai! Chandrama 27 din mein Earth ka chakkar lagata hai.',
    'सौरमंडल में पृथ्वी: खगोलीय पिंड (Celestial Bodies), तारे, नक्षत्रमंडल (Constellations - सप्तर्षि, अर्सा मेजर)। सौर परिवार: सूर्य, 8 ग्रह (बुध, शुक्र, पृथ्वी, मंगल, बृहस्पति, शनि, यूरेनस, नेपच्यून)। पृथ्वी: नीला ग्रह। उपग्रह (चंद्रमा)। क्षुद्रग्रह (Asteroids) एवं उल्कापिंड (Meteoroids)।',
    'Celestial bodies, stars, constellations, solar system, sun, planets, earth (unique planet), moon, asteroids, meteoroids, galaxy (Milky Way), universe.',
    'ch01_earth_solar_system.html', ['Solar System', 'Planets', 'Earth', 'Moon', 'Pyodide'], 90,
    [{'page_num': '1'}, {'page_num': '4'}, {'page_num': '7'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌌 The Goldilocks Miracle of the Blue Planet</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Earth is the Jewel of the Milky Way</h3><p>Mercury is baked at \(430^\\circ\\text{C}\) by the Sun; Neptune is a frozen graveyard at \(-200^\\circ\\text{C}\). But Earth orbits at exactly 150 million kilometers in the cosmic "Goldilocks Zone"—not too hot, not too cold, but <em>just right</em>! Two-thirds covered in glittering liquid water, wrapped in breathable oxygen and ozone: Earth is the solitary oasis of living consciousness in our solar system!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌌 Saptarishi Aur Pole Star (Dhruv Tara)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Bina Compass Ke Raat Mein Direction</h3><p>Raat ke aakash mein 7 taaron ka group <strong>Saptarishi</strong> aasani se dikhta hai jo Ursa Major constellation ka hissa hai. Saptarishi ke aage ke do taaron (Pointer Stars) ki seedh mein dekhne par chamakdaar <strong>Dhruv Tara (North Star)</strong> dikhta hai jo hamesha theek North direction mein rehta hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌌 चंद्रमा की गति</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">27 दिन का चक्र</h3><p>चंद्रमा पृथ्वी का एक चक्कर लगभग <strong>27 दिनों</strong> में पूरा करता है और इतने ही समय में अपने अक्ष पर एक घूर्णन पूरा करता है। यही कारण है कि हमें पृथ्वी से चंद्रमा का सदैव केवल एक ही भाग दिखाई पड़ता है!</p></div>""",
    [
        make_page_marker('3', '1.2 The Solar System & Planetary Order'),
        make_theorem_box('Solar System Architecture:', '• <strong>Planetary Order from Sun:</strong> Mercury, Venus (Earth\'s Twin), Earth, Mars, Jupiter, Saturn (Rings), Uranus, Neptune.<br>• <strong>Earth:</strong> 3rd nearest planet to Sun; 5th largest planet; called <strong>Blue Planet</strong> as \(2/3\) surface is covered by water.<br>• <strong>Asteroid Belt:</strong> Swarm of rocky debris orbiting between Mars and Jupiter.<br>• <strong>Speed of Light:</strong> Light travels at \(300,000\\text{ km/s}\); reaches Earth in about 8 minutes.'),
        make_summary_box([
            'The Sun is at the centre of the solar system, providing gravitational pull that binds planets.',
            'Milky Way (Akash Ganga) is a galaxy containing billions of stars, including our solar family.'
        ])
    ],
    """# Planetary Distance & Orbital Period Comparison
planets = [
    ("Mercury", 58, "88 days", "Smallest planet; closest to Sun"),
    ("Venus", 108, "255 days", "Earth's twin; hottest planet"),
    ("Earth", 150, "365.25 days", "Unique planet with liquid water and life"),
    ("Mars", 228, "687 days", "Red planet with two tiny moons"),
    ("Jupiter", 778, "12 years", "Largest planet; giant gas planet"),
    ("Saturn", 1427, "29 years", "Spectacular ring system"),
    ("Uranus", 2869, "84 years", "Ice giant rotating on its side"),
    ("Neptune", 4496, "165 years", "Farthest planet with supersonic winds")
]

for name, dist, period, note in planets:
    print(f"{name:<8} | Dist: {dist:>5}M km | Orbit: {period:<14} | {note}")
""",
    "Which planet is known as 'Earth's Twin' due to its almost identical size and shape?",
    "Venus",
    "Mars",
    "A",
    "Correct! Venus is considered Earth's twin because of its similar size, mass, and structure.",
    "Incorrect. Mars is half the size of Earth; Venus is the twin."
    , True, '../../../labs/3d_earth_space_c6.html'
)
''')

        # 2. Globe: Latitudes and Longitudes
        f.write(r'''
add_c6(
    'c6_ss_02', 'social', 'Geography 02', 'Globe: Latitudes and Longitudes', 'ग्लोब: अक्षांश एवं देशांतर', 'fess202', 'Pages 9 – 18', 6,
    'Earth’s coordinate grid: Equator 0°, Tropics of Cancer & Capricorn (23°30\'), Prime Meridian (Greenwich 0°), and 24 global time zones (15° = 1 hour).',
    'Equator dharti ko do barabar hisson mein baantta hai (Northern & Southern hemisphere). 360° ghoomne mein 24 ghante lagte hain, yaani 15° = 1 ghanta (1° = 4 minutes).',
    'ग्लोब: अक्षांश (Latitudes) एवं देशांतर (Longitudes)। विषुवत वृत्त (Equator 0°)। कर्क रेखा (Tropic of Cancer 23°30\'N), मकर रेखा (Tropic of Capricorn 23°30\'S)। ताप कटिबंध: उष्ण कटिबंध (Torrid), शीतोष्ण (Temperate), तथा शीत (Frigid)। प्रमुख याम्योत्तर (Prime Meridian 0° ग्रीनविच)। समय का निर्धारण।',
    'Globe, latitudes, important parallels of latitudes, heat zones of the earth, longitudes, longitude and time, why do we have standard time.',
    'ch02_globe_latitudes_longitudes.html', ['Globe', 'Latitudes', 'Longitudes', 'Time Zones', 'Pyodide'], 100,
    [{'page_num': '9'}, {'page_num': '12'}, {'page_num': '16'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🌐 The Greenwich Meridian Line</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1884: Dividing the World into 24 Global Time Zones</h3><p>At the Royal Observatory in Greenwich, London, a brass strip on the courtyard stone marks <strong>Longitude 0° (Prime Meridian)</strong>. Walk across it, and your left foot is in the Western Hemisphere while your right foot is in the Eastern Hemisphere! Because Earth rotates \(360^\\circ\) in 24 hours, every \(15^\\circ\) longitude East adds exactly <strong>1 hour</strong> to your clock!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌐 Dharti Ke 3 Heat Zones</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Torrid, Temperate Aur Frigid Zone</h3><p>• <strong>Torrid Zone (Ushna):</strong> Equator ke aas-paas (Kark aur Makar rekha ke beech) jahan saal mein kam se kam ek baar suraj theek sar ke upar chamakta hai (Sabse garam).<br>• <strong>Temperate Zone:</strong> Madhyam taapman.<br>• <strong>Frigid Zone (Sheet):</strong> Poles ke paas jahan suraj kshitij (horizon) se upar nahi uthta (Baraf hi baraf)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🌐 1° = 4 मिनट का समय नियम</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">पृथ्वी के घूर्णन की चाल</h3><p>पृथ्वी 24 घंटे में 360° घूमती है, अतः 1 घंटे में 15° घूमती है (\(360 / 24 = 15^\circ\))। 1° घूमने में \(60 / 15 = 4\\text{ मिनट}\) का समय लगता है। ग्रीनविच से पूर्व जाने पर समय जुड़ता है और पश्चिम जाने पर घटता है।</p></div>""",
    [
        make_page_marker('11', '2.2 Parallels of Latitudes & Heat Zones'),
        make_theorem_box('Latitude Parallels & Heat Zones:', '• <strong>Equator:</strong> \(0^\\circ\) (divides Earth into Northern and Southern Hemispheres).<br>• <strong>Tropic of Cancer:</strong> \(23^\\circ 30\'\\text{N}\); <strong>Tropic of Capricorn:</strong> \(23^\\circ 30\'\\text{S}\).<br>• <strong>Arctic Circle:</strong> \(66^\\circ 30\'\\text{N}\); <strong>Antarctic Circle:</strong> \(66^\\circ 30\'\\text{S}\).<br>• <strong>Torrid Zone:</strong> Receives maximum solar insolation between the Tropics.<br>• <strong>Prime Meridian:</strong> \(0^\\circ\) Longitude passing through Greenwich (London).'),
        make_summary_box([
            'Latitudes are concentric circles of decreasing size towards poles; Longitudes are semi-circles of equal length.',
            'The intersection of latitude and longitude grid lines pinpoints any exact location on Earth.'
        ])
    ],
    """# World Time Zone Calculator from Prime Meridian (Greenwich 0°)
longitudes_test = [
    ("London (Greenwich)", 0.0),
    ("Cairo (Egypt)", 30.0),
    ("Mirzapur (IST - India)", 82.5),
    ("Tokyo (Japan)", 135.0),
    ("New York (USA)", -75.0)
]

print(f"{'City':<22} | {'Longitude':<10} | {'Time Relative to GMT'}")
print("-" * 50)
for city, lon in longitudes_test:
    diff_minutes = lon * 4.0
    diff_hours = diff_minutes / 60.0
    sign = "+" if lon >= 0 else "-"
    abs_h = int(abs(diff_hours))
    abs_m = int((abs(diff_hours) - abs_h) * 60)
    print(f"{city:<22} | {lon:>7.1f}°  | GMT {sign}{abs_h:02d}:{abs_m:02d}")
""",
    "What is the angular distance of the Tropic of Cancer from the Equator?",
    "23°30' N",
    "66°30' N",
    "A",
    "Correct! The Tropic of Cancer is situated at latitude 23°30' North of the Equator.",
    "Incorrect. 66°30' N is the Arctic Circle; 23°30' N is the Tropic of Cancer."
)
''')

        # 3. Motions of the Earth
        f.write(r'''
add_c6(
    'c6_ss_03', 'social', 'Geography 03', 'Motions of the Earth', 'पृथ्वी की गतियाँ', 'fess203', 'Pages 19 – 26', 6,
    'Rotation (24h) causes Day and Night! Revolution (365 1/4 days) with Earth’s 66 1/2° orbital tilt creates Summer Solstice (June 21), Winter Solstice, and Equinoxes.',
    'Rotation se din aur raat bante hain. Revolution aur 23.5° tilt se Mausam (Seasons) badalte hain! 21 June ko sabse lamba din (Summer Solstice) hota hai.',
    'पृथ्वी की गतियाँ: घूर्णन (Rotation - 24 घंटे, दिन-रात का चक्र, प्रदीप्ति वृत्त Circle of Illumination)। परिक्रमण (Revolution - 365¼ दिन, लीप वर्ष 366 दिन)। ऋतु परिवर्तन: उत्तर अयनांत (Summer Solstice - 21 जून), दक्षिण अयनांत (Winter Solstice - 22 दिसंबर), तथा विषुव (Equinox - 21 मार्च एवं 23 सितंबर जब दिन-रात बराबर होते हैं)।',
    'Rotation, revolution, circle of illumination, orbital plane, leap year, why seasons change, summer solstice, winter solstice, equinox.',
    'ch03_motions_of_the_earth.html', ['Earth Motions', 'Solstice', 'Equinox', 'Leap Year', 'Pyodide'], 100,
    [{'page_num': '19'}, {'page_num': '22'}, {'page_num': '25'}],
    """<div class="story-narrative-card"><div class="story-character-badge">☀️ The Midnight Sun of the Arctic</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why the Sun Never Sets in Norway for 6 Months</h3><p>In northern Norway, from May to July, the sun dips toward the horizon at midnight, brushes the sea without setting, and rises again! Why? Because Earth's axis is tilted at \(23.5^\\circ\) to the perpendicular. On 21 June (<strong>Summer Solstice</strong>), the entire Arctic Cap is tilted toward the Sun, giving the North Pole <strong>6 continuous months of unbroken daylight</strong>!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">☀️ Leap Year Ka 6 Ghanta</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Har 4 Saal Mein 29 February Kyon Aati Hai?</h3><p>Earth ko Suraj ka 1 chakkar lagane mein theek 365 din aur 6 ghante (1/4 din) lagte hain. Hum saal mein 365 din mante hain aur 6 ghanton ko ignore kar dete hain. 4 saal mein ye 6 ghante judkar \(6 \\times 4 = 24\\text{ ghante}\) (1 poora din) ban jaate hain, jo February mein 29th day bankar judta hai (Leap Year = 366 din)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">☀️ विषुव (Equinox): दिन और रात बराबर</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">21 मार्च और 23 सितंबर</h3><p>इन दो दिनों में सूर्य की किरणें विषुवत वृत्त (Equator) पर सीधी पड़ती हैं। इस स्थिति में कोई भी ध्रुव सूर्य की ओर नहीं झुका होता, अतः पूरी पृथ्वी पर <strong>दिन और रात बराबर (12-12 घंटे)</strong> होते हैं। इसे <strong>विषुव (Equinox)</strong> कहते हैं।</p></div>""",
    [
        make_page_marker('21', '3.2 Revolution & The Cycle of Seasons'),
        make_theorem_box('Key Celestial Dates & Phenomena:', '• <strong>Circle of Illumination:</strong> The circle that divides day from night on the globe.<br>• <strong>Summer Solstice (21 June):</strong> Northern Hemisphere tilted towards Sun; longest day and shortest night in North.<br>• <strong>Winter Solstice (22 December):</strong> Southern Hemisphere tilted towards Sun; longest day in Australia.<br>• <strong>Equinox (21 March & 23 September):</strong> Sun shines vertically over Equator; equal day and night worldwide.'),
        make_summary_box([
            'Earth’s axis makes an angle of 66.5° with its orbital plane.',
            'Seasons are caused by the revolution of the Earth combined with the tilt of its axis.'
        ])
    ],
    """# Seasons & Solstices Calendar
solstices_calendar = [
    ("21 March", "Spring Equinox", "Sun directly over Equator; Day = Night = 12h worldwide"),
    ("21 June", "Summer Solstice", "Sun over Tropic of Cancer; Longest day in North"),
    ("23 September", "Autumn Equinox", "Sun directly over Equator; Day = Night = 12h worldwide"),
    ("22 December", "Winter Solstice", "Sun over Tropic of Capricorn; Longest night in North, summer in Australia")
]

for date, event, note in solstices_calendar:
    print(f"[{date:<12}] {event:<16} : {note}")
""",
    "On which date does the Summer Solstice occur, bringing the longest day to the Northern Hemisphere?",
    "21 June",
    "22 December",
    "A",
    "Correct! On 21 June, the Northern Hemisphere is tilted towards the Sun, resulting in the longest day of the year.",
    "Incorrect. 22 December is the Winter Solstice in the North."
)
''')

        # 4. Maps and Directions
        f.write(r'''
add_c6(
    'c6_ss_04', 'social', 'Geography 04', 'Maps and Directions', 'मानचित्र', 'fess204', 'Pages 27 – 36', 6,
    'The 3 components of maps: Distance (Scale: small vs large), Direction (4 Cardinal Points + Intermediate), and Symbols (Conventional international signs).',
    'Map ke 3 main parts: Distance (Scale), Direction (North arrow), aur Symbols (blue = paani, brown = pahad, green = maidan). Sketch rough drawing hoti hai aur Plan kamre ka naksha.',
    'मानचित्र: तीन घटक - दूरी (पैमाना Scale), दिशा (प्रधान दिग्बिंदु Cardinal Points: उत्तर, दक्षिण, पूर्व, पश्चिम), तथा प्रतीक (Conventional Symbols)। मानचित्र के प्रकार: भौतिक (Physical), राजनीतिक (Political), तथा थीमेटिक (Thematic)। रेखाचित्र (Sketch) और खाका (Plan)।',
    'Types of maps (physical, political, thematic), components of maps (distance, scale: small scale vs large scale maps, direction: cardinal and intermediate directions, compass, symbols, conventional symbols, sketch, plan).',
    'ch04_maps_and_directions.html', ['Cartography', 'Map Scale', 'Cardinal Directions', 'Symbols', 'Pyodide'], 90,
    [{'page_num': '27'}, {'page_num': '31'}, {'page_num': '35'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🗺️ The Mapmaker's Shrinking Glass</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How 500 Kilometers Fits into 5 Centimeters</h3><p>You cannot carry a 500-kilometer giant sheet of paper. A mapmaker reduces an entire state onto a paper sheet using a <strong>Scale</strong>. If the scale says \(1\\text{ cm} = 100\\text{ km}\), then two cities 500 km apart are drawn exactly 5 cm apart! Scale is the magic mathematical contract between reality and paper!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🗺️ Cardinal Directions Aur Compass</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Kagaz Par Hamesha Upar North Hota Hai!</h3><p>Har map ke top-right corner mein ek arrow bana hota hai jisme 'N' likha hota hai: iska matlab upar <strong>North (Uttar)</strong> hai, neeche South, right mein East aur left mein West (ye 4 <strong>Cardinal Points</strong> hain). Beech ke intermediate directions: North-East (NE), South-East (SE), South-West (SW), North-West (NW)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🗺️ रूढ़ प्रतीक (Conventional Symbols)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अंतरराष्ट्रीय भाषा</h3><p>पूरे विश्व के मानचित्रों में समान रंगों का उपयोग होता है: <strong>नीला</strong> जल के लिए, <strong>भूरा</strong> पर्वतों के लिए, <strong>पीला</strong> पठारों के लिए, तथा <strong>हरा</strong> मैदानों एवं वनस्पतियों के लिए प्रयुक्त होता है।</p></div>""",
    [
        make_page_marker('29', '4.2 Components of Maps: Distance, Direction, Symbols'),
        make_theorem_box('Cartographic Essentials:', '• <strong>Physical Map:</strong> Shows natural features (mountains, plateaus, rivers).<br>• <strong>Political Map:</strong> Shows countries, states, cities with administrative boundaries.<br>• <strong>Thematic Map:</strong> Focuses on specific themes (rainfall, road networks, industries).<br>• <strong>Small Scale Map:</strong> Shows large areas with small detail (World atlas: 1 cm = 500 km).<br>• <strong>Large Scale Map:</strong> Shows small area with high detail (Village guide map: 1 cm = 50 m).<br>• <strong>Plan:</strong> Drawing of a small area on a very large scale (layout of a bedroom/house).'),
        make_summary_box([
            'A sketch is a drawing mainly based on memory and spot observation, not to scale.',
            'Compass magnetic needle always points towards North-South direction.'
        ])
    ],
    """# Map Scale Distance Converter
# Map scale: 1 cm on paper = 50 km on ground
map_scale_km_per_cm = 50.0

measured_distances_cm = [1.2, 3.5, 7.8, 12.0]
print(f"Map Scale: 1 cm = {map_scale_km_per_cm} km")
for d_cm in measured_distances_cm:
    ground_dist_km = d_cm * map_scale_km_per_cm
    print(f"  Map measurement: {d_cm:>4.1f} cm -> Actual Ground Distance: {ground_dist_km:>6.1f} km")
""",
    "What are the four major primary directions—North, South, East, and West—collectively known as?",
    "Cardinal points",
    "Intermediate points",
    "A",
    "Correct! The four main directions N, S, E, and W are called cardinal points.",
    "Incorrect. NE, NW, SE, SW are intermediate directions; N, S, E, W are cardinal points."
)
''')

        # 5. Our Country: India
        f.write(r'''
add_c6(
    'c6_ss_05', 'social', 'Geography 06', 'Our Country: India', 'हमारा देश: भारत', 'fess206', 'Pages 47 – 56', 6,
    'India’s subcontinent geography: 3.28 million sq km peninsula bounded by Himalayas, Arabian Sea, Bay of Bengal, and Indian Ocean, with 28 States and 8 UTs.',
    'Bharat ke uttar mein Himalaya, pashchim mein Arabian Sea, poorva mein Bay of Bengal aur dakshin mein Indian Ocean hai. 28 States aur 8 Union Territories hain.',
    'हमारा देश: भारत। भौगोलिक विस्तार (32.8 लाख वर्ग किमी)। राजनीतिक एवं प्रशासनिक प्रभाग (28 राज्य एवं 8 केंद्रशासित प्रदेश)। भौतिक प्रभाग: हिमालय (हिमाद्रि, हिमाचल, शिवालिक), उत्तरी मैदान, प्रायद्वीपीय पठार (नर्मदा एवं तापी पश्चिम वाहिनी नदियाँ), तटीय मैदान तथा द्वीप समूह (अंडमान-निकोबार एवं लक्षद्वीप)।',
    'Locational setting, India’s neighbours, political and administrative divisions, physical divisions (Himalayas, northern Indian plains, great Indian desert, peninsular plateau, coastal plains, islands).',
    'ch06_our_country_india.html', ['India Geography', 'Himalayas', 'Peninsula', 'Islands', 'Pyodide'], 90,
    [{'page_num': '47'}, {'page_num': '51'}, {'page_num': '55'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🇮🇳 The Peninsular Crown of South Asia</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Water on Three Sides: The Meaning of 'Peninsula'</h3><p>Look at the map of southern India. It tapers like a diamond into the sea. Land surrounded by water on <strong>three sides</strong> is called a <strong>Peninsula</strong>! To the west surges the Arabian Sea, to the east glitters the Bay of Bengal, and to the south rolls the mighty Indian Ocean—the only ocean in the entire world named after a nation!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🇮🇳 Narmada Aur Tapi: Ulti Behne Wali Nadiyaan!</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Arabian Sea Mein Girne Wali Nadiyaan</h3><p>Bharat ki zyadatar nadiyaan (Mahanadi, Godavari, Krishna, Kaveri) East ki taraf behkar Bay of Bengal mein girti hain. Par <strong>Narmada aur Tapi</strong> do aisi nadiyaan hain jo rift valley se hokar West (pashchim) ki taraf behti hain aur <strong>Arabian Sea</strong> mein girti hain!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🇮🇳 प्रवाल द्वीप (Coral Islands)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">लक्षद्वीप की उत्पत्ति</h3><p>अरब सागर में स्थित <strong>लक्षद्वीप (Lakshadweep)</strong> प्रवाल द्वीप (Coral Islands) हैं। प्रवाल (Corals) छोटे समुद्री जंतुओं (Polyps) के कंकाल होते हैं जिनके ऊपर कठोर चूने के कंकाल जमा होकर द्वीप बनाते हैं।</p></div>""",
    [
        make_page_marker('49', '6.2 Physical Divisions of India'),
        make_theorem_box('Geographic Landscape Features:', '• <strong>Peninsula:</strong> Piece of land that is surrounded by water on three sides.<br>• <strong>Himalayan Ranges:</strong> Himadri (Great Himalayas - highest peaks), Himachal (Middle Himalayas), Shiwalik (Southernmost range).<br>• <strong>Peninsular Plateau:</strong> Triangular shape; ancient landmass rich in minerals (coal and iron ore).<br>• <strong>West Flowing Rivers:</strong> Narmada and Tapi drain into the Arabian Sea.<br>• <strong>Islands:</strong> Lakshadweep (coral origin in Arabian Sea); Andaman and Nicobar (Bay of Bengal).'),
        make_summary_box([
            'India has an area of about 3.28 million square kilometres.',
            'The north-south extent from Kashmir to Kanyakumari is about 3,200 km; east-west from Arunachal to Kuchchh is 2,900 km.'
        ])
    ],
    """# India Physical Divisions and States
india_stats = {
    "Total Area": "3.28 million sq km (7th largest in the world)",
    "North-South Distance": "3,200 km (Kashmir to Kanyakumari)",
    "East-West Distance": "2,900 km (Arunachal to Kuchchh)",
    "Political Setup": "28 States and 8 Union Territories",
    "Capital": "New Delhi"
}

print("Geographical Profile of India:")
for k, v in india_stats.items():
    print(f"  {k:<22} : {v}")
""",
    "Which two major Indian rivers flow westward through rift valleys and drain into the Arabian Sea?",
    "Narmada and Tapi",
    "Godavari and Krishna",
    "A",
    "Correct! Narmada and Tapi are west-flowing rivers that drain into the Arabian Sea.",
    "Incorrect. Godavari and Krishna flow eastwards into the Bay of Bengal."
)
''')

        # 6. What, Where, How and When?
        f.write(r'''
add_c6(
    'c6_ss_06', 'social', 'History 01', 'What, Where, How and When?', 'क्या, कब, कहाँ और कैसे?', 'fess101', 'Pages 1 – 12', 10,
    'Traces along the Narmada, Sulaiman, and Kirthar hills! Manuscripts written on palm leaves, inscriptions carved in stone, and deciphering archaeology.',
    'Itihas ke suraag: Pandulipi (Manuscripts) taad-patra (palm leaves) par haath se likhi jaati thi. Abhilekh (Inscriptions) pathar ya metal par khode jaate the.',
    'क्या, कब, कहाँ और कैसे? अतीत का अध्ययन। नर्मदा तट पर आखेटक एवं संग्राहक। सुलेमान एवं किर्थर पहाड़ियाँ (8000 वर्ष पूर्व गेहूँ-जौ की खेती)। पांडुलिपि (Manuscripts: ताड़पत्रों एवं भोजपत्रों पर हस्तलिखित) तथा अभिलेख (Inscriptions: कठोर पत्थर व धातु पर उत्कीर्ण)। तिथियों का अर्थ (ईसा पूर्व BC तथा ईसवी AD)।',
    'What can we know about the past, where did people live, names of the land, finding out about the past (manuscripts, inscriptions, archaeology), one past or many, what do dates mean.',
    'ch01_what_where_how_when.html', ['Archaeology', 'Manuscripts', 'Inscriptions', 'Narmada River', 'Pyodide'], 90,
    [{'page_num': '1'}, {'page_num': '5'}, {'page_num': '9'}],
    """<div class="story-narrative-card"><div class="story-character-badge">📜 The Birch Bark Leaves of Kashmir</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How 2,000-Year-Old Hand-Written Books Survived</h3><p>Centuries before printing presses or paper factories existed, ancient Indian scholars wrote with reed pens on dried leaves of palm trees, or on the thin bark of Himalayan birch trees (<strong>Bhojpatra</strong>). These hand-written books are called <strong>Manuscripts</strong> (from Latin <em>manu</em> = hand). Many were eaten by insects, but thousands survived preserved in sacred temple and monastery libraries!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📜 Pandulipi Aur Abhilekh Ka Farak</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Pathar Par Khuda Hua Itihas</h3><p>• <strong>Pandulipi (Manuscript):</strong> Taad ke patte par haath se likhi hui kitaab jo waqt ke sath nasht ho sakti hai.<br>• <strong>Abhilekh (Inscription):</strong> Raja ke aadesh jo kathor pathar ya taambe ki plate par chheni-hathode se khode gaye the taaki wo hazaron saal tak mitaaye na ja sakein!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">📜 ईसा पूर्व (BC) और ईसवी (AD) का अर्थ</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">कैलेंडर का पैमाना</h3><p>तिथियों की गणना ईसा मसीह के जन्म से की जाती है। ईसा के जन्म से पहले की सभी तिथियाँ <strong>ईसा पूर्व (BC - Before Christ या BCE)</strong> कहलाती हैं और उल्टी गिनी जाती हैं (जैसे 500 BC, 2000 BC)। ईसा के जन्म के बाद की तिथियाँ <strong>AD (Anno Domini या CE)</strong> कहलाती हैं।</p></div>""",
    [
        make_page_marker('4', '1.2 Sources of History: Manuscripts, Inscriptions, Archaeology'),
        make_theorem_box('Historical Sources Matrix:', '• <strong>Manuscripts:</strong> Books written by hand (Latin <em>manu</em> = hand) on palm leaves or birch bark (Bhurja); preserved in temples and monasteries.<br>• <strong>Inscriptions:</strong> Writings engraved on relatively hard surfaces such as stone or metal; preserved orders of kings.<br>• <strong>Archaeology:</strong> Study of remains of buildings, paintings, sculpture, tools, weapons, coins excavated from earth.<br>• <strong>Name \'India\':</strong> Derived from river Indus (called <em>Sindhu</em> in Sanskrit); Greeks called it <em>Indos</em>.'),
        make_summary_box([
            'People lived along the banks of river Narmada for several hundred thousand years as skilled gatherers.',
            'Wheat and barley were first grown about 8,000 years ago in Sulaiman and Kirthar hills.'
        ])
    ],
    """# Historical Date Timeline Visualizer
years_ago = {
    "Gatherers on Narmada banks": "100,000+ years ago",
    "Farming begins in Sulaiman/Kirthar": "8,000 years ago (~6000 BCE)",
    "First cities on Indus (Harappa)": "4,700 years ago (~2700 BCE)",
    "Cities on Ganga (Magadha kingdom)": "2,500 years ago (~500 BCE)",
    "Modern Era (Today)": "2026 CE"
}

for event, date in years_ago.items():
    print(f"{event:<36} : {date}")
""",
    "What are historical records engraved on hard surfaces like stone or metal plates called?",
    "Inscriptions",
    "Manuscripts",
    "A",
    "Correct! Inscriptions are writings engraved on durable hard materials such as stone or metal.",
    "Incorrect. Manuscripts were written by hand on soft palm leaves or birch bark."
)
''')

        # 7. From Hunting-Gathering to Growing Food
        f.write(r'''
add_c6(
    'c6_ss_07', 'social', 'History 02', 'From Hunting-Gathering to Growing Food', 'आरंभिक मानव की खोज में', 'fess102', 'Pages 13 – 28', 10,
    'Palaeolithic hunter-gatherers, Bhimbetka cave paintings, discovering fire at Kurnool, Neolithic settlement at Mehrgarh, and pit-houses at Burzahom.',
    'Bhimbetka (MP) ki gufaon mein 10,000 saal purani paintings mili hain. Kurnool mein raakh (ash) ke nishan mile jo aag ki khoj prove karte hain. Mehrgarh mein pehle ghar bane.',
    'आरंभिक मानव: पुरापाषाण (Palaeolithic), मध्यपाषाण (Mesolithic), तथा नवपाषाण (Neolithic) काल। भीमबेटका की शैल चित्रकला (मध्य प्रदेश)। कुरनूल की गुफाओं में राख के अवशेष (अग्नि की खोज)। मेहरगढ़ (गेहूँ-जौ की खेती और भेड़बकरी पालन के प्राचीनतम साक्ष्य)। बुर्जहोम (गर्त-वास Pit-houses)। पहिए का आविष्कार।',
    'The earliest people, how do we know about these people, choosing a place to live in, finding out about fire, a changing environment, the beginning of farming and herding, a new way of life, '
    'storing animals, finding out about the first farmers and herders, towards a settled life (Burzahom, Mehrgarh).',
    'ch02_hunting_to_farming.html', ['Stone Age', 'Bhimbetka Cave Art', 'Mehrgarh', 'Neolithic', 'Pyodide'], 90,
    [{'page_num': '13'}, {'page_num': '18'}, {'page_num': '24'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🎨 The Artists of Bhimbetka Caves</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Stone Age Masterpieces in the Heart of Madhya Pradesh</h3><p>High above the Narmada river valley in Madhya Pradesh rise the sandstone cliffs of <strong>Bhimbetka</strong>. Inside these natural rock shelters, early humans lived during thunderous rainstorms. On the high ceilings, they painted running deer, charging boars, and hunters with spears using red hematite stone and plant sap! The vivid colors still glow fresh after 10,000 years!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🎨 Mehrgarh: Pehla Kisaan Aur Pehla Gaon</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Bolan Pass Ke Paas Basawat</h3><p>Bolan Pass (modern Pakistan) ke paas sthit <strong>Mehrgarh</strong> wo pehli jagah hai jahan lagbhag 8,000 saal pehle mahilaon aur purushon ne gehun aur jau ugana aur bhed-bakri palna seekha. Yahan chaukore ghar mile hain aur kabar mein mritak ke sath bakri dafnayi gayi thi!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🎨 बुर्जहोम के गर्त-वास (Pit-houses)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">कश्मीर की कड़ाके की ठंड से सुरक्षा</h3><p>कश्मीर के <strong>बुर्जहोम</strong> में नवपाषाण युग के लोग जमीन के नीचे गड्ढा खोदकर घर बनाते थे जिन्हें <strong>गर्त-वास (Pit-houses)</strong> कहते हैं। इनमें उतरने के लिए सीढ़ियाँ होती थीं जो ठंड के मौसम में उन्हें सुरक्षित आश्रय प्रदान करती थीं।</p></div>""",
    [
        make_page_marker('16', '2.2 Stone Age Divisions & Archaeological Sites'),
        make_theorem_box('Stone Age Epochs:', '• <strong>Palaeolithic (Old Stone Age):</strong> 2 million to 12,000 years ago; covers 99% of human history; crude flaked pebble tools.<br>• <strong>Mesolithic (Middle Stone Age):</strong> 12,000 to 10,000 years ago; warming climate; tiny stone tools called <strong>Microliths</strong>.<br>• <strong>Neolithic (New Stone Age):</strong> From 10,000 years ago; polished stone tools with sharp cutting edges; mortars and pestles for grinding grain.<br>• <strong>Kurnool Caves (Andhra Pradesh):</strong> Traces of ash found, proving early humans used fire for light, roasting meat, and scaring wild beasts.'),
        make_summary_box([
            'Domestication was a gradual process that began about 12,000 years ago.',
            'Pottery was invented to store grains, milk, and cook rice, wheat and lentils.'
        ])
    ],
    """# Stone Age Chronological Framework
epochs = [
    ("Palaeolithic (Old Stone Age)", "2 Million - 12,000 BCE", "Hunter-gatherers, Bhimbetka cave art, discovery of fire"),
    ("Mesolithic (Middle Stone)", "12,000 - 10,000 BCE", "Microlith blades, warming grasslands, herding beginnings"),
    ("Neolithic (New Stone Age)", "10,000 - 4,000 BCE", "Polished tools, pottery, agriculture at Mehrgarh, pit-houses at Burzahom")
]

for name, dates, features in epochs:
    print(f"{name:<28} [{dates:<22}] : {features}")
""",
    "At which Stone Age site in Andhra Pradesh were traces of ash discovered, proving that early humans mastered fire?",
    "Kurnool Caves",
    "Bhimbetka",
    "A",
    "Correct! Ash remains found in the Kurnool caves prove that Palaeolithic humans were familiar with fire.",
    "Incorrect. Bhimbetka is famous for cave rock paintings; Kurnool has ash traces."
)
''')

        # 8. In the Earliest Cities: Harappa
        f.write(r'''
add_c6(
    'c6_ss_08', 'social', 'History 03', 'In the Earliest Cities: Harappa', 'आरंभिक नगर: हड़प्पा', 'fess103', 'Pages 29 – 42', 10,
    '4,700-year-old urban marvels: The Great Bath of Mohenjodaro, Citadel and Lower Town, baked brick drainage networks, dockyard at Lothal, and steatite seals.',
    'Harappa sabhyata 4,700 saal purani hai. Mohenjodaro mein Great Bath mila jisme bitumen ki waterproof coating thi! Lothal mein jahaaz khade karne ka Dockyard mila.',
    'आरंभिक नगर: हड़प्पा सभ्यता (सिंधु घाटी सभ्यता 4700 वर्ष पूर्व)। नगर योजना: दुर्ग (Citadel - पश्चिमी ऊँचा भाग) तथा निचला नगर (Lower town)। मोहनजोदड़ो का महान स्नानागार (Great Bath - चारकोल और प्लास्टर की वाटरप्रूफिंग)। सुनियोजित ढकी हुई जल निकासी प्रणाली (Drainage system)। लोथल का गोदीबाड़ा (Dockyard)। हड़प्पा की मुहरें (Seals)।',
    'The story of Harappa, what was special about these cities (citadel and lower town, great bath, houses drains and streets), life in the city, new crafts in the city, search for raw materials, food for people in the cities, closer look: Harappan towns in Gujarat (Dholavira, Lothal), mystery of the end.',
    'ch03_harappan_cities.html', ['Harappa', 'Mohenjodaro', 'Great Bath', 'Lothal Dockyard', 'Pyodide'], 100,
    [{'page_num': '29'}, {'page_num': '33'}, {'page_num': '38'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🏛️ The Great Bath of Mohenjodaro</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">4,700 Years Ago: World's First Waterproof Swimming Pool</h3><p>In 1922, archaeologists uncovered the Citadel of Mohenjodaro. In the center lay a monumental rectangular pool: the <strong>Great Bath</strong>. Built of precision baked bricks lined with plaster, ancient engineers applied a thick layer of natural <strong>tar (bitumen)</strong> between the brick courses to make it completely 100% watertight! Steps led down from two sides, surrounded by changing rooms!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏛️ Harappa Ka Covered Drainage System</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">London Se Bhi Pehle Banayi Closed Naliyaan!</h3><p>Harappan shahar ki sabse hairatangez cheez unka drainage system tha. Har ghar ki naali sadak ki main naali se judi hoti thi. Saari naliyaan pakki eenton se <strong>dhaki hui (covered)</strong> thi aur beech-beech mein safai ke liye inspection holes bane the! Aisa hygiene system duniya mein kahin nahi tha!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏛️ लोथल का गोदीबाड़ा (Dockyard)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">गुजरात के भोगवा तट पर अंतरराष्ट्रीय बंदरगाह</h3><p>लोथल (गुजरात) में साबरमती की उपनदी के किनारे ईंटों का एक विशाल तालाब मिला है जो एक <strong>गोदीबाड़ा (Dockyard)</strong> था। यहाँ समुद्र और खाड़ी के रास्ते नावें और जहाज आते थे और पश्चिमी एशिया (मेसोपोटामिया) के साथ समुद्री व्यापार होता था।</p></div>""",
    [
        make_page_marker('31', '3.2 Urban Architecture & Engineering of Harappan Cities'),
        make_theorem_box('Harappan Engineering Innovations:', '• <strong>Citadel & Lower Town:</strong> West part was smaller but higher (Citadel for public rituals); East was larger but lower (Lower Town with grid houses).<br>• <strong>Standardized Interlocking Baked Bricks:</strong> Bricks had uniform 4:2:1 ratio; interlocked so strongly that walls stood for nearly 5,000 years.<br>• <strong>Covered Underground Drains:</strong> Laid out in straight lines with gentle slopes and inspection covers.<br>• <strong>Dholavira (Rann of Kuchchh):</strong> Divided into THREE fortified parts (not two); large water reservoirs carved in stone.'),
        make_summary_box([
            'Harappan seals made of steatite typically featured animals (one-horned unicorn, bull, elephant) and undeciphered script.',
            'Raw materials were imported: Copper from Rajasthan and Oman, Tin from Afghanistan, Gold from Karnataka.'
        ])
    ],
    """# Harappan City Archaeological Highlights
harappan_sites = [
    ("Mohenjodaro (Sindh, Pakistan)", "The Great Bath, Bronze Dancing Girl, Granary"),
    ("Harappa (Punjab, Pakistan)", "First discovered site (1921), grain storehouses"),
    ("Lothal (Gujarat)", "Tidal Dockyard, bead factory, fire altars"),
    ("Dholavira (Gujarat)", "Three-tier fortification, massive water reservoirs"),
    ("Kalibangan (Rajasthan)", "Ploughed agricultural field surface, fire altars")
]

print("Major Harappan Urban Sites and Discoveries:")
for site, finds in harappan_sites:
    print(f"  {site:<32} : {finds}")
""",
    "At which Harappan port city in Gujarat was an ancient brick tidal dockyard discovered for ocean trade?",
    "Lothal",
    "Kalibangan",
    "A",
    "Correct! Lothal had a massive brick basin dockyard where ships berthed to load and unload trade goods.",
    "Incorrect. Kalibangan is in Rajasthan; Lothal is the port city in Gujarat."
)
''')

        # 9. Ashoka: An Empire Without War
        f.write(r'''
add_c6(
    'c6_ss_09', 'social', 'History 07', 'Ashoka: An Empire Without War', 'अशोक: एक अनोखा सम्राट जिसने युद्ध का त्याग किया', 'fess107', 'Pages 67 – 78', 10,
    'The Mauryan Empire founded by Chandragupta with Chanakya’s Arthashastra: Ashoka’s remorse at the bloody Kalinga War led him to renounce violence and spread Dhamma.',
    'Chandragupta Maurya ne Chanakya ki madad se Mauryan Empire banaya. Kalinga war mein 1 lakh logon ki maut dekh kar Ashoka ka hriday parivartan hua aur usne Dhamma ka prachar kiya.',
    'अशोक: एक अनोखा सम्राट जिसने युद्ध का त्याग किया। मौर्य साम्राज्य (राजधानी पाटलिपुत्र, तक्षशिला, उज्जैन)। चाणक्य (कौटिल्य) और अर्थशास्त्र। कलिंग का युद्ध (261 ईसा पूर्व) और हृदय परिवर्तन। अशोक का धम्म (सहिष्णुता, अहिंसा, बड़ों का आदर)। धम्म महामात्त की नियुक्ति। ब्राह्मी लिपि और सारनाथ का सिंह शीर्ष (भारत का राष्ट्रीय प्रतीक)।',
    'A very big kingdom = an empire, ruling the empire, Ashoka a unique ruler, Ashoka’s war in Kalinga, what was Ashoka’s dhamma, Ashoka’s messages engraved on pillars and rocks.',
    'ch07_ashoka_empire.html', ['Mauryan Empire', 'Ashoka', 'Kalinga War', 'Dhamma', 'Pyodide'], 100,
    [{'page_num': '67'}, {'page_num': '71'}, {'page_num': '75'}],
    """<div class="story-narrative-card"><div class="story-character-badge">👑 The Blood of Kalinga & The Lion Pillar</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">261 BCE: The Only Emperor in History Who Renounced Victory</h3><p>In 261 BCE, Emperor Ashoka conquered the coastal kingdom of Kalinga (modern Odisha). Over 100,000 soldiers were killed, and 150,000 were driven into exile. Surveying the battlefield strewn with severed limbs, mourning widows, and dying monks, Ashoka felt sorrow piercing his soul! Alone among all conquerors in world history, <strong>Ashoka gave up war at the very peak of his triumph</strong>, adopting Buddhist <strong>Dhamma</strong> (righteousness and compassion)!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">👑 Sarnath Ka Lion Capital</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Hamaara National Emblem</h3><p>Sarnath ke stone pillar par 4 aamne-saamne baithe sheron ka symbol Ashoka ne banwaya tha. Yahi <strong>Lion Capital</strong> aaj swatantra Bharat ka <strong>National Emblem (Rashtriya Prateek)</strong> hai, aur uske base par bana 24-spoke Ashoka Chakra hamare Tirange jhande ke center mein chamakta hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">👑 अशोक का धम्म (Ashoka\'s Dhamma)</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">अहिंसा और सार्वभौमिक आदर</h3><p>अशोक के धम्म में किसी देवी-देवता की पूजा या कर्मकांड नहीं था। इसका मुख्य संदेश था: बड़ों का आदर करना, दासों और सेवकों के प्रति दयालुता, सभी प्राणियों के प्रति अहिंसा, तथा अन्य धर्मों का सम्मान करना। उन्होंने जनता को धम्म सिखाने के लिए <strong>धम्म महामात्त</strong> नामक अधिकारियों की नियुक्ति की।</p></div>""",
    [
        make_page_marker('69', '7.2 Mauryan Empire Administration & Kalinga War'),
        make_theorem_box('Mauryan Empire Facts:', '• <strong>Founder:</strong> Chandragupta Maurya (supported by Chanakya / Kautilya, author of <em>Arthashastra</em>).<br>• <strong>Capital:</strong> Pataliputra (modern Patna); other key hubs: Taxila (gateway to northwest) and Ujjain (gateway to south).<br>• <strong>Kalinga War (261 BCE):</strong> Ashoka\'s remorse led to adoption of non-violence (Ahimsa).<br>• <strong>Inscriptions:</strong> Carved on rocks and polished sandstone pillars across India, written in <strong>Prakrit language</strong> using the <strong>Brahmi script</strong>.'),
        make_summary_box([
            'Ashoka sent messengers to spread ideas about dhamma to other lands, including Syria, Egypt, Greece, and Sri Lanka.',
            'The Lion Capital at Sarnath is independent India\'s National Emblem.'
        ])
    ],
    """# Mauryan Dynasty Succession & Major Capitals
mauryan_lineage = [
    ("Chandragupta Maurya", "c. 321 - 297 BCE", "Founded empire with Chanakya; overthrew Nanda dynasty"),
    ("Bindusara", "c. 297 - 273 BCE", "Extended empire into the Deccan plateau"),
    ("Ashoka the Great", "c. 268 - 232 BCE", "Kalinga war, Dhamma edicts, Sarnath Lion Pillar")
]

for king, dates, deeds in mauryan_lineage:
    print(f"Emperor {king:<20} [{dates:<18}] : {deeds}")
""",
    "Which war fought by Emperor Ashoka caused such profound sorrow and remorse that he renounced conquest and violence forever?",
    "The Kalinga War",
    "The Battle of Panipat",
    "A",
    "Correct! The devastation of the Kalinga war (c. 261 BCE) caused Ashoka to renounce military conquest in favor of Dhamma Vijaya.",
    "Incorrect. The Battle of Panipat was in 1526; Ashoka fought the Kalinga war in 261 BCE."
)
''')

        # 10. What is Government & Panchayati Raj
        f.write(r'''
add_c6(
    'c6_ss_10', 'social', 'Civics 03', 'What is Government & Panchayati Raj', 'सरकार क्या है एवं पंचायती राज', 'fess303', 'Pages 27 – 44', 6,
    'Levels of government (National, State, Local) and grass-roots democracy: Gram Sabha of all adult villagers holds the Gram Panchayat accountable.',
    'Government 3 levels par kaam karti hai: Central (poora desh), State (jaise Bihar/Maharashtra), aur Local (Gaon/City). Gram Sabha gaon ke sabhi 18+ saal ke voters ki meeting hoti hai.',
    'सरकार क्या है एवं पंचायती राज: सरकार के तीन स्तर (राष्ट्रीय, राज्य, तथा स्थानीय स्तर)। लोकतांत्रिक सरकार के मुख्य तत्व (समानता एवं न्याय)। पंचायती राज (त्रिस्तरीय व्यवस्था): 1. ग्राम पंचायत (ग्राम सभा द्वारा निर्वाचित), 2. जनपद पंचायत / पंचायत समिति (प्रखंड स्तर), 3. जिला परिषद (जिला स्तर)। ग्राम सभा की जवाबदेही।',
    'What is a government, levels of government, laws and the government, types of government (democratic vs monarchy), women’s suffrage movement, Panchayati raj (Gram Sabha, Gram Panchayat, three levels of panchayats).',
    'ch03_government_panchayati_raj.html', ['Local Government', 'Gram Sabha', 'Panchayati Raj', 'Democracy', 'Pyodide'], 100,
    [{'page_num': '27'}, {'page_num': '35'}, {'page_num': '41'}],
    """<div class="story-narrative-card"><div class="story-character-badge">🏛️ The Village Meeting Under the Banyan Tree</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Purest Form of Direct Democracy: Gram Sabha</h3><p>Under the shade of a sprawling village banyan tree, every adult resident aged 18 and above gathers together. This is the <strong>Gram Sabha</strong>. The elected Sarpanch and Ward Panchs sit before them to present the annual budget and explain why the village handpump broke down. A villager stands up and objects to an ineligible name on the BPL (Below Poverty Line) grain list. This is grass-roots democracy: leaders facing voters face-to-face!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏛️ Panchayati Raj Ke 3 Levels</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Gaon Se Lekar Zila Tak Ka Structure</h3><p>• <strong>1. Gram Panchayat (Gaon level):</strong> Sarpanch aur Panch gaon ki sadak, paani aur safai dekhte hain.<br>• <strong>2. Panchayat Samiti / Block (Tehsil level):</strong> Kai Gram Panchayats milkar banti hain.<br>• <strong>3. Zila Parishad (District level):</strong> Poore district ki vikas yojanaon aur funds ka hisab rakhti hai!</p></div>""",
    """<div class="story-narrative-card"><div class="story-character-badge">🏛️ ग्राम सभा और ग्राम पंचायत का संबंध</div><h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">ग्राम सभा का नियंत्रण</h3><p>ग्राम सभा ग्राम पंचायत को मनमाने ढंग से काम करने से रोकती है। यह धन के दुरुपयोग या किसी विशेष व्यक्ति का पक्ष लेने पर नजर रखती है। यह निर्वाचित प्रतिनिधियों को उत्तरदायी (Accountable) बनाती है।</p></div>""",
    [
        make_page_marker('36', '3.2 Panchayati Raj: The Three-Tier System'),
        make_theorem_box('Panchayati Raj Three-Tier Hierarchy:', '• <strong>Tier 1 (Village Level):</strong> <strong>Gram Panchayat</strong> (headed by elected Sarpanch; accountable to the Gram Sabha).<br>• <strong>Tier 2 (Block Level):</strong> <strong>Janpad Panchayat / Panchayat Samiti</strong> (coordinates multiple Gram Panchayats).<br>• <strong>Tier 3 (District Level):</strong> <strong>Zila Parishad</strong> (creates development plans for the entire district and distributes state funds).<br>• <strong>Gram Sabha:</strong> Meeting of all adults (aged 18+) living in the area covered by a Panchayat.'),
        make_summary_box([
            'Panchayat Secretary is appointed by the government (not elected) to keep records and call meetings.',
            'Women’s suffrage movement won voting rights for women in the UK (1928) and USA (1920).'
        ])
    ],
    """# Three-Tier Panchayati Raj Architecture
tiers = [
    ("Tier 1: Village Level", "Gram Panchayat", "Elected Sarpanch & Ward Panchs (Direct local governance)"),
    ("Tier 2: Block Level", "Panchayat Samiti", "Cluster of Gram Panchayats under a Block Development Officer"),
    ("Tier 3: District Level", "Zila Parishad", "District administration, planning, and resource allocation")
]

print("Three-Tier Architecture of Indian Panchayati Raj:")
for lvl, body, role in tiers:
    print(f"  {lvl:<24} : {body:<18} -> {role}")
""",
    "Who is a member of the Gram Sabha in a village under the Panchayati Raj system?",
    "Every adult resident aged 18 years and above who has the right to vote",
    "Only large landowners and village elders",
    "A",
    "Correct! Anyone who is 18 years old or more and has the right to vote is a member of the Gram Sabha.",
    "Incorrect. Gram Sabha is universal: every adult resident aged 18+ is an equal member."
)
''')

        f.write('''
print(f"Class 6 complete data successfully generated with {len(C6_DATA)} chapters.")
''')

    print(f"Generator created {OUT_FILE}")

if __name__ == '__main__':
    build_c6()
