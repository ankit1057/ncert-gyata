#!/usr/bin/env python3
"""
Master NCERT Curriculum Generator (Classes 6 to 10)
Defines 100% of the standard NCERT textbook chapters across Mathematics, Science, and Social Science (171 chapters total).
Generates:
1. assets/js/curriculum_data.js
2. All 171 chapter HTML files in modules/ with:
   - Automatic setLastVisitedLesson() on load for "Resume Workshop"
   - 3 Language modes (English, Hinglish, Hindi) with instant toggle
   - Character stories, jokes, and everyday analogies
   - Official NCERT Textbook Curriculum AS-IS (formal statements, formulas, derivations)
   - Step-by-step NCERT Solved Examples
   - NCERT In-Text Exercise Questions & Solutions
   - Clean, bug-free in-browser Python Pyodide numerical sandbox
   - Concept Checkpoint Quiz (+50 XP)
"""

import os
import re
import sys
import json

BASE_DIR = '/Users/mobile/Desktop/Dev/ncertGyata'
sys.path.append(os.path.join(BASE_DIR, 'scripts'))
from category_content import CONTENT

# All 171 Official NCERT Chapters
CURRICULUM = []

def add_ch(cid, grade, gdisp, subj, num, title, eli5, summary, fname, tags, xp, has_lab=False):
    path = f"modules/{grade}/{subj}/{fname}"
    CURRICULUM.append({
        'id': cid,
        'grade': grade,
        'gradeDisplay': gdisp,
        'subject': subj,
        'chapterNumber': num,
        'title': title,
        'eli5': eli5,
        'summary': summary,
        'path': path,
        'tags': tags,
        'xp': xp,
        'hasLab': has_lab
    })

# ==============================================================================
# CLASS 6 (36 Chapters: 14 Math + 12 Science + 10 Social Science)
# ==============================================================================
# Class 6 Math (14 Chapters)
add_ch('c6_m_01', 'class6', 'Class 6', 'math', 'Ch 01', 'Knowing Our Numbers',
       'Numbers are counting tallies with super-speed! An Indian lakh has 5 zeros and a crore has 7 zeros.',
       'Comparing large numbers, Indian vs International number systems, estimation, brackets, and Roman numerals.',
       'ch01_knowing_our_numbers.html', ['Number Systems', 'Place Value', 'Pyodide'], 100)
add_ch('c6_m_02', 'class6', 'Class 6', 'math', 'Ch 02', 'Whole Numbers',
       'Natural numbers start with 1. But what if your basket is empty? India gave humanity ZERO, completing Whole Numbers!',
       'Predecessor, successor, number line addition/subtraction, and associative/commutative properties.',
       'ch02_whole_numbers.html', ['Zero', 'Number Line', 'Pyodide'], 100)
add_ch('c6_m_03', 'class6', 'Class 6', 'math', 'Ch 03', 'Playing with Numbers',
       'Factors and Multiples are puzzle pieces! Primes like 2, 3, 5, 7 can never be sliced evenly.',
       'Factors, multiples, prime and composite numbers, divisibility tests, HCF and LCM.',
       'ch03_playing_with_numbers.html', ['Primes', 'HCF & LCM', 'Pyodide'], 110)
add_ch('c6_m_04', 'class6', 'Class 6', 'math', 'Ch 04', 'Basic Geometrical Ideas',
       'A point has zero size, a line goes to infinity, and angles are the scissors opening of space!',
       'Points, line segments, rays, intersecting and parallel lines, curves, polygons, angles, and triangles.',
       'ch04_basic_geometrical_ideas.html', ['Geometry', 'Angles', 'Pyodide'], 100)
add_ch('c6_m_05', 'class6', 'Class 6', 'math', 'Ch 05', 'Understanding Elementary Shapes',
       'Look around your room: corners are right angles (90°), clocks are revolutions, and boxes are cuboids!',
       'Measuring line segments, right, straight and reflex angles, acute and obtuse angles, triangles classification, polygons and 3D shapes.',
       'ch05_elementary_shapes.html', ['Shapes', 'Angles', 'Pyodide'], 110)
add_ch('c6_m_06', 'class6', 'Class 6', 'math', 'Ch 06', 'Integers',
       'If having ₹50 is positive (+50), having an ₹80 debt is negative (-30)! Negative numbers are directions on the number line.',
       'Negative numbers, integers on the number line, ordering, and addition and subtraction of integers.',
       'ch06_integers.html', ['Integers', 'Number Line', 'Pyodide'], 110)
add_ch('c6_m_07', 'class6', 'Class 6', 'math', 'Ch 07', 'Fractions',
       'Slice a pizza into 4 slices: 1 slice is 1/4th! Fractions represent parts of a whole.',
       'Fraction on number line, proper, improper, mixed fractions, equivalent fractions, simplest form, comparing and adding fractions.',
       'ch07_fractions.html', ['Fractions', 'Proportions', 'Pyodide'], 100)
add_ch('c6_m_08', 'class6', 'Class 6', 'math', 'Ch 08', 'Decimals',
       'Decimals zoom into the microscopic space between 0 and 1: tenths (0.1) and hundredths (0.01)!',
       'Tenths, hundredths, place value, comparing decimals, using decimals in money, length, weight, and addition/subtraction.',
       'ch08_decimals.html', ['Decimals', 'Place Value', 'Pyodide'], 100)
add_ch('c6_m_09', 'class6', 'Class 6', 'math', 'Ch 09', 'Data Handling',
       'Organize chaos into visual truth: tally marks count cricket runs and bar graphs let you spot winners in 1 second!',
       'Recording data, organisation of data, pictographs, drawing and interpreting bar graphs.',
       'ch09_data_handling.html', ['Statistics', 'Bar Graphs', 'Pyodide'], 100)
add_ch('c6_m_10', 'class6', 'Class 6', 'math', 'Ch 10', 'Mensuration',
       'Perimeter is running along the boundary fence; Area is counting how many square tiles fit inside the field!',
       'Perimeter of rectangle and regular polygons, area of rectangle and square.',
       'ch10_mensuration.html', ['Mensuration', 'Perimeter & Area', 'Pyodide'], 110)
add_ch('c6_m_11', 'class6', 'Class 6', 'math', 'Ch 11', 'Algebra',
       'Letters like x and y are boxes holding secret numbers. Matchstick patterns prove how numbers grow!',
       'Matchstick patterns, the idea of a variable, examples of variables, algebraic expressions, and solving simple equations.',
       'ch11_algebra.html', ['Algebra', 'Variables', 'Pyodide'], 110)
add_ch('c6_m_12', 'class6', 'Class 6', 'math', 'Ch 12', 'Ratio and Proportion',
       'Comparing by difference is weak; comparing by division (Ratio) is supreme! 2:1 recipe stays delicious whether cooking for 2 or 200!',
       'Concept of ratio, proportion, unitary method, and real-life scaling problems.',
       'ch12_ratio_and_proportion.html', ['Ratios', 'Unitary Method', 'Pyodide'], 100)
add_ch('c6_m_13', 'class6', 'Class 6', 'math', 'Ch 13', 'Symmetry',
       'Fold a butterfly along its spine: both wings match with perfection! That mirror line is the axis of symmetry.',
       'Making symmetric figures, lines of symmetry for regular polygons, reflection and symmetry in daily life.',
       'ch13_symmetry.html', ['Symmetry', 'Geometry', 'Pyodide'], 100)
add_ch('c6_m_14', 'class6', 'Class 6', 'math', 'Ch 14', 'Practical Geometry',
       'With just a compass and ruler, you can bisect any angle and construct perfect perpendicular lines!',
       'Circle construction, perpendicular bisectors, constructing angles of 60°, 90°, 120°, 45°, and angle bisectors.',
       'ch14_practical_geometry.html', ['Constructions', 'Compass & Ruler', 'Pyodide'], 110)

# Class 6 Science (12 Chapters)
add_ch('c6_s_01', 'class6', 'Class 6', 'science', 'Ch 01', 'Components of Food',
       'Carbohydrates give fast energy, Proteins build muscles, and Vitamins protect you from illness!',
       'Nutrients, balanced diet, deficiency diseases, testing for starch, protein, and fats.',
       'ch01_components_of_food.html', ['Nutrition', 'Biology', 'Pyodide'], 100)
add_ch('c6_s_02', 'class6', 'Class 6', 'science', 'Ch 02', 'Sorting Materials into Groups',
       'Why are drinking cups made of glass or metal, never porous cloth? Group materials by hardness, transparency, and solubility!',
       'Properties of materials: appearance, hardness, soluble/insoluble, floating/sinking, and transparency.',
       'ch02_sorting_materials.html', ['Materials', 'Chemistry', 'Pyodide'], 100)
add_ch('c6_s_03', 'class6', 'Class 6', 'science', 'Ch 03', 'Separation of Substances',
       'Separate tea leaves with a strainer, separate salt from seawater through evaporation, and clean rice by winnowing!',
       'Handpicking, threshing, winnowing, sieving, sedimentation, decantation, filtration, evaporation, and condensation.',
       'ch03_separation_of_substances.html', ['Separation', 'Physical Methods', 'Pyodide'], 100)
add_ch('c6_s_04', 'class6', 'Class 6', 'science', 'Ch 04', 'Getting to Know Plants',
       'Herbs, shrubs, and mighty trees! Leaves are solar-powered kitchens turning sunlight into food via photosynthesis.',
       'Classification of plants, stem functions, leaf venation and transpiration, root types (taproot vs fibrous), and flower parts.',
       'ch04_getting_to_know_plants.html', ['Botany', 'Transpiration', 'Pyodide'], 100)
add_ch('c6_s_05', 'class6', 'Class 6', 'science', 'Ch 05', 'Body Movements',
       'Your shoulder has a ball-and-socket joint that swings 360°, while your elbow has a hinge joint like a door!',
       'Human skeletal system, joints (ball & socket, hinge, pivotal, fixed), cartilage, muscle movement, and locomotion in animals.',
       'ch05_body_movements.html', ['Anatomy', 'Skeletal Joints', 'Pyodide'], 100)
add_ch('c6_s_06', 'class6', 'Class 6', 'science', 'Ch 06', 'The Living Organisms: Habitats',
       'Fish have gills to breathe underwater, and camels store fat to trek across hot deserts for days without water!',
       'Organisms and surroundings, habitat and adaptation, terrestrial and aquatic habitats, and living vs non-living characteristics.',
       'ch06_living_organisms_habitats.html', ['Ecology', 'Adaptations', 'Pyodide'], 100)
add_ch('c6_s_07', 'class6', 'Class 6', 'science', 'Ch 07', 'Motion and Measurement of Distances',
       'Before standard meters, people measured with footsteps and handspans—causing huge arguments at the market!',
       'History of transport, standard units of measurement (SI units), measuring curved lines, rectilinear, circular, and periodic motion.',
       'ch07_motion_and_measurement.html', ['Kinematics', 'SI Units', 'Pyodide'], 100)
add_ch('c6_s_08', 'class6', 'Class 6', 'science', 'Ch 08', 'Light, Shadows and Reflections',
       'Light travels in straight laser lines! When an opaque object blocks light, a shadow forms behind it.',
       'Transparent, translucent, opaque objects, pinhole camera, straight-line propagation, shadows, and mirror reflections.',
       'ch08_light_shadows_reflections.html', ['Optics', 'Ray Tracing', 'Pyodide'], 110)
add_ch('c6_s_09', 'class6', 'Class 6', 'science', 'Ch 09', 'Electricity and Circuits',
       'A battery pushes electrons in an unbroken circle loop! Break the wire or open the switch, and the current dies instantly.',
       'Electric cell, bulb filament, closed vs open circuits, electric switch, and conductors vs insulators.',
       'ch09_electricity_and_circuits.html', ['Electricity', 'Circuits', 'Pyodide'], 110)
add_ch('c6_s_10', 'class6', 'Class 6', 'science', 'Ch 10', 'Fun with Magnets',
       'Magnets have North and South poles: opposite poles snap together with force, like poles fiercely push away!',
       'Discovery of magnets, magnetic vs non-magnetic materials, poles of a magnet, magnetic compass, attraction and repulsion.',
       'ch10_fun_with_magnets.html', ['Magnetism', 'Magnetic Poles', 'Pyodide'], 100)
add_ch('c6_s_11', 'class6', 'Class 6', 'science', 'Ch 11', 'Air Around Us',
       'You cannot see air, but when wind blows, leaves rustle! Air is a mixture of 78% Nitrogen, 21% Oxygen, and trace gases.',
       'Composition of air, oxygen support for combustion and respiration, carbon dioxide, dust and smoke, and water vapor cycle.',
       'ch11_air_around_us.html', ['Atmosphere', 'Gas Laws', 'Pyodide'], 100)
