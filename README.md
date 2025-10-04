# Seamless DevSecOps - Building and Deploying a Cloud-Native Application with GitLab

[![Pipeline Status](https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/badges/main/pipeline.svg)](https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/pipelines)
[![Coverage](https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/badges/main/coverage.svg)](https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/graphs/main/charts)
[![GitLab](https://img.shields.io/badge/GitLab-Ultimate-FC6D26?logo=gitlab)](https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app)
[![License](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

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

🚀 **OPERATIONAL** - October 2025 Update

### Current State
- ✅ **Pipeline**: All stages passing with Protected-First workflow
- ✅ **Test Coverage**: 97% maintained (33 tests, 373 lines) - NO REGRESSION
- ✅ **Security Scanners**: 2 active (Flake8, SonarCloud) + 4 components available
- ✅ **Demo Ready**: Complete 20-minute GitLab Ultimate features walkthrough
- ✅ **GitLab Features**: 13/28 major features actively demonstrated (46% coverage)
- 📚 **Enhancement Roadmap**: 15+ additional features identified for showcase

### Key Metrics (Updated Oct 4, 2025)
- **Open Issues**: 10 (100% traceability with MRs)
- **Open Merge Requests**: 12 (includes drafts and AI-generated fixes)
- **Pipeline Strategy**: Protected-First (MR events, git tags, protected branches only)
- **Latest Commit**: `3116327` - Enhanced workflow rules
- **Contributors**: 4 active team members
- **Labels**: 34 (including workflow states)
- **Milestones**: 2 active
- **Epics**: 3 group-level epics
- **Environments**: 16 (2 active: production, staging; 14 stopped review apps)

### GitLab Features Showcased (13 Active)
- ✅ **Issues & Merge Requests**: Full lifecycle with AI-generated fixes
- ✅ **Labels & Workflow**: 34 labels with scoped workflow states
- ✅ **Milestones & Epics**: Portfolio management with hierarchical structure
- ✅ **CI/CD Pipeline**: Multi-stage with parallel execution
- ✅ **CODEOWNERS**: 150-line configuration for automated code review
- ✅ **Security Scanning**: SAST, Container, Dependency, Secret Detection, Code Quality
- ✅ **GitLab Duo**: AI-assisted vulnerability remediation (MR !19, !20, !23)
- ✅ **Protected Branches**: Main branch with maintainer-only access
- ✅ **Compliance Frameworks**: 3 frameworks applied
- ✅ **Container Registry**: Buildah-based rootless builds
- ✅ **Environments**: Review apps with automatic deployment
- ✅ **Service Desk**: Enabled for support workflows
- ✅ **Multi-Project Pipelines**: SubComponentA/B/C orchestration

### Recent Achievements (Oct 2025)
- 🔧 **Code Quality**: Fixed flake8 violations (MR !30)
- 🤖 **GitLab Duo Integration**: 3 AI-generated MRs demonstrating vulnerability fixes
- 📚 **Documentation**: Created comprehensive feature showcase analysis
- 🔒 **Security Policy**: Demonstration environment with intentional vulnerabilities
- 📊 **100% Traceability**: All 10 issues connected to MRs (12 total MRs)

### Critical Demo Scenarios
1. **Issue #33**: OS Command Injection (CWE-78) - GitLab scanner detection
2. **Issue #32**: CI/CD conversion - GitLab Duo Workflow demonstration
3. **Issue #31**: Command Injection SCRUM-20 - Jira integration showcase
4. **Issue #30**: Security policy demo with intentional vulnerabilities
5. **Issue #29**: Flake8 code quality violations - ✅ FIXED (MR !30)
6. **Issue #28**: Additional educational security vulnerabilities (MR !24)
7. **Issue #23**: MFA implementation - 2 different approaches (MRs !23, !28)
8. **Issue #15**: Batch transform feature - 2 implementations (MRs !18, !21)

### Quick Win Opportunities (Priority 1 - Next 1-2 hours)
See `/runBooks/GitLab-Features-Showcase-Recommendations.md` for full roadmap:
- 🎯 **Wiki Pages**: Create comprehensive project documentation
- 🎯 **MR Approvals**: Configure approval requirements (1-2 approvals)
- 🎯 **Release v2.0.0**: Create versioned release with changelog
- 🎯 **GitLab Pages**: Host Sphinx/MkDocs documentation
- 🎯 **CI/CD Schedules**: Nightly security scans
- 🎯 **Value Stream Analytics**: Lead time and cycle time metrics

### Available for Demo
- 🔍 **Security Dashboard**: Real-time vulnerability management with AI-assisted fixes
- 🚀 **CI/CD Pipeline**: Protected-First workflow with 6 security scanners (4 configurable)
- 👥 **Merge Requests**: AI-generated fixes via GitLab Duo (MRs !19, !20, !23)
- 📋 **Issue Tracking**: Complete traceability (10 issues → 12 MRs)
- 🏗️ **Container Registry**: Secure Buildah-based image builds
- 🎨 **CODEOWNERS**: Automated reviewer assignment by file patterns
- 📊 **Issue Board**: Kanban-style workflow visualization
- 🔐 **Compliance**: 3 frameworks with security policy enforcement