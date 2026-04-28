import json
import random

random.seed(42)

# --- 1. EXPANDED KNOWLEDGE BASE ---
knowledge_base = {
    "Academic": [
        ("Photosynthesis", "Plants using sunlight to create chemical energy."),
        ("Newton's 3rd Law", "For every action, there is an equal and opposite reaction."),
        ("DNA", "The molecule that carries genetic instructions for life."),
        ("Compound Interest", "Earning interest on both your initial money and the interest already added."),
        ("The Water Cycle", "Evaporation, condensation, and precipitation of water."),
        ("Gravity", "The force that attracts objects with mass toward each other."),
        ("Evolution", "Species change over generations through natural selection."),
        ("Osmosis", "Water moving through a membrane from low to high concentration."),
        ("Mitosis", "A cell dividing into two identical daughter cells."),
        ("The Pythagorean Theorem", "In a right triangle, a² + b² = c²."),
        ("Plate Tectonics", "Earth's crust is made of moving plates that cause earthquakes and volcanoes."),
        ("Electromagnetic Spectrum", "The range of all types of light from radio waves to gamma rays."),
        ("Supply and Demand", "Prices rise when demand exceeds supply and fall when supply exceeds demand."),
        ("The Carbon Cycle", "Carbon moves between atmosphere, plants, animals, and soil."),
        ("Refraction", "Light bending when it passes from one medium to another."),
        ("Probability", "The likelihood of an event occurring, expressed as a number between 0 and 1."),
        ("Respiration", "Cells breaking down glucose to release energy."),
        ("Magnetism", "A force produced by moving electric charges that attracts or repels."),
        ("Inflation", "The general rise in prices over time reducing purchasing power."),
        ("The Scientific Method", "Observe, hypothesize, experiment, analyze, and conclude."),
    ],
    "General/Pop Culture": [
        ("CGI", "Computer-generated imagery used in movies for visual effects."),
        ("Streaming Algorithms", "Code that decides which movie or song to recommend next."),
        ("Social Media Likes", "Digital signals of approval on a post."),
        ("Smartphones", "Portable computers that combine phones with internet and cameras."),
        ("Viral Content", "Media that spreads rapidly across the internet through sharing."),
        ("Podcasts", "Audio shows distributed online for on-demand listening."),
        ("Memes", "Ideas or images that spread and evolve through internet culture."),
        ("Influencers", "People who shape opinions and trends through social media."),
        ("Crowdfunding", "Raising money from a large number of people online."),
        ("Deepfakes", "AI-generated fake videos that look convincingly real."),
    ],
    "Technology": [
        ("Machine Learning", "Computers learning patterns from data without being explicitly programmed."),
        ("Cloud Computing", "Storing and processing data on remote servers over the internet."),
        ("Encryption", "Converting data into a coded format to prevent unauthorized access."),
        ("APIs", "Interfaces that allow different software applications to communicate."),
        ("Blockchain", "A decentralized ledger that records transactions across many computers."),
        ("Recursion", "A function that calls itself to solve smaller versions of a problem."),
        ("Binary Code", "Data represented using only 0s and 1s."),
        ("Bandwidth", "The maximum rate of data transfer across a network."),
        ("Caching", "Storing frequently used data temporarily for faster access."),
        ("Open Source", "Software whose source code is freely available for anyone to use or modify."),
    ],
    "History": [
        ("The Renaissance", "A cultural revival of art and science in 14th–17th century Europe."),
        ("The Industrial Revolution", "The shift from hand production to machine manufacturing in the 18th century."),
        ("World War II", "A global conflict from 1939–1945 involving most of the world's nations."),
        ("The Cold War", "A political and military tension between the US and USSR after WWII."),
        ("The French Revolution", "A period of radical political change in France from 1789 to 1799."),
        ("Colonialism", "When powerful nations took control of weaker territories for resources."),
        ("The Silk Road", "Ancient trade routes connecting East Asia to the Mediterranean."),
        ("The Moon Landing", "NASA's Apollo 11 mission landed humans on the Moon in 1969."),
        ("The Printing Press", "Gutenberg's invention that made mass production of books possible."),
        ("Democracy", "A system of government where citizens vote to elect their leaders."),
    ],
    "Science": [
        ("Black Holes", "Regions of space where gravity is so strong nothing can escape, not even light."),
        ("Quantum Mechanics", "Physics governing the behavior of particles at the atomic scale."),
        ("The Big Bang", "The theory that the universe began from an extremely hot, dense point."),
        ("CRISPR", "A gene-editing tool that can modify DNA sequences precisely."),
        ("Vaccines", "Substances that train the immune system to fight specific diseases."),
        ("Neurons", "Nerve cells that transmit electrical signals through the body."),
        ("Entropy", "The tendency of systems to move toward disorder over time."),
        ("Radioactivity", "The emission of energy from unstable atomic nuclei."),
        ("Ecosystems", "Communities of living organisms interacting with their environment."),
        ("Thermodynamics", "The study of heat, energy, and their transformations."),
    ],
    "Mathematics": [
        ("Prime Numbers", "Numbers greater than 1 that have no divisors other than 1 and themselves."),
        ("Calculus", "The mathematics of continuous change, involving derivatives and integrals."),
        ("Statistics", "Collecting, analyzing, and interpreting numerical data."),
        ("Algebra", "Using symbols and letters to represent numbers and solve equations."),
        ("Geometry", "The study of shapes, sizes, and properties of figures and spaces."),
        ("Fibonacci Sequence", "A series where each number is the sum of the two before it."),
        ("Pi", "The ratio of a circle's circumference to its diameter, approximately 3.14159."),
        ("Matrices", "Rectangular arrays of numbers used to represent and solve systems of equations."),
        ("Graph Theory", "The study of networks made of nodes connected by edges."),
        ("Logarithms", "The inverse of exponentiation, used to solve for exponents."),
    ],
}

