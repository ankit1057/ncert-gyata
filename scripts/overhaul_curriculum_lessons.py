#!/usr/bin/env python3
"""
NCERT Gyata Master Lesson Generator
Generates radical Feynman-style first-principles lessons across all 102 curriculum chapters
spanning Class 6 through Class 10 for Mathematics, Science, and Social Science.
"""

import os
import re

BASE_DIR = '/Users/mobile/Desktop/Dev/ncertGyata'
CURRICULUM_PATH = os.path.join(BASE_DIR, 'assets/js/curriculum_data.js')

with open(CURRICULUM_PATH, 'r', encoding='utf-8') as f:
    curriculum_text = f.read()

pattern = re.compile(
    r'id:\s*[\'\"](?P<id>[^\'\"]+)[\'\"].*?'
    r'grade:\s*[\'\"](?P<grade>[^\'\"]+)[\'\"].*?'
    r'gradeDisplay:\s*[\'\"](?P<gradeDisplay>[^\'\"]+)[\'\"].*?'
    r'subject:\s*[\'\"](?P<subject>[^\'\"]+)[\'\"].*?'
    r'chapterNumber:\s*[\'\"](?P<chapterNumber>[^\'\"]+)[\'\"].*?'
    r'title:\s*[\'\"](?P<title>[^\'\"]+)[\'\"].*?'
    r'eli5:\s*[\'\"](?P<eli5>[^\'\"]+)[\'\"].*?'
    r'summary:\s*[\'\"](?P<summary>[^\'\"]+)[\'\"].*?'
    r'path:\s*[\'\"](?P<path>[^\'\"]+)[\'\"].*?'
    r'xp:\s*(?P<xp>\d+)',
    re.DOTALL
)

chapters = [m.groupdict() for m in pattern.finditer(curriculum_text)]
print(f"Loaded {len(chapters)} chapters.")

