import os
import json

BASE_DIR = "/Users/mobile/Desktop/Dev/ncertGyata"

LESSONS_DATA = [
    # Class 9 Math
    {
        "id": "c9_math_02",
        "path": "modules/class9/math/ch02_polynomials.html",
        "gradeDisplay": "Class 9",
        "subject": "Mathematics",
        "chapterNumber": "Chapter 02",
        "title": "Polynomials: The Lego Bricks of Algebra",
        "eli5": "A polynomial is an algebraic blender: you drop in a variable x, it powers it up (x², x³), multiplies by coefficients, adds constants, and draws continuous smooth curves. The zeros of a polynomial are the magical points where the curve lands flat on the zero altitude line!",
        "incident": "Before René Descartes and modern algebra, mathematicians solved geometry with compasses and ropes. Complex cubic architecture problems took weeks of manual ruler drawings until polynomials turned shape-making into fast numerical arithmetic.",
        "theory_title": "Remainder Theorem & Factorization",
        "theory_body": """
        • <strong>Polynomial Standard Form:</strong> \\(P(x) = a_n x^n + a_{n-1} x^{n-1} + \\dots + a_1 x + a_0\\)<br>
        • <strong>Remainder Theorem:</strong> If polynomial \\(P(x)\\) is divided by \\((x - a)\\), the remainder is simply \\(P(a)\\)! No long division needed.<br>
        • <strong>Factor Theorem:</strong> \\((x - a)\\) is a factor of \\(P(x)\\) if and only if \\(P(a) = 0\\).<br>
        • <strong>Key Algebraic Identity:</strong> \\(x^3 + y^3 + z^3 - 3xyz = (x + y + z)(x^2 + y^2 + z^2 - xy - yz - zx)\\). If \\(x + y + z = 0\\), then \\(x^3 + y^3 + z^3 = 3xyz\\)!
        """,
        "python_code": """# Factor Theorem and Remainder verification
def P(x):
    # P(x) = x^3 - 6x^2 + 11x - 6
    return x**3 - 6*(x**2) + 11*x - 6

print("Evaluating P(x) = x³ - 6x² + 11x - 6:")
for test_val in [1, 2, 3, 4]:
    rem = P(test_val)
    is_factor = (rem == 0)
    print(f"★ P({test_val}) = {rem} -> (x - {test_val}) is {'a FACTOR!' if is_factor else 'NOT a factor'}")

print("\\nRoots are x = 1, 2, 3. Thus P(x) = (x-1)(x-2)(x-3)")
""",
        "trap": "Degrees of polynomials must be NON-NEGATIVE INTEGERS. An expression like x^(1/2) + 5 or 1/x (x^-1) is NOT a polynomial!",
        "quiz_q": "If P(x) = 2x³ - 5x² + ax - 6 is divisible by (x - 2), what is the value of 'a'?",
        "quiz_opts": [
            ("a = 5", True, "Spot on! By Factor Theorem P(2) = 0 => 2(8) - 5(4) + 2a - 6 = 0 => 16 - 20 + 2a - 6 = 0 => 2a = 10 => a = 5!"),
            ("a = 10", False, "Incorrect. Check your algebraic signs: 2a - 10 = 0, so a = 5."),
            ("a = -5", False, "Incorrect sign.")
        ],
        "xp": 130
    },
    {
        "id": "c9_math_03",
        "path": "modules/class9/math/ch03_coordinate_geometry.html",
        "gradeDisplay": "Class 9",
        "subject": "Mathematics",
        "chapterNumber": "Chapter 03",
        "title": "Coordinate Geometry: Radar Targeting in 2D",
        "eli5": "René Descartes was sick in bed watching a fly crawl across his tiled ceiling. He realised he could describe the fly's exact location by counting tiles from the corner walls: (x horizontal, y vertical). That simple thought united algebra with geometry!",
        "incident": "Before Cartesian coordinates, navigation at sea relied on rough star angles. Ships frequently collided or ran aground on unseen reefs because there was no unified grid coordinate system for maps.",
        "theory_title": "The Four Quadrants & Axes",
        "theory_body": """
        • <strong>Horizontal line:</strong> X-axis (Abscissa)<br>
        • <strong>Vertical line:</strong> Y-axis (Ordinate)<br>
        • <strong>Origin:</strong> Intersection point (0, 0)<br>
        • <strong>Quadrant I:</strong> (+, +) | <strong>Quadrant II:</strong> (-, +)<br>
        • <strong>Quadrant III:</strong> (-, -) | <strong>Quadrant IV:</strong> (+, -)<br>
        • Any point lying strictly on the X-axis has coordinates \\((x, 0)\\). Any point on the Y-axis has coordinates \\((0, y)\\).
        """,
        "python_code": """# Quadrant Detector Algorithm
def locate_point(x, y):
    if x == 0 and y == 0:
        return "Origin (0,0)"
    elif x == 0:
        return "On Y-Axis"
    elif y == 0:
        return "On X-Axis"
    elif x > 0 and y > 0:
        return "Quadrant I (+, +)"
    elif x < 0 and y > 0:
        return "Quadrant II (-, +)"
    elif x < 0 and y < 0:
        return "Quadrant III (-, -)"
    else:
        return "Quadrant IV (+, -)"

test_coords = [(3, 5), (-4, 2), (-3, -7), (5, -2), (0, -4), (6, 0)]
for pt in test_coords:
    print(f"★ Point {pt} lives in: {locate_point(*pt)}")
""",
        "trap": "Abscissa is x, Ordinate is y. Reversing (x, y) to (y, x) flips the point across the diagonal line y = x and loses marks!",
        "quiz_q": "In which quadrant does the point (-5, -3) lie?",
        "quiz_opts": [
            ("Quadrant III", True, "Correct! Both x and y are negative in Quadrant III."),
            ("Quadrant II", False, "Wrong! Quadrant II is (-, +)."),
            ("Quadrant IV", False, "Wrong! Quadrant IV is (+, -).")
        ],
        "xp": 110
    },
    {
        "id": "c9_math_04",
        "path": "modules/class9/math/ch04_linear_equations.html",
        "gradeDisplay": "Class 9",
        "subject": "Mathematics",
        "chapterNumber": "Chapter 04",
        "title": "Linear Equations in Two Variables: Straight Line Highways",
        "eli5": "An equation with two variables (like x + y = 10) doesn't have just one answer; it has infinite answers! (0,10), (1,9), (5,5), (10,0)... When you plot all these solutions on paper, they connect to form a laser-straight road across the universe.",
        "incident": "In early financial bookkeeping, companies tracked cost and revenue independently with huge ledgers. Linear equations merged them into a single break-even line: Cost = Revenue.",
        "theory_title": "Standard Form: ax + by + c = 0",
        "theory_body": """
        • Every linear equation in two variables has <strong>infinitely many solutions</strong>.<br>
        • The graphical representation of \\(ax + by + c = 0\\) is always a <strong>straight line</strong>.<br>
        • Every point \\((x, y)\\) on the line satisfies the equation, and vice versa.<br>
        • Equation of X-axis: \\(y = 0\\). Equation of Y-axis: \\(x = 0\\).<br>
        • Equation \\(x = a\\) is a vertical line parallel to the Y-axis. Equation \\(y = b\\) is a horizontal line parallel to the X-axis.
        """,
        "python_code": """# Generating points on the line 2x + 3y = 12
# Express y = (12 - 2x) / 3
def get_y(x):
    return (12 - 2*x) / 3.0

print("Solutions for linear equation 2x + 3y = 12:")
for x in [-3, 0, 3, 6]:
    y = get_y(x)
    print(f"★ (x={x}, y={y:.1f}) -> 2({x}) + 3({y:.1f}) = {2*x + 3*y:.0f}")
""",
        "trap": "A linear equation in ONE variable (e.g. 2x + 5 = 0) has a UNIQUE point solution on a number line, but represented in two variables (2x + 0y + 5 = 0) it represents an entire straight line!",
        "quiz_q": "The graph of the linear equation 2x + 3y = 6 cuts the Y-axis at which point?",
        "quiz_opts": [
            ("(0, 2)", True, "Perfect! On the Y-axis, x = 0. Substituting gives 3y = 6 => y = 2, so (0, 2)."),
            ("(3, 0)", False, "Wrong! That is where it cuts the X-axis (y=0)."),
            ("(2, 0)", False, "Incorrect.")
        ],
        "xp": 120
    },
    {
        "id": "c9_sci_01",
        "path": "modules/class9/science/ch01_matter_in_surroundings.html",
        "gradeDisplay": "Class 9",
        "subject": "Science (Chemistry)",
        "chapterNumber": "Chapter 01",
        "title": "Matter in Our Surroundings: The Kinetic Particle Dance",
        "eli5": "Everything around you—the air you breathe, the chair you sit on, the water you drink—is made of unimaginably tiny particles constantly vibrating and colliding! Heat is just how fast they are dancing. Heat ice enough, and the particles break their grid to flow as liquid water. Heat more, and they fly into gas!",
        "incident": "Steam engines powered the industrial revolution, but engineers constantly suffered catastrophic boiler explosions because they didn't understand latent heat: adding heat to boiling water doesn't increase temperature; it converts liquid bonds into high-pressure vapor expansion!",
        "theory_title": "Characteristics of Particles & States of Matter",
        "theory_body": """
        • <strong>Spaces between particles:</strong> Solid &lt; Liquid &lt; Gas<br>
        • <strong>Force of attraction:</strong> Solid &gt; Liquid &gt; Gas<br>
        • <strong>Diffusion:</strong> Spontaneous intermixing of particles on their own. Rate increases with temperature!<br>
        • <strong>Sublimation:</strong> Direct solid to gas without liquid phase (e.g. Camphor, Ammonium Chloride, Dry Ice CO₂).<br>
        • <strong>Latent Heat:</strong> Hidden heat absorbed during phase transition without temperature change! (Latent heat of fusion &amp; vaporization).
        """,
        "python_code": """# Simulating temperature during ice heating with Latent Heat
# Ice absorbs 334 J/g to melt at 0°C without warming up!
mass_ice_g = 50.0 # grams
latent_heat_fusion = 334.0 # J/g
specific_heat_water = 4.184 # J/g°C

heat_to_melt = mass_ice_g * latent_heat_fusion
heat_to_warm_to_50C = mass_ice_g * specific_heat_water * 50.0

print(f"★ Energy needed to melt {mass_ice_g}g ice at 0°C: {heat_to_melt:,.0f} Joules")
print(f"★ (During this phase, temperature stays locked at 0°C!)")
print(f"★ Energy to warm melted water to 50°C: {heat_to_warm_to_50C:,.0f} Joules")
print(f"★ Total Heat Supplied: {heat_to_melt + heat_to_warm_to_50C:,.0f} Joules")
""",
        "trap": "Steam at 100°C causes much more severe burns than boiling water at 100°C! Why? Because steam carries extra latent heat of vaporization (2260 J/g) released when it condenses on skin!",
        "quiz_q": "Why does a desert room cooler cool better on a hot, dry day?",
        "quiz_opts": [
            ("Because low humidity increases the rate of evaporation, which absorbs heat", True, "Spot on! Evaporation causes cooling, and dry air accelerates evaporation dramatically."),
            ("Because hot air contains more cold molecules", False, "Scientifically impossible."),
            ("Because water refuses to evaporate on dry days", False, "Opposite of reality.")
        ],
        "xp": 130
    },
    {
        "id": "c9_sci_03",
        "path": "modules/class9/science/ch03_atoms_and_molecules.html",
        "gradeDisplay": "Class 9",
        "subject": "Science (Chemistry)",
        "chapterNumber": "Chapter 03",
        "title": "Atoms and Molecules: The Recipe of the Universe",
        "eli5": "Dalton proved that chemistry is cooking with strict integer recipes: you cannot combine 1.5 atoms of oxygen, only whole atoms! And 6.022 × 10²³ is the universal baker's dozen: 1 mole of carbon atoms weighs exactly 12 grams on a bathroom scale.",
        "incident": "In ancient alchemy, people tried turning lead into gold by boiling urine and sulfur. Antoine Lavoisier ended 2,000 years of magical thinking by sealing reactions in airtight flasks and proving that total mass before always equals total mass after!",
        "theory_title": "The Mole Concept & Chemical Formulas",
        "theory_body": """
        • <strong>Law of Conservation of Mass:</strong> Mass can neither be created nor destroyed in a chemical reaction.<br>
        • <strong>Law of Definite Proportions:</strong> In a chemical substance, elements are always present in definite proportions by mass (e.g. Water is always 1:8 Hydrogen to Oxygen by mass).<br>
        • <strong>Atomic Mass Unit (u):</strong> 1/12th the mass of one Carbon-12 atom.<br>
        • <strong>1 Mole:</strong> \\(6.022 \\times 10^{23}\\) particles (Avogadro Constant \\(N_A\\)).<br>
        • <strong>Formula:</strong> Moles \\(n = \\frac{\\text{Given Mass } m}{\\text{Molar Mass } M} = \\frac{\\text{Number of Particles } N}{N_A}\\).
        """,
        "python_code": """# Mole and Particle Counter in Python
N_A = 6.022e23 # Avogadro constant

# How many molecules in a glass of water (250 grams)?
mass_water_g = 250.0
molar_mass_h2o = 2*1.008 + 16.0 # 18.016 g/mol

moles_water = mass_water_g / molar_mass_h2o
molecules = moles_water * N_A

print(f"★ Glass of water: {mass_water_g}g")
print(f"★ Number of moles: {moles_water:.2f} moles")
print(f"★ Total H₂O molecules: {molecules:.3e}")
print(f"★ There are more water molecules in your glass than stars in the observable universe!")
""",
        "trap": "Do not confuse Molar Mass in grams (g) with Molecular Mass in unified mass (u)! For water: 1 molecule weighs 18 u, but 1 mole of water weighs 18 grams!",
        "quiz_q": "What is the mass of 0.5 moles of Oxygen gas (O₂)?",
        "quiz_opts": [
            ("16 grams", True, "Spot on! Molar mass of O₂ = 2 * 16 = 32 g/mol. Mass = 0.5 * 32 = 16g."),
            ("8 grams", False, "Wrong! Oxygen gas is diatomic O₂, not atomic O."),
            ("32 grams", False, "Wrong! That is 1.0 mole.")
        ],
        "xp": 140
    },
    {
        "id": "c9_sci_05",
        "path": "modules/class9/science/ch05_cell_unit_of_life.html",
        "gradeDisplay": "Class 9",
        "subject": "Science (Biology)",
        "chapterNumber": "Chapter 05",
        "title": "The Fundamental Unit of Life: Cell City Architecture",
        "eli5": "Every plant, animal, and human is a massive colony of trillions of microscopic living machines called cells. Each cell is a cyberpunk megacity: the Nucleus is City Hall, Mitochondria are power plants, Ribosomes are factories, and the Cell Membrane is the border security!",
        "incident": "In 1665, Robert Hooke examined a thin slice of bottle cork under a primitive magnifying glass. He saw dead empty honeycomb compartments and named them 'cells' (from Latin cella: little monastery rooms). It took 170 more years to realize those little boxes are the foundation of all life on Earth!",
        "theory_title": "Cell Organelles & Diffusion vs Osmosis",
        "theory_body": """
        • <strong>Plasma Membrane:</strong> Selectively permeable lipid-protein bilayer.<br>
        • <strong>Osmosis:</strong> Movement of water molecules from high water concentration (dilute) to low water concentration across a semi-permeable membrane.<br>
        • <strong>Hypotonic Solution:</strong> Water rushes into cell -> Swells and may burst.<br>
        • <strong>Hypertonic Solution:</strong> Water leaves cell -> Cell shrinks (Plasmolysis in plant cells).<br>
        • <strong>Mitochondria:</strong> Powerhouse of the cell, generates ATP (Adenosine Triphosphate). Has its own DNA and ribosomes!<br>
        • <strong>Lysosomes:</strong> 'Suicide bags' filled with digestive enzymes.
        """,
        "python_code": """# Simulating Osmosis in Plant vs Animal cells
def simulate_osmosis(sol_type):
    if sol_type == "hypotonic":
        animal = "Absorbs water rapidly -> SWELLS and BURSTS (Lysis)!"
        plant = "Absorbs water -> Cell wall creates turgor pressure -> TURGID & HEALTHY"
    elif sol_type == "hypertonic":
        animal = "Loses water -> SHRINKS and crenates"
        plant = "Loses water -> Cytoplasm pulls away from wall -> PLASMOLYZED"
    else:
        animal = "Equal exchange -> Normal isotonic state"
        plant = "Equal exchange -> Flaccid"
    return animal, plant

print("★ Testing Hypotonic (pure water) bath:")
a_res, p_res = simulate_osmosis("hypotonic")
print("  Animal cell:", a_res)
print("  Plant cell: ", p_res)
""",
        "trap": "Why don't plant cells burst in hypotonic pure water like animal red blood cells do? Because plants have a rigid cellulose CELL WALL that exerts turgor pressure resisting the osmotic expansion!",
        "quiz_q": "Which organelle is famously known as the 'Suicide Bag' of the cell?",
        "quiz_opts": [
            ("Lysosome", True, "Correct! When cell metabolism fails, lysosomes rupture and their powerful hydrolytic enzymes digest the cell itself."),
            ("Mitochondria", False, "Wrong! That is the powerhouse of the cell."),
            ("Golgi Apparatus", False, "Wrong! Golgi packages and dispatches proteins.")
        ],
        "xp": 130
    },
    {
        "id": "c10_math_01",
        "path": "modules/class10/math/ch01_real_numbers.html",
        "gradeDisplay": "Class 10",
        "subject": "Mathematics",
        "chapterNumber": "Chapter 01",
        "title": "Real Numbers: The Prime Factorization DNA",
        "eli5": "Every composite integer in the universe has a unique fingerprint made of prime numbers multiplied together. Just like you can break any molecule down to atomic elements, 60 = 2² × 3 × 5. There is no other prime combo on Earth that equals 60!",
        "incident": "Modern 256-bit RSA internet encryption protects every banking transaction and password on Earth using the Fundamental Theorem of Arithmetic: multiplying two huge 300-digit primes takes 1 microsecond, but factoring their product back into primes takes 10,000 supercomputer years!",
        "theory_title": "Fundamental Theorem of Arithmetic & Irrationality Proofs",
        "theory_body": """
        • <strong>Fundamental Theorem of Arithmetic:</strong> Every composite number can be expressed as a product of primes, and this factorization is unique apart from the order of factors.<br>
        • <strong>HCF & LCM Relation:</strong> For any two positive integers a and b:<br>
        \\(\\text{HCF}(a, b) \\times \\text{LCM}(a, b) = a \\times b\\)<br>
        • <strong>Proving \\(\\sqrt{2}\\) is Irrational:</strong> Proof by contradiction. Assume \\(\\sqrt{2} = p/q\\) (coprime). Squaring gives \\(2q^2 = p^2\\), meaning \\(p\\) is divisible by 2. Setting \\(p = 2k\\) yields \\(q\\) also divisible by 2. This contradicts coprimality, proving \\(\\sqrt{2}\\) must be irrational!
        """,
        "python_code": """# Prime Factorization & HCF / LCM Verifier
import math

def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors

a, b = 96, 404
hcf = math.gcd(a, b)
lcm = (a * b) // hcf

print(f"Number A = {a} -> Prime Factors: {prime_factors(a)}")
print(f"Number B = {b} -> Prime Factors: {prime_factors(b)}")
print(f"★ HCF({a}, {b}) = {hcf}")
print(f"★ LCM({a}, {b}) = {lcm}")
print(f"★ Verification: HCF * LCM = {hcf * lcm} == A * B = {a * b} -> {hcf * lcm == a * b}")
""",
        "trap": "The rule HCF(a, b) × LCM(a, b) = a × b holds ONLY for TWO numbers! It is FALSE for three numbers a, b, c!",
        "quiz_q": "If HCF(306, 657) = 9, what is LCM(306, 657)?",
        "quiz_opts": [
            ("22,338", True, "Spot on! LCM = (306 * 657) / 9 = 201,042 / 9 = 22,338."),
            ("2,233", False, "Missing a digit."),
            ("19,540", False, "Incorrect calculation.")
        ],
        "xp": 130
    },
    {
        "id": "c10_math_08",
        "path": "modules/class10/math/ch08_trigonometry.html",
        "gradeDisplay": "Class 10",
        "subject": "Mathematics",
        "chapterNumber": "Chapter 08",
        "title": "Introduction to Trigonometry: The Magic Ratios",
        "eli5": "No matter how huge or microscopic a right-angled triangle is, if its angle is 30°, its opposite side is ALWAYS exactly 1/2 of its hypotenuse! Sine, Cosine, and Tangent are universal ratio conversion keys that let you calculate skyscraper heights from the sidewalk.",
        "incident": "Ancient Greek astronomer Eratosthenes measured the entire circumference of planet Earth in 240 BC with 99% accuracy using nothing more than a vertical stick in Alexandria, its shadow angle (7.2°), and basic trigonometry!",
        "theory_title": "The Six Trigonometric Ratios & Identity",
        "theory_body": """
        • In a right triangle with angle \\(\\theta\\):<br>
        \\(\\sin \\theta = \\frac{\\text{Opposite}}{\\text{Hypotenuse}}\\), \\(\\cos \\theta = \\frac{\\text{Adjacent}}{\\text{Hypotenuse}}\\), \\(\\tan \\theta = \\frac{\\sin \\theta}{\\cos \\theta} = \\frac{\\text{Opposite}}{\\text{Adjacent}}\\)<br>
        • Reciprocals: \\(\\csc \\theta = \\frac{1}{\\sin \\theta}\\), \\(\\sec \\theta = \\frac{1}{\\cos \\theta}\\), \\(\\cot \\theta = \\frac{1}{\\tan \\theta}\\)<br>
        • Standard Values: \\(\\sin 30^\\circ = 1/2\\), \\(\\sin 45^\\circ = 1/\\sqrt{2}\\), \\(\\sin 60^\\circ = \\sqrt{3}/2\\)<br>
        • <strong>The King Identity:</strong> \\(\\sin^2 \\theta + \\cos^2 \\theta = 1\\) (Pythagoras theorem on the unit circle!)
        """,
        "python_code": """# Trigonometry Table Generator in Python
import math

angles_deg = [0, 30, 45, 60, 90]
print(f"{'Angle':<8} {'sin(θ)':<10} {'cos(θ)':<10} {'tan(θ)':<10} {'sin²+cos²'}")
print("-" * 48)

for deg in angles_deg:
    rad = math.radians(deg)
    s = math.sin(rad)
    c = math.cos(rad)
    t = math.tan(rad) if deg != 90 else float('inf')
    pythagoras = s**2 + c**2
    t_str = f"{t:.3f}" if t != float('inf') else "Undefined"
    print(f"{deg:>3}°     {s:<10.3f} {c:<10.3f} {t_str:<10} {pythagoras:.1f}")
""",
        "trap": "sin(A + B) is NOT equal to sin A + sin B! Trigonometric functions are NOT algebraic multiplication factors!",
        "quiz_q": "What is the value of (sin² 30° + cos² 30°)?",
        "quiz_opts": [
            ("1", True, "Correct! By universal identity sin²θ + cos²θ is always equal to 1 for any angle θ!"),
            ("1/2", False, "Wrong! Check the fundamental identity."),
            ("√3/2", False, "Wrong.")
        ],
        "xp": 150
    },
    {
        "id": "c10_sci_08",
        "path": "modules/class10/science/ch08_heredity_evolution.html",
        "gradeDisplay": "Class 10",
        "subject": "Science (Biology)",
        "chapterNumber": "Chapter 08",
        "title": "Heredity: Mendel's Pea Plant Code & Sex Determination",
        "eli5": "You inherit two copies of every instruction manual (gene): one from Mom, one from Dad. Some instructions are loud and bossy (Dominant), while others are shy (Recessive). Gregor Mendel bred garden peas and proved that inheritance isn't a blurry paint mix: it is digital genetic tokens passing intact across generations!",
        "incident": "Before Mendel, Darwin and 19th-century biologists believed in 'blending inheritance' (like mixing black and white paint into gray). But if traits blended, unique mutations would dilute to zero in 3 generations, and evolution would be mathematically impossible! Mendel's digital discrete alleles rescued evolutionary science.",
        "theory_title": "Monohybrid Cross & Sex Determination",
        "theory_body": """
        • <strong>Genotype:</strong> The genetic composition (e.g. TT, Tt, tt).<br>
        • <strong>Phenotype:</strong> The observable physical trait (e.g. Tall, Dwarf).<br>
        • <strong>F₁ Generation:</strong> Crossing pure Tall (TT) with pure Dwarf (tt) produces 100% Tt (All Phenotypically Tall).<br>
        • <strong>F₂ Generation:</strong> Selfing Tt × Tt gives 3 Tall : 1 Dwarf (Phenotypic) and 1 TT : 2 Tt : 1 tt (Genotypic).<br>
        • <strong>Human Sex Determination:</strong> Females have XX, Males have XY. 50% sperm carry X, 50% carry Y. The father's sperm determines the biological sex of the child!
        """,
        "python_code": """# Simulating 10,000 Mendel Pea Plant crosses with random meiosis
import random

gametes = ['T', 't']
f2_offspring = []

for _ in range(10000):
    p1 = random.choice(gametes)
    p2 = random.choice(gametes)
    f2_offspring.append(''.join(sorted([p1, p2])))

tall_count = sum(1 for o in f2_offspring if 'T' in o)
dwarf_count = len(f2_offspring) - tall_count
ratio = tall_count / dwarf_count

print("★ Simulated 10,000 F2 pea plant fertilizations:")
print(f"★ Tall plants (TT + Tt): {tall_count}")
print(f"★ Dwarf plants (tt):     {dwarf_count}")
print(f"★ Measured Ratio: {ratio:.2f} : 1.0 (Theoretical: 3.0 : 1.0)")
""",
        "trap": "In humans, who genetically determines whether the baby will be a boy or girl? The FATHER! Mother always contributes an X chromosome; father randomly contributes either an X (giving girl XX) or a Y (giving boy XY)!",
        "quiz_q": "What is the phenotypic ratio of Mendel's dihybrid cross in the F₂ generation?",
        "quiz_opts": [
            ("9 : 3 : 3 : 1", True, "Spot on! 9 Round Yellow : 3 Round Green : 3 Wrinkled Yellow : 1 Wrinkled Green!"),
            ("3 : 1", False, "Wrong! 3:1 is for a MONOHYBRID cross."),
            ("1 : 2 : 1", False, "Wrong! That is the monohybrid GENOTYPIC ratio.")
        ],
        "xp": 150
    },
    {
        "id": "c10_soc_09",
        "path": "modules/class10/social/ch09_federalism.html",
        "gradeDisplay": "Class 10",
        "subject": "Social Science (Civics)",
        "chapterNumber": "Pol Sci 02",
        "title": "Federalism: The Architecture of Power Sharing",
        "eli5": "Imagine running a joint family: if grandpa decides what curry to cook, what clothes you wear, and what time you brush your teeth, everyone rebels! Federalism divides authority: big shared matters (family security and bank accounts) go to the central level, while personal bedroom decisions stay with the individual states.",
        "incident": "In 1947, neighboring countries like Sri Lanka concentrated all power in the Sinhala central majority, leading to 30 years of devastating civil war. India chose linguistic federalism and decentralized power, keeping a diverse subcontinent united and democratic!",
        "theory_title": "The Three Constitutional Lists (Article 246)",
        "theory_body": """
        • <strong>Union List (97+ subjects):</strong> National importance (Defense, Foreign Affairs, Banking, Currency). Only Union Parliament can legislate.<br>
        • <strong>State List (66 subjects):</strong> Regional importance (Police, Trade, Commerce, Agriculture, Prisons). Only State legislatures legislate.<br>
        • <strong>Concurrent List (47 subjects):</strong> Shared importance (Education, Forests, Trade Unions, Marriage). Both Center and States can legislate. If laws conflict, Union law prevails!<br>
        • <strong>Residuary Powers:</strong> Matters that didn't exist in 1950 (Cyber law, AI, Software) go to the Union Government.
        """,
        "python_code": """# Federal Jurisdiction Resolver in Python
def get_jurisdiction(subject):
    union_list = ["defense", "foreign affairs", "currency", "banking", "atomic energy"]
    state_list = ["police", "agriculture", "prisons", "local government", "public health"]
    concurrent_list = ["education", "forests", "marriage", "trade unions"]
    
    sub = subject.lower()
    if sub in union_list:
        return "Union Government has exclusive legislative authority"
    elif sub in state_list:
        return "State Government has exclusive legislative authority"
    elif sub in concurrent_list:
        return "Concurrent: Both can legislate (Union prevails on conflict)"
    else:
        return "Residuary Power -> Vested in the Union Government (Article 248)"

queries = ["Defense", "Police", "Education", "Artificial Intelligence"]
for q in queries:
    print(f"★ Subject '{q}': {get_jurisdiction(q)}")
""",
        "trap": "Is India a 'Federation of States'? The Constitution of India NEVER uses the word 'Federation'! Article 1 states: 'India, that is Bharat, shall be a Union of States' (Holding together federation).",
        "quiz_q": "Which level of government legislates on 'Residuary Subjects' like Cyber Law in India?",
        "quiz_opts": [
            ("Union Government only", True, "Correct! Under Article 248, all subjects not mentioned in any of the 3 lists belong exclusively to the Union Government."),
            ("State Governments only", False, "Wrong!"),
            ("Both equally with state veto", False, "Wrong!")
        ],
        "xp": 150
    }
]

