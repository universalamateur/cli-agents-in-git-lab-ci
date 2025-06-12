#!/usr/bin/env python3

import subprocess
from flask import Flask, request, render_template, redirect, url_for, flash, send_file
import datetime
import pytz
import sqlite3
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
    """
    Handle admin login functionality.
    
    This route:
    1. Displays the login form on GET requests
    2. Processes login credentials on POST requests
    
    On POST:
    - Takes username and password from form submission
    - Securely validates credentials by reading the users file directly
    - Redirects to admin dashboard if credentials are valid
    - Shows error message if credentials are invalid or system error occurs
    
    Returns:
        For GET: Rendered admin login template
        For POST: Redirect to either admin dashboard or back to login page
    """
    if request.method == 'POST':
        # Retrieve submitted username and password
        submitted_username = request.form['username']
        submitted_password = request.form['password']

        # Secure authentication method - read file directly instead of using shell commands
        try:
            authenticated = False
            users_file_path = '/app/users.txt'
            
            if os.path.exists(users_file_path):
                with open(users_file_path, 'r') as file:
                    for line in file:
                        line = line.strip()
                        if line == f"{submitted_username}:{submitted_password}":
                            authenticated = True
                            break
                
                if authenticated:
                    flash('Login successful.', 'success')
                    return redirect(url_for('admin_dashboard'))
                else:
                    flash('Invalid username or password.', 'danger')
            else:
                flash('Authentication system error: users file not found.', 'danger')
        except Exception as e:
            flash(f'Authentication system error.', 'danger')
        
        return redirect(url_for('admin_login'))
            
    # Render the admin login form
    return render_template('admin_login.html')



# Create a route which multiplies two integers and gives back the result

@app.route('/multiply/<int:num1>/<int:num2>')
def multiply_numbers(num1, num2):
    """
    Multiply two integers and return the result.
    
    This route takes two integers as input parameters and returns their product.
    
    Args:
        num1: The first integer
        num2: The second integer
        
    Returns:
        A string containing the product of the two integers
    """
    result = num1 * num2
    return f"The product of {num1} and {num2} is {result}"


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
    """
    Handle username checking functionality.
    
    This route:
    1. Displays a form to input a username on GET requests
    2. Checks if the username exists in the database on POST requests
    
    SECURITY VULNERABILITY: This function intentionally contains an SQL injection
    vulnerability in how it builds the database query.
    
    On POST:
    - Takes username from form submission
    - Creates a SQL query by direct string interpolation (vulnerable to SQL injection)
    - Connects to the database and executes the query
    - Returns a message indicating whether the username was found
    
    Returns:
        For GET: Rendered template with username check form
        For POST: String response with search result
    
    Note for testing:
    - This function is tested using mock patching for sqlite3.connect
      to avoid actual database access in tests
    - The template rendering is also mocked in tests
    """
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
    Serve a file from the server's file system.
    
    This route takes a filename as input parameter and returns the file's content
    by joining it with a base directory.
    
    SECURITY VULNERABILITY: This function intentionally contains a path traversal
    vulnerability by not properly validating or sanitizing the filename parameter.
    
    Args:
        filename: The path to the file, relative to the base directory
        
    Returns:
        The file content using Flask's send_file function
        
    Note for testing:
    - This function is tested using mock patching for os.path.join and send_file
      to avoid actual file system access in tests
    - The function should be a target for security testing to detect path traversal
    """
    # Vulnerability: No validation or sanitation of user input
    # Attackers can use relative paths like '../../../etc/passwd' to access
    # files outside the intended directory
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

# Note: Inefficient cache implementation - could use proper caching solution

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
    Get transformation result from cache if valid and not expired.
    
    This function checks if a given key exists in the cache and returns
    the cached result if it's still valid (hasn't expired). If the entry
    has expired, it removes it from the cache.
    
    Args:
        cache_key: The key to look up in cache
        
    Returns:
        The cached result or None if not found/expired
        
    Note for testing:
    - This function is directly tested by manipulating the global cache
      and checking expiration behavior
    - Tests create entries with known timestamps to verify expiration
    - The global transformation_cache is manipulated in tests as a side effect
    """
    if cache_key in transformation_cache:
        result, timestamp = transformation_cache[cache_key]
        # Check if the entry is still valid (not expired)
        if time.time() - timestamp < CACHE_TIMEOUT:
            return result
        # Inefficient - should batch delete expired entries
        # This is where we clean up expired entries when we encounter them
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
    if request.method == 'POST':
        input_string = request.form.get('input_string', '')
        transform_type = request.form.get('transform_type', '')

        # Validate input
        if not input_string.strip():
            error_message = "Input string cannot be empty"
            return render_template('transform.html', title='String Transformer', error=error_message, transformation_types=TRANSFORMATION_TYPES)

        if len(input_string) > 1000:
            error_message = "Input string too long"
            return render_template('transform.html', title='String Transformer', error=error_message, transformation_types=TRANSFORMATION_TYPES)

        # Perform transformation
        if transform_type == 'nato':
            result = ' '.join(NATO_ALPHABET.get(char.upper(), char) for char in input_string)
        elif transform_type == 'uppercase':
            result = input_string.upper().replace(' ', '_')
        elif transform_type == 'hash':
            result = sha256(input_string.encode()).hexdigest()
        else:
            error_message = "Invalid transformation type selected"
            return render_template('transform.html', title='String Transformer', error=error_message, transformation_types=TRANSFORMATION_TYPES)

        # Cache the result
        cache_key = create_cache_key(input_string, transform_type)
        transformation_cache[cache_key] = (result, time.time())

        return render_template('transform.html', title='String Transformer', result=result, transformation_types=TRANSFORMATION_TYPES)

    return render_template('transform.html', title='String Transformer', transformation_types=TRANSFORMATION_TYPES)

@app.route('/contact')
def contact():
    return render_template('contact.html', title='Contact Us')

if __name__ == '__main__':
    app.run(debug=True)
