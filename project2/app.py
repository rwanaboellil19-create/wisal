from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "wisal_secret_key"

def get_db():
    connection = sqlite3.connect("wisal.db")
    connection.row_factory = sqlite3.Row
    return connection

# =================== الرئيسية ===================
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

# =================== التسجيل ===================
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        gender = request.form.get("gender")
        age = request.form.get("age")

        connection = get_db()
        cursor = connection.cursor()

        try:
            cursor.execute("""
                INSERT INTO users(name, email, password, gender, age)
                VALUES(?,?,?,?,?)
            """, (name, email, password, gender, age))
            connection.commit()
        except sqlite3.IntegrityError:
            connection.close()
            return "هذا البريد الإلكتروني مستخدم بالفعل."

        connection.close()
        return redirect("/login")

    return render_template("register.html")

# =================== تسجيل الدخول ===================
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        connection = get_db()
        cursor = connection.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )
        user = cursor.fetchone()
        connection.close()

        if user:
            session["username"] = user["name"]
            session["email"] = user["email"]
            return redirect("/dashboard")

        return "البريد الإلكتروني أو كلمة المرور غير صحيحة"

    return render_template("login.html")

# =================== Dashboard ===================
@app.route("/dashboard")
def dashboard():
    if "username" not in session:
        return redirect("/login")

    username = session["username"]
    connection = get_db()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT activity, points FROM activities WHERE username=?",
        (username,)
    )
    activities = cursor.fetchall()
    total_points = 0
    for row in activities:
        total_points += row["points"]

    cursor.execute(
        "SELECT * FROM parents WHERE username=?",
        (username,)
    )
    parents = cursor.fetchone()

    cursor.execute(
        "SELECT * FROM relatives WHERE username=? ORDER BY id DESC LIMIT 3",
        (username,)
    )
    relatives = cursor.fetchall()

    cursor.execute(
        "SELECT COUNT(*) as count FROM relatives WHERE username=?",
        (username,)
    )
    relatives_count = cursor.fetchone()["count"]

    connection.close()

    return render_template(
        "dashboard.html",
        username=username,
        activities=activities,
        points=total_points,
        parents=parents,
        relatives=relatives,
        relatives_count=relatives_count
    )

# =================== حفظ الوالدين ===================
@app.route("/save_parents", methods=["POST"])
def save_parents():
    if "username" not in session:
        return redirect("/login")

    father = request.form.get("father")
    father_status = request.form.get("fatherStatus")
    mother = request.form.get("mother")
    mother_status = request.form.get("motherStatus")
    username = session["username"]

    connection = get_db()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM parents WHERE username=?", (username,))
    cursor.execute("""
        INSERT INTO parents(username, father_name, father_status, mother_name, mother_status)
        VALUES(?,?,?,?,?)
    """, (username, father, father_status, mother, mother_status))

    connection.commit()
    connection.close()
    return redirect("/dashboard")

# =================== حفظ الأقارب ===================
@app.route("/save_relative", methods=["POST"])
def save_relative():
    if "username" not in session:
        return redirect("/login")

    name = request.form.get("name")
    relation = request.form.get("relation")
    last_visit = request.form.get("date")
    username = session["username"]

    connection = get_db()
    cursor = connection.cursor()
    cursor.execute("""
        INSERT INTO relatives(username, name, relation, last_visit)
        VALUES(?,?,?,?)
    """, (username, name, relation, last_visit))

    connection.commit()
    connection.close()
    return redirect("/relatives")

# =================== المهام ===================
@app.route("/tasks")
def tasks():
    if "username" not in session:
        return redirect("/login")
    return render_template("tasks.html")

@app.route("/complete_task", methods=["POST"])
def complete_task():
    if "username" not in session:
        return "يجب تسجيل الدخول أولاً", 401

    activity = request.form.get("activity")
    points = int(request.form.get("points", 10))

    connection = get_db()
    cursor = connection.cursor()
    cursor.execute(
        "INSERT INTO activities(username, activity, points) VALUES(?,?,?)",
        (session["username"], activity, points)
    )
    connection.commit()
    connection.close()
    return "تم الحفظ", 200

# =================== الصفحات الأخرى ===================
@app.route("/parents")
def parents():
    if "username" not in session:
        return redirect("/login")
    
    connection = get_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM parents WHERE username=?", (session["username"],))
    parents_data = cursor.fetchone()
    connection.close()
    return render_template("parents.html", parents=parents_data)

@app.route("/relatives")
def relatives():
    if "username" not in session:
        return redirect("/login")
    
    connection = get_db()
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM relatives WHERE username=? ORDER BY id DESC", (session["username"],))
    relatives_list = cursor.fetchall()
    connection.close()
    return render_template("relatives.html", relatives=relatives_list)

@app.route("/tree")
def tree():
    if "username" not in session:
        return redirect("/login")
    
    connection = get_db()
    cursor = connection.cursor()
    cursor.execute(
        "SELECT SUM(points) as total FROM activities WHERE username=?",
        (session["username"],)
    )
    result = cursor.fetchone()
    total_points = result["total"] if result["total"] else 0
    connection.close()
    return render_template("tree.html", points=total_points)

@app.route("/achievements")
def achievements():
    if "username" not in session:
        return redirect("/login")
    
    connection = get_db()
    cursor = connection.cursor()
    cursor.execute(
        "SELECT SUM(points) as total FROM activities WHERE username=?",
        (session["username"],)
    )
    result = cursor.fetchone()
    total_points = result["total"] if result["total"] else 0
    connection.close()
    return render_template("achievements.html", points=total_points)

@app.route("/profile")
def profile():
    if "username" not in session:
        return redirect("/login")
    
    connection = get_db()
    cursor = connection.cursor()
    cursor.execute(
        "SELECT SUM(points) as total FROM activities WHERE username=?",
        (session["username"],)
    )
    result = cursor.fetchone()
    total_points = result["total"] if result["total"] else 0
    connection.close()
    
    return render_template(
        "profile.html",
        username=session.get("username"),
        email=session.get("email"),
        points=total_points
    )

@app.route("/notifications")
def notifications():
    return render_template("notifications.html")

@app.route("/settings")
def settings():
    return render_template("settings.html")

# =================== تسجيل الخروج ===================
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# =================== 404 ===================
@app.errorhandler(404)
def page_not_found(error):
    return render_template("404.html"), 404

# =================== تشغيل ===================
if __name__ == "__main__":
    app.run(debug=True)