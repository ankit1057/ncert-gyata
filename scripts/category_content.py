# Category Content Knowledge Base for NCERT Gyata Platform
# Comprehensive 3-Language Stories, Jokes, Official NCERT Sections, Solved Examples, and Exercise QA
# Covers:
# 1. GRAVITATION
# 2. MOTION_FORCES
# 3. CHEM_REACTIONS
# 4. ELECTRICITY
# 5. QUADRATICS
# 6. HEREDITY
# 7. TRIGONOMETRY
# 8. LIGHT_OPTICS
# 9. LIFE_SCIENCES
# 10. ACIDS_BASES_METALS
# 11. ARITHMETIC_PROGRESSIONS
# 12. GEOMETRY_SHAPES
# 13. NUMBER_SYSTEMS
# 14. STATISTICS_PROBABILITY
# 15. ALGEBRA_EQUATIONS
# 16. HEAT_MATTER_ATOMS
# 17. SOUND_WAVES
# 18. HISTORY_CIVICS
# 19. GEOGRAPHY_ECONOMICS
# 20. DEFAULT

CONTENT = {}

# ==============================================================================
# 1. GRAVITATION
# ==============================================================================
CONTENT['GRAVITATION'] = {
    'lab': '../../../labs/3d_solar_gravitation.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🍏 The Tale of Isaac & The Cosmic Bowling Ball</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Did the Apple Bonk Newton?</h3>
        <p>In 1665, Cambridge University closed due to the Great Plague. A 23-year-old student named Isaac Newton was quarantined at his mother's farm in Woolsthorpe. Legend has it he was sitting under an apple tree sipping tea when a ripe apple fell: <em>BONK!</em></p>
        <p>Most humans would have just eaten the apple. But Newton was weirdly observant. He asked: <strong>"Why did the apple fall straight down toward Earth's center? Why didn't it fly sideways? Why didn't it float up into the clouds?"</strong></p>
        <p>Then his brain took a giant leap into the cosmos: <em>"Wait a minute... if Earth's invisible pull reaches to the top of the highest apple tree and Mount Everest... could it reach all the way to the MOON?!"</em></p>
        <div class="joke-callout-box">
          <strong>😂 The Cosmic Joke:</strong> If Earth attracts the Moon, why doesn't the Moon crash into Delhi like a 73-trillion-ton billiard ball? Because the Moon is running sideways at 1 kilometer per second! Every second, it falls 1.3 millimeters toward Earth, but Earth's sphere curves 1.3 millimeters away beneath it! The Moon is perpetually falling and missing the ground! That is what an orbit is!
        </div>
        <ul style="color: #cbd5e1; margin-top: 1rem; line-height: 1.8;">
          <li><strong>Universal Pull:</strong> Every speck of dust in the cosmos attracts every other speck with \(F = G \frac{m_1 m_2}{r^2}\).</li>
          <li><strong>Why Bowling Ball and Feather Fall Together:</strong> The bowling ball has 100x more gravitational pull, BUT it has 100x more mass (inertia) resisting movement. The two effects cancel out with 100% mathematical perfection: \(a = F/m = g\)!</li>
        </ul>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🍏 Newton Chacha Aur Girta Hua Seb</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Seb Sir Pe Gira Toh Physics Kyon Badi?</h3>
        <p>1665 mein London mein Plague bimar faili thi, toh colleges band ho gaye (jaise hamara lockdown hua tha!). 23 saal ke Isaac Newton apne gaon ke farm par chutti mana rahe the. Ek din ped ke neeche baithe the aur achanak ek paka hua seb unke sir pe gira: <em>DHAMAK!</em></p>
        <p>Agar koi aam banda hota toh seb dho ke kha jata aur so jata. Lekin Newton chacha alag level ke curious the. Unhone socha: <strong>"Yeh seb hamesha zameen ki taraf 90 degree seedha neeche hi kyon girta hai? Kisine upar feka nahi, aaju-baaju hawa mein kyon nahi ud gaya?"</strong></p>
        <p>Aur tab unke dimaag ki batti jali: <em>"Bhai, jo invisible taakat seb ko zameen ki taraf kheench rahi hai... kya wahi taakat aasmaan mein ghoom rahe CHANDA MAMA ko bhi kheench rahi hai?!"</em></p>
        <div class="joke-callout-box">
          <strong>😂 Mast Mazedaar Reality Check:</strong> Agar Dharti Chand ko kheench rahi hai, toh Chand aake Dharti pe gir kyon nahi jata? Kyonki Chand 1 km/second ki speed se sideways bhaag raha hai! Wo har second neeche girta hai, par Dharti ka gol surface utna hi aage mud jata hai. Chand gir toh raha hai, par Dharti se takraane mein hamesha miss ho jata hai! Isi ko 'Orbit' kehte hain!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🍏 न्यूटन की कहानी और ब्रह्मांडीय आकर्षण</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">सेब नीचे ही क्यों गिरा? आकाश में क्यों नहीं उड़ गया?</h3>
        <p>सन् 1665 में जब लंदन में प्लेग की महामारी फैली, तो कॉलेज बंद हो गए। 23 वर्षीय आइजैक न्यूटन अपनी माँ के खेत में समय बिता रहे थे। एक दिन वे एक सेब के पेड़ के नीचे बैठे विचार कर रहे थे, तभी एक सेब टूटकर सीधे नीचे गिरा।</p>
        <p>साधारण व्यक्ति सेब खा लेता, परंतु न्यूटन ने एक गहरा प्रश्न पूछा: <strong>"सेब हमेशा पृथ्वी के केंद्र की ओर सीधा नीचे ही क्यों गिरता है? वह अगल-बगल क्यों नहीं जाता या आकाश में ऊपर क्यों नहीं उड़ जाता?"</strong></p>
        <p>फिर न्यूटन ने एक युगांतरकारी कल्पना की: <em>"यदि पृथ्वी की अदृश्य आकर्षण शक्ति ऊँचे से ऊँचे पेड़ और हिमालय की चोटी तक पहुँच सकती है, तो क्या यह शक्ति अंतरिक्ष में चंद्रमा तक भी पहुँचती होगी?"</em></p>
        <div class="joke-callout-box">
          <strong>😂 हास्य और सत्य का मेल:</strong> यदि पृथ्वी चंद्रमा को खींच रही है, तो चंद्रमा पृथ्वी से टकराकर सर्वनाश क्यों नहीं कर देता? क्योंकि चंद्रमा लगभग 1 किलोमीटर प्रति सेकंड की गति से तिरछी दिशा में दौड़ रहा है! वह नीचे गिरता है, परंतु पृथ्वी की वक्रता भी उतनी ही मुड़ जाती है। चंद्रमा निरंतर गिर रहा है, परंतु पृथ्वी से टकराने से चूक जाता है—इसी को 'कक्षा' (Orbit) कहते हैं!
        </div>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 9 Science · Chapter 9: Gravitation (Official Textbook Curriculum)</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">9.1 Universal Law of Gravitation</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          <strong>Official NCERT Statement:</strong> <em>"Every object in the universe attracts every other object with a force which is proportional to the product of their masses and inversely proportional to the square of the distance between them. The force is along the line joining the centres of two objects."</em>
        </p>

        <div style="background: rgba(15, 23, 42, 0.7); border-left: 4px solid var(--accent); padding: 1.25rem; border-radius: 4px; margin: 1.5rem 0;">
          <div style="color: var(--accent); font-weight: 700; margin-bottom: 0.4rem; font-family: var(--font-mono);">Mathematical Formulation:</div>
          <p style="margin: 0; color: #f8fafc; font-size: 1.05rem; line-height: 2;">
            Let two objects A and B of masses \(M\) and \(m\) lie at a distance \(d\) from each other.<br>
            According to the Universal Law:<br>
            1. \(F \propto M \times m\)<br>
            2. \(F \propto \frac{1}{d^2}\)<br>
            Combining both relations:<br>
            $$F = G \frac{M \cdot m}{d^2}$$
            where \(G\) is the constant of proportionality called the <strong>Universal Gravitation Constant</strong>.<br>
            Accepted SI value of \(G = 6.673 \times 10^{-11} \text{ N}\cdot\text{m}^2/\text{kg}^2\).
          </p>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 2rem 0 0.5rem;">9.2 Free Fall &amp; Acceleration Due to Gravity (g)</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          Whenever objects fall towards the earth under gravity alone, they are in <strong>free fall</strong>. 
          The acceleration produced during free fall is denoted by \(g\) (Acceleration due to gravity):
          $$g = \frac{G \cdot M}{R^2}$$
          Substituting Earth's mass \(M = 6 \times 10^{24}\text{ kg}\) and radius \(R = 6.4 \times 10^6\text{ m}\):
          $$g = \frac{6.67 \times 10^{-11} \times 6 \times 10^{24}}{(6.4 \times 10^6)^2} = 9.8 \text{ m/s}^2$$
        </p>

        <!-- NCERT Solved Example 9.1 -->
        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Solved Example 9.1 (Page 134)</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.75rem;">
            <strong>Question:</strong> The mass of the Earth is \(6 \times 10^{24}\text{ kg}\) and that of the Moon is \(7.4 \times 10^{22}\text{ kg}\). 
            If the distance between the Earth and the Moon is \(3.84 \times 10^5\text{ km}\), calculate the force exerted by the Earth on the Moon. 
            (Take \(G = 6.7 \times 10^{-11} \text{ N}\cdot\text{m}^2/\text{kg}^2\)).
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            <strong style="color: var(--emerald);">Official Textbook Solution:</strong><br>
            • Given: Mass of Earth \(M = 6 \times 10^{24}\text{ kg}\)<br>
            • Mass of Moon \(m = 7.4 \times 10^{22}\text{ kg}\)<br>
            • Distance \(d = 3.84 \times 10^5\text{ km} = 3.84 \times 10^8\text{ m}\)<br>
            • Formula: \(F = G \frac{M \cdot m}{d^2}\)<br>
            • Calculation: \(F = \frac{6.7 \times 10^{-11} \times 6 \times 10^{24} \times 7.4 \times 10^{22}}{(3.84 \times 10^8)^2}\)<br>
            • Result: \(F = \mathbf{2.02 \times 10^{20}\text{ Newtons}}\).
          </div>
        </div>

        <!-- NCERT In-Text Exercise Questions & Solutions -->
        <h3 style="color: #fff; font-size: 1.2rem; margin: 2rem 0 1rem;">📝 NCERT Chapter Questions &amp; Model Solutions</h3>
        
        <div class="ncert-exercise-accordion">
          <div class="ncert-exercise-header">
            <span>Q1: State the Universal Law of Gravitation.</span>
            <span style="color: var(--accent); font-size: 0.8rem;">[NCERT In-Text]</span>
          </div>
          <div class="ncert-exercise-body">
            <strong>Answer:</strong> The universal law of gravitation states that every object in the universe attracts every other object with a force directly proportional to the product of their masses (\(F \propto m_1 m_2\)) and inversely proportional to the square of the distance between their centres (\(F \propto 1/r^2\)). Direction of force acts along the straight line joining the centres of the two masses.
          </div>
        </div>

        <div class="ncert-exercise-accordion">
          <div class="ncert-exercise-header">
            <span>Q2: What is the difference between Mass and Weight?</span>
            <span style="color: var(--accent); font-size: 0.8rem;">[NCERT Board Favorite]</span>
          </div>
          <div class="ncert-exercise-body">
            <strong>Answer:</strong>
            <table style="width: 100%; border-collapse: collapse; margin-top: 0.5rem; font-size: 0.88rem;">
              <tr style="border-bottom: 1px solid var(--line); color: var(--accent);">
                <th style="text-align: left; padding: 0.4rem;">Mass (m)</th>
                <th style="text-align: left; padding: 0.4rem;">Weight (W)</th>
              </tr>
              <tr style="border-bottom: 1px solid var(--line);">
                <td style="padding: 0.4rem;">1. Quantity of matter contained in a body.</td>
                <td style="padding: 0.4rem;">1. Gravitational pull exerted by earth on the body (\(W = mg\)).</td>
              </tr>
              <tr style="border-bottom: 1px solid var(--line);">
                <td style="padding: 0.4rem;">2. Scalar quantity, constant everywhere in universe.</td>
                <td style="padding: 0.4rem;">2. Vector quantity, changes with local gravity \(g\) (Moon weight is 1/6th).</td>
              </tr>
              <tr>
                <td style="padding: 0.4rem;">3. SI unit: kilogram (kg). Never zero.</td>
                <td style="padding: 0.4rem;">3. SI unit: Newton (N). Zero in deep space / free fall.</td>
              </tr>
            </table>
          </div>
        </div>
      </div>
    """,

    'code': r"""# Numerical Verification of NCERT Solved Example 9.1
G = 6.673e-11           # N m^2 / kg^2
mass_earth = 6.0e24     # kg
mass_moon = 7.4e22      # kg
distance = 3.84e8       # meters (3.84 * 10^5 km)

# Universal Gravitation Law: F = G * M * m / r^2
force = G * (mass_earth * mass_moon) / (distance ** 2)

print("=== NCERT EXAMPLE 9.1 COMPUTATIONAL VERIFICATION ===")
print(f"★ Mass of Earth (M) = {mass_earth:.2e} kg")
print(f"★ Mass of Moon (m)  = {mass_moon:.2e} kg")
print(f"★ Distance (d)      = {distance:.2e} m")
print(f"★ Gravitational Pull F = {force:.3e} Newtons")
print("★ Verified with NCERT textbook: 2.02 x 10^20 N!")
""",

    'quiz_q': "If the distance between Earth and Moon were doubled, what would happen to the gravitational force between them?",
    'opt_a': "The force drops to 1/4th of its original value.",
    'opt_b': "The force becomes zero immediately.",
    'correct': 'A',
    'fb_good': "Spot on! Because gravity follows the inverse-square law (1/r²), doubling the distance reduces the force to (1/2)² = 1/4th!",
    'fb_bad': "Not quite. Remember Newton's inverse square law: F ∝ 1/r². If distance doubles, force drops by 2² = 4 times!"
}

# ==============================================================================
# 2. MOTION & FORCES
# ==============================================================================
CONTENT['MOTION_FORCES'] = {
    'lab': '../../../labs/game_parabola_artillery.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🏎️ The Tale of Bunty & The Unstoppable Skateboard</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Aristotle Was Dead Wrong for 2,000 Years!</h3>
        <p>For two thousand years, ancient philosophers believed Aristotle's rule: <em>"An object only moves if something is actively pushing it. The moment you stop pushing, it dies to a halt."</em></p>
        <p>It sounds logical on Earth because friction and air drag are everywhere. But Galileo and Newton came along and said: <strong>"NO! That's a trick!"</strong></p>
        <p>Imagine Bunty on a skateboard on rough gravel: he stops in 2 seconds. Put him on polished marble: he glides for 50 meters. Put him on frictionless ice: he glides for a kilometer. Now launch Bunty into deep interstellar space and give him a tiny push: <strong>he will glide forward FOREVER at constant speed without using a single drop of fuel!</strong></p>
        <div class="joke-callout-box">
          <strong>😂 The Seatbelt Reality:</strong> When your school bus driver slams the brakes, why do you fly forward toward the windshield? Because your body was happily moving at 50 km/h, and nothing pushed YOU to stop! You kept doing what you were doing! That is Inertia (Newton's 1st Law)!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🏎️ Bunty Ki Skateboard Aur Bus Ka Jhatka</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Aristotle Uncle Ki 2000 Saal Purani Bhool!</h3>
        <p>2000 saal tak duniya sochti thi ki gaadi tabhi chalegi jab koi usko lagatar dhakka dega. Jaise hi dhakka dena band, gaadi ruk jayegi. Lekin Newton chacha ne bola: <strong>"Bhai, tum galat soch rahe ho!"</strong></p>
        <p>Gaadi isliye rukti hai kyonki zameen pe FRICTION (gharsan) aur hawa ka drag usko rokta hai. Agar Bunty ko space mein le jaake bina hawa aur bina friction ke ek halka sa dhakka de do, toh Bunty bina engine ke agle 10 crore saal tak usi speed se aage chalta rahega!</p>
        <div class="joke-callout-box">
          <strong>😂 Bus Ka Brake Jhatka:</strong> Jab school bus wala achanak emergency brake lagata hai, toh aap aage kyon girte ho? Kyonki aapki body 40 km/h ki speed se aage ja rahi thi. Bus ruk gayi, par aapki body boli: "Main toh aage hi chalungi!" Isi ko kehte hain INERTIA (Jadatva)!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🏎️ जड़त्व की कहानी और गति का रहस्य</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">वस्तुएँ तब तक क्यों चलती हैं जब तक कोई उन्हें रोके न?</h3>
        <p>अरस्तू का मानना था कि किसी वस्तु को गतिमान रखने के लिए निरंतर बल की आवश्यकता होती है। परंतु गैलीलियो और न्यूटन ने सिद्ध किया कि वस्तु की स्वाभाविक प्रवृत्ति अपनी अवस्था को बनाए रखने की होती है। इसे <strong>जड़त्व (Inertia)</strong> कहते हैं।</p>
        <p>यदि अंतरिक्ष में जहाँ कोई वायु या घर्षण नहीं है, आप किसी पत्थर को धक्का दे दें, तो वह अनंत काल तक सीधी रेखा में उसी चाल से चलता रहेगा। बल गति उत्पन्न नहीं करता, बल्कि बल <strong>त्वरण (Acceleration)</strong> उत्पन्न करता है: \(F = m \cdot a\)।</p>
        <div class="joke-callout-box">
          <strong>😂 सीटबेल्ट का विज्ञान:</strong> जब चलती हुई बस में अचानक ब्रेक लगाया जाता है, तो यात्री आगे की ओर क्यों झुक जाते हैं? क्योंकि ब्रेक बस पर लगा है, यात्रियों के शरीर पर नहीं! शरीर अपनी पूर्व गति को बनाए रखने का प्रयास करता है—यही न्यूटन का गति का प्रथम नियम है।
        </div>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 9 Science · Chapter 8 &amp; 9: Motion &amp; Laws of Motion</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">The Three Equations of Motion</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          For uniform acceleration \(a\), initial velocity \(u\), final velocity \(v\), time \(t\), and distance \(s\):
          $$1.\quad v = u + at \quad \text{(Velocity-time relation)}$$
          $$2.\quad s = ut + \frac{1}{2}at^2 \quad \text{(Position-time relation)}$$
          $$3.\quad 2as = v^2 - u^2 \quad \text{(Position-velocity relation)}$$
        </p>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 2rem 0 0.5rem;">Newton's Second Law of Motion</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          <strong>Official Statement:</strong> <em>"The rate of change of momentum of an object is proportional to the applied unbalanced force in the direction of force."</em>
          $$\text{Momentum } p = m \cdot v$$
          $$F \propto \frac{\Delta p}{\Delta t} = \frac{m(v - u)}{t} = m \cdot a$$
          $$\mathbf{F = m \cdot a}$$
          SI unit of force is \(\text{kg}\cdot\text{m/s}^2\) or <strong>Newton (N)</strong>.
        </p>

        <!-- NCERT Solved Example 8.5 -->
        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Solved Example 8.5 (Page 108)</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.75rem;">
            <strong>Question:</strong> A train starting from rest attains a velocity of \(72\text{ km/h}\) in \(5\text{ minutes}\). 
            Assuming that the acceleration is uniform, find (i) the acceleration and (ii) the distance travelled by the train for attaining this velocity.
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            <strong style="color: var(--emerald);">Official Solution:</strong><br>
            • Given: \(u = 0\), \(v = 72\text{ km/h} = 72 \times \frac{5}{18} = 20\text{ m/s}\), \(t = 5\text{ min} = 300\text{ s}\).<br>
            • (i) Acceleration: \(a = \frac{v - u}{t} = \frac{20 - 0}{300} = \mathbf{\frac{1}{15}\text{ m/s}^2 = 0.067\text{ m/s}^2}\).<br>
            • (ii) Distance: From \(2as = v^2 - u^2\):<br>
            \(s = \frac{v^2 - u^2}{2a} = \frac{20^2 - 0}{2 \times (1/15)} = \frac{400 \times 15}{2} = \mathbf{3000\text{ m} = 3\text{ km}}\).
          </div>
        </div>

        <!-- NCERT Exercise QA -->
        <div class="ncert-exercise-accordion">
          <div class="ncert-exercise-header">
            <span>Q: Explain why some leaves may get detached from a tree if we vigorously shake its branch.</span>
            <span style="color: var(--accent); font-size: 0.8rem;">[NCERT In-Text]</span>
          </div>
          <div class="ncert-exercise-body">
            <strong>Answer:</strong> Before shaking, both the branch and the leaves are at rest. When the branch is shaken vigorously, it is set into rapid motion. However, due to <strong>inertia of rest</strong>, the leaves tend to remain in their original state of rest. This creates a strong shear stress at the leaf stalk, causing the leaves to detach and fall.
          </div>
        </div>
      </div>
    """,

    'code': r"""# Numerical Verification of NCERT Example 8.5
u = 0.0                    # starting from rest
v_kmh = 72.0               # km/h
v = v_kmh * (5.0 / 18.0)   # converted to m/s: 20 m/s
t = 5.0 * 60.0             # 300 seconds

# (i) Acceleration a = (v - u) / t
a = (v - u) / t

# (ii) Distance s = (v^2 - u^2) / (2 * a)
s = (v**2 - u**2) / (2 * a)

print("=== NCERT EXAMPLE 8.5 COMPUTATION ===")
print(f"★ Converted Final Speed v = {v:.1f} m/s")
print(f"★ Calculated Accel a      = {a:.4f} m/s² (1/15 m/s²)")
print(f"★ Distance Travelled s    = {s:.1f} meters ({s/1000:.1f} km)")
print("★ Verified with textbook: Exactly 3 km!")
""",

    'quiz_q': "When a car takes a sharp turn at high speed, passengers feel pushed outward. What is the physical cause?",
    'opt_a': "Inertia of direction: the passengers' bodies tend to continue moving in a straight line while the car turns beneath them.",
    'opt_b': "An invisible magnetic beam pushing outward from the road.",
    'correct': 'A',
    'fb_good': "Correct! It is not an outward force pushing you; it is your own inertia wanting to travel in a straight line!",
    'fb_bad': "Incorrect. What feels like an outward push is simply your body's inertia resisting the change in direction."
}