def get_rich_content(ch):
    t = ch['title'].lower()
    cid = ch['id']
    subj = ch['subject']
    grade = ch['grade']

    # 1. GRAVITATION
    if 'gravitation' in t or 'gravity' in t:
        return {
            'title': "Why Doesn't the Moon Fall Down? It DOES Fall, Forever!",
            'body': "Imagine firing a cannon from Mount Everest. Fire slowly: the ball curves into the dirt. Fire faster: it lands hundreds of kilometers away. Fire at exactly 7.9 km/s: as the ball falls 5 meters toward Earth each second, the Earth's curved spherical horizon curves 5 meters away beneath it! The Moon is in a perpetual state of free-fall that never hits the floor—that is what an orbit is! And why do a bowling ball and a feather drop at the exact same rate in vacuum? Because the bowling ball has 100x more gravitational pull, BUT it also has 100x more mass (inertia) resisting movement. The two cancel out with 100% mathematical perfection: a = (G*M*m/r²) / m = G*M/r²!",
            'points': [
                "Newton's Universal Law of Gravitation: F = G · (m₁ · m₂) / r². Double the distance, pull drops to 1/4th (Inverse Square Law).",
                "Mass vs. Weight: Mass is your atom count (constant everywhere). Weight is the downward gravitational tug beneath your feet: W = m · g.",
                "Kepler's Orbits: Planets orbit in ellipses with the Sun at one focus; they sweep equal areas in equal times (speeding up at perihelion)."
            ],
            'code': """# Newton's Gravitation & Planetary Weight Calculator
G = 6.674e-11  # m^3 kg^-1 s^-2
earth_mass = 5.972e24 # kg
earth_radius = 6.371e6 # m
your_mass = 60.0 # kg

# Surface gravity: g = G * M / r^2
g_earth = (G * earth_mass) / (earth_radius ** 2)
weight_earth = your_mass * g_earth

print(f"★ Earth Surface Gravity g: {g_earth:.2f} m/s²")
print(f"★ Your Weight on Earth: {weight_earth:.1f} Newtons ({weight_earth/9.8:.1f} kg-force)")

worlds = {
    'Moon': {'mass': 7.342e22, 'radius': 1.737e6},
    'Mars': {'mass': 6.417e23, 'radius': 3.389e6},
    'Jupiter': {'mass': 1.898e27, 'radius': 6.991e7}
}

print("\\n★ Your Weight on Other Celestial Bodies:")
for name, data in worlds.items():
    g_w = (G * data['mass']) / (data['radius'] ** 2)
    w_w = your_mass * g_w
    print(f"  • {name:8s}: g = {g_w:6.2f} m/s² | Weight = {w_w:6.1f} N ({w_w/g_earth:4.1f}x Earth)")
""",
            'quiz_q': "If Earth's radius suddenly doubled while its mass remained unchanged, what would happen to your weight on the surface?",
            'opt_a': "Your weight would drop to 1/4th of what it is right now.",
            'opt_b': "Your weight would double because the Earth is twice as big.",
            'correct': 'A',
            'fb_good': "Brilliant! Because F = G*M*m/r², doubling radius r squares the denominator (2² = 4), reducing gravity to 1/4th!",
            'fb_bad': "Incorrect. Gravitation follows the inverse-square law F ∝ 1/r². Doubling distance cuts force by 4!",
            'lab': "../../../labs/3d_solar_gravitation.html"
        }

    # 2. MOTION & NEWTON'S LAWS
    elif 'motion' in t or 'force' in t or 'friction' in t:
        is_friction = 'friction' in t
        lab = "../../../labs/game_friction_force_c8.html" if is_friction else "../../../labs/game_parabola_artillery.html"
        return {
            'title': "Inertia: Things Just Keep Doing What They Were Doing!",
            'body': "Aristotle believed things only move if you keep pushing them. Galileo and Newton proved him dead wrong: in empty space, if you kick a rock, it travels forever in a straight line at constant speed without any engine or push! A Force does NOT create motion; a Force creates ACCELERATION (a change in speed or direction): F = m·a. Friction is just trillions of microscopic jagged mountain peaks cold-welding together as two surfaces slide!",
            'points': [
                "Newton's 1st Law (Inertia): Objects preserve their state of rest or uniform motion unless an external unbalanced force acts.",
                "Newton's 2nd Law: F = dp/dt = m · a. Force equals mass times acceleration.",
                "Newton's 3rd Law: For every action, there is an equal and opposite reaction. You cannot push a wall without the wall pushing you back with identical force.",
                "Friction Laws: Static friction locks the object (f_s ≤ μ_s · N); once it breaks free, kinetic friction resists sliding (f_k = μ_k · N)."
            ],
            'code': """# Kinematics: 3 Equations of Motion & Braking Dynamics
# v = u + a*t
# s = u*t + 0.5*a*t^2
# v^2 = u^2 + 2*a*s

u = 25.0  # Initial speed (25 m/s = 90 km/h)
a = -5.0  # Deceleration during emergency braking (-5 m/s^2)

t_stop = -u / a
s_stop = (u * t_stop) + (0.5 * a * (t_stop ** 2))

print(f"★ Vehicle Speed: {u} m/s ({u*3.6} km/h)")
print(f"★ Braking Deceleration: {a} m/s²")
print(f"★ Stopping Time: {t_stop:.2f} seconds")
print(f"★ Total Braking Distance: {s_stop:.2f} meters")

print("\\n★ Second-by-Second Flight/Braking Telemetry:")
for sec in range(int(t_stop) + 1):
    curr_v = u + a * sec
    curr_s = u * sec + 0.5 * a * (sec ** 2)
    print(f"  t = {sec}s : Velocity = {curr_v:4.1f} m/s | Distance Covered = {curr_s:5.1f} m")
""",
            'quiz_q': "When a bug hits the windshield of a speeding highway bus, which object experiences the greater impact force?",
            'opt_a': "Both experience the EXACT SAME force (Newton's 3rd Law: Action = Reaction).",
            'opt_b': "The bug experiences far more force because it gets squashed.",
            'correct': 'A',
            'fb_good': "Spot on! The forces are 100% equal and opposite. The bug squashes only because its tiny mass experiences massive acceleration (a = F/m).",
            'fb_bad': "Incorrect. Newton's 3rd Law states forces are always strictly equal in magnitude between interacting bodies.",
            'lab': lab
        }

    # 3. CHEMICAL REACTIONS & EQUATIONS
    elif 'chemical reaction' in t or 'balancing' in t or 'displacement' in t or 'chemical changes' in t:
        return {
            'title': "Chemistry is Just Atomic Square-Dancing!",
            'body': "Chemical reactions never create or destroy a single atom. You cannot conjure carbon out of nothing, and you cannot delete oxygen into the void. The Law of Conservation of Mass is absolute: every atom that enters the reaction on the left side MUST exit on the right side. They simply break old chemical bonds and snap together with new partners into lower-energy, more stable combinations!",
            'points': [
                "Conservation of Mass: Total mass of reactants = Total mass of products. This is why equations MUST be balanced.",
                "Types of Reactions: Combination (A + B → AB), Decomposition (AB → A + B), Displacement (Zn + CuSO₄ → ZnSO₄ + Cu), Double Displacement (Precipitation).",
                "Redox (Reduction & Oxidation): Oxidation is loss of electrons or gain of oxygen; Reduction is gain of electrons or loss of oxygen (OIL RIG: Oxidation Is Loss, Reduction Is Gain)."
            ],
            'code': """# Chemical Equation Stoichiometry & Mass Conservation
# Reaction: 2 H2 + O2 -> 2 H2O

M_H = 1.008  # g/mol
M_O = 16.000 # g/mol

molar_H2 = 2 * M_H
molar_O2 = 2 * M_O
molar_H2O = 2 * M_H + M_O

print("=== REACTION: 2 H₂ + O₂ ➔ 2 H₂O ===")
# 2 moles H2 + 1 mole O2 -> 2 moles H2O
reactants_mass = (2 * molar_H2) + (1 * molar_O2)
products_mass = (2 * molar_H2O)

print(f"★ Mass of Reactants: {reactants_mass:.4f} grams")
print(f"★ Mass of Products:  {products_mass:.4f} grams")
print(f"★ Mass Difference:   {abs(reactants_mass - products_mass):.8f} grams")
print("★ Invariant Confirmed: 100% Conservation of Mass Holds!")
""",
            'quiz_q': "Why must every chemical equation be balanced?",
            'opt_a': "Because atoms cannot be created or destroyed in chemical reactions (Law of Conservation of Mass).",
            'opt_b': "To ensure that the chemical products remain completely transparent.",
            'correct': 'A',
            'fb_good': "Correct! The universe never loses a single atom. What enters as reactants must exit as products.",
            'fb_bad': "Incorrect. Balancing reflects the fundamental conservation of mass and atomic identity.",
            'lab': "../../../labs/game_chemical_balancer.html"
        }

    # 4. ATOMIC STRUCTURE & MATTER
    elif 'atom' in t or 'matter' in t or 'substance' in t or 'pure' in t:
        return {
            'title': "The Universe is Built of Indivisible Lego Studs!",
            'body': "Richard Feynman said: If all scientific knowledge were lost in a cataclysm, the single most important sentence to pass on is: 'All things are made of atoms—little particles that move around in perpetual motion, attracting each other when close, but repelling upon being squeezed together.' An atom is 99.999999999999% empty space! If the nucleus were a cricket ball on a stadium pitch, the electrons would be tiny gnats buzzing in the outer grandstands!",
            'points': [
                "Subatomic Architecture: Protons (+1) and Neutrons (0) packed in dense nucleus; Electrons (-1) orbiting in quantized shells.",
                "Bohr-Bury Orbit Rule: Shells hold a maximum of 2n² electrons (K=2, L=8, M=18, N=32).",
                "Valency: Atoms crave filled outer shells (the Octet Rule). They bond to reach the low-energy noble gas state."
            ],
            'code': """# Bohr-Bury Electron Configuration Calculator
def get_electron_configuration(z):
    capacities = [2, 8, 18, 32]
    config = []
    remaining = z
    for cap in capacities:
        if remaining <= 0:
            break
        # Outermost shell cannot exceed 8 electrons
        allocated = min(remaining, cap if len(config) < 2 else min(remaining, 8))
        config.append(allocated)
        remaining -= allocated
    return config

elements = [
    ('Hydrogen', 1), ('Helium', 2), ('Carbon', 6), 
    ('Oxygen', 8), ('Sodium', 11), ('Chlorine', 17), ('Argon', 18)
]

print("=== BOHR-BURY ELECTRON SHELLS ===")
for name, z in elements:
    cfg = get_electron_configuration(z)
    valence = cfg[-1]
    print(f"★ {name:10s} (Z={z:2d}) : Shells {cfg} | Valence Electrons = {valence}")
""",
            'quiz_q': "Why did Rutherford's alpha scattering experiment prove that an atom is mostly empty space?",
            'opt_a': "Because over 99.9% of alpha particles passed straight through the gold foil with zero deflection.",
            'opt_b': "Because the gold foil dissolved into positive fluid upon contact.",
            'correct': 'A',
            'fb_good': "Spot on! If atoms were solid clouds, every alpha particle would deflect. Only 1 in 20,000 bounced back from the tiny nucleus!",
            'fb_bad': "Incorrect. The proof was that almost all alpha particles flew completely unimpeded.",
            'lab': "../../../labs/3d_bohr_atom.html"
        }

    # 5. ELECTRICITY & CIRCUITS
    elif 'electric' in t or 'circuit' in t or 'current' in t:
        return {
            'title': "Electricity is Just a Busy Crowded Highway of Electrons!",
            'body': "Electrons are already resting inside every copper wire on Earth. A battery doesn't create electricity; a battery is a chemical electron water-pump! Voltage (V) is the pressure of the pump. Current (I) is the number of electrons rushing past per second (1 Ampere = 6.24 × 10¹⁸ electrons per second!). Resistance (R) is the copper atoms bumping into the electrons, turning electrical kinetic energy into heat and light (P = I²R)!",
            'points': [
                "Ohm's Law: V = I · R. Double the voltage push, and current doubles. Double the resistance, and current halves.",
                "Series Wiring: Single shared loop. R_eq = R₁ + R₂. If one lamp burns out, the entire circuit is broken.",
                "Parallel Wiring: Split independent branches. 1/R_eq = 1/R₁ + 1/R₂. Each branch gets full 220V voltage.",
                "Joule's Heating Law: Heat produced H = I² · R · t. This powers toasters, geysers, and safety fuses."
            ],
            'code': """# Nodal Circuit Solver: Series vs. Parallel Analysis
voltage = 12.0  # Volts
r1 = 4.0        # Ohms (Bulb 1)
r2 = 6.0        # Ohms (Bulb 2)

# Series: R_eq = R1 + R2
r_ser = r1 + r2
i_ser = voltage / r_ser
p_ser = (i_ser ** 2) * r_ser

# Parallel: 1/R_eq = 1/R1 + 1/R2
r_par = (r1 * r2) / (r1 + r2)
i_par = voltage / r_par
p_par = (voltage ** 2) / r_par

print("=== SERIES CIRCUIT ===")
print(f"★ Equivalent Resistance: {r_ser:.1f} Ω")
print(f"★ Total Current:         {i_ser:.2f} A")
print(f"★ Total Power:           {p_ser:.1f} W")

print("\\n=== PARALLEL CIRCUIT ===")
print(f"★ Equivalent Resistance: {r_par:.2f} Ω (Lower than either bulb alone!)")
print(f"★ Total Current:         {i_par:.2f} A")
print(f"★ Total Power:           {p_par:.1f} W")
print(f"★ Parallel Advantage:    {p_par/p_ser:.1f}x more total light produced!")
""",
            'quiz_q': "Why are home appliances always wired in parallel rather than in series?",
            'opt_a': "In parallel, every appliance receives the full 220V voltage and operates independently with its own switch.",
            'opt_b': "In parallel, electricity flows backwards into the grid to lower bills.",
            'correct': 'A',
            'fb_good': "Correct! Parallel circuits guarantee equal rated voltage and allow devices to turn on/off independently.",
            'fb_bad': "Incorrect. Parallel wiring ensures independent appliance operation and uniform supply voltage.",
            'lab': "../../../labs/3d_electric_circuit.html"
        }

    # 6. LIGHT, REFLECTION, PRISM, EYE
    elif 'light' in t or 'eye' in t or 'prism' in t or 'reflection' in t or 'refraction' in t:
        is_eye = 'eye' in t
        lab = "../../../labs/3d_human_eye_optics.html" if is_eye else "../../../labs/3d_light_prism.html"
        return {
            'title': "Light: Photons are Lazy Speedrunners!",
            'body': "Fermat's Principle of Least Time governs optics: light always travels the path that takes the LEAST TIME! In empty space, a straight line is fastest. But when light enters glass or water, it slows down. To minimize total travel time, the ray bends at the boundary—this is Snell's Law (n₁·sin θ₁ = n₂·sin θ₂). A prism splits white light into a rainbow because high-frequency violet light jiggles closer to the glass atom resonance, slowing down and bending sharper than red light!",
            'points': [
                "Law of Reflection: Angle of incidence = Angle of reflection (∠i = ∠r).",
                "Snell's Law: n₁ · sin(θ₁) = n₂ · sin(θ₂). Light bends toward normal when entering a denser medium.",
                "Dispersion: Violet bends the most, Red bends the least (VIBGYOR).",
                "Vision Correction: Myopia (eyeball too long, focus before retina) is cured by concave lens; Hypermetropia (focus behind retina) by convex lens."
            ],
            'code': """# Snell's Law Refraction & Optical Deviation Calculator
import math

n_air = 1.0003
n_glass = 1.52

incident_angles = [15, 30, 45, 60, 75]
print("=== SNELL'S LAW: Light Entering Glass (n=1.52) ===")

for deg in incident_angles:
    rad = math.radians(deg)
    sin_theta2 = (n_air / n_glass) * math.sin(rad)
    theta2_rad = math.asin(sin_theta2)
    theta2_deg = math.degrees(theta2_rad)
    deviation = deg - theta2_deg
    print(f"★ Incident θ1 = {deg:2d}° ➔ Refracted θ2 = {theta2_deg:5.2f}° | Ray Bends By {deviation:4.2f}°")
""",
            'quiz_q': "When a ray of white light enters a triangular glass prism, which color bends through the greatest angle?",
            'opt_a': "Violet light (highest frequency, slows down most in glass).",
            'opt_b': "Red light (longest wavelength, bends most).",
            'correct': 'A',
            'fb_good': "Spot on! Violet light has the shortest wavelength and highest frequency, experiencing the highest refractive index in glass.",
            'fb_bad': "Incorrect. Violet light refracts the most, whereas red light refracts the least.",
            'lab': lab
        }

    # 7. QUADRATICS & POLYNOMIALS
    elif 'quadratic' in t or 'polynomial' in t or 'parabola' in t:
        return {
            'title': "Quadratics: The Shape of Gravity and Flight",
            'body': "Whenever nature multiplies a quantity by itself (x²), a curve appears. Throw any ball: sideways motion is steady (x ∝ t), but gravity accelerates downward (y ∝ t²). Combine them and you get y = ax² + bx + c—the parabola! The famous quadratic formula x = (-b ± √(b² - 4ac)) / 2a isn't random algebra; it simply finds the exact two roots where the ball touches the ground (y = 0)!",
            'points': [
                "Standard Form: ax² + bx + c = 0 (with a ≠ 0).",
                "Discriminant D = b² - 4ac: D > 0 (two real roots), D = 0 (one repeated root at vertex), D < 0 (no real roots, curve never hits ground).",
                "Vertex / Apex: Highest or lowest point occurs at x = -b / (2a)."
            ],
            'code': """# Quadratic Equation Solver & Discriminant Visualizer
import math

def analyze_quadratic(a, b, c):
    print(f"\\n★ Equation: {a}x² + ({b})x + ({c}) = 0")
    D = b**2 - 4*a*c
    vertex_x = -b / (2*a)
    vertex_y = a*(vertex_x**2) + b*vertex_x + c
    print(f"  • Discriminant D: {D:.2f}")
    print(f"  • Apex / Vertex:  ({vertex_x:.2f}, {vertex_y:.2f})")
    
    if D > 0:
        x1 = (-b + math.sqrt(D)) / (2*a)
        x2 = (-b - math.sqrt(D)) / (2*a)
        print(f"  • Two Real Landing Roots: x1 = {x1:.2f}, x2 = {x2:.2f}")
    elif D == 0:
        print(f"  • Single Tangent Root: x = {vertex_x:.2f}")
    else:
        print(f"  • Complex Roots (No Real Landing)")

analyze_quadratic(-0.05, 1.2, 0) # Ballistic artillery
analyze_quadratic(1, -6, 9)      # Perfect square
""",
            'quiz_q': "If a cannonball follows height equation h(t) = -5t² + 30t, at what time does it land back on the ground?",
            'opt_a': "t = 6 seconds (factor: t(-5t + 30) = 0 ➔ t = 30/5 = 6s).",
            'opt_b': "t = 30 seconds.",
            'correct': 'A',
            'fb_good': "Brilliant! Factoring out t gives t(-5t + 30) = 0. Launch is at t=0, and landing is at t=6 seconds!",
            'fb_bad': "Incorrect. Factor -5t² + 30t = 0 => t = 0 (launch) or t = 6s (landing).",
            'lab': "../../../labs/game_parabola_artillery.html"
        }

    # 8. NUMBERS, INTEGERS & FRACTIONS
    elif 'number' in t or 'integer' in t or 'fraction' in t or 'decimal' in t or 'real number' in t or 'quantity' in t:
        return {
            'title': "Why Negative × Negative = Positive? The Film in Reverse!",
            'body': "Why does (-3) × (-4) = +12? Imagine watching a movie of a car driving in reverse (- speed). Now play that movie in rewind (- time)! A car driving backwards viewed in reverse rewind moves FORWARD! Numbers aren't dead symbols; they are directional vectors on an infinite number line.",
            'points': [
                "Hierarchy of Numbers: Natural (1,2,3..) ⊂ Whole (+0) ⊂ Integers (±) ⊂ Rationals (p/q) ⊂ Reals (+Irrationals like √2 and π).",
                "Fundamental Theorem of Arithmetic: Every composite integer can be factored uniquely as a product of primes.",
                "Irrational Numbers: Cannot be expressed as a ratio p/q; their decimal expansion never ends and never repeats."
            ],
            'code': """# Fundamental Theorem of Arithmetic: Unique Prime Factorization
def prime_factors(n):
    factors = []
    d = 2
    temp = n
    while temp > 1:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
        if d * d > temp:
            if temp > 1:
                factors.append(temp)
                break
    return factors

samples = [48, 90, 126, 360, 1024]
print("=== UNIQUE PRIME FACTORIZATIONS ===")
for num in samples:
    pf = prime_factors(num)
    print(f"★ {num:4d} = {' × '.join(map(str, pf))}")
""",
            'quiz_q': "Why is √2 considered an irrational number?",
            'opt_a': "Because it cannot be written as a simple fraction p/q of two integers.",
            'opt_b': "Because it is smaller than zero.",
            'correct': 'A',
            'fb_good': "Correct! An irrational number cannot be expressed as a ratio (fraction) of two integers.",
            'fb_bad': "Incorrect. Rational means expressible as a ratio p/q. √2 is irrational because no such integers exist.",
            'lab': "../../../labs/game_number_line_c6.html" if 'class6' in grade else ""
        }

    # 9. BIOLOGY, CELLS, GENETICS, LIFE PROCESSES
    elif 'cell' in t or 'life' in t or 'tissue' in t or 'heredity' in t or 'reproduce' in t or 'environment' in t or 'food' in t or 'coordination' in t:
        is_genetics = 'heredity' in t or 'reproduce' in t
        lab = "../../../labs/game_punnett_genetics.html" if is_genetics else ""
        return {
            'title': "Life is Nanotechnology Running in Liquid Water!",
            'body': "Every single living cell in your body is a hyper-complex automated metropolis. The cell membrane is a selective security border. Mitochondria are ATP coal-power plants. Ribosomes are molecular 3D printers assembling enzymes. DNA is an ancient digital operating system storing 3 billion letters of code. In heredity, Mendel proved traits are discrete packets (alleles): dominant alleles are loud megaphones, while recessive alleles are whispers!",
            'points': [
                "Cell Theory: All living organisms are made of cells; the cell is the structural and functional unit of life.",
                "Mendel's Laws: Alleles segregate independently. Crossing Tt × Tt yields a 3:1 phenotypic ratio (3 Tall : 1 Dwarf).",
                "Cellular Respiration: C₆H₁₂O₆ + 6 O₂ → 6 CO₂ + 6 H₂O + 38 ATP of chemical energy.",
                "Ecosystem Energy Flow: The 10% Rule—only 10% of energy captured in one trophic level transfers to the next."
            ],
            'code': """# Mendelian Genetics: Punnett Square Simulation
# Cross: Heterozygous Tall (Tt) x Heterozygous Tall (Tt)
p1 = ['T', 't']
p2 = ['T', 't']

offspring = []
for a1 in p1:
    for a2 in p2:
        offspring.append(''.join(sorted([a1, a2], key=lambda x: (x.islower(), x))))

counts = {}
for g in offspring:
    counts[g] = counts.get(g, 0) + 1

print("=== MENDELIAN MONOHYBRID CROSS (Tt × Tt) ===")
print("★ Offspring Genotypes:", offspring)
for g, c in counts.items():
    print(f"  • Genotype {g:2s}: {c}/4 ({(c/4)*100:.0f}%)")

tall = sum(c for g, c in counts.items() if 'T' in g)
dwarf = counts.get('tt', 0)
print(f"\\n★ Phenotypic Ratio: {tall} Tall : {dwarf} Dwarf (Classic 3:1 Ratio!)")
""",
            'quiz_q': "If two heterozygous brown-eyed parents (Bb × Bb) have a child, what is the exact probability the child has blue eyes (bb)?",
            'opt_a': "25% (1 in 4 chance: only the 'bb' combination produces blue eyes).",
            'opt_b': "50% (1 in 2 chance).",
            'correct': 'A',
            'fb_good': "Spot on! The 4 Punnett outcomes are BB, Bb, Bb, bb. Only bb (1 in 4 = 25%) exhibits the recessive blue trait.",
            'fb_bad': "Incorrect. Both parents must contribute the recessive 'b', which occurs with probability 1/2 × 1/2 = 1/4 (25%).",
            'lab': lab
        }

    # 10. SOCIAL SCIENCE, CIVICS, DEMOCRACY, ECONOMICS
    elif 'federalism' in t or 'democracy' in t or 'constitution' in t or 'economic' in t or 'money' in t or 'government' in t or 'rebel' in t or 'past' in t or 'earth' in t:
        is_federal = 'federalism' in t or 'power' in t or 'democracy' in t
        lab = "../../../labs/game_federalism_scale.html" if is_federal else ("../../../labs/3d_earth_space_c6.html" if 'earth' in t else "")
        return {
            'title': "Why Do We Divide Government? The Three-Legged Stool!",
            'body': "If one single ruler possesses the unchecked power to make laws, enforce laws, and judge citizens, tyranny is guaranteed. The Indian Constitution divides power both vertically (Union ↔ State ↔ Panchayats) and horizontally (Legislature ↔ Executive ↔ Judiciary). It is an engineered system of checks and balances where each branch restrains the others so freedom survives!",
            'points': [
                "Federalism: Sovereignty shared between the National Union and State Governments across Union, State, and Concurrent Lists.",
                "Separation of Powers: Legislature makes laws, Executive executes laws, independent Judiciary protects fundamental rights.",
                "Economic Sectors: Primary (Agriculture/Mining), Secondary (Industrial Manufacturing), Tertiary (IT, Services, Logistics).",
                "Money & Credit: Money solves the Barter System's 'double coincidence of wants' by acting as a universal medium of exchange."
            ],
            'code': """# Parliamentary Coalition Majority Calculator
# Lok Sabha Total Seats: 543 | Majority Threshold: 272

parties = {
    'National Coalition A': 240,
    'Regional Ally X': 20,
    'Regional Ally Y': 14,
    'Opposition Alliance': 269
}

majority_target = (543 // 2) + 1
coalition_total = parties['National Coalition A'] + parties['Regional Ally X'] + parties['Regional Ally Y']

print("=== LOK SABHA MAJORITY CALCULATOR ===")
print(f"★ Majority Mark Needed: {majority_target} seats")
print(f"★ Coalition Seats Sum:   {coalition_total} seats")

if coalition_total >= majority_target:
    margin = coalition_total - majority_target
    print(f"★ Stable Majority Achieved! Buffer margin: +{margin} seats.")
else:
    deficit = majority_target - coalition_total
    print(f"★ Hung Parliament! Coalition is short by {deficit} seats.")
""",
            'quiz_q': "Under the Indian Constitution, if a State law contradicts a Central Union law on a Concurrent List subject, which law prevails?",
            'opt_a': "The Central Union law prevails over the State law.",
            'opt_b': "Both laws are canceled immediately.",
            'correct': 'A',
            'fb_good': "Correct! Article 254 dictates that in cases of clash on the Concurrent list, the Union Parliament law overrides the State law.",
            'fb_bad': "Incorrect. The Union law holds constitutional supremacy on Concurrent matters.",
            'lab': lab
        }

    # 11. DEFAULT FALLBACK FOR ANY OTHER TOPIC
    return {
        'title': f"First Principles: Demystifying {ch['title']}",
        'body': f"{ch['eli5']} Every concept in this chapter can be derived from first principles without memorizing tables. Understanding the underlying invariant unlocks the entire topic!",
        'points': [
            "First principles mean understanding WHY the relationship works rather than copying it blindly.",
            "Every equation represents an invariant balance scale: what shifts on one side must balance on the other.",
            "Test edge cases (what happens when parameters approach zero or infinity?) to observe the fundamental rule."
        ],
        'code': """# Numerical Lab for this chapter
print("=== NCERT Gyata Python Simulation ===")

def compute_invariant(x):
    return {'step': x, 'linear': 10 * x, 'exponential': 2 ** x}

results = [compute_invariant(i) for i in range(1, 6)]
for r in results:
    print(f"★ Step {r['step']}: Linear={r['linear']:2d} | Exponential Growth={r['exponential']:2d}")
""",
        'quiz_q': f"In {ch['title']}, what is the key conceptual invariant?",
        'opt_a': "The underlying physical or mathematical conservation law that remains true across all cases.",
        'opt_b': "Arbitrary random change that has no governing rules.",
        'correct': 'A',
        'fb_good': "Spot on! Science and mathematics describe fundamental invariants that govern systems.",
        'fb_bad': "Incorrect. Systems follow precise conservation rules and mathematical relations.",
        'lab': ""
    }

