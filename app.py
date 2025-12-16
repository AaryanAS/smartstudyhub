from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import sqlite3
import mysql.connector
from mysql.connector import pooling
import os
import json
from datetime import datetime
from db_config import DB_TYPE, MYSQL_CONFIG, SQLITE_DATABASE

app = Flask(__name__)
app.secret_key = 'smartstudyhub-secret-key-2025-change-in-production'
app.config['SESSION_COOKIE_HTTPONLY'] = True
# Set to True in production with HTTPS
app.config['SESSION_COOKIE_SECURE'] = False

# MySQL Connection Pool (if using MySQL)
mysql_pool = None
if DB_TYPE == 'mysql':
    try:
        mysql_pool = pooling.MySQLConnectionPool(
            pool_name="smartstudyhub_pool",
            pool_size=10,  # Increased from 5 to 10
            **MYSQL_CONFIG
        )
        print("✓ MySQL connection pool initialized")
    except Exception as e:
        print(f"✗ MySQL connection failed: {e}")
        print("  Please ensure XAMPP MySQL is running")

# Database configuration
DATABASE = SQLITE_DATABASE


def get_db():
    """Get database connection (SQLite or MySQL based on config)"""
    if DB_TYPE == 'mysql':
        conn = mysql_pool.get_connection()
        return conn
    else:
        conn = sqlite3.connect(DATABASE)
        conn.row_factory = sqlite3.Row
        return conn


def dict_from_row(row):
    """Convert database row to dictionary"""
    if DB_TYPE == 'mysql':
        return row
    else:
        return dict(row)


def execute_query(cursor, query, params=None):
    """Execute query with proper placeholder conversion"""
    if DB_TYPE == 'mysql':
        # Convert ? to %s for MySQL
        query = query.replace('?', '%s')

    if params:
        cursor.execute(query, params)
    else:
        cursor.execute(query)

    return cursor


def fetch_one(cursor, query, params=None):
    """Fetch one row as dictionary"""
    execute_query(cursor, query, params)
    row = cursor.fetchone()

    if row is None:
        return None

    if DB_TYPE == 'mysql':
        # Convert MySQL row tuple to dictionary
        columns = [desc[0] for desc in cursor.description]
        return dict(zip(columns, row))
    else:
        return dict(row)


def fetch_all(cursor, query, params=None):
    """Fetch all rows as list of dictionaries"""
    execute_query(cursor, query, params)
    rows = cursor.fetchall()

    if DB_TYPE == 'mysql':
        # Convert MySQL rows to dictionaries
        columns = [desc[0] for desc in cursor.description]
        return [dict(zip(columns, row)) for row in rows]
    else:
        return [dict(row) for row in rows]


def admin_required(f):
    """Decorator to require admin access"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first', 'error')
            return redirect(url_for('login'))

        conn = get_db()
        cursor = conn.cursor()
        user = fetch_one(
            cursor, 'SELECT is_admin FROM users WHERE id = ?', (session['user_id'],))
        conn.close()

        if not user or not user['is_admin']:
            flash('Admin access required', 'error')
            return redirect(url_for('index'))

        return f(*args, **kwargs)
    return decorated_function


def login_required(f):
    """Decorator to require user login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login to access this content', 'error')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function


def init_db():
    """Initialize database with tables (SQLite only, MySQL uses mysql_schema.sql)"""
    if DB_TYPE == 'mysql':
        print("✓ Using MySQL database - tables should be created via mysql_schema.sql")
        return

    if not os.path.exists('database'):
        os.makedirs('database')

    conn = get_db()
    cursor = conn.cursor()

    # Users table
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

    # Study materials table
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

    # Quizzes table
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

    # Discussion forum table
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

    # Discussion replies table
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

    # Career guidance table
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

# Routes