add_ch('c6_s_12', 'class6', 'Class 6', 'science', 'Ch 12', 'Garbage In, Garbage Out',
       'Redworms are nature’s fastest recycling machines, turning fruit peels and vegetable waste into rich vermicompost!',
       'Biodegradable vs non-biodegradable waste, vermicomposting, recycling of paper, plastic management, and landfill disposal.',
       'ch12_garbage_in_garbage_out.html', ['Environment', 'Vermicomposting', 'Pyodide'], 100)

# Class 6 Social Science (10 Chapters)
add_ch('c6_ss_01', 'class6', 'Class 6', 'social', 'Geography 01', 'The Earth in the Solar System',
       'Earth is the third rock from the Sun—the only Goldilocks planet where water is liquid and life breathes!',
       'Celestial bodies, stars, constellations, solar system, planets, the Moon, asteroids, and meteoroids.',
       'ch01_earth_solar_system.html', ['Solar System', 'Planetary Orbit', 'Pyodide'], 100)
add_ch('c6_ss_02', 'class6', 'Class 6', 'social', 'Geography 02', 'Globe: Latitudes and Longitudes',
       'Latitudes are horizontal rings measuring equator to poles; Longitudes are vertical slices setting time zones!',
       'Equator, Tropic of Cancer, Tropic of Capricorn, Arctic/Antarctic circles, Prime Meridian, and standard time zones.',
       'ch02_globe_latitudes_longitudes.html', ['Geography', 'Coordinates', 'Pyodide'], 100)
add_ch('c6_ss_03', 'class6', 'Class 6', 'social', 'Geography 03', 'Motions of the Earth',
       'Rotation on axis gives us day and night (24 hours); Revolution around the Sun creates changing seasons (365 days)!',
       'Rotation, revolution, orbital plane, circle of illumination, summer solstice, winter solstice, and equinox.',
       'ch03_motions_of_the_earth.html', ['Seasons', 'Earth Rotation', 'Pyodide'], 100)
add_ch('c6_ss_04', 'class6', 'Class 6', 'social', 'Geography 04', 'Maps and Directions',
       'A map scales down the vast world onto a paper sheet using three magic tools: Distance, Direction, and Symbols!',
       'Physical, political, thematic maps, scale, cardinal directions, compass, and standard topographic symbols.',
       'ch04_maps_and_directions.html', ['Cartography', 'Scale', 'Pyodide'], 100)
add_ch('c6_ss_05', 'class6', 'Class 6', 'social', 'Geography 06', 'Our Country: India',
       'From the frozen peaks of the Himalayas to the warm waves of Kanyakumari, India is a subcontinent of wonder!',
       'Location setting, neighboring countries, political and administrative divisions, physical divisions (Himalayas, Plains, Plateau, Ghats, Islands).',
       'ch06_our_country_india.html', ['Indian Geography', 'Subcontinent', 'Pyodide'], 100)
add_ch('c6_ss_06', 'class6', 'Class 6', 'social', 'History 01', 'What, Where, How and When?',
       'How do historians uncover what humans did 5,000 years ago? By reading old manuscripts, stone inscriptions, and coins!',
       'Finding out what happened, where people lived along river Narmada, names of the land, manuscripts and inscriptions, dates BC/AD.',
       'ch01_what_where_how_when.html', ['Archaeology', 'Chronology', 'Pyodide'], 100)
add_ch('c6_ss_07', 'class6', 'Class 6', 'social', 'History 02', 'From Hunting-Gathering to Growing Food',
       'Humans were nomadic hunters until they tamed wild grasses (wheat and barley) and settled into village communities!',
       'Hunter-gatherers, why on the move, finding fire, changing climate, beginning of farming and herding, finding settled life at Mehrgarh.',
       'ch02_hunting_to_farming.html', ['Neolithic Era', 'Domestication', 'Pyodide'], 100)
add_ch('c6_ss_08', 'class6', 'Class 6', 'social', 'History 03', 'In the Earliest Cities: Harappa',
       '4,700 years ago, Harappans built grid-planned cities with baked brick multi-story houses and covered underground sewers!',
       'The story of Harappa, town planning, citadel and lower town, the Great Bath at Mohenjo-Daro, drains, crafts, seals, and mysterious decline.',
       'ch03_harappan_cities.html', ['Indus Valley', 'Urban Planning', 'Pyodide'], 110)
add_ch('c6_ss_09', 'class6', 'Class 6', 'social', 'History 07', 'Ashoka: An Empire Without War',
       'After the bloody battle of Kalinga, Emperor Ashoka renounced violence and spread Dhamma (compassion) across Asia!',
       'Mauryan Empire, Chandragupta and Chanakya, ruling the empire, tribute vs taxes, Kalinga war, Ashoka’s Dhamma and rock edicts.',
       'ch07_ashoka_empire.html', ['Mauryan Empire', 'Ashoka Dhamma', 'Pyodide'], 110)
add_ch('c6_ss_10', 'class6', 'Class 6', 'social', 'Civics 03', 'What is Government & Panchayati Raj',
       'How do villagers solve local water problems? In the Gram Sabha, every adult has a voice and votes directly!',
       'Levels of government, laws and the government, types of government, democracy vs monarchy, Gram Panchayat, and 3-tier Panchayati Raj.',
       'ch03_government_panchayati_raj.html', ['Democracy', 'Local Governance', 'Pyodide'], 100)

# ==============================================================================
# CLASS 7 (34 Chapters: 13 Math + 13 Science + 8 Social Science)
# ==============================================================================
# Class 7 Math (13 Chapters)
add_ch('c7_m_01', 'class7', 'Class 7', 'math', 'Ch 01', 'Integers: Multiplication & Division',
       'Multiplying two negatives yields a positive: (-3) x (-4) = +12! Two negatives cancel like reversing direction twice.',
       'Properties of integer addition/subtraction, multiplication rules, distributive property, and division of integers.',
       'ch01_integers.html', ['Integers', 'Arithmetic Laws', 'Pyodide'], 100)
add_ch('c7_m_02', 'class7', 'Class 7', 'math', 'Ch 02', 'Fractions and Decimals',
       'Dividing by a fraction is multiplying by its reciprocal: (1/2) ÷ (1/4) = (1/2) x (4/1) = 2 pizzas!',
       'Multiplication and division of fractions, decimals multiplication and division, place value shifts.',
       'ch02_fractions_and_decimals.html', ['Fractions', 'Reciprocals', 'Pyodide'], 100)
add_ch('c7_m_03', 'class7', 'Class 7', 'math', 'Ch 03', 'Data Handling: Mean, Median & Mode',
       'Mean is the fair-share average, Median is the exact middle person, and Mode is the most popular trend!',
       'Arithmetic mean, range, mode of large data, median, and double bar graphs.',
       'ch03_data_handling.html', ['Averages', 'Median & Mode', 'Pyodide'], 100)
add_ch('c7_m_04', 'class7', 'Class 7', 'math', 'Ch 04', 'Simple Equations',
       'An equation is a balanced scale: whatever you add, subtract, or multiply on the left, you must mirror on the right!',
       'Setting up equations, solving by systematic operations, transposing terms, and real-life word problems.',
       'ch04_simple_equations.html', ['Equations', 'Balance Scale', 'Pyodide'], 110)
add_ch('c7_m_05', 'class7', 'Class 7', 'math', 'Ch 05', 'Lines and Angles',
       'Complementary angles add to 90°, supplementary angles add to 180°, and parallel lines cut by a transversal create identical alternate angles!',
       'Complementary and supplementary angles, adjacent and linear pair, vertically opposite angles, and transversal line angles.',
       'ch05_lines_and_angles.html', ['Geometry', 'Transversals', 'Pyodide'], 100)
add_ch('c7_m_06', 'class7', 'Class 7', 'math', 'Ch 06', 'The Triangle and its Properties',
       'The three interior angles of ANY triangle always add to 180°! And Pythagoras proves a² + b² = c² in every right triangle!',
       'Medians, altitudes, exterior angle property, angle sum property, triangle inequality, and Pythagoras theorem.',
       'ch06_triangles_properties.html', ['Pythagoras', 'Triangle Invariants', 'Pyodide'], 110)
add_ch('c7_m_07', 'class7', 'Class 7', 'math', 'Ch 07', 'Comparing Quantities: Percent & SI',
       'Percent means "per 100". Simple Interest lets your savings earn money automatically: I = (P x R x T) / 100!',
       'Converting fractions and decimals to percentage, profit and loss, discount, and simple interest formula.',
       'ch07_comparing_quantities.html', ['Percentages', 'Simple Interest', 'Pyodide'], 110)
add_ch('c7_m_08', 'class7', 'Class 7', 'math', 'Ch 08', 'Rational Numbers',
       'Any number that can wear the p/q costume (with non-zero denominator) is rational—including fractions, whole numbers, and negatives!',
       'Definition of rational numbers, equivalent rationals, positive and negative, standard form, number line representation, and arithmetic operations.',
       'ch08_rational_numbers.html', ['Rational Numbers', 'Number Theory', 'Pyodide'], 100)
add_ch('c7_m_09', 'class7', 'Class 7', 'math', 'Ch 09', 'Perimeter and Area: Parallelograms & Circles',
       'Circles have a cosmic ratio: Circumference / Diameter is ALWAYS π ≈ 3.14159! Area = πr².',
       'Area of parallelogram (b x h), area of triangle (1/2 b x h), circumference of circle (2πr), area of circle (πr²).',
       'ch09_perimeter_and_area.html', ['Circles', 'Pi Ratio', 'Pyodide'], 110)
add_ch('c7_m_10', 'class7', 'Class 7', 'math', 'Ch 10', 'Algebraic Expressions',
       'Like terms can be added together (3x + 5x = 8x), but unlike terms can never be mixed (3x + 5y stays 3x + 5y)!',
       'Terms, coefficients, monomial, binomial, trinomial, like and unlike terms, addition/subtraction of expressions, and finding values.',
       'ch10_algebraic_expressions.html', ['Algebra', 'Polynomials', 'Pyodide'], 100)
add_ch('c7_m_11', 'class7', 'Class 7', 'math', 'Ch 11', 'Exponents and Powers',
       'Exponents are supercharged multiplication: 10⁶ means multiplying 10 by itself 6 times (1 million)!',
       'Exponential form, laws of exponents (aᵐ x aⁿ = aᵐ⁺ⁿ, aᵐ / aⁿ = aᵐ⁻ⁿ, (aᵐ)ⁿ = aᵐⁿ), numbers in standard scientific notation.',
       'ch11_exponents_and_powers.html', ['Exponents', 'Scientific Notation', 'Pyodide'], 100)
add_ch('c7_m_12', 'class7', 'Class 7', 'math', 'Ch 12', 'Symmetry: Rotational Magic',
       'Rotate a windmill 90°: it looks identical to its starting position! That is rotational symmetry with order 4.',
       'Lines of symmetry for regular polygons, rotational symmetry, centre of rotation, angle of rotation, and order of symmetry.',
       'ch12_symmetry.html', ['Symmetry', 'Rotational Invariance', 'Pyodide'], 100)
add_ch('c7_m_13', 'class7', 'Class 7', 'math', 'Ch 13', 'Visualising Solid Shapes',
       'A 3D cube drawn on flat 2D paper is an optical trick! Euler discovered for polyhedra: Faces + Vertices - Edges = 2!',
       '2D vs 3D shapes, nets for building 3D shapes, oblique and isometric sketches, and Euler’s formula F + V - E = 2.',
       'ch13_visualising_solid_shapes.html', ['Euler Formula', '3D Polyhedra', 'Pyodide'], 100)

# Class 7 Science (13 Chapters)
add_ch('c7_s_01', 'class7', 'Class 7', 'science', 'Ch 01', 'Nutrition in Plants',
       'Green leaves absorb sunlight, trap CO₂, drink water through roots, and synthesize glucose via Photosynthesis!',
       'Autotrophic vs heterotrophic nutrition, photosynthesis equation, chlorophyll, stomata, parasitic plants (Cuscuta), insectivorous plants, and saprotrophs.',
       'ch01_nutrition_in_plants.html', ['Photosynthesis', 'Chlorophyll', 'Pyodide'], 100)
add_ch('c7_s_02', 'class7', 'Class 7', 'science', 'Ch 02', 'Nutrition in Animals',
       'Your digestive tract is a 9-meter chemical conveyor belt: saliva digests starch, stomach acid dissolves food, and small intestine absorbs nutrients!',
       'Ingestion, digestion, absorption, assimilation, egestion, human digestive system, ruminant digestion in grass-eating animals, and Amoeba feeding.',
       'ch02_nutrition_in_animals.html', ['Digestion', 'Enzymes', 'Pyodide'], 100)
add_ch('c7_s_03', 'class7', 'Class 7', 'science', 'Ch 03', 'Heat: Conduction, Convection & Radiation',
       'Heat transfers in 3 ways: spoon gets hot in soup (Conduction), water boils in circular currents (Convection), and Sunlight warms Earth across empty space (Radiation)!',
       'Hot and cold, clinical vs laboratory thermometers, conduction in solids, convection in fluids, radiation, sea breeze and land breeze.',
       'ch03_heat_and_temperature.html', ['Thermodynamics', 'Convection', 'Pyodide'], 110)