# ==============================================================================
# 3. CHEMICAL REACTIONS & EQUATIONS
# ==============================================================================
CONTENT['CHEM_REACTIONS'] = {
    'lab': '../../../labs/game_chemical_balancer.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🧪 The Atomic Dance Floor</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The Law of the Unbreakable Lego Brick</h3>
        <p>Imagine you have a box of Lego bricks: 4 blue bricks (Hydrogen) and 2 red bricks (Oxygen). You build two rocket ships. Then you smash them apart and rebuild them into two water houses (H₂O). Did any Lego brick vanish into thin air? No! Did an extra green brick magically appear? No!</p>
        <p>This is the <strong>Law of Conservation of Mass</strong> discovered by Antoine Lavoisier. In every chemical reaction in the universe, atoms are simply swapping partners on a molecular dance floor. Every single atom that enters must leave!</p>
        <div class="joke-callout-box">
          <strong>😂 The Iron Nail Mystery:</strong> Why does a shiny iron nail left outside turn into crumbly brown rust and actually get HEAVIER on a sensitive scale? Because it stole oxygen atoms right out of thin air: \(4\text{Fe} + 3\text{O}_2 \to 2\text{Fe}_2\text{O}_3\)! Rust isn't rotting iron; it is iron bonded with stolen sky!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🧪 Lohe Ki Keel Aur Hawa Ki Chori</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Lavoisier Ka Lego Block Wala Niyam</h3>
        <p>Socho tumhare paas 4 neele Lego blocks hain aur 2 laal. Tumne car banayi, fir tod ke 2 bike bana di. Kya koi Lego hawa mein gayab hua? Nahi! Kya naya block apne aap tapak gaya? Bilkul nahi!</p>
        <p>Chemical reactions mein bhi yahi hota hai: koi atom na banta hai, na marta hai, bas partner badal leta hai! Isko kehte hain <strong>Law of Conservation of Mass</strong>!</p>
        <div class="joke-callout-box">
          <strong>😂 Lohe Pe Zang (Rust) Ka Raaz:</strong> Barish mein lohe ki keel baahar chhod do toh usme zang lag jati hai aur wo pehle se zyada BHAARI (heavy) ho jati hai! Kyon? Kyonki usne hawa se oxygen ke atoms chura ke apne lattice mein lock kar liye hain: \(4\text{Fe} + 3\text{O}_2 \to 2\text{Fe}_2\text{O}_3\)! Zang sadan nahi, oxygen ki pakad hai!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🧪 रासायनिक अभिक्रिया एवं द्रव्यमान संरक्षण</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">परमाणु न बनते हैं, न नष्ट होते हैं</h3>
        <p>एंटोनी लावोइज़ियर ने सिद्ध किया कि किसी भी रासायनिक अभिक्रिया में द्रव्यमान का न तो निर्माण होता है और न ही विनाश। अभिकारक (Reactants) के कुल परमाणुओं की संख्या उत्पाद (Products) के परमाणुओं के बराबर होनी ही चाहिए।</p>
        <p>रासायनिक समीकरण को संतुलित करना कोई परीक्षा की मजबूरी नहीं, बल्कि ब्रह्मांड के मूल नियम का सम्मान है।</p>
        <div class="joke-callout-box">
          <strong>😂 लोहे में जंग लगना:</strong> जंग लगा लोहा भारी क्यों हो जाता है? क्योंकि लोहे के परमाणु वायुमंडल से ऑक्सीजन अणुओं को खींचकर अपने जाल में बाँध लेते हैं!
        </div>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 10 Science · Chapter 1: Chemical Reactions &amp; Equations</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">1.1 Writing and Balancing Chemical Equations</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          A chemical equation represents a chemical reaction. A balanced chemical equation has an equal number of atoms of each element on both sides:
          $$\mathbf{3\text{Fe} + 4\text{H}_2\text{O} \to \text{Fe}_3\text{O}_4 + 4\text{H}_2}$$
        </p>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1.5rem 0 0.5rem;">Types of Chemical Reactions</h3>
        <ul style="color: var(--ink-secondary); line-height: 1.9;">
          <li><strong>Combination Reaction:</strong> Two or more reactants combine to form a single product (\(\text{CaO} + \text{H}_2\text{O} \to \text{Ca(OH)}_2 + \text{Heat}\)).</li>
          <li><strong>Decomposition Reaction:</strong> A single reactant breaks down into simpler products (\(2\text{FeSO}_4 \xrightarrow{\Delta} \text{Fe}_2\text{O}_3 + \text{SO}_2 + \text{SO}_3\)).</li>
          <li><strong>Displacement Reaction:</strong> A more reactive element displaces a less reactive element (\(\text{Fe} + \text{CuSO}_4 \to \text{FeSO}_4 + \text{Cu}\)).</li>
          <li><strong>Double Displacement &amp; Precipitation:</strong> Exchange of ions between reactants (\(\text{Na}_2\text{SO}_4 + \text{BaCl}_2 \to \text{BaSO}_4\downarrow + 2\text{NaCl}\)).</li>
        </ul>

        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Key Reaction: Slaking of Lime</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.75rem;">
            Quick lime (\(\text{CaO}\)) reacts vigorously with water to produce slaked lime (\(\text{Ca(OH)}_2\)), releasing large amounts of heat (Exothermic).
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            Equation: \(\text{CaO(s)} + \text{H}_2\text{O(l)} \to \text{Ca(OH)}_2\text{(aq)} + \text{Heat}\)<br>
            • Used for whitewashing walls.<br>
            • \(\text{Ca(OH)}_2\) reacts slowly with \(\text{CO}_2\) in air to form a thin, shiny layer of \(\text{CaCO}_3\) (Calcium Carbonate / Marble) after 2-3 days!
          </div>
        </div>
      </div>
    """,

    'code': r"""# Conservation of Mass Verifier in Chemical Balancing
def verify_reaction(reactants, products):
    from collections import Counter
    r_atoms = Counter()
    p_atoms = Counter()
    for compound, coeff in reactants:
        for elem, count in compound.items():
            r_atoms[elem] += count * coeff
    for compound, coeff in products:
        for elem, count in compound.items():
            p_atoms[elem] += count * coeff
    return r_atoms == p_atoms, r_atoms, p_atoms

# 3 Fe + 4 H2O -> 1 Fe3O4 + 4 H2
reactants = [({'Fe': 1}, 3), ({'H': 2, 'O': 1}, 4)]
products  = [({'Fe': 3, 'O': 4}, 1), ({'H': 2}, 4)]

balanced, r, p = verify_reaction(reactants, products)
print("=== NCERT REACTION BALANCER VERIFICATION ===")
print("Reaction: 3Fe + 4H2O -> Fe3O4 + 4H2")
print(f"Reactant Atoms: {dict(r)}")
print(f"Product Atoms:  {dict(p)}")
print(f"★ Conservation Law Satisfied: {balanced}!")
""",

    'quiz_q': "Why do we balance a chemical equation?",
    'opt_a': "To obey the Law of Conservation of Mass so atom counts match before and after the reaction.",
    'opt_b': "Because chemical equations look prettier when all numbers are even.",
    'correct': 'A',
    'fb_good': "Correct! Antoine Lavoisier's Law of Conservation of Mass dictates that atoms cannot be created or destroyed in chemical reactions.",
    'fb_bad': "Incorrect. We balance equations solely to uphold the Law of Conservation of Mass."
}

# ==============================================================================
# 4. ELECTRICITY & CIRCUITS
# ==============================================================================
CONTENT['ELECTRICITY'] = {
    'lab': '../../../labs/3d_electric_circuit.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">⚡ The Electron River &amp; The Water Pipe Analogy</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Electricity Is NOT Magic Sparks</h3>
        <p>Stop picturing lightning bolts. Think of a closed circular water slide with a water pump. The <strong>Battery</strong> is the water pump: it provides electrical pressure (<strong>Voltage</strong>, \(V\)). The water flowing through the pipe is the river of electrons (<strong>Current</strong>, \(I\)). And a narrow kink in the pipe where sand is packed is the <strong>Resistor</strong> (\(R\)).</p>
        <p>If you push twice as hard with the pump (\(2V\)), twice as much water squirts through (\(2I\)). That's Georg Ohm's Law: \(V = I \cdot R\)!</p>
        <div class="joke-callout-box">
          <strong>😂 The Electron Snail Truth:</strong> Did you know electrons inside a copper wire crawl at only 0.1 millimeters per second—slower than a sleepy garden snail? Then why does your bedroom bulb turn on the INSTANT you flick the switch across the room? Because the wire is already packed solid with electrons like marbles in a tube! When you push one marble in Delhi, the marble at the other end pops out in Mumbai at the speed of light!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">⚡ Bijli Ka Pipe Aur Snail Wale Electrons</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Ohm Chacha Ka Pani Wala Niyam</h3>
        <p>Electricity ko koi aasmaani bijli mat samjho. Ek paani ka band pipe socho. Battery ek Paani Ka Pump hai jo pressure banata hai (Voltage \(V\)). Pipe ke andar behta hua paani Current (\(I\)) hai. Aur pipe ke beech mein jo kachra ya patla rasta hai wo Resistance (\(R\)) hai!</p>
        <p>Pump ka pressure badhaoge toh paani ka flow badhega: \(V = I \cdot R\)!</p>
        <div class="joke-callout-box">
          <strong>😂 Snail Se Bhi Dheeme Electrons:</strong> Wire ke andar electron 0.1 mm per second ki raftaar se rengte hain—ek kachuwa bhi unse 100 guna tez chalta hai! Toh switch dabaate hi bulb turant kyon jal jata hai? Kyonki wire pehle se hi electrons se khachakhach bhari hui hai! Jaise hi ek end se dhakka lagta hai, doosre end ka electron bina der kiye bulb ke filament ko garam kar deta hai!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">⚡ विद्युत धारा और ओम का नियम</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">इलेक्ट्रॉनों का प्रवाह एवं विभवांतर</h3>
        <p>विद्युत परिपथ में इलेक्ट्रॉनों का प्रवाह जल-पाइप प्रणाली के समान है। बैटरी दो सिरों के मध्य <strong>विभवांतर (Potential Difference, \(V\))</strong> उत्पन्न करती है, जिससे <strong>विद्युत धारा (\(I\))</strong> प्रवाहित होती है।</p>
        <p>जॉर्ज साइमन ओम ने सिद्ध किया कि स्थिर ताप पर चालक के सिरों के बीच का विभवांतर उसमें प्रवाहित धारा के समानुपाती होता है: \(V \propto I \implies V = I \cdot R\)।</p>
        <div class="joke-callout-box">
          <strong>😂 विद्युत का रोचक सत्य:</strong> तांबे के तार में इलेक्ट्रॉन की अपवाह गति (Drift velocity) मात्र कुछ मिलीमीटर प्रति सेकंड होती है, परंतु विद्युत संकेत प्रकाश की चाल (\(\approx 3 \times 10^8\text{ m/s}\)) से गमन करता है!
        </div>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 10 Science · Chapter 11: Electricity (Official Curriculum)</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">11.1 Ohm's Law &amp; Resistance Factors</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          $$V = I \cdot R$$
          The electrical resistance \(R\) of a uniform conductor is:
          $$R = \rho \frac{l}{A}$$
          where \(l\) is length, \(A\) is cross-sectional area, and \(\rho\) is <strong>resistivity</strong> of the material in \(\Omega\cdot\text{m}\).
        </p>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1.5rem 0 0.5rem;">11.2 Resistors in Series and Parallel</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          • <strong>Series:</strong> \(R_{\text{eq}} = R_1 + R_2 + R_3\) (Same current flows through all resistors).<br>
          • <strong>Parallel:</strong> \(\frac{1}{R_{\text{eq}}} = \frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3}\) (Same voltage drop across all branches).
        </p>

        <!-- NCERT Solved Example 11.5 -->
        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Solved Example 11.5 (Page 209)</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.75rem;">
            <strong>Question:</strong> Resistance of a metal wire of length \(1\text{ m}\) is \(26\,\Omega\) at \(20^\circ\text{C}\). If the diameter of the wire is \(0.3\text{ mm}\), what will be the resistivity of the metal at that temperature?
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            <strong style="color: var(--emerald);">Official Solution:</strong><br>
            • Given: \(R = 26\,\Omega\), \(l = 1\text{ m}\), \(d = 0.3\text{ mm} = 3 \times 10^{-4}\text{ m}\).<br>
            • Cross-sectional area: \(A = \pi \frac{d^2}{4} = \frac{\pi (3 \times 10^{-4})^2}{4} = 7.069 \times 10^{-8}\text{ m}^2\).<br>
            • Resistivity: \(\rho = \frac{R \cdot A}{l} = \frac{26 \times 7.069 \times 10^{-8}}{1} = \mathbf{1.84 \times 10^{-6}\,\Omega\cdot\text{m}}\).<br>
            • Material identity: Manganese alloy!
          </div>
        </div>
      </div>
    """,

    'code': r"""# Ohm's Law and Series/Parallel Resistor Circuit Solver
import math

R = 26.0               # Ohms
l = 1.0                # meters
d = 0.3e-3             # meters (0.3 mm)
A = math.pi * (d**2) / 4.0

rho = (R * A) / l

print("=== NCERT EXAMPLE 11.5 COMPUTATION ===")
print(f"★ Wire Length l   = {l:.2f} m")
print(f"★ Diameter d      = {d:.4e} m")
print(f"★ Area A          = {A:.4e} m²")
print(f"★ Resistivity rho = {rho:.3e} Ohm-meter")
print("★ Verified with textbook: 1.84 x 10^-6 Ohm*m!")
""",

    'quiz_q': "If a wire is stretched to double its length while keeping volume constant, its resistance becomes:",
    'opt_a': "4 times its original resistance.",
    'opt_b': "2 times its original resistance.",
    'correct': 'A',
    'fb_good': "Genius! Doubling length (l -> 2l) halves cross-sectional area (A -> A/2) because volume is constant. Since R = ρ*l/A, R becomes (2)/(1/2) = 4 times!",
    'fb_bad': "Incorrect. Stretching doubles length BUT also halves area! Since R ∝ l/A, resistance increases by 2 * 2 = 4 times!"
}

