#!/usr/bin/env python3
"""
Build Chapter Enricher
Generates scripts/curriculum/chapter_enricher.py with rich, authentic pedagogical content
for all NCERT topics across Classes 6-10:
- Authentic Solved NCERT Examples with step-by-step calculations and proofs
- Expandable NCERT Exercise Accordions with full solutions
- 3-Step Problem Solving Master Recipes
- Common Exam Traps & Misconceptions Warnings
- Real-World Daily Life Connections (cricket, cooking, smartphones, bicycles)
- Relatable Jokes and Humor in English, Hinglish, and Hindi
- Sequential Next/Previous Chapter Linking
"""

import os

ENRICHER_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'curriculum', 'chapter_enricher.py')

ENRICHER_CODE = r'''#!/usr/bin/env python3
"""
NCERT Gyata Chapter Enrichment Engine
Dynamically enriches all 171 curriculum chapters with authentic:
1. 3-Step Master Problem Solving Recipes (.ncert-recipe-box)
2. Common Exam Traps & Misconceptions (.ncert-pitfall-box)
3. Solved NCERT Textbook Examples (.ncert-example-card)
4. Expandable NCERT Exercise Accordions (<details class="ncert-exercise-accordion">)
5. Real-World Daily Life Connections (.ncert-realworld-box)
6. Engaging Humor & Jokes in English, Hinglish, and Hindi (.joke-callout-box)
7. Previous & Next Sequential Navigation Buttons
"""

import sys
import os
import re

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from curriculum_data_builder import (
    make_recipe_box, make_pitfall_box, make_realworld_box,
    make_example_card, make_exercise_accordion
)

# Pedagogical Clusters Knowledge Base
CLUSTERS = {
    # =========================================================================
    # MATHEMATICS
    # =========================================================================
    'MATH_NUMBER_SYSTEMS': {
        'realworld': (
            'Digital Data, Bank Accounts & Precision Measurement',
            'From the binary bits in your smartphone to the exact balance in a bank account, number systems are the foundation of all computation! Rational numbers handle everyday transactions, while irrational numbers like \(\pi\) and \(\sqrt{2}\) are essential for GPS navigation and circular engineering.'
        ),
        'recipe': (
            'Mastering Real & Rational Number Calculations',
            [
                ('Step 1: Classify the Numbers', 'Identify whether each number is natural, whole, integer, rational (terminating or repeating), or irrational (non-terminating, non-repeating).'),
                ('Step 2: Choose the Canonical Representation', 'For rationals, express in simplest fraction form \(p/q\) (\(q \\ne 0\)). For radicals in denominators, multiply numerator and denominator by the conjugate to rationalise.'),
                ('Step 3: Execute & Sanity Check', 'Check decimal expansion or factor cancellation. Verify that your final value maintains the original magnitude without rounding prematurely!')
            ]
        ),
        'pitfall': (
            'Assuming All Decimals are Rational & π Misconception',
            'Thinking that any decimal is rational, or believing that \(\pi = 22/7\) is an exact fraction and therefore rational.',
            '\(22/7\) is merely a rough historical approximation! True \(\pi = 3.14159265...\) is non-terminating and non-repeating, making it 100% IRRATIONAL. Only decimals that end or repeat indefinitely are rational.',
            'If you see square roots of non-perfect squares (\(\sqrt{2}, \sqrt{3}, \sqrt{5}\)) or \(\pi\), classify them as irrational immediately.'
        ),
        'examples': [
            (
                'NCERT Solved Example: Expressing Repeating Decimals as p/q',
                'Show that \(0.2353535... = 0.2\\overline{35}\) can be expressed in the form \(p/q\), where \(p\) and \(q\) are integers and \(q \\ne 0\).',
                'Let \(x = 0.2353535...\\) (Equation 1)<br>'
                'Multiply Equation 1 by 10 to shift non-repeating digit past decimal:<br>'
                '\\(10x = 2.353535...\\) (Equation 2)<br>'
                'Multiply Equation 2 by 100 (since 2 digits repeat):<br>'
                '\\(1000x = 235.353535...\\) (Equation 3)<br>'
                'Subtract Equation 2 from Equation 3:<br>'
                '\\(1000x - 10x = 235.353535... - 2.353535...\\)<br>'
                '\\(990x = 233 \\implies x = \\frac{233}{990}\\). Done!'
            ),
            (
                'NCERT Solved Example: Rationalising the Denominator',
                'Rationalise the denominator of \(\\frac{1}{7 + 3\\sqrt{2}}\).',
                'Multiply both numerator and denominator by the conjugate \((7 - 3\\sqrt{2})\):<br>'
                '\\(\\frac{1}{7 + 3\\sqrt{2}} \\times \\frac{7 - 3\\sqrt{2}}{7 - 3\\sqrt{2}} = \\frac{7 - 3\\sqrt{2}}{7^2 - (3\\sqrt{2})^2}\\)<br>'
                'Compute denominator: \\(7^2 = 49\\), and \\((3\\sqrt{2})^2 = 9 \\times 2 = 18\\).<br>'
                'Denominator \\(= 49 - 18 = 31\\).<br>'
                'Final Answer: \\(\\mathbf{\\frac{7 - 3\\sqrt{2}}{31}}\\).'
            )
        ],
        'exercises': [
            (
                'Exercise Problem: Find five rational numbers between 3/5 and 4/5.',
                'NCERT Standard Exercise',
                'To find 5 rational numbers, multiply numerator and denominator of both by \\(5 + 1 = 6\\):<br>'
                '\\(\\frac{3}{5} = \\frac{3 \\times 6}{5 \\times 6} = \\frac{18}{30}\\)<br>'
                '\\(\\frac{4}{5} = \\frac{4 \\times 6}{5 \\times 6} = \\frac{24}{30}\\)<br>'
                'The five rational numbers are: \\(\\frac{19}{30}, \\frac{20}{30}, \\frac{21}{30}, \\frac{22}{30}, \\frac{23}{30}\\).'
            )
        ],
        'joke_en': '<div class="joke-callout-box"><strong>😂 Math Humor:</strong> Why was the number \(\\sqrt{2}\) thrown into the sea by ancient Pythagoreans? Because he was being completely <em>irrational</em> and refused to fit into a neat fraction!</div>',
        'joke_hinglish': '<div class="joke-callout-box"><strong>😂 Desi Masti:</strong> \(\\sqrt{2}\) aur \(\\pi\) ko kabhi party mein mat bulana! Ye log kabhi rukte hi nahi (non-terminating) aur hamesha nayi nayi baatein karte hain bina repeat kiye (non-repeating)!</div>',
        'joke_hi': '<div class="joke-callout-box"><strong>😂 गणितीय विनोद:</strong> \(\\sqrt{2}\) हमेशा कहता है—"मैं किसी के अनुपात (p/q) में बंधने वाला नहीं हूँ, मैं स्वतंत्र और अपरिमेय (Irrational) हूँ!"</div>'
    },

    'MATH_ALGEBRA_EQUATIONS': {
        'realworld': (
            'Budgeting, Cricket Run Rates & Business Profit Margins',
            'Whenever you calculate how many runs India needs in the remaining 10 overs (\(10x + \\text{current} = \\text{target}\)) or calculate how many tickets to sell to break even, you are using linear algebra! Variables \(x\) and \(y\) are just placeholders for unknowns waiting to be discovered.'
        ),
        'recipe': (
            '3-Step Linear Equation Solver',
            [
                ('Step 1: Isolate Variable Terms', 'Transpose all variable terms (\(x\)) to one side of the equation and all constant numbers to the other side. Remember: crossing the \'=\' sign reverses the sign!'),
                ('Step 2: Combine Like Terms', 'Add or subtract terms so the equation reduces to the standard form \(ax = b\) or \(ax + by = c\).'),
                ('Step 3: Solve and Verify', 'Divide by coefficient \(a\): \(x = b/a\). Substitute \(x\) back into the original equation to verify that LHS equals RHS!')
            ]
        ),
        'pitfall': (
            'Sign Errors on Transposition & Distributive Property',
            'Forgetting to change signs when moving terms across the \'=\' sign, e.g., writing \(2x - 5 = 11 \\implies 2x = 11 - 5\). Also forgetting to multiply ALL terms inside parentheses: \(-3(x - 4) = -3x - 12\) (WRONG!).',
            'Crossing \'=\' inverts operation: \(-5\) becomes \(+5\). And \(-3(x - 4) = -3x + 12\) (negative times negative is POSITIVE!).',
            'Always put brackets when substituting negative numbers, and check your answer in LHS.'
        ),
        'examples': [
            (
                'NCERT Solved Example: Solving Linear Equations (Class 8/9/10)',
                'Solve for \(x\): \(\\frac{x + 1}{2x + 3} = \\frac{3}{8}\).',
                'Cross-multiply both sides:<br>'
                '\\(8(x + 1) = 3(2x + 3)\\)<br>'
                'Expand brackets:<br>'
                '\\(8x + 8 = 6x + 9\\)<br>'
                'Transpose variable terms to LHS and constants to RHS:<br>'
                '\\(8x - 6x = 9 - 8 \\implies 2x = 1 \\implies x = \\frac{1}{2}\\).<br>'
                'Verification: LHS \\(= \\frac{0.5 + 1}{2(0.5) + 3} = \\frac{1.5}{4} = \\frac{3}{8} =\\) RHS. Verified!'
            ),
            (
                'NCERT Solved Example: Elimination Method (Two Variables)',
                'Solve the pair of equations: \\(2x + 3y = 8\\) and \\(4x + 6y = 7\\).',
                'Multiply Equation 1 by 2 to equate coefficients of \(x\):<br>'
                '\\(2(2x + 3y) = 2(8) \\implies 4x + 6y = 16\\)<br>'
                'Subtract Equation 2 from this:<br>'
                '\\((4x + 6y) - (4x + 6y) = 16 - 7 \\implies 0 = 9\\), which is FALSE!<br>'
                'Conclusion: The lines are parallel (\\(a_1/a_2 = b_1/b_2 \\ne c_1/c_2\\)). Hence, there is <strong>NO SOLUTION</strong> (Inconsistent system).'
            )
        ],
        'exercises': [
            (
                'Exercise Problem: The sum of digits of a two-digit number is 9. When digits are reversed, the new number exceeds the original by 27. Find the number.',
                'NCERT Standard Word Problem',
                'Let tens digit be \(x\) and units digit be \(y\).<br>'
                'Original number \\(= 10x + y\\). Digits sum: \\(x + y = 9\\) (Eq 1).<br>'
                'Reversed number \\(= 10y + x\\).<br>'
                'Given: \\((10y + x) - (10x + y) = 27 \\implies 9y - 9x = 27 \\implies y - x = 3\\) (Eq 2).<br>'
                'Add Eq 1 and Eq 2: \\(2y = 12 \\implies y = 6\\).<br>'
                'Substitute: \\(x = 9 - 6 = 3\\).<br>'
                'Original number is <strong>36</strong>. (Check: \\(63 - 36 = 27\\)).'
            )
        ],
        'joke_en': '<div class="joke-callout-box"><strong>😂 Algebra Joke:</strong> Dear Algebra, please stop asking us to find your \(x\). She is never coming back, and we don\'t know \(y\) either!</div>',
        'joke_hinglish': '<div class="joke-callout-box"><strong>😂 Desi Masti:</strong> Algebra ka simple funda: Jo number left side ro raha hota hai, wo \'=\' cross karte hi right side jaake hasne lagta hai (sign change ho jata hai)!</div>',
        'joke_hi': '<div class="joke-callout-box"><strong>😂 मजेदार नियम:</strong> जब भी कोई संख्या बराबर चिन्ह (=) पार करती है, उसका स्वभाव बदल जाता है: धन (+) ऋण (-) बन जाता है और गुणा (×) भाग (÷)!</div>'
    },

    'MATH_GEOMETRY': {
        'realworld': (
            'Architecture, Bridges, Gaming 3D Meshes & Navigation',
            'Triangles are the only rigid geometric polygon—that is why railway bridges, crane towers, and bicycle frames are made of triangles, not rectangles! Game engines like Unreal and Unity render every 3D monster using millions of tiny triangles.'
        ),
        'recipe': (
            '3-Step Geometric Proof Strategy',
            [
                ('Step 1: Draw the Figure & Mark Givens', 'Always draw a clean diagram! Label all vertices, and clearly write "Given", "To Prove", and any "Construction" needed.'),
                ('Step 2: Identify the Congruence/Similarity/Angle Theorem', 'Look for parallel lines (alternate interior angles), triangle angle sum (\(180^\\circ\)), congruence criteria (SAS, SSS, ASA, RHS), or Pythagoras theorem (\(a^2 + b^2 = c^2\)).'),
                ('Step 3: Chain Statements with Reasons', 'Every single statement must have an official reason in parentheses, e.g. "(Vertically Opposite Angles)" or "(By SAS Congruence Rule)".')
            ]
        ),
        'pitfall': (
            'Confusing Congruence (Identical) with Similarity (Scalable)',
            'Thinking that AAA proves triangle congruence, or assuming all equal-area figures must be congruent.',
            'AAA only proves <strong>similarity</strong> (same shape, like a photo zoom), NOT congruence (same size). For congruence, at least one side MUST be explicitly matched (SAS, ASA, AAS, SSS, RHS).',
            'Never assume lines are parallel or angles are \(90^\\circ\) unless explicitly given or proven from theorems.'
        ),
        'examples': [
            (
                'NCERT Solved Example: Basic Proportionality Theorem Application',
                'In \(\\triangle ABC\), \(DE \\parallel BC\) intersecting \(AB\) at \(D\) and \(AC\) at \(E\). If \(AD = 1.5\\text{ cm}\), \(DB = 3\\text{ cm}\), and \(AE = 1\\text{ cm}\), find \(EC\).',
                'By Thales Theorem (Basic Proportionality Theorem):<br>'
                '\\(\\frac{AD}{DB} = \\frac{AE}{EC}\\)<br>'
                'Substitute the given values:<br>'
                '\\(\\frac{1.5}{3} = \\frac{1}{EC} \\implies \\frac{1}{2} = \\frac{1}{EC}\\)<br>'
                'Cross-multiply: \\(EC = 2\\text{ cm}\\). Done!'
            ),
            (
                'NCERT Solved Example: Circle Tangent Lengths',
                'Prove that the lengths of tangents drawn from an external point to a circle are equal.',
                'Given: Circle with centre \(O\), external point \(P\), tangents \(PQ\) and \(PR\).<br>'
                'To Prove: \(PQ = PR\).<br>'
                'Construction: Join \(OP\), \(OQ\), and \(OR\).<br>'
                'Proof: In right triangles \(\\triangle OQP\) and \(\\triangle ORP\):<br>'
                '1. \\(\\angle OQP = \\angle ORP = 90^\\circ\\) (Radius is perpendicular to tangent).<br>'
                '2. \\(OP = OP\\) (Common hypotenuse).<br>'
                '3. \\(OQ = OR\\) (Radii of the same circle).<br>'
                'By RHS congruence: \\(\\triangle OQP \\cong \\triangle ORP\\).<br>'
                'Hence, \\(PQ = PR\\) (by CPCTC). Q.E.D.'
            )
        ],
        'exercises': [
            (
                'Exercise Problem: A ladder 10 m long reaches a window 8 m above the ground. Find distance of foot of ladder from base of wall.',
                'NCERT Pythagoras Application',
                'Wall, ground, and ladder form a right-angled triangle.<br>'
                'Hypotenuse (ladder) \\(= 10\\text{ m}\\), Height \\(= 8\\text{ m}\\), Base \\(= d\\).<br>'
                'By Pythagoras Theorem: \\(d^2 + 8^2 = 10^2 \\implies d^2 + 64 = 100\\)<br>'
                '\\(d^2 = 100 - 64 = 36 \\implies d = \\sqrt{36} = 6\\text{ m}\\).<br>'
                'The foot of the ladder is <strong>6 metres</strong> from the wall.'
            )
        ],
        'joke_en': '<div class="joke-callout-box"><strong>😂 Geometry Joke:</strong> Why was the obtuse angle always upset? Because it was never <em>right</em>!</div>',
        'joke_hinglish': '<div class="joke-callout-box"><strong>😂 Desi Masti:</strong> Triangles duniya ka sabse stable shape hain. Cycle ka frame ho ya Howrah Bridge, har jagah triangle chacha hi khade rehte hain load sambhalne!</div>',
        'joke_hi': '<div class="joke-callout-box"><strong>😂 रेखागणित का नियम:</strong> समकोण त्रिभुज में कर्ण (Hypotenuse) हमेशा सबसे लंबा होता है, क्योंकि वह 90° के सबसे बड़े कोण के ठीक सामने सीना तानकर खड़ा रहता है!</div>'
    },

    'MATH_TRIGONOMETRY': {
        'realworld': (
            'GPS Satellites, Mountain Surveying & Skyscraper Architecture',
            'Trigonometry lets you measure the height of Mount Everest or the Burj Khalifa without ever climbing to the top! By measuring just your baseline distance and the angle of elevation \(\\theta\) with a theodolite, \(\\tan\\theta = \\text{height} / \\text{distance}\) gives the exact height.'
        ),
        'recipe': (
            '3-Step Heights & Distances Recipe',
            [
                ('Step 1: Draw the Right-Angled Triangle', 'Sketch the observer, the tower/building, and mark the horizontal line of sight and angle of elevation/depression.'),
                ('Step 2: Choose the Correct Trig Ratio', 'If you know Opposite and need Adjacent (or vice versa), use \(\\tan\\theta\). If Hypotenuse is involved (ladder/kite string), use \(\\sin\\theta\) or \(\\cos\\theta\).'),
                ('Step 3: Plug Exact Standard Angles', 'Use standard values: \(\\tan 30^\\circ = 1/\\sqrt{3}\), \(\\tan 45^\\circ = 1\), \(\\tan 60^\\circ = \\sqrt{3}\). Solve for the height.')
            ]
        ),
        'pitfall': (
            'Confusing Opposite and Adjacent when Reference Angle Moves',
            'Assuming the bottom horizontal side is ALWAYS the Adjacent side, regardless of where angle \(\\theta\) is.',
            'The side <strong>opposite to angle \(\\theta\)</strong> is ALWAYS the Opposite (Perpendicular). The side next to \(\\theta\) (and not the hypotenuse) is the Adjacent (Base). If \(\\theta\) is at the top vertex, horizontal is opposite!',
            'Remember mnemonic: <strong>SOH-CAH-TOA</strong> (\(\\sin = O/H, \\cos = A/H, \\tan = O/A\)).'
        ),
        'examples': [
            (
                'NCERT Solved Example: Tower Height from Elevation',
                'A tower stands vertically on the ground. From a point 15 m away from the foot of the tower, the angle of elevation of the top is \(60^\\circ\). Find the height of the tower.',
                'Let height of tower be \(h\) and distance from foot be \(d = 15\\text{ m}\).<br>'
                'Angle of elevation \\(\\theta = 60^\\circ\\).<br>'
                'In the right triangle: \\(\\tan 60^\\circ = \\frac{\\text{Opposite}}{\\text{Adjacent}} = \\frac{h}{15}\\)<br>'
                'We know \\(\\tan 60^\\circ = \\sqrt{3}\\).<br>'
                '\\(\\sqrt{3} = \\frac{h}{15} \\implies h = 15\\sqrt{3}\\text{ m} \\approx 15 \\times 1.732 = 25.98\\text{ m}\\).<br>'
                'The height of the tower is <strong>\(15\\sqrt{3}\\) metres</strong>.'
            ),
            (
                'NCERT Solved Example: Fundamental Trigonometric Identity',
                'Prove that \\(\\frac{\\sin\\theta}{1 + \\cos\\theta} + \\frac{1 + \\cos\\theta}{\\sin\\theta} = 2\\csc\\theta\\).',
                'Take common denominator on LHS:<br>'
                '\\(\\text{LHS} = \\frac{\\sin^2\\theta + (1 + \\cos\\theta)^2}{\\sin\\theta(1 + \\cos\\theta)}\\)<br>'
                'Expand numerator: \\(\\sin^2\\theta + 1 + 2\\cos\\theta + \\cos^2\\theta\\)<br>'
                'Use identity \\(\\sin^2\\theta + \\cos^2\\theta = 1\\):<br>'
                '\\(\\text{Numerator} = (1) + 1 + 2\\cos\\theta = 2 + 2\\cos\\theta = 2(1 + \\cos\\theta)\\)<br>'
                'Divide by denominator: \\(\\frac{2(1 + \\cos\\theta)}{\\sin\\theta(1 + \\cos\\theta)} = \\frac{2}{\\sin\\theta} = 2\\csc\\theta =\\) RHS. Q.E.D.'
            )
        ],
        'exercises': [
            (
                'Exercise Problem: A kite is flying at a height of 60 m. String is inclined at 60° to ground. Find string length assuming no slack.',
                'NCERT Standard Application',
                'Height \\(h = 60\\text{ m}\\), Angle \\(\\theta = 60^\\circ\\), String length \\(= L\\) (Hypotenuse).<br>'
                '\\(\\sin 60^\\circ = \\frac{\\text{Opposite}}{\\text{Hypotenuse}} = \\frac{60}{L}\\)<br>'
                '\\(\\frac{\\sqrt{3}}{2} = \\frac{60}{L} \\implies L = \\frac{120}{\\sqrt{3}} = \\frac{120\\sqrt{3}}{3} = 40\\sqrt{3}\\text{ m}\\).<br>'
                'Length of string is <strong>\(40\\sqrt{3}\\) m</strong> (\(\\approx 69.28\\text{ m}\)).'
            )
        ],
        'joke_en': '<div class="joke-callout-box"><strong>😂 Trig Pun:</strong> Never date a calculator, they\'re always plotting \(\\sin\) and making tangents!</div>',
        'joke_hinglish': '<div class="joke-callout-box"><strong>😂 Desi Mnemonic:</strong> "Pandit Badri Prasad, Har Har Bole" (\(P/H = \\sin\), \(B/H = \\cos\), \(P/B = \\tan\)). Ek baar ye rat liya toh trigonometry ke saare sawal hal!</div>',
        'joke_hi': '<div class="joke-callout-box"><strong>😂 याद रखने का मंत्र:</strong> "LAL / KAK" (लम्ब/कर्ण = sin, आधार/कर्ण = cos, लम्ब/आधार = tan)। यह देसी सूत्र त्रिकोणमिति को चुटकियों में आसान बना देता है!</div>'
    },

    # =========================================================================
    # SCIENCE - PHYSICS
    # =========================================================================
    'SCIENCE_PHYSICS_MOTION': {
        'realworld': (
            'Automobile Airbags, Bullet Trains & Space Rockets',
            'Newton\'s laws govern every moving object in the cosmos! When you press the accelerator in a car, you feel pushed back because of inertia of rest. And airbags inflate in 30 milliseconds because of Newton\'s Second Law: increasing collision time reduces the lethal impact force!'
        ),
        'recipe': (
            '3-Step Kinematics Problem Solver',
            [
                ('Step 1: Write Down the 5 Variables (SUVAT)', 'List: \(s\) (displacement), \(u\) (initial velocity), \(v\) (final velocity), \(a\) (acceleration), \(t\) (time). Convert all to standard SI units (m, s, m/s, m/s²)!'),
                ('Step 2: Pick the Formula with Exactly One Unknown', 'Choose: (1) \(v = u + at\) if displacement \(s\) is missing; (2) \(s = ut + \\frac{1}{2}at^2\) if final velocity \(v\) is missing; (3) \(v^2 = u^2 + 2as\) if time \(t\) is missing.'),
                ('Step 3: Solve and Check Signs', 'Pay attention to direction! If slowing down or throwing upwards, acceleration is negative (\(a = -9.8\\text{ m/s}^2\)).')
            ]
        ),
        'pitfall': (
            'Forgetting Unit Conversion (km/h to m/s) & Negative Acceleration',
            'Directly plugging \(72\\text{ km/h}\) into formulas without converting to SI units (\(\\text{m/s}\)), giving answers off by a factor of 3.6!',
            'To convert \(\\text{km/h}\) to \(\\text{m/s}\), multiply by \(\\mathbf{5/18}\). For example: \(72 \\times \\frac{5}{18} = 20\\text{ m/s}\). When braking, acceleration is NEGATIVE.',
            'Always write units in every step. If speed decreases, \(a\) MUST be negative.'
        ),
        'examples': [
            (
                'NCERT Solved Example: Braking Car Stopping Distance',
                'A car traveling at 72 km/h applies brakes producing a uniform retardation of 4 m/s². How far will it travel before coming to a complete stop?',
                'Step 1: Convert units: Initial velocity \(u = 72 \\times \\frac{5}{18} = 20\\text{ m/s}\).<br>'
                'Final velocity \(v = 0\\text{ m/s}\) (comes to stop).<br>'
                'Acceleration \(a = -4\\text{ m/s}^2\) (retardation).<br>'
                'Step 2: Choose equation without time \(t\): \(v^2 = u^2 + 2as\).<br>'
                '\(0^2 = 20^2 + 2(-4)s \\implies 0 = 400 - 8s\\)<br>'
                'Step 3: \(8s = 400 \\implies s = \\frac{400}{8} = 50\\text{ metres}\).<br>'
                'The car travels <strong>50 metres</strong> before halting.'
            ),
            (
                'NCERT Solved Example: Newton\'s 2nd Law & Momentum',
                'A constant force acts on an object of mass 5 kg for a duration of 2 seconds. It increases the object\'s velocity from 3 m/s to 7 m/s. Find the magnitude of the applied force.',
                'Mass \(m = 5\\text{ kg}\), time \(t = 2\\text{ s}\), \(u = 3\\text{ m/s}\), \(v = 7\\text{ m/s}\).<br>'
                'Acceleration \(a = \\frac{v - u}{t} = \\frac{7 - 3}{2} = \\frac{4}{2} = 2\\text{ m/s}^2\).<br>'
                'Force \(F = m \\times a = 5\\text{ kg} \\times 2\\text{ m/s}^2 = 10\\text{ Newtons}\).<br>'
                'The applied force is <strong>10 N</strong>.'
            )
        ],
        'exercises': [
            (
                'Exercise Problem: An athlete completes one round of a circular track of diameter 200 m in 40 s. What will be distance and displacement at the end of 2 min 20 s?',
                'NCERT Class 9 Motion Exercise',
                'Total time \\(= 2\\text{ min } 20\\text{ s} = 140\\text{ seconds}\\).<br>'
                'Time for 1 round \\(= 40\\text{ s}\\). Number of rounds \\(= 140 / 40 = 3.5\\) rounds.<br>'
                'Track radius \\(r = 200 / 2 = 100\\text{ m}\\). Circumference \\(= 2\\pi r = 2 \\times \\frac{22}{7} \\times 100 = 628.57\\text{ m}\\).<br>'
                'Distance \\(= 3.5 \\times 628.57 = \\mathbf{2200\\text{ metres}}\\).<br>'
                'Displacement after 3.5 rounds \\(= \\text{opposite point} = \\text{diameter} = \\mathbf{200\\text{ metres}}\\).'
            )
        ],
        'joke_en': '<div class="joke-callout-box"><strong>😂 Physics Joke:</strong> Inertia is a student\'s favorite law of physics: an object at rest will remain at rest until an external force (like mom calling for dinner) is applied!</div>',
        'joke_hinglish': '<div class="joke-callout-box"><strong>😂 Desi Masti:</strong> Bus mein khade ho aur driver ne achanak brake mara toh aage kyun girte ho? Newton chacha ka First Law (Inertia of Motion)! Tumhara sharir aage chalna chahta hai jabki bus ruk chuki hai!</div>',
        'joke_hi': '<div class="joke-callout-box"><strong>😂 जड़त्व का नियम:</strong> जड़त्व (Inertia) का मतलब है आलस्य! वस्तु जैसी है वैसी ही रहना चाहती है जब तक कि बाहर से बल (Force) न लगाया जाए!</div>'
    },

    'SCIENCE_PHYSICS_ELECTRICITY': {
        'realworld': (
            'Home Wiring, Electric Vehicles, Smartphone Fast Chargers',
            'Electricity is just electrons dancing through copper wires! In your home, every light bulb and fan is wired in parallel so that if one bulb burns out, the rest keep glowing! Ohm\'s Law (\(V = IR\)) controls the flow of power everywhere from your phone charger to electric trains.'
        ),
        'recipe': (
            '3-Step Circuit Solver',
            [
                ('Step 1: Simplify Equivalent Resistance', 'For Series: \(R_s = R_1 + R_2 + R_3\). For Parallel: \(\\frac{1}{R_p} = \\frac{1}{R_1} + \\frac{1}{R_2}\) (or shortcut \(R_p = \\frac{R_1 R_2}{R_1 + R_2}\)).'),
                ('Step 2: Find Total Circuit Current', 'Use Ohm\'s Law with battery voltage: \(I_{\\text{total}} = \\frac{V}{R_{\\text{total}}}\).'),
                ('Step 3: Branch Currents & Power Dissipation', 'In parallel, voltage across each branch is identical (\(V\)). Power \(P = VI = I^2R = V^2/R\). Heat energy \(H = I^2 R t\).')
            ]
        ),
        'pitfall': (
            'Series vs Parallel Inversion Confusion',
            'Confusing Series (\(R_s = R_1 + R_2\)) with Parallel, or forgetting to invert \(\\frac{1}{R_p}\) at the very end to get \(R_p\).',
            'In parallel, two equal resistors of \(10\\,\\Omega\) give \(R_p = 5\\,\\Omega\) (ALWAYS smaller than the smallest branch!). If your parallel resistance is bigger than any single branch, you made a calculation error!',
            'Use the product-over-sum rule for two resistors: \(R_p = \\frac{R_1 R_2}{R_1 + R_2}\).'
        ),
        'examples': [
            (
                'NCERT Solved Example: Equivalent Resistance & Current',
                'Three resistors of 5 Ω, 10 Ω, and 30 Ω are connected in parallel across a 12 V battery. Calculate: (a) equivalent resistance, (b) total current in circuit.',
                '(a) Parallel formula: \\(\\frac{1}{R_p} = \\frac{1}{5} + \\frac{1}{10} + \\frac{1}{30} = \\frac{6 + 3 + 1}{30} = \\frac{10}{30} = \\frac{1}{3}\\).<br>'
                'Inverting: \\(R_p = 3\\,\\Omega\\).<br>'
                '(b) Total current using Ohm\'s law: \\(I = \\frac{V}{R_p} = \\frac{12\\text{ V}}{3\\,\\Omega} = \\mathbf{4\\text{ Amperes}}\\).'
            ),
            (
                'NCERT Solved Example: Joule\'s Heating & Electric Bill',
                'An electric iron of resistance 20 Ω takes a current of 5 A. Calculate the heat developed in 30 seconds.',
                'Current \(I = 5\\text{ A}\), Resistance \(R = 20\\,\\Omega\), time \(t = 30\\text{ s}\).<br>'
                'Using Joule\'s Law of Heating: \(H = I^2 R t\).<br>'
                '\(H = (5)^2 \\times 20 \\times 30 = 25 \\times 600 = \\mathbf{15,000\\text{ Joules}} = 1.5 \\times 10^4\\text{ J}\).'
            )
        ],
        'exercises': [
            (
                'Exercise Problem: Which uses more energy: a 250 W TV set in 1 hr, or a 1200 W toaster in 10 minutes?',
                'NCERT Standard Energy Comparison',
                'Energy \\(E = P \\times t\\).<br>'
                'For TV: \\(E = 250\\text{ W} \\times 3600\\text{ s} = 900,000\\text{ J} = 900\\text{ kJ}\\) (or \\(0.25\\text{ kWh}\\)).<br>'
                'For Toaster: \\(E = 1200\\text{ W} \\times (10 \\times 60\\text{ s}) = 1200 \\times 600 = 720,000\\text{ J} = 720\\text{ kJ}\\) (or \\(0.20\\text{ kWh}\\)).<br>'
                'Answer: The <strong>250 W TV set</strong> uses more energy (900 kJ vs 720 kJ).'
            )
        ],
        'joke_en': '<div class="joke-callout-box"><strong>😂 Electricity Joke:</strong> What did the copper wire say to the resistor? "Quit resisting, we have so much potential!"</div>',
        'joke_hinglish': '<div class="joke-callout-box"><strong>😂 Desi Masti:</strong> Series connection Diwali ki sasti ladi jaisa hota hai: ek bulb phuta toh poori ladi band! Isiliye ghar ki wiring Parallel mein hoti hai taaki fridge chalte rahe chahe drawing room ki light band ho!</div>',
        'joke_hi': '<div class="joke-callout-box"><strong>😂 बिजली का रहस्य:</strong> प्रतिरोध (Resistance) बिजली का ब्रेकर है! जितना भारी प्रतिरोध होगा, उतना कम करंट बहेगा और उतनी ज्यादा गर्मी (Joule Heating) पैदा होगी!</div>'
    },

    # =========================================================================
    # SCIENCE - CHEMISTRY
    # =========================================================================
    'SCIENCE_CHEM_REACTIONS': {
        'realworld': (
            'Cooking Food, Rusting of Iron & Digestion in Stomach',
            'Every sizzle in the kitchen, every rusty gate outside, and the conversion of glucose into energy inside your body is a chemical reaction! The Law of Conservation of Mass demands that not a single atom is lost—they only swap chemical partners.'
        ),
        'recipe': (
            '3-Step Chemical Equation Balancing',
            [
                ('Step 1: Count Atoms of Each Element', 'Write LHS and RHS atom counts in a small table for reactants and products. Never change subscripts (\(\\text{H}_2\\text{O}\) cannot become \(\\text{H}_2\\text{O}_2\))!'),
                ('Step 2: Balance Elements with Largest Discrepancy', 'Balance metals first, then non-metals, then hydrogen, and oxygen last by placing integer coefficients in front of formulas.'),
                ('Step 3: Re-verify Atom Conservation', 'Multiply through and ensure: Total Atoms (LHS) = Total Atoms (RHS) for every element.')
            ]
        ),
        'pitfall': (
            'Changing Chemical Subscripts Instead of Coefficients',
            'Writing \(H_2 + O_2 \\to H_2O_2\) to balance water formation instead of \(2H_2 + O_2 \\to 2H_2O\).',
            'Subscripts define the chemical identity! Changing \(H_2O\) (harmless water) to \(H_2O_2\) (toxic hydrogen peroxide) changes the substance. You are ONLY allowed to alter the big numbers in front (coefficients).',
            'Always balance Oxygen and Hydrogen last—they appear in multiple compounds.'
        ),
        'examples': [
            (
                'NCERT Solved Example: Balancing Complex Chemical Reaction',
                'Balance the skeletal equation: \\(\\text{Fe} + \\text{H}_2\\text{O} \\to \\text{Fe}_3\\text{O}_4 + \\text{H}_2\\).',
                'Step 1: Metal count: Fe has 1 (LHS) and 3 (RHS). Put coefficient 3 before Fe: \(3\\text{Fe} + \\text{H}_2\\text{O} \\to \\text{Fe}_3\\text{O}_4 + \\text{H}_2\).<br>'
                'Step 2: Oxygen count: O has 1 (LHS) and 4 (RHS). Put coefficient 4 before \(H_2O\): \(3\\text{Fe} + 4\\text{H}_2\\text{O} \\to \\text{Fe}_3\\text{O}_4 + \\text{H}_2\).<br>'
                'Step 3: Hydrogen count: H has \(4 \\times 2 = 8\) (LHS) and 2 (RHS). Put coefficient 4 before \(H_2\):<br>'
                'Balanced Equation: \\(\\mathbf{3\\text{Fe} + 4\\text{H}_2\\text{O} \\to \\text{Fe}_3\\text{O}_4 + 4\\text{H}_2}\\). Verified!'
            ),
            (
                'NCERT Solved Example: Identifying Redox Reaction',
                'In the reaction: \\(\\text{CuO} + \\text{H}_2 \\xrightarrow{\\Delta} \\text{Cu} + \\text{H}_2\\text{O}\\), identify the substance oxidized, reduced, oxidizing agent, and reducing agent.',
                '• Substance oxidized: \\(\\text{H}_2\\) (gains oxygen to become \\(\\text{H}_2\\text{O}\\)).<br>'
                '• Substance reduced: \\(\\text{CuO}\\) (loses oxygen to become \\(\\text{Cu}\\)).<br>'
                '• Oxidizing agent: \\(\\text{CuO}\\) (provides oxygen).<br>'
                '• Reducing agent: \\(\\text{H}_2\\) (takes away oxygen).'
            )
        ],
        'exercises': [
            (
                'Exercise Problem: Why does the colour of copper sulphate solution change when an iron nail is dipped in it?',
                'NCERT Standard Activity 1.9 Question',
                'Iron is more reactive than copper (higher in reactivity series).<br>'
                'Iron displaces copper from copper sulphate solution forming light green iron(II) sulphate:<br>'
                '\\(\\text{Fe (s)} + \\text{CuSO}_4\\text{ (aq, blue)} \\to \\text{FeSO}_4\\text{ (aq, green)} + \\text{Cu (s, reddish brown)}\\).<br>'
                'The blue colour fades and changes to light green as ferrous ions enter solution.'
            )
        ],
        'joke_en': '<div class="joke-callout-box"><strong>😂 Chemistry Humor:</strong> If you\'re not part of the solution, you\'re part of the precipitate!</div>',
        'joke_hinglish': '<div class="joke-callout-box"><strong>😂 Desi Masti:</strong> Chemical reaction ek Bollywood shaadi jaisi hai: purane rishte toot te hain, naye rishte bante hain, par kul milakar parivar ke sadasya (atoms) utne hi rehte hain!</div>',
        'joke_hi': '<div class="joke-callout-box"><strong>😂 रासायनिक नियम:</strong> द्रव्यमान संरक्षण का नियम (Conservation of Mass) कहता है: अभिक्रिया से पहले और बाद में परमाणुओं की गिनती बराबर होनी चाहिए!</div>'
    },

    # =========================================================================
    # SCIENCE - BIOLOGY
    # =========================================================================
    'SCIENCE_BIOLOGY_LIFE': {
        'realworld': (
            'Sports Metabolism, Plant Transpiration & Kidney Dialysis',
            'Every cell in your body is a chemical factory running 24/7! When sprinters sprint, their muscles switch to anaerobic respiration producing lactic acid (causing cramps). Meanwhile, our kidneys filter 180 litres of blood daily using millions of microscopic nephrons!'
        ),
        'recipe': (
            '3-Step Biological Process Analysis',
            [
                ('Step 1: Identify Organ / Cell Structure', 'Determine the location (e.g., chloroplast for photosynthesis, mitochondria for respiration, nephron for excretion).'),
                ('Step 2: Trace Inputs, Reactions & Enzymes', 'Identify substrates, enzymes (e.g., pepsin in stomach, trypsin in pancreas, bile from liver), and products.'),
                ('Step 3: Relate to Whole-Body Homeostasis', 'Explain why this process keeps the organism alive (e.g., maintaining glucose levels, removing toxic urea, transporting oxygen).')
            ]
        ),
        'pitfall': (
            'Confusing Respiration with Breathing',
            'Thinking breathing (mechanical gas exchange in lungs) is the same as cellular respiration.',
            'Breathing is just the physical intake of \(O_2\) and release of \(CO_2\). <strong>Respiration</strong> is the biochemical breakdown of glucose inside mitochondria to produce ATP energy!',
            'Remember: Plants perform respiration DAY AND NIGHT, but photosynthesis only in sunlight.'
        ),
        'examples': [
            (
                'NCERT Solved Example: Aerobic vs Anaerobic Breakdown of Glucose',
                'Describe the breakdown of glucose by various pathways in living organisms.',
                'In all organisms, 6-carbon glucose breaks down in cytoplasm into 3-carbon pyruvate + energy.<br>'
                '1. <strong>Absence of Oxygen (Yeast):</strong> Pyruvate \\(\\to\\) Ethanol + \\(\\text{CO}_2\\) + Energy (Fermentation).<br>'
                '2. <strong>Lack of Oxygen (Human Muscle):</strong> Pyruvate \\(\\to\\) Lactic acid + Energy (causes muscle cramps).<br>'
                '3. <strong>Presence of Oxygen (Mitochondria):</strong> Pyruvate \\(\\to\\) \\(\\text{CO}_2\\) + \\(\\text{H}_2\\text{O}\\) + 38 ATP Energy.'
            ),
            (
                'NCERT Solved Example: Kidney Nephron Filtration',
                'How are the lungs designed in human beings to maximize the area for exchange of gases?',
                'Within the lungs, the passage divides into smaller tubes ending in balloon-like structures called <strong>alveoli</strong>.<br>'
                'The walls of the alveoli contain an extensive network of blood capillaries. If unfolded, the surface area of human alveoli covers about <strong>80 m²</strong> (roughly the area of a tennis court!), ensuring ultra-efficient diffusion of \(O_2\) into blood.'
            )
        ],
        'exercises': [
            (
                'Exercise Problem: What are the differences between autotrophic nutrition and heterotrophic nutrition?',
                'NCERT Standard Life Processes Question',
                '• <strong>Autotrophic:</strong> Organisms (green plants) synthesize their own food from simple inorganic substances (\(\\text{CO}_2, \\text{H}_2\\text{O}\)) using sunlight and chlorophyll.<br>'
                '• <strong>Heterotrophic:</strong> Organisms (animals, fungi) depend directly or indirectly on autotrophs for organic food and cannot synthesize food from inorganic raw materials.'
            )
        ],
        'joke_en': '<div class="joke-callout-box"><strong>😂 Biology Joke:</strong> Why did the cell go to therapy? Because it had too many unresolved issues with its nucleus!</div>',
        'joke_hinglish': '<div class="joke-callout-box"><strong>😂 Desi Masti:</strong> Mitochondria ko "Powerhouse of the Cell" isiliye kehte hain kyunki wo sharir ka apna private bijli ghar hai—glucose ko todkar ATP rupaye ki currency banata hai!</div>',
        'joke_hi': '<div class="joke-callout-box"><strong>😂 कोशिका का रहस्य:</strong> माइटोकॉन्ड्रिया कोशिका का पावरहाउस है! यह भोजन को ATP नामक ऊर्जा के सिक्कों में बदलता है जिससे हम दौड़ते, खेलते और सोचते हैं!</div>'
    },

    # =========================================================================
    # SOCIAL SCIENCE
    # =========================================================================
    'SOCIAL_CIVICS_HISTORY': {
        'realworld': (
            'Democratic Elections, Fundamental Rights & Modern Law Courts',
            'From casting a vote on an EVM to filing a petition in the Supreme Court, history and civics explain why modern societies are free and equal! The Indian Constitution is the supreme law of the land, protecting every citizen from discrimination regardless of wealth or background.'
        ),
        'recipe': (
            '3-Step Historical & Civic Causality Analysis',
            [
                ('Step 1: Identify the Root Causes & Key Actors', 'Distinguish immediate triggers from long-term socio-economic grievances (e.g., French Estate system, British colonial policies).'),
                ('Step 2: Map the Turning Points & Chronology', 'Note major dates, declarations, treaties, or constitutional provisions (e.g., 1857 Revolt, Non-Cooperation Movement, Dandi March, Preamble).'),
                ('Step 3: Analyze Constitutional & Modern Impact', 'Explain how the event shaped democratic institutions, human rights, and the rule of law today.')
            ]
        ),
        'pitfall': (
            'Confusing Federalism with Unitary Government',
            'Believing the Central Government has unlimited authority over State Governments in India.',
            'India is a <strong>Federal system with a unitary bias</strong>. The Constitution clearly divides powers into the Union List, State List, and Concurrent List. In their respective jurisdictions, States have independent constitutional power.',
            'Remember: The Supreme Court acts as the independent umpire of the Constitution.'
        ),
        'examples': [
            (
                'NCERT Solved Example: The Non-Cooperation Movement',
                'Why did Mahatma Gandhi decide to withdraw the Non-Cooperation Movement in February 1922?',
                '1. At Chauri Chaura in Gorakhpur (UP), a peaceful demonstration turned into a violent clash where a police station was burned, killing 22 policemen.<br>'
                '2. Mahatma Gandhi felt that the movement was turning violent in many places and satyagrahis needed to be properly trained before they would be ready for mass struggles.<br>'
                '3. He believed in absolute non-violence (Ahimsa), and violence compromised the moral foundation of the struggle.'
            ),
            (
                'NCERT Solved Example: Separation of Powers in Democracy',
                'Explain the three organs of government and how checks and balances operate in India.',
                '1. <strong>Legislature (Parliament):</strong> Makes laws.<br>'
                '2. <strong>Executive (PM, Ministers, Bureaucrats):</strong> Implements laws.<br>'
                '3. <strong>Judiciary (Supreme Court & High Courts):</strong> Interprets laws and protects Fundamental Rights.<br>'
                '<strong>Checks and Balances:</strong> Each organ checks the others. The Judiciary can declare laws unconstitutional (Judicial Review), while Parliament can impeach judges and scrutinize executive actions.'
            )
        ],
        'exercises': [
            (
                'Exercise Problem: What were the main causes of the French Revolution of 1789?',
                'NCERT Standard History Question',
                '1. <strong>Social Inequality:</strong> The Third Estate (98% of people—peasants, merchants) paid all taxes, while the Clergy (1st Estate) and Nobility (2nd Estate) enjoyed tax exemptions and feudal privileges.<br>'
                '2. <strong>Economic Crisis:</strong> War debts under Louis XVI and crop failures caused bread prices to skyrocket, leading to widespread starvation.<br>'
                '3. <strong>Rise of Enlightenment Thinkers:</strong> Philosophers like Rousseau, Locke, and Montesquieu challenged divine right of kings and demanded liberty, equality, and popular sovereignty.'
            )
        ],
        'joke_en': '<div class="joke-callout-box"><strong>😂 Civics Anecdote:</strong> Democracy is the only system where your vote has the exact same power as the richest billionaire\'s vote—one person, one vote, one value!</div>',
        'joke_hinglish': '<div class="joke-callout-box"><strong>😂 Desi Masti:</strong> Samvidhan (Constitution) desh ka master rulebook hai! Koi kitna bhi bada mantri ya afsar ho, sabko Samvidhan ke samne jhukna padta hai!</div>',
        'joke_hi': '<div class="joke-callout-box"><strong>😂 लोकतंत्र का मूलमंत्र:</strong> लोकतंत्र में जनता ही असली मालिक होती है! चुनाव वह दिन है जब जनता तय करती है कि देश की बागडोर किसके हाथ में होगी।</div>'
    }
}

def classify_chapter(ch):
    """Categorizes a chapter dictionary into one of the rich pedagogical clusters."""
    s = ch.get('subject', '').lower()
    t = ch.get('title', '').lower()

    if s == 'math':
        if any(w in t for w in ['trigonometr', 'height', 'distance']):
            return 'MATH_TRIGONOMETRY'
        if any(w in t for w in ['algebra', 'equation', 'linear', 'polynomial', 'quadratic', 'pair', 'progression']):
            return 'MATH_ALGEBRA_EQUATIONS'
        if any(w in t for w in ['triangle', 'circle', 'geometry', 'line', 'angle', 'quadrilateral', 'shape', 'symmetry', 'coordinate']):
            return 'MATH_GEOMETRY'
        return 'MATH_NUMBER_SYSTEMS'

    elif s == 'science':
        if any(w in t for w in ['electric', 'circuit', 'current', 'magnetic', 'magnet', 'light', 'optics', 'reflection', 'refraction', 'eye', 'prism']):
            return 'SCIENCE_PHYSICS_ELECTRICITY'
        if any(w in t for w in ['motion', 'force', 'gravitation', 'gravity', 'work', 'energy', 'sound', 'friction', 'pressure']):
            return 'SCIENCE_PHYSICS_MOTION'
        if any(w in t for w in ['reaction', 'acid', 'base', 'salt', 'metal', 'carbon', 'compound', 'atom', 'molecule', 'chemical']):
            return 'SCIENCE_CHEM_REACTIONS'
        return 'SCIENCE_BIOLOGY_LIFE'

    else:
        return 'SOCIAL_CIVICS_HISTORY'

def enrich_chapter_data(ch_dict, prev_ch=None, next_ch=None):
    """
    Takes a chapter dictionary, enriches its ncert_official content with:
    - Real-World Connection Box
    - 3-Step Problem Solving Recipe Box
    - Authentic Solved NCERT Examples
    - Common Exam Pitfalls & Misconceptions Box
    - NCERT Exercise Accordions
    - Jokes/Humor in Stories
    Returns the enriched chapter dictionary and URLs for prev/next buttons.
    """
    cluster_key = classify_chapter(ch_dict)
    data = CLUSTERS.get(cluster_key, CLUSTERS['MATH_NUMBER_SYSTEMS'])

    # 1. Enrich Part 1 Stories with Jokes if not already present
    story_en = ch_dict.get('story_en', '')
    if 'joke-callout-box' not in story_en and data.get('joke_en'):
        story_en += f"\n{data['joke_en']}"
        ch_dict['story_en'] = story_en

    story_hinglish = ch_dict.get('story_hinglish', '')
    if 'joke-callout-box' not in story_hinglish and data.get('joke_hinglish'):
        story_hinglish += f"\n{data['joke_hinglish']}"
        ch_dict['story_hinglish'] = story_hinglish

    story_hi = ch_dict.get('story_hi', '')
    if 'joke-callout-box' not in story_hi and data.get('joke_hi'):
        story_hi += f"\n{data['joke_hi']}"
        ch_dict['story_hi'] = story_hi

    # 2. Enrich Part 2 Official NCERT content if missing examples or recipe
    official_html = ch_dict.get('ncert_official', '')
    enrichment_blocks = []

    # Real world connection
    if 'ncert-realworld-box' not in official_html and data.get('realworld'):
        title, desc = data['realworld']
        enrichment_blocks.append(make_realworld_box(title, desc))

    # 3-step recipe
    if 'ncert-recipe-box' not in official_html and data.get('recipe'):
        title, steps = data['recipe']
        enrichment_blocks.append(make_recipe_box(title, steps))

    # Solved examples
    if 'ncert-example-card' not in official_html and data.get('examples'):
        for title, q, sol in data['examples']:
            enrichment_blocks.append(make_example_card(title, q, sol))

    # Exam pitfall
    if 'ncert-pitfall-box' not in official_html and data.get('pitfall'):
        title, trap, truth, tip = data['pitfall']
        enrichment_blocks.append(make_pitfall_box(title, trap, truth, tip))

    # Exercise accordions
    if 'ncert-exercise-accordion' not in official_html and data.get('exercises'):
        for q_title, tag, ans in data['exercises']:
            enrichment_blocks.append(make_exercise_accordion(q_title, tag, ans))

    if enrichment_blocks:
        joined_enrichments = "\n".join(enrichment_blocks)
        # Inject right before the closing </div> of ncert-official-wrapper
        if '</div>' in official_html:
            last_div_idx = official_html.rfind('</div>')
            official_html = official_html[:last_div_idx] + "\n" + joined_enrichments + "\n" + official_html[last_div_idx:]
        else:
            official_html += "\n" + joined_enrichments
        ch_dict['ncert_official'] = official_html

    # 3. Calculate Prev / Next Navigation URLs
    prev_url = None
    prev_title = None
    if prev_ch:
        curr_dir = os.path.dirname(ch_dict['path'])
        prev_url = os.path.relpath(prev_ch['path'], curr_dir)
        prev_title = f"{prev_ch.get('chapterNumber', '')}: {prev_ch.get('title', '')}"

    next_url = None
    next_title = None
    if next_ch:
        curr_dir = os.path.dirname(ch_dict['path'])
        next_url = os.path.relpath(next_ch['path'], curr_dir)
        next_title = f"{next_ch.get('chapterNumber', '')}: {next_ch.get('title', '')}"

    return ch_dict, prev_url, prev_title, next_url, next_title
'''

with open(ENRICHER_FILE, 'w', encoding='utf-8') as f:
    f.write(ENRICHER_CODE)

print(f"Successfully generated {ENRICHER_FILE}")