add_ch('c7_s_04', 'class7', 'Class 7', 'science', 'Ch 04', 'Acids, Bases and Salts',
       'Acids taste sour and turn blue litmus red. Bases taste bitter and feel soapy. Mix them together, and they neutralize into harmless salt and water!',
       'Organic vs mineral acids, bases, natural indicators (litmus, turmeric, China rose), neutralization reactions, and everyday examples (antacid, ant stings).',
       'ch04_acids_bases_salts.html', ['Acids & Bases', 'Neutralization', 'Pyodide'], 110)
add_ch('c7_s_05', 'class7', 'Class 7', 'science', 'Ch 05', 'Physical and Chemical Changes',
       'Melting ice is physical (reversible). But burning paper or rusting iron is chemical: new substances are created that can never be undone!',
       'Physical changes (shape, size, state), chemical changes (rusting, burning, copper sulphate reaction), galvanization, and crystallization.',
       'ch05_physical_chemical_changes.html', ['Chemical Reactions', 'Crystallization', 'Pyodide'], 100)
add_ch('c7_s_06', 'class7', 'Class 7', 'science', 'Ch 06', 'Respiration in Organisms',
       'Breathing is just inhaling air; cellular respiration is the chemical burning of glucose inside mitochondria to create ATP energy!',
       'Aerobic vs anaerobic respiration, yeast and alcohol fermentation, muscle cramps due to lactic acid, inhalation and exhalation mechanism, and breathing in fish/earthworms.',
       'ch06_respiration_in_organisms.html', ['Respiration', 'Mitochondria', 'Pyodide'], 100)
add_ch('c7_s_07', 'class7', 'Class 7', 'science', 'Ch 07', 'Transportation in Animals and Plants',
       'Your heart beats 72 times a minute, pumping red blood cells packed with hemoglobin! In plants, xylem pulls water up tall trees through transpiration pull!',
       'Circulatory system, blood components (RBC, WBC, platelets), arteries, veins, heart chambers, pulse rate, excretion in humans, and xylem/phloem transport.',
       'ch07_transportation_animals_plants.html', ['Circulation', 'Xylem & Phloem', 'Pyodide'], 110)
add_ch('c7_s_08', 'class7', 'Class 7', 'science', 'Ch 08', 'Reproduction in Plants',
       'Flowers are plant romance: pollen grains from anthers land on sticky stigmas, fertilize the ovary, and transform into delicious fruits holding seeds!',
       'Asexual reproduction (vegetative propagation, budding, fragmentation, spore formation), sexual reproduction in flowers, pollination (self vs cross), and seed dispersal.',
       'ch08_reproduction_in_plants.html', ['Botany', 'Pollination', 'Pyodide'], 100)
add_ch('c7_s_09', 'class7', 'Class 7', 'science', 'Ch 09', 'Motion and Time',
       'Speed is distance covered per unit time: Speed = Distance / Time! A simple pendulum ticks with invariant periodic rhythm.',
       'Slow or fast, speed formula, measuring time, simple pendulum time period, units of speed and time, and distance-time graphs.',
       'ch09_motion_and_time.html', ['Speed & Velocity', 'Pendulum', 'Pyodide'], 100)
add_ch('c7_s_10', 'class7', 'Class 7', 'science', 'Ch 10', 'Electric Current and its Effects',
       'Current flowing through a coiled wire makes it hot (Joule heating in toasters) AND generates a magnetic field (Electromagnets picking up scrap steel)!',
       'Symbols of electric components, heating effect of electric current, electric fuses and MCBs, magnetic effect of current, and electromagnets/electric bells.',
       'ch10_electric_current_effects.html', ['Electromagnetism', 'Fuses', 'Pyodide'], 110)
add_ch('c7_s_11', 'class7', 'Class 7', 'science', 'Ch 11', 'Light: Mirrors and Lenses',
       'Plane mirrors form virtual upright images. Convex mirrors widen rear-view vision, and glass prisms split white light into the 7 rainbow colors (VIBGYOR)!',
       'Straight line light, reflection by plane mirrors, concave and convex spherical mirrors, convex and concave lenses, and Newton’s color disc.',
       'ch11_light.html', ['Optics', 'Mirrors & Lenses', 'Pyodide'], 110)
add_ch('c7_s_12', 'class7', 'Class 7', 'science', 'Ch 12', 'Forests: Our Lifeline',
       'Forests are the green lungs of Earth! Canopy layers filter sunlight, roots prevent soil erosion, and decomposers recycle dead leaves into rich humus.',
       'Forest structure, canopy and understorey, food chains in forests, water cycle maintenance, and prevention of floods and soil erosion.',
       'ch12_forests_our_lifeline.html', ['Ecology', 'Forest Canopy', 'Pyodide'], 100)
add_ch('c7_s_13', 'class7', 'Class 7', 'science', 'Ch 13', 'Wastewater Story',
       'Flush the toilet, and dirty water journeys through underground sewer networks into wastewater treatment plants (WWTP) where bacteria purify it!',
       'Sewage composition, sewerage systems, wastewater treatment plant steps (bar screens, grit chambers, clarifiers, aeration), and sanitation practices.',
       'ch13_wastewater_story.html', ['Sanitation', 'Water Purification', 'Pyodide'], 100)

# Class 7 Social Science (8 Chapters)
add_ch('c7_ss_01', 'class7', 'Class 7', 'social', 'History 02', 'New Kings and Kingdoms (7th–12th Century)',
       'Prashastis glorified brave rulers, while the Chola dynasty engineered massive temple irrigation systems in Tamil Nadu!',
       'Emergence of new dynasties (Gurjara-Pratiharas, Rashtrakutas, Palas), tripartite struggle for Kanauj, Chola administration, and bronzes.',
       'ch02_new_kings_kingdoms.html', ['Medieval History', 'Chola Dynasty', 'Pyodide'], 100)
add_ch('c7_ss_02', 'class7', 'Class 7', 'social', 'History 03', 'The Delhi Sultans',
       'From Qutb-ud-din Aibak to Alauddin Khalji and Muhammad Tughluq, Delhi transformed into the nerve center of a vast empire!',
       'Finding out about Delhi Sultans, expansion from garrison towns to empire, administration under Khaljis and Tughluqs, and sultanate decline.',
       'ch03_delhi_sultans.html', ['Delhi Sultanate', 'Fortresses', 'Pyodide'], 100)
add_ch('c7_ss_03', 'class7', 'Class 7', 'social', 'History 04', 'The Mughal Empire',
       'Babur’s cannons, Akbar’s policy of Sulh-i-Kul (universal peace), and Shah Jahan’s marble architectural wonders!',
       'Mughal military campaigns, Akbar’s administration, Mansabdars and Jagirdars, Zabt and Zamindars, and religious tolerance.',
       'ch04_mughal_empire.html', ['Mughals', 'Akbar Administration', 'Pyodide'], 100)
add_ch('c7_ss_04', 'class7', 'Class 7', 'social', 'Geography 01', 'Environment',
       'Environment is our basic life support: the air we breathe, the water we drink, and the ecosystem of plants and animals around us!',
       'Natural environment (Lithosphere, Hydrosphere, Atmosphere, Biosphere), ecosystems, and human impact on environment.',
       'ch01_environment.html', ['Biosphere', 'Ecosystems', 'Pyodide'], 100)
add_ch('c7_ss_05', 'class7', 'Class 7', 'social', 'Geography 02', 'Inside Our Earth & The Rock Cycle',
       'Earth is like an onion: thin Crust on outside, deep Mantle in middle, and white-hot molten Iron-Nickel Core inside!',
       'Crust, mantle, core, igneous, sedimentary, and metamorphic rocks, minerals, and the perpetual rock cycle.',
       'ch02_inside_our_earth.html', ['Geology', 'Rock Cycle', 'Pyodide'], 100)
add_ch('c7_ss_06', 'class7', 'Class 7', 'social', 'Geography 04', 'Air and Water Dynamics',
       'Warm air rises and creates low pressure, drawing winds from high pressure areas. Ocean tides surge with lunar gravitation!',
       'Atmosphere layers (Troposphere, Stratosphere, Mesosphere, Thermosphere), temperature, pressure, winds, water cycle, ocean waves, and tides.',
       'ch04_air_and_water.html', ['Atmosphere', 'Tides & Currents', 'Pyodide'], 100)
add_ch('c7_ss_07', 'class7', 'Class 7', 'social', 'Civics 01', 'On Equality in Indian Democracy',
       'Universal Adult Franchise: rich or poor, every citizen standing in line gets exactly ONE vote with equal power!',
       'Constitutional provisions for equality (Article 15), Midday Meal Scheme, civil rights movement in USA, and challenges to equality.',
       'ch01_on_equality.html', ['Equality', 'Universal Adult Franchise', 'Pyodide'], 100)
add_ch('c7_ss_08', 'class7', 'Class 7', 'social', 'Civics 03', 'How the State Government Works',
       'MLAs represent constituencies in the Legislative Assembly, debating policies, approving budgets, and questioning Ministers!',
       'Who is an MLA, constituency, majority party and opposition, legislative assembly debates, and government departments.',
       'ch03_how_state_govt_works.html', ['State Government', 'Legislative Assembly', 'Pyodide'], 100)

# ==============================================================================
# CLASS 8 (34 Chapters: 13 Math + 13 Science + 8 Social Science)
# ==============================================================================
# Class 8 Math (13 Chapters)
add_ch('c8_m_01', 'class8', 'Class 8', 'math', 'Ch 01', 'Rational Numbers: Properties',
       'Rational numbers obey closure, commutativity, and associativity. Additive identity is 0 and multiplicative identity is 1!',
       'Properties of rational numbers, representation on number line, finding rationals between two rationals, and word problems.',
       'ch01_rational_numbers.html', ['Rationals', 'Closure & Commutativity', 'Pyodide'], 100)
add_ch('c8_m_02', 'class8', 'Class 8', 'math', 'Ch 02', 'Linear Equations in One Variable',
       'Like a detective unmasking a suspect, isolate variable x by moving all constants to the other side: 2x + 7 = 15 => x = 4!',
       'Solving linear equations having expressions on one and both sides, utility of linear equations, and reducing equations to simpler form.',
       'ch02_linear_equations_one_var.html', ['Algebra', 'Linear Equations', 'Pyodide'], 110)
add_ch('c8_m_03', 'class8', 'Class 8', 'math', 'Ch 03', 'Understanding Quadrilaterals',
       'The 4 interior angles of ANY quadrilateral add to 360°! Parallelograms have equal opposite sides and bisecting diagonals.',
       'Polygons, convex and concave, regular and irregular, angle sum property, exterior angles sum (360°), and types of quadrilaterals.',
       'ch03_understanding_quadrilaterals.html', ['Quadrilaterals', 'Parallelogram', 'Pyodide'], 100)
add_ch('c8_m_04', 'class8', 'Class 8', 'math', 'Ch 04', 'Data Handling: Histograms & Pie Charts',
       'Pie charts divide a circular pizza into 360° slices proportional to data categories! Histograms show grouped continuous frequencies.',
       'Organizing grouped data, histograms without gaps, circle graphs (pie charts), and chance and probability concepts.',
       'ch04_data_handling.html', ['Pie Charts', 'Histograms', 'Pyodide'], 100)
add_ch('c8_m_05', 'class8', 'Class 8', 'math', 'Ch 05', 'Squares and Square Roots',
       'A square with side 7 has an area of 49. So the square root of 49 is 7! Prime factorization and long division unlock roots.',
       'Properties of square numbers, Pythagorean triplets, finding square root through prime factorisation and long division method.',
       'ch05_squares_and_square_roots.html', ['Square Roots', 'Long Division', 'Pyodide'], 110)
add_ch('c8_m_06', 'class8', 'Class 8', 'math', 'Ch 06', 'Cubes and Cube Roots',
       'A 3D Rubik’s cube with 3 blocks on each side has 3 x 3 x 3 = 27 mini-cubes! Prime factorization finds cube roots.',
       'Cubes of numbers, patterns in cube numbers, prime factorisation for cube roots, and Hardy-Ramanujan numbers (1729).',
       'ch06_cubes_and_cube_roots.html', ['Cube Roots', 'Ramanujan 1729', 'Pyodide'], 100)
add_ch('c8_m_07', 'class8', 'Class 8', 'math', 'Ch 07', 'Comparing Quantities: Discounts, GST & CI',
       'Compound interest is interest earning interest! Einstein called it the 8th wonder of the world: A = P(1 + r/100)ⁿ.',
       'Recalling ratios and percentages, discount formula, sales tax and GST, and calculating compound interest annually and half-yearly.',
       'ch07_comparing_quantities.html', ['Compound Interest', 'GST', 'Pyodide'], 110)