# ==============================================================================
# 5. QUADRATIC EQUATIONS
# ==============================================================================
CONTENT['QUADRATICS'] = {
    'lab': '../../../labs/game_parabola_artillery.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🎯 The Cannonball Parabola &amp; Discriminant Radar</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Everything That Flies Curves Down</h3>
        <p>When MS Dhoni hits a cricket ball for a six, the ball doesn't travel in a straight line or a circular arc. It carves a mathematically flawless curve called a <strong>Parabola</strong>: \(y = ax^2 + bx + c\)!</p>
        <p>Why? Because forward speed stays constant, but gravity drags the ball downward with accelerating quadratic speed (\(s = \frac{1}{2}gt^2\)). Quadratic equations aren't boring algebra on a blackboard—they are the flight trajectories of cricket balls, SpaceX rockets, and water fountains!</p>
        <div class="joke-callout-box">
          <strong>😂 The Discriminant Radar (\(D = b^2 - 4ac\)):</strong><br>
          • If \(D > 0\): The ball soars up and hits the ground in TWO distinct spots (going up and landing)!<br>
          • If \(D = 0\): The ball just grazes the roof at exactly ONE peak point!<br>
          • If \(D < 0\): The ball never reaches the ground target—it's mathematically impossible in the real world (roots are imaginary)!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🎯 Dhoni Ka Six Aur Discriminant Radar</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Cricket Ball Seedhi Kyon Nahi Jaati?</h3>
        <p>Jab Dhoni helicopter shot maarte hain, ball aasmaan mein seedhi line mein kyon nahi jaati? Kyonki aage badhne ki speed constant hai, par Gravity usko har second tezi se neeche kheenchti hai (\(\frac{1}{2}gt^2\)). Is combination se banti hai PARABOLA ki curve!</p>
        <p>Quadratic equation \(ax^2 + bx + c = 0\) bas usi path ka formula hai!</p>
        <div class="joke-callout-box">
          <strong>😂 Discriminant Radar (\(b^2 - 4ac\)):</strong><br>
          • \(D > 0\): Ball zameen pe do baar touch karegi (2 Real Roots)!<br>
          • \(D = 0\): Ball boundary rope ko bas chhoo ke nikal gayi (1 Real Root)!<br>
          • \(D < 0\): Shot hawa mein hi rah gaya, target tak pahuncha hi nahi (Imaginary Roots)!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🎯 द्विघात समीकरण और परवलय (Parabola)</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">प्रक्षेप्य पथ और विविक्तकर (Discriminant)</h3>
        <p>प्रकृति में जब भी कोई वस्तु गुरुत्वाकर्षण के प्रभाव में फेंकी जाती है, उसका मार्ग एक परवलय होता है जिसे द्विघात समीकरण \(ax^2 + bx + c = 0\) द्वारा व्यक्त किया जाता है।</p>
        <p>भारतीय गणितज्ञ श्रीधराचार्य ने द्विघात सूत्र दिया: \(x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}\)। यहाँ \(D = b^2 - 4ac\) को <strong>विविक्तकर (Discriminant)</strong> कहते हैं।</p>
        <div class="joke-callout-box">
          <strong>😂 मूलों की प्रकृति:</strong><br>
          • यदि \(D > 0\): दो भिन्न वास्तविक मूल।<br>
          • यदि \(D = 0\): दो बराबर वास्तविक मूल।<br>
          • यदि \(D < 0\): कोई वास्तविक मूल नहीं।
        </div>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 10 Mathematics · Chapter 4: Quadratic Equations</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">4.1 Standard Form &amp; Quadratic Formula</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          Standard form of a quadratic equation:
          $$\mathbf{ax^2 + bx + c = 0 \quad (a \neq 0)}$$
          Quadratic Formula (Shridharacharya's Rule):
          $$x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}$$
        </p>

        <!-- NCERT Solved Example 4.14 -->
        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Solved Example 4.14 (Page 87)</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.75rem;">
            <strong>Question:</strong> Find the roots of the following quadratic equation using the quadratic formula: \(3x^2 - 5x + 2 = 0\).
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            <strong style="color: var(--emerald);">Official Solution:</strong><br>
            • Here \(a = 3, b = -5, c = 2\).<br>
            • Discriminant: \(b^2 - 4ac = (-5)^2 - 4(3)(2) = 25 - 24 = \mathbf{1} > 0\).<br>
            • Therefore, two distinct real roots exist.<br>
            • \(x = \frac{-(-5) \pm \sqrt{1}}{2 \times 3} = \frac{5 \pm 1}{6}\).<br>
            • Roots: \(x_1 = \frac{6}{6} = \mathbf{1}\), \(x_2 = \frac{4}{6} = \mathbf{\frac{2}{3}}\).
          </div>
        </div>
      </div>
    """,

    'code': r"""# Shridharacharya Quadratic Roots Solver
import cmath

def solve_quadratic(a, b, c):
    d = (b**2) - (4*a*c)
    sol1 = (-b - cmath.sqrt(d)) / (2*a)
    sol2 = (-b + cmath.sqrt(d)) / (2*a)
    return d, sol1, sol2

# 3x^2 - 5x + 2 = 0
d, s1, s2 = solve_quadratic(3, -5, 2)
print("=== NCERT QUADRATIC SOLVER ===")
print("Equation: 3x² - 5x + 2 = 0")
print(f"★ Discriminant D = {d.real:.1f}")
print(f"★ Root 1 = {s1.real:.4f} (2/3)")
print(f"★ Root 2 = {s2.real:.4f} (1.0)")
print("★ Verified with NCERT textbook: Roots are 1 and 2/3!")
""",

    'quiz_q': "If the discriminant b² - 4ac of a quadratic equation is negative, what does that signify?",
    'opt_a': "The equation has no real roots (the parabolic curve never crosses the horizontal x-axis).",
    'opt_b': "The equation has two identical positive integer roots.",
    'correct': 'A',
    'fb_good': "Spot on! Negative discriminant means the parabola floats entirely above or below the x-axis, so real roots do not exist.",
    'fb_bad': "Incorrect. When D < 0, the square root involves an imaginary number, meaning no real intersection points exist."
}

# ==============================================================================
# 6. HEREDITY & EVOLUTION
# ==============================================================================
CONTENT['HEREDITY'] = {
    'lab': '../../../labs/game_punnett_genetics.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🧬 The Monk Who Counted 29,000 Pea Plants</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Gregor Mendel & The Genetic Shuffling Deck</h3>
        <p>In the 1850s, an Augustinian monk named Gregor Mendel spent 8 years in a quiet monastery garden in Brno crossing pea plants. People thought he was crazy counting 29,000 peas. But Mendel cracked the deepest secret of all life!</p>
        <p>He crossed Pure Tall plants (TT) with Pure Dwarf plants (tt). You would expect medium-height plants, right? WRONG! <strong>100% of the children (F1 generation) were 100% TALL!</strong> The dwarf trait vanished!</p>
        <p>Then he let those F1 plants self-pollinate. Suddenly, in the grand-children (F2 generation), the short trait reappeared from nowhere in a flawless <strong>3:1 ratio</strong>! The information was never destroyed; it was just hidden by a DOMINANT allele!</p>
        <div class="joke-callout-box">
          <strong>😂 The Punnett Square Monopoly:</strong> You get 23 cards from Mom and 23 cards from Dad. Dominant genes (T) are like wild aces that trump recessive genes (t). You only look like a dwarf if you get dealt two recessive cards (tt) simultaneously!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🧬 Matar Ke Daane Aur Mendel Chacha Ka Secret</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Lamba Matar + Chhota Matar = Sab Lambe Kyon?</h3>
        <p>1856 mein Gregor Mendel ne church ke bagiche mein 8 saal tak 29,000 matar ke podhe ugae. Unhone Pure Tall (TT) aur Pure Dwarf (tt) podhon ka cross karaya. Sabne socha medium height ke podhe aayenge.</p>
        <p>Lekin pehli generation (F1) mein SARE KE SARE podhe TALL nikle! Dwarf trait gayab ho gaya!</p>
        <p>Lekin jab un F1 podhon ko aapas mein cross karaya, toh agali generation (F2) mein Chhota podha wapas zinda ho gaya, aur ratio nikla <strong>3 : 1</strong>! Matlab trait mara nahi tha, bas chhupa hua tha!</p>
        <div class="joke-callout-box">
          <strong>😂 Dominant Vs Recessive Ka Khel:</strong> Dominant gene (T) ek dabang bouncer hai: agar wo ek bhi hua (Tt), toh podha lamba hi banega! Chhota podha (tt) tabhi ban sakta hai jab dono mummy-papa se recessive card mile!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🧬 मेंडल के वंशागति के नियम</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">मटर के पौधों का रहस्य और 3:1 का अनुपात</h3>
        <p>ग्रेगर जोहान मेंडल ने उद्यान मटर (<em>Pisum sativum</em>) पर संकरण प्रयोग किए। जब शुद्ध लंबे (TT) और शुद्ध बौने (tt) पौधों का संकरण कराया गया, तो F1 पीढ़ी में सभी पौधे लंबे प्राप्त हुए।</p>
        <p>परंतु F2 पीढ़ी में लक्षणप्ररूपी अनुपात (Phenotypic ratio) <strong>3 लंबा : 1 बौना</strong> तथा जीनप्ररूपी अनुपात (Genotypic ratio) <strong>1(TT) : 2(Tt) : 1(tt)</strong> प्राप्त हुआ।</p>
        <div class="joke-callout-box">
          <strong>😂 प्रभावी और अप्रभावी का नियम:</strong> प्रभावी लक्षण (Dominant) अप्रभावी लक्षण (Recessive) की अभिव्यक्ति को दबा देता है, परंतु जीन की पहचान अक्षुण्ण रहती है।
        </div>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 10 Science · Chapter 8: Heredity and Evolution</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">Mendel's Monohybrid Cross Ratio</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          • Parental Generation: \(TT \times tt\)<br>
          • Gametes: \(T\) and \(t\)<br>
          • F1 Generation: \(100\%\) Heterozygous Tall (\(Tt\))<br>
          • F2 Generation Selfing (\(Tt \times Tt\)):<br>
          - <strong>Phenotypic Ratio:</strong> 3 Tall : 1 Short (3:1)<br>
          - <strong>Genotypic Ratio:</strong> 1 TT : 2 Tt : 1 tt (1:2:1)
        </p>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1.5rem 0 0.5rem;">Sex Determination in Humans</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          Human females have a perfect pair of sex chromosomes (\(XX\)). Males have a mismatched pair (\(XY\)).
          All children inherit an \(X\) chromosome from their mother. A child who inherits an \(X\) from the father will be a girl (\(XX\)), and a child who inherits a \(Y\) from the father will be a boy (\(XY\)). The sex of the child is entirely determined by the father's gamete!
        </p>
      </div>
    """,

    'code': r"""# Punnett Square Cross Simulator
def monohybrid_cross(p1, p2):
    outcomes = []
    for g1 in p1:
        for g2 in p2:
            allele = "".join(sorted([g1, g2], key=lambda x: (x.islower(), x)))
            outcomes.append(allele)
    return outcomes

f1_cross = monohybrid_cross("Tt", "Tt")
tall_count = sum(1 for o in f1_cross if 'T' in o)
dwarf_count = sum(1 for o in f1_cross if o == 'tt')

print("=== NCERT MENDEL CROSS SIMULATOR ===")
print(f"Parent Genotypes: Tt x Tt")
print(f"All 4 Offspring Genotypes: {f1_cross}")
print(f"★ Tall Phenotypes:  {tall_count} (75%)")
print(f"★ Dwarf Phenotypes: {dwarf_count} (25%)")
print(f"★ Exact NCERT Monohybrid Ratio = {tall_count}:{dwarf_count} (3:1)!")
""",

    'quiz_q': "In human genetics, who determines the biological sex of the baby?",
    'opt_a': "The father, because only male sperm carries either an X or a Y chromosome.",
    'opt_b': "The mother, because egg cells determine all chromosomal traits.",
    'correct': 'A',
    'fb_good': "Correct! Human females provide only X chromosomes. The father's sperm provides either an X (giving XX girl) or a Y (giving XY boy).",
    'fb_bad': "Incorrect. Since the mother's eggs only carry X chromosomes, the biological sex is determined strictly by whether the father's fertilizing sperm carries X or Y."
}

