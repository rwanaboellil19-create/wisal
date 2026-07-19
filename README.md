# wisal
# 🌿 وِصَال```markdown
# 🌿 وِصَال - Wisal

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![SQLite](https://img.shields.io/badge/SQLite-3.0+-orange.svg)](https://www.sqlite.org/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 📖 About The Project

**Wisal** is a web application designed to encourage honoring parents and maintaining family ties through a daily task system with motivational points, progress tracking, and a "Tree of Righteousness" that grows as the user advances.

---

## ✨ Features

- ✅ **Daily Task System** with motivational points
- 🌳 **Tree of Righteousness** that grows as points increase
- 👨‍👩‍👧 **Parent and Relative Records** management
- 🏆 **Achievement System** to encourage consistency
- 🌙 **Dark Mode** for comfortable viewing
- 📱 **Responsive Design** compatible with all devices

---

## 🛠️ Technologies Used

### Backend
- **Flask** - Web framework
- **SQLite** - Database
- **Jinja2** - Template engine

### Frontend
- **HTML5** - Page structure
- **CSS3** - Styling and design
- **JavaScript** - Interactivity and functionality

---

## 📦 Requirements

```bash
Flask>=2.0.0
sqlite3
```

---

## 🚀 Installation and Setup

### 1. Clone the Repository
```bash
git clone https://github.com/rwanaboeili19-create/wisaal.git
cd wisaal
```

### 3. Install Requirements
```bash
pip install Flask
```

### 4. Create the Database
```python
# Open Python Shell
python
>>> from app import get_db
>>> conn = get_db()
>>> conn.execute('''
... CREATE TABLE IF NOT EXISTS users (
...     id INTEGER PRIMARY KEY AUTOINCREMENT,
...     name TEXT NOT NULL,
...     email TEXT UNIQUE NOT NULL,
...     password TEXT NOT NULL,
...     gender TEXT,
...     age INTEGER
... )
... ''')
>>> conn.execute('''
... CREATE TABLE IF NOT EXISTS parents (
...     id INTEGER PRIMARY KEY AUTOINCREMENT,
...     username TEXT NOT NULL,
...     father_name TEXT,
...     father_status TEXT,
...     mother_name TEXT,
...     mother_status TEXT
... )
... ''')
>>> conn.execute('''
... CREATE TABLE IF NOT EXISTS relatives (
...     id INTEGER PRIMARY KEY AUTOINCREMENT,
...     username TEXT NOT NULL,
...     name TEXT NOT NULL,
...     relation TEXT NOT NULL,
...     last_visit TEXT
... )
... ''')
>>> conn.execute('''
... CREATE TABLE IF NOT EXISTS activities (
...     id INTEGER PRIMARY KEY AUTOINCREMENT,
...     username TEXT NOT NULL,
...     activity TEXT NOT NULL,
...     points INTEGER DEFAULT 10,
...     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
... )
... ''')
>>> conn.commit()
>>> conn.close()
```

### 5. Run the Application
```bash
python app.py
```

### 6. Open Your Browser
```
http://localhost:5000
```

---

## 📁 Project Structure

```
wisaal/
├── app.py                 # Main application file
├── wisal.db              # Database (auto-generated)
├── requirements.txt      # Requirements
├── README.md            # This file
├── static/              # Static files
│   ├── images/          # Images
│   │   ├── wisal.png   # Logo
│   │   ├── user.webp   # User avatar
│   │   ├── tree0.png   # Tree - Level 0
│   │   ├── tree1.png   # Tree - Level 1
│   │   ├── tree2.png   # Tree - Level 2
│   │   ├── tree3.png   # Tree - Level 3
│   │   ├── tree4.png   # Tree - Level 4
│   │   └── tree5.png   # Tree - Level 5
│   └── css/             # CSS files (optional)
└── templates/           # HTML templates
    ├── index.html       # Home page
    ├── about.html       # About page
    ├── register.html    # Registration page
    ├── login.html       # Login page
    ├── dashboard.html   # Dashboard
    ├── tasks.html       # Tasks page
    ├── tree.html        # Tree page
    ├── achievements.html # Achievements page
    ├── parents.html     # Parents page
    ├── relatives.html   # Relatives page
    ├── profile.html     # Profile page
    ├── settings.html    # Settings page
    ├── notifications.html # Notifications
    ├── base.html        # Base template
    └── 404.html         # Error page
```

---

## 🗺️ Routes

| Route | Function |
|-------|----------|
| `/` | Home page |
| `/about` | About page |
| `/register` | Create new account |
| `/login` | Login |
| `/dashboard` | Dashboard |
| `/tasks` | Tasks page |
| `/tree` | Tree of Righteousness |
| `/achievements` | Achievements |
| `/parents` | Parents data |
| `/relatives` | Relatives |
| `/profile` | Profile |
| `/settings` | Settings |
| `/notifications` | Notifications |
| `/logout` | Logout |

---

## 🎯 Points and Levels System

### Tasks and Points
| Task | Points |
|------|--------|
| 📞 Call Mother | 10 |
| 🤲 Pray for Parents | 10 |
| 👨‍👩‍👧 Visit a Relative | 15 |
| 🎁 Give a Gift to Parents | 15 |
| 📖 Read a Surah about Righteousness | 10 |

### Tree Levels
| Level | Points Required | Image |
|-------|-----------------|-------|
| 🫘 Seeds | 0 | tree0.png |
| 🌱 Small Sprout | 10+ | tree1.png |
| 🌿 Green Seedling | 30+ | tree2.png |
| 🌳 Promising Tree | 60+ | tree3.png |
| 🌲 Fruitful Tree | 100+ | tree4.png |
| 🌴 Blessed Tree | 200+ | tree5.png |

---

## 👨‍💻 Developer

- **Rwan Aboeili** - [GitHub](https://github.com/rwanaboeili19-create)

---

## 📜 License

This project is licensed under the [MIT License](LICENSE) - see the LICENSE file for details.

---

## 🤝 Contributing

Contributions are welcome! To contribute:

1. Fork the project
2. Create a new branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 🌟 Special Thanks

- Everyone who contributed to this project
- Everyone who uses this platform to honor their parents

---

**🕌 May this work be accepted and beneficial, and may it help in honoring parents and maintaining family ties.**

---

<div align="center">
  <h3>🌿 وِصَال - Because righteousness is the path to Allah's pleasure</h3>
  <p>Made with ❤️ and ☕</p>
</div>
```

---