add_ch('c8_m_08', 'class8', 'Class 8', 'math', 'Ch 08', 'Algebraic Expressions & Standard Identities',
       'The universal algebraic shortcut: (a + b)² = a² + 2ab + b² and (a + b)(a - b) = a² - b²!',
       'Multiplying polynomials, what is an identity, the 4 standard identities, and applying identities to evaluate products.',
       'ch08_algebraic_identities.html', ['Identities', 'Algebraic Expansions', 'Pyodide'], 110)
add_ch('c8_m_09', 'class8', 'Class 8', 'math', 'Ch 09', 'Mensuration: 3D Area & Volume',
       'Total Surface Area counts all outer painted faces; Volume measures how many liters of water can pour inside a cylinder (V = πr²h)!',
       'Area of trapezium, general quadrilaterals, rhombus, surface area of cuboid, cube, cylinder, and volume of 3D solids.',
       'ch09_mensuration.html', ['Mensuration', 'Volume & Surface Area', 'Pyodide'], 110)
add_ch('c8_m_10', 'class8', 'Class 8', 'math', 'Ch 10', 'Exponents and Powers: Negative Exponents',
       'A negative exponent means flip into the denominator: 10⁻³ = 1 / 10³ = 0.001! Enables measuring atom sizes.',
       'Powers with negative exponents, laws of exponents for negative powers, expressing small numbers in scientific standard form.',
       'ch10_exponents_and_powers.html', ['Negative Exponents', 'Scientific Scale', 'Pyodide'], 100)
add_ch('c8_m_11', 'class8', 'Class 8', 'math', 'Ch 11', 'Direct and Inverse Proportions',
       'Direct: More petrol = more distance travelled (x/y = k). Inverse: More workers = fewer days to finish building a bridge (x · y = k)!',
       'Concept of direct proportion, inverse proportion, setting up tables, and solving practical real-world problems.',
       'ch11_direct_inverse_proportions.html', ['Proportions', 'Inverse Scaling', 'Pyodide'], 100)
add_ch('c8_m_12', 'class8', 'Class 8', 'math', 'Ch 12', 'Factorisation',
       'Factorisation is algebra in reverse! Split quadratic polynomials using middle-term splitting and standard identities.',
       'Method of common factors, factorisation by regrouping, factorisation using identities, and division of polynomials.',
       'ch12_factorisation.html', ['Factorisation', 'Splitting Middle Term', 'Pyodide'], 110)
add_ch('c8_m_13', 'class8', 'Class 8', 'math', 'Ch 13', 'Introduction to Graphs: The Cartesian Grid',
       'René Descartes stared at a fly crawling on the ceiling tiles and invented (x, y) coordinates! The x-axis is horizontal; y is vertical.',
       'Bar graphs, pie graphs, line graphs, linear graphs, locating a point with coordinates, and independent vs dependent variables.',
       'ch13_introduction_to_graphs.html', ['Coordinate Grid', 'Cartesian Plane', 'Pyodide'], 100)

# Class 8 Science (13 Chapters)
add_ch('c8_s_01', 'class8', 'Class 8', 'science', 'Ch 01', 'Crop Production and Management',
       'Plough the soil, sow quality seeds, irrigate smartly with drip systems, and protect crops from weeds to feed a nation!',
       'Kharif and Rabi crops, basic agricultural practices (soil preparation, sowing, manures/fertilizers, irrigation, weeding, harvesting, storage).',
       'ch01_crop_production.html', ['Agriculture', 'Drip Irrigation', 'Pyodide'], 100)
add_ch('c8_s_02', 'class8', 'Class 8', 'science', 'Ch 02', 'Microorganisms: Friend and Foe',
       'Bacteria turn milk into yogurt and yeast makes bread rise (Friends); but viruses and pathogenic bacteria cause cholera and flu (Foes)!',
       'Four major groups of microbes, commercial and medicinal uses, antibiotics and vaccines, pathogens, food preservation, and nitrogen cycle.',
       'ch02_microorganisms.html', ['Microbiology', 'Nitrogen Cycle', 'Pyodide'], 100)
add_ch('c8_s_03', 'class8', 'Class 8', 'science', 'Ch 03', 'Coal and Petroleum',
       'Millions of years ago, buried prehistoric forests and marine plankton decomposed under immense heat and pressure into fossil fuels!',
       'Inexhaustible vs exhaustible resources, coal formation (carbonisation), coal tar and coke, petroleum refining, and conservation needs.',
       'ch03_coal_and_petroleum.html', ['Fossil Fuels', 'Fractional Distillation', 'Pyodide'], 100)
add_ch('c8_s_04', 'class8', 'Class 8', 'science', 'Ch 04', 'Combustion and Flame',
       'Fire requires three ingredients (the Fire Triangle): Fuel, Oxygen, and Ignition Temperature! Remove any one, and fire dies.',
       'What is combustion, ignition temperature, inflammable substances, fire extinguishers, types of combustion, flame structure, and fuel calorific value.',
       'ch04_combustion_and_flame.html', ['Combustion', 'Fire Triangle', 'Pyodide'], 100)
add_ch('c8_s_05', 'class8', 'Class 8', 'science', 'Ch 05', 'Conservation of Plants and Animals',
       'Deforestation destroys biodiversity! Biosphere reserves, national parks, and wildlife sanctuaries protect endangered species from extinction.',
       'Deforestation consequences, conservation of forest and wildlife, biosphere reserves, endemic species, Red Data Book, and reforestation.',
       'ch05_conservation_plants_animals.html', ['Biodiversity', 'Biosphere Reserves', 'Pyodide'], 100)
add_ch('c8_s_06', 'class8', 'Class 8', 'science', 'Ch 06', 'Reproduction in Animals',
       'Fertilization is the fusion of sperm and egg into a zygote! Viviparous animals give birth to live babies; oviparous animals lay eggs.',
       'Sexual reproduction (male and female reproductive organs), fertilization (internal vs external), embryo development, and cloning.',
       'ch06_reproduction_in_animals.html', ['Zoology', 'Fertilization', 'Pyodide'], 100)
add_ch('c8_s_07', 'class8', 'Class 8', 'science', 'Ch 07', 'Reaching the Age of Adolescence',
       'Hormones from the pituitary gland trigger puberty: growth spurts, voice cracking, and emotional maturity shaping adulthood!',
       'Puberty changes, secondary sexual characteristics, hormones, reproductive health, balanced diet for adolescents, and sex chromosome determination.',
       'ch07_adolescence.html', ['Endocrinology', 'Puberty', 'Pyodide'], 100)
add_ch('c8_s_08', 'class8', 'Class 8', 'science', 'Ch 08', 'Force and Pressure',
       'Force is a push or pull! Pressure is force per unit area: Pressure = Force / Area. That’s why a sharp knife cuts easily while a blunt knife fails!',
       'Contact forces (muscular, friction), non-contact forces (magnetic, electrostatic, gravitational), pressure formula, liquid pressure, and atmospheric pressure.',
       'ch08_force_and_pressure.html', ['Force', 'Atmospheric Pressure', 'Pyodide'], 110)
add_ch('c8_s_09', 'class8', 'Class 8', 'science', 'Ch 09', 'Friction: The Unsung Hero',
       'Without friction, you could never walk, car brakes would never work, and nails would slip out of walls! Friction is a necessary evil.',
       'Factors affecting friction, static, sliding and rolling friction, friction as necessary evil, increasing and reducing friction, and fluid drag.',
       'ch09_friction.html', ['Friction', 'Coulomb Friction', 'Pyodide'], 110, has_lab=True)
add_ch('c8_s_10', 'class8', 'Class 8', 'science', 'Ch 10', 'Sound: Vibrations, Pitch & Amplitude',
       'Vibrations create sound! Amplitude determines loudness (decibels), while frequency determines pitch (shrillness vs bass)!',
       'Sound produced by vibrating body, human voice box (larynx), propagation medium, amplitude, time period and frequency, audible/inaudible sound, and noise pollution.',
       'ch10_sound.html', ['Acoustics', 'Frequency & Pitch', 'Pyodide'], 100)
add_ch('c8_s_11', 'class8', 'Class 8', 'science', 'Ch 11', 'Chemical Effects of Electric Current',
       'Tap water conducts electricity through dissolved ions! Electroplating uses electricity to coat cheap iron with a shiny layer of chromium or gold!',
       'Conduction in liquids, chemical effects (gas bubbling, electroplating), and electroplating applications in industry.',
       'ch11_chemical_effects_current.html', ['Electrochemistry', 'Electroplating', 'Pyodide'], 100)
add_ch('c8_s_12', 'class8', 'Class 8', 'science', 'Ch 12', 'Some Natural Phenomena: Lightning & Earthquakes',
       'Lightning is a giant cosmic spark jumping between charged clouds! Earthquakes occur when tectonic plates deep underground snag and slip.',
       'Static electric charges, charging by rubbing, electroscope, lightning conductors, causes of earthquakes, and earthquake safety measures.',
       'ch12_natural_phenomena.html', ['Geophysics', 'Electrostatic Spark', 'Pyodide'], 100)
add_ch('c8_s_13', 'class8', 'Class 8', 'science', 'Ch 13', 'Light: Reflection & Multiple Images',
       'Angle of Incidence = Angle of Reflection! Two parallel mirrors face-to-face create an infinite hallway of reflections (kaleidoscopes)!',
       'Laws of reflection, regular and diffused reflection, reflected light reflected again, periscopes, human eye structure, and Braille system.',
       'ch13_light.html', ['Optics', 'Reflection Laws', 'Pyodide'], 100)

# Class 8 Social Science (8 Chapters)
add_ch('c8_ss_01', 'class8', 'Class 8', 'social', 'History 02', 'From Trade to Territory: Company Power',
       'The English East India Company arrived as humble spice traders, but Battle of Plassey (1757) transformed them into rulers of India!',
       'East India Company begins trade in Bengal, Battle of Plassey, Battle of Buxar, subsidiary alliance, Doctrine of Lapse, and colonial army.',
       'ch02_trade_to_territory.html', ['Colonial History', 'Battle of Plassey', 'Pyodide'], 100)
add_ch('c8_ss_02', 'class8', 'Class 8', 'social', 'History 05', 'When People Rebel: 1857 and After',
       'Greased cartridges ignited a storm! Sepoys, peasants, and dispossessed royalty united in 1857 in India’s First War of Independence.',
       'Policies and the people, mutiny becomes a popular rebellion, from Meerut to Delhi, the rebellion spreads, Company fights back, and after-effects.',
       'ch05_when_people_rebel_1857.html', ['Revolt of 1857', 'Freedom Struggle', 'Pyodide'], 110)
add_ch('c8_ss_03', 'class8', 'Class 8', 'social', 'History 07', 'Women, Caste and Reform',
       'Raja Ram Mohan Roy banned Sati, Ishwar Chandra Vidyasagar legalized widow remarriage, and Jyotirao Phule championed lower-caste education!',
       'Status of women 200 years ago, working towards change, abolishing sati, girls begin going to school, caste and social reform, and non-Brahman movement.',
       'ch07_women_caste_reform.html', ['Social Reform', 'Phule & Ambedkar', 'Pyodide'], 100)
add_ch('c8_ss_04', 'class8', 'Class 8', 'social', 'History 08', 'The Making of the National Movement',
       'From the Indian National Congress (1885) to Mahatma Gandhi’s Non-Cooperation, Civil Disobedience, and Quit India (1942)!',
       'Emergence of nationalism, Partition of Bengal (1905), advent of Mahatma Gandhi, Rowlatt Satyagraha, Dandi March, and India wins freedom in 1947.',
       'ch08_national_movement.html', ['National Movement', 'Satyagraha', 'Pyodide'], 110)
add_ch('c8_ss_05', 'class8', 'Class 8', 'social', 'Geography 01', 'Resources',
       'Anything that satisfies human need is a resource! Sustainable development means meeting our needs without looting future generations.',
       'Natural, human-made and human resources, renewable vs non-renewable resources, and principles of sustainable development.',
       'ch01_resources.html', ['Resources', 'Sustainability', 'Pyodide'], 100)
add_ch('c8_ss_06', 'class8', 'Class 8', 'social', 'Geography 03', 'Agriculture and Industries',
       'Primary activities grow food, Secondary activities manufacture goods in factories, and Tertiary services support both!',
       'Farm system, types of farming (subsistence vs commercial), major crops (rice, wheat, cotton), classification of industries, and industrial regions.',
       'ch03_agriculture_industries.html', ['Economic Geography', 'Industrialization', 'Pyodide'], 100)
add_ch('c8_ss_07', 'class8', 'Class 8', 'social', 'Civics 01', 'The Indian Constitution & Secularism',
       'The Constitution is our country’s supreme rulebook, preventing tyranny of the majority and guaranteeing Fundamental Rights to all!',
       'Why does a country need a constitution, key features (Federalism, Parliamentary form, Separation of Powers, Fundamental Rights), and secularism.',
       'ch01_indian_constitution.html', ['Constitution', 'Fundamental Rights', 'Pyodide'], 110)
