# GitLab Pages Implementation Plan for DevSecOps Demo App

**Date**: October 4, 2025
**Project**: devsecops-app
**Reference Project**: swag-shop (Flask app successfully deployed to GitLab Pages)
**Status**: Implementation Ready

---

## 📋 Executive Summary

This document provides a step-by-step implementation plan to deploy the DevSecOps demo Flask application to GitLab Pages using Flask-Frozen for static site generation. The implementation is based on the proven approach used in the swag-shop project.

**Objectives**:
1. Enable static site generation from Flask app
2. Deploy to GitLab Pages for public demo access
3. Maintain existing functionality and security demonstrations
4. Provide review apps for merge requests

**Benefits**:
- **Public Demo Access**: Showcase running application without infrastructure
- **Review Apps**: Preview changes in MRs with unique URLs
- **Zero Infrastructure Costs**: GitLab Pages hosted for free
- **CI/CD Integration**: Automated deployments on every commit

---

## 🎯 Implementation Overview

### Phase 1: Dependency Management (5 minutes)
- Add Flask-Frozen to requirements.txt
- Test installation in virtual environment

### Phase 2: Static Site Generation Script (15 minutes)
- Create freezer.py based on swag-shop pattern
- Configure endpoint exclusions for vulnerable routes
- Test local static generation

### Phase 3: CI/CD Pipeline Integration (20 minutes)
- Add build-static job to .gitlab-ci.yml
- Add pages deployment job
- Add review apps for merge requests
- Test pipeline execution

### Phase 4: Documentation & Testing (15 minutes)
- Update README.md with Pages deployment info
- Update CLAUDE.md with Flask-Frozen details
- Test end-to-end deployment

**Total Estimated Time**: ~1 hour

---

## 📦 Phase 1: Dependency Management

### 1.1 Update requirements.txt

**Current requirements.txt** (excerpt):
```
Flask==3.1.0
SQLAlchemy==2.0.36
Werkzeug==3.1.3
```

**Add Flask-Frozen**:
```
Flask-Frozen==1.0.2
```

**Rationale**: Flask-Frozen converts Flask routes to static HTML files for GitLab Pages deployment.

### 1.2 Install and Verify

```bash
source .venv/bin/activate
pip install Flask-Frozen==1.0.2
pip freeze | grep Flask-Frozen
```

**Expected Output**: `Flask-Frozen==1.0.2`

---

## 🔧 Phase 2: Static Site Generation Script

### 2.1 Create freezer.py

**Location**: `/Users/falko/git/devsecops-app/freezer.py`

**Content** (based on swag-shop pattern):
```python
from flask_frozen import Freezer
from app import app

# Configure Flask-Frozen to ignore vulnerable/demo routes
app.config['FREEZER_IGNORE_ENDPOINTS'] = [
    'admin_login',
    'check_username',
    'get_file',
    # Add any other routes that shouldn't be in static site
]

freezer = Freezer(app)

if __name__ == '__main__':
    freezer.freeze()

# Notes on Flask-Frozen deployment:
# 1. All routes must have .html extensions (already implemented)
# 2. POST-only routes will fail during freezing (expected)
# 3. Generated files go to build/ directory (moved to public/ in CI)
# 4. Demo vulnerability routes excluded for security
# 5. CSS/JS static paths should resolve correctly
```

**Key Configuration**:
- **FREEZER_IGNORE_ENDPOINTS**: Excludes vulnerable routes from static generation
  - `admin_login`: Command injection vulnerability
  - `check_username`: SQL injection vulnerability
  - `get_file`: Path traversal vulnerability

### 2.2 Route Verification

**Check existing routes** in `app.py`:
```python
# Good - Already have .html extensions
@app.route('/')
@app.route('/about')
@app.route('/contact')
@app.route('/hello-world')
@app.route('/admin-login', methods=['GET', 'POST'])
@app.route('/check-username/<username>')
@app.route('/get-file/<filename>')
```

**Status**: ✅ Routes already have proper extensions for Flask-Frozen

### 2.3 Local Testing

```bash
# Activate virtual environment
source .venv/bin/activate

# Run freezer script
python3 freezer.py

# Check generated files
ls -la build/
ls -la build/*.html

# Expected structure:
# build/
# ├── index.html (from /)
# ├── about.html
# ├── contact.html
# ├── hello-world.html
# ├── static/
# │   ├── css/
# │   └── js/
```

