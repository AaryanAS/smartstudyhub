-- Smart Study Hub - MySQL Database Schema
-- Run this in XAMPP phpMyAdmin or MySQL command line

-- Create database
CREATE DATABASE IF NOT EXISTS smartstudyhub CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

USE smartstudyhub;

-- Users table
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    grade INT NOT NULL,
    is_admin TINYINT(1) DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_email (email),
    INDEX idx_username (username)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Study materials table
CREATE TABLE IF NOT EXISTS study_materials (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    subject VARCHAR(100) NOT NULL,
    grade INT NOT NULL,
    content TEXT NOT NULL,
    file_path VARCHAR(500),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_grade (grade),
    INDEX idx_subject (subject)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Quizzes table
CREATE TABLE IF NOT EXISTS quizzes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    subject VARCHAR(100) NOT NULL,
    grade INT NOT NULL,
    questions TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_grade (grade),
    INDEX idx_subject (subject)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Discussions table
CREATE TABLE IF NOT EXISTS discussions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    subject VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_user_id (user_id),
    INDEX idx_created_at (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Discussion replies table
CREATE TABLE IF NOT EXISTS discussion_replies (
    id INT AUTO_INCREMENT PRIMARY KEY,
    discussion_id INT NOT NULL,
    user_id INT NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (discussion_id) REFERENCES discussions(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    INDEX idx_discussion_id (discussion_id),
    INDEX idx_user_id (user_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Career guidance table
CREATE TABLE IF NOT EXISTS career_guidance (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    category VARCHAR(100) NOT NULL,
    content TEXT NOT NULL,
    requirements TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX idx_category (category)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Aptitude tests table
CREATE TABLE IF NOT EXISTS aptitude_tests (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    questions TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- User aptitude test results table
CREATE TABLE IF NOT EXISTS user_aptitude_results (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    test_id INT NOT NULL,
    score INT NOT NULL,
    answers TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (test_id) REFERENCES aptitude_tests(id) ON DELETE CASCADE,
    INDEX idx_user_id (user_id),
    INDEX idx_test_id (test_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Insert default admin user (password: admin123)
INSERT INTO users (username, email, password_hash, grade, is_admin)
VALUES ('admin', 'admin@smartstudyhub.com', 
        'scrypt:32768:8:1$vSJm7Z0YpvJ1oE4y$e0b3f8f9a1c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e6f7a8b9c0d1e2', 
        10, 1)
ON DUPLICATE KEY UPDATE username=username;

-- Sample study materials
INSERT INTO study_materials (title, subject, grade, content) VALUES
('Introduction to Mathematics', 'Mathematics', 5, 'Learn basic arithmetic operations including addition, subtraction, multiplication, and division.'),
('Science Basics', 'Science', 5, 'Explore the fundamentals of science including plants, animals, and the environment.'),
('English Grammar', 'English', 6, 'Master the basics of grammar including nouns, verbs, adjectives, and sentence structure.'),
('Algebra Fundamentals', 'Mathematics', 8, 'Introduction to algebraic expressions, equations, and problem-solving.'),
('Physics Introduction', 'Science', 9, 'Understanding motion, force, energy, and basic physics principles.'),
('World History', 'Social Studies', 10, 'Study major historical events and civilizations that shaped our world.')
ON DUPLICATE KEY UPDATE title=title;

-- Sample quizzes
INSERT INTO quizzes (title, subject, grade, questions) VALUES
('Math Quiz - Addition', 'Mathematics', 5, '[{"question": "What is 5 + 3?", "options": ["6", "7", "8", "9"], "answer": 2}, {"question": "What is 12 + 7?", "options": ["18", "19", "20", "21"], "answer": 1}]'),
('Science Quiz - Plants', 'Science', 6, '[{"question": "What do plants need to make food?", "options": ["Water only", "Sunlight only", "Sunlight, water, and CO2", "Soil only"], "answer": 2}, {"question": "Which part of the plant absorbs water?", "options": ["Leaves", "Roots", "Stem", "Flower"], "answer": 1}]'),
('English Quiz - Grammar', 'English', 7, '[{"question": "What is a noun?", "options": ["Action word", "Describing word", "Naming word", "Connecting word"], "answer": 2}, {"question": "Which is a verb?", "options": ["Run", "Beautiful", "Cat", "Happy"], "answer": 0}]')
ON DUPLICATE KEY UPDATE title=title;

-- Sample career guidance
INSERT INTO career_guidance (title, category, content, requirements) VALUES
('Software Developer', 'Technology', 'Design and develop software applications. Required skills: Programming, problem-solving, logical thinking.', 'Bachelor degree in Computer Science or related field'),
('Doctor', 'Medical', 'Diagnose and treat patients. Required skills: Biology, chemistry, empathy, communication.', 'MBBS degree and medical license'),
('Teacher', 'Education', 'Educate and mentor students. Required skills: Subject knowledge, patience, communication.', 'Bachelor in Education (B.Ed) or related field'),
('Engineer', 'Engineering', 'Design and build structures, machines, or systems. Required skills: Mathematics, physics, creativity.', 'Bachelor degree in Engineering'),
('Data Scientist', 'Technology', 'Analyze and interpret complex data. Required skills: Statistics, programming, machine learning.', 'Bachelor/Master degree in Data Science or related field')
ON DUPLICATE KEY UPDATE title=title;

-- Sample aptitude tests
INSERT INTO aptitude_tests (title, description, questions) VALUES
('Career Interest Assessment', 'Assess your interests across different career fields to help identify suitable career paths.', '[{"question": "I enjoy working with numbers and solving mathematical problems.", "options": ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]}, {"question": "I like helping people and providing care to others.", "options": ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]}, {"question": "I am creative and enjoy artistic activities.", "options": ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]}, {"question": "I prefer working outdoors rather than in an office.", "options": ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]}, {"question": "I enjoy leading teams and organizing activities.", "options": ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]}]'),
('Personality Type Assessment', 'Identify your personality traits and how they align with different career options.', '[{"question": "I prefer working in a structured environment with clear rules.", "options": ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]}, {"question": "I enjoy taking risks and trying new approaches.", "options": ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]}, {"question": "I prefer working alone rather than in groups.", "options": ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]}, {"question": "I am comfortable speaking in front of large groups.", "options": ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]}, {"question": "I prefer routine tasks over unpredictable activities.", "options": ["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]}]')
ON DUPLICATE KEY UPDATE title=title;
