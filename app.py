from flask import Flask, render_template,request, session, redirect, url_for
import sqlite3
import logging
import os
from datetime import timedelta
from werkzeug.security import generate_password_hash, check_password_hash

app=Flask(__name__)
#session management
app.config["SECRET_KEY"]=os.environ["SECRET_KEY"]
app.config["PERMANENT_SESSION_LIFETIME"] = timedelta(minutes=30)
app.config["SESSION_REFRESH_EACH_REQUEST"] = True

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("security.log"),
        logging.StreamHandler()
    ],
    force=True
)

#Create the SQLite database
conn=sqlite3.connect("securefin.db")

conn.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        username TEXT NOT NULL UNIQUE,
        password_hash TEXT NOT NULL,
        role TEXT NOT NULL DEFAULT 'customer'
        )
    """)

conn.commit()
conn.close()

#Homepage function
@app.route("/")
def home():
    return render_template("home.html")

#Registration function
@app.route("/register",methods=["GET","POST"])
def register():
    if request.method=="POST":
        username=request.form.get("username")
        password=request.form.get("password")
    
        #check for empty username or password
        if not username or not password:
            logging.warning("Registration rejected: missing required field")
            return render_template("register.html",message="Please fill in all required fields.")
        #check username length
        elif not 8<=len(username)<=15:
            logging.warning("Registration rejected: invalid username length")
            return render_template("register.html",message="Username must contain 8 to 15 characters.")
        #check username characters
        elif not username.isalnum():
            logging.warning("Registration rejected: invalid username characters")
            return render_template("register.html",message="Username must contain only letters and numbers.")
        #check whether username already exists
        conn = None
        try:
            conn = sqlite3.connect("securefin.db")
            existing_user = conn.execute(
                "SELECT id FROM users WHERE username = ?", (username,)
            ).fetchone()

        except sqlite3.Error:
            logging.error("Username availability check failed")
            return render_template("register.html", message="Registration failed. Please try again later.")

        finally:
            if conn is not None:
                conn.close()

        if existing_user:
            logging.warning("Registration rejected: duplicate username")
            return render_template("register.html", message="Username already exists. Please choose another username.")
        
        #check password requirements
        elif not 15 <= len(password) <= 64:
            logging.warning("Registration rejected: invalid password length")
            return render_template("register.html", message="Password must contain 15 to 64 characters.")
        
        password_hash=generate_password_hash(password, method="scrypt:131072:8:1")
        
        conn = None
        try:
            conn = sqlite3.connect("securefin.db")
            conn.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, password_hash))
            conn.commit()
            logging.info("Registration successful")
            return render_template("register.html", message="Registration successful. You may now log in.")

        except sqlite3.IntegrityError:
            logging.warning("Registration rejected: duplicate username")
            return render_template("register.html", message="Username already exists. Please choose another username.")
        
        except sqlite3.Error:
            logging.error("Registration failed: database error")
            return render_template("register.html", message="Registration failed. Please try again later.")
        
        finally:
            if conn is not None:
                conn.close()
                
    return render_template("register.html")

#Login function
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        #check for empty fields
        if not username or not password:
            logging.warning("Login failed: missing required fields")
            return render_template("login.html", message="Please fill in all required fields.")
        elif (not 8 <= len(username) <= 15
              or not username.isalnum()
              or len(password) > 64):
            logging.warning("Login failed: invalid input format")
            return render_template("login.html", message="Invalid username or password.")

        #retrieve existing user
        conn = None
        try:
            conn = sqlite3.connect("securefin.db")
            user = conn.execute(
                "SELECT id, username, password_hash, role FROM users WHERE username = ?", (username,)
            ).fetchone()

        except sqlite3.Error:
            logging.error("Login failed: database error")
            return render_template("login.html", message="Login failed. Please try again later.")

        finally:
            if conn is not None:
                conn.close()

        #verify username and password
        if user is None or not check_password_hash(user[2], password):
            logging.warning("Login failed: invalid credentials")
            return render_template("login.html", message="Invalid username or password.")

        #successful login
        session.clear()
        session.permanent = True
        session["user_id"] = user[0]
        session["username"] = user[1]
        session["role"] = user[3]
        
        #redirect based on user role
        if user[3] == "admin":
            logging.info(
                "Login successful: user_id=%s, role=%s, method=password",
                user[0], user[3]
                )
            return redirect(url_for("admin"))
        elif user[3] == "customer":
            logging.info(
                "Login successful: user_id=%s, role=%s, method=password",
                user[0], user[3]
            )
            return redirect(url_for("dashboard"))
        else:
            logging.warning("Login rejected: invalid user role")
            session.clear()
            return "Access denied.", 403        

    return render_template("login.html")

#Customer dashboard function
@app.route("/dashboard")
def dashboard():
    if not session.get("user_id"):
        logging.warning("Unauthenticated access attempt: customer dashboard")
        return redirect(url_for("login"))

    if session.get("role") != "customer":
        logging.warning("Unauthorised access attempt: customer dashboard, user_id=%s, role=%s",
                        session.get("user_id"), session.get("role")
                        )
        return "Access denied.", 403

    return render_template("dashboard.html", username=session.get("username"))

#Admin dashboard function
@app.route("/admin")
def admin():
    if not session.get("user_id"):
        logging.warning("Unauthenticated access attempt: administrator dashboard")
        return redirect(url_for("login"))

    if session.get("role") != "admin":
        logging.warning("Unauthorised access attempt: administrator dashboard, user_id=%s, role=%s",
        session.get("user_id"), session.get("role")
)
        return "Access denied.", 403

    return render_template("admin.html", username=session.get("username"))

#Logout function
@app.route("/logout")
def logout():
    logging.info("Logout: user_id=%s, role=%s",
        session.get("user_id"), session.get("role")
    )
    session.clear()
    return redirect(url_for("login"))

#Internal server error handler
@app.errorhandler(500)
def internal_server_error(error):
    logging.error("Unexpected internal server error")
    return "An unexpected error occurred. Please try again later.", 500

if __name__=="__main__":
    app.run(debug=False)
