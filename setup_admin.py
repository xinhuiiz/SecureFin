import sqlite3
import logging
from getpass import getpass
from werkzeug.security import generate_password_hash

logging.basicConfig(
    filename="security.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

#Collect administrator credentials
username = input("Enter administrator username: ")
password = getpass("Enter administrator password: ")
confirm_password = getpass("Confirm administrator password: ")

#Check for empty username or password
if not username or not password:
    logging.warning("Administrator registration rejected: missing required fields")
    print("Please fill in all required fields.")
    raise SystemExit(1)

#Check username length
elif not 8 <= len(username) <= 15:
    logging.warning("Administrator registration rejected: invalid username length")
    print("Username must contain 8 to 15 characters.")
    raise SystemExit(1)

#Check username characters
elif not username.isalnum():
    logging.warning("Administrator registration rejected: invalid username characters")
    print("Username must contain only letters and numbers.")
    raise SystemExit(1)

#Check password requirements
elif not 15 <= len(password) <= 64:
    logging.warning("Administrator registration rejected: invalid password length")
    print("Password must contain 15 to 64 characters.")
    raise SystemExit(1)
    
#Check password confirmation
if password != confirm_password:
    logging.warning("Administrator registration rejected: passwords do not match")
    print("Passwords do not match.")
    raise SystemExit(1)
    
#Hash administrator password
password_hash = generate_password_hash(password, method="scrypt:131072:8:1")

#Insert administrator account into database
conn = None

try:
    conn = sqlite3.connect("securefin.db")

    conn.execute(
        "INSERT INTO users (username, password_hash, role) VALUES (?, ?, ?)",
        (username, password_hash, "admin")
    )

    conn.commit()
    logging.info("Administrator account created successfully")
    print("Administrator account created successfully.")

except sqlite3.IntegrityError:
    logging.warning("Administrator registration rejected: duplicate username")
    print("Username already exists.")
    raise SystemExit(1)

except sqlite3.Error:
    logging.error("Administrator account creation failed: database error")
    print("Administrator account creation failed. Please try again later.")
    raise SystemExit(1)

finally:
    if conn is not None:
        conn.close()