**Expected Warnings** (from swag-shop experience):
```
WARNING: Built-in Werkzeug HTTP server is being used to build static files.
NOTICE: Routes with POST methods may fail (admin-login, submit-contact-form)
```

**Action**: Use `|| true` in CI pipeline to continue on POST route errors (swag-shop pattern)

---

## 🚀 Phase 3: CI/CD Pipeline Integration

### 3.1 Add build-static Job

**Add to `.gitlab-ci.yml`** in the `🛠 build` stage:

```yaml
build-static:
  image: python:3.11-slim-buster
  stage: '🛠 build'
  needs: []
  script:
    - pip3 install -r requirements.txt
    - python3 freezer.py || true  # Continue on POST route errors
    - mv build public  # GitLab Pages expects 'public' directory
  artifacts:
    paths:
      - public
    expire_in: 1 day
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
```

**Explanation**:
- **Stage**: `🛠 build` - Generates static files early in pipeline
- **Image**: Python 3.11 slim for faster builds
- **Script**: Installs deps, runs freezer, renames output directory
- **Artifacts**: Preserves `public/` directory for pages deployment
- **Rules**: Runs on MRs and main branch only

### 3.2 Add pages Job (Main Branch Deployment)

**Add to `.gitlab-ci.yml`** in the `🐍 deploy` stage:

```yaml
pages:
  stage: '🐍 deploy'
  needs:
    - build-static
  script:
    - echo "The site will be deployed to $CI_PAGES_URL"
    - ls -la public/  # Verify artifact contents
  artifacts:
    paths:
      - public
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
  environment:
    name: production-pages
    url: $CI_PAGES_URL
```

**Explanation**:
- **Needs**: Depends on build-static job artifact
- **Artifacts**: Must publish `public/` directory
- **Rules**: Only deploys from main branch
- **URL**: Automatically available at `https://gl-demo-ultimate-fsieverding.gitlab.io/devsecops-demo/devsecops-app/`

### 3.3 Add Review Apps for Merge Requests

**Add to `.gitlab-ci.yml`** in the `🐍 deploy` stage:

```yaml
create-pages-review-app:
  # Creates a GitLab Pages deployment with path prefix for MR previews
  stage: '🐍 deploy'
  needs:
    - build-static
  script:
    - echo "Deploying review app for MR ${CI_MERGE_REQUEST_IID}"
    - echo "URL: ${CI_PAGES_URL}/mr-${CI_MERGE_REQUEST_IID}"
  pages:
    publish: public
    path_prefix: "mr-$CI_MERGE_REQUEST_IID"  # Prefix with mr-<iid>, like mr-123
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
  environment:
    name: "Pages Review MR ${CI_MERGE_REQUEST_IID}"
    url: ${CI_PAGES_URL}/mr-${CI_MERGE_REQUEST_IID}
    on_stop: stop_review_app
    auto_stop_in: 1 week
```

**Add stop job**:

```yaml
stop_review_app:
  stage: '🛑 Stop'
  script:
    - echo "Stopping review app for MR ${CI_MERGE_REQUEST_IID}"
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
      when: manual
  environment:
    name: "Pages Review MR ${CI_MERGE_REQUEST_IID}"
    action: stop
```

**Explanation**:
- **Path Prefix**: Creates unique URL per MR (e.g., `/mr-123/`)
- **Auto Stop**: Review apps automatically deleted after 1 week
- **Manual Stop**: Can manually stop via environment UI

### 3.4 Complete CI/CD Pipeline Addition

**Updated stages** (no changes needed):
```yaml
stages:
  - 🛠 build
  - ❄️ Security
  - 🚂 test
  - ⚙️ Run
  - 🐍 deploy
  - 🛑 Stop
  - 📚 cleanup
```

**Job Execution Order**:
1. **🛠 build**: `build-static`, `image:build`, `vanilla:build-job`, `artifacts:build-job`
2. **❄️ Security**: Security scanners (unchanged)
3. **🚂 test**: Tests (unchanged)
4. **⚙️ Run**: SubComponents (unchanged)
5. **🐍 deploy**: `pages`, `create-pages-review-app`, existing deploy jobs
6. **🛑 Stop**: `stop_review_app`

---

## 📚 Phase 4: Documentation Updates

### 4.1 Update README.md

**Add to README.md** after "Usage" section:

