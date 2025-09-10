# Seamless DevSecOps - Building and Deploying a Cloud-Native Application with GitLab

## Description

This project demonstrates the end-to-end lifecycle of a cloud-native application utilizing GitLab's integrated DevOps platform. It showcases how seamless collaboration between development, security, and operations leads to faster, more secure software delivery. Through this demo, we explore the use of GitLab CI/CD pipelines for automated testing, building, and deploying, integrated with comprehensive security scanning to ensure code quality and security compliance. Participants will gain insights into leveraging GitLab for project planning, source code management, continuous integration (CI), continuous deployment (CD), and monitoring within a DevSecOps framework. Our goal is to highlight the efficiency and effectiveness of GitLab in facilitating a secure, agile software development process for cloud-native applications.

## Purpose

This demo app intentionally includes several security vulnerabilities to demonstrate how GitLab's security tools can detect and mitigate these issues. The vulnerabilities are documented in the "Security Considerations" section below.

## Installation _Optional_ Commands for local installation and prep

1. Git Clone this repo
1. virtual enviroment `python3 -m venv ./.venv`
1. Activate Vene `source ./.venv/bin/activate`
1. Install reqs `./.venv/bin/python3 -m  pip install -r requirements.txt`
1. run app `./.venv/bin/python3 -m flask run`
1. install tests `./.venv/bin/python3 -m pip install pytest pytest-cov`
1. test app `./.venv/bin/python3 -m pytest --cov --cov-report term --cov-report xml:coverage.xml`
1. if new reqs come through, install in venv, then `./.venv/bin/python3 -m pip freeze >| ./requirements.txt`

For local AI help run `ollama run codellama:34b-python-q6_K` or `ollama run codestral`

## Usage

To use the app, navigate to the following routes:
- `/` - Home Page
- `/admin-login` - Admin Login (vulnerable to command injection)
- `/check-username` - Check Username (vulnerable to SQL injection)
- `/get-file/<filename>` - Get File (vulnerable to path traversal)
- `/submit-contact-form` - Submit Contact Form (demonstrates XSS prevention)

## Security Considerations

This application contains intentional vulnerabilities for educational purposes:
- **Command Injection:** Present in the `/admin-login` route.
- **SQL Injection:** Present in the `/check-username` route.
- **Path Traversal:** Present in the `/get-file/<filename>` route.
- **XSS:** Demonstrated in the `/submit-contact-form` route.
- **Dependency Confusion/Supply Chain Attack:** Present in the npm package configuration and dependency management code (see `/scripts/dependency-install.js`).
- **Container Escape Vulnerability:** Demonstrated in the Dockerfile and container runtime configuration.

Use GitLab's security scanning tools to detect these vulnerabilities and explore mitigation strategies.

## DevSecOps Workflow

This project demonstrates a complete GitLab CI/CD pipeline with integrated security scanning:

### Pipeline Stages
1. **🛠 Build**: Container image creation with Buildah, dependency scanning
2. **❄️ Security**: Parallel execution of 6 security scanners
   - SAST (Static Application Security Testing)
   - Container Scanning (`cs_image: $CS_IMAGE_NAME` - FIXED ✅)
   - Dependency Scanning
   - Secret Detection
   - Code Quality Analysis (Flake8)
   - License Scanning
3. **🚂 Test**: Automated testing with `pytest`, 97% coverage validation
4. **⚙️ Run**: Microservice orchestration (SubComponentA/B/C child pipelines)
5. **🐍 Deploy**: Multi-environment deployment (review apps, staging, production)

### GitLab Components Used
```yaml
include:
  - component: dependency-scanning/main@0.6.0
  - component: container-scanning/container-scanning@5.0.1
  - component: secret-detection/secret-detection@2.0.0
  - component: sast/sast@3.0.0
  - component: code-quality-oss/codequality-os-scanners-integration/flake8@1.1.1
```

### Security Integration
- **Real-time scanning**: All security tools run in parallel during the Security stage
- **Policy enforcement**: Merge request approval policies based on security findings
- **AI-assisted remediation**: GitLab Duo generates vulnerability fixes (see MR !19)
- **Compliance reporting**: Comprehensive security dashboard with vulnerability tracking

## Authors and acknowledgment

1. Falko Sieverding - @fsiverding (GitLab Account)
2. Falko Sieverding - @UniversalAmateur (Private Account)

## License

[MIT License](LICENSE)

## Project Status

🚀 **OPERATIONAL** - September 2025 Update

### Current State
- ✅ **Pipeline**: Fully operational with all stages passing
- ✅ **Security Scanners**: All 6 scanners operational (SAST, Container, Dependency, Secret Detection)
- ✅ **Test Coverage**: 97% maintained (33 tests, 373 lines)
- ✅ **Demo Ready**: Complete 20-minute GitLab DevSecOps walkthrough available

### Recent Achievements
- 🔧 **Container Scanning Fixed**: Resolved `cs_image` variable configuration error
- 📋 **MRs Rebased**: 5/6 merge requests successfully updated with main branch
- 🛡️ **Security Demonstrations**: Enhanced with GitLab Duo AI-generated vulnerability fixes
- 📊 **Issues Management**: 25+ issues tracked with comprehensive demo scenarios

### Key Metrics
- **Commit SHA**: `6da277c` (latest stable)
- **Pipeline ID**: #2031546143 (SUCCESS - all stages passing)
- **Components**: SubComponentA/B/C with child pipeline orchestration
- **Environments**: Review apps, staging, and production deployments ready

### Demo Scenarios Available
1. **Critical Performance Issue** (Issue #25) - Response time degradation demo
2. **CODEOWNERS Showcase** (Issue #24) - Automated reviewer assignment
3. **MFA Implementation** (Issue #23) - Security enhancement planning
4. **Container Scanning Fix** (Issue #22) - ✅ RESOLVED
5. **Batch Transform Feature** (Issues #15, #18, #21) - File processing demos
6. **MCP Server Integration** (Issue #16) - GitLab API testing

### Available for Demo
- 🔍 **Security Dashboard**: Vulnerability management and remediation
- 🚀 **CI/CD Pipeline**: Multi-stage with parallel security scanning  
- 👥 **Merge Requests**: AI-generated fixes and code review workflows
- 📋 **Issue Tracking**: Complete project lifecycle management
- 🏗️ **Container Registry**: Secure image builds with Buildah