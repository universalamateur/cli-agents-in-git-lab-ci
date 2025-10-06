# GitLab DevSecOps Demo Runbook
## 20-Minute Comprehensive Walkthrough for devsecops-app

### Demo Project: gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app
### Duration: 20 minutes
### Last Updated: October 2025

**📚 Related Documentation:**
- **Feature Showcase Review**: See `GitLab-Features-Showcase-Recommendations.md` for comprehensive feature analysis
- **Currently Showcasing**: 13 major GitLab features
- **Enhancement Opportunities**: 15+ additional features available

---

## 📋 Demo Overview & Timing

| Section | Duration | Topics Covered |
|---------|----------|----------------|
| Work Item Management | 3 min | Issues, Boards, Epics |
| Repository & Code Review | 5 min | MRs, Approvals, Security Fixes |
| Groups & Permissions | 3 min | CODEOWNERS, Access Control |
| Artifact Management | 2 min | Build Artifacts, Security Reports |
| CI/CD Pipelines | 5 min | Pipeline Configuration, Security Scanning |
| Integration & Wrap-up | 2 min | AI Features, Q&A |

---

## 🚀 Pre-Demo Checklist

### 30 Minutes Before
- [ ] Log into GitLab: https://gitlab.com
- [ ] Open project: gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app
- [ ] Trigger a pipeline run
- [ ] Open browser tabs in order:
  1. Project overview
  2. Issues list
  3. Issue board
  4. Merge requests
  5. CI/CD → Pipelines
  6. Security Dashboard
  7. Repository files

### Key URLs
- **Project**: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app
- **Issues Board**: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/boards
- **Pipelines**: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/pipelines
- **Security Dashboard**: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app/-/security/dashboard

---

## Part 1: Work Item Management (3 minutes)

### Opening Statement (30 seconds)
> "Welcome! Today I'll demonstrate GitLab's comprehensive DevSecOps platform using our Python Flask security application. This project showcases how GitLab integrates security throughout the entire development lifecycle."

### 1.1 Issue Management (2 minutes)

**Navigate to:** Issues → List

**Show these specific issues:**

#### Issue #23: Demo: Implement Multi-Factor Authentication (MFA)
- **Status**: Open, `workflow::ready for development`
- **Labels**: `security`, `enhancement`, `backend`, `demo`
- **Weight**: 8 points
- Show task list with 18 subtasks
- "Notice the comprehensive acceptance criteria and effort estimation"

#### Issue #22: Fix Container Scanning Pipeline Error
- **Status**: Open, `workflow::in dev`
- **Labels**: `bug`, `pipeline`, `container-scanning`
- Has linked MR - shows integration
- "Real-world example of tracking and fixing pipeline issues"

#### Issue #15: Batch Transform Feature Implementation
- **Status**: Open, `workflow::in dev`
- **Assigned**: Falko Sieverding
- **Due Date**: June 26, 2025
- Linked to Epic #3
- "Features connect to larger initiatives through Epics"

### 1.2 Issue Board (30 seconds)

**Navigate to:** Issues → Board

**Demonstrate:**
- Drag Issue #23 from `ready for development` to `in dev`
- Show workflow states: `ready for development` → `in dev` → `complete`
- "Real-time updates for all team members"

---

## Part 2: Repository & Code Review Actions (5 minutes)

### 2.1 Repository Structure (1 minute)

**Navigate to:** Repository → Files

**Highlight structure:**
```
devsecops-app/
├── app.py              # Flask application with security features
├── .gitlab-ci.yml      # Advanced CI/CD with security scanning
├── Dockerfile          # Container configuration
├── CODEOWNERS         # Automated review assignment
├── requirements.txt    # Python dependencies
├── SubComponentA/B/C   # Microservice architecture
└── templates/          # UI templates
```

**Quick edit demo:**
- Click **Web IDE**
- Open `app.py`
- "Make a quick security improvement..."

### 2.2 Merge Request Workflow (2 minutes)

**Navigate to:** Merge Requests