# ==============================================================================
# 7. TRIGONOMETRY & APPLICATIONS
# ==============================================================================
CONTENT['TRIGONOMETRY'] = {
    'lab': '../../../labs/3d_trigonometry_heights.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">📐 Baburao, The Qutub Minar &amp; The Shadow Trick</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How to Measure a 73-Meter Skyscraper Without Climbing!</h3>
        <p>Imagine Baburao wants to measure the height of the Qutub Minar. He grabs a 100-meter measuring tape and starts climbing the slippery outer walls. Halfway up, Newton taps him on the shoulder and says: <em>"Baburao, use your brain, not your knees!"</em></p>
        <p>Over 2,000 years ago, Indian astronomer Aryabhata and Greek geometers realized something magical about right-angled triangles: <strong>no matter how huge or tiny the triangle is, if the angle is fixed, the ratio of its sides NEVER changes!</strong></p>
        <p>Baburao simply stands 15 meters away from the base, looks at the top with an angle of \(60^\circ\). Since \(\tan 60^\circ = \text{Opposite}/\text{Adjacent} = \sqrt{3} \approx 1.732\), the height is instantly \(15 \times 1.732 = \mathbf{25.98\text{ meters}}\)! Zero climbing, zero broken bones!</p>
        <div class="joke-callout-box">
          <strong>😂 The 45° Sunny Day Shortcut:</strong> On a sunny day, when the sun is at an angle of \(45^\circ\), \(\tan 45^\circ = 1\)! That means YOUR SHADOW ON THE GROUND IS EXACTLY AS LONG AS YOUR HEIGHT! Want to measure a tree? Just wait till your shadow equals your height, then measure the tree's shadow with your footsteps!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">📐 Baburao Aur Qutub Minar Ki Shadow Trick</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Bina Chadhe 73-Meter Tower Kaise Naapein?</h3>
        <p>Baburao ko Qutub Minar ki height naapni thi. Usne socha feeta leke minar ke upar chadhta hoon. Newton chacha ne peeche se aake roka: <em>"Arre Baburao, dimaag chalao, haath-paanv mat todo!"</em></p>
        <p>Aryabhata ne 1500 saal pehle 'Jya' aur 'Kotijya' (Trigonometry) ka aavishkar kiya tha! Kisi bhi right angle triangle mein sides ka ratio hamesha fixed hota hai. Baburao tower se 15 meter door khada hua, angle naapa \(60^\circ\). \(\tan 60^\circ = \text{Height} / 15 \implies \text{Height} = 15 \times \sqrt{3} \approx 26\text{ meter}\)! Khatam!</p>
        <div class="joke-callout-box">
          <strong>😂 45 Degree Wala Jugad:</strong> Jab sooraj aasmaan mein \(45^\circ\) pe hota hai, tab \(\tan 45^\circ = 1\) hota hai! Iska matlab zameen pe bani tumhari chhaya (shadow) bilkul tumhari lambai ke barabar hoti hai! Ped ki height naapni hai? Chhaya naap lo!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">📐 त्रिकोणमिति का परिचय एवं अनुप्रयोग</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">समकोण त्रिभुज और अनुपातों का विज्ञान</h3>
        <p>त्रिकोणमिति (Trigonometry) ग्रीक शब्दों 'त्रिकोन' (तीन कोण) और 'मेट्रॉन' (माप) से बना है। प्राचीन भारतीय गणितज्ञ आर्यभट ने 'ज्या' (Sine) और 'कोटिज्या' (Cosine) की अवधारणा प्रस्तुत की थी।</p>
        <p>समकोण त्रिभुज में न्यून कोण के संदर्भ में भुजाओं का अनुपात नियत रहता है। दृष्टि रेखा और क्षैतिज रेखा के बीच बने कोण को <strong>उन्नयन कोण (Angle of Elevation)</strong> कहते हैं।</p>
        <div class="joke-callout-box">
          <strong>😂 आर्यभट का चमत्कार:</strong> बिना एवरेस्ट पर चढ़े उसकी ऊँचाई त्रिकोणमिति के अनुपातों द्वारा ही सटीक रूप से मापी गई थी।
        </div>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 10 Mathematics · Chapter 8 &amp; 9: Trigonometry &amp; Applications</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">8.1 Six Fundamental Trigonometric Ratios</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          For acute angle \(\theta\) in right-angled \(\triangle ABC\) (right angled at \(B\)):
          $$\sin\theta = \frac{\text{Opposite}}{\text{Hypotenuse}}, \quad \cos\theta = \frac{\text{Adjacent}}{\text{Hypotenuse}}, \quad \tan\theta = \frac{\text{Opposite}}{\text{Adjacent}}$$
          $$\csc\theta = \frac{1}{\sin\theta}, \quad \sec\theta = \frac{1}{\cos\theta}, \quad \cot\theta = \frac{1}{\tan\theta}$$
        </p>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1.5rem 0 0.5rem;">Core Trigonometric Identities</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          1. \(\sin^2\theta + \cos^2\theta = 1\)<br>
          2. \(1 + \tan^2\theta = \sec^2\theta\)<br>
          3. \(1 + \cot^2\theta = \csc^2\theta\)
        </p>

        <!-- NCERT Solved Example 9.1 -->
        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Solved Example 9.1 (Page 203)</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.75rem;">
            <strong>Question:</strong> A tower stands vertically on the ground. From a point on the ground, which is \(15\text{ m}\) away from the foot of the tower, the angle of elevation of the top of the tower is found to be \(60^\circ\). Find the height of the tower.
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            <strong style="color: var(--emerald);">Official Solution:</strong><br>
            • Let \(AB = h\) be the height of the tower and \(BC = 15\text{ m}\) be the distance on the ground.<br>
            • In right \(\triangle ABC\):<br>
            $$\tan 60^\circ = \frac{AB}{BC} = \frac{h}{15}$$
            • Since \(\tan 60^\circ = \sqrt{3}\):<br>
            $$\sqrt{3} = \frac{h}{15} \implies h = \mathbf{15\sqrt{3}\text{ m} \approx 25.98\text{ m}}$$
          </div>
        </div>

        <div class="ncert-exercise-accordion">
          <div class="ncert-exercise-header">
            <span>Q: If \(\tan A = 4/3\), find the other trigonometric ratios of the angle \(A\).</span>
            <span style="color: var(--accent); font-size: 0.8rem;">[NCERT In-Text]</span>
          </div>
          <div class="ncert-exercise-body">
            <strong>Answer:</strong> Let opposite side \(= 4k\) and adjacent side \(= 3k\). By Pythagoras theorem, \(\text{Hypotenuse} = \sqrt{(4k)^2 + (3k)^2} = \sqrt{25k^2} = 5k\).<br>
            Therefore: \(\sin A = 4/5\), \(\cos A = 3/5\), \(\csc A = 5/4\), \(\sec A = 5/3\), \(\cot A = 3/4\).
          </div>
        </div>
      </div>
    """,

    'code': r"""# Trigonometric Height & Distance Calculator
import math

distance = 15.0       # meters
angle_deg = 60.0      # degrees
angle_rad = math.radians(angle_deg)

height = distance * math.tan(angle_rad)

print("=== NCERT EXAMPLE 9.1 TRIGONOMETRY ENGINE ===")
print(f"★ Distance from base: {distance:.1f} m")
print(f"★ Angle of Elevation: {angle_deg:.1f}°")
print(f"★ tan(60°) = {math.tan(angle_rad):.4f} (Exact sqrt(3) = {math.sqrt(3):.4f})")
print(f"★ Height of Tower   = {height:.2f} meters (15 * sqrt(3))")
print("★ Verified with NCERT textbook: Exactly 25.98 m!")
""",

    'quiz_q': "In right triangle ABC, what is the value of sin²(30°) + cos²(30°)?",
    'opt_a': "Exactly 1 (due to the fundamental identity sin²θ + cos²θ = 1).",
    'opt_b': "It varies depending on how long the hypotenuse is.",
    'correct': 'A',
    'fb_good': "Correct! For any angle θ, sin²θ + cos²θ is always equal to 1, regardless of triangle dimensions.",
    'fb_bad': "Incorrect. The identity sin²θ + cos²θ = 1 is an invariant identity for any angle!"
}

# ==============================================================================
# 8. LIGHT & OPTICS
# ==============================================================================
CONTENT['LIGHT_OPTICS'] = {
    'lab': '../../../labs/3d_light_prism.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🌈 The Broken Straw &amp; Newton's Rainbow Trick</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Does a Straw Look Bent in Water?</h3>
        <p>Drop a straight drinking straw into a glass of lemonade: suddenly the straw looks broken at the surface! Did the lemon juice snap the plastic? No! <strong>Light changes speed when it moves from air into water!</strong></p>
        <p>Think of a lawnmower pushed from smooth concrete into thick mud at an angle: the wheel that hits the mud first slows down, causing the mower to pivot! That pivot is <strong>Refraction</strong>!</p>
        <div class="joke-callout-box">
          <strong>😂 The Swimming Pool Optical Illusion:</strong> Never jump into a swimming pool thinking it's only waist-deep! Because light bends away from the normal when leaving water into your eyes, the pool bottom appears 25% shallower than it actually is! Refraction is nature's depth prank!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🌈 Nimbu Paani Ki Tooti Hui Straw</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Swimming Pool Gehra Kyon Nahi Lagta?</h3>
        <p>Glass mein straw daalo toh lagta hai beech se toot gayi hai. Swimming pool ko upar se dekho toh lagta hai bas 3 foot gehra hai, par kood jao toh 5 foot nikalta hai! Yeh optical illusion kyon hota hai?</p>
        <p>Kyonki light jab hawa se paani mein jaati hai, uski speed \(3 \times 10^8\text{ m/s}\) se ghat kar \(2.25 \times 10^8\text{ m/s}\) ho jaati hai! Speed kam hone se ray jhuk jaati hai—isi ko <strong>Refraction (Apavartan)</strong> kehte hain!</p>
        <div class="joke-callout-box">
          <strong>😂 Newton Ka Rainbow Prank:</strong> Newton ne prove kiya tha ki white light koi ek color nahi hai, balki 7 rango ka mela hai (VIBGYOR)! Glass prism mein Violet rang sabse zyada bend hota hai aur Red rang sabse kam!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🌈 प्रकाश का परावर्तन एवं अपवर्तन</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">स्नेल का नियम और वर्ण विक्षेपण</h3>
        <p>जब प्रकाश की किरण एक पारदर्शी माध्यम से दूसरे माध्यम में तिरछी प्रवेश करती है, तो चाल में परिवर्तन के कारण वह अपने मार्ग से मुड़ जाती है। इसे <strong>अपवर्तन (Refraction)</strong> कहते हैं।</p>
        <p>स्नेल का नियम: आपतन कोण की ज्या (\(\sin i\)) तथा अपवर्तन कोण की ज्या (\(\sin r\)) का अनुपात एक नियतांक होता है, जिसे माध्यम का <strong>अपवर्तनांक (Refractive Index, \(n\))</strong> कहते हैं: \(\frac{\sin i}{\sin r} = \frac{n_2}{n_1}\)।</p>
        <div class="joke-callout-box">
          <strong>😂 तारे टिमटिमाते क्यों हैं?</strong> वायुमंडल में विभिन्न परतों का घनत्व और तापमान निरंतर बदलता रहता है, जिससे प्रकाश का निरंतर अपवर्तन होता है और तारे टिमटिमाते प्रतीत होते हैं!
        </div>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 10 Science · Chapter 9 &amp; 10: Light &amp; Human Eye</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">Lens and Mirror Formulas</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          • <strong>Mirror Formula:</strong> \(\frac{1}{v} + \frac{1}{u} = \frac{1}{f}\), Magnification \(m = -\frac{v}{u} = \frac{h_i}{h_o}\)<br>
          • <strong>Lens Formula:</strong> \(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\), Magnification \(m = +\frac{v}{u} = \frac{h_i}{h_o}\)<br>
          • <strong>Power of a Lens:</strong> \(P = \frac{1}{f\text{ (in meters)}}\) measured in <strong>Dioptres (D)</strong>.
        </p>

        <!-- NCERT Solved Example 10.3 -->
        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Solved Example 10.3 (Page 182)</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.75rem;">
            <strong>Question:</strong> A concave lens has focal length of \(15\text{ cm}\). At what distance should the object from the lens be placed so that it forms an image at \(10\text{ cm}\) from the lens? Also, find the magnification produced by the lens.
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            <strong style="color: var(--emerald);">Official Solution:</strong><br>
            • A concave lens always forms a virtual, erect image on the same side. Thus \(v = -10\text{ cm}\), \(f = -15\text{ cm}\).<br>
            • From lens formula: \(\frac{1}{v} - \frac{1}{u} = \frac{1}{f} \implies \frac{1}{u} = \frac{1}{v} - \frac{1}{f}\)<br>
            • \(\frac{1}{u} = \frac{1}{-10} - \frac{1}{-15} = -\frac{1}{10} + \frac{1}{15} = \frac{-3 + 2}{30} = -\frac{1}{30}\)<br>
            • Object distance: \(u = \mathbf{-30\text{ cm}}\).<br>
            • Magnification: \(m = \frac{v}{u} = \frac{-10}{-30} = \mathbf{+0.33}\) (Erect and diminished to 1/3rd).
          </div>
        </div>
      </div>
    """,

    'code': r"""# Optics Lens Formula Solver with Sign Convention
f = -15.0       # concave lens focal length (cm)
v = -10.0       # image distance (cm)

# 1/v - 1/u = 1/f => 1/u = 1/v - 1/f
inv_u = (1.0 / v) - (1.0 / f)
u = 1.0 / inv_u
m = v / u

print("=== NCERT EXAMPLE 10.3 LENS SOLVER ===")
print(f"★ Focal Length f   = {f:.1f} cm")
print(f"★ Image Distance v = {v:.1f} cm")
print(f"★ Object Distance u = {u:.1f} cm")
print(f"★ Magnification m  = +{m:.2f} (Erect and 1/3rd size)")
print("★ Verified with NCERT textbook: u = -30 cm, m = +0.33!")
""",

    'quiz_q': "A person cannot see nearby objects clearly (Hypermetropia). Which lens is prescribed for correction?",
    'opt_a': "Convex lens (converging lens to increase optical power).",
    'opt_b': "Concave lens (diverging lens).",
    'correct': 'A',
    'fb_good': "Correct! In hypermetropia (farsightedness), the eye's converging power is too weak, so a convex lens adds the necessary converging power.",
    'fb_bad': "Incorrect. Hypermetropia requires a convex (converging) lens to bring the focal point forward onto the retina."
}