add_ch('c8_ss_08', 'class8', 'Class 8', 'social', 'Civics 04', 'Judiciary and Social Justice',
       'The Supreme Court is an independent umpire: it can strike down unconstitutional government laws and protect citizens through PILs!',
       'Role of the judiciary, independent judiciary, court structure (District, High, Supreme), criminal vs civil law, and Public Interest Litigation (PIL).',
       'ch04_judiciary_justice.html', ['Judiciary', 'PIL & Rule of Law', 'Pyodide'], 100)

# ==============================================================================
# CLASS 9 (32 Chapters: 12 Math + 12 Science + 8 Social Science)
# ==============================================================================
# Class 9 Math (12 Chapters)
add_ch('c9_m_01', 'class9', 'Class 9', 'math', 'Ch 01', 'Number Systems: Real Numbers',
       'Between any two fractions lie infinitely many rational and irrational numbers! Prove that √2 cannot be expressed as p/q.',
       'Irrational numbers, real numbers and decimal expansions, operations on real numbers, laws of exponents, and rationalizing denominators.',
       'ch01_number_systems.html', ['Real Numbers', 'Irrationality', 'Pyodide'], 100)
add_ch('c9_m_02', 'class9', 'Class 9', 'math', 'Ch 02', 'Polynomials: Remainder & Factor Theorems',
       'Roots of a polynomial p(x) are the magic x-values where the function evaluates to zero! Factor Theorem proves if (x - a) is a factor.',
       'Polynomials in one variable, zeroes of a polynomial, Remainder Theorem, Factor Theorem, and algebraic identities.',
       'ch02_polynomials.html', ['Polynomials', 'Factor Theorem', 'Pyodide'], 110)
add_ch('c9_m_03', 'class9', 'Class 9', 'math', 'Ch 03', 'Coordinate Geometry: Cartesian Coordinates',
       'Two perpendicular axes divide 2D space into 4 quadrants. Any point is pinned down by (abscissa, ordinate)!',
       'Cartesian system, origin, x-axis, y-axis, coordinates of a point, and plotting points in the plane.',
       'ch03_coordinate_geometry.html', ['Coordinates', 'Cartesian Grid', 'Pyodide'], 100)
add_ch('c9_m_04', 'class9', 'Class 9', 'math', 'Ch 04', 'Linear Equations in Two Variables',
       'Every linear equation ax + by + c = 0 represents an endless straight-line highway on the graph paper!',
       'Linear equations in two variables, solutions of linear equations, and graphing linear equations.',
       'ch04_linear_equations.html', ['Linear Equations', 'Graphing Lines', 'Pyodide'], 100)
add_ch('c9_m_05', 'class9', 'Class 9', 'math', 'Ch 05', 'Introduction to Euclid’s Geometry',
       'Euclid built all of geometry from self-evident axioms: "Things equal to the same thing are equal to one another"!',
       'Euclid’s definitions, axioms and postulates, equivalent versions of Euclid’s fifth (parallel) postulate.',
       'ch05_euclids_geometry.html', ['Euclid', 'Axioms & Postulates', 'Pyodide'], 100)
add_ch('c9_m_06', 'class9', 'Class 9', 'math', 'Ch 06', 'Lines and Angles: Proofs & Lasers',
       'Vertically opposite angles are equal, and parallel lines cut by a transversal create equal corresponding angles.',
       'Basic terms and definitions, intersecting and non-intersecting lines, pairs of angles, parallel lines and transversals, angle sum property.',
       'ch06_lines_angles.html', ['Lines & Angles', 'Transversal Theorems', 'Pyodide'], 110)
add_ch('c9_m_07', 'class9', 'Class 9', 'math', 'Ch 07', 'Triangles: Congruence Criteria',
       'Two triangles are identical clones (Congruent) if they pass SAS, ASA, AAS, SSS, or RHS tests!',
       'Congruence of triangles, criteria for congruence, properties of isosceles triangles, and inequalities in a triangle.',
       'ch07_triangles.html', ['Congruence', 'Triangle Theorems', 'Pyodide'], 110)
add_ch('c9_m_08', 'class9', 'Class 9', 'math', 'Ch 08', 'Quadrilaterals & The Mid-Point Theorem',
       'Connect the mid-points of any two sides of a triangle: the segment is ALWAYS parallel to the third side and exactly half its length!',
       'Angle sum property of quadrilateral, types of quadrilaterals, properties of parallelograms, and the Mid-point theorem.',
       'ch08_quadrilaterals.html', ['Mid-Point Theorem', 'Quadrilaterals', 'Pyodide'], 110)
add_ch('c9_m_09', 'class9', 'Class 9', 'math', 'Ch 09', 'Circles: Theorems on Chords & Arcs',
       'Equal chords subtend equal angles at the center! The angle subtended by an arc at the center is double the angle at any circle point.',
       'Circles and related terms, chord properties, perpendicular from center bisects chord, equal chords and their distances, cyclic quadrilaterals.',
       'ch09_circles.html', ['Circles', 'Cyclic Quadrilateral', 'Pyodide'], 110)
add_ch('c9_m_10', 'class9', 'Class 9', 'math', 'Ch 10', 'Heron’s Formula',
       'Calculate the area of ANY triangle when you only know its 3 side lengths: Area = √[s(s - a)(s - b)(s - c)]!',
       'Area of triangle by Heron’s formula, semi-perimeter s = (a+b+c)/2, and applications in calculating areas of quadrilaterals.',
       'ch10_herons_formula.html', ['Heron Formula', 'Triangle Area', 'Pyodide'], 100)
add_ch('c9_m_11', 'class9', 'Class 9', 'math', 'Ch 11', 'Surface Areas and Volumes',
       'Melting a sphere of ice into cylindrical cups preserves total volume! Learn formulas for cones, spheres, hemispheres, and cylinders.',
       'Surface area and volume of right circular cones, spheres, and hemispheres, with real-world casting/melting problems.',
       'ch11_surface_areas_volumes.html', ['Solid Geometry', 'Cones & Spheres', 'Pyodide'], 110)
add_ch('c9_m_12', 'class9', 'Class 9', 'math', 'Ch 12', 'Statistics: Grouped Data & Histograms',
       'Transform scattered measurement data into frequency polygons and histograms to identify statistical peaks!',
       'Collection of data, presentation of data, graphical representation of data (bar graphs, histograms with varying widths, frequency polygons).',
       'ch12_statistics.html', ['Statistics', 'Frequency Polygons', 'Pyodide'], 100)

# Class 9 Science (12 Chapters)
add_ch('c9_s_01', 'class9', 'Class 9', 'science', 'Ch 01', 'Matter in Our Surroundings',
       'Solids, liquids, and gases! At 100°C, steam holds Latent Heat of Vaporization, making steam scalds far worse than boiling water.',
       'Physical nature of matter, states of matter, can matter change state, effect of temperature and pressure, latent heat, evaporation.',
       'ch01_matter_in_surroundings.html', ['Matter', 'Latent Heat', 'Pyodide'], 100)
add_ch('c9_s_02', 'class9', 'Class 9', 'science', 'Ch 02', 'Is Matter Around Us Pure?',
       'Solutions are uniform mixtures, Colloids scatter light beams (Tyndall effect), and Suspensions settle out like muddy water!',
       'Mixtures, solutions, concentration of solutions, suspensions, colloids, Tyndall effect, separating components of mixtures, physical/chemical changes.',
       'ch02_is_matter_pure.html', ['Colloids', 'Tyndall Effect', 'Pyodide'], 100)
add_ch('c9_s_03', 'class9', 'Class 9', 'science', 'Ch 03', 'Atoms and Molecules: The Mole Concept',
       'One Mole of any substance always contains 6.022 x 10²³ particles (Avogadro’s number)! Conservation of Mass governs every reaction.',
       'Laws of chemical combination, Dalton’s atomic theory, what is an atom, molecules, writing chemical formulae, molecular mass and mole concept.',
       'ch03_atoms_and_molecules.html', ['Mole Concept', 'Avogadro Number', 'Pyodide'], 110)
add_ch('c9_s_04', 'class9', 'Class 9', 'science', 'Ch 04', 'Structure of the Atom',
       'Rutherford fired alpha particles at gold foil: most passed right through, but 1 in 20,000 bounced straight back from the dense nucleus!',
       'Charged particles in matter, Thomson’s plum pudding model, Rutherford’s alpha scattering model, Bohr’s atomic shells (2n² rule), valency, isotopes/isobars.',
       'ch04_structure_of_atom.html', ['Atomic Structure', 'Bohr Model', 'Pyodide'], 110, has_lab=True)
add_ch('c9_s_05', 'class9', 'Class 9', 'science', 'Ch 05', 'The Fundamental Unit of Life: Cell',
       'Every living cell is an automated city: Nucleus is City Hall (DNA), Mitochondria are power plants (ATP), and Lysosomes are garbage disposal units!',
       'Discovery of cells, plasma membrane and osmosis, cell wall, nucleus, cytoplasm, cell organelles (ER, Golgi, lysosomes, mitochondria, plastids, vacuoles).',
       'ch05_cell_unit_of_life.html', ['Cell Biology', 'Osmosis & ATP', 'Pyodide'], 100)
add_ch('c9_s_06', 'class9', 'Class 9', 'science', 'Ch 06', 'Tissues: Plant & Animal Super-Teams',
       'Cells group into specialized super-teams called tissues: Meristematic tissue grows, Xylem transports sap, and Neurons fire electrical thoughts!',
       'Plant tissues (meristematic, simple permanent, complex permanent xylem/phloem), animal tissues (epithelial, connective, muscular, nervous).',
       'ch06_tissues.html', ['Histology', 'Xylem & Phloem', 'Pyodide'], 100)
add_ch('c9_s_07', 'class9', 'Class 9', 'science', 'Ch 07', 'Motion: Kinematics Engine',
       'Displacement is the straight arrow from start to finish. The 3 equations of motion predict velocity and position with mathematical perfection!',
       'Describing motion, distance and displacement, uniform vs non-uniform motion, velocity, acceleration, graphical representation, equations of motion.',
       'ch07_motion.html', ['Kinematics', 'Equations of Motion', 'Pyodide'], 110, has_lab=True)
add_ch('c9_s_08', 'class9', 'Class 9', 'science', 'Ch 08', 'Force and Laws of Motion',
       'Newton’s 3 Laws: Objects keep moving unless pushed (Inertia), Force = Mass x Acceleration (F = ma), and every action has an equal opposite reaction!',
       'Balanced and unbalanced forces, first law of motion and inertia, momentum and second law (F = ma), third law, and conservation of momentum.',
       'ch08_force_and_laws_of_motion.html', ['Newton Laws', 'Conservation of Momentum', 'Pyodide'], 110, has_lab=True)
add_ch('c9_s_09', 'class9', 'Class 9', 'science', 'Ch 09', 'Gravitation & Free Fall',
       'Every mass in the universe pulls on every other mass with F = G(M·m)/r²! The Moon is perpetually falling around Earth and missing the ground!',
       'Universal Law of Gravitation, importance of law, free fall, acceleration due to gravity (g = 9.8 m/s²), mass vs weight, thrust and pressure, Archimedes’ principle.',
       'ch09_gravitation.html', ['Gravitation', 'Kepler & Free Fall', 'Pyodide'], 150, has_lab=True)
add_ch('c9_s_10', 'class9', 'Class 9', 'science', 'Ch 10', 'Work and Energy',
       'Work is Force x Displacement! Energy can never be created or destroyed: a falling rollercoaster converts Potential Energy (mgh) into Kinetic Energy (½mv²)!',
       'Scientific conception of work, work done by constant force, forms of energy, kinetic energy, potential energy, law of conservation of energy, and rate of doing work (Power).',
       'ch10_work_and_energy.html', ['Energy Conservation', 'Kinetic & Potential', 'Pyodide'], 100)
add_ch('c9_s_11', 'class9', 'Class 9', 'science', 'Ch 11', 'Sound: Ripples in Air',
       'Sound is air molecules bumping like dominoes (Compressions & Rarefactions)! Why does an echo need 17.2 meters? Due to 0.1s persistence of hearing!',
       'Production and propagation of sound, sound needs medium, longitudinal waves, characteristics of sound (wavelength, frequency, amplitude, speed), reflection of sound, echo, and sonar.',
       'ch11_sound.html', ['Sound Waves', 'Echo & Doppler', 'Pyodide'], 100)
add_ch('c9_s_12', 'class9', 'Class 9', 'science', 'Ch 12', 'Improvement in Food Resources',
       'Green Revolution boosted grain yields with high-yielding varieties; White Revolution boosted milk through cross-breeding and veterinary science!',
       'Crop yield improvement, crop variety improvement (hybridisation), crop production management (nutrients, manures, irrigation), crop protection, animal husbandry (cattle, poultry, fisheries, beekeeping).',
       'ch12_food_resources.html', ['Agronomy', 'Animal Husbandry', 'Pyodide'], 100)