#### Show MR #19: Resolve vulnerability: OS Command Injection
- **AI-Generated Fix**: Shows GitLab Duo in action
- **Security Focus**: Critical vulnerability (CWE-78)
- **Before/After**: Show the diff
  - Removed `shell=True` vulnerability
  - Used safe subprocess arguments
- "AI assists but developers validate"

#### Show MR #18: Batch Transform Feature
- **Draft Status**: Shows work in progress
- **Linked to Issue #15**: Traceability
- **839 lines added**: Substantial feature
- "Every MR triggers comprehensive security scanning"

### 2.3 Code Review Features (2 minutes)

**In MR #19, demonstrate:**

1. **Inline Comments**:
   - Click on a line in the diff
   - "Reviewers can comment on specific lines"

2. **Security Review**:
   - Show vulnerability description
   - AI-generated summary
   - "Not just finding issues, but fixing them"

3. **Approval Process**:
   - Show approval rules
   - "Security team must approve security fixes"

---

## Part 3: Groups, Projects & Permissions (3 minutes)

### 3.1 Group Structure (1.5 minutes)

**Navigate to:** Group Overview

**Show hierarchy:**
```
gl-demo-ultimate-fsieverding/
└── devsecops-demo/
    ├── devsecops-app (main project)
    └── [other demo projects]
```

**Group features:**
- Shared CI/CD runners
- Group-level security policies
- Epics for portfolio management

### 3.2 CODEOWNERS & Permissions (1.5 minutes)

**Navigate to:** Repository → CODEOWNERS

**Show key rules:**
```ruby
# Security team reviews security files
/security/ @security-team
*.security @security-team

# DevOps team owns CI/CD
.gitlab-ci.yml @devops-team
Dockerfile @devops-team

# Backend team owns Java/Python files
*.py @backend-team
*.java @backend-team
```

**Explain:**
- "Automatic reviewer assignment based on files changed"
- "Ensures right experts review right code"
- Protected branches enforce these rules

---

## Part 4: Artifact Management (2 minutes)

### 4.1 Pipeline Artifacts

**Navigate to:** CI/CD → Pipelines → Latest Pipeline

**Click on** `artifacts:build-job`

**Show:**
- `artifact-text.txt`
- `artifact-html.html`
- "Artifacts exposed in MR for easy access"
- 1-hour expiration for temporary artifacts

### 4.2 Security Artifacts

**Navigate to:** Security & Compliance → Vulnerability Report

**Show dashboard:**
- Dependency scanning results
- Container scanning findings  
- SAST reports
- Secret detection
- "All security scans produce actionable artifacts"

### 4.3 Container Registry

**Navigate to:** Packages & Registries → Container Registry

**Show:**
- Docker images: `$CI_REGISTRY_IMAGE:$CI_COMMIT_SHA`
- Vulnerability badges
- "Every build creates uniquely tagged, scanned containers"

---

## Part 5: CI/CD Pipelines (5 minutes)

### 5.1 Pipeline Configuration (2 minutes)

**Navigate to:** Repository → .gitlab-ci.yml

**Highlight key features:**

```yaml
stages:
  - 🛠 build
  - ❄️ Security  
  - 🚂 test
  - ⚙️ Run
  - 🐍 deploy

# Modern component-based approach
include:
  - component: $CI_SERVER_FQDN/components/dependency-scanning/main@0.6.0
  - component: $CI_SERVER_FQDN/components/container-scanning/container-scanning@5.0.1
  - component: $CI_SERVER_FQDN/components/secret-detection/secret-detection@2.0.0
  - component: $CI_SERVER_FQDN/components/sast/sast@3.0.0

# Buildah for secure container builds
image:build:
  image: quay.io/buildah/stable
  script:
    - buildah build -t $CS_IMAGE_NAME .
```

**Key points:**
- "Using GitLab CI/CD Components for reusability"
- "6 security scanners running in parallel"
- "Buildah for rootless container builds"

### 5.2 Pipeline Execution (2 minutes)

**Navigate to:** CI/CD → Pipelines

**Click on running/latest pipeline**

**Show pipeline graph:**

