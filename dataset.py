import csv
import random

# The Master Taxonomy (Broad Field -> Narrow Fields -> Specific Sub-topics)
taxonomy = {
    "Natural Sciences & Mathematics": {
        "Mathematics": ["Topology", "Number Theory", "Stochastic Processes", "Differential Equations", "Set Theory"],
        "Physics": ["Condensed Matter", "Thermodynamics", "Particle Physics", "Optics", "Astrophysics"],
        "Chemistry": ["Polymer Science", "Inorganic Chemistry", "Neurochemistry", "Physical Chemistry"],
        "Biological Sciences": ["Genetics", "Ecology", "Microbiology", "Mycology", "Marine Biology"]
    },
    "Engineering & ICT": {
        "Computer Science": ["Distributed Systems", "Cryptography", "Machine Learning", "Human-Computer Interaction"],
        "Engineering": ["Mechatronics", "Aerospace Engineering", "Civil Infrastructure", "Bioengineering"],
        "Information Tech": ["Cloud Architecture", "Database Normalization", "Network Topology"]
    },
    "Arts & Humanities": {
        "Philosophy": ["Epistemology", "Phenomenology", "Virtue Ethics", "Formal Logic"],
        "History": ["Byzantine Empire", "The Cold War", "Meiji Restoration", "Ancient Civilizations"],
        "Linguistics": ["Morphology", "Phonetics", "Semantics", "Computational Linguistics"],
        "Arts": ["Renaissance Art", "Music Theory", "Avant-Garde Cinema", "Theatrical Directing"]
    },
    "Social Sciences & Law": {
        "Economics": ["Econometrics", "Game Theory", "Behavioral Economics", "Monetary Policy"],
        "Law": ["Constitutional Law", "Intellectual Property", "Tort Law", "International Treaties"],
        "Sociology": ["Social Stratification", "Urban Sociology", "Criminology", "Demographic Analysis"]
    },
    "Health & Medicine": {
        "Medicine": ["Epidemiology", "Pathology", "Immunology", "Pharmacology", "Radiology"],
        "Allied Health": ["Occupational Therapy", "Nursing Science", "Dietetics", "Anatomy"]
    }
}

# Training Metadata
levels = ["Fundamental", "Undergraduate", "Graduate", "Specialized", "Post-Doctoral"]
data_types = ["Curriculum Mapping", "Synthetic Research Abstract", "Lecture Syllabus", "Knowledge Graph Node"]

file_name = "universal_education_training_set.csv"
num_rows = 10000  # Set this to 100,000 if you want a massive file

with open(file_name, mode='w', newline='', encoding='utf-8') as file:
    writer = csv.writer(file)
    writer.writerow(["UID", "Broad_Field", "Narrow_Field", "Specific_Topic", "Hierarchy_Level", "Instructional_Type", "Content_Depth", "Training_Weight"])

    for i in range(1, num_rows + 1):
        broad = random.choice(list(taxonomy.keys()))
        narrow = random.choice(list(taxonomy[broad].keys()))
        topic = random.choice(taxonomy[broad][narrow])
        
        # Simulating deep content for AI training
        content_depth = f"Comprehensive study of {topic} within {narrow}, focusing on module {random.randint(101, 999)}. Includes peer-reviewed data on {random.choice(['theory', 'application', 'case-study', 'experimental-results'])}."
        
        writer.writerow([
            f"EDU-GLOBAL-{i:06d}", 
            broad, 
            narrow, 
            topic, 
            random.choice(levels), 
            random.choice(data_types), 
            content_depth,
            round(random.uniform(0.01, 1.0), 4)
        ])

print(f"Created {file_name} with {num_rows} rows. This covers the global academic spectrum.")