# --- 2. EXPANDED LENSES ---
lenses = {
    "Gaming/RPG": {
        "logic": "Use terms like Mana, XP, NPCs, Servers, Power-ups, Quests, and Respawn.",
        "Photosynthesis": "Plants are solar-powered batteries recharging their Mana pools using sunlight.",
        "Newton's 3rd Law": "In a game physics engine, if you hit a wall, the wall hits your HP back with equal force.",
        "Compound Interest": "It's like a passive XP boost that stacks — the longer you play, the faster you level up.",
        "DNA": "Think of DNA as the character creation file — it defines every stat, skin, and ability you spawn with.",
        "Machine Learning": "The AI is grinding the same dungeon over and over until it memorizes every enemy pattern.",
        "Recursion": "Like a game loading a level inside a level inside a level — it keeps going until it hits the base case boss.",
        "Black Holes": "A zone with a gravity debuff so strong even light gets pulled in and can't respawn.",
        "Evolution": "Natural selection is just the game's difficulty filter — only the best-built characters survive each patch.",
        "Encryption": "Your data is locked behind a dungeon door that only the right key item can open.",
    },
    "Action Movies/Cinematic": {
        "logic": "Use terms like Special Effects, Protagonists, Plot Twists, Stunts, and Cinematography.",
        "Photosynthesis": "The sun is the Producer giving plants the budget to create their own energy scenes.",
        "Newton's 3rd Law": "Classic movie punch — the hero hits the villain, but the hero's fist feels the recoil.",
        "DNA": "The ultimate Script that tells every cell in your body exactly what role they are playing.",
        "The Big Bang": "The universe's origin story — the most explosive opening scene ever filmed.",
        "Black Holes": "The ultimate villain — a force so powerful it consumes everything, even the credits.",
        "Vaccines": "A training montage where your immune system learns the villain's moves before the real fight.",
        "The Cold War": "Two rival studios in a decades-long standoff, never releasing their biggest weapon.",
        "CGI": "The magic behind every impossible stunt — making the unreal look completely believable.",
        "Quantum Mechanics": "The plot twist genre of physics — particles exist in multiple states until the camera looks at them.",
    },
    "Sports/Competitive": {
        "logic": "Use terms like Coaching, Teams, Scoring, Playoffs, Defense, and Training.",
        "Photosynthesis": "The plant is a star athlete using sunlight as training fuel to dominate the big game.",
        "The Water Cycle": "A continuous relay race where the water bottle keeps changing hands but never leaves the track.",
        "Compound Interest": "A snowball effect — winning small early games gives you momentum to dominate the finals.",
        "Evolution": "Natural selection is the ultimate scouting process — only the strongest make the starting lineup.",
        "Supply and Demand": "Ticket prices spike when the finals sell out — classic supply and demand in the stadium.",
        "Statistics": "Every coach's best friend — the numbers that reveal which player is actually carrying the team.",
        "Gravity", "The force every high jumper is fighting against on every single attempt.",
        "Thermodynamics": "Your body is an engine — food is fuel, and the laws of energy determine your performance ceiling.",
        "Probability": "The analytics team calculating whether to go for it on fourth down.",
        "The Scientific Method": "Every great coach runs experiments — test a new play, analyze the result, adjust the strategy.",
    },
    "Music": {
        "logic": "Use terms like Rhythm, Harmony, Tempo, Beats, Chords, and Frequency.",
        "Electromagnetic Spectrum": "Like the full range of musical frequencies — from the deepest bass to the highest treble.",
        "Waves": "Sound is literally waves — vibrations traveling through air just like music from a speaker.",
        "Fibonacci Sequence": "Nature's rhythm — the same sequence that appears in musical scales and chord progressions.",
        "Entropy": "Every song eventually fades out — energy dissipates, and silence is the universe's default state.",
        "Neurons": "Your brain's electrical signals firing in sync, like a drummer keeping perfect time.",
        "Probability": "Improvised jazz — every note is a calculated risk based on what sounds likely to work.",
        "Resonance": "When two frequencies match perfectly, they amplify each other — like a crowd singing in unison.",
        "Binary Code": "Music reduced to its core — on or off, sound or silence, 1 or 0.",
        "Algorithms": "The playlist curator — analyzing your listening history to predict your next favorite track.",
        "Calculus": "The math of smooth transitions — how a melody curves and changes continuously over time.",
    },
    "Cooking/Food": {
        "logic": "Use terms like Ingredients, Recipes, Heat, Flavor, and Techniques.",
        "Chemistry": "Cooking is applied chemistry — heat triggers reactions that transform raw ingredients into new compounds.",
        "Osmosis": "Salting vegetables draws out water through osmosis — the same process that makes pickles.",
        "Thermodynamics": "Your oven is a thermodynamic system — managing heat transfer to cook food evenly.",
        "Fermentation": "Microbes consuming sugars and producing flavor — the science behind bread, cheese, and wine.",
        "Entropy": "A kitchen always gets messier while cooking — entropy in action.",
        "Acids and Bases": "Lemon juice is acidic, baking soda is basic — balancing them is the secret to great baking.",
        "Emulsification": "Mixing oil and water using an emulsifier like egg yolk — the science behind mayonnaise.",
        "Maillard Reaction", "The browning of food when heat causes amino acids and sugars to react — why toast tastes better.",
        "Density": "Oil floats on water because it's less dense — the same reason cream rises to the top of milk.",
        "Photosynthesis": "Every ingredient on your plate started as a plant converting sunlight into edible energy.",
    },
    "Fashion/Design": {
        "logic": "Use terms like Trends, Aesthetics, Texture, Color Theory, and Silhouette.",
        "Light and Color": "Color theory in fashion — complementary colors create contrast, analogous colors create harmony.",
        "Symmetry": "The foundation of classic design — balanced proportions create visual appeal.",
        "Fibonacci Sequence": "The golden ratio appears in the most aesthetically pleasing designs and proportions.",
        "Trends": "Fashion cycles follow supply and demand — scarcity drives desire, oversaturation kills it.",
        "Polymers": "Synthetic fabrics like nylon and polyester are polymers — long chains of repeating molecules.",
        "Refraction": "The shimmer of silk and satin is light refracting off tightly woven fibers.",
        "Branding", "A logo is a visual shorthand — encoding an entire identity into a single recognizable mark.",
        "Psychology of Color": "Red signals urgency, blue signals trust — designers use color to trigger emotions.",
        "Geometry": "Every pattern, cut, and silhouette is geometry — shapes defining how fabric moves on a body.",
        "Inflation": "Luxury brands raise prices to maintain exclusivity — scarcity is a design choice.",
    },
    "Space/Sci-Fi": {
        "logic": "Use terms like Warp Speed, Galaxies, Aliens, Orbit, and Light Years.",
        "Gravity": "The invisible force keeping planets in orbit and astronauts from floating into the void.",
        "Black Holes": "The universe's ultimate recycler — consuming matter and warping spacetime itself.",
        "The Big Bang": "The universe booting up from a single point — the original startup sequence.",
        "Quantum Mechanics": "The rules of the subatomic universe — stranger than any sci-fi writer could invent.",
        "Relativity": "Time moves slower near massive objects — a real phenomenon that GPS satellites must account for.",
        "Entropy": "The universe is slowly winding down — stars burning out, energy spreading thin across infinite space.",
        "Electromagnetic Spectrum": "The full range of cosmic signals — from radio waves carrying alien broadcasts to gamma rays from supernovas.",
        "Probability": "The Drake Equation — calculating the statistical likelihood that intelligent life exists elsewhere.",
        "Cryogenics": "Freezing biological matter to preserve it — the science behind sci-fi hibernation pods.",
        "Terraforming": "Applying planetary science to transform a hostile world into a habitable one.",
    },
    "Business/Entrepreneurship": {
        "logic": "Use terms like ROI, Startups, Pivoting, Scaling, and Market Fit.",
        "Compound Interest": "The engine of wealth — reinvesting returns to generate exponentially growing value.",
        "Supply and Demand": "The fundamental law every business operates within — find the gap and fill it.",
        "Evolution": "Startups that don't adapt to market changes go extinct — pivot or die.",
        "Blockchain": "A trustless ledger — removing the middleman from transactions and contracts.",
        "Machine Learning": "Automating pattern recognition at scale — the engine behind modern business intelligence.",
        "Inflation": "The silent tax on savings — why smart businesses invest rather than hold cash.",
        "Network Effects": "The more users a platform has, the more valuable it becomes — Metcalfe's Law in action.",
        "Probability": "Every business decision is a calculated bet — risk management is applied probability.",
        "Crowdfunding": "Validating market demand before building the product — the lean startup method.",
        "Open Source": "Giving away the product to build the ecosystem — the platform business model.",
    },
}

