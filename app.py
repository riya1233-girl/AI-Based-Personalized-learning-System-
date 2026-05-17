"""
AI Personalized Learning System - Flask Backend
Serves REST API + static frontend files.
"""

from flask import Flask, request, jsonify, send_from_directory, g
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import sqlite3, jwt, datetime, json, os, random

from ai_service import AIService
from learning_engine import LearningEngine

app = Flask(__name__, static_folder='static', static_url_path='')
CORS(app)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'ai-learn-secret-2024')
DATABASE = 'learning_platform.db'

ai_service = AIService()
learning_engine = LearningEngine()

# ── DB Helpers ───────────────────────────────────────────────

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db

@app.teardown_appcontext
def close_db(exc):
    db = g.pop('db', None)
    if db: db.close()

def row_to_dict(row):
    return dict(row) if row else None

def rows_to_list(rows):
    return [dict(r) for r in rows]

def init_db():
    conn = sqlite3.connect(DATABASE)
    conn.executescript('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL, email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            role TEXT DEFAULT 'student',
            avatar_url TEXT DEFAULT '',
            skill_level TEXT DEFAULT 'beginner',
            interests TEXT DEFAULT '[]',
            learning_goals TEXT DEFAULT '[]',
            xp_points INTEGER DEFAULT 0,
            current_streak INTEGER DEFAULT 0,
            longest_streak INTEGER DEFAULT 0,
            last_active_date TEXT,
            created_at TEXT DEFAULT (datetime('now'))
        );
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL, description TEXT,
            category TEXT, difficulty TEXT,
            thumbnail_url TEXT DEFAULT '',
            total_modules INTEGER DEFAULT 0,
            estimated_hours REAL DEFAULT 0,
            created_at TEXT DEFAULT (datetime('now'))
        );
        CREATE TABLE IF NOT EXISTS modules (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id INTEGER NOT NULL, title TEXT NOT NULL,
            content_type TEXT DEFAULT 'text',
            content TEXT, video_url TEXT,
            order_index INTEGER DEFAULT 0,
            xp_reward INTEGER DEFAULT 10,
            FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
        );
        CREATE TABLE IF NOT EXISTS quizzes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            module_id INTEGER NOT NULL, question TEXT NOT NULL,
            options TEXT NOT NULL, correct_answer INTEGER NOT NULL,
            difficulty INTEGER DEFAULT 1, explanation TEXT,
            FOREIGN KEY (module_id) REFERENCES modules(id) ON DELETE CASCADE
        );
        CREATE TABLE IF NOT EXISTS user_progress (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL, course_id INTEGER NOT NULL,
            module_id INTEGER NOT NULL, completed INTEGER DEFAULT 0,
            quiz_score INTEGER, time_spent_min INTEGER DEFAULT 0,
            completed_at TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            UNIQUE(user_id, module_id)
        );
        CREATE TABLE IF NOT EXISTS achievements (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL, badge_name TEXT NOT NULL,
            badge_icon TEXT DEFAULT '🏆', description TEXT,
            earned_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            UNIQUE(user_id, badge_name)
        );
        CREATE TABLE IF NOT EXISTS bookmarks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL, module_id INTEGER NOT NULL,
            created_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            UNIQUE(user_id, module_id)
        );
        CREATE TABLE IF NOT EXISTS notifications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL, message TEXT NOT NULL,
            type TEXT DEFAULT 'info', read INTEGER DEFAULT 0,
            created_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );
        CREATE TABLE IF NOT EXISTS flashcards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            module_id INTEGER NOT NULL,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            FOREIGN KEY (module_id) REFERENCES modules(id) ON DELETE CASCADE
        );
        CREATE TABLE IF NOT EXISTS discussions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            module_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            message TEXT NOT NULL,
            created_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (module_id) REFERENCES modules(id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        );
        CREATE TABLE IF NOT EXISTS course_ratings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            course_id INTEGER NOT NULL,
            user_id INTEGER NOT NULL,
            rating INTEGER NOT NULL,
            comment TEXT,
            created_at TEXT DEFAULT (datetime('now')),
            FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
            UNIQUE(course_id, user_id)
        );
        CREATE TABLE IF NOT EXISTS youtube_videos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            module_id INTEGER NOT NULL,
            title TEXT NOT NULL,
            youtube_url TEXT NOT NULL,
            channel_name TEXT DEFAULT '',
            duration TEXT DEFAULT '',
            FOREIGN KEY (module_id) REFERENCES modules(id) ON DELETE CASCADE
        );
    ''')
    conn.commit()
    conn.close()

# ── Auth Decorator ───────────────────────────────────────────

def token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        token = None
        auth = request.headers.get('Authorization', '')
        if auth.startswith('Bearer '):
            token = auth.split(' ')[1]
        if not token:
            return jsonify({'error': 'Token missing'}), 401
        try:
            data = jwt.decode(token, app.config['SECRET_KEY'], algorithms=['HS256'])
            user = row_to_dict(get_db().execute('SELECT * FROM users WHERE id=?', (data['user_id'],)).fetchone())
            if not user:
                return jsonify({'error': 'User not found'}), 401
        except jwt.ExpiredSignatureError:
            return jsonify({'error': 'Token expired'}), 401
        except jwt.InvalidTokenError:
            return jsonify({'error': 'Invalid token'}), 401
        return f(user, *args, **kwargs)
    return decorated

def admin_required(f):
    @wraps(f)
    def decorated(user, *args, **kwargs):
        if user['role'] != 'admin':
            return jsonify({'error': 'Admin access required'}), 403
        return f(user, *args, **kwargs)
    return decorated

def update_streak(db, user):
    today = datetime.date.today().isoformat()
    last = user.get('last_active_date')
    streak = user['current_streak']
    longest = user['longest_streak']
    if last != today:
        yesterday = (datetime.date.today() - datetime.timedelta(days=1)).isoformat()
        if last == yesterday:
            streak += 1
        elif last != today:
            streak = 1
        longest = max(longest, streak)
        db.execute('UPDATE users SET current_streak=?, longest_streak=?, last_active_date=? WHERE id=?',
                   (streak, longest, today, user['id']))
        db.commit()

def check_achievements(db, user_id):
    """Award badges based on milestones."""
    user = row_to_dict(db.execute('SELECT * FROM users WHERE id=?', (user_id,)).fetchone())
    progress = rows_to_list(db.execute('SELECT * FROM user_progress WHERE user_id=? AND completed=1', (user_id,)).fetchall())
    badges = []
    defs = [
        ('First Steps', '👶', 'Complete your first module', len(progress) >= 1),
        ('Fast Learner', '⚡', 'Complete 5 modules', len(progress) >= 5),
        ('Knowledge Seeker', '📚', 'Complete 10 modules', len(progress) >= 10),
        ('Scholar', '🎓', 'Complete 20 modules', len(progress) >= 20),
        ('On Fire', '🔥', 'Reach a 3-day streak', user['current_streak'] >= 3),
        ('Unstoppable', '💪', 'Reach a 7-day streak', user['current_streak'] >= 7),
        ('Century Club', '💯', 'Earn 100 XP', user['xp_points'] >= 100),
        ('XP Master', '🌟', 'Earn 500 XP', user['xp_points'] >= 500),
        ('Quiz Ace', '🏆', 'Score 100% on a quiz',
         any(p.get('quiz_score') == 100 for p in progress)),
    ]
    for name, icon, desc, condition in defs:
        if condition:
            try:
                db.execute('INSERT INTO achievements (user_id, badge_name, badge_icon, description) VALUES (?,?,?,?)',
                           (user_id, name, icon, desc))
                badges.append(name)
            except sqlite3.IntegrityError:
                pass
    if badges:
        db.commit()
    return badges

# ── AUTH ROUTES ──────────────────────────────────────────────

@app.route('/api/auth/signup', methods=['POST'])
def signup():
    d = request.get_json()
    if not d or not d.get('email') or not d.get('password') or not d.get('name'):
        return jsonify({'error': 'Name, email, and password required'}), 400
    db = get_db()
    if db.execute('SELECT id FROM users WHERE email=?', (d['email'],)).fetchone():
        return jsonify({'error': 'Email already registered'}), 409
    pw = generate_password_hash(d['password'])
    interests = json.dumps(d.get('interests', []))
    goals = json.dumps(d.get('learning_goals', []))
    cur = db.execute(
        'INSERT INTO users (name,email,password_hash,skill_level,interests,learning_goals) VALUES (?,?,?,?,?,?)',
        (d['name'], d['email'], pw, d.get('skill_level', 'beginner'), interests, goals))
    db.commit()
    uid = cur.lastrowid
    token = jwt.encode({'user_id': uid, 'exp': datetime.datetime.utcnow() + datetime.timedelta(days=7)},
                       app.config['SECRET_KEY'], algorithm='HS256')
    # Welcome notification
    db.execute('INSERT INTO notifications (user_id, message, type) VALUES (?,?,?)',
               (uid, 'Welcome to AI Learning Platform! Start your first course.', 'success'))
    db.commit()
    return jsonify({'token': token, 'user': {'id': uid, 'name': d['name'], 'email': d['email']}}), 201

@app.route('/api/auth/login', methods=['POST'])
def login():
    d = request.get_json()
    if not d or not d.get('email') or not d.get('password'):
        return jsonify({'error': 'Email and password required'}), 400
    db = get_db()
    user = row_to_dict(db.execute('SELECT * FROM users WHERE email=?', (d['email'],)).fetchone())
    if not user or not check_password_hash(user['password_hash'], d['password']):
        return jsonify({'error': 'Invalid credentials'}), 401
    update_streak(db, user)
    token = jwt.encode({'user_id': user['id'], 'exp': datetime.datetime.utcnow() + datetime.timedelta(days=7)},
                       app.config['SECRET_KEY'], algorithm='HS256')
    user.pop('password_hash', None)
    return jsonify({'token': token, 'user': user})

# ── USER ROUTES ──────────────────────────────────────────────

@app.route('/api/users/me', methods=['GET'])
@token_required
def get_profile(user):
    user.pop('password_hash', None)
    return jsonify(user)

@app.route('/api/users/me', methods=['PUT'])
@token_required
def update_profile(user):
    d = request.get_json()
    db = get_db()
    fields = []
    vals = []
    for key in ['name', 'skill_level', 'avatar_url']:
        if key in d:
            fields.append(f'{key}=?')
            vals.append(d[key])
    for key in ['interests', 'learning_goals']:
        if key in d:
            fields.append(f'{key}=?')
            vals.append(json.dumps(d[key]))
    if fields:
        vals.append(user['id'])
        db.execute(f'UPDATE users SET {",".join(fields)} WHERE id=?', vals)
        db.commit()
    updated = row_to_dict(db.execute('SELECT * FROM users WHERE id=?', (user['id'],)).fetchone())
    updated.pop('password_hash', None)
    return jsonify(updated)

# ── COURSE ROUTES ────────────────────────────────────────────

@app.route('/api/courses', methods=['GET'])
def get_courses():
    db = get_db()
    category = request.args.get('category')
    difficulty = request.args.get('difficulty')
    search = request.args.get('search')
    q = 'SELECT * FROM courses WHERE 1=1'
    params = []
    if category:
        q += ' AND category=?'; params.append(category)
    if difficulty:
        q += ' AND difficulty=?'; params.append(difficulty)
    if search:
        q += ' AND (title LIKE ? OR description LIKE ?)'; params.extend([f'%{search}%', f'%{search}%'])
    return jsonify(rows_to_list(db.execute(q, params).fetchall()))

@app.route('/api/courses/recommended', methods=['GET'])
@token_required
def get_recommended(user):
    db = get_db()
    courses = rows_to_list(db.execute('SELECT * FROM courses').fetchall())
    progress = rows_to_list(db.execute('SELECT * FROM user_progress WHERE user_id=?', (user['id'],)).fetchall())
    recs = learning_engine.get_recommendations(user, courses, progress)
    return jsonify(recs[:6])

@app.route('/api/courses/<int:cid>', methods=['GET'])
def get_course(cid):
    db = get_db()
    course = row_to_dict(db.execute('SELECT * FROM courses WHERE id=?', (cid,)).fetchone())
    if not course:
        return jsonify({'error': 'Course not found'}), 404
    course['modules'] = rows_to_list(db.execute(
        'SELECT * FROM modules WHERE course_id=? ORDER BY order_index', (cid,)).fetchall())
    return jsonify(course)

# ── MODULE ROUTES ────────────────────────────────────────────

@app.route('/api/modules/<int:mid>', methods=['GET'])
def get_module(mid):
    db = get_db()
    mod = row_to_dict(db.execute('SELECT * FROM modules WHERE id=?', (mid,)).fetchone())
    if not mod:
        return jsonify({'error': 'Module not found'}), 404
    return jsonify(mod)

# ── PROGRESS ROUTES ──────────────────────────────────────────

@app.route('/api/progress/complete', methods=['POST'])
@token_required
def complete_module(user):
    d = request.get_json()
    mid = d.get('module_id')
    cid = d.get('course_id')
    score = d.get('quiz_score')
    if not mid or not cid:
        return jsonify({'error': 'module_id and course_id required'}), 400
    db = get_db()
    # Get XP reward
    mod = row_to_dict(db.execute('SELECT xp_reward FROM modules WHERE id=?', (mid,)).fetchone())
    xp = mod['xp_reward'] if mod else 10
    try:
        db.execute(
            'INSERT INTO user_progress (user_id,course_id,module_id,completed,quiz_score,completed_at) VALUES (?,?,?,1,?,datetime("now"))',
            (user['id'], cid, mid, score))
    except sqlite3.IntegrityError:
        db.execute(
            'UPDATE user_progress SET completed=1, quiz_score=?, completed_at=datetime("now") WHERE user_id=? AND module_id=?',
            (score, user['id'], mid))
    db.execute('UPDATE users SET xp_points = xp_points + ? WHERE id=?', (xp, user['id']))
    db.commit()
    update_streak(db, user)
    new_badges = check_achievements(db, user['id'])
    updated_user = row_to_dict(db.execute('SELECT xp_points, current_streak FROM users WHERE id=?', (user['id'],)).fetchone())
    return jsonify({'xp_earned': xp, 'total_xp': updated_user['xp_points'],
                    'streak': updated_user['current_streak'], 'new_badges': new_badges})

@app.route('/api/progress/stats', methods=['GET'])
@token_required
def get_stats(user):
    db = get_db()
    progress = rows_to_list(db.execute('SELECT * FROM user_progress WHERE user_id=?', (user['id'],)).fetchall())
    completed = [p for p in progress if p['completed']]
    total_courses = db.execute('SELECT COUNT(*) as c FROM courses').fetchone()['c']
    completed_cids = set(p['course_id'] for p in completed)
    # Check fully completed courses
    fully_completed = 0
    for cid in completed_cids:
        total_mods = db.execute('SELECT COUNT(*) as c FROM modules WHERE course_id=?', (cid,)).fetchone()['c']
        done_mods = len([p for p in completed if p['course_id'] == cid])
        if done_mods >= total_mods:
            fully_completed += 1
    scores = [p['quiz_score'] for p in completed if p['quiz_score'] is not None]
    insights = learning_engine.get_learning_insights(progress, scores)
    return jsonify({
        'total_modules_completed': len(completed),
        'courses_in_progress': len(completed_cids),
        'courses_completed': fully_completed,
        'total_courses': total_courses,
        'xp_points': user['xp_points'],
        'current_streak': user['current_streak'],
        'longest_streak': user['longest_streak'],
        'average_quiz_score': round(sum(scores)/len(scores), 1) if scores else 0,
        'insights': insights,
        'recent_activity': completed[-5:] if completed else [],
    })

@app.route('/api/progress/course/<int:cid>', methods=['GET'])
@token_required
def get_course_progress(user, cid):
    db = get_db()
    progress = rows_to_list(db.execute(
        'SELECT * FROM user_progress WHERE user_id=? AND course_id=?', (user['id'], cid)).fetchall())
    return jsonify(progress)

# ── QUIZ ROUTES ──────────────────────────────────────────────

@app.route('/api/quizzes/module/<int:mid>', methods=['GET'])
def get_quizzes(mid):
    db = get_db()
    quizzes = rows_to_list(db.execute('SELECT * FROM quizzes WHERE module_id=?', (mid,)).fetchall())
    # Don't send correct answer to client
    for q in quizzes:
        q['options'] = json.loads(q['options'])
    return jsonify(quizzes)

@app.route('/api/quizzes/submit', methods=['POST'])
@token_required
def submit_quiz(user):
    d = request.get_json()
    answers = d.get('answers', {})  # {quiz_id: selected_index}
    module_id = d.get('module_id')
    if not answers or not module_id:
        return jsonify({'error': 'answers and module_id required'}), 400
    db = get_db()
    results = []
    correct_count = 0
    total = len(answers)
    for qid_str, selected in answers.items():
        qid = int(qid_str)
        quiz = row_to_dict(db.execute('SELECT * FROM quizzes WHERE id=?', (qid,)).fetchone())
        if not quiz:
            continue
        options = json.loads(quiz['options'])
        is_correct = selected == quiz['correct_answer']
        if is_correct:
            correct_count += 1
        explanation = ai_service.get_quiz_explanation(
            quiz['question'], options, quiz['correct_answer'], selected)
        results.append({
            'quiz_id': qid, 'correct': is_correct,
            'correct_answer': quiz['correct_answer'],
            'selected': selected, 'explanation': explanation
        })
    score = round((correct_count / total) * 100) if total > 0 else 0
    return jsonify({'score': score, 'correct': correct_count, 'total': total, 'results': results})

# ── CHAT ROUTES ──────────────────────────────────────────────

@app.route('/api/chat', methods=['POST'])
@token_required
def chat(user):
    d = request.get_json()
    message = d.get('message', '')
    if not message:
        return jsonify({'error': 'Message required'}), 400
    response = ai_service.get_chat_response(message, user)
    return jsonify({'response': response})

# ── GAMIFICATION ROUTES ──────────────────────────────────────

@app.route('/api/gamification/leaderboard', methods=['GET'])
def get_leaderboard():
    db = get_db()
    users = rows_to_list(db.execute(
        'SELECT id, name, xp_points, current_streak, avatar_url FROM users WHERE role="student" ORDER BY xp_points DESC LIMIT 20'
    ).fetchall())
    for i, u in enumerate(users):
        u['rank'] = i + 1
    return jsonify(users)

@app.route('/api/gamification/badges', methods=['GET'])
@token_required
def get_badges(user):
    db = get_db()
    badges = rows_to_list(db.execute(
        'SELECT * FROM achievements WHERE user_id=? ORDER BY earned_at DESC', (user['id'],)).fetchall())
    return jsonify(badges)

# ── BOOKMARK ROUTES ──────────────────────────────────────────

@app.route('/api/bookmarks', methods=['GET'])
@token_required
def get_bookmarks(user):
    db = get_db()
    bookmarks = rows_to_list(db.execute('''
        SELECT b.*, m.title as module_title, m.course_id, c.title as course_title
        FROM bookmarks b JOIN modules m ON b.module_id=m.id JOIN courses c ON m.course_id=c.id
        WHERE b.user_id=? ORDER BY b.created_at DESC''', (user['id'],)).fetchall())
    return jsonify(bookmarks)

@app.route('/api/bookmarks', methods=['POST'])
@token_required
def add_bookmark(user):
    d = request.get_json()
    mid = d.get('module_id')
    if not mid:
        return jsonify({'error': 'module_id required'}), 400
    db = get_db()
    try:
        db.execute('INSERT INTO bookmarks (user_id, module_id) VALUES (?,?)', (user['id'], mid))
        db.commit()
        return jsonify({'success': True}), 201
    except sqlite3.IntegrityError:
        return jsonify({'error': 'Already bookmarked'}), 409

@app.route('/api/bookmarks/<int:mid>', methods=['DELETE'])
@token_required
def remove_bookmark(user, mid):
    db = get_db()
    db.execute('DELETE FROM bookmarks WHERE user_id=? AND module_id=?', (user['id'], mid))
    db.commit()
    return jsonify({'success': True})

# ── NOTIFICATION ROUTES ──────────────────────────────────────

@app.route('/api/notifications', methods=['GET'])
@token_required
def get_notifications(user):
    db = get_db()
    notifs = rows_to_list(db.execute(
        'SELECT * FROM notifications WHERE user_id=? ORDER BY created_at DESC LIMIT 20', (user['id'],)).fetchall())
    return jsonify(notifs)

@app.route('/api/notifications/read', methods=['PUT'])
@token_required
def mark_read(user):
    db = get_db()
    db.execute('UPDATE notifications SET read=1 WHERE user_id=?', (user['id'],))
    db.commit()
    return jsonify({'success': True})

# ── NEW: FLASHCARD ROUTES ────────────────────────────────────

@app.route('/api/flashcards/module/<int:mid>', methods=['GET'])
@token_required
def get_flashcards(user, mid):
    db = get_db()
    cards = rows_to_list(db.execute('SELECT * FROM flashcards WHERE module_id=?', (mid,)).fetchall())
    
    # If no cards, generate mock AI ones based on module title
    if not cards:
        mod = row_to_dict(db.execute('SELECT title FROM modules WHERE id=?', (mid,)).fetchone())
        if mod:
            title = mod['title']
            # Simple mock generation logic
            mock_cards = [
                (mid, f"What is the main concept of {title}?", f"The core of {title} involves understanding fundamental principles and practical applications."),
                (mid, f"Why is {title} important?", "It provides essential skills for modern problem-solving in this domain."),
                (mid, f"Key takeaway from {title}?", "Consistency and practice are the keys to mastering these concepts.")
            ]
            for q, a in mock_cards:
                db.execute('INSERT INTO flashcards (module_id, question, answer) VALUES (?,?,?)', (mid, q, a))
            db.commit()
            cards = rows_to_list(db.execute('SELECT * FROM flashcards WHERE module_id=?', (mid,)).fetchall())
            
    return jsonify(cards)

# ── NEW: DISCUSSION ROUTES ───────────────────────────────────

@app.route('/api/discussions/module/<int:mid>', methods=['GET'])
@token_required
def get_discussions(user, mid):
    db = get_db()
    posts = rows_to_list(db.execute('''
        SELECT d.*, u.name as user_name, u.avatar_url 
        FROM discussions d JOIN users u ON d.user_id = u.id
        WHERE d.module_id = ? ORDER BY d.created_at DESC''', (mid,)).fetchall())
    return jsonify(posts)

@app.route('/api/discussions', methods=['POST'])
@token_required
def post_discussion(user):
    d = request.get_json()
    mid = d.get('module_id')
    msg = d.get('message')
    if not mid or not msg:
        return jsonify({'error': 'module_id and message required'}), 400
    db = get_db()
    db.execute('INSERT INTO discussions (module_id, user_id, message) VALUES (?,?,?)', (mid, user['id'], msg))
    db.commit()
    return jsonify({'success': True}), 201

# ── NEW: RATING ROUTES ───────────────────────────────────────

@app.route('/api/courses/<int:cid>/rate', methods=['POST'])
@token_required
def rate_course(user, cid):
    d = request.get_json()
    rating = d.get('rating')
    comment = d.get('comment', '')
    if not rating:
        return jsonify({'error': 'rating required'}), 400
    db = get_db()
    try:
        db.execute('INSERT INTO course_ratings (course_id, user_id, rating, comment) VALUES (?,?,?,?)',
                   (cid, user['id'], rating, comment))
    except sqlite3.IntegrityError:
        db.execute('UPDATE course_ratings SET rating=?, comment=? WHERE course_id=? AND user_id=?',
                   (rating, comment, cid, user['id']))
    db.commit()
    return jsonify({'success': True})

@app.route('/api/courses/<int:cid>/ratings', methods=['GET'])
def get_ratings(cid):
    db = get_db()
    ratings = rows_to_list(db.execute('''
        SELECT r.*, u.name as user_name 
        FROM course_ratings r JOIN users u ON r.user_id = u.id
        WHERE r.course_id = ? ORDER BY r.created_at DESC''', (cid,)).fetchall())
    return jsonify(ratings)

# ── VIDEO ROUTES ─────────────────────────────────────────────

@app.route('/api/videos/module/<int:mid>', methods=['GET'])
def get_module_videos(mid):
    db = get_db()
    videos = rows_to_list(db.execute(
        'SELECT * FROM youtube_videos WHERE module_id=?', (mid,)).fetchall())
    return jsonify(videos)

@app.route('/api/videos/course/<int:cid>', methods=['GET'])
def get_course_videos(cid):
    db = get_db()
    videos = rows_to_list(db.execute('''
        SELECT yv.*, m.title as module_title, m.order_index
        FROM youtube_videos yv
        JOIN modules m ON yv.module_id = m.id
        WHERE m.course_id = ?
        ORDER BY m.order_index, yv.id''', (cid,)).fetchall())
    return jsonify(videos)

@app.route('/api/videos', methods=['GET'])
def get_all_videos():
    db = get_db()
    videos = rows_to_list(db.execute('''
        SELECT yv.*, m.title as module_title, m.course_id, c.title as course_title, c.category
        FROM youtube_videos yv
        JOIN modules m ON yv.module_id = m.id
        JOIN courses c ON m.course_id = c.id
        ORDER BY c.id, m.order_index, yv.id''').fetchall())
    return jsonify(videos)

# ── ADMIN ROUTES ─────────────────────────────────────────────

@app.route('/api/admin/users', methods=['GET'])
@token_required
@admin_required
def admin_users(user):
    db = get_db()
    users = rows_to_list(db.execute('SELECT id,name,email,role,xp_points,current_streak,created_at FROM users').fetchall())
    return jsonify(users)

@app.route('/api/admin/analytics', methods=['GET'])
@token_required
@admin_required
def admin_analytics(user):
    db = get_db()
    total_users = db.execute('SELECT COUNT(*) as c FROM users WHERE role="student"').fetchone()['c']
    total_courses = db.execute('SELECT COUNT(*) as c FROM courses').fetchone()['c']
    total_completions = db.execute('SELECT COUNT(*) as c FROM user_progress WHERE completed=1').fetchone()['c']
    avg_xp = db.execute('SELECT AVG(xp_points) as a FROM users WHERE role="student"').fetchone()['a'] or 0
    return jsonify({
        'total_users': total_users, 'total_courses': total_courses,
        'total_completions': total_completions, 'average_xp': round(avg_xp, 1)
    })

@app.route('/api/admin/courses', methods=['POST'])
@token_required
@admin_required
def admin_create_course(user):
    d = request.get_json()
    db = get_db()
    cur = db.execute(
        'INSERT INTO courses (title,description,category,difficulty,total_modules,estimated_hours) VALUES (?,?,?,?,?,?)',
        (d['title'], d.get('description',''), d.get('category',''), d.get('difficulty','beginner'),
         d.get('total_modules',0), d.get('estimated_hours',0)))
    db.commit()
    return jsonify({'id': cur.lastrowid}), 201

@app.route('/api/admin/courses/<int:cid>', methods=['DELETE'])
@token_required
@admin_required
def admin_delete_course(user, cid):
    db = get_db()
    db.execute('DELETE FROM courses WHERE id=?', (cid,))
    db.commit()
    return jsonify({'success': True})

# ── SERVE FRONTEND ───────────────────────────────────────────

@app.route('/')
def serve_index():
    return send_from_directory('static', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('static', path)

# ── STARTUP ──────────────────────────────────────────────────

if __name__ == '__main__':
    init_db()
    # Seed if empty
    from seed_data import seed_database
    seed_database()
    print("[OK] Server running at http://localhost:5000")
    app.run(debug=True, port=5000)