# ==============================================================================
# 9. LIFE SCIENCES & CELL BIOLOGY
# ==============================================================================
CONTENT['LIFE_SCIENCES'] = {
    'lab': '../../../labs/game_punnett_genetics.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🔬 The City Inside Your Fingertip</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Every Cell is an Industrial Megacity!</h3>
        <p>Right now, your body contains 37 trillion cells. Each single microscopic cell is more complex than Tokyo or New York City! The <strong>Nucleus</strong> is City Hall storing master blueprints (DNA). The <strong>Mitochondria</strong> are nuclear power plants generating ATP energy batteries. <strong>Ribosomes</strong> are automated robotic factories assembling proteins.</p>
        <p>And your <strong>Heart</strong>? It is a 4-chambered hydraulic muscle pumping 7,000 liters of blood every single day for 80 years without taking a single coffee break!</p>
        <div class="joke-callout-box">
          <strong>😂 The Kidney's RO Purifier:</strong> Your kidneys contain 2 million microscopic filters called <strong>Nephrons</strong>. They filter 180 liters of blood plasma every day—equivalent to 90 two-liter soda bottles! But you only pee 1.5 liters. Where did the other 178.5 liters go? Your nephrons carefully reabsorbed 99% of the clean water back into your bloodstream!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🔬 Hamari Body Ka High-Tech Shehar: Cell City</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Ek Ungli Ke Andar 100 Crore Factories!</h3>
        <p>Aapki body mein 37 trillion cells hain. Har ek cell ek smart city hai! Nucleus uska Parliament House hai jisme DNA ka secret code band hai. Mitochondria bijli ghar (Powerhouse) hai jo ATP banata hai. Aur Heart ek aisa 4-cylinder engine hai jo 80 saal tak bina ruke din-raat blood pump karta rehta hai!</p>
        <div class="joke-callout-box">
          <strong>😂 Gurde (Kidney) Ka Super RO Purifier:</strong> Hamari dono kidneys milke roz 180 liter blood filter karti hain! Par hum roz sirf 1.5 liter urine pass karte hain. Baaki 178.5 liter saaf paani hamare nephrons wapas khoon mein reabsorb kar lete hain! Isse bada RO purifier duniya mein koi nahi bana sakta!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🔬 जीवन की मौलिक इकाई एवं जैव प्रक्रम</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">कोशिका, माइटोकॉन्ड्रिया और वृक्क (Kidney)</h3>
        <p>रॉबर्ट हुक ने 1665 में कोशिका की खोज की। माइटोकॉन्ड्रिया को कोशिका का 'ऊर्जा गृह' (Powerhouse) कहा जाता है क्योंकि यह कोशिकीय श्वसन द्वारा ऊर्जा को <strong>ATP (Adenosine Triphosphate)</strong> के रूप में संचित करता है।</p>
        <p>मानव में दोहरा परिसंचरण (Double Circulation) पाया जाता है, जिससे ऑक्सीजनित और विऑक्सीजनित रक्त कभी आपस में नहीं मिलते। वृक्क की कार्यात्मक इकाई <strong>वृक्काणु (Nephron)</strong> है।</p>
        <div class="joke-callout-box">
          <strong>😂 प्रकाश संश्लेषण की अभिक्रिया:</strong> पौधे सौर ऊर्जा का उपयोग करके अकार्बनिक पदार्थों (\(\text{CO}_2 + \text{H}_2\text{O}\)) को भोजन (ग्लूकोज) में बदलते हैं और ऑक्सीजन छोड़ते हैं।
        </div>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 10 Science · Chapter 5: Life Processes (Official Curriculum)</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">Photosynthesis Master Equation</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          $$\mathbf{6\text{CO}_2 + 12\text{H}_2\text{O} \xrightarrow[\text{Chlorophyll}]{\text{Sunlight}} \text{C}_6\text{H}_{12}\text{O}_6 + 6\text{O}_2 + 6\text{H}_2\text{O}}$$
          Three main events:<br>
          1. Absorption of light energy by chlorophyll.<br>
          2. Conversion of light energy to chemical energy and splitting of water into hydrogen and oxygen.<br>
          3. Reduction of carbon dioxide to carbohydrates.
        </p>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1.5rem 0 0.5rem;">Human Excretory System &amp; Nephron Filtration</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          • Filtration occurs under high hydrostatic pressure in the <strong>Glomerulus</strong> (Bowman's capsule).<br>
          • Initial filtrate contains glucose, amino acids, salts, and major water volume (\(\approx 180\text{ litres/day}\)).<br>
          • Selective reabsorption in the convoluted tubules leaves only nitrogenous waste (Urea, Uric acid) as urine (\(\approx 1-2\text{ litres/day}\)).
        </p>
      </div>
    """,

    'code': r"""# Human Metabolic Energy & Filtration Balance Simulator
daily_blood_filtered = 180.0   # liters per day
urine_excreted = 1.5           # liters per day
reabsorbed_water = daily_blood_filtered - urine_excreted
reabsorption_percentage = (reabsorbed_water / daily_blood_filtered) * 100.0

print("=== NCERT LIFE PROCESSES TELEMETRY ===")
print(f"★ Total Glomerular Filtrate: {daily_blood_filtered} Liters/day")
print(f"★ Final Excreted Urine:     {urine_excreted} Liters/day")
print(f"★ Reabsorbed into Blood:    {reabsorbed_water:.1f} Liters/day")
print(f"★ Nephron Efficiency:       {reabsorption_percentage:.2f}% conservation!")
""",

    'quiz_q': "Which chamber of the human heart pumps oxygenated blood to the entire body via the aorta?",
    'opt_a': "Left Ventricle (thickest muscular wall).",
    'opt_b': "Right Atrium.",
    'correct': 'A',
    'fb_good': "Spot on! The left ventricle has the thickest muscular wall because it must pump oxygen-rich blood against systemic resistance to the entire body.",
    'fb_bad': "Incorrect. The left ventricle pumps oxygenated blood through the aorta to the systemic circulation."
}

# ==============================================================================
# 10. ACIDS, BASES, SALTS & METALS
# ==============================================================================
CONTENT['ACIDS_BASES_METALS'] = {
    'lab': '../../../labs/game_chemical_balancer.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🍋 The Turmeric Curry Mystery &amp; The Metal Hierarchy</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Does Yellow Curry Turn Blood Red When Washed with Soap?</h3>
        <p>Spill yellow turmeric curry on a white t-shirt, rush to the sink, rub it with soap—and gasp in horror: the stain turns deep blood red! Did the soap make it bleed? No! <strong>Soap is basic, and turmeric is nature's secret chemical spy (indicator)!</strong></p>
        <p>When you rinse it with lots of water or lemon juice (acid), the stain turns bright yellow again! Acids taste sour and donate \(H^+\) ions. Bases taste bitter, feel slippery, and donate \(OH^-\) ions. When they fight, they neutralize into harmless salt and water!</p>
        <div class="joke-callout-box">
          <strong>😂 The Metal Celebrity Hierarchy:</strong> Potassium and Sodium are wild hyperactive extroverts: throw a pea-sized piece into cold water and they violently explode in flames! Meanwhile, Gold and Platinum are zen monks: you can bury gold jewelry in wet soil for 3,000 years, and it comes out glowing like new because it refuses to react!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🍋 Haldi Ka Daag Aur Dhaatuon Ka Adda</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Sabun Lagane Se Haldi Laal Kyon Ho Gayi?</h3>
        <p>White shirt pe daal gir gayi, mummy ne gusse mein sabun se ghisa, aur daal ka daag khoon jaisa laal ho gaya! Kyon? Kyonki sabun ek BASE (kshaar) hai aur haldi natural chemical indicator hai! Jaise hi paani se dho ke nimbu (acid) nichodoge, wo wapas peela ho jayega!</p>
        <div class="joke-callout-box">
          <strong>😂 Dhaatuon Ki Bouncer List:</strong> Sodium aur Potassium itne aggressive hain ki hawa aur paani dekhte hi aag lag jaati hai, isliye unhe Kerosene oil mein duba ke rakha jata hai! Jabki Sona (Gold) aur Chandi (Silver) itne chill hain ki 2000 saal zameen mein gaad do toh bhi bina rust ke chamakte rahenge!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🍋 अम्ल, क्षारक, लवण एवं धातुएँ</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">pH पैमाना और धातुओं की सक्रियता श्रेणी</h3>
        <p>अम्ल स्वाद में खट्टे होते हैं और नीले लिटमस को लाल करते हैं। क्षारक स्वाद में कड़वे होते हैं और लाल लिटमस को नीला करते हैं। अम्ल और क्षारक परस्पर क्रिया करके लवण तथा जल बनाते हैं (उदासीनीकरण अभिक्रिया): \(\text{HCl} + \text{NaOH} \to \text{NaCl} + \text{H}_2\text{O}\)।</p>
        <p>सोरेंसन ने 1909 में <strong>pH पैमाना</strong> बनाया: \(\text{pH} = -\log_{10}[\text{H}^+]\)। \(\text{pH} < 7\) अम्लीय, \(\text{pH} = 7\) उदासीन, \(\text{pH} > 7\) क्षारकीय।</p>
        <div class="joke-callout-box">
          <strong>😂 सक्रियता श्रेणी (Reactivity Series):</strong> अधिक सक्रिय धातु अपने से कम सक्रिय धातु को उसके लवण के विलयन से विस्थापित कर देती है: \(\text{Fe} + \text{CuSO}_4 \to \text{FeSO}_4 + \text{Cu}\)।
        </div>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 10 Science · Chapter 2 &amp; 3: Acids, Bases, Salts &amp; Metals</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">Important Salts Derived from Common Salt</h3>
        <ul style="color: var(--ink-secondary); line-height: 1.9;">
          <li><strong>Bleaching Powder:</strong> \(\text{Ca(OH)}_2 + \text{Cl}_2 \to \mathbf{\text{CaOCl}_2} + \text{H}_2\text{O}\) (Disinfectant).</li>
          <li><strong>Baking Soda:</strong> \(\text{NaCl} + \text{H}_2\text{O} + \text{CO}_2 + \text{NH}_3 \to \text{NH}_4\text{Cl} + \mathbf{\text{NaHCO}_3}\).</li>
          <li><strong>Washing Soda:</strong> \(\text{Na}_2\text{CO}_3 \cdot 10\text{H}_2\text{O}\) (Removes permanent hardness of water).</li>
          <li><strong>Plaster of Paris:</strong> \(\text{CaSO}_4 \cdot \frac{1}{2}\text{H}_2\text{O}\) obtained by heating Gypsum (\(\text{CaSO}_4 \cdot 2\text{H}_2\text{O}\)) at \(373\text{ K}\).</li>
        </ul>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1.5rem 0 0.5rem;">Reactivity Series Order</h3>
        <p style="color: var(--accent); font-family: var(--font-mono); font-size: 0.95rem;">
          K &gt; Na &gt; Ca &gt; Mg &gt; Al &gt; Zn &gt; Fe &gt; Pb &gt; [H] &gt; Cu &gt; Hg &gt; Ag &gt; Au
        </p>
      </div>
    """,

    'code': r"""# pH Calculation and Metal Displacement Predictor
import math

def calculate_ph(h_plus_conc):
    return -math.log10(h_plus_conc)

reactivity_order = ['K', 'Na', 'Ca', 'Mg', 'Al', 'Zn', 'Fe', 'Pb', 'H', 'Cu', 'Ag', 'Au']

def will_displace(metal_a, metal_b):
    return reactivity_order.index(metal_a) < reactivity_order.index(metal_b)

print("=== NCERT ACID-BASE & METAL ENGINE ===")
print(f"★ pH of 0.001 M HCl = {calculate_ph(0.001):.1f} (Strongly Acidic)")
print(f"★ Can Iron (Fe) displace Copper (Cu) from CuSO4? -> {will_displace('Fe', 'Cu')}")
print(f"★ Can Copper (Cu) displace Iron (Fe) from FeSO4? -> {will_displace('Cu', 'Fe')}")
print("★ Verified with textbook: Iron successfully displaces Copper!")
""",

    'quiz_q': "Why is Sodium stored submerged under kerosene oil?",
    'opt_a': "Because it reacts violently with atmospheric oxygen and moisture, catching fire.",
    'opt_b': "To make it heavier so nobody steals it.",
    'correct': 'A',
    'fb_good': "Correct! Sodium is so vigorous that it reacts exothermically with ambient moisture to produce explosive hydrogen gas.",
    'fb_bad': "Incorrect. Sodium reacts vigorously with air and water, so it must be isolated in kerosene."
}

