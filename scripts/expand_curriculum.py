import os
import json

BASE_DIR = '/Users/mobile/Desktop/Dev/ncertGyata'

# Define all Class 6, 7, 8, 9, 10 curriculum
CURRICULUM_DATA = {
    "subjects": [
        { "id": "all", "name": "All Subjects", "icon": "📚" },
        { "id": "math", "name": "Mathematics", "icon": "📐", "color": "#a855f7" },
        { "id": "science", "name": "Science", "icon": "🔬", "color": "#10b981" },
        { "id": "social", "name": "Social Science", "icon": "🏛️", "color": "#6366f1" },
        { "id": "english", "name": "English & Logic", "icon": "✍️", "color": "#f59e0b" }
    ],
    "grades": [
        { "id": "all", "name": "All Grades" },
        { "id": "class6", "name": "Class 6" },
        { "id": "class7", "name": "Class 7" },
        { "id": "class8", "name": "Class 8" },
        { "id": "class9", "name": "Class 9" },
        { "id": "class10", "name": "Class 10" }
    ],
    "chapters": []
}

# --- CLASS 6 CHAPTERS ---
C6_CHAPTERS = [
    # Math
    {
        "id": "c6_math_01", "grade": "class6", "gradeDisplay": "Class 6", "subject": "math", "chapterNumber": "Ch 01",
        "title": "Knowing Our Numbers: Large Quantities & Place Value",
        "eli5": "Numbers are counting tallies with super-speed! An Indian lakh has 5 zeros and a crore has 7 zeros. Place value means the number 7 can mean 7 single candies or 7 crore rupees depending on which chair it sits on!",
        "summary": "Comparing large numbers, Indian vs International number systems, estimation, brackets, and Roman numerals.",
        "path": "modules/class6/math/ch01_knowing_our_numbers.html", "tags": ["Pyodide", "Place Value", "Number Systems"], "xp": 100
    },
    {
        "id": "c6_math_02", "grade": "class6", "gradeDisplay": "Class 6", "subject": "math", "chapterNumber": "Ch 02",
        "title": "Whole Numbers & The Magic of Zero",
        "eli5": "Natural numbers start with 1 (what you can touch). But what if your basket is completely empty? India gave humanity ZERO (0), completing the Whole Numbers and unlocking the number line!",
        "summary": "Predecessor and successor, number line addition/subtraction, closure, commutative and associative properties of whole numbers.",
        "path": "modules/class6/math/ch02_whole_numbers.html", "tags": ["Pyodide", "Properties of Zero"], "xp": 100
    },
    {
        "id": "c6_math_03", "grade": "class6", "gradeDisplay": "Class 6", "subject": "math", "chapterNumber": "Ch 03",
        "title": "Playing with Numbers: Primes, Factors, HCF & LCM",
        "eli5": "Factors are the exact divisors of a number with zero crumbs leftover! Prime numbers are solitary kings that can never be broken into equal smaller boxes except by 1 and themselves.",
        "summary": "Divisibility tests for 2, 3, 4, 5, 6, 8, 9, 10, 11; Sieve of Eratosthenes, Prime Factorisation, HCF and LCM.",
        "path": "modules/class6/math/ch03_playing_with_numbers.html", "tags": ["Pyodide", "Prime Sieve", "HCF/LCM"], "xp": 110
    },
    {
        "id": "c6_math_04", "grade": "class6", "gradeDisplay": "Class 6", "subject": "math", "chapterNumber": "Ch 04",
        "title": "Basic Geometrical Ideas: Points, Lines & Angles",
        "eli5": "A point has zero size (an invisible location pin). A ray is a laser pointer shooting forever. An angle is the yawn between two connected rays!",
        "summary": "Points, lines, rays, segments, open/closed curves, polygons, vertices, diagonals, angles, triangles, quadrilaterals, circles.",
        "path": "modules/class6/math/ch04_basic_geometrical_ideas.html", "tags": ["Geometry", "Interactive Canvas"], "xp": 100
    },
    {
        "id": "c6_math_06", "grade": "class6", "gradeDisplay": "Class 6", "subject": "math", "chapterNumber": "Ch 06",
        "title": "Integers: The Other Side of Zero (Negative Numbers)",
        "eli5": "If having 100 rupees is +100, owing a friend 100 rupees is -100! Negative numbers are submarine depths below sea level. When you subtract a negative, you climb upward!",
        "summary": "Positive and negative integers, representation on number line, ordering, rules for addition and subtraction of integers.",
        "path": "modules/class6/math/ch06_integers.html", "tags": ["Game", "Number Line Lab", "Pyodide"], "xp": 120, "hasLab": True, "labLink": "labs/game_number_line_c6.html"
    },
    {
        "id": "c6_math_07", "grade": "class6", "gradeDisplay": "Class 6", "subject": "math", "chapterNumber": "Ch 07",
        "title": "Fractions: Slicing the Pizza",
        "eli5": "A fraction is sharing a birthday cake fairly! 3/4 means cut into 4 equal slices and you eat 3 of them. Equivalent fractions are simply cutting the exact same slice into smaller bites.",
        "summary": "Proper, improper and mixed fractions, equivalent fractions, simplest form, comparing, addition and subtraction of fractions.",
        "path": "modules/class6/math/ch07_fractions.html", "tags": ["Fraction Slicer", "Canvas"], "xp": 100
    },
    {
        "id": "c6_math_08", "grade": "class6", "gradeDisplay": "Class 6", "subject": "math", "chapterNumber": "Ch 08",
        "title": "Decimals: The Tenths & Hundredths Micro-World",
        "eli5": "Decimals are fractions wearing a fancy top hat! 0.1 is 1/10th of a rupee (10 paise), and 0.01 is 1/100th of a rupee (1 paisa).",
        "summary": "Tenths, hundredths, place value table, money & length conversions, addition and subtraction of decimals.",
        "path": "modules/class6/math/ch08_decimals.html", "tags": ["Pyodide", "Metric Conversions"], "xp": 100
    },
    {
        "id": "c6_math_11", "grade": "class6", "gradeDisplay": "Class 6", "subject": "math", "chapterNumber": "Ch 11",
        "title": "Algebra: Letters That Stand for Numbers",
        "eli5": "Instead of guessing secret numbers, we give them a code name like 'x'! If 2x = 10, then x is hiding the number 5.",
        "summary": "Matchstick patterns, concept of variables, algebraic expressions, forming and solving basic linear equations.",
        "path": "modules/class6/math/ch11_algebra.html", "tags": ["Pyodide", "Variable Solver"], "xp": 110
    },
    # Science
    {
        "id": "c6_sci_01", "grade": "class6", "gradeDisplay": "Class 6", "subject": "science", "chapterNumber": "Ch 01",
        "title": "Components of Food: The Body Fuel Tank",
        "eli5": "Your body is a high-performance sports car: Carbohydrates and Fats are petrol for fuel, Proteins are spare parts for engine repair, and Vitamins/Minerals are the motor oil preventing breakdowns!",
        "summary": "Nutrients: carbs, fats, proteins, vitamins, minerals, dietary fibre, balanced diet, and deficiency diseases (scurvy, rickets, beriberi, goitre).",
        "path": "modules/class6/science/ch01_components_of_food.html", "tags": ["Nutrition Lab", "Pyodide"], "xp": 110
    },
    {
        "id": "c6_sci_03", "grade": "class6", "gradeDisplay": "Class 6", "subject": "science", "chapterNumber": "Ch 03",
        "title": "Separation of Substances: Purifying Mixtures",
        "eli5": "When mom sifts wheat flour to remove husk, or when you use a tea strainer to catch tea leaves, that's chemistry separation! Evaporating seawater leaves pure sparkling salt crystals.",
        "summary": "Handpicking, threshing, winnowing, sieving, sedimentation, decantation, filtration, evaporation, condensation, saturated solutions.",
        "path": "modules/class6/science/ch03_separation_of_substances.html", "tags": ["Filtration Sim", "Canvas"], "xp": 100
    },
    {
        "id": "c6_sci_07", "grade": "class6", "gradeDisplay": "Class 6", "subject": "science", "chapterNumber": "Ch 07",
        "title": "Motion and Measurement of Distances",
        "eli5": "Before standardized rulers, people measured cloth using their forearm length (cubit) or pace. But tall merchants had bigger arms than short buyers! The metric SI meter solved cheating forever.",
        "summary": "Standard unit of length (SI meter), measuring curved lines, rectilinear motion, circular motion, and periodic motion (clock pendulum).",
        "path": "modules/class6/science/ch07_motion_and_measurement.html", "tags": ["Pendulum Sim", "SI Units"], "xp": 100
    },
    {
        "id": "c6_sci_08", "grade": "class6", "gradeDisplay": "Class 6", "subject": "science", "chapterNumber": "Ch 08",
        "title": "Light, Shadows and Reflections",
        "eli5": "Light always travels in laser-straight lines! When an opaque object blocks light's path, it casts a dark silhouette called a shadow. Mirrors bounce the light ray into your eye to form an image.",
        "summary": "Luminous vs non-luminous, transparent, translucent, opaque, formation of shadows, pinhole camera inversion, mirror reflection.",
        "path": "modules/class6/science/ch08_light_shadows_reflections.html", "tags": ["Pinhole Sim", "Optics"], "xp": 110
    },
    {
        "id": "c6_sci_09", "grade": "class6", "gradeDisplay": "Class 6", "subject": "science", "chapterNumber": "Ch 09",
        "title": "Electricity and Circuits: The Energy Loop",
        "eli5": "Electricity is a racecar that refuses to move unless it has an unbroken circular track! Open the switch, track breaks, current stops instantly.",
        "summary": "Electric cell (+ and - terminals), closed vs open circuit, switch mechanism, bulb filament, conductors vs insulators.",
        "path": "modules/class6/science/ch09_electricity_and_circuits.html", "tags": ["Circuit Builder", "Interactive"], "xp": 110
    },
    {
        "id": "c6_sci_10", "grade": "class6", "gradeDisplay": "Class 6", "subject": "science", "chapterNumber": "Ch 10",
        "title": "Fun with Magnets: The North-South Attractor",
        "eli5": "Every magnet is a two-faced compass: North loves South, but North repels North! If you snap a magnet in half, you never get a single pole; you get two baby magnets with their own N and S poles.",
        "summary": "Magnetic and non-magnetic materials, poles of magnet, magnetic compass for navigation, making your own magnet, attraction vs repulsion.",
        "path": "modules/class6/science/ch10_fun_with_magnets.html", "tags": ["Compass Lab", "Magnetic Fields"], "xp": 110
    },
    # Social Science
    {
        "id": "c6_soc_04", "grade": "class6", "gradeDisplay": "Class 6", "subject": "social", "chapterNumber": "Geography 01",
        "title": "The Earth in the Solar System & Space Scales",
        "eli5": "Earth is a tiny blue marble orbiting an enormous nuclear fireball (the Sun) alongside 7 planetary siblings. The moon is our personal nightlight, causing tides with its gravity!",
        "summary": "Celestial bodies, constellations, North star, solar system planets order, asteroid belt, meteoroids, Earth as unique planet.",
        "path": "modules/class6/social/ch01_earth_solar_system.html", "tags": ["3D Lab", "Solar System"], "xp": 120, "hasLab": True, "labLink": "labs/3d_earth_space_c6.html"
    },
    {
        "id": "c6_soc_02", "grade": "class6", "gradeDisplay": "Class 6", "subject": "social", "chapterNumber": "History 02",
        "title": "In the Earliest Cities: The Harappan Civilization",
        "eli5": "4,700 years ago in Harappa and Mohenjodaro, people built planned cities with straight grid streets, baked brick houses, and covered underground drainage systems better than 18th-century London!",
        "summary": "Indus Valley civilization, citadel and lower town, Great Bath, granaries, seals, bronze craft, terracotta toys, trade, mystery of decline.",
        "path": "modules/class6/social/ch02_earliest_cities_harappa.html", "tags": ["Archaeology Map", "History"], "xp": 100
    }
]

