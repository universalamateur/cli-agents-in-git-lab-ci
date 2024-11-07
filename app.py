#!/usr/bin/env python3

import subprocess
from flask import Flask, request, render_template, redirect, url_for, flash, send_file
import datetime
import pytz
import sqlite3
import subprocess
import os
from urllib.parse import unquote

app = Flask(__name__)

# Secret key for session management
app.secret_key = 'your_secret_key'

# Database initialization
def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (id INTEGER PRIMARY KEY, username TEXT)''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():
    return render_template('home.html', title='Home Page')

@app.route('/admin-login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        # Retrieve submitted username and password
        submitted_username = request.form['username']
        submitted_password = request.form['password']

        # VULNERABILITY: Command Injection
        # This code is vulnerable to command injection attacks
        command = f"grep '{submitted_username}:{submitted_password}' /app/users.txt"
        try:
            output = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT)
            if output:
                flash('Login successful.', 'success')
                return redirect(url_for('admin_dashboard'))
            else:
                flash('Invalid username or password.', 'danger')
        except subprocess.CalledProcessError:
            flash('Authentication system error.', 'danger')
        
        return redirect(url_for('admin_login'))
            
    # Render the admin login form
    return render_template('admin_login.html')



@app.route('/admin-login-pre', methods=['GET', 'POST'])
def admin_login_pre():
    if request.method == 'POST':
        # Retrieve submitted username and password
        submitted_username = request.form['username']
        submitted_password = request.form['password']

        # Use subprocess to read username and password from secret.txt
        command = "cat secret.txt"
        data = subprocess.check_output(command, shell=True).decode('utf-8').splitlines()
        
        if len(data) >= 2:
            # Assuming the first line is the username and the second line is the password
            file_username = data[0]
            file_password = data[1]

            # Check if the submitted credentials match those in the secret.txt file
            if submitted_username == file_username and submitted_password == file_password:
                # Login successful
                flash('Login successful.', 'success')
                return redirect(url_for('admin_dashboard'))
            else:
                # Login failed
                flash('Invalid username or password.', 'danger')
                return redirect(url_for('admin_login'))
        else:
            # Improperly formatted secret.txt file
            flash('Authentication system error.', 'danger')
            return redirect(url_for('admin_login'))
            
    # Render the admin login form
    return render_template('admin_login.html')

# Vulnerable route with SQL injection
@app.route('/check-username', methods=['GET', 'POST'])
def check_username():
    if request.method == 'POST':
        username = request.form['username']
        
        # VULNERABILITY: SQL Injection
        # This query is vulnerable to SQL injection attacks
        query = f"SELECT * FROM users WHERE username = '{username}'"
        
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        c.execute(query)
        result = c.fetchone()
        conn.close()
        
        if result:
            return f"Username '{username}' is present in the database"
        else:
            return f"Username '{username}' is not present in the database"
    return render_template('check_username.html')

@app.route('/admin-dashboard')
def admin_dashboard():
    # Placeholder for the admin dashboard page
    return 'Welcome to the Admin Dashboard!'

@app.route('/about')
def about():
    return render_template('about.html', title='About Us')

@app.route('/contact', methods=['GET'])
def contact():
    return render_template('contact.html', title='Contact Us')

@app.route('/submit-contact-form', methods=['POST'])
def submit_contact_form():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']
    # Process the form data (e.g., save it to a database or send an email)
    # For now, just print it to the console
    print(f"Name: {name}, Email: {email}, Message: {message}")
    # Reflecting back user input without sanitization
    return f"Thank you {name}, we will contact you at {email}. Your message was: {message}"

## Write a route that gives back hello world with the the time of London
@app.route('/hello-world')
def hello_world():
    london_tz = pytz.timezone('Europe/London')
    current_time = datetime.datetime.now(london_tz)
    return f"Hello World! The current time in London is {current_time}"

# takes a string and give it back in the echo alp-hapet
@app.route('/echo-alphabet/<string:input_string>')
def echo_alphabet(input_string):
    """
    This route takes a string as input and returns the string with each character
    replaced by its corresponding letter in the alphabet.
    For example, if the input is "hello", the output will be "EHKMP".
    """
    alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    output = ''.join(alphabet[alphabet.index(char.upper())] for char in input_string)
    return output

# VULNERABILITY: Path Traversal
# This route is vulnerable to path traversal attacks
@app.route('/get-file/<path:filename>')
def get_file(filename):
    """
    This route takes a filename as input and returns the file content.
    It is vulnerable to path traversal attacks.
    """
    file_path = os.path.join('/app/files', filename)
    return send_file(file_path)

# Dict for NATO Alphabet
NATO_ALPHABET = {
    'A': 'Alpha', 'B': 'Bravo', 'C': 'Charlie', 'D': 'Delta', 'E': 'Echo',
    'F': 'Foxtrot', 'G': 'Golf', 'H': 'Hotel', 'I': 'India', 'J': 'Juliet',
    'K': 'Kilo', 'L': 'Lima', 'M': 'Mike', 'N': 'November', 'O': 'Oscar',
    'P': 'Papa', 'Q': 'Quebec', 'R': 'Romeo', 'S': 'Sierra', 'T': 'Tango',
    'U': 'Uniform', 'V': 'Victor', 'W': 'Whiskey', 'X': 'X-ray', 'Y': 'Yankee',
    'Z': 'Zulu'
}

# Route to give back the Nato Alphabet
@app.route('/nato-echo', defaults={'input_string': ''})
@app.route('/nato-echo/', defaults={'input_string': ''})
@app.route('/nato-echo/<path:input_string>')
def nato_echo(input_string):
    """
    This route takes a string as input and returns the string converted to the NATO phonetic alphabet.
    It properly handles URL-encoded input, including spaces and special characters.
    """
    # Decode the URL-encoded input string
    decoded_input = unquote(input_string)

    result = []
    # Check for specific inputs
    if not decoded_input:
        return "Error: Input string is empty", 400
    if decoded_input.upper() == "HH" :
        return "No output will be generated for this input."
    elif decoded_input.upper() == "AH" :
        return "No output will be generated for this input."
    elif decoded_input.upper() == "ACAB" :
        return "No output will be generated for this input."
    elif decoded_input.upper() == "WP" :
        return "No output will be generated for this input."
    
    for char in decoded_input.upper():
        if char.isalpha():
            result.append(NATO_ALPHABET.get(char, char))
        else:
            result.append(char)
    return ' '.join(result)

if __name__ == '__main__':
    app.run(debug=True)
