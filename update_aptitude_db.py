"""
Database Update Script for Aptitude Tests
"""
import mysql.connector
import os
from db_config import MYSQL_CONFIG


def update_database():
    try:
        # Connect to MySQL
        conn = mysql.connector.connect(**MYSQL_CONFIG)
        cursor = conn.cursor()

        # Use the database
        cursor.execute("USE smartstudyhub")

        # Create aptitude_tests table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS aptitude_tests (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                description TEXT NOT NULL,
                questions TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        """)

        # Create user_aptitude_results table
        cursor.execute("""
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
            ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        """)

        # Insert sample aptitude tests
        cursor.execute("""
            INSERT IGNORE INTO aptitude_tests (title, description, questions) VALUES
            ('Career Interest Assessment', 'Assess your interests across different career fields to help identify suitable career paths.', '[{\"question\": \"I enjoy working with numbers and solving mathematical problems.\", \"options\": [\"Strongly Disagree\", \"Disagree\", \"Neutral\", \"Agree\", \"Strongly Agree\"]}, {\"question\": \"I like helping people and providing care to others.\", \"options\": [\"Strongly Disagree\", \"Disagree\", \"Neutral\", \"Agree\", \"Strongly Agree\"]}, {\"question\": \"I am creative and enjoy artistic activities.\", \"options\": [\"Strongly Disagree\", \"Disagree\", \"Neutral\", \"Agree\", \"Strongly Agree\"]}, {\"question\": \"I prefer working outdoors rather than in an office.\", \"options\": [\"Strongly Disagree\", \"Disagree\", \"Neutral\", \"Agree\", \"Strongly Agree\"]}, {\"question\": \"I enjoy leading teams and organizing activities.\", \"options\": [\"Strongly Disagree\", \"Disagree\", \"Neutral\", \"Agree\", \"Strongly Agree\"]}]'),
            ('Personality Type Assessment', 'Identify your personality traits and how they align with different career options.', '[{\"question\": \"I prefer working in a structured environment with clear rules.\", \"options\": [\"Strongly Disagree\", \"Disagree\", \"Neutral\", \"Agree\", \"Strongly Agree\"]}, {\"question\": \"I enjoy taking risks and trying new approaches.\", \"options\": [\"Strongly Disagree\", \"Disagree\", \"Neutral\", \"Agree\", \"Strongly Agree\"]}, {\"question\": \"I prefer working alone rather than in groups.\", \"options\": [\"Strongly Disagree\", \"Disagree\", \"Neutral\", \"Agree\", \"Strongly Agree\"]}, {\"question\": \"I am comfortable speaking in front of large groups.\", \"options\": [\"Strongly Disagree\", \"Disagree\", \"Neutral\", \"Agree\", \"Strongly Agree\"]}, {\"question\": \"I prefer routine tasks over unpredictable activities.\", \"options\": [\"Strongly Disagree\", \"Disagree\", \"Neutral\", \"Agree\", \"Strongly Agree\"]}]')
        """)

        conn.commit()
        print("✅ Database updated successfully!")
        print("✅ Aptitude tests tables created")
        print("✅ Sample aptitude tests inserted")

        # Show tables to confirm
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print("\n📋 Database tables:")
        for table in tables:
            print(f"  • {table[0]}")

    except Exception as e:
        print(f"❌ Error updating database: {e}")
    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()


if __name__ == "__main__":
    update_database()
