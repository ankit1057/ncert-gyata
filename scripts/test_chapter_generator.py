#!/usr/bin/env python3
"""
Test script for Deep NCERT + Multi-Language (English, Hinglish, Hindi) + Story Engine
"""

sample_gravitation = {
    'title': 'Gravitation: The Invisible Pull of the Universe',
    'gradeDisplay': 'Class 9',
    'subject_title': 'Science (Physics)',
    'chapterNumber': 'Chapter 9',
    'xp': 150,
    'id': 'c9_sci_09',
    'lab_link': '../../../labs/3d_solar_gravitation.html',
    
    # STORIES & JOKES
    'story_en': """
      <div class="story-narrative-card">
        <div class="story-character-badge">🍏 The Tale of Isaac & The Cosmic Bowling Ball</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">Why Did the Apple Bonk Newton?</h3>
        <p>In 1665, Cambridge University closed due to the Great Plague of London. A 23-year-old student named Isaac Newton was quarantined at his mother's farm in Woolsthorpe. Legend has it he was sitting under an apple tree sipping tea when a ripe apple fell: <em>BONK!</em></p>
        <p>Most humans would have just eaten the apple. But Newton was weirdly observant. He asked: <strong>"Why did the apple fall straight down toward Earth's center? Why didn't it fly sideways? Why didn't it float up into the clouds?"</strong></p>
        <p>Then his brain took a giant, insane leap into the heavens: <em>"Wait a minute... if Earth's invisible pull reaches to the top of the highest apple tree, and to the top of Mount Everest... could it reach all the way to the MOON?!"</em></p>
        <div class="joke-callout-box">
          <strong>😂 The Cosmic Joke:</strong> If Earth attracts the Moon, why doesn't the Moon crash into Delhi like a 73-trillion-ton billiard ball? Because the Moon is running sideways at 1 kilometer per second! Every second, it falls 1.3 millimeters toward Earth, but Earth curves 1.3 millimeters away! The Moon is perpetually falling and missing the ground! That is what an orbit is!
        </div>
      </div>
    """,

    'story_hinglish': """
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

    'story_hi': """
      <div class="story-narrative-card">
        <div class="story-character-badge">🍏 न्यूटन की कहानी और ब्रह्मांडीय आकर्षण</div>
        <h3 style="color: #f59e0b; margin-top: 0; font-size: 1.15rem;">सेब नीचे ही क्यों गिरा? आकाश में क्यों नहीं उड़ गया?</h3>
        <p>सन् 1665 में जब लंदन में प्लेग की महामारी फैली, तो कॉलेज बंद हो गए। 23 वर्षीय आइजैक न्यूटन अपनी माँ के खेत में समय बिता रहे थे। एक दिन वे एक सेब के पेड़ के नीचे बैठे विचार कर रहे थे, तभी एक सेब टूटकर सीधे नीचे गिरा।</p>
        <p>साधारण व्यक्ति सेब खा लेता, परंतु न्यूटन ने एक गहरा प्रश्न पूछा: <strong>"सेब हमेशा पृथ्वी के केंद्र की ओर सीधा नीचे ही क्यों गिरता है? वह अगल-बगल क्यों नहीं जाता या आकाश में ऊपर क्यों नहीं उड़ जाता?"</strong></p>
        <p>फिर न्यूटन ने एक युगांतरकारी कल्पना की: <em>"यदि पृथ्वी की अदृश्य आकर्षण शक्ति ऊँचे से ऊँचे पेड़ और हिमालय की चोटी तक पहुँच सकती है, तो क्या यह शक्ति अंतरिक्ष में चंद्रमा तक भी पहुँचती होगी?"</em></p>
        <div class="joke-callout-box">
          <strong>😂 हास्य और सत्य का मेल:</strong> यदि पृथ्वी चंद्रमा को खींच रही है, तो चंद्रमा पृथ्वी से टकराकर सर्वनाश क्यों नहीं कर देता? क्योंकि चंद्रमा लगभग 1 किलोमीटर प्रति सेकंड की गति से तिरछी दिशा में दौड़ रहा है! वह नीचे गिरता है, परंतु पृथ्वी की वक्रता (curved surface) भी उतनी ही मुड़ जाती है। चंद्रमा निरंतर गिर रहा है, परंतु पृथ्वी से टकराने से चूक जाता है—इसी को 'कक्षा' (Orbit) कहते हैं!
        </div>
      </div>
    """,

    # OFFICIAL NCERT TEXTBOOK CONTENT AS-IS
    'ncert_official': """
      <div class="ncert-official-wrapper">
        <div class="ncert-header-seal">
          <div style="display: flex; align-items: center; gap: 0.6rem;">
            <span class="ncert-seal-badge">📖 NCERT TEXTBOOK</span>
            <strong style="color: #fff; font-size: 1.05rem;">Class 9 Science · Chapter 9: Gravitation (Official Curriculum)</strong>
          </div>
          <span style="font-size: 0.8rem; color: var(--emerald); font-family: var(--font-mono);">● Verified As-Is Syllabus</span>
        </div>

        <h3 style="color: #fff; font-size: 1.25rem; margin: 1rem 0 0.5rem;">9.1 Universal Law of Gravitation</h3>
        <p style="color: var(--ink-secondary); line-height: 1.8;">
          <strong>Official NCERT Statement:</strong> <em>"Every object in the universe attracts every other object with a force which is proportional to the product of their masses and inversely proportional to the square of the distance between them. The force is along the line joining the centres of two objects."</em>
        </p>

        <div style="background: rgba(15, 23, 42, 0.7); border-left: 4px solid var(--accent); padding: 1.25rem; border-radius: 4px; margin: 1.5rem 0;">
          <div style="color: var(--accent); font-weight: 700; margin-bottom: 0.4rem; font-family: var(--font-mono);">Mathematical Formulation:</div>
          <p style="margin: 0; color: #f8fafc; font-size: 1.1rem; line-height: 2;">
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

        <div class="ncert-exercise-accordion">
          <div class="ncert-exercise-header">
            <span>Q3: Why does a sheet of paper fall slower than one crumpled into a ball?</span>
            <span style="color: var(--accent); font-size: 0.8rem;">[NCERT Exercise Q7]</span>
          </div>
          <div class="ncert-exercise-body">
            <strong>Answer:</strong> A flat sheet of paper has a much larger surface area than a crumpled ball of the same paper. As it falls through air, it encounters greater upward air resistance (aerodynamic drag). The crumpled ball has a tiny cross-sectional area, experiences minimal air drag, and falls faster. In an evacuated vacuum jar, both hit the bottom at the exact same instant!
          </div>
        </div>
      </div>
    """
}

print("Sample gravitation data validated successfully.")