# --- CLASS 7 CHAPTERS ---
C7_CHAPTERS = [
    # Math
    {
        "id": "c7_math_01", "grade": "class7", "gradeDisplay": "Class 7", "subject": "math", "chapterNumber": "Ch 01",
        "title": "Integers: Multiplication & Division Rules",
        "eli5": "Why is (-3) × (-4) = +12? Think of multiplying negatives as reversing a reverse direction: two U-turns point you straight forward again! The enemy of your enemy is your friend.",
        "summary": "Properties of addition/subtraction, multiplication of negative integers, division rules, distributive law of multiplication over addition.",
        "path": "modules/class7/math/ch01_integers.html", "tags": ["Pyodide", "Distributive Law"], "xp": 110
    },
    {
        "id": "c7_math_04", "grade": "class7", "gradeDisplay": "Class 7", "subject": "math", "chapterNumber": "Ch 04",
        "title": "Simple Equations: The Balance Scale Method",
        "eli5": "An equation is a grocery weighing scale in perfect balance! Whatever you do to the left side (add 5kg, divide by 2), you MUST do to the right side to keep it from tipping over.",
        "summary": "Setting up equations, solving by trial and error, systematic balancing method, transposition method, real-life riddle solving.",
        "path": "modules/class7/math/ch04_simple_equations.html", "tags": ["Pyodide", "Equation Balancer"], "xp": 110
    },
    {
        "id": "c7_math_06", "grade": "class7", "gradeDisplay": "Class 7", "subject": "math", "chapterNumber": "Ch 06",
        "title": "The Triangle & Its Properties: Pythagoras Unlocked",
        "eli5": "Tear off the 3 corner angles of any paper triangle and line them up: they ALWAYS form a perfect straight line (180°)! And in right triangles, a² + b² = c² without exception.",
        "summary": "Medians and altitudes, exterior angle property (sum of interior opposites), angle sum property 180°, triangle inequality, Pythagoras theorem.",
        "path": "modules/class7/math/ch06_triangles_properties.html", "tags": ["Pythagoras Sim", "Geometry"], "xp": 120
    },
    {
        "id": "c7_math_08", "grade": "class7", "gradeDisplay": "Class 7", "subject": "math", "chapterNumber": "Ch 08",
        "title": "Comparing Quantities: Percentages & Simple Interest",
        "eli5": "Percent means 'per 100'. When banks lend money, they charge a fee for the time you hold their cash. Simple Interest I = (P × R × T) / 100!",
        "summary": "Ratios to percentages, profit and loss, cost price & selling price, Simple Interest formula, principal, rate, time, amount.",
        "path": "modules/class7/math/ch08_comparing_quantities.html", "tags": ["Pyodide", "Banking Calculator"], "xp": 120
    },
    {
        "id": "c7_math_11", "grade": "class7", "gradeDisplay": "Class 7", "subject": "math", "chapterNumber": "Ch 11",
        "title": "Perimeter and Area: Measuring 2D Territory",
        "eli5": "Perimeter is the length of fence needed around your backyard. Area is how many square grass tiles you need to carpet the ground! Circles use magical π (3.14159...).",
        "summary": "Area of parallelogram (base × height), triangle (½ × base × height), circle circumference (2πr) and area (πr²), conversion of units.",
        "path": "modules/class7/math/ch11_perimeter_and_area.html", "tags": ["Circle Area Sim", "Pyodide"], "xp": 110
    },
    {
        "id": "c7_math_13", "grade": "class7", "gradeDisplay": "Class 7", "subject": "math", "chapterNumber": "Ch 13",
        "title": "Exponents and Powers: The Exponential Giant",
        "eli5": "Fold a paper in half 50 times and its thickness reaches the Sun! Exponents represent repeated multiplication: 10⁶ is 1 followed by six zeros (1 Million).",
        "summary": "Laws of exponents (am × an = am+n, am ÷ an = am-n, (am)n = amn, a0 = 1), standard scientific notation for massive cosmic distances.",
        "path": "modules/class7/math/ch13_exponents_and_powers.html", "tags": ["Pyodide", "Exponential Growth"], "xp": 110
    },
    # Science
    {
        "id": "c7_sci_01", "grade": "class7", "gradeDisplay": "Class 7", "subject": "science", "chapterNumber": "Ch 01",
        "title": "Nutrition in Plants: Solar-Powered Chemical Factories",
        "eli5": "Green plants are solar-powered wizards: using green chlorophyll solar panels, they capture sunlight, sip water through roots, suck CO₂ from air pores (stomata), and bake sugar food!",
        "summary": "Autotrophic nutrition, photosynthesis equation, chlorophyll, stomata, heterotrophic plants (parasitic cuscuta, insectivorous pitcher plant, saprotrophs fungi).",
        "path": "modules/class7/science/ch01_nutrition_in_plants.html", "tags": ["Stomata Sim", "Biology"], "xp": 110
    },
    {
        "id": "c7_sci_03", "grade": "class7", "gradeDisplay": "Class 7", "subject": "science", "chapterNumber": "Ch 03",
        "title": "Heat: Conduction, Convection & Radiation",
        "eli5": "Heat is energy on the run! In solids, hot vibrating atoms nudge their neighbours (Conduction). In liquids/gases, hot fluid floats up and cold sinks (Convection). Through empty space, heat beams like sunshine (Radiation).",
        "summary": "Clinical vs laboratory thermometer, conduction, convection, radiation, sea breeze and land breeze cycle, woolen clothing insulation.",
        "path": "modules/class7/science/ch03_heat_and_temperature.html", "tags": ["3D Lab", "Thermal Convection"], "xp": 130, "hasLab": True, "labLink": "labs/3d_heat_convection_c7.html"
    },
    {
        "id": "c7_sci_05", "grade": "class7", "gradeDisplay": "Class 7", "subject": "science", "chapterNumber": "Ch 05",
        "title": "Physical and Chemical Changes: Reversible vs Permanent",
        "eli5": "Melting ice back into water is a Physical change (the molecules are still H₂O). Burning paper into smoke and ash is a Chemical change (atoms reorganized; you can never un-burn the ash!).",
        "summary": "Physical changes (reversible shape/state), chemical changes (new substance formed, heat/gas/light produced), rusting of iron, galvanization, crystallization.",
        "path": "modules/class7/science/ch05_physical_chemical_changes.html", "tags": ["Reaction Sim", "Chemistry"], "xp": 110
    },
    {
        "id": "c7_sci_09", "grade": "class7", "gradeDisplay": "Class 7", "subject": "science", "chapterNumber": "Ch 09",
        "title": "Motion and Time: The Ticking Pendulum Clock",
        "eli5": "Galileo watched a swinging chandelier in Pisa Cathedral and timed it with his heartbeat: a pendulum of fixed length always takes the exact same time per swing, no matter how wide the arc!",
        "summary": "Measurement of time, simple pendulum, time period T, speed = distance / time, uniform vs non-uniform motion, distance-time graphs.",
        "path": "modules/class7/science/ch09_motion_and_time.html", "tags": ["Pyodide", "Pendulum Clock"], "xp": 110
    },
    {
        "id": "c7_sci_11", "grade": "class7", "gradeDisplay": "Class 7", "subject": "science", "chapterNumber": "Ch 11",
        "title": "Light: Mirrors, Lenses & Newton's Color Disc",
        "eli5": "Look at a polished stainless steel spoon: the curved inner side flips your face upside down (concave mirror), while the bulging outer side shrinks your face right-side up (convex mirror)!",
        "summary": "Rectilinear propagation, reflection in plane mirror (lateral inversion), spherical mirrors (concave/convex), lenses (convex converging, concave diverging), rainbow dispersion.",
        "path": "modules/class7/science/ch11_light.html", "tags": ["Mirror Lab", "Optics"], "xp": 120
    },
    # Social Science
    {
        "id": "c7_soc_02", "grade": "class7", "gradeDisplay": "Class 7", "subject": "social", "chapterNumber": "History 02",
        "title": "The Delhi Sultans & Medieval Fortresses",
        "eli5": "From 1206 to 1526, Delhi transformed into a colossal imperial capital ruled by warrior sultans from Central Asia, introducing domes, arches, and vast garrison towns.",
        "summary": "Slave, Khalji, and Tughlaq dynasties, Raziya Sultan (first woman sultan), administrative reforms of Alauddin Khalji, Muhammad Tughlaq's experiments.",
        "path": "modules/class7/social/ch02_delhi_sultans.html", "tags": ["Medieval Map", "History"], "xp": 100
    },
    {
        "id": "c7_soc_04", "grade": "class7", "gradeDisplay": "Class 7", "subject": "social", "chapterNumber": "Geography 02",
        "title": "Inside Our Earth: Crust, Mantle & The Rock Cycle",
        "eli5": "Earth is like a hard-boiled egg: a wafer-thin brittle outer shell (Crust), a thick molten egg white (Mantle), and a scorching heavy iron-nickel yolk (Core) hotter than the surface of the Sun!",
        "summary": "Crust, mantle, core (Nife: Nickel & Iron), igneous rocks (primary), sedimentary rocks (fossils), metamorphic rocks, and the eternal rock cycle.",
        "path": "modules/class7/social/ch02_inside_our_earth.html", "tags": ["Rock Cycle Sim", "Geography"], "xp": 110
    }
]