# --- 3. GENERATOR LOGIC ---
dataset = []
all_categories = list(knowledge_base.keys())
all_lenses = list(lenses.keys())

# Collect all topic-fact pairs
all_topics = []
for cat, pairs in knowledge_base.items():
    for topic, fact in pairs:
        all_topics.append((cat, topic, fact))

for _ in range(10000):
    cat, topic, boring_fact = random.choice(all_topics)
    lens_name = random.choice(all_lenses)
    mapping = lenses[lens_name]

    translation = mapping.get(
        topic,
        f"Using the lens of {lens_name} — {mapping['logic']} — we can understand '{topic}' as: {boring_fact} but applied to that world."
    )

    entry = {
        "Instruction": f"You are an educational translator. Explain the concept of '{topic}' using the vocabulary and logic of '{lens_name}'.",
        "Input": boring_fact,
        "Output": f"{translation}\n\nRemember: Connecting '{topic}' to '{lens_name}' helps you visualize the logic better! (Disclaimer: Always verify core facts.)",
        "Metadata": {
            "Original_Category": cat,
            "Target_Interest": lens_name,
            "Complexity": random.choice(["Easy", "Medium", "Hard"])
        }
    }
    dataset.append(entry)

# --- 4. SAVE FILES ---
# Standard JSON
with open('universal_translator_prototype.json', 'w') as f:
    json.dump(dataset, f, indent=2)

# OpenAI fine-tune format (JSONL)
with open('finetune_openai.jsonl', 'w') as f:
    for entry in dataset:
        line = {
            "messages": [
                {"role": "system",    "content": "You are Zoorya, an educational AI that explains concepts through engaging real-world lenses."},
                {"role": "user",      "content": f"{entry['Instruction']}\n\n{entry['Input']}"},
                {"role": "assistant", "content": entry["Output"]}
            ]
        }
        f.write(json.dumps(line) + "\n")

print(f"✅ Success! Generated {len(dataset):,} pairs across {len(all_lenses)} lenses and {len(all_topics)} topics.")
print(f"📄 Saved: universal_translator_prototype.json")
print(f"🤖 Saved: finetune_openai.jsonl  ← use this to fine-tune on OpenAI")