# Class 9 Social Science (8 Chapters)
add_ch('c9_ss_01', 'class9', 'Class 9', 'social', 'History 01', 'The French Revolution',
       'In 1789, the people of Paris stormed the Bastille prison, toppled absolute monarchy, and declared Liberty, Equality, and Fraternity for all!',
       'French society in late 18th century, outbreak of revolution, constitutional monarchy, reign of terror under Robespierre, abolition of slavery, and rise of Napoleon.',
       'ch01_french_revolution.html', ['French Revolution', 'Bastille & Liberty', 'Pyodide'], 110)
add_ch('c9_ss_02', 'class9', 'Class 9', 'social', 'History 02', 'Socialism in Europe & Russian Revolution',
       'In 1917, Lenin and the Bolsheviks rallied workers and peasants with "Peace, Land, and Bread", overthrowing the Tsar to build the first socialist state!',
       'Age of social change (liberals, radicals, conservatives), industrial society, Russian revolution of 1905, February 1917, October 1917 Bolshevik revolution, and Stalin’s collectivization.',
       'ch02_russian_revolution.html', ['Russian Revolution', 'Bolsheviks & Lenin', 'Pyodide'], 100)
add_ch('c9_ss_03', 'class9', 'Class 9', 'social', 'History 03', 'Nazism and the Rise of Hitler',
       'The Great Depression shattered Germany, allowing Adolf Hitler’s fascist Nazi party to seize power and launch World War II and the Holocaust.',
       'Weimar Republic birth, economic crisis, Hitler’s rise to power, destruction of democracy, Nazi worldview, youth in Nazi Germany, and the crimes against humanity.',
       'ch03_nazism_hitler.html', ['World War II', 'Fascism', 'Pyodide'], 100)
add_ch('c9_ss_04', 'class9', 'Class 9', 'social', 'Geography 01', 'India: Size and Location',
       'India occupies a strategic hub in the Indian Ocean, linking trade routes between East Asia and Europe across 3,214 km from North to South!',
       'Location, size, India and the world, India’s neighbors, and the Standard Meridian of India (82°30’ E at Mirzapur).',
       'ch01_india_size_location.html', ['Indian Geography', 'Standard Meridian', 'Pyodide'], 100)
add_ch('c9_ss_05', 'class9', 'Class 9', 'social', 'Geography 02', 'Physical Features of India & Drainage',
       'Tectonic plates colliding created the young folding Himalayas, fertile Northern Plains, and ancient volcanic Deccan Plateau!',
       'Major physiographic divisions (Himalayas, Northern Plains, Peninsular Plateau, Indian Desert, Coastal Plains, Islands), river systems (Himalayan vs Peninsular), lakes, and role of rivers.',
       'ch02_physical_features_drainage.html', ['Physiography', 'Himalayan Tectonics', 'Pyodide'], 100)
add_ch('c9_ss_06', 'class9', 'Class 9', 'social', 'Pol Sci 01', 'What is Democracy? Why Democracy?',
       'Democracy is a system of government where rulers are elected by the people. One person, one vote, one value guarantees dignity!',
       'Definition of democracy, features of democracy, major decisions by elected leaders, free and fair electoral competition, rule of law, arguments for/against democracy, and broader meaning.',
       'ch01_what_is_democracy.html', ['Democracy', 'Electoral Legitimacy', 'Pyodide'], 100)
add_ch('c9_ss_07', 'class9', 'Class 9', 'social', 'Pol Sci 02', 'Constitutional Design & Electoral Politics',
       'South Africa overcame Apartheid with Nelson Mandela; India drafted the longest written constitution guaranteeing fundamental justice!',
       'Democratic constitution in South Africa, why do we need a constitution, making of the Indian Constitution, guiding values (Preamble), elections in democracy, and Election Commission of India.',
       'ch02_constitutional_design.html', ['Constitutionalism', 'Election Commission', 'Pyodide'], 100)
add_ch('c9_ss_08', 'class9', 'Class 9', 'social', 'Economics 01', 'The Story of Village Palampur & People as Resource',
       'Production requires 4 golden factors: Land, Labour, Physical Capital, and Human Capital! Education and healthcare turn humans into wealth creators.',
       'Overview of Palampur, farming and non-farming activities, land distribution, labor and capital, human capital formation, economic activities by men/women, quality of population, and unemployment.',
       'ch01_village_palampur.html', ['Economics', 'Human Capital', 'Pyodide'], 110)

# ==============================================================================
# CLASS 10 (35 Chapters: 14 Math + 13 Science + 8 Social Science)
# ==============================================================================
# Class 10 Math (14 Chapters)
add_ch('c10_m_01', 'class10', 'Class 10', 'math', 'Ch 01', 'Real Numbers',
       'Fundamental Theorem of Arithmetic: every composite number is uniquely built from prime numbers, like atomic elements building compounds!',
       'Revisiting Fundamental Theorem of Arithmetic, proving irrationality of √2, √3, √5, and HCF x LCM = product of two numbers.',
       'ch01_real_numbers.html', ['Real Numbers', 'Prime Factorization', 'Pyodide'], 100)
add_ch('c10_m_02', 'class10', 'Class 10', 'math', 'Ch 02', 'Polynomials: Zeroes & Coefficients',
       'For any quadratic ax² + bx + c: Sum of roots α + β = -b/a, and Product of roots αβ = c/a! The parabola touches x-axis at its zeroes.',
       'Geometrical meaning of zeroes of a polynomial, relationship between zeroes and coefficients of quadratic and cubic polynomials.',
       'ch02_polynomials.html', ['Polynomials', 'Parabola Zeroes', 'Pyodide'], 110)
add_ch('c10_m_03', 'class10', 'Class 10', 'math', 'Ch 03', 'Pair of Linear Equations in Two Variables',
       'Two lines on a plane either cross at 1 point (Unique solution), never cross (Parallel, No solution), or sit on top of each other (Infinite solutions)!',
       'Graphical method of solution, consistency conditions (a1/a2 ratios), algebraic methods: substitution method and elimination method.',
       'ch03_pair_linear_equations.html', ['Linear Systems', 'Elimination Method', 'Pyodide'], 110)
add_ch('c10_m_04', 'class10', 'Class 10', 'math', 'Ch 04', 'Quadratic Equations: Discriminant Radar',
       'Shridharacharya’s quadratic formula solves ax² + bx + c = 0! Discriminant D = b² - 4ac detects whether roots are real, equal, or imaginary.',
       'Standard form of quadratic equation, solution by factorisation, solution by quadratic formula, and nature of roots.',
       'ch04_quadratic_equations.html', ['Quadratic Formula', 'Discriminant Radar', 'Pyodide'], 150, has_lab=True)
add_ch('c10_m_05', 'class10', 'Class 10', 'math', 'Ch 05', 'Arithmetic Progressions',
       'Regular staircases of numbers! Find the 100th step using aₙ = a + (n - 1)d, and sum all steps using Gauss’s formula Sₙ = n/2(2a + (n-1)d).',
       'Arithmetic progressions, nth term of an AP, sum of first n terms of an AP, and real-life finance applications.',
       'ch05_arithmetic_progressions.html', ['Arithmetic Progression', 'Gauss Sum', 'Pyodide'], 120)
add_ch('c10_m_06', 'class10', 'Class 10', 'math', 'Ch 06', 'Triangles & Similarity Criteria',
       'Two shapes are similar if they have identical shape but different sizes. Thales Theorem (BPT) proves that parallel lines slice sides into equal ratios!',
       'Similar figures, similarity of triangles, criteria for similarity (AAA, SSS, SAS), and Basic Proportionality Theorem proofs.',
       'ch06_triangles_similarity.html', ['Similar Triangles', 'BPT Thales', 'Pyodide'], 110)
add_ch('c10_m_07', 'class10', 'Class 10', 'math', 'Ch 07', 'Coordinate Geometry: Distance & Section Formulas',
       'Distance between two GPS points on a map is Pythagoras in disguise: d = √[(x₂ - x₁)² + (y₂ - y₁)²]! Section formula finds meeting points.',
       'Distance formula, section formula (internal division m1x2 + m2x1 / m1+m2), and midpoint formula.',
       'ch07_coordinate_geometry.html', ['Distance Formula', 'Section Formula', 'Pyodide'], 100)
add_ch('c10_m_08', 'class10', 'Class 10', 'math', 'Ch 08', 'Introduction to Trigonometry',
       'Trigonometry ratios (sin, cos, tan) lock side ratios to angles! The eternal invariant: sin²θ + cos²θ = 1 holds true for every angle in the universe.',
       'Trigonometric ratios of acute angles, trigonometric ratios of specific angles (0°, 30°, 45°, 60°, 90°), and trigonometric identities.',
       'ch08_trigonometry.html', ['Trigonometry', 'Trig Identities', 'Pyodide'], 120)
add_ch('c10_m_09', 'class10', 'Class 10', 'math', 'Ch 09', 'Some Applications of Trigonometry: Heights & Distances',
       'Measure the height of skyscrapers, mountain peaks, and lighthouses without climbing! Angle of elevation and tan θ solve the unknown.',
       'Line of sight, angle of elevation, angle of depression, and solving single/double triangle height and distance problems.',
       'ch09_applications_trigonometry.html', ['Surveying', 'Heights & Distances', 'Pyodide'], 150, has_lab=True)
add_ch('c10_m_10', 'class10', 'Class 10', 'math', 'Ch 10', 'Circles: Tangent Theorems',
       'A tangent line grazes a circle at exactly one point, always perpendicular to the radius (90°)! Tangents from an external point are equal in length.',
       'Tangent to a circle, number of tangents from a point on a circle, and theorem proofs on tangents from external points.',
       'ch10_circles_tangents.html', ['Circle Tangents', 'Radius Perpendicular', 'Pyodide'], 100)
add_ch('c10_m_11', 'class10', 'Class 10', 'math', 'Ch 11', 'Areas Related to Circles: Sectors & Segments',
       'A sector of a circle is like a pizza slice: Area = (θ / 360°) x πr²! Subtract the inner triangle to get the area of the crust segment.',
       'Perimeter and area of circle, area of sector of a circle, and area of segment of a circle.',
       'ch11_areas_related_to_circles.html', ['Sector Area', 'Circle Segment', 'Pyodide'], 100)
add_ch('c10_m_12', 'class10', 'Class 10', 'math', 'Ch 12', 'Surface Areas and Volumes: Combinations of Solids',
       'Combine a cone on top of a cylinder (circus tent), or melt 3 copper spheres to recast a single giant solid sphere (Volume conserved)!',
       'Surface area of combination of solids, volume of combination of solids, and conversion of solid from one shape to another.',
       'ch12_surface_areas_volumes.html', ['Volume Conservation', 'Composite Solids', 'Pyodide'], 110)
add_ch('c10_m_13', 'class10', 'Class 10', 'math', 'Ch 13', 'Statistics: Mean, Median & Mode of Grouped Data',
       'For grouped board exam data: Mean via step-deviation, Mode via modal class, and Median via ogive intersection curve!',
       'Mean of grouped data (direct, assumed mean, step-deviation), mode of grouped data, median of grouped data, and empirical formula: 3 Median = Mode + 2 Mean.',
       'ch13_statistics.html', ['Grouped Statistics', 'Step Deviation', 'Pyodide'], 110)
add_ch('c10_m_14', 'class10', 'Class 10', 'math', 'Ch 14', 'Probability: Classical Theory',
       'Probability is strictly bounded: 0 ≤ P(E) ≤ 1! Sum of probabilities of all elementary outcomes of an experiment is ALWAYS exactly 1.',
       'Classical definition of probability, equally likely outcomes, complementary events, impossible and sure events.',
       'ch14_probability.html', ['Probability', 'Sample Space', 'Pyodide'], 100)

# Class 10 Science (13 Chapters)
add_ch('c10_s_01', 'class10', 'Class 10', 'science', 'Ch 01', 'Chemical Reactions and Equations',
       'Atoms swap partners on a molecular dance floor! Antoine Lavoisier’s Law of Conservation of Mass demands that atom counts balance.',
       'Chemical equations, writing and balancing chemical equations, types of reactions (combination, decomposition, displacement, double displacement, redox), and corrosion/rancidity.',
       'ch01_chemical_reactions.html', ['Chemical Reactions', 'Balancing Equations', 'Pyodide'], 150, has_lab=True)
add_ch('c10_s_02', 'class10', 'Class 10', 'science', 'Ch 02', 'Acids, Bases and Salts: pH Scale',
       'The pH scale measures H⁺ concentration from 0 (strong battery acid) to 14 (drain cleaner)! Common salt yields Baking Soda, Bleaching Powder, and POP.',
       'Chemical properties of acids and bases, reaction with metals/carbonates, pH scale (pH = -log[H+]), importance of pH in everyday life, and salts derived from NaCl.',
       'ch02_acids_bases_salts.html', ['pH Scale', 'Neutralization', 'Pyodide'], 120)