@app.route('/')
def index():
    """Home page"""
    # Redirect admins to admin panel
    if session.get('is_admin'):
        return redirect(url_for('admin_dashboard'))
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        grade = data.get('grade')

        if not all([username, email, password, grade]):
            return jsonify({'success': False, 'message': 'All fields are required'}), 400

        conn = get_db()
        cursor = conn.cursor()

        try:
            password_hash = generate_password_hash(password)
            execute_query(cursor,
                          'INSERT INTO users (username, email, password_hash, grade) VALUES (?, ?, ?, ?)',
                          (username, email, password_hash, grade)
                          )
            conn.commit()
            return jsonify({'success': True, 'message': 'Registration successful'})
        except Exception as e:
            # Handle both SQLite and MySQL integrity errors
            if 'UNIQUE constraint failed' in str(e) or 'Duplicate entry' in str(e):
                return jsonify({'success': False, 'message': 'Username or email already exists'}), 400
            else:
                raise e
        finally:
            conn.close()

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')

        conn = get_db()
        cursor = conn.cursor()
        user = fetch_one(
            cursor, 'SELECT * FROM users WHERE email = ?', (email,))
        conn.close()

        if user and check_password_hash(user['password_hash'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['grade'] = user['grade']
            session['is_admin'] = user['is_admin']

            # Redirect admins to admin panel, regular users to homepage
            redirect_url = '/admin' if user['is_admin'] else '/'
            return jsonify({'success': True, 'message': 'Login successful', 'redirect': redirect_url})
        else:
            return jsonify({'success': False, 'message': 'Invalid credentials'}), 401

    return render_template('login.html')


@app.route('/logout')
def logout():
    """User logout"""
    session.clear()
    return redirect(url_for('index'))


@app.route('/study-materials')
@login_required
def study_materials():
    """Study materials page"""
    # Restrict access to user's own grade
    user_grade = session.get('grade', 5)
    grade = request.args.get('grade', user_grade)

    # Ensure users can only access their own grade
    if int(grade) != user_grade:
        flash('You can only access study materials for your grade level.', 'error')
        grade = user_grade

    subject = request.args.get('subject', 'all')

    conn = get_db()
    cursor = conn.cursor()

    if subject == 'all':
        materials = fetch_all(
            cursor,
            'SELECT * FROM study_materials WHERE grade = ? ORDER BY created_at DESC',
            (grade,)
        )
    else:
        materials = fetch_all(
            cursor,
            'SELECT * FROM study_materials WHERE grade = ? AND subject = ? ORDER BY created_at DESC',
            (grade, subject)
        )

    conn.close()
    return render_template('study_materials.html', materials=materials, grade=grade, subject=subject)


@app.route('/study-material/<int:material_id>')
@login_required
def study_material_detail(material_id):
    """Display detailed study material with both written content and video"""
    conn = get_db()
    cursor = conn.cursor()

    # Fetch the study material
    material = fetch_one(
        cursor,
        'SELECT * FROM study_materials WHERE id = ?',
        (material_id,)
    )

    conn.close()

    if not material:
        flash('Study material not found.', 'error')
        return redirect(url_for('study_materials'))

    # Check if user can access this material (same grade)
    user_grade = session.get('grade', 5)
    if material['grade'] != user_grade:
        flash('You can only access study materials for your grade level.', 'error')
        return redirect(url_for('study_materials'))

    return render_template('study_material_detail.html', material=material)


@app.route('/quizzes')
@login_required
def quizzes():
    """Quizzes page"""
    # Restrict access to user's own grade
    user_grade = session.get('grade', 5)
    grade = request.args.get('grade', user_grade)

    # Ensure users can only access their own grade
    if int(grade) != user_grade:
        flash('You can only access quizzes for your grade level.', 'error')
        grade = user_grade

    conn = get_db()
    cursor = conn.cursor()
    quiz_list = fetch_all(
        cursor,
        'SELECT * FROM quizzes WHERE grade = ? ORDER BY created_at DESC',
        (grade,)
    )
    conn.close()

    return render_template('quizzes.html', quizzes=quiz_list, grade=grade)


@app.route('/discussions')
@login_required
def discussions():
    """Discussion forum page"""
    conn = get_db()
    cursor = conn.cursor()
    discussions_list = fetch_all(cursor, '''
        SELECT d.*, u.username, u.is_admin
        FROM discussions d 
        JOIN users u ON d.user_id = u.id 
        ORDER BY d.created_at DESC
    ''')
    conn.close()

    return render_template('discussions.html', discussions=discussions_list)


@app.route('/discussion/<int:discussion_id>')
@login_required
def discussion_detail(discussion_id):
    """Discussion detail page with replies"""
    conn = get_db()
    cursor = conn.cursor()

    discussion = fetch_one(cursor, '''
        SELECT d.*, u.username, u.is_admin
        FROM discussions d 
        JOIN users u ON d.user_id = u.id 
        WHERE d.id = ?
    ''', (discussion_id,))

    replies = fetch_all(cursor, '''
        SELECT r.*, u.username, u.is_admin
        FROM discussion_replies r 
        JOIN users u ON r.user_id = u.id 
        WHERE r.discussion_id = ? 
        ORDER BY r.created_at ASC
    ''', (discussion_id,))

    conn.close()
    return render_template('discussion_detail.html', discussion=discussion, replies=replies)


@app.route('/career-guidance')
@login_required
def career_guidance():
    """Career guidance page"""
    category = request.args.get('category', 'all')

    conn = get_db()
    cursor = conn.cursor()

    if category == 'all':
        careers = fetch_all(
            cursor,
            'SELECT * FROM career_guidance ORDER BY created_at DESC')
    else:
        careers = fetch_all(
            cursor,
            'SELECT * FROM career_guidance WHERE category = ? ORDER BY created_at DESC',
            (category,)
        )

    conn.close()
    return render_template('career_guidance.html', careers=careers, category=category)


@app.route('/api/discussions', methods=['POST'])
def create_discussion():
    """API endpoint to create a new discussion"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Please login first'}), 401

    data = request.get_json()
    title = data.get('title')
    content = data.get('content')
    subject = data.get('subject')

    conn = get_db()
    cursor = conn.cursor()
    execute_query(
        cursor,
        'INSERT INTO discussions (user_id, title, content, subject) VALUES (?, ?, ?, ?)',
        (session['user_id'], title, content, subject)
    )
    conn.commit()
    discussion_id = cursor.lastrowid
    conn.close()

    return jsonify({'success': True, 'discussion_id': discussion_id})


@app.route('/api/discussions/<int:discussion_id>/reply', methods=['POST'])
def reply_discussion(discussion_id):
    """API endpoint to reply to a discussion"""
    if 'user_id' not in session:
        return jsonify({'success': False, 'message': 'Please login first'}), 401

    data = request.get_json()
    content = data.get('content')

    conn = get_db()
    cursor = conn.cursor()
    execute_query(
        cursor,
        'INSERT INTO discussion_replies (discussion_id, user_id, content) VALUES (?, ?, ?)',
        (discussion_id, session['user_id'], content)
    )
    conn.commit()
    conn.close()

    return jsonify({'success': True})


# ===== ADMIN ROUTES =====

@app.route('/admin')
@admin_required
def admin_dashboard():
    """Admin dashboard home"""
    conn = get_db()
    cursor = conn.cursor()

    # Get statistics
    stats = {
        'total_users': fetch_one(cursor, 'SELECT COUNT(*) as count FROM users')['count'],
        'total_materials': fetch_one(cursor, 'SELECT COUNT(*) as count FROM study_materials')['count'],
        'total_quizzes': fetch_one(cursor, 'SELECT COUNT(*) as count FROM quizzes')['count'],
        'total_discussions': fetch_one(cursor, 'SELECT COUNT(*) as count FROM discussions')['count'],
        'total_careers': fetch_one(cursor, 'SELECT COUNT(*) as count FROM career_guidance')['count']
    }

    # Recent activities
    recent_users = fetch_all(
        cursor,
        'SELECT * FROM users ORDER BY created_at DESC LIMIT 5')
    recent_discussions = fetch_all(cursor, '''
        SELECT d.*, u.username 
        FROM discussions d 
        JOIN users u ON d.user_id = u.id 
        ORDER BY d.created_at DESC LIMIT 5
    ''')

    conn.close()
    return render_template('admin/dashboard.html', stats=stats, recent_users=recent_users, recent_discussions=recent_discussions)


@app.route('/admin/users')
@admin_required
def admin_users():
    """Manage users"""
    conn = get_db()
    cursor = conn.cursor()
    users = fetch_all(
        cursor,
        'SELECT * FROM users ORDER BY created_at DESC')
    conn.close()
    return render_template('admin/users.html', users=users)


@app.route('/admin/users/<int:user_id>/toggle-admin', methods=['POST'])
@admin_required
def toggle_admin(user_id):
    """Toggle admin status for a user"""
    conn = get_db()
    cursor = conn.cursor()
    user = fetch_one(
        cursor,
        'SELECT is_admin FROM users WHERE id = ?', (user_id,))

    new_status = 0 if user['is_admin'] else 1
    execute_query(cursor, 'UPDATE users SET is_admin = ? WHERE id = ?',
                  (new_status, user_id))
    conn.commit()
    conn.close()

    return jsonify({'success': True, 'is_admin': new_status})


@app.route('/admin/materials')
@admin_required
def admin_materials():
    """Manage study materials"""
    conn = get_db()
    cursor = conn.cursor()
    materials = fetch_all(
        cursor,
        'SELECT * FROM study_materials ORDER BY created_at DESC')
    conn.close()
    return render_template('admin/materials.html', materials=materials)


@app.route('/admin/materials/add', methods=['GET', 'POST'])
@admin_required
def add_material():
    """Add new study material"""
    if request.method == 'POST':
        data = request.get_json()
        title = data.get('title')
        subject = data.get('subject')
        grade = data.get('grade')
        content = data.get('content')
        file_path = data.get('file_path')

        conn = get_db()
        cursor = conn.cursor()
        execute_query(
            cursor,
            'INSERT INTO study_materials (title, subject, grade, content, file_path) VALUES (?, ?, ?, ?, ?)',
            (title, subject, grade, content, file_path)
        )
        conn.commit()
        material_id = cursor.lastrowid
        conn.close()

        return jsonify({'success': True, 'id': material_id})

    return render_template('admin/add_material.html')


@app.route('/admin/materials/<int:material_id>/edit', methods=['GET', 'POST'])
@admin_required
def edit_material(material_id):
    """Edit study material"""
    conn = get_db()
    cursor = conn.cursor()

    if request.method == 'POST':
        data = request.get_json()
        execute_query(
            cursor,
            'UPDATE study_materials SET title = ?, subject = ?, grade = ?, content = ?, file_path = ? WHERE id = ?',
            (data.get('title'), data.get('subject'), data.get(
                'grade'), data.get('content'), data.get('file_path'), material_id)
        )
        conn.commit()
        conn.close()
        return jsonify({'success': True})

    material = fetch_one(
        cursor,
        'SELECT * FROM study_materials WHERE id = ?', (material_id,))
    conn.close()
    return render_template('admin/edit_material.html', material=material)


@app.route('/admin/materials/<int:material_id>/delete', methods=['POST'])
@admin_required
def delete_material(material_id):
    """Delete study material"""
    conn = get_db()
    cursor = conn.cursor()
    execute_query(
        cursor, 'DELETE FROM study_materials WHERE id = ?', (material_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})


@app.route('/admin/quizzes')
@admin_required
def admin_quizzes():
    """Manage quizzes"""
    conn = get_db()
    cursor = conn.cursor()
    quizzes = fetch_all(
        cursor,
        'SELECT * FROM quizzes ORDER BY created_at DESC')
    conn.close()
    return render_template('admin/quizzes.html', quizzes=quizzes)


@app.route('/admin/quizzes/add', methods=['GET', 'POST'])
@admin_required
def add_quiz():
    """Add new quiz"""
    if request.method == 'POST':
        data = request.get_json()
        title = data.get('title')
        subject = data.get('subject')
        grade = data.get('grade')
        questions = json.dumps(data.get('questions', []))

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO quizzes (title, subject, grade, questions) VALUES (?, ?, ?, ?)',
            (title, subject, grade, questions)
        )
        conn.commit()
        quiz_id = cursor.lastrowid
        conn.close()

        return jsonify({'success': True, 'id': quiz_id})

    return render_template('admin/add_quiz.html')


@app.route('/admin/quizzes/<int:quiz_id>/delete', methods=['POST'])
@admin_required
def delete_quiz(quiz_id):
    """Delete quiz"""
    conn = get_db()
    cursor = conn.cursor()
    execute_query(cursor, 'DELETE FROM quizzes WHERE id = ?', (quiz_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})


@app.route('/admin/discussions')
@admin_required
def admin_discussions():
    """Monitor discussions"""
    conn = get_db()
    cursor = conn.cursor()
    discussions = fetch_all(cursor, '''
        SELECT d.*, u.username,
        (SELECT COUNT(*) FROM discussion_replies WHERE discussion_id = d.id) as reply_count
        FROM discussions d
        JOIN users u ON d.user_id = u.id
        ORDER BY d.created_at DESC
    ''')
    conn.close()
    return render_template('admin/discussions.html', discussions=discussions)


@app.route('/admin/discussions/<int:discussion_id>/delete', methods=['POST'])
@admin_required
def delete_discussion(discussion_id):
    """Delete discussion and its replies"""
    conn = get_db()
    cursor = conn.cursor()
    execute_query(
        cursor,
        'DELETE FROM discussion_replies WHERE discussion_id = ?', (discussion_id,))
    execute_query(cursor, 'DELETE FROM discussions WHERE id = ?',
                  (discussion_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})


@app.route('/admin/careers')
@admin_required
def admin_careers():
    """Manage career guidance"""
    conn = get_db()
    cursor = conn.cursor()
    careers = fetch_all(
        cursor,
        'SELECT * FROM career_guidance ORDER BY created_at DESC')
    conn.close()
    return render_template('admin/careers.html', careers=careers)


@app.route('/admin/careers/add', methods=['GET', 'POST'])
@admin_required
def add_career():
    """Add new career guidance"""
    if request.method == 'POST':
        data = request.get_json()
        title = data.get('title')
        category = data.get('category')
        content = data.get('content')
        requirements = data.get('requirements', '')

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute(
            'INSERT INTO career_guidance (title, category, content, requirements) VALUES (?, ?, ?, ?)',
            (title, category, content, requirements)
        )
        conn.commit()
        career_id = cursor.lastrowid
        conn.close()

        return jsonify({'success': True, 'id': career_id})

    return render_template('admin/add_career.html')


@app.route('/admin/careers/<int:career_id>/delete', methods=['POST'])
@admin_required
def delete_career(career_id):
    """Delete career guidance"""
    conn = get_db()
    cursor = conn.cursor()
    execute_query(
        cursor, 'DELETE FROM career_guidance WHERE id = ?', (career_id,))
    conn.commit()
    conn.close()
    return jsonify({'success': True})


# ===== APTITUDE TEST ROUTES =====

@app.route('/aptitude-tests')
@login_required
def aptitude_tests():
    """Display all available aptitude tests"""
    conn = get_db()
    cursor = conn.cursor()
    tests = fetch_all(
        cursor, 'SELECT * FROM aptitude_tests ORDER BY created_at DESC')
    conn.close()
    return render_template('aptitude_tests.html', tests=tests)


@app.route('/aptitude-test/<int:test_id>')
@login_required
def aptitude_test_detail(test_id):
    """Display a specific aptitude test"""
    conn = get_db()
    cursor = conn.cursor()

    # Get the test
    test = fetch_one(
        cursor, 'SELECT * FROM aptitude_tests WHERE id = ?', (test_id,))
    if not test:
        flash('Test not found.', 'error')
        return redirect(url_for('aptitude_tests'))

    # Parse questions from JSON
    questions = json.loads(test['questions'])

    conn.close()
    return render_template('aptitude_test_detail.html', test=test, questions=questions)


@app.route('/api/aptitude-tests/<int:test_id>/submit', methods=['POST'])
@login_required
def submit_aptitude_test(test_id):
    """Submit aptitude test answers and calculate results"""
    data = request.get_json()
    answers = data.get('answers', [])

    conn = get_db()
    cursor = conn.cursor()

    # Get the test
    test = fetch_one(
        cursor, 'SELECT * FROM aptitude_tests WHERE id = ?', (test_id,))
    if not test:
        conn.close()
        return jsonify({'success': False, 'message': 'Test not found'}), 404

    # Parse questions from JSON
    questions = json.loads(test['questions'])

    # Validate answers
    if len(answers) != len(questions):
        conn.close()
        return jsonify({'success': False, 'message': 'Invalid number of answers'}), 400

    # Calculate score (each answer is worth 0-4 points)
    score = sum(answers)  # Each answer is 0-4 points
    max_score = len(questions) * 4

    # Determine recommendations based on answers
    recommendations = []
    avg_score = score / len(questions) if len(questions) > 0 else 0

    if avg_score >= 3:
        recommendations = ['Technology', 'Engineering']
    elif avg_score >= 2:
        recommendations = ['Education', 'Business']
    elif avg_score >= 1:
        recommendations = ['Arts', 'Healthcare']
    else:
        recommendations = ['Social Services', 'Hospitality']

    # Save results
    execute_query(
        cursor,
        'INSERT INTO user_aptitude_results (user_id, test_id, score, answers) VALUES (?, ?, ?, ?)',
        (session['user_id'], test_id, score, json.dumps(answers))
    )
    conn.commit()
    conn.close()

    return jsonify({
        'success': True,
        'score': score,
        'max_score': max_score,
        'recommendations': recommendations
    })


if __name__ == '__main__':
    init_db()
    # Development server - use production_server.py for production
    app.run(debug=True, host='0.0.0.0', port=5000)