BASE_HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>__TITLE__ · NCERT Gyata</title>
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
        <span class="brand-tagline">__GRADE_DISPLAY__ · __SUBJECT_TITLE__</span>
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
      <div class="lesson-breadcrumbs">__GRADE_DISPLAY__ &gt; __SUBJECT_TITLE__ &gt; __CHAPTER_NUMBER__</div>
      <h1 class="lesson-title">__TITLE__</h1>
      <div class="lesson-meta">
        <div class="lesson-meta-item">⏱️ 15 min mastery</div>
        <div class="lesson-meta-item">🌟 Earn +__XP__ XP</div>
        <div class="lesson-meta-item">🐍 In-Browser Python Wasm</div>
      </div>
    </div>

    <!-- Feynman First-Principles Simplification -->
    <div class="eli5-box">
      <div class="eli5-tag">Feynman Intuition · No Jargon</div>
      <div class="eli5-title">__FEYNMAN_TITLE__</div>
      <p style="color: var(--ink-secondary); line-height: 1.7; font-size: 1.02rem; margin: 0;">
        __FEYNMAN_BODY__
      </p>
    </div>

    __LAB_BANNER__

    <!-- Core Breakdown Section -->
    <h2 style="color: #fff; font-size: 1.5rem; margin: 2.5rem 0 1rem;">1. First-Principles Breakdown</h2>
    <div style="background: var(--panel); border: 1px solid var(--card-border); border-radius: var(--radius-md); padding: 1.5rem; margin-bottom: 2rem; line-height: 1.8;">
      <ul style="margin: 0; padding-left: 1.25rem; color: #cbd5e1;">
        __KEY_POINTS_HTML__
      </ul>
    </div>

    <!-- Live In-Browser Python Pyodide Sandbox -->
    <h2 style="color: #fff; font-size: 1.5rem; margin: 2.5rem 0 1rem;">2. Live Computational Python Lab</h2>
    <p style="color: var(--ink-secondary); margin-bottom: 1rem; font-size: 0.95rem;">
      Test the formulas yourself in the browser using WebAssembly CPython. Change parameters, execute, and inspect outputs in real time:
    </p>
    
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
        <textarea class="code-editor-area" id="py-code" rows="12">__PY_CODE__</textarea>
        <div class="terminal-output-pane" id="py-output">
          <span class="pyodide-status">Click 'Run Simulation' to execute...</span>
        </div>
      </div>
    </div>

    <!-- Conceptual Checkpoint Quiz -->
    <div class="quiz-box">
      <div class="quiz-header">
        <span class="quiz-tag">🎯 Concept Checkpoint (Earn +50 XP)</span>
      </div>
      <div class="quiz-question" style="font-size: 1.05rem; font-weight: 700; color: #fff; margin-bottom: 1.25rem;">
        __QUIZ_Q__
      </div>
      <div class="quiz-options">
        <div class="quiz-option" onclick="checkAnswer(this, __IS_A_CORRECT__, '__QUIZ_FB_A__')">
          <strong>A)</strong> __QUIZ_OPT_A__
        </div>
        <div class="quiz-option" onclick="checkAnswer(this, __IS_B_CORRECT__, '__QUIZ_FB_B__')">
          <strong>B)</strong> __QUIZ_OPT_B__
        </div>
      </div>
      <div class="quiz-feedback" id="quiz-fb"></div>
    </div>

    <!-- Lesson Completion Action -->
    <div style="margin-top: 3rem; text-align: center;">
      <button class="btn btn-emerald" id="btn-complete-lesson" style="padding: 0.85rem 2.2rem; font-size: 1.05rem;">
        ✅ Mark Lesson Complete (+__XP__ XP)
      </button>
    </div>
  </main>

  <script src="../../../assets/js/state.js"></script>
  <script src="../../../assets/js/audio.js"></script>
  <script src="../../../assets/js/pyodide_runner.js"></script>
  <script>
    let answered = false;
    function checkAnswer(element, isCorrect, feedback) {
      if (answered) return;
      answered = true;
      const fb = document.getElementById('quiz-fb');
      fb.style.display = 'block';
      if (isCorrect) {
        element.classList.add('correct');
        fb.className = 'quiz-feedback correct';
        fb.textContent = '🎉 ' + feedback;
        window.GyataState.addXP(50);
        if (window.GyataAudio) window.GyataAudio.playQuestComplete();
      } else {
        element.classList.add('incorrect');
        fb.className = 'quiz-feedback incorrect';
        fb.textContent = '❌ ' + feedback;
        if (window.GyataAudio) window.GyataAudio.playObstacleHit();
      }
    }

    document.getElementById('btn-complete-lesson').addEventListener('click', () => {
      window.GyataState.completeChapter('__ID__', __XP__);
      const btn = document.getElementById('btn-complete-lesson');
      btn.textContent = '🎉 Completed! +__XP__ XP Recorded';
      btn.disabled = true;
    });
  </script>
