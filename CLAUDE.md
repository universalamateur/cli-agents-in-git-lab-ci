# CLAUDE.md - DevSecOps App Guide

## Build & Setup Commands
- Create venv: `python3 -m venv ./.venv`
- Activate venv: `source ./.venv/bin/activate`
- Install dependencies: `pip install -r requirements.txt`
- Run application: `python -m flask run`
- Run application in production mode: `python -m flask run --no-debug`

## Test Commands
- Install test dependencies: `pip install pytest pytest-cov`
- Run all tests: `pytest --cov --cov-report term --cov-report xml:coverage.xml`
- Run specific test: `pytest test/test_route.py::test_function_name -v`
- Test coverage report: `pytest --cov=app --cov-report term-missing`
- Run tests with verbosity: `pytest -v`
- Security tests: `pip install bandit && bandit -r app.py`

## Code Style Guidelines
- **Formatting**: Use consistent 4-space indentation
- **Imports**: Group imports: standard library, third-party, local modules
- **Typing**: Use type annotations (see validate_input function)
- **Naming**: snake_case for functions/variables, PascalCase for classes
- **Docstrings**: Use triple-quotes with Args/Returns sections (see detailed documentation guide below)
- **Error Handling**: Use proper exception handling with specific exceptions
- **Security**: Avoid command injection, SQL injection, and path traversal vulnerabilities
- **Testing**: Mock external dependencies and maintain test isolation

## Documentation Guidelines
### Function Docstrings
All functions should have docstrings following this format:
```python
def function_name(param1: type, param2: type) -> return_type:
    """
    Brief description of what the function does.
    
    Longer description if needed with details about behavior,
    algorithms used, or important implementation notes.
    
    Args:
        param1: Description of first parameter
        param2: Description of second parameter
    
    Returns:
        Description of what is returned
        
    Raises:
        ExceptionType: When/why this exception might be raised
        
    Note for testing:
        Information about how this function is tested
        
    Security notes:
        Any security implications or vulnerabilities 
        (for intentional training vulnerabilities)
    """
```

### Route Documentation
Route handlers should include:
- Purpose of the route
- HTTP methods supported
- Parameters accepted
- Response format
- Security considerations
- Testing approach

### Security Vulnerability Documentation
For intentional security vulnerabilities (used for training):
- Clearly mark with "SECURITY VULNERABILITY" comment
- Explain the nature of the vulnerability
- Document the proper secure approach
- Include a "Note for testing" section explaining how to test for the vulnerability

### Code Efficiency Notes
When documenting inefficient code (for education):
- Explain why the current implementation is inefficient
- Provide specific suggestions for improvement
- Reference relevant best practices or patterns

## Repository Structure
- `/app.py`: Main application code
- `/test/`: Test modules
  - `/test/test_route.py`: Tests for routes
  - `/test/test_transform.py`: Tests for transform functions
  - `/test/test_coverage.py`: Additional tests for coverage
  - `/test/test_file_access.py`: Tests for file operations
- `/templates/`: HTML templates
- `/static/`: Static assets
- `/config/`: Configuration files
- `/runBooks/`: Documentation and runbooks

## Known Issues to Document
- Duplicate imports and global definitions in app.py
- Hard-coded secret keys (should be moved to environment variables)
- Debug mode enabled in production (security risk)
- Inefficient caching implementation
- Content filtering logic in nato_echo function needs documentation
- Input validation and sanitization for user input in forms

## Intentional Security Vulnerabilities (For Training)
This app includes the following intentional security vulnerabilities for GitLab DevSecOps training:

1. **Web Application Vulnerabilities**:
   - Command Injection in admin login
   - SQL Injection in check-username
   - Path Traversal in file access
   - XSS in contact form

2. **Supply Chain Vulnerabilities**:
   - Dependency Confusion vulnerability in package.json and dependency-install.js
   - Use of outdated/vulnerable libraries in requirements.txt

3. **Container Security Vulnerabilities**:
   - Container escape vector in Dockerfile
   - Docker-in-Docker configuration
   - Running as root in container
   - Debug mode enabled in production container

See `/runBooks/ContainerSecurityVulnerabilities.md` for detailed explanation of these vulnerabilities and how to detect them with GitLab security scanning features.

## Improvement Recommendations
### Code Structure
1. Remove duplicate imports and global variables (lines 3-15 duplicated at 290-295, TRANSFORMATION_TYPES at 19-24 and 297-302)
2. Move configuration values to a separate config module
3. Organize routes by functionality (auth routes, transformation routes, etc.)
4. Implement proper error handling for all user inputs

### Security Improvements
1. Replace hard-coded secret key with environment variable
2. Disable debug mode in production
3. Add proper input validation and sanitization for all user inputs
4. Document intentional vulnerabilities clearly for educational purposes
5. Add CSRF protection for forms
6. Sanitize all reflected user inputs to prevent XSS

### Documentation Improvements
1. Add docstrings to all functions following the template in this guide
2. Document security implications for all routes handling user input
3. Explain testing approaches for each main function
4. Clearly document the purpose of content filtering in nato_echo
5. Add inline comments for complex logic

### Performance Improvements
1. Implement proper caching using Flask-Caching
2. Optimize input validation to avoid redundant operations
3. Use batch operations for cleaning expired cache entries
4. Document the proper approach for each inefficient implementation

## DevSecOps Principles
This application serves as an example for implementing DevSecOps principles:

### Security in Development
- Document all intentional vulnerabilities for educational purposes
- Add secure coding examples alongside vulnerable code
- Use type hints and input validation to prevent security issues
- Apply the principle of least privilege in all operations

### Security in Testing
- Implement security-focused unit tests
- Perform input validation testing 
- Test for common security vulnerabilities (OWASP Top 10)
- Run security scanning tools as part of test pipeline

### Security in Operations
- Use environment variables for sensitive configuration
- Implement proper logging for security events
- Add monitoring for suspicious activities
- Create runbooks for security incident response

### Continuous Security Integration
- Add security scanning steps to CI/CD pipeline
- Perform dependency vulnerability scanning
- Document the security testing approach in each component
- Maintain a security-focused test coverage report