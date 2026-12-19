## SecureFin - User Authentication and Authorisation Module

## 1. Project Overview

The SecureFin User Authentication and Authorisation Module is a secure software component developed for SecureFin Sdn. Bhd., a fintech startup preparing to launch an online customer portal that handles personal data, authentication and financial transactions.

The primary purpose of this module is to verify users' identities and enforce access permissions according to their assigned roles, preventing unauthorised access and privilege escalation.

The scope of the prototype covers customer registration, administrator account provisioning, user authentication, password storage, session management, role-based access control and security event logging. The intended users are customers and administrators, with different access permissions assigned to each role. Financial transaction processing and payment management are outside the scope of this prototype.

The prototype incorporates security mechanisms aligned with selected OWASP Application Security Verification Standard (ASVS) 5.0.0 requirements, including:
- Input validation
- Output encoding
- Parameterised database queries
- Secure password storage
- Secure error handling
- Secure logging
- Session management
- Role-based access control (RBAC)

This application serves as an academic prototype to demonstrate the practical application of secure software design and implementation principles. It is not intended to be a production-ready fintech application and requires further security testing and improvements before real-world deployment.


## 2. Core Functionalities

(a) Customers - It allows customers to register or create accounts using a unique username and a password that satisfies the input validation requirements. 

(b) Administrator Account - It allows a trusted system operator to create administrator account through a different python script rather than sharing the same page as the public registration page.

(c) User authentication - It verifies the access credentials against the stored usernames and password in the SQL database before giving authenticated access to the dashboard.

(d) Role-Based access control - It restircted the access to protect different resoruces or information accoridng to the users' assigned role. 

(e) Cusotmer dashboard - It rovides an interface accessible only to the authenticated customers.

(f) Administrator dashboard - It provides an interface accessible only to the authenticated administrators only. 

(g) Session management - It will maintain the entire authenticated user session using signed session cookies for a 30 minutes until it will refresh and users will have to log in again.

(h) Log out - It allows users to terminate their session and return to the login page.

(i) Security logging event - It records the security-related event such as registration, successful or failed authentication, unauthorized access attempts and logouts. 

(j) Secure error handling - It handle any applications or database errors when the sensitive system information disclosure is limited. 


## 3. Technologies Used

The technologies used in developing this prototype are as follows:

(a) Python - This is used as the main programming language to develop the backend and implement the said security mechanisms for a basic authentication and authorization prototype module.

(b) Flask - This is used as a microframework to build web applications by handling the logic behind-the-scenes, URL routing, processing the user requests and supports HTTP methods such as GET and POST and session management.

(c) HTML - This is used to develop the interface of the website, which includes the registration, login, dashboards. 

(d) Jinja2 - This is a built in package in Flask, which can do dynamic HTML template rendering and automatic HTML escaping.

(e) SQLite - This is used to store and manage the user accounts usernames, password hashes, and assigned roles. 

(f) Anaconda - This is used as a specialized command prompt to manage the Python environments. 

(g) Spyder - This is the software used to develop and execute the Python scripts written.

(h) Git and GitHub - This is used for source code development history tracking and source code collaboration and hosting. 


## 4. Python Libraries and Dependencies Used

The following include the libraries and dependencies used in the prototype, including the external packages that may require installation or any built-in Python library that requires importing:

(a) Flask (installation required) - For web application functionality and session management.

(b) werkzeug.security (included as a Flask dependency) - For password hashing and verification using scrypt.

(c) jinja2 (included with Flask) - For HTML template rendering and output escaping.

(d) sqlite3 (import required) - For database connection and parameterized SQL queries. 

(e) logging (import required) - For the record of any security events.

(f) os (import required) - For environment variables access and configurations. 

(g) datetime (required to import timedelta) - Used to configure the 30 minutes session limit. 

(h) getpass (no installation required) - To hide admin password when they register their account.

(i) secrets (no installation requried) - To generate a secure random secret key during set up using cryptography. 


## 5. Installation and Setup

## 5.1 Software Installation

Download and install Anaconda Distribution and Spyder if it is not installed yet.

## 5.2 Download and Extract the Source Code / Zipped File

1) Download the SecureFin source code ZIP file.
2) Right click the downloaded ZIP and select Extract All.
3) Select the desired destination folder. 
4) DO NOT MOVE, RENAME, OR REMOVE ANY REQUIRED FILES WITHIN THE EXTRACTED FOLDER. The original folder structure must be MAINTAINED. 

## 5.3 Install the Required Dependencies

1) Open the extracted SecureFin folder in the File Explorer.
2) Click the address bar and copy the folder path.
3) Open Anaconda Prompt. 
4) Navigate the SecureFin folder using the following command:

   cd /d "C:\path\to\SecureFin"

   **Replace the example path above with the actual folder path.

5) Install the necessary Python dependencies using the provided dependency manifest (requirements.txt): 

   python -m pip install -r requirements.txt

OR

Install both Flask and Werkzeug manually: 

   python -m pip install Flask==3.1.2 Werkzeug==3.1.3

Either one installation method can be implemented. 

## 5.4 Secret Key Configuration

1) Open Spyder.
2) Open the app.py file from the extracted SecureFin folder. 
3) Execute the followng commands in the IPython console:

   import os
   import secrets

   os.environ["SECRET_KEY"] = secrets.token_hex(32)

