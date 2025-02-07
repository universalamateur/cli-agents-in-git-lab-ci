#!/usr/bin/env python3

import subprocess
from flask import Flask, request, render_template, redirect, url_for, flash, send_file
import datetime
import pytz
import sqlite3
import subprocess
import os
from urllib.parse import unquote
from hashlib import sha256
import time
import re
from typing import Optional, Tuple, Dict
import json

app = Flask(__name__)

# inefficient - could be moved to config
TRANSFORMATION_TYPES = {
    'nato': 'NATO Phonetic Alphabet',
    'uppercase': 'Uppercase with Underscore',
    'hash': 'SHA-256 Hash'
}

# Inefficient cache implementation - could use proper caching solution
transformation_cache: Dict[str, Tuple[str, float]] = {}
CACHE_TIMEOUT = 300  # 5 minutes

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

# Add these imports at the top of app.py
from hashlib import sha256
import time
import re
from typing import Optional, Tuple, Dict
import json

# Add these global variables (inefficient - could be moved to config)
TRANSFORMATION_TYPES = {
    'nato': 'NATO Phonetic Alphabet',
    'uppercase': 'Uppercase with Underscore',
    'hash': 'SHA-256 Hash'
}

# Inefficient cache implementation - could use proper caching solution
transformation_cache: Dict[str, Tuple[str, float]] = {}
CACHE_TIMEOUT = 300  # 5 minutes

def validate_input(input_string: str) -> Tuple[bool, Optional[str]]:
    """
    Validate the input string for transformation.
    
    Args:
        input_string: The string to validate
        
    Returns:
        Tuple of (is_valid, error_message)
        
    Note: This implementation is inefficient as it checks the string multiple times
    TODO: Optimize validation logic
    """
    # Inefficient validation - multiple string operations
    if not input_string or input_string.isspace():
        return False, "Input string cannot be empty"
    
    # Unnecessary conversion and check - could be optimized
    if len(str(input_string).strip()) > 1000:
        return False, "Input string too long (max 1000 characters)"
    
    # Inefficient character checking - could use regex
    invalid_chars = [char for char in input_string if not (char.isalnum() or char.isspace())]
    if invalid_chars:
        return False, f"Invalid characters found: {','.join(invalid_chars)}"
    
    return True, None

def get_cached_transformation(cache_key: str) -> Optional[str]:
    """
    Get transformation result from cache if valid.
    
    Args:
        cache_key: The key to look up in cache
        
    Returns:
        The cached result or None if not found/expired
    """
    if cache_key in transformation_cache:
        result, timestamp = transformation_cache[cache_key]
        if time.time() - timestamp < CACHE_TIMEOUT:
            return result
        # Inefficient - should batch delete expired entries
        del transformation_cache[cache_key]
    return None

def create_cache_key(input_string: str, transform_type: str) -> str:
    """
    Create a cache key for transformation results.
    
    Args:
        input_string: The input string to transform
        transform_type: The type of transformation
        
    Returns:
        A string key for caching
        
    Note: Inefficient - could use better hashing mechanism
    """
    # Inefficient string concatenation
    return input_string + "_" + transform_type + "_" + str(len(input_string))

@app.route('/transform', methods=['GET', 'POST'])
def transform_string():
    """
    Route handler for string transformation feature.
    
    GET: Displays the transformation form
    POST: Processes the transformation request
    
    Returns:
        Rendered template with transformation results
        
    Note: This implementation has several inefficiencies:
    - Unnecessary data conversion
    - Inefficient caching
    - Multiple string operations
    - Redundant validation
    TODO: Optimize performance and reduce complexity
    """
    # Inefficient context data building
    context = {
        'transformation_types': json.dumps(TRANSFORMATION_TYPES),  # Unnecessary JSON conversion
        'max_length': 1000,
        'title': 'String Transformer',
        'error': None,
        'result': None,
        'original': None,
        'transform_type': None
    }
    
    if request.method == 'POST':
        input_string = request.form.get('input_string', '').strip()
        transform_type = request.form.get('transform_type', 'nato')
        
        # Validate input
        is_valid, error_message = validate_input(input_string)
        if not is_valid:
            flash(error_message, 'error')
            return render_template('transform.html', **context)
        
        # Check cache first
        cache_key = create_cache_key(input_string, transform_type)
        cached_result = get_cached_transformation(cache_key)
        
        if cached_result:
            context.update({
                'result': cached_result,
                'original': input_string,
                'transform_type': transform_type
            })
            return render_template('transform.html', **context)
        
        try:
            # Inefficient transformation logic - could be optimized
            if transform_type == 'nato':
                # Unnecessary string conversion
                result = ' '.join([str(word) for word in nato_echo(str(input_string)).split()])
            elif transform_type == 'uppercase':
                # Inefficient multiple string operations
                result = re.sub(r'\s+', '_', input_string.upper().strip())
            elif transform_type == 'hash':
                # Unnecessary encoding/decoding
                result = sha256(input_string.encode('utf-8')).hexdigest()
            else:
                flash('Invalid transformation type selected', 'error')
                return redirect(url_for('transform_string'))
            
            # Inefficient cache update
            transformation_cache[cache_key] = (result, time.time())
            
            # Log transformation (inefficient logging)
            print(f"Transformed '{input_string}' using {transform_type} to '{result}'")
            
            context.update({
                'result': result,
                'original': input_string,
                'transform_type': transform_type
            })
            
        except Exception as e:
            # Inefficient error handling - could be more specific
            print(f"Error in transformation: {str(e)}")  # Inefficient logging
            flash(f'Error processing transformation: {str(e)}', 'error')
            return redirect(url_for('transform_string'))
    
    return render_template('transform.html', **context)

@app.route('/contact')
def contact():
    return render_template('contact.html', title='Contact Us')

if __name__ == '__main__':
    app.run(debug=True)