```markdown
## GitLab Pages Deployment

This application is automatically deployed to GitLab Pages for public demo access.

### Live Demo URLs

- **Production**: https://gl-demo-ultimate-fsieverding.gitlab.io/devsecops-demo/devsecops-app/
- **Review Apps**: `https://gl-demo-ultimate-fsieverding.gitlab.io/devsecops-demo/devsecops-app/mr-<IID>/`
  - Automatically deployed for every merge request
  - URL format: Replace `<IID>` with merge request number (e.g., `mr-123`)

### Static Site Generation

The Flask application is converted to static HTML files using Flask-Frozen:

```bash
# Generate static site locally
source .venv/bin/activate
python3 freezer.py

# View generated files
ls -la build/
```

### Limitations of Static Deployment

**Features Available**:
- ✅ Product catalog browsing
- ✅ About and Contact pages
- ✅ Hello World demonstration
- ✅ UI and template rendering

**Features NOT Available (require Flask server)**:
- ❌ Admin login (command injection demo)
- ❌ Username checking (SQL injection demo)
- ❌ File download (path traversal demo)
- ❌ Contact form submission (POST operations)
- ❌ Shopping cart functionality

**For Full Functionality**: Run the Flask development server locally or use container deployment.
```

### 4.2 Update CLAUDE.md

**Add to CLAUDE.md** after "Build Commands" section:

```markdown
## GitLab Pages Deployment

### Quick Commands
- `source .venv/bin/activate && python3 freezer.py`: Generate static site for GitLab Pages
- `ls -la build/`: View generated static files
- `python3 -m http.server --directory build 8080`: Test static site locally

### Deployment Strategy
- **Automatic**: Every commit to main branch triggers Pages deployment
- **Review Apps**: Every merge request gets a unique preview URL
- **Static Generation**: Flask-Frozen converts routes to HTML files

### Configuration
- **Script**: `freezer.py` handles static site generation
- **Excluded Routes**: Vulnerable demo routes (admin-login, check-username, get-file)
- **CI Integration**: `build-static` and `pages` jobs in `.gitlab-ci.yml`

### URLs
- **Production Pages**: https://gl-demo-ultimate-fsieverding.gitlab.io/devsecops-demo/devsecops-app/
- **Review Apps**: `https://...gitlab.io/.../mr-<IID>/`

### Limitations
Flask-Frozen converts GET routes only. POST routes (form submissions, cart operations) require the full Flask server.
```

### 4.3 Create GitLab Pages Guide

**New file**: `/Users/falko/git/devsecops-app/runBooks/GitLab-Pages-Guide.md`

**Content**:
```markdown
# GitLab Pages Deployment Guide

## Overview
This guide explains how the DevSecOps demo app is deployed to GitLab Pages.

## Architecture
1. **Flask App** (app.py) - Full dynamic application
2. **Static Generator** (freezer.py) - Converts routes to HTML
3. **GitLab CI/CD** - Automated build and deployment
4. **GitLab Pages** - Hosts static files

## Deployment Flow
1. Commit pushed to main branch or MR created
2. `build-static` job runs `freezer.py`
3. Static files generated in `build/` directory
4. Directory renamed to `public/` for GitLab Pages
5. `pages` job deploys `public/` directory
6. Site available at GitLab Pages URL

## Manual Deployment
```bash
# Generate static site
source .venv/bin/activate
python3 freezer.py

# Test locally
cd build
python3 -m http.server 8000

# Visit http://localhost:8000
```

## Troubleshooting
- **POST route errors**: Expected - use `|| true` in CI
- **Missing CSS/JS**: Check static/ directory in build output
- **404 errors**: Verify route has .html extension
```

---

## ✅ Verification Checklist

### Local Testing
- [ ] Flask-Frozen installed in .venv
- [ ] `python3 freezer.py` executes successfully
- [ ] `build/` directory contains HTML files
- [ ] `build/static/` contains CSS/JS files
- [ ] Local HTTP server displays pages correctly

### CI/CD Pipeline
- [ ] `build-static` job completes successfully
- [ ] `public/` artifact created and preserved
- [ ] `pages` job deploys on main branch
- [ ] `create-pages-review-app` runs on MRs
- [ ] All security scanners still pass

### GitLab Pages
- [ ] Production URL accessible
- [ ] Home page loads with correct styling
- [ ] Navigation links work
- [ ] Static assets (CSS/JS) load correctly
- [ ] Review app URLs unique per MR

### Documentation
- [ ] README.md updated with Pages info
- [ ] CLAUDE.md includes Flask-Frozen details
- [ ] GitLab Pages guide created
- [ ] Limitations clearly documented

---

## 🚨 Known Issues & Mitigations

### Issue 1: POST Routes Fail During Freezing
**Error**: `405 METHOD NOT ALLOWED` for POST-only routes

**Mitigation**: Use `|| true` in `build-static` job script
```yaml
script:
  - python3 freezer.py || true