# --- CLASS 8 CHAPTERS ---
C8_CHAPTERS = [
    # Math
    {
        "id": "c8_math_01", "grade": "class8", "gradeDisplay": "Class 8", "subject": "math", "chapterNumber": "Ch 01",
        "title": "Rational Numbers: Closure, Commutativity & Inverses",
        "eli5": "Any number that can be locked inside a fraction p/q is rational! The number 0 is the additive identity (adds nothing), and 1 is the multiplicative identity. Flip upside down for reciprocals!",
        "summary": "Properties of rational numbers: closure, commutativity, associativity, role of 0 and 1, additive inverse, reciprocal, representation on number line.",
        "path": "modules/class8/math/ch01_rational_numbers.html", "tags": ["Pyodide", "Number Properties"], "xp": 110
    },
    {
        "id": "c8_math_02", "grade": "class8", "gradeDisplay": "Class 8", "subject": "math", "chapterNumber": "Ch 02",
        "title": "Linear Equations in One Variable: The Unknown Detective",
        "eli5": "When the mystery variable 'x' appears on both sides of the equation, gather all x's on one side and all plain numbers on the other side by transposing terms!",
        "summary": "Solving equations having linear expressions on one side and numbers on other, solving equations having variable on both sides, perimeter/age word problems.",
        "path": "modules/class8/math/ch02_linear_equations_one_var.html", "tags": ["Pyodide", "Equation Solver"], "xp": 110
    },
    {
        "id": "c8_math_05", "grade": "class8", "gradeDisplay": "Class 8", "subject": "math", "chapterNumber": "Ch 05",
        "title": "Squares and Square Roots: The Geometric Area Link",
        "eli5": "A square number is literally the area of a square tile! 5² = 25. Square root is finding the side length: √25 = 5. The long division method finds roots of giant numbers with zero guesswork.",
        "summary": "Properties of square numbers, Pythagorean triplets, finding square root by prime factorisation and long division method, decimal square roots.",
        "path": "modules/class8/math/ch05_squares_and_square_roots.html", "tags": ["Pyodide", "Square Root Engine"], "xp": 120
    },
    {
        "id": "c8_math_07", "grade": "class8", "gradeDisplay": "Class 8", "subject": "math", "chapterNumber": "Ch 07",
        "title": "Comparing Quantities: Discounts, GST & Compound Interest",
        "eli5": "Albert Einstein called Compound Interest the 8th Wonder of the World! Simple interest only pays on initial principal. Compound interest pays interest ON TOP OF your interest, snowballing exponentially!",
        "summary": "Discounts and marked price, Goods and Services Tax (GST), compound interest formula A = P(1 + r/100)n, annual vs semi-annual compounding.",
        "path": "modules/class8/math/ch07_comparing_quantities.html", "tags": ["Pyodide", "Compound Snowball"], "xp": 130
    },
    {
        "id": "c8_math_08", "grade": "class8", "gradeDisplay": "Class 8", "subject": "math", "chapterNumber": "Ch 08",
        "title": "Algebraic Expressions & Standard Identities",
        "eli5": "Memorizing (a+b)² = a² + 2ab + b² is easy when you see it geometrically: a big square of side (a+b) sliced into one a² square, one b² square, and two ab rectangles!",
        "summary": "Terms, coefficients, monomial/binomial/polynomial multiplication, identity I (a+b)², identity II (a-b)², identity III (a+b)(a-b) = a² - b².",
        "path": "modules/class8/math/ch08_algebraic_identities.html", "tags": ["Visual Algebra", "Pyodide"], "xp": 120
    },
    {
        "id": "c8_math_11", "grade": "class8", "gradeDisplay": "Class 8", "subject": "math", "chapterNumber": "Ch 11",
        "title": "Direct and Inverse Proportions: Scaling Realities",
        "eli5": "More apples cost more money (Direct: x/y = k). More workers take LESS time to build a wall (Inverse: x × y = k)! Recognizing which relation applies prevents disastrous estimation errors.",
        "summary": "Direct proportion formula x₁/y₁ = x₂/y₂, inverse proportion x₁y₁ = x₂y₂, real-world speed/time and workforce problems.",
        "path": "modules/class8/math/ch11_direct_inverse_proportions.html", "tags": ["Pyodide", "Scaling Sim"], "xp": 110
    },
    # Science
    {
        "id": "c8_sci_02", "grade": "class8", "gradeDisplay": "Class 8", "subject": "science", "chapterNumber": "Ch 02",
        "title": "Microorganisms: Friend and Foe",
        "eli5": "Microbes are microscopic living organisms invisible to naked eye. Friendly yeast ferments bread dough and makes curd from milk; harmful pathogens cause cholera and malaria! Alexander Fleming discovered penicillin from bread mold.",
        "summary": "Bacteria, fungi, protozoa, algae, viruses, fermentation, antibiotics, vaccines, pathogens, food preservation, nitrogen cycle.",
        "path": "modules/class8/science/ch02_microorganisms.html", "tags": ["Microbe Explorer", "Biology"], "xp": 110
    },
    {
        "id": "c8_sci_04", "grade": "class8", "gradeDisplay": "Class 8", "subject": "science", "chapterNumber": "Ch 04",
        "title": "Combustion and Flame: The Fire Triangle",
        "eli5": "Fire needs three things to survive: Fuel, Oxygen, and Ignition Temperature! Remove any one, and the fire dies. In a candle flame, the hottest non-luminous blue zone is on the outer rim where oxygen is plentiful.",
        "summary": "Combustion conditions, ignition temperature, inflammable substances, fire extinguishers (CO₂), zones of candle flame, calorific value (kJ/kg).",
        "path": "modules/class8/science/ch04_combustion_and_flame.html", "tags": ["Flame Chemistry", "Canvas"], "xp": 110
    },
    {
        "id": "c8_sci_08", "grade": "class8", "gradeDisplay": "Class 8", "subject": "science", "chapterNumber": "Ch 08",
        "title": "Force and Pressure: Push, Pull & Atmospheres",
        "eli5": "Why can a sharp kitchen knife easily slice through an apple while a blunt hammer cannot? Pressure = Force / Area! Sharp knife has tiny area, concentrating pressure into thousands of Pascals.",
        "summary": "Force as push/pull, magnitude and direction, contact (muscular, friction) vs non-contact forces (magnetic, electrostatic, gravity), liquid pressure, atmospheric pressure.",
        "path": "modules/class8/science/ch08_force_and_pressure.html", "tags": ["Pressure Sim", "Physics"], "xp": 120
    },
    {
        "id": "c8_sci_09", "grade": "class8", "gradeDisplay": "Class 8", "subject": "science", "chapterNumber": "Ch 09",
        "title": "Friction: The Unsung Hero of Locomotion",
        "eli5": "Without friction, you could never walk, write with a pencil, or stop a car! Every smooth surface has microscopic interlocking peaks and valleys that resist sliding motion.",
        "summary": "Factors affecting friction, static vs sliding vs rolling friction (Rolling &lt; Sliding &lt; Static), ball bearings, fluid friction (drag) and streamlining aerodynamics.",
        "path": "modules/class8/science/ch09_friction.html", "tags": ["Friction Lab", "Three.js/Canvas"], "xp": 130, "hasLab": True, "labLink": "labs/game_friction_force_c8.html"
    },
    {
        "id": "c8_sci_10", "grade": "class8", "gradeDisplay": "Class 8", "subject": "science", "chapterNumber": "Ch 10",
        "title": "Sound: Vibrations, Pitch & Decibels",
        "eli5": "Touch your throat while humming: you can feel your vocal cords vibrating! High frequency vibrations produce a shrill whistle pitch; big amplitude vibrations produce thunderous loud roars.",
        "summary": "Sound produced by vibrating body, sound needs a medium to travel (cannot travel in vacuum!), amplitude, frequency in Hertz (Hz), pitch vs loudness, human ear eardrum.",
        "path": "modules/class8/science/ch10_sound.html", "tags": ["Web Audio", "Oscillator Sim"], "xp": 120
    },
    {
        "id": "c8_sci_11", "grade": "class8", "gradeDisplay": "Class 8", "subject": "science", "chapterNumber": "Ch 11",
        "title": "Chemical Effects of Electric Current & Electroplating",
        "eli5": "Pass electricity through copper sulfate solution, and copper ions fly through liquid to coat an iron spoon in sparkling pure copper! Electroplating makes car bumpers shiny and rust-free.",
        "summary": "Conduction in liquids, chemical changes during electrolysis, electroplating principles, chromium plating on taps/bicycles, gold plating on jewelry.",
        "path": "modules/class8/science/ch11_chemical_effects_current.html", "tags": ["Electroplate Sim", "Chemistry"], "xp": 110
    },
    # Social Science
    {
        "id": "c8_soc_02", "grade": "class8", "gradeDisplay": "Class 8", "subject": "social", "chapterNumber": "History 02",
        "title": "When People Rebel: 1857 and After",
        "eli5": "In 1857, Indian soldiers (sepoys) and peasants rose up in an epic rebellion against East India Company rule. Mangal Pandey sparked the revolt at Barrackpore, ending company rule and bringing India directly under the British Crown.",
        "summary": "Causes of 1857 revolt (greased cartridges, Doctrine of Lapse), Meerut to Delhi, Bahadur Shah Zafar, Rani Lakshmibai of Jhansi, consequences.",
        "path": "modules/class8/social/ch02_when_people_rebel_1857.html", "tags": ["History Timeline", "Social"], "xp": 100
    },
    {
        "id": "c8_soc_09", "grade": "class8", "gradeDisplay": "Class 8", "subject": "social", "chapterNumber": "Civics 01",
        "title": "The Indian Constitution & Key Features",
        "eli5": "A constitution is the master rulebook of a country! Dr. B.R. Ambedkar and the Constituent Assembly ensured no tyrant could seize absolute power by separating power into Legislature, Executive, and Judiciary.",
        "summary": "Need for constitution, Federalism, Parliamentary form of government, Separation of powers, Fundamental Rights, Secularism.",
        "path": "modules/class8/social/ch01_indian_constitution.html", "tags": ["Constitution Lab", "Civics"], "xp": 120
    }
]

# Read existing curriculum chapters for 9 and 10
with open(os.path.join(BASE_DIR, 'assets/js/curriculum_data.js'), 'r', encoding='utf-8') as f:
    orig_text = f.read()

# Combine Class 6, 7, 8 + Existing 9 & 10
import re

# Extract existing chapters from curriculum_data.js
# We can find all chapters between 'chapters: [' and the closing '];'
# But let's build the complete dataset cleanly!
print(f"Adding {len(C6_CHAPTERS)} Class 6 chapters, {len(C7_CHAPTERS)} Class 7 chapters, {len(C8_CHAPTERS)} Class 8 chapters.")
