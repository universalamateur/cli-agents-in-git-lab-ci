# Vulnerabilities

1. Command Injection Vulnerability:
   - Location: `/admin-login` route
   - Description: The code uses user input directly in a shell command without proper sanitization.
   - Exploitation: An attacker could inject malicious commands by entering something like `admin' ; rm -rf / #` as the username.
   - SAST Detection: SAST tools can detect the use of `subprocess.check_output` with user input and flag it as a potential command injection vulnerability.

2. SQL Injection Vulnerability:
   - Location: `/check-username` route
   - Description: The code constructs an SQL query using string interpolation with user input.
   - Exploitation: An attacker could input something like `' OR '1'='1` to bypass authentication or extract data.
   - SAST Detection: SAST tools can identify the direct use of user input in SQL queries and flag it as a potential SQL injection vulnerability.

3. Path Traversal Vulnerability:
   - Location: `/get-file/<path:filename>` route
   - Description: The code allows access to files based on user input without proper validation.
   - Exploitation: An attacker could access sensitive files by using `../` in the filename, e.g., `../../../etc/passwd`.
   - SAST Detection: SAST tools can detect the use of user input in file path construction and flag it as a potential path traversal vulnerability.

4. Cross-Site Scripting (XSS) Vulnerability:
   - Location: `/submit-contact-form` route
   - Description: The code reflects user input without sanitization.
   - Exploitation: An attacker could inject malicious scripts that would be executed in other users' browsers.
   - SAST Detection: SAST tools can identify unsanitized user input being returned directly to the browser.

5. Outdated Dependencies:
   - Location: `requirements.txt`
   - Description: Some package versions have been downgraded to versions with known vulnerabilities.
   - Exploitation: Attackers could exploit known vulnerabilities in these older versions.
   - SAST Detection: SAST tools often include dependency scanners that can identify outdated packages with known vulnerabilities.

These vulnerabilities demonstrate the importance of using SAST tools and other security features provided by GitLab Ultimate. They can help identify these issues early in the development process, allowing teams to address them before they make it to production.