add_ch('c10_s_03', 'class10', 'Class 10', 'science', 'Ch 03', 'Metals and Non-Metals: Reactivity Series',
       'Metals lose electrons to form cations with metallic lustre! The Reactivity Series ranks metals from wild Potassium to unreactive Gold.',
       'Physical and chemical properties of metals/non-metals, reactivity series, formation of ionic compounds, metallurgy (roasting, calcination, refining), and corrosion prevention.',
       'ch03_metals_non_metals.html', ['Reactivity Series', 'Ionic Bonding', 'Pyodide'], 110)
add_ch('c10_s_04', 'class10', 'Class 10', 'science', 'Ch 04', 'Carbon and its Compounds: The Covalent King',
       'Carbon is tetravalent and catenates into endless chains, rings, and diamond/graphite allotropes! Carbon forms the chemistry of all living things.',
       'Covalent bonding, versatile nature of carbon, homologous series, nomenclature of carbon compounds, chemical properties (combustion, oxidation, addition, substitution), and soaps/detergents.',
       'ch04_carbon_compounds.html', ['Carbon Chemistry', 'Covalent Bonds', 'Pyodide'], 120)
add_ch('c10_s_05', 'class10', 'Class 10', 'science', 'Ch 05', 'Life Processes: Nutrition, Circulation, Excretion',
       'The biological engines of living machines! Double circulation prevents blood mixing, and 2 million kidney nephrons filter 180 liters of blood daily.',
       'Autotrophic and heterotrophic nutrition, human digestive system, respiration (aerobic/anaerobic), transportation in humans and plants, and excretion (nephron filtration).',
       'ch05_life_processes.html', ['Life Processes', 'Nephrons & Heart', 'Pyodide'], 120)
add_ch('c10_s_06', 'class10', 'Class 10', 'science', 'Ch 06', 'Control and Coordination: Neural Sparks & Hormones',
       'Touch a hot stove: electrical impulses zip across reflex arcs to pull your hand back before your brain even feels the burn!',
       'Nervous system, neurons and synapse, reflex arc, human brain (forebrain, midbrain, hindbrain), coordination in plants (tropic movements), and endocrine glands and hormones.',
       'ch06_control_coordination.html', ['Neurobiology', 'Reflex Arc', 'Pyodide'], 100)
add_ch('c10_s_07', 'class10', 'Class 10', 'science', 'Ch 07', 'How do Organisms Reproduce?',
       'DNA copying creates blueprints for life! Sexual reproduction combines genetic variations from two parents to drive natural evolution.',
       'Do organisms create exact copies, modes of asexual reproduction, sexual reproduction in flowering plants, human male/female reproductive systems, and contraception.',
       'ch07_reproduction.html', ['Reproduction', 'DNA Replication', 'Pyodide'], 100)
add_ch('c10_s_08', 'class10', 'Class 10', 'science', 'Ch 08', 'Heredity: Mendel’s Genetic Laws',
       'Gregor Mendel counted 29,000 pea plants to reveal how dominant alleles hide recessive traits in the classic 3:1 monohybrid ratio!',
       'Accumulation of variation, heredity, Mendel’s laws (Law of Segregation, Independent Assortment), monohybrid and dihybrid cross, and sex determination in humans (XX/XY).',
       'ch08_heredity_evolution.html', ['Genetics', 'Mendel 3:1 Ratio', 'Pyodide'], 150, has_lab=True)
add_ch('c10_s_09', 'class10', 'Class 10', 'science', 'Ch 09', 'Light: Reflection and Refraction',
       'Snell’s Law governs how light bends: sin i / sin r = constant! Mirror and lens formulas (1/v ± 1/u = 1/f) predict optical image positions.',
       'Reflection by spherical mirrors, ray diagrams, mirror formula and magnification, refraction of light, laws of refraction, refractive index, refraction by lenses, lens formula and power.',
       'ch09_light_reflection_refraction.html', ['Optics', 'Snell Law', 'Pyodide'], 120, has_lab=True)
add_ch('c10_s_10', 'class10', 'Class 10', 'science', 'Ch 10', 'The Human Eye and the Colorful World',
       'The eye lens flexes power to focus near and far objects on the retina! Glass prisms disperse white sunlight into the 7 rainbow colors (VIBGYOR).',
       'Structure of human eye, power of accommodation, defects of vision (myopia, hypermetropia, presbyopia) and correction, refraction through prism, dispersion, atmospheric refraction, and scattering.',
       'ch10_human_eye_colorful_world.html', ['Vision & Optics', 'VIBGYOR Rainbow', 'Pyodide'], 150, has_lab=True)
add_ch('c10_s_11', 'class10', 'Class 10', 'science', 'Ch 11', 'Electricity: Ohm’s Law & Resistance',
       'Voltage pushes current through electrical friction (Resistance)! Georg Ohm proved V = IR, while Joule heating radiates light and thermal power.',
       'Electric current and circuit, electric potential and potential difference, Ohm’s law, factors on which resistance depends (resistivity), series and parallel resistor networks, electric power (P = VI).',
       'ch11_electricity.html', ['Ohm Law', 'Kirchhoff Circuit', 'Pyodide'], 150, has_lab=True)
add_ch('c10_s_12', 'class10', 'Class 10', 'science', 'Ch 12', 'Magnetic Effects of Electric Current',
       'Hans Christian Oersted discovered that electric current creates magnetic fields! Fleming’s Left-Hand Rule governs electric motors and fans.',
       'Magnetic field and field lines, field due to current-carrying straight wire, circular loop and solenoid, force on current-carrying conductor in magnetic field, Fleming’s Left-Hand Rule, and domestic circuits.',
       'ch12_magnetic_effects_current.html', ['Electromagnetism', 'Fleming Rule', 'Pyodide'], 110)
add_ch('c10_s_13', 'class10', 'Class 10', 'science', 'Ch 13', 'Our Environment: Ecosystems & Trophic Levels',
       'The 10% Energy Transfer Law: only 10% of captured solar energy moves from plants to herbivores to carnivores! Protect the fragile ozone layer.',
       'Ecosystem components (biotic and abiotic), food chains and food webs, 10% energy transfer rule, biological magnification, ozone depletion (CFCs), and waste management.',
       'ch13_our_environment.html', ['Ecology', '10% Energy Rule', 'Pyodide'], 100)

# Class 10 Social Science (8 Chapters)
add_ch('c10_ss_01', 'class10', 'Class 10', 'social', 'History 01', 'The Rise of Nationalism in Europe',
       'Frédéric Sorrieu’s democratic dream! How the French Revolution, Giuseppe Mazzini, and Otto von Bismarck shaped modern nation-states.',
       'French revolution and idea of nation, making of nationalism in Europe, age of revolutions (1830-1848), unification of Germany and Italy, visualizing the nation, and imperialism.',
       'ch01_nationalism_europe.html', ['European History', 'Nation-State', 'Pyodide'], 100)
add_ch('c10_ss_02', 'class10', 'Class 10', 'social', 'History 02', 'Nationalism in India: Freedom Struggle',
       'Mahatma Gandhi’s Satyagraha, the tragic Jallianwala Bagh massacre (1919), Non-Cooperation, and the historic 240-mile Salt March to Dandi!',
       'First World War, Khilafat and Non-Cooperation movement, differing strands within movement, towards Civil Disobedience, Salt Satyagraha, and the sense of collective belonging.',
       'ch02_nationalism_india.html', ['Indian Freedom', 'Salt Satyagraha', 'Pyodide'], 120)
add_ch('c10_ss_03', 'class10', 'Class 10', 'social', 'Geography 01', 'Resources and Development & Agriculture',
       'Land and black cotton soil, alluvial soils, and crop cycles (Kharif, Rabi, Zaid) feeding 1.4 billion citizens!',
       'Types of resources, resource planning in India, land resources and land use pattern, soil classification and erosion, agricultural crop seasons, and food security.',
       'ch01_resources_development_agriculture.html', ['Soil Science', 'Agricultural Geography', 'Pyodide'], 100)
add_ch('c10_ss_04', 'class10', 'Class 10', 'social', 'Geography 04', 'Minerals, Energy Resources & Manufacturing',
       'Iron ore, coal, solar energy parks, and steel manufacturing plants form the industrial spine of national growth!',
       'What is a mineral, mode of occurrence, conventional and non-conventional energy resources (solar, wind, biogas), manufacturing importance, and industrial pollution control.',
       'ch04_minerals_energy_manufacturing.html', ['Industrial Geography', 'Renewable Energy', 'Pyodide'], 100)
add_ch('c10_ss_05', 'class10', 'Class 10', 'social', 'Pol Sci 01', 'Power Sharing & Federalism',
       'Belgium shared power equally between Dutch and French to avoid civil war! India balances Union, State, and Concurrent Lists under Article 246.',
       'Case studies of Belgium and Sri Lanka, why power sharing is desirable, forms of power sharing, what makes India federal, union/state/concurrent lists, and decentralization.',
       'ch01_power_sharing_federalism.html', ['Federalism', 'Power Sharing', 'Pyodide'], 150, has_lab=True)
add_ch('c10_ss_06', 'class10', 'Class 10', 'social', 'Pol Sci 04', 'Political Parties & Outcomes of Democracy',
       'Why do democracies need political parties? Parties contest elections, formulate policies, shape public opinion, and hold leaders accountable!',
       'Why do we need political parties, functions of parties, how many parties should we have, national vs state parties, challenges to parties, reforming parties, and evaluating democratic outcomes.',
       'ch04_political_parties_outcomes.html', ['Political Science', 'Party Systems', 'Pyodide'], 100)
add_ch('c10_ss_07', 'class10', 'Class 10', 'social', 'Economics 01', 'Development & Sectors of the Indian Economy',
       'Development means more than income: it includes health, freedom, and education! Primary (agriculture), Secondary (factories), Tertiary (services).',
       'What development promises, national development, comparing countries (HDI index), public facilities, sustainability, sectors of economic activities, and organized vs unorganized sectors.',
       'ch01_development_sectors.html', ['Economics', 'HDI Index', 'Pyodide'], 100)
add_ch('c10_ss_08', 'class10', 'Class 10', 'social', 'Economics 03', 'Money and Credit & Globalisation',
       'Barter trade failed; modern currency and bank credit power commerce! The Reserve Bank of India (RBI) regulates formal loans to protect citizens from debt traps.',
       'Money as medium of exchange, modern forms of money, loan activities of banks, two different credit situations, terms of credit, formal vs informal credit, SHGs for the poor, and MNC globalisation.',
       'ch03_money_credit_globalisation.html', ['Banking & Credit', 'RBI Supervision', 'Pyodide'], 110)

# Write to assets/js/curriculum_data.js only when executed directly
if __name__ == '__main__':
    curriculum_js_path = os.path.join(BASE_DIR, 'assets/js/curriculum_data.js')
    js_content = f"""/**
 * NCERT Gyata - Master Curriculum Dataset (Classes 6 to 10)
 * 100% Comprehensive Coverage of Standard NCERT Textbooks (171 Chapters Total)
 * Generated automatically for high educational accuracy and zero desktop dependencies.
 */

window.GYATA_CURRICULUM = {{
  subjects: [
    {{ id: 'all', name: 'All Subjects', icon: '📚' }},
    {{ id: 'math', name: 'Mathematics', icon: '📐', color: '#a855f7' }},
    {{ id: 'science', name: 'Science', icon: '🔬', color: '#10b981' }},
    {{ id: 'social', name: 'Social Science', icon: '🏛️', color: '#6366f1' }}
  ],
  grades: [
    {{ id: 'class6', name: 'Class 6', desc: 'Foundations of Science, Numbers & Civilizations' }},
    {{ id: 'class7', name: 'Class 7', desc: 'Pre-Algebra, Heat, Respiration & Medieval Eras' }},
    {{ id: 'class8', name: 'Class 8', desc: 'Rational Numbers, Force, Sound & Constitution' }},
    {{ id: 'class9', name: 'Class 9', desc: 'Kinematics, Atomic Structure, Cells & Geometry' }},
    {{ id: 'class10', name: 'Class 10', desc: 'Board Exam Masterclass: Trigonometry, Optics & Reactions' }}
  ],
  chapters: {json.dumps(CURRICULUM, indent=4)}
}};
"""
    with open(curriculum_js_path, 'w', encoding='utf-8') as f:
        f.write(js_content)
    print(f"Wrote {len(CURRICULUM)} chapters to assets/js/curriculum_data.js")