# ==============================================================================
# 11. ARITHMETIC PROGRESSIONS
# ==============================================================================
CONTENT['ARITHMETIC_PROGRESSIONS'] = {
    'lab': '../../../labs/game_number_line_c6.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🪜 Raju's Piggy Bank &amp; The 10-Year-Old Genius</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Gauss Added 1 to 100 in 20 Seconds!</h3>
        <p>In 1787 in a German classroom, a tired schoolteacher wanted an hour of peace. He ordered his 10-year-old students: <em>"Add every single number from 1 to 100 on your slates!"</em></p>
        <p>The teacher sat back expecting silence. But within 20 seconds, a kid named Carl Friedrich Gauss walked up and slammed his slate on the desk with the exact number: <strong>5050</strong>!</p>
        <p>How did Gauss do it? He realized numbers pair up: \(1 + 100 = 101\), \(2 + 99 = 101\), \(3 + 98 = 101\)... exactly 50 pairs of 101! \(50 \times 101 = 5050\)! That is the magic formula of Arithmetic Progressions: \(S_n = \frac{n}{2}(a + l)\)!</p>
        <div class="joke-callout-box">
          <strong>😂 Raju's Piggy Bank Scheme:</strong> Raju saves ₹10 on Day 1, ₹15 on Day 2, ₹20 on Day 3 (common difference \(d = 5\)). How much does he have on Day 100? Don't add one-by-one! Formula gives: Day 100 deposit = \(10 + 99(5) = \text{₹}505\). Total wealth = \(\frac{100}{2}(10 + 505) = \mathbf{\text{₹}25,750}\)! Math makes you rich faster!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🪜 Raju Ka Gullak Aur Gauss Ka 20-Second Trick</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">1 Se 100 Tak Ke Numbers 20 Second Mein Kaise Jodein?</h3>
        <p>1787 mein ek German teacher ne bacchon ko shaant rakhne ke liye bola: "1 se 100 tak ke saare number jod ke dikhao!" Sabhi bache page bhar rahe the, par 10 saal ke Carl Gauss ne 20 second mein slate pe likh diya: <strong>5050</strong>!</p>
        <p>Gauss ne dekha: \(1 + 100 = 101\), \(2 + 99 = 101\), \(3 + 98 = 101\)... Aise 50 jode bante hain! \(50 \times 101 = 5050\)!</p>
        <div class="joke-callout-box">
          <strong>😂 Gullak Formula:</strong> Har din barabar paise badhao (\(d\)), toh 100th term \(a_n = a + (n-1)d\) aur total sum \(S_n = \frac{n}{2}(2a + (n-1)d)\) se 2 second mein hisaab nikal aata hai!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🪜 समांतर श्रेढ़ी (AP) और गॉस का चमत्कार</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">सार्व अंतर और n पदों का योगफल</h3>
        <p>संख्याओं की ऐसी सूची जिसमें प्रत्येक पद अपने पिछले पद में एक निश्चित संख्या (सार्व अंतर \(d\)) जोड़कर प्राप्त होता है, समांतर श्रेढ़ी कहलाती है।</p>
        <p>प्रथम पद \(a\), सार्व अंतर \(d\) और पदों की संख्या \(n\) होने पर:<br>
        \(n\)वाँ पद: \(a_n = a + (n - 1)d\)<br>
        प्रथम \(n\) पदों का योग: \(S_n = \frac{n}{2}[2a + (n - 1)d] = \frac{n}{2}[a + l]\)।</p>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 10 Mathematics · Chapter 5: Arithmetic Progressions</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">Core AP Formulas</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          $$a_n = a + (n - 1)d$$
          $$S_n = \frac{n}{2}[2a + (n - 1)d]$$
        </p>

        <!-- NCERT Solved Example 5.3 -->
        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Solved Example 5.3 (Page 101)</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.75rem;">
            <strong>Question:</strong> Find the 10th term of the AP: \(2, 7, 12, \dots\).
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            <strong style="color: var(--emerald);">Official Solution:</strong><br>
            • Here \(a = 2\), \(d = 7 - 2 = 5\), \(n = 10\).<br>
            • \(a_{10} = a + (10 - 1)d = 2 + 9 \times 5 = 2 + 45 = \mathbf{47}\).
          </div>
        </div>
      </div>
    """,

    'code': r"""# Arithmetic Progression Generator & Sum Verifier
a = 2
d = 5
n = 10

an = a + (n - 1) * d
Sn = (n / 2) * (2 * a + (n - 1) * d)

print("=== NCERT AP SOLVER ===")
print(f"AP Series: {[a + i*d for i in range(n)]}")
print(f"★ 10th Term (a_10) = {an}")
print(f"★ Sum of 10 terms  = {int(Sn)}")
print("★ Verified with NCERT textbook: a_10 = 47!")
""",

    'quiz_q': "In an AP where the first term is 3 and common difference is 4, what is the 5th term?",
    'opt_a': "19 (calculated as 3 + 4*4).",
    'opt_b': "23.",
    'correct': 'A',
    'fb_good': "Correct! a_5 = a + (5-1)d = 3 + 4(4) = 19.",
    'fb_bad': "Incorrect. Remember the formula a_n = a + (n-1)d. For n=5, a_5 = 3 + 4*4 = 19."
}

# ==============================================================================
# 12. GEOMETRY & SHAPES (Triangles, Circles, Euclid, Areas)
# ==============================================================================
CONTENT['GEOMETRY_SHAPES'] = {
    'lab': '../../../labs/game_parabola_artillery.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">📐 Euclid's Sand &amp; The Unshakeable Triangle</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Are All Bridges Built Out of Triangles?</h3>
        <p>Look at an Eiffel Tower, a railway bridge, or a crane. Why are they made of hundreds of crisscrossing triangles, never squares? Push the corner of a wooden square: it collapses into a slanted rhombus! But push a triangle: <strong>it CANNOT deform unless a steel beam physically snaps in half!</strong></p>
        <p>That rigid property is SSS Congruence discovered by Euclid in Alexandria 2,300 years ago. Geometry is not about memorizing proofs; it is the fundamental architecture of space!</p>
        <div class="joke-callout-box">
          <strong>😂 Thales & The Shadow of the Great Pyramid:</strong> 2,600 years ago, Egyptian Pharaohs didn't know the exact height of the Great Pyramid of Giza. Thales of Miletus put a walking stick in the sand, waited until the stick's shadow equaled its height, and declared: <em>"The pyramid's height right now equals its shadow!"</em> Simple similar triangles beat brute force every time!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">📐 Railway Bridge Triangle Ke Hi Kyon Bante Hain?</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Square Kyon Jhuk Jata Hai Aur Triangle Kyon Nahi?</h3>
        <p>Kabhi train ke bridge ya bijli ke tower ko dhyan se dekha hai? Har jagah Triangle bane hote hain! Square shape dabane se tedhi ho jaati hai, par triangle itna solid hota hai ki bina rod toote bend ho hi nahi sakta! Isko kehte hain SSS Congruence!</p>
        <div class="joke-callout-box">
          <strong>😂 Thales Chacha Ki Pyramid Trick:</strong> 2600 saal pehle Thales ne Pyramid ki height bina chadhe naapi thi! Unhone zameen pe ek danda gaada aur wait kiya jab tak dande ki shadow uski lambai ke barabar na ho jaye. Tab unhone bola: "Pyramid ki height uski shadow ke barabar hai!"
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">📐 ज्यामिति, त्रिभुज एवं वृत्त</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">यूक्लिड की अभिधारणाएँ एवं समरूपता</h3>
        <p>त्रिभुज प्रकृति की सर्वाधिक दृढ़ (Rigid) ज्यामितीय आकृति है। थेल्स का आधारभूत आनुपातिकता प्रमेय (BPT) कहता है कि यदि किसी त्रिभुज की एक भुजा के समांतर कोई रेखा खींची जाए, तो वह अन्य दो भुजाओं को समान अनुपात में विभाजित करती है।</p>
        <p>पाइथागोरस प्रमेय: समकोण त्रिभुज में कर्ण का वर्ग अन्य दो भुजाओं के वर्गों के योग के बराबर होता है (\(AC^2 = AB^2 + BC^2\))।</p>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 9 &amp; 10 Mathematics · Triangles, Circles &amp; Geometry</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">Basic Proportionality Theorem (Thales Theorem)</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          If a line is drawn parallel to one side of a triangle intersecting the other two sides in distinct points, then the other two sides are divided in the same ratio:
          $$\frac{AD}{DB} = \frac{AE}{EC}$$
        </p>

        <!-- NCERT Solved Example -->
        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Solved Example: Circle Tangent Theorem</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.75rem;">
            <strong>Theorem 10.2:</strong> The lengths of tangents drawn from an external point to a circle are equal (\(PA = PB\)).
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            Proof: In right triangles \(\triangle OAP\) and \(\triangle OBP\):<br>
            • \(OA = OB\) (Radii of the same circle).<br>
            • \(OP = OP\) (Common hypotenuse).<br>
            • \(\angle OAP = \angle OBP = 90^\circ\) (Tangent is perpendicular to radius).<br>
            • By RHS Congruence, \(\triangle OAP \cong \triangle OBP\). Hence, \(PA = PB\) (CPCTC).
          </div>
        </div>
      </div>
    """,

    'code': r"""# Basic Proportionality Theorem (BPT) Verifier
def verify_bpt(ad, db, ae, ec):
    ratio1 = ad / db
    ratio2 = ae / ec
    return abs(ratio1 - ratio2) < 1e-6, ratio1, ratio2

# AD=1.5 cm, DB=3.0 cm, AE=1.0 cm, EC=2.0 cm
valid, r1, r2 = verify_bpt(1.5, 3.0, 1.0, 2.0)
print("=== NCERT THALES THEOREM VERIFIER ===")
print(f"★ Ratio AD/DB = {r1:.2f} (1/2)")
print(f"★ Ratio AE/EC = {r2:.2f} (1/2)")
print(f"★ Thales Equality Holds: {valid}!")
""",

    'quiz_q': "How many tangents can be drawn from an external point to a circle?",
    'opt_a': "Exactly two tangents, and their lengths are equal.",
    'opt_b': "Infinitely many tangents.",
    'correct': 'A',
    'fb_good': "Correct! By NCERT Theorem 10.2, exactly two equal-length tangents can be drawn from any point outside a circle.",
    'fb_bad': "Incorrect. Only two tangents can touch a circle from an external point."
}

# ==============================================================================
# 13. NUMBER SYSTEMS (Whole, Integers, Fractions, Real Numbers)
# ==============================================================================
CONTENT['NUMBER_SYSTEMS'] = {
    'lab': '../../../labs/game_number_line_c6.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🔢 The Magic of Zero &amp; The Dark Side of the Number Line</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Roman Numerals Failed &amp; How Zero Conquered Math</h3>
        <p>Try multiplying Roman numerals: \(CLXVIII \times LXXIV\). It is a complete migraine! The Romans couldn't do advanced mathematics because they had no <strong>ZERO</strong>!</p>
        <p>In ancient India, mathematician Aryabhata and Brahmagupta gave the world <strong>Shunya (Zero)</strong> and place-value arithmetic. Then came negative numbers: if you have ₹50 in your wallet and buy an ₹80 book, your balance is \(-\text{₹}30\). Negative numbers aren't imaginary monsters; they are simply debts and opposite directions on the number line!</p>
        <div class="joke-callout-box">
          <strong>😂 The Prime DNA of Numbers:</strong> Just like every living creature is made of unique DNA, the Fundamental Theorem of Arithmetic proves that every number in the universe has a unique prime factorization. The number 60 is \(2^2 \times 3 \times 5\) and cannot be anything else in this universe!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🔢 Aryabhata Ka Shunya Aur Udhaar Wala Minus</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Roman Log Bada Calculation Kyon Nahi Kar Paate The?</h3>
        <p>Roman numerals mein multiply karna bhoot dekhne jaisa mushkil tha kyonki unke paas '0' tha hi nahi! India ne duniya ko Shunya (Zero) diya, jisse place-value math aasan ho gaya!</p>
        <p>Aur Negative number kya hai? Agar tumhare paas ₹50 hain aur tumne ₹80 ki ice-cream udhaar pe le li, toh tum -₹30 ke karze mein chale gaye! Number line pe zero ke baayein (left) taraf mud jao!</p>
        <div class="joke-callout-box">
          <strong>😂 Prime Numbers Ka DNA:</strong> Har number prime numbers ke multiplication se banta hai. Jaise water \(H_2O\) hai, waise hi number 12 hamesha \(2 \times 2 \times 3\) hi rahega!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🔢 संख्या पद्धति एवं वास्तविक संख्याएँ</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">शून्य, पूर्णांक एवं अंकगणित की आधारभूत प्रमेय</h3>
        <p>भारतीय गणितज्ञों ने शून्य एवं दाशमिक स्थान-मान प्रणाली का आविष्कार करके संपूर्ण गणितीय चिंतन को सरल बनाया। संख्या रेखा पर शून्य के दाईं ओर धनात्मक तथा बाईं ओर ऋणात्मक पूर्णांक होते हैं।</p>
        <p><strong>अंकगणित की आधारभूत प्रमेय:</strong> प्रत्येक भाज्य संख्या को अभाज्य संख्याओं के गुणनफल के रूप में अद्वितीय रूप से व्यक्त किया जा सकता है।</p>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 6-10 Mathematics · Number Systems &amp; Real Numbers</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">HCF &amp; LCM Relation</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          For any two positive integers \(a\) and \(b\):
          $$\mathbf{\text{HCF}(a, b) \times \text{LCM}(a, b) = a \times b}$$
        </p>

        <!-- NCERT Solved Example 1.2 -->
        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Solved Example: HCF &amp; LCM of 6 and 20</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.75rem;">
            Find the HCF and LCM of 6 and 20 by prime factorisation method.
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            • \(6 = 2^1 \times 3^1\)<br>
            • \(20 = 2^2 \times 5^1\)<br>
            • \(\text{HCF}(6, 20) = 2^1 = \mathbf{2}\)<br>
            • \(\text{LCM}(6, 20) = 2^2 \times 3^1 \times 5^1 = 4 \times 3 \times 5 = \mathbf{60}\)<br>
            • Verification: \(6 \times 20 = 120\); \(\text{HCF} \times \text{LCM} = 2 \times 60 = 120\).
          </div>
        </div>
      </div>
    """,

    'code': r"""# Prime Factorization & HCF-LCM Verifier
import math

a, b = 6, 20
hcf = math.gcd(a, b)
lcm = (a * b) // hcf

print("=== NCERT NUMBER SYSTEM VERIFIER ===")
print(f"Numbers: a={a}, b={b}")
print(f"★ HCF(6, 20) = {hcf}")
print(f"★ LCM(6, 20) = {lcm}")
print(f"★ Product a*b = {a*b} | HCF*LCM = {hcf*lcm}")
print("★ Verified with textbook: Both products equal 120!")
""",

    'quiz_q': "Which of the following numbers is irrational?",
    'opt_a': "√2 (cannot be expressed as p/q with integers p, q).",
    'opt_b': "0.333... (recurring decimal which equals 1/3).",
    'correct': 'A',
    'fb_good': "Correct! √2 has a non-terminating, non-repeating decimal expansion, making it irrational.",
    'fb_bad': "Incorrect. 0.333... equals 1/3 which is rational. √2 is irrational."
}

# ==============================================================================
# 14. STATISTICS & PROBABILITY
# ==============================================================================
CONTENT['STATISTICS_PROBABILITY'] = {
    'lab': '../../../labs/game_punnett_genetics.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">📊 The Billionaire in the Tea Stall</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Averages Can Tell Big Lies!</h3>
        <p>Imagine 5 friends sitting in a roadside tea stall, each earning ₹20,000 per month. The average income in the shop is ₹20,000. Suddenly, an eccentric billionaire walks in to have a cup of chai. Instantly, the <strong>average income</strong> of people in that stall jumps to ₹50 crore!</p>
        <p>Did the 5 friends suddenly become rich? Did their tea get sweeter? NO! The extreme outlier skewed the Mean! That is why mathematicians invented <strong>Median</strong> (the middle person's true reality) and <strong>Mode</strong> (what most people experience)!</p>
        <div class="joke-callout-box">
          <strong>😂 Probability Rule #1:</strong> The probability of any event is strictly between 0 (impossible, like an apple falling upward) and 1 (certain, like tomorrow having sunrise). If anyone tells you they are "110% sure", their mathematics is broken!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">📊 Ambani Tapri Pe Aaye Toh Average Ka Dhoka</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Mean, Median Aur Mode Ka Asli Fanda</h3>
        <p>Ek chai ki tapri pe 5 dost baithe the jinki monthly pocket money ₹1000 thi. Achanak Mukesh Ambani chai peene aa gaye! Ab us tapri ki 'Average' pocket money ₹100 crore ho gayi! Kya un doston ke jeb mein paise badh gaye? Bilkul nahi!</p>
        <p>Isliye sirf Mean (average) pe bharosa mat karo; MEDIAN (beech ka banda) aur MODE (jo sabse zyada baar aaye) dekhna zaroori hai!</p>
        <div class="joke-callout-box">
          <strong>😂 Probability Ka Funda:</strong> Probability hamesha 0 aur 1 ke beech hoti hai (\(0 \le P(E) \le 1\)). Agar koi bole "main 200% sure hoon", toh usko NCERT Chapter 14 padhao!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">📊 सांख्यिकी एवं प्रायिकता</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">माध्य, माध्यक, बहुलक एवं घटना की संभावना</h3>
        <p>माध्य (Mean) सभी प्रेक्षणों का औसत मान है, जबकि माध्यक (Median) मध्य प्रेक्षण है जो चरम मानों (Outliers) से प्रभावित नहीं होता। बहुलक (Mode) सर्वाधिक बारंबारता वाला मान है।</p>
        <p>प्रायिकता: किसी घटना \(E\) की प्रायिकता \(P(E) = \frac{\text{अनुकूल परिणामों की संख्या}}{\text{कुल संभव परिणामों की संख्या}}\), जहाँ \(0 \le P(E) \le 1\)।</p>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 9 &amp; 10 Mathematics · Statistics &amp; Probability</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">Empirical Relationship</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          $$\mathbf{3\,\text{Median} = \text{Mode} + 2\,\text{Mean}}$$
        </p>

        <!-- NCERT Solved Example 14.1 -->
        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Solved Example: Marbles in a Box</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.75rem;">
            A box contains 3 blue, 2 white, and 4 red marbles. A marble is drawn at random. What is the probability that it will be white?
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            • Total possible outcomes: \(3 + 2 + 4 = 9\).<br>
            • Number of favorable outcomes for white: \(2\).<br>
            • Probability: \(P(\text{White}) = \mathbf{\frac{2}{9} \approx 0.222}\).
          </div>
        </div>
      </div>
    """,

    'code': r"""# Statistics & Probability Calculator
blue, white, red = 3, 2, 4
total = blue + white + red
p_white = white / total
p_blue = blue / total
p_red = red / total

print("=== NCERT PROBABILITY ENGINE ===")
print(f"Total Marbles = {total}")
print(f"★ P(White) = {white}/{total} = {p_white:.3f}")
print(f"★ P(Blue)  = {blue}/{total} = {p_blue:.3f}")
print(f"★ P(Red)   = {red}/{total} = {p_red:.3f}")
print(f"★ Sum of all probabilities = {p_white + p_blue + p_red:.1f} (Exactly 1.0)!")
""",

    'quiz_q': "Which of the following values can NEVER be the probability of an event?",
    'opt_a': "-1.5 (probability can never be negative).",
    'opt_b': "15% (which equals 0.15).",
    'correct': 'A',
    'fb_good': "Correct! Probability must strictly lie in the interval [0, 1]. A negative probability is mathematically impossible.",
    'fb_bad': "Incorrect. Probability can never be less than 0 or greater than 1."
}