</body>
</html>
"""

count = 0
for ch in chapters:
    rich = get_rich_content(ch)
    full_path = os.path.join(BASE_DIR, ch['path'])
    os.makedirs(os.path.dirname(full_path), exist_ok=True)

    key_points_html = "\n".join([f'<li style="margin-bottom: 0.75rem;">{kp}</li>' for kp in rich['points']])

    lab_banner = ""
    if rich['lab']:
        lab_banner = f"""
    <div style="background: rgba(56, 189, 248, 0.12); border: 1px solid var(--accent); border-radius: var(--radius-md); padding: 1rem 1.25rem; margin: 1.5rem 0; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 1rem;">
      <div>
        <strong style="color: #38bdf8; font-size: 1rem;">🚀 Interactive 3D Physics Lab Available!</strong>
        <div style="color: var(--ink-secondary); font-size: 0.85rem; margin-top: 0.2rem;">Run real-time numerical simulations with 3D vector fields and collisions.</div>
      </div>
      <a href="{rich['lab']}" class="btn btn-primary" style="padding: 0.5rem 1rem; font-size: 0.85rem; white-space: nowrap;">
        Open 3D Lab ➔
      </a>
    </div>
"""

    is_a_correct = "true" if rich['correct'] == 'A' else "false"
    is_b_correct = "true" if rich['correct'] == 'B' else "false"
    fb_a = rich['fb_good'] if rich['correct'] == 'A' else rich['fb_bad']
    fb_b = rich['fb_good'] if rich['correct'] == 'B' else rich['fb_bad']

    html_code = BASE_HTML_TEMPLATE
    replacements = {
        '__ID__': ch['id'],
        '__TITLE__': ch['title'],
        '__GRADE_DISPLAY__': ch['gradeDisplay'],
        '__SUBJECT_TITLE__': ch['subject'].capitalize(),
        '__CHAPTER_NUMBER__': ch['chapterNumber'],
        '__XP__': str(ch['xp']),
        '__FEYNMAN_TITLE__': rich['title'],
        '__FEYNMAN_BODY__': rich['body'],
        '__KEY_POINTS_HTML__': key_points_html,
        '__PY_CODE__': rich['code'].strip(),
        '__QUIZ_Q__': rich['quiz_q'],
        '__QUIZ_OPT_A__': rich['opt_a'],
        '__QUIZ_OPT_B__': rich['opt_b'],
        '__IS_A_CORRECT__': is_a_correct,
        '__IS_B_CORRECT__': is_b_correct,
        '__QUIZ_FB_A__': fb_a.replace("'", "\\'"),
        '__QUIZ_FB_B__': fb_b.replace("'", "\\'"),
        '__LAB_BANNER__': lab_banner
    }

    for k, v in replacements.items():
        html_code = html_code.replace(k, v)

    with open(full_path, 'w', encoding='utf-8') as f:
        f.write(html_code)
    count += 1

print(f"Generated {count} rich, topic-specific Feynman lessons across all grades!")