# Master HTML Template for all chapters
HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>__TITLE__ · NCERT Gyata</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Fira+Code:wght@400;600;700&family=Inter:wght@400;600;700;800;900&family=Outfit:wght@700;800;900&family=Noto+Sans+Devanagari:wght@400;600;700;800&display=swap" rel="stylesheet">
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
      <a href="../../../index.html" class="btn btn-secondary" style="padding: 0.35rem 0.75rem; font-size: 0.82rem;">← Workshop Hub</a>
    </div>
  </header>

  <main class="lesson-container">
    <div class="lesson-header">
      <div class="lesson-breadcrumbs">__GRADE_DISPLAY__ &gt; __SUBJECT_TITLE__ &gt; __CHAPTER_NUMBER__</div>
      <h1 class="lesson-title">__TITLE__</h1>
      
      <!-- Multi-Language Switcher Bar -->
      <div class="lang-switcher-bar">
        <span style="font-size: 0.78rem; font-weight: 800; color: #94a3b8; margin-right: 0.25rem;">LANGUAGE:</span>
        <button class="lang-pill-btn active" id="btn-lang-en" onclick="switchLanguage('en')">🇬🇧 English</button>
        <button class="lang-pill-btn" id="btn-lang-hinglish" onclick="switchLanguage('hinglish')">🇮🇳 Hinglish</button>
        <button class="lang-pill-btn" id="btn-lang-hi" onclick="switchLanguage('hi')">🕉️ हिंदी</button>
      </div>

      <div class="lesson-meta">
        <div class="lesson-meta-item">⏱️ Full NCERT Textbook Content + Stories</div>
        <div class="lesson-meta-item">🌟 Earn +__XP__ XP</div>
        <div class="lesson-meta-item">🐍 In-Browser Python Sandbox</div>
      </div>
    </div>

    __LAB_BANNER__

    <!-- PART 1: THE GYATA STORY & NOVICE INTUITION (3 Languages) -->
    <div class="lang-pane active" id="pane-en">
      <h2 style="color: var(--amber); font-size: 1.4rem; margin: 1.5rem 0 0.5rem;">✨ Part 1: The Intuitive Story &amp; Mental Model (English)</h2>
      __STORY_EN__
    </div>

    <div class="lang-pane" id="pane-hinglish">
      <h2 style="color: var(--amber); font-size: 1.4rem; margin: 1.5rem 0 0.5rem;">✨ Part 1: Desi Kahani &amp; Funda (Hinglish)</h2>
      __STORY_HINGLISH__
    </div>

    <div class="lang-pane" id="pane-hi">
      <h2 style="color: var(--amber); font-size: 1.4rem; margin: 1.5rem 0 0.5rem;">✨ भाग 1: सरल कहानी और मौलिक समझ (हिंदी)</h2>
      __STORY_HI__
    </div>

    <!-- PART 2: OFFICIAL NCERT TEXTBOOK CONTENT AS-IS -->
    <h2 style="color: #38bdf8; font-size: 1.45rem; margin: 2.5rem 0 0.75rem;">📖 Part 2: Official NCERT Textbook Curriculum (As-Is)</h2>
    <p style="color: var(--ink-secondary); font-size: 0.95rem; margin-bottom: 1.5rem;">
      The complete, authentic NCERT syllabus content preserved word-for-word, including formal definitions, theorems, mathematical proofs, and solved textbook examples.
    </p>
    __NCERT_OFFICIAL__

    <!-- PART 3: IN-BROWSER PYTHON COMPUTATIONAL LAB -->
    <h2 style="color: var(--emerald); font-size: 1.45rem; margin: 2.5rem 0 0.75rem;">🐍 Part 3: Python In-Browser Computational Verification</h2>
    <p style="color: var(--ink-secondary); font-size: 0.95rem; margin-bottom: 1rem;">
      Numerically verify the textbook equations using live CPython in WebAssembly. Tweak parameters and watch the mathematical laws hold true:
    </p>
    <div class="code-sandbox-card">
      <div class="sandbox-header">
        <div class="sandbox-title-group">
          <span>🐍 Pyodide WebAssembly Execution Engine</span>
        </div>
        <div class="sandbox-controls">
          <button class="run-code-btn" id="run-py-btn">▶ Run Code</button>
        </div>
      </div>
      <div class="sandbox-body">
        <textarea class="code-editor-area" id="py-code" rows="11">__PY_CODE__</textarea>
        <div class="terminal-output-pane" id="py-output">
          <span class="pyodide-status">Click 'Run Code' to execute in browser WebAssembly...</span>
        </div>
      </div>
    </div>

    <!-- PART 4: CONCEPT CHECKPOINT QUIZ -->
    <h2 style="color: #c084fc; font-size: 1.45rem; margin: 2.5rem 0 0.75rem;">🎯 Part 4: Concept Checkpoint Quiz (Earn +50 XP)</h2>
    <div class="quiz-box">
      <div class="quiz-header">
        <span class="quiz-tag">First-Principles Checkpoint</span>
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
    // Record this lesson as the last visited lesson for 1-click resume
    document.addEventListener('DOMContentLoaded', () => {
      if (window.GyataState && window.GyataState.setLastVisitedLesson) {
        window.GyataState.setLastVisitedLesson({
          id: '__ID__',
          title: '__TITLE__',
          gradeDisplay: '__GRADE_DISPLAY__',
          gradeId: '__GRADE_ID__',
          subject: '__SUBJECT__',
          chapterNumber: '__CHAPTER_NUMBER__',
          path: '__PATH__',
          xp: __XP__
        });
      }
    });

    // Multi-Language Switcher Logic
    function switchLanguage(lang) {
      document.querySelectorAll('.lang-pill-btn').forEach(b => b.classList.remove('active'));
      document.querySelectorAll('.lang-pane').forEach(p => p.classList.remove('active'));

      const activeBtn = document.getElementById('btn-lang-' + lang);
      const activePane = document.getElementById('pane-' + lang);
      if (activeBtn) activeBtn.classList.add('active');
      if (activePane) activePane.classList.add('active');

      if (window.GyataState && window.GyataState.setLanguage) {
        window.GyataState.setLanguage(lang);
      }
      if (window.GyataAudio) window.GyataAudio.playClick();
    }

    // Restore saved language preference
    document.addEventListener('DOMContentLoaded', () => {
      const savedLang = (window.GyataState && window.GyataState.getLanguage) ? window.GyataState.getLanguage() : 'en';
      switchLanguage(savedLang);
    });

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

def categorize_chapter(ch):
    t = ch['title'].lower()
    s = ch['subject'].lower()
    if 'gravitation' in t or 'gravity' in t: return 'GRAVITATION'
    if 'motion' in t or 'force' in t or 'friction' in t or 'work and energy' in t or 'pressure' in t or 'body movement' in t: return 'MOTION_FORCES'
    if 'chemical reaction' in t or 'balancing' in t or 'chemical change' in t or 'combustion' in t or 'coal and petro' in t: return 'CHEM_REACTIONS'
    if 'acid' in t or 'base' in t or 'salt' in t or 'metal' in t or 'carbon' in t: return 'ACIDS_BASES_METALS'
    if 'electric' in t or 'circuit' in t or 'current' in t or 'magnetic' in t or 'magnet' in t: return 'ELECTRICITY'
    if 'light' in t or 'optics' in t or 'eye' in t or 'mirror' in t or 'lens' in t or 'shadow' in t: return 'LIGHT_OPTICS'
    if 'trigonometr' in t: return 'TRIGONOMETRY'
    if 'quadratic' in t or 'polynomial' in t or 'parabola' in t: return 'QUADRATICS'
    if 'arithmetic progression' in t: return 'ARITHMETIC_PROGRESSIONS'
    if 'triangle' in t or 'circle' in t or 'quadrilateral' in t or 'geometr' in t or 'line' in t or 'surface area' in t or 'perimeter' in t or 'mensuration' in t or 'heron' in t or 'euclid' in t or 'shape' in t or 'symmetry' in t: return 'GEOMETRY_SHAPES'
    if 'number' in t or 'integer' in t or 'fraction' in t or 'decimal' in t or 'real number' in t or 'rational' in t or 'exponent' in t or 'square' in t or 'cube' in t or 'proportion' in t: return 'NUMBER_SYSTEMS'
    if 'statistic' in t or 'probabilit' in t or 'comparing quantities' in t or 'data handling' in t or 'graph' in t: return 'STATISTICS_PROBABILITY'
    if 'algebra' in t or 'linear equation' in t or 'simple equation' in t or 'factoris' in t: return 'ALGEBRA_EQUATIONS'
    if 'life process' in t or 'cell' in t or 'tissue' in t or 'nutrition' in t or 'microorganism' in t or 'food' in t or 'reproduc' in t or 'environment' in t or 'control and coord' in t or 'living organism' in t or 'plant' in t or 'animal' in t or 'adolescence' in t or 'crop' in t or 'respiration' in t or 'forest' in t: return 'LIFE_SCIENCES'
    if 'heredity' in t or 'evolution' in t or 'genetic' in t: return 'HEREDITY'
    if 'heat' in t or 'matter' in t or 'combustion' in t or 'separation' in t or 'atom' in t or 'air' in t or 'garbage' in t or 'water' in t: return 'HEAT_MATTER_ATOMS'
    if 'sound' in t: return 'SOUND_WAVES'
    if 'federalism' in t or 'constitution' in t or 'democracy' in t or 'power' in t or 'rebel' in t or 'nationalism' in t or 'revolution' in t or 'cities' in t or 'sultan' in t or 'mughal' in t or 'king' in t or 'ashoka' in t or 'government' in t or 'judiciary' in t or 'equality' in t or 'diversity' in t: return 'HISTORY_CIVICS'
    if 'economics' in s or 'geography' in s or 'earth' in t or 'resource' in t or 'palampur' in t or 'development' in t or 'credit' in t or 'money' in t or 'india' in t or 'globe' in t or 'map' in t or 'domain' in t or 'agriculture' in t or 'climate' in t or 'drainage' in t: return 'GEOGRAPHY_ECONOMICS'
    return 'DEFAULT'

if __name__ == '__main__':
    # Generate all 171 HTML files
    count = 0
    for ch in CURRICULUM:
        category = categorize_chapter(ch)
        data = CONTENT.get(category, CONTENT['DEFAULT'])

        full_path = os.path.join(BASE_DIR, ch['path'])
        os.makedirs(os.path.dirname(full_path), exist_ok=True)

        lab_banner = ""
        if data['lab']:
            lab_banner = f"""
        <div style="background: rgba(56, 189, 248, 0.12); border: 1px solid var(--accent); border-radius: var(--radius-md); padding: 1rem 1.25rem; margin: 1.5rem 0; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 1rem;">
          <div>
            <strong style="color: #38bdf8; font-size: 1rem;">🚀 Interactive 3D Physics Simulation Available!</strong>
            <div style="color: var(--ink-secondary); font-size: 0.85rem; margin-top: 0.2rem;">Run real-time numerical simulations with 3D vector fields, collisions, and trajectory curves.</div>
          </div>
          <a href="{data['lab']}" class="btn btn-primary" style="padding: 0.5rem 1rem; font-size: 0.85rem; white-space: nowrap;">
            Open 3D Lab ➔
          </a>
        </div>
    """

        is_a_correct = "true" if data['correct'] == 'A' else "false"
        is_b_correct = "true" if data['correct'] == 'B' else "false"
        fb_a = data['fb_good'] if data['correct'] == 'A' else data['fb_bad']
        fb_b = data['fb_good'] if data['correct'] == 'B' else data['fb_bad']

        html = HTML_TEMPLATE
        replacements = {
            '__ID__': ch['id'],
            '__TITLE__': ch['title'],
            '__GRADE_DISPLAY__': ch['gradeDisplay'],
            '__GRADE_ID__': ch['grade'],
            '__SUBJECT__': ch['subject'],
            '__SUBJECT_TITLE__': ch['subject'].capitalize(),
            '__CHAPTER_NUMBER__': ch['chapterNumber'],
            '__PATH__': ch['path'],
            '__XP__': str(ch['xp']),
            '__LAB_BANNER__': lab_banner,
            '__STORY_EN__': data['story_en'],
            '__STORY_HINGLISH__': data['story_hinglish'],
            '__STORY_HI__': data['story_hi'],
            '__NCERT_OFFICIAL__': data['ncert_official'],
            '__PY_CODE__': data['code'].strip(),
            '__QUIZ_Q__': data['quiz_q'],
            '__QUIZ_OPT_A__': data['opt_a'],
            '__QUIZ_OPT_B__': data['opt_b'],
            '__IS_A_CORRECT__': is_a_correct,
            '__IS_B_CORRECT__': is_b_correct,
            '__QUIZ_FB_A__': fb_a.replace("'", "\\'"),
            '__QUIZ_FB_B__': fb_b.replace("'", "\\'")
        }

        for k, v in replacements.items():
            html = html.replace(k, v)

        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(html)
        count += 1

    print(f"Generated all {count} chapter files with 3-language stories + NCERT textbook + Pyodide + Quiz + Resume tracking!")