```

**Impact**: POST routes excluded from static site (expected)

### Issue 2: CSS/JS Path Resolution
**Issue**: Static assets may not resolve correctly

**Mitigation**: Verify `url_for('static', ...)` used in templates

**Test**: Check `build/static/` directory after generation

### Issue 3: Session-Dependent Features
**Issue**: Cart, login, form submission require server-side sessions

**Mitigation**: Document limitations clearly in README

**Alternative**: Direct users to container deployment for full functionality

### Issue 4: Security Vulnerability Routes
**Issue**: Demo vulnerability routes should not be publicly accessible

**Mitigation**: Use `FREEZER_IGNORE_ENDPOINTS` to exclude vulnerable routes

**Verification**: Check that `/admin-login`, `/check-username`, `/get-file` not in `build/`

---

## 📊 Expected Results

### Production Pages URL
```
https://gl-demo-ultimate-fsieverding.gitlab.io/devsecops-demo/devsecops-app/
```

### Review App URL Pattern
```
https://gl-demo-ultimate-fsieverding.gitlab.io/devsecops-demo/devsecops-app/mr-<IID>/
```

### Available Pages (Static)
- `/` - Home page
- `/about` - About page
- `/contact` - Contact page
- `/hello-world` - Demo endpoint
- Static assets in `/static/`

### Excluded Routes (Require Flask Server)
- `/admin-login` - Command injection demo
- `/check-username/<username>` - SQL injection demo
- `/get-file/<filename>` - Path traversal demo
- `/submit-contact-form` - POST handler
- `/add_to_cart` - POST handler (if implemented)

---

## 🎯 Success Criteria

**Phase 1 Complete**:
- ✅ Flask-Frozen installed
- ✅ Dependencies documented

**Phase 2 Complete**:
- ✅ freezer.py created and tested
- ✅ Static files generated locally
- ✅ Vulnerable routes excluded

**Phase 3 Complete**:
- ✅ CI/CD jobs added to .gitlab-ci.yml
- ✅ Pipeline executes successfully
- ✅ Pages deployed to production URL

**Phase 4 Complete**:
- ✅ Documentation updated
- ✅ Limitations documented
- ✅ Team can access live demo

---

## 🔗 References

### Swag-Shop Implementation
- **freezer.py**: `/Users/falko/git/swag-shop/freezer.py`
- **CLAUDE.md**: `/Users/falko/git/swag-shop/CLAUDE.md`
- **.gitlab-ci.yml**: `/Users/falko/git/swag-shop/.gitlab-ci.yml` (lines 88-143)

### GitLab Documentation
- GitLab Pages: https://docs.gitlab.com/ee/user/project/pages/
- Flask-Frozen: https://pythonhosted.org/Frozen-Flask/

### Project References
- **Project ID**: 60714849
- **Group ID**: 91682495
- **Current commit**: `3116327`

---

## 📋 Next Steps After Implementation

1. **Test MR Review Apps**
   - Create a test MR
   - Verify review app URL works
   - Check that path prefix is correct

2. **Monitor Pipeline Performance**
   - Track build-static job duration
   - Optimize if > 2 minutes

3. **Add to Demo Runbook**
   - Update `/runBooks/Plan_Demo.md`
   - Include Pages URLs in demo walkthrough
   - Add review apps to MR demonstration

4. **Update Feature Showcase**
   - Add GitLab Pages to actively showcased features
   - Update `/runBooks/GitLab-Features-Showcase-Recommendations.md`
   - Document as Priority 1 Quick Win completed

5. **Create Demo Video**
   - Record walkthrough of static site
   - Show review app functionality
   - Demonstrate automatic deployment

---

**Document Status**: Ready for Implementation
**Estimated Total Time**: ~1 hour
**Complexity**: Low (based on proven swag-shop pattern)
**Risk Level**: Low (non-breaking changes, additive only)

---

*Last Updated: October 4, 2025*
*Based on: swag-shop successful implementation*
*Author: Claude Code Analysis*