HTML_TEMPLATE = """<!DOCTYPE html>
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
        <span class="brand-tagline">{gradeDisplay} {subject} · {chapterNumber}</span>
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
      <div class="lesson-breadcrumbs">{gradeDisplay} &gt; {subject} &gt; {chapterNumber}</div>
      <h1 class="lesson-title">{title}</h1>
      <div class="lesson-meta">
        <div class="lesson-meta-item">⏱️ 15 min read &amp; sim</div>
        <div class="lesson-meta-item">🌟 Earn +{xp} XP</div>
        <div class="lesson-meta-item">🐍 In-Browser Python Sandbox</div>
      </div>
    </div>

    <!-- ELI5 Hook -->
    <div class="eli5-box">
      <div class="eli5-tag">Explain Like I'm 5</div>
      <div class="eli5-title">The Intuition Hook</div>
      <p style="color: var(--ink-secondary); line-height: 1.6; margin: 0;">
        {eli5}
      </p>
    </div>

    <!-- What Broke Without This -->
    <div class="incident-box">
      <div class="incident-tag">What Broke Without This? (The Real-World Crisis)</div>
      <p style="color: #fecdd3; line-height: 1.6; margin: 0;">
        {incident}
      </p>
    </div>

    <!-- Core Theory -->
    <h2 style="color: #fff; font-size: 1.6rem; margin: 2rem 0 1rem;">1. {theory_title}</h2>
    <div style="background: var(--panel); border: 1px solid var(--card-border); border-radius: var(--radius-md); padding: 1.5rem; margin: 1.5rem 0; line-height: 1.8;">
      {theory_body}
    </div>

    <!-- Live Pyodide Python Experiment Lab -->
    <h2 style="color: #fff; font-size: 1.6rem; margin: 2.5rem 0 1rem;">2. Live Python Lab: Interactive First-Principles Simulation</h2>

    <div class="code-sandbox-card">
      <div class="sandbox-header">
        <div class="sandbox-title-group">
          <span>🐍 Pyodide In-Browser Execution Sandbox</span>
        </div>
        <div class="sandbox-controls">
          <button class="run-code-btn" id="run-py-btn">▶ Run Code</button>
        </div>
      </div>
      <div class="sandbox-body">
        <textarea class="code-editor-area" id="py-code" rows="14">{python_code}</textarea>
        <div class="terminal-output-pane" id="py-output">
          <span class="pyodide-status">Click "Run Code" to execute Python in WebAssembly...</span>
        </div>
      </div>
    </div>

    <!-- Trap Alert Box -->
    <div class="trap-box">
      <div style="font-family: var(--font-mono); font-size: 0.78rem; font-weight: 800; color: var(--purple); margin-bottom: 0.4rem;">
        ⚠️ BOARD EXAM TRAP
      </div>
      <p style="font-size: 0.95rem; color: #e9d5ff; line-height: 1.6; margin: 0;">
        {trap}
      </p>
    </div>

    <!-- Checkpoint Quiz -->
    <div class="quiz-box">
      <div class="quiz-header">
        <span class="quiz-tag">🎯 Checkpoint Quiz (Earn +50 XP)</span>
      </div>
      <div class="quiz-question">
        {quiz_q}
      </div>
      <div class="quiz-options">
        {quiz_options_html}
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
        window.GyataState.addXP(50, 'Answered Quiz correctly');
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

def generate_lessons():
    for data in LESSONS_DATA:
        full_path = os.path.join(BASE_DIR, data["path"])
        os.makedirs(os.path.dirname(full_path), exist_ok=True)

        opts_html = []
        for opt_text, is_correct, explanation in data["quiz_opts"]:
            correct_str = "true" if is_correct else "false"
            escaped_exp = explanation.replace("'", "\\'")
            opts_html.append(f"""        <div class="quiz-option" onclick="checkAnswer(this, {correct_str}, '{escaped_exp}')">
          {opt_text}
        </div>""")

        rendered = HTML_TEMPLATE.format(
            title=data["title"],
            gradeDisplay=data["gradeDisplay"],
            subject=data["subject"],
            chapterNumber=data["chapterNumber"],
            eli5=data["eli5"],
            incident=data["incident"],
            theory_title=data["theory_title"],
            theory_body=data["theory_body"],
            python_code=data["python_code"].strip(),
            trap=data["trap"],
            quiz_q=data["quiz_q"],
            quiz_options_html="\n".join(opts_html),
            module_id=data["id"],
            xp=data["xp"]
        )

        with open(full_path, "w", encoding="utf-8") as f:
            f.write(rendered)
        print(f"Generated: {data['path']}")

if __name__ == "__main__":
    generate_lessons()