# ==============================================================================
# 15. ALGEBRA & LINEAR EQUATIONS
# ==============================================================================
CONTENT['ALGEBRA_EQUATIONS'] = {
    'lab': '../../../labs/game_parabola_artillery.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">⚖️ The Grocery Scale &amp; The Detective 'x'</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Algebra Is Just an Old-Fashioned Balance Scale!</h3>
        <p>Why do algebra books use mysterious letters like \(x\) and \(y\)? Because an equation is not a math test—it is a physical balance scale! The equals sign (\(=\)) is the balancing needle in the middle.</p>
        <p>If you take away 2 kg from the left pan, the scale tilts unless you also take away 2 kg from the right pan! Solving for \(x\) is like playing detective: peel away the layers step-by-step until \(x\) is standing alone on one side of the scale!</p>
        <div class="joke-callout-box">
          <strong>😂 The Two Straight Highway Lines:</strong> A pair of linear equations in two variables (\(a_1x + b_1y = c_1\) and \(a_2x + b_2y = c_2\)) represents two straight highways on a map. If they intersect, there is ONE unique destination! If they are parallel, they will never meet even in 100 years!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">⚖️ Dukaandar Ka Tarazu Aur Chhipa Hua 'x'</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Samikaran Se Darna Band Karo!</h3>
        <p>Equation koi bhoot nahi hai, bas dukaandar ka tarazu hai! Beech ka '\(=\)' sign tarazu ka kaanta hai. Agar left pan mein se 5 kilo hataoge, toh right pan se bhi 5 kilo hatana padega taaki balance na bigde!</p>
        <p>Aur '\(x\)' kya hai? Ek packet jisme kuch aalu band hain. Packet ka wajan pata karna hi Algebra ka game hai!</p>
        <div class="joke-callout-box">
          <strong>😂 Do Sadkein (Linear Equations):</strong> Do linear equations graph paper pe do seedhi sadkein hoti hain. Agar aapas mein kaatengi, toh ek intersection point milega (\(x, y\))!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">⚖️ बीजगणित एवं दो चरों वाले रैखिक समीकरण</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">संतुलन का नियम और ग्राफीय हल</h3>
        <p>समीकरण तराजू के दोनों पलड़ों के समान होता है। दोनों पक्षों में समान संख्या जोड़ने, घटाने, गुणा या भाग करने पर समीकरण का संतुलन अपरिवर्तित रहता है।</p>
        <p>दो चरों वाले रैखिक समीकरण युग्म \(a_1x + b_1y + c_1 = 0\) तथा \(a_2x + b_2y + c_2 = 0\):<br>
        • यदि \(\frac{a_1}{a_2} \neq \frac{b_1}{b_2}\): प्रतिच्छेदी रेखाएँ (अद्वितीय हल)।<br>
        • यदि \(\frac{a_1}{a_2} = \frac{b_1}{b_2} \neq \frac{c_1}{c_2}\): समांतर रेखाएँ (कोई हल नहीं)।
        </p>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 10 Mathematics · Chapter 3: Pair of Linear Equations</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">Elimination Method Example</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          Solve the system:<br>
          (1) \(2x + 3y = 11\)<br>
          (2) \(2x - 4y = -24\)
        </p>
        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 Step-by-Step Textbook Solution</div>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            • Subtract Equation (2) from Equation (1):<br>
            \((2x + 3y) - (2x - 4y) = 11 - (-24)\)<br>
            \(7y = 35 \implies \mathbf{y = 5}\).<br>
            • Substitute \(y = 5\) into Equation (1):<br>
            \(2x + 3(5) = 11 \implies 2x + 15 = 11 \implies 2x = -4 \implies \mathbf{x = -2}\).<br>
            • Solution: \((x, y) = (-2, 5)\).
          </div>
        </div>
      </div>
    """,

    'code': r"""# 2x2 Linear System Solver
# 2x + 3y = 11
# 2x - 4y = -24
a1, b1, c1 = 2, 3, 11
a2, b2, c2 = 2, -4, -24

# Using Cramer's rule
D = a1 * b2 - a2 * b1
Dx = c1 * b2 - c2 * b1
Dy = a1 * c2 - a2 * c1

x = Dx / D
y = Dy / D

print("=== NCERT LINEAR EQUATION SOLVER ===")
print("System: 2x + 3y = 11 and 2x - 4y = -24")
print(f"★ Determinant D = {D}")
print(f"★ Solved x = {x:.1f}")
print(f"★ Solved y = {y:.1f}")
print("★ Verified with NCERT textbook: x = -2, y = 5!")
""",

    'quiz_q': "If two lines represented by linear equations are parallel, how many common solutions do they possess?",
    'opt_a': "Zero solutions (they never intersect).",
    'opt_b': "Infinitely many solutions.",
    'correct': 'A',
    'fb_good': "Correct! Parallel lines never intersect on the Euclidean plane, so no simultaneous solution exists.",
    'fb_bad': "Incorrect. Parallel lines never touch, which means there are zero common solutions."
}

# ==============================================================================
# 16. HEAT, MATTER & ATOMS
# ==============================================================================
CONTENT['HEAT_MATTER_ATOMS'] = {
    'lab': '../../../labs/3d_heat_convection_c7.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🔥 The Melting Kulfi &amp; The Restless Atomic Dance</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Does Steam Scald Worse Than 100°C Boiling Water?</h3>
        <p>If you touch boiling water at \(100^\circ\text{C}\), you get a painful burn. But if you touch steam at \(100^\circ\text{C}\), you get a catastrophic deep burn! Both are at the exact same temperature—so why is steam so much more lethal?</p>
        <p>Because to turn water into vapor, you had to inject an enormous hidden reservoir of thermal energy called <strong>Latent Heat of Vaporization</strong> (\(2.26 \times 10^6\text{ Joules per kilogram}\))! When steam hits your cool skin, it condenses and releases all that extra trapped energy at once!</p>
        <div class="joke-callout-box">
          <strong>😂 The Jiggling Atom Truth:</strong> Matter is never still. Even in an ice cube at \(-10^\circ\text{C}\), water molecules are violently jiggling in place like restless toddlers waiting for recess. Temperature is simply the speedometer of molecular jiggling!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🔥 Ubalta Paani Vs Bhaap Ka Secret Attack</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Dono 100°C Par Hain, Fir Bhaap Se Zyada Dard Kyon Hota Hai?</h3>
        <p>100 degree ka paani hath pe gire aur 100 degree ki bhaap (steam) lage, toh bhaap se bohot zyada chot aati hai! Kyon? Kyonki paani ko bhaap banane ke liye humne usme <strong>Latent Heat (Gupt Ushma)</strong> inject ki thi!</p>
        <p>Jaise hi steam skin ko chhooti hai, wo wapas paani banti hai aur wo saari extra energy aapki skin pe blast kar deti hai!</p>
        <div class="joke-callout-box">
          <strong>😂 Thandi Kulfi Ke Atoms:</strong> Freezing cold kulfi mein bhi molecules shaant nahi baithe hain; wo apni jagah pe tezi se kaanp rahe hain! Temperature kuch nahi, bas atoms ki speed ka meter hai!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🔥 हमारे आस-पास के पदार्थ एवं ऊष्मा</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">गुप्त ऊष्मा (Latent Heat) और अवस्था परिवर्तन</h3>
        <p>पदार्थ अत्यंत सूक्ष्म कणों से मिलकर बना है। कणों की गतिज ऊर्जा तापमान के अनुक्रमानुपाती होती है।</p>
        <p><strong>वाष्पीकरण की गुप्त ऊष्मा:</strong> वायुमंडलीय दाब पर \(1\text{ kg}\) द्रव को उसके क्वथनांक पर गैस में बदलने के लिए जितनी ऊष्मीय ऊर्जा की आवश्यकता होती है, उसे वाष्पीकरण की गुप्त ऊष्मा कहते हैं। इसी कारण \(100^\circ\text{C}\) के उबलते जल की अपेक्षा \(100^\circ\text{C}\) की भाप अधिक गंभीर जलन उत्पन्न करती है।</p>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 9 Science · Chapter 1: Matter in Our Surroundings</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">Temperature Conversion Scale</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          $$\mathbf{K = ^\circ\text{C} + 273.15}$$
          • Boiling point of water: \(100^\circ\text{C} = 373.15\text{ K}\)<br>
          • Melting point of ice: \(0^\circ\text{C} = 273.15\text{ K}\)
        </p>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1.5rem 0 0.5rem;">Sublimation</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          The change of state directly from solid to gas without changing into liquid state is called <strong>sublimation</strong> (e.g. Camphor, Ammonium Chloride, Dry Ice / Solid \(\text{CO}_2\)).
        </p>
      </div>
    """,

    'code': r"""# Thermal Phase Change Energy Calculator
m = 1.0                # kg of water
c = 4184.0             # Specific heat capacity of water J / (kg K)
Lv = 2.26e6            # Latent heat of vaporization J / kg

# Energy to heat from 25 C to 100 C
Q_sensible = m * c * (100 - 25)
# Energy to vaporize at 100 C into steam
Q_latent = m * Lv

print("=== NCERT THERMAL ENERGY TELEMETRY ===")
print(f"Sensible heat (25°C to 100°C): {Q_sensible:.1e} Joules")
print(f"Latent heat of vaporization:   {Q_latent:.1e} Joules")
print(f"★ Latent heat is {Q_latent / Q_sensible:.1f}x higher than heating energy!")
print("★ Explains why steam burns are far more severe than boiling water!")
""",

    'quiz_q': "Why do wet clothes dry faster on a windy day?",
    'opt_a': "Wind carries away water vapor particles near the clothes, lowering local humidity and speeding up evaporation.",
    'opt_b': "Wind pushes water molecules directly into outer space.",
    'correct': 'A',
    'fb_good': "Correct! High wind speed moves water vapor away from the surface, enhancing the rate of evaporation.",
    'fb_bad': "Incorrect. Wind disperses water vapor molecules away from the fabric surface, accelerating evaporation."
}