1. **Build Stage** (parallel):
   - `image:build` - Container creation
   - `vanilla:build-job` - Dependencies
   - `artifacts:build-job` - Test artifacts

2. **Security Stage** (parallel):
   - Dependency scanning ✅
   - Container scanning ✅
   - Secret detection ✅
   - SAST with advanced analysis ✅

3. **Test Stage**:
   - `Functional:tests` - **70% code coverage**
   - Code quality (Flake8)

4. **Deploy Stage**:
   - Review apps: `review/$CI_COMMIT_REF_SLUG`
   - Staging (manual)
   - Production (manual with approval)

### 5.3 Advanced Features (1 minute)

**Quick showcase:**

1. **Child Pipelines**:
   - SubComponentA/B/C triggers
   - "Microservices deployed independently"

2. **Environments**:
   - Navigate to: Deployments → Environments
   - Show staging and production
   - "One-click rollback capability"

---

## Part 6: Integration & Wrap-up (2 minutes)

### 6.1 GitLab Duo AI Features (1 minute)

**Navigate back to:** MR #19

**Highlight:**
- "AI-powered vulnerability resolution"
- Generated fix with explanation
- CWE-78 command injection fixed automatically
- "AI assists but doesn't replace developer judgment"

**Also mention:**
- MR #21 created by Duo
- AI-generated issue descriptions
- Code suggestions and reviews

### 6.2 Summary & Key Value Props (1 minute)

**Closing statement:**
> "In 20 minutes, we've seen how GitLab provides:
> - **Complete work tracking** from epics to implementation
> - **Security-first development** with 6 integrated scanners
> - **AI-powered assistance** for vulnerability remediation
> - **Automated CI/CD** with modern components
> - **Full compliance** and audit trails
> 
> Everything in a single application, eliminating tool chain complexity."

**Key differentiators to emphasize:**
1. "Single application" - Everything in one place
2. "Security built-in" - Not bolt-on
3. "AI-assisted" - But human-controlled
4. "Complete visibility" - From idea to production
5. "Enterprise-ready" - Scalable and compliant

---

## 🚨 Backup Procedures

### If Pipeline Fails
- Click on failed job
- Say: "Perfect opportunity to show our debugging tools"
- Show job logs and retry capability

### If MR Has Conflicts
- Use MR #19 as backup (clean security fix)

### If Security Scan Hangs
- Navigate to Security Dashboard
- Show existing vulnerabilities and trends

### If Board Is Empty
- Create quick issue: "Demo: Implement OAuth provider"
- Show real-time board updates

---

## 📊 Key Statistics to Mention

- **21** issues tracked
- **5** active merge requests
- **70%** code coverage
- **6** security scanning tools
- **3** microservices orchestrated
- **1-hour** artifact retention

---

## ❓ Anticipated Q&A

**Q: "How long to set this up?"**
> "With Components, it's minutes not days. The security scanning you see here can be added with just 4 lines of YAML."

**Q: "What about compliance?"**
> "Full audit trail, approval rules, and security policies. We can export compliance reports for any standard."

**Q: "Integration with existing tools?"**
> "Open API, webhooks, and native integrations with Jira, Slack, Teams, and more."

**Q: "How does the AI know what to fix?"**
> "Trained on millions of vulnerability patterns and fixes. Always provides explanation and never auto-merges."

---

## 🎯 Post-Demo Actions

1. **Immediate**:
   - Share project link in chat
   - Offer guest access for exploration

2. **Within 1 hour**:
   - Send follow-up email with:
     - Project link: https://gitlab.com/gl-demo-ultimate-fsieverding/devsecops-demo/devsecops-app
     - Recording (if available)
     - This runbook

3. **Within 24 hours**:
   - Schedule deep-dive sessions
   - Share trial access information

---

## 💡 Pro Tips

- Start with excitement about solving real problems
- Click deliberately, pause on impressive visuals
- Use participant names when answering questions
- If something is slow, say "processing security scans"
- End strong with the Security Dashboard

---

**Remember:** This is a live production demo - everything shown is real and working!

---

*Last updated: September 2025 | Demo maintained by: Falko Sieverding*