import sqlite3
import json
import os

DATABASE = 'database/smartstudyhub.db'


def init_db():
    """Initialize database with tables"""
    if not os.path.exists('database'):
        os.makedirs('database')

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Create tables
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            grade INTEGER NOT NULL,
            is_admin INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS study_materials (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            subject TEXT NOT NULL,
            grade INTEGER NOT NULL,
            content TEXT NOT NULL,
            file_path TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS quizzes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            subject TEXT NOT NULL,
            grade INTEGER NOT NULL,
            questions TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS discussions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            content TEXT NOT NULL,
            subject TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS discussion_replies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            discussion_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            content TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (discussion_id) REFERENCES discussions (id),
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS career_guidance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            content TEXT NOT NULL,
            requirements TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()
    print("Database initialized successfully!")


def seed_data():
    """Add sample data to the database"""
    from werkzeug.security import generate_password_hash

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Create admin user
    try:
        admin_password = generate_password_hash('admin123')
        cursor.execute(
            'INSERT INTO users (username, email, password_hash, grade, is_admin) VALUES (?, ?, ?, ?, ?)',
            ('admin', 'admin@smartstudyhub.com', admin_password, 10, 1)
        )
        print("Admin user created: admin@smartstudyhub.com / admin123")
    except sqlite3.IntegrityError:
        print("Admin user already exists")

    # Sample study materials
    study_materials = [
        # Grade 5
        ('Basic Arithmetic Operations', 'Mathematics', 5,
         'Master addition, subtraction, multiplication, and division with whole numbers, fractions, and decimals. Practice word problems and mental math strategies.', 'grade5_math_arithmetic.mp4'),
        ('Living Things and Their Environment', 'Science', 5,
         'Discover the characteristics of living things, plant and animal classification, ecosystems, and the interdependence of organisms.', 'grade5_science_living_things.mp4'),
        ('Reading Comprehension and Vocabulary', 'English', 5,
         'Improve reading skills through various texts, learn new vocabulary, and practice summarizing and analyzing stories.', None),
        ('Our Local Community and Its Features', 'Social Studies', 5,
         'Explore local geography, community helpers, basic map skills, and the importance of civic participation.', 'grade5_social_studies_community.mp4'),

        # Grade 6
        ('Number Theory and Fractions', 'Mathematics', 6,
         'Deep dive into prime numbers, factors, multiples, fractions, ratios, and proportions. Solve real-world mathematical problems.', 'grade6_math_number_theory.mp4'),
        ('Matter and Energy', 'Science', 6,
         'Investigate the properties of matter, states of matter, physical and chemical changes, and different forms of energy.', 'grade6_science_matter_energy.mp4'),
        ('Grammar and Sentence Structure', 'English', 6,
         'Master parts of speech, sentence types, punctuation, and writing coherent paragraphs with proper structure.', 'grade6_english_grammar.mp4'),
        ('Ancient Civilizations', 'Social Studies', 6,
         'Travel back in time to explore Mesopotamia, Egypt, Greece, and Rome. Learn about their governments, cultures, and contributions.', 'grade6_social_studies_ancient_civilizations.mp4'),

        # Grade 7
        ('Pre-Algebra and Integers', 'Mathematics', 7,
         'Introduction to negative numbers, coordinate planes, expressions, equations, and inequalities. Begin exploring basic geometry concepts.', 'grade7_math_pre_algebra.mp4'),
        ('Cells and Heredity', 'Science', 7,
         'Discover cell structure and function, genetics basics, DNA, and how traits are passed from parents to offspring.', 'grade7_science_cells_heredity.mp4'),
        ('Writing and Research Skills', 'English', 7,
         'Develop essay writing techniques, research methods, citation skills, and effective communication through various writing forms.', None),
        ('Medieval and Early Modern Times', 'Social Studies', 7,
         'Explore the Middle Ages, Renaissance, Reformation, Age of Exploration, and early American colonies.', 'grade7_social_studies_medieval_times.mp4'),

        # Grade 8
        ('Algebra Fundamentals', 'Mathematics', 8,
         'Introduction to algebraic expressions, equations, functions, graphing linear equations, and solving systems of equations.', 'grade8_math_algebra_fundamentals.mp4'),
        ('Atoms, Elements, and Compounds', 'Science', 8,
         'Study atomic structure, periodic table, chemical bonding, reactions, and the mole concept in chemistry.', 'grade8_science_atoms_elements.mp4'),
        ('Literary Genres and Analysis', 'English', 8,
         'Explore fiction, non-fiction, poetry, and drama. Learn literary devices, themes, and critical analysis techniques.', 'grade8_english_literary_genres.mp4'),
        ('American Revolution and Constitution', 'Social Studies', 8,
         'Examine the causes and effects of the American Revolution, founding fathers, Constitutional Convention, and Bill of Rights.', 'grade8_social_studies_american_revolution.mp4'),

        # Grade 9
        ('Geometry Basics', 'Mathematics', 9,
         'Study points, lines, angles, triangles, quadrilaterals, circles, area, volume, and basic geometric proofs.', 'grade9_math_geometry_basics.mp4'),
        ('Physics Introduction', 'Science', 9,
         'Understanding motion, force, energy, waves, electricity, and basic physics principles through experiments and applications.', 'grade9_science_physics_intro.mp4'),
        ('Shakespeare and Classic Literature', 'English', 9,
         'Analyze works by Shakespeare and other classic authors. Develop critical thinking and interpretation skills.', None),
        ('World Geography and Cultures', 'Social Studies', 9,
         'Explore physical and human geography, map skills, cultural diversity, and global interconnections.', 'grade9_social_studies_world_geography.mp4'),

        # Grade 10
        ('Advanced Mathematics - Calculus', 'Mathematics', 10,
         'Introduction to differential and integral calculus. Learn about limits, derivatives, and integrals and their applications in real-world problems.', 'grade10_calculus_intro.mp4'),
        ('Chemistry - Chemical Reactions', 'Science', 10,
         'Understand chemical reactions, balancing equations, types of reactions, and stoichiometry. Learn about acids, bases, and salts.', 'grade10_chemistry_reactions.mp4'),
        ('Literature Analysis', 'English', 10,
         'Develop skills in literary analysis including themes, symbolism, character development, and narrative techniques. Study classic and contemporary literature.', None),
        ('World History', 'Social Studies', 10,
         'Study major historical events and civilizations that shaped our world.', 'grade10_world_history.mp4'),
        ('Geography - World Climate Patterns', 'Social Studies', 10,
         'Explore global climate patterns, weather systems, environmental issues, and geographical features of different continents.', 'grade10_geography_climate.mp4'),
        ('Biology - Human Anatomy', 'Science', 10,
         'Study the human body systems including circulatory, respiratory, digestive, nervous, and skeletal systems. Understand how organs work together.', 'grade10_biology_anatomy.mp4'),
    ]

    cursor.executemany(
        'INSERT INTO study_materials (title, subject, grade, content, file_path) VALUES (?, ?, ?, ?, ?)',
        study_materials
    )

    # Sample quizzes
    quizzes = [
        ('Math Quiz - Addition', 'Mathematics', 5, json.dumps([
            {'question': 'What is 5 + 3?',
                'options': ['6', '7', '8', '9'], 'answer': 2},
            {'question': 'What is 12 + 7?',
                'options': ['18', '19', '20', '21'], 'answer': 1},
        ])),
        ('Science Quiz - Plants', 'Science', 6, json.dumps([
            {'question': 'What do plants need to make food?', 'options': [
                'Water only', 'Sunlight only', 'Sunlight, water, and CO2', 'Soil only'], 'answer': 2},
            {'question': 'Which part of the plant absorbs water?', 'options': [
                'Leaves', 'Roots', 'Stem', 'Flower'], 'answer': 1},
        ])),
        ('English Quiz - Grammar', 'English', 7, json.dumps([
            {'question': 'What is a noun?', 'options': [
                'Action word', 'Describing word', 'Naming word', 'Connecting word'], 'answer': 2},
            {'question': 'Which is a verb?', 'options': [
                'Run', 'Beautiful', 'Cat', 'Happy'], 'answer': 0},
        ])),
    ]

    cursor.executemany(
        'INSERT INTO quizzes (title, subject, grade, questions) VALUES (?, ?, ?, ?)',
        quizzes
    )

    # Sample career guidance
    careers = [
        ('Software Developer', 'Technology', 'Design and develop software applications. Required skills: Programming, problem-solving, logical thinking.',
         'Bachelor degree in Computer Science or related field'),
        ('Doctor', 'Medical', 'Diagnose and treat patients. Required skills: Biology, chemistry, empathy, communication.',
         'MBBS degree and medical license'),
        ('Teacher', 'Education', 'Educate and mentor students. Required skills: Subject knowledge, patience, communication.',
         'Bachelor in Education (B.Ed) or related field'),
        ('Engineer', 'Engineering', 'Design and build structures, machines, or systems. Required skills: Mathematics, physics, creativity.',
         'Bachelor degree in Engineering'),
        ('Data Scientist', 'Technology', 'Analyze and interpret complex data. Required skills: Statistics, programming, machine learning.',
         'Bachelor/Master degree in Data Science or related field'),
    ]

    cursor.executemany(
        'INSERT INTO career_guidance (title, category, content, requirements) VALUES (?, ?, ?, ?)',
        careers
    )

    conn.commit()
    conn.close()
    print("Sample data seeded successfully!")


if __name__ == '__main__':
    init_db()
    seed_data()