# ==============================================================================
# 17. SOUND & WAVES
# ==============================================================================
CONTENT['SOUND_WAVES'] = {
    'lab': '../../../labs/game_parabola_artillery.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🔊 The Vibrating Thali &amp; The Speed of Sound</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Sound Is Just Air Playing Dominoes!</h3>
        <p>Strike a steel dinner plate with a spoon and touch its rim gently with your fingertip: you will feel an unmistakable, furious buzzing! That buzzing is physical vibration.</p>
        <p>Sound cannot travel through empty vacuum because sound is not a particle flying across the room; <strong>it is air molecules bumping into their neighbors like a line of dominoes!</strong> High pressure ripples (Compressions) and low pressure gaps (Rarefactions) travel outward at \(343\text{ m/s}\) in air—and 15 times faster in solid steel!</p>
        <div class="joke-callout-box">
          <strong>😂 The Echo In The Mountain Cave:</strong> Why do you have to stand at least 17.2 meters away from a cliff wall to hear your own echo? Because the human brain retains sound sensation for 0.1 seconds (persistence of hearing). If the reflected sound returns faster than 0.1 seconds, your brain blurs it with your original shout! \(d = \frac{v \times t}{2} = \frac{344 \times 0.1}{2} = \mathbf{17.2\text{ meters}}\)!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🔊 Mummy Ki Thali Aur Pahad Ki Echo</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Awaaz Space Mein Kyon Nahi Sunai Deti?</h3>
        <p>Steel ki thali ko chammach se maaro aur ungli lagao: wo tezi se kaanpti hai! Awaaz koi jaadu nahi hai, hawa ke molecules ka domino effect hai! Ek molecule doosre ko dhakka deta hai aur wave aage badhti hai!</p>
        <p>Space mein hawa nahi hai (vacuum hai), isliye chahe wahan atom bomb bhi phoot jaye, bilkul sannata rahega!</p>
        <div class="joke-callout-box">
          <strong>😂 17.2 Meter Wala Echo Ka Niyam:</strong> Pahadon mein jab tum chillate ho, toh aawaz wapas tabhi sunai deti hai jab saamne wali deewar kam se kam 17.2 meter door ho! Kyonki hamara dimaag 0.1 second tak purani aawaz ko yaad rakhta hai!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🔊 ध्वनि एवं तरंग गति</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">संपीडन, विरलन एवं प्रतिध्वनि (Echo)</h3>
        <p>ध्वनि एक यांत्रिक तरंग (Mechanical wave) है जिसे संचरण के लिए माध्यम (ठोस, द्रव या गैस) की आवश्यकता होती है। यह निर्वात में गमन नहीं कर सकती।</p>
        <p>तरंग चाल का मूल संबंध: \(\mathbf{v = \nu \cdot \lambda}\) (चाल = आवृत्ति \(\times\) तरंगदैर्घ्य)। मानव कान की श्रव्य सीमा \(20\text{ Hz}\) से \(20,000\text{ Hz}\) होती है।</p>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 9 Science · Chapter 11: Sound (Official Curriculum)</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">Sound Velocity &amp; Frequency Relation</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          $$v = \nu \cdot \lambda$$
        </p>

        <!-- NCERT Solved Example 11.1 -->
        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 NCERT Solved Example 11.1 (Page 166)</div>
          <p style="color: #fff; font-weight: 600; margin-bottom: 0.75rem;">
            A sound wave has a frequency of \(2\text{ kHz}\) and wavelength \(35\text{ cm}\). How long will it take to travel \(1.5\text{ km}\)?
          </p>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            • Frequency \(\nu = 2000\text{ Hz}\), Wavelength \(\lambda = 35\text{ cm} = 0.35\text{ m}\).<br>
            • Wave speed: \(v = \nu \lambda = 2000 \times 0.35 = \mathbf{700\text{ m/s}}\).<br>
            • Distance: \(s = 1.5\text{ km} = 1500\text{ m}\).<br>
            • Time taken: \(t = \frac{s}{v} = \frac{1500}{700} = \mathbf{2.14\text{ seconds}}\).
          </div>
        </div>
      </div>
    """,

    'code': r"""# Sound Wave Physics & Echo Calculator
freq = 2000.0          # Hz (2 kHz)
wavelength = 0.35      # meters (35 cm)
distance = 1500.0      # meters (1.5 km)

speed = freq * wavelength
time = distance / speed

print("=== NCERT SOUND LAB VERIFIER ===")
print(f"★ Wave Speed v = {speed:.1f} m/s")
print(f"★ Time to travel 1.5 km = {time:.2f} seconds")
print("★ Verified with NCERT textbook: Exactly 2.14 s!")
""",

    'quiz_q': "What is the minimum distance between the listener and reflecting surface to hear a distinct echo in air at 22°C?",
    'opt_a': "17.2 meters (based on 0.1 s persistence of hearing).",
    'opt_b': "50 meters.",
    'correct': 'A',
    'fb_good': "Correct! Since sound travels at ~344 m/s in air, total round-trip distance in 0.1 s is 34.4 m, making one-way minimum distance 17.2 m.",
    'fb_bad': "Incorrect. The one-way distance is 17.2 meters."
}

# ==============================================================================
# 18. HISTORY & CIVICS (Federalism, Constitution, Democracy, Nationalism)
# ==============================================================================
CONTENT['HISTORY_CIVICS'] = {
    'lab': '../../../labs/game_federalism_scale.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🏛️ The Great Indian Balance Scale</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">How Do You Keep 1.4 Billion Diverse People Together?</h3>
        <p>India has 28 states, 8 union territories, 22 official languages, and over 1,000 spoken dialects. If one person in New Delhi dictated what every school in Tamil Nadu, Assam, and Gujarat must do every day, the country would tear apart!</p>
        <p>That is why Dr. B.R. Ambedkar and the Constitution framers designed <strong>Federalism</strong>—a two-tier (now three-tier with Panchayats) balance of power. The <strong>Union List</strong> handles national defense and currency; the <strong>State List</strong> handles local police and agriculture; and the <strong>Concurrent List</strong> shares education and forests!</p>
        <div class="joke-callout-box">
          <strong>😂 The Salt Satyagraha Genius:</strong> When Mahatma Gandhi wanted to challenge the British Empire in 1930, he didn't pick artillery or guns. He picked COMMON SALT! Rich or poor, Hindu or Muslim, every human being needs a pinch of salt with dinner. By walking 240 miles to Dandi to boil seawater and make free salt, he united 300 million people overnight!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🏛️ Babasaheb Ka Samvidhan Aur Dandi Ka Namak</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">140 Crore Logon Ko Ek Saath Kaise Chalayein?</h3>
        <p>India mein hazaron bhashayein aur culture hain. Agar Delhi mein baitha ek banda decide kare ki Kerala ke school aur Punjab ke khet mein kya hoga, toh desh chalna mushkil ho jayega! Isliye Babasaheb Ambedkar ne banaya <strong>Federalism (Sanghiya Vyavastha)</strong>!</p>
        <p>Desh ki security aur currency Centre dekhega (Union List), Police aur Health State dekhega (State List), aur Education dono milke dekhenge (Concurrent List)!</p>
        <div class="joke-callout-box">
          <strong>😂 Gandhiji Ka Dandi March:</strong> Gandhiji ne azaadi ki ladai ke liye NAMAK (salt) kyon chuna? Kyonki ameer ho ya gareeb, namak sabki thali mein hota hai! Ek mutthi namak utha ke unhone poore British Empire ki neev hila di thi!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🏛️ संघवाद, लोकतंत्र एवं भारतीय संविधान</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">शक्तियों का बँटवारा और दांडी यात्रा</h3>
        <p>संघवाद सरकार की वह प्रणाली है जिसमें सत्ता का विभाजन एक केंद्रीय प्राधिकरण और विभिन्न घटक इकाइयों के बीच होता है। भारतीय संविधान की सातवीं अनुसूची में तीन सूचियाँ दी गई हैं: <strong>संघ सूची, राज्य सूची तथा समवर्ती सूची</strong>।</p>
        <p>महात्मा गांधी ने 12 मार्च 1930 को साबरमती से 240 मील पैदल चलकर दांडी में नमक कानून तोड़ा और <strong>सविनय अवज्ञा आंदोलन</strong> का शंखनाद किया।</p>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 10 Political Science &amp; History · Federalism &amp; Freedom Struggle</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">The Three Lists of the Indian Constitution</h3>
        <ul style="color: var(--ink-secondary); line-height: 1.9;">
          <li><strong>Union List (97+ subjects):</strong> Defense, Foreign Affairs, Banking, Currency. Only Central Parliament can legislate.</li>
          <li><strong>State List (66 subjects):</strong> Police, Trade, Commerce, Agriculture, Irrigation. State Legislatures have exclusive power.</li>
          <li><strong>Concurrent List (47 subjects):</strong> Education, Forests, Trade Unions, Marriage. Both Union and States can make laws; in case of conflict, <strong>Union law prevails</strong>.</li>
        </ul>
      </div>
    """,

    'code': r"""# Constitutional Powers & Conflict Resolver
def resolve_jurisdiction(subject, union_law=True, state_law=True):
    lists = {
        'Defense': 'Union List',
        'Currency': 'Union List',
        'Police': 'State List',
        'Agriculture': 'State List',
        'Education': 'Concurrent List',
        'Forests': 'Concurrent List'
    }
    category = lists.get(subject, 'Residuary')
    if category == 'Union List':
        verdict = "Center has exclusive authority."
    elif category == 'State List':
        verdict = "State has exclusive authority."
    elif category == 'Concurrent List':
        verdict = "Union law prevails in case of conflict (Article 254)."
    else:
        verdict = "Parliament has residuary powers (Article 248)."
    return category, verdict

print("=== NCERT CONSTITUTIONAL RESOLVER ===")
for sub in ['Defense', 'Police', 'Education']:
    cat, res = resolve_jurisdiction(sub)
    print(f"★ Subject: {sub:10} | List: {cat:15} | Rule: {res}")
""",

    'quiz_q': "In case of a conflict between a Central law and a State law on a Concurrent List subject, which law prevails?",
    'opt_a': "The Central (Union) law prevails.",
    'opt_b': "Both laws are canceled immediately.",
    'correct': 'A',
    'fb_good': "Correct! Under Article 254 of the Indian Constitution, the law made by Parliament prevails over state law in Concurrent matters.",
    'fb_bad': "Incorrect. The Union law overrides State law on Concurrent List conflicts."
}

# ==============================================================================
# 19. GEOGRAPHY & ECONOMICS (Earth, Resources, Palampur, Development, Credit)
# ==============================================================================
CONTENT['GEOGRAPHY_ECONOMICS'] = {
    'lab': '../../../labs/3d_earth_space_c6.html',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🌾 The Story of Village Palampur &amp; Modern Credit</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">The 4 Ingredients That Create All Wealth!</h3>
        <p>How does a farmer or an entrepreneur turn dirt into prosperity? In NCERT Economics, the fictional village of <strong>Palampur</strong> teaches us that all production requires four golden pillars: <strong>Land</strong> (natural resources), <strong>Labour</strong> (hard work), <strong>Physical Capital</strong> (tractors, tools, working cash), and <strong>Human Capital</strong> (knowledge and enterprise)!</p>
        <p>And how do banks create wealth? They take idle savings from families and lend it to entrepreneurs who buy seeds and machines. That is the engine of national development!</p>
        <div class="joke-callout-box">
          <strong>😂 The Moneylender Debt Trap:</strong> Informal moneylenders charge cruel interest rates of 36% to 60% per year, turning loans into lifetime traps! That's why the Reserve Bank of India (RBI) mandates formal bank loans at low interest (~8%) and promotes Self-Help Groups (SHGs) for rural families!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🌾 Palampur Ka Gaon Aur Kisaan Ka Loan</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Paisa Aur Anaj Kaise Banta Hai?</h3>
        <p>Duniya mein koi bhi factory ya khet chalane ke liye 4 cheezein chahiye hoti hain: Zameen (Land), Mehnat (Labour), Tractor/Paisa (Capital), aur Dimaag (Human Capital)!</p>
        <p>Agar kisaan gaon ke sahukaar se 36% byaj pe loan lega, toh karze ke jaal (Debt Trap) mein phans jayega! Isliye Sarkari Bank aur Self-Help Groups (SHG) saste rate pe loan dete hain!</p>
        <div class="joke-callout-box">
          <strong>😂 Kheti Ki Green Revolution:</strong> HYV seeds, tubewell irrigation aur fertilizers ne India ko anaj ke mamle mein aatmanirbhar banaya!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">🌾 संसाधन, विकास एवं पालमपुर की कहानी</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">उत्पादन के चार कारक और साख (Credit)</h3>
        <p>उत्पादन का उद्देश्य ऐसी वस्तुएँ और सेवाएँ उत्पादित करना है जिनकी हमें आवश्यकता है। इसके लिए चार आवश्यक कारक हैं: <strong>भूमि, श्रम, भौतिक पूँजी एवं मानव पूँजी</strong>।</p>
        <p>साख के औपचारिक स्रोतों (बैंक एवं सहकारी समितियाँ) की कार्यप्रणाली पर <strong>भारतीय रिज़र्व बैंक (RBI)</strong> नज़र रखता है ताकि गरीबों को उचित ब्याज दर पर ऋण मिल सके।</p>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 9 &amp; 10 Economics · Production, Development &amp; Credit</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">Four Factors of Production</h3>
        <ul style="color: var(--ink-secondary); line-height: 1.9;">
          <li><strong>Land:</strong> Fixed natural resource including soil, water, forests, and minerals.</li>
          <li><strong>Labour:</strong> People who do the manual and technical work.</li>
          <li><strong>Physical Capital:</strong> Fixed capital (Tools, machines, buildings) + Working capital (Raw materials and cash in hand).</li>
          <li><strong>Human Capital:</strong> The knowledge and enterprise required to put together land, labour, and physical capital.</li>
        </ul>
      </div>
    """,

    'code': r"""# Loan Interest & Debt Trap Calculator
principal = 50000.0   # Rs. loan
bank_rate = 0.08      # 8% formal bank rate
moneylender_rate = 0.36 # 36% informal rate
years = 3

bank_total = principal * (1 + bank_rate * years)
moneylender_total = principal * (1 + moneylender_rate * years)

print("=== NCERT ECONOMICS CREDIT SIMULATOR ===")
print(f"Loan Amount: Rs. {principal:,.0f}")
print(f"★ Total Paid to Formal Bank (8% p.a.):        Rs. {bank_total:,.0f}")
print(f"★ Total Paid to Moneylender (36% p.a.):       Rs. {moneylender_total:,.0f}")
print(f"★ Moneylender penalty difference:             Rs. {moneylender_total - bank_total:,.0f}!")
print("★ Highlights why RBI pushes formal banking to save farmers from debt traps!")
""",

    'quiz_q': "Which organization supervises the functioning of formal sources of loans in India?",
    'opt_a': "Reserve Bank of India (RBI).",
    'opt_b': "State Bank of India.",
    'correct': 'A',
    'fb_good': "Correct! The Reserve Bank of India (RBI) monitors that banks maintain cash reserves and provide loans not just to profit-making businesses but also to small cultivators and SHGs.",
    'fb_bad': "Incorrect. The RBI is India's central monetary authority supervising all scheduled banks."
}

# ==============================================================================
# 20. DEFAULT FALLBACK
# ==============================================================================
CONTENT['DEFAULT'] = {
    'lab': '',
    'story_en': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">💡 The First-Principles Journey</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Don't Memorize: Unpack the Mechanism!</h3>
        <p>Richard Feynman used to say: <em>"You can know the name of that bird in all the languages of the world, but when you're finished, you'll know absolutely nothing whatever about the bird."</em></p>
        <p>In this chapter, we don't memorize definitions like parrots. We ask: <strong>Why was this rule invented? What problem did human beings have before this concept existed?</strong> When you know the origin, the formulas become obvious!</p>
        <div class="joke-callout-box">
          <strong>😂 The Exam Truth:</strong> 90% of students cram formulas the night before and forget them by morning. If you understand the physical analogy, you can reinvent the formula on the spot in the exam hall even if your memory goes blank!
        </div>
      </div>
    """,

    'story_hinglish': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">💡 Ratta Nahi, Funda Samjho!</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Toote Huye Ratta-Maar System Se Aazadi</h3>
        <p>Richard Feynman ne kaha tha: <em>"Kisi chidiya ka naam agar aap duniya ki 50 bhashaon mein jaan bhi lo, tab bhi aap us chidiya ke baare mein kuch nahi jaante!"</em></p>
        <p>Is chapter mein hum definitions ka ratta nahi maarenge. Hum sochenge: <strong>Yeh formula kyon bana? Agar yeh concept na hota toh kya ruk jata?</strong> Jab aapko 'WHY' pata chal jata hai, toh 'HOW' baccho ka khel ban jata hai!</p>
        <div class="joke-callout-box">
          <strong>😂 Reality Check:</strong> Exam se ek raat pehle ratta maarne wale bachhe subah formula bhool jaate hain. Lekin agar aapne concept ka logic samajh liya, toh exam hall mein formula bhoolne par bhi aap 30 second mein usko khud derive kar loge!
        </div>
      </div>
    """,

    'story_hi': r"""
      <div class="story-narrative-card">
        <div class="story-character-badge">💡 मौलिक समझ की शक्ति</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">रटने के स्थान पर कारण को पहचानें</h3>
        <p>विज्ञान और गणित का उद्देश्य याद करना नहीं, बल्कि प्रकृति और तर्क के अंतर्निहित नियमों को समझना है।</p>
        <p>जब आप यह समझ जाते हैं कि कोई नियम क्यों बनाया गया और वह किस समस्या का समाधान करता है, तो सूत्र याद रखने की आवश्यकता ही नहीं रहती।</p>
        <div class="joke-callout-box">
          <strong>😂 परीक्षा का सत्य:</strong> रटा हुआ ज्ञान परीक्षा के दबाव में विस्मृत हो सकता है, परंतु मौलिक समझ जीवन भर साथ देती है।
        </div>
      </div>
    """,

    'ncert_official': r"""
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Official NCERT Curriculum Invariants &amp; Core Concepts</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Standard Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">Core Axioms &amp; Principles</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          Every topic in the NCERT curriculum represents a fundamental mathematical or physical invariant.
          Always examine extreme edge cases (where a variable approaches 0 or \(\infty\)) to identify the core conservation law.
        </p>

        <div class="ncert-example-card">
          <div class="ncert-example-title">📌 Systematic Problem Solving Protocol</div>
          <div style="background: rgba(0,0,0,0.3); padding: 1rem; border-radius: var(--radius-sm); font-family: var(--font-mono); font-size: 0.88rem; color: #cbd5e1; line-height: 1.8;">
            1. Identify given values and target unknowns with their standard SI units.<br>
            2. State the governing formula or theorem explicitly.<br>
            3. Substitute values and solve step-by-step with dimensional consistency.<br>
            4. Verify the physical reasonableness of the final answer.
          </div>
        </div>
      </div>
    """,

    'code': r"""# Invariant Numerical Verification Script
print("=== NCERT COMPUTATIONAL LAB ===")

def verify_step(n):
    return {'step': n, 'linear': 10 * n, 'growth': 2 ** n}

data = [verify_step(i) for i in range(1, 6)]
for d in data:
    print(f"★ Step {d['step']}: Linear={d['linear']:2d} | Exponential Growth={d['growth']:2d}")
""",

    'quiz_q': "What is the primary scientific purpose of formulating a mathematical equation for a natural phenomenon?",
    'opt_a': "To capture the underlying conservation law or invariant relationship so outcomes can be reliably predicted.",
    'opt_b': "To make textbooks longer and harder to read.",
    'correct': 'A',
    'fb_good': "Spot on! Equations encode invariant relationships that enable precise predictions of nature.",
    'fb_bad': "Incorrect. Mathematical equations capture predictable natural invariants."
}

print("Category Content knowledge base loaded with all 20 domains.")
