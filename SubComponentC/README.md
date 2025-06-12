# SubComponentC: Security Scanning Service

## Overview
SubComponentC provides comprehensive security vulnerability detection and analysis for the DevSecOps demo application. It demonstrates automated security testing, vulnerability assessment, and security reporting patterns.

## Features
- **Hardcoded Secrets Detection**: API keys, passwords, private keys, tokens
- **SQL Injection Scanning**: String formatting, f-strings, concatenated queries
- **Command Injection Detection**: subprocess with shell=True, os.system, eval/exec
- **XSS Vulnerability Scanning**: Template output, HTML concatenation, unsafe markup
- **Configuration Security**: Debug mode, weak secrets, SSL settings
- **Comprehensive Scoring**: Security scoring (0-100) with letter grades (A-F)
- **Risk Assessment**: LOW/MEDIUM/HIGH risk categorization

## Usage

### Basic Usage
```bash
# Scan current project
python security_scanner.py ..

# Scan specific directory
python security_scanner.py /path/to/project

# No external dependencies required
```

### CI/CD Integration
This component is designed to run in GitLab CI pipelines:

```yaml
security-scanning-job:
  stage: security-scanning
  image: python:3.11
  script:
    - cd SubComponentC
    - python security_scanner.py ..
  artifacts:
    reports:
      sast: SubComponentC/security_scan_results.json
    paths:
      - SubComponentC/security_scan_results.json
    expire_in: 1 week
  allow_failure: true
```

## Vulnerability Detection

### Secret Detection Patterns
- Hardcoded passwords and API keys
- Database URLs and connection strings
- Private keys and certificates
- JWT tokens and access keys

### Injection Vulnerability Patterns
- SQL injection via string formatting
- Command injection through subprocess
- Cross-site scripting (XSS) vectors
- Code injection via eval/exec

### Configuration Security Issues
- Debug mode enabled in production
- Weak or default secret keys
- Insecure SSL/TLS settings
- Permissive CORS configurations

## Scoring System

### Security Score Calculation
- **High Severity**: -15 points each
- **Medium Severity**: -5 points each  
- **Low Severity**: -1 point each
- **Base Score**: 100 points

### Security Grades
- **A**: 90-100 points (Excellent security)
- **B**: 80-89 points (Good security)
- **C**: 70-79 points (Acceptable security)
- **D**: 60-69 points (Poor security)
- **F**: <60 points (Critical security issues)

## Output
The service generates `security_scan_results.json` containing:
- Detailed vulnerability findings by file
- Severity breakdown (HIGH/MEDIUM/LOW)
- Security score and grade assessment
- Risk categorization and recommendations
- Scan metadata and performance metrics

## Exit Codes
- `0`: Security scan passed (score ≥70, no HIGH severity issues)
- `1`: Critical security issues detected (score <50 or HIGH severity vulnerabilities)

## Dependencies
- Python standard library only (no external dependencies)

## Intentional Vulnerabilities Detected
This scanner will detect the intentional vulnerabilities in the demo application:
- Command injection in admin login (app.py)
- SQL injection in username check (app.py)  
- Hardcoded secret keys (app.py)
- Debug mode enabled (app.py)
- XSS vulnerabilities in contact form (app.py)

## Demo Value
This component showcases:
- Automated security vulnerability detection
- SAST (Static Application Security Testing) integration
- Security scoring and risk assessment
- GitLab security reporting format compatibility
- Comprehensive security analysis for GitLab Duo demonstrations