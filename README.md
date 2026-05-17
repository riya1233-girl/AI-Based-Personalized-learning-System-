# AI Personalized Learning System

An intelligent, modern learning platform that adapts to each student's pace, strengths, and weaknesses.

## Features

- **User Authentication** — Secure signup/login with JWT tokens
- **AI Chat Tutor** — Integrated chatbot for real-time learning help
- **Personalized Recommendations** — Rule-based engine adapts to your interests and skill level
- **Interactive Quizzes** — With AI-generated explanations for incorrect answers
- **Progress Dashboard** — Charts, streak tracking, XP points, and insights
- **Gamification** — Badges, XP system, leaderboard, daily streaks
- **Course Modules** — Structured lessons with rich text content
- **Bookmarks** — Save modules for later
- **Admin Panel** — Manage users, courses, view analytics
- **Dark/Light Mode** — Toggle between themes
- **Responsive Design** — Works on mobile and desktop

## Tech Stack

| Layer    | Technology                     |
|----------|-------------------------------|
| Frontend | HTML + Tailwind CSS + Vanilla JS |
| Backend  | Python Flask                   |
| Database | SQLite                         |
| AI       | Mock AI Service (no API key needed) |
| Charts   | Chart.js                       |

## Quick Start

### 1. Install Dependencies
```bash
pip install flask flask-cors PyJWT
```

### 2. Run the Server
```bash
cd Project
python app.py
```

### 3. Open in Browser
Navigate to **http://localhost:5000**

## Demo Credentials

| Role    | Email            | Password  |
|---------|-----------------|-----------|
| Admin   | admin@learn.com | admin123  |

Or create a new student account via the Sign Up page.

## Project Structure

```
Project/
├── app.py                  # Flask backend (API + static file server)
├── ai_service.py           # Mock AI chat & quiz explanations
├── learning_engine.py      # Course recommendation engine
├── seed_data.py            # Sample courses, modules, quizzes
├── requirements.txt        # Python dependencies
├── learning_platform.db    # SQLite database (auto-created)
├── static/                 # Frontend
│   ├── index.html          # SPA shell
│   ├── css/styles.css      # Premium custom styles
│   └── js/
│       ├── app.js          # SPA router & main logic
│       ├── api.js          # API client
│       ├── store.js        # State management
│       └── pages/          # Page renderers
│           ├── home.js
│           ├── login.js
│           ├── dashboard.js
│           ├── courses.js
│           ├── courseView.js
│           ├── quiz.js
│           ├── profile.js
│           ├── leaderboard.js
│           └── admin.js
└── README.md
```

## API Endpoints

| Method | Endpoint                  | Description                |
|--------|--------------------------|----------------------------|
| POST   | /api/auth/signup          | Register new user          |
| POST   | /api/auth/login           | Login, returns JWT         |
| GET    | /api/users/me             | Get profile                |
| PUT    | /api/users/me             | Update profile             |
| GET    | /api/courses              | List courses (filterable)  |
| GET    | /api/courses/recommended  | AI recommendations         |
| GET    | /api/courses/:id          | Course with modules        |
| GET    | /api/modules/:id          | Module content             |
| POST   | /api/progress/complete    | Mark module complete       |
| GET    | /api/progress/stats       | User statistics            |
| GET    | /api/quizzes/module/:id   | Get quiz questions         |
| POST   | /api/quizzes/submit       | Submit quiz answers        |
| POST   | /api/chat                 | AI Chat Tutor              |
| GET    | /api/gamification/leaderboard | XP leaderboard        |
| GET    | /api/gamification/badges  | User badges                |
| GET/POST/DELETE | /api/bookmarks   | Manage bookmarks           |
| GET    | /api/notifications        | User notifications         |
| GET    | /api/admin/users          | Admin: user list           |
| GET    | /api/admin/analytics      | Admin: platform stats      |
| POST/DELETE | /api/admin/courses   | Admin: manage courses      |

## Sample Content

The database is seeded with 6 courses:
1. Introduction to Python Programming (Beginner)
2. Cybersecurity Fundamentals (Beginner)
3. Machine Learning Basics (Intermediate)
4. Web Development with JavaScript (Beginner)
5. Advanced AI & Deep Learning (Advanced)
6. Data Science with Python (Intermediate)

Each course has 4 modules with quizzes.