Secret key configuration is used to sign session cookies cryptographically and protect the session information from any unauthorized modification. The generated key is stored within the SECRET_KEY environment variable rather than hardcoding it into the source code. secret.token_hex(32) means it generates a secure random key with 256 bits of randomness cryptographically. Every single local installtation will generate its own key after running the as mentioned in number 3 (under 5.4). However, the secret key must not be disclosed or uploaded to GitHub. Every time you restrart the Spyder Kernel, it will require the environment variable to be configured again. Every time a new key is generated, it will not affect the registered username or credentials but only the existing login sessions.

## 5.5 Running the Application

1) Ensure app.py is opened in Spyder.
2) Ensure that the working directory address bar (top right corner of Spyder) is the extracted SecureFin folder containing the app.py and setup_admin.py and other HTML files.
3) Ensure the SECRET_KEY environment variable is already configured as described in Section 5.4.
4) Finally, execute app.py. 
5) Once the application starts running, the following message should appear:

 * Serving Flask app 'app'
 * Debug mode: off 
 * http://127.0.0.1:5000/

5) Open a web browser and enter the URL as displayed above.
6) Then, the SecureFin homepage should be displayed on the browser. Do keep in mind to keep the Flask Application running when accessing the website. If the URL is not displayed in the Spyder console, open a web browser and copy the address provided above into the browser's address bar. 


## 6. Customer and Administrator Account Setup

## 6.1 Customer Account Registration and Login

1) Access the SecureFin homepage at http://127.0.0.1:5000/.
2) Navigate to the registration page.
3) Enter the customer credentials according to the following requirements:
   - Username (8-15 alphanumeric characters)
   - Password (15-64 characters)
   - If username is taken (as recorded in the database), users must     
     suggest a new username. 
4) Click "Register" to create a customer account. 
5) After successful registration, users may return to the home page and then proceed to the login page.
6) Enter the registered username and password on the login page.
7) Upon successful authentication, the customer will then be automatically redirected to the customer dashboard.
8) Select "Logout" to terminate the ongoing session and return to the login page.

All the accounts created via the registration page are automatically assigned the customer role. Customers are not able to access the administrator dashboard.

## 6.2 Administrator Account Creation and Login

Administrator accounts cannot be created through the publicly available registration page. A separate Python Script (setup_admin.py) is used to create the administrator accounts.

1) Ensure that app.py has been executed at least once to initialize the SQLite database.
2) Open a separate Anaconda Prompt.
3) Navigate the SecureFin folder using the following command:

   cd /d "C:\path\to\SecureFin"

   *Replace the example path above with the actual folder path.

4) Execute the administrator account creation script as follows:

   python setup_admin.py

5) Enter the requested access credentials according to the following requirements:
   - Username (8-15 alphanumeric characters)
   - Password (15-64 characters)
   - Password confirmation must match the entered password

6) Upon successful account creation, administrator may proceed to access the SecureFin login page.

7) Log in using the administrator credentials to access the administrator dashboard.

Note: The password will not be displayed while typing in Anaconda Prompt due to getpass(). Password confirmation is necessary to minimize any accidental typing errors. There is no secret key configuraiton for setup_admin.py. Administrator provisioning should only be performed by trusted system operators. It only needs to be executed when creating a new administrator account. 


## 7. Secruity Configuration

## 7.1 Password Storage
- Hashing Algorithm - scrypt
- Cost parameter (N) - 131072
- Block size (r) - 8
- Parallelisation parameter (p) - 1
- Salting - Automatically generated by Werkzeug
- Storage location - securefin.db
- Password length for new accounts - 64 characters

Newly registered passwords are hashed before being stored in the SQLite database.

## 7.2 Session Management
- Session mechanism - Flask signed session cookies
- Session lifetime - 30 minutes
- Session refresh upon requests - Enabled
- Session data - User ID, username and role
- Logout - Clear current browser session
- Debug mode - Disabled

## 7.3 Access Control
- Uses Role-Based Access Control (RBAC) to separate customer and administrator permissions. 
- Administrator accounts are provisioned separately through setup_admin.py, which should only be executed by trusted system operators. 

## 7.4 Security Logging
- Log file - security.log
- Logging level - INFO and above
- Log format - Timestamp, severity, and event message
- Recorded events - Registration, authentication, input validation falures, unauthorized access, administrator provisioning, logout and errors

Note: It should be restricted to authorized personnel and excluded from public repositories. 

## 7.5 TLS Configuration (Transport Layer Security)
- Current protocol - HTTP
- Server Address - 127.0.0.1
- Port - 5000
- TLS Implementation - Not implemented
- Deployment environment - Local prototype for academic purposes

## 7.6 Troubleshooting
- KeyError: 'SECRET_KEY' (Possible cause: Secret key not configured, follow secret key configuration in Section 5.4.)
- ModuleNotFoundError (Required dependencies are missing, install dependencies using requirements.txt.)
- TemplateNotFound (Missing or misplaced HTML files, ensure all HTML files are located insider the templates file.)
- Website URL not displayed in teh console (Server messages may be redirected to the log file, manually check the log file and enter the browser.)
- Website cannot be accessed (Flask server may not be running, check and restart the console.)
- no such table: users (database is not initialized or incorrect working directory, execute app.py first and verify the working directory.)

## 7.7 Known Limitations
The following limitations have been identified in the current prototype:

- Single-factor authentication without MFA.
- Absence of login rate limiting and account lockout mechanisms.
- Absence of explicit CSRF protection.
- Local HTTP deployment without TLS encryption.
- Absence of server-side session revocation.
- Reliance on trusted system operators for administrator provisioning.
- Absence of tamper-resistant security log storage.

These limitations should be addressed through further security improvements before production deployment. 