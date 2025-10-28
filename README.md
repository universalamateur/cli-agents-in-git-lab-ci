# CLI Agents in GitLab CI/CD - POC

[![Pipeline Status](https://gitlab.com/gl-demo-ultimate-fsieverding/cli-agents-in-git-lab-ci/badges/main/pipeline.svg)](https://gitlab.com/gl-demo-ultimate-fsieverding/cli-agents-in-git-lab-ci/-/pipelines)

## 🎯 Project Goal

Prove that **Kilocode CLI** can be used as an autonomous agent in GitLab CI/CD pipelines to analyze security findings from GitLab Advanced SAST.

## 📊 Current Status - Iteration 1

**Status**: 🧪 **Testing** - Proving basic integration works

### What We're Proving

✅ **Can install Kilocode CLI in GitLab CI/CD**
✅ **Can configure Kilocode for autonomous mode**
✅ **Can read GitLab SAST artifacts** (`gl-sast-report.json`)
✅ **Can invoke Kilocode to analyze security data**

### What We're NOT Doing Yet

❌ Auto-fixing vulnerabilities (Iteration 2)
❌ Creating merge requests (Iteration 2)
❌ Git operations (Iteration 2)

## 🏗️ Architecture

```
┌─────────────────┐
│  SAST Jobs      │  ← GitLab Advanced SAST
│  - semgrep-sast │
│  - gitlab-sast  │
└────────┬────────┘
         │ produces gl-sast-report.json
         ▼
┌─────────────────────────────┐
│ kilocode:auto-fix-vulnerability │
│                             │
│ 1. Install Dependencies     │
│    - git, jq, curl, bash    │
│    - Kilocode CLI (npm)     │
│    - glab CLI               │
│                             │
│ 2. Configure Tools          │
│    - Kilocode config.json   │
│    - glab authentication    │
│                             │
│ 3. Read SAST Report         │
│    - Verify file exists     │
│    - Count vulnerabilities  │
│                             │
│ 4. Invoke Kilocode          │
│    - Autonomous mode        │
│    - Summarize findings     │
│    - Output to job log      │
└─────────────────────────────┘
```

## 🚀 Pipeline Configuration

### Stages

1. **test**: SAST scanning (semgrep-sast, gitlab-advanced-sast)
2. **agent**: Kilocode analysis

### Key Job: `kilocode:auto-fix-vulnerability`

**Image**: `node:25-slim` (Debian-based)

**Dependencies Installed**:
- System: git, jq, curl, bash (via apt-get)
- Kilocode CLI (via npm)
- glab CLI (via wakemeops)

**Configuration**:
```json
{
  "version": "1.0.0",
  "mode": "code",
  "provider": "kilocode",
  "autoApproval": {
    "enabled": true,
    "read": { "enabled": true, "outside": false },
    "write": { "enabled": true, "outside": false },
    "execute": {
      "allowed": ["git status", "git diff", "cat", "grep", "find", "ls"],
      "denied": ["rm -rf", "sudo", "git push"]
    }
  }
}
```

**Action**: Kilocode reads `gl-sast-report.json` and provides a summary grouped by severity.

## 📋 Required Variables

Set these in **GitLab CI/CD Settings → Variables**:

| Variable | Description | Masked | Protected |
|----------|-------------|--------|-----------|
| `KILOCODE_API_TOKEN` | Kilocode API token | ✅ | ✅ |
| `GITLAB_PAT` | GitLab Personal Access Token (for glab) | ✅ | ✅ |

## 🧪 Iteration Philosophy

**Iterate, iterate, iterate!** 🚀

### Iteration 1 (Current)
- ✅ Prove Kilocode can be installed
- ✅ Prove Kilocode can read SAST data
- ✅ Prove Kilocode can analyze findings
- 📊 **Output**: Summary in job log

### Iteration 2 (Next)
- 🔜 Have Kilocode propose fixes
- 🔜 Save fixes as artifacts
- 🔜 Test fixes don't break things

### Iteration 3 (Future)
- ⏳ Auto-create branches
- ⏳ Auto-create merge requests
- ⏳ Add review checklists

## 🔍 How to Test

1. **Push code** to trigger pipeline
2. **Wait for SAST jobs** to complete (test stage)
3. **Check `kilocode:auto-fix-vulnerability` job** (agent stage)
4. **Read job log** for Kilocode's analysis

## 📁 Project Structure

```
.
├── .gitlab-ci.yml              # Pipeline with SAST + Kilocode
├── README.md                   # This file
├── POC-ITERATION-1.md          # Detailed iteration notes
├── app.py                      # Demo Flask app (has vulnerabilities)
├── requirements.txt            # Python dependencies
└── test/                       # Test files
```

## 🛠️ Local Testing

You can't fully test Kilocode locally without the API token, but you can:

```bash
# Check if SAST report exists
ls -la gl-sast-report.json

# Parse vulnerability count
jq '.vulnerabilities | length' gl-sast-report.json

# List vulnerabilities by severity
jq '.vulnerabilities | group_by(.severity)' gl-sast-report.json
```

## 📖 Documentation

- **[POC-ITERATION-1.md](POC-ITERATION-1.md)**: Detailed iteration 1 notes
- **[.gitlab-ci.yml](.gitlab-ci.yml)**: Complete pipeline configuration

## ❓ Troubleshooting

See troubleshooting section below (after pipeline check).

## 🎉 Success Criteria

**Iteration 1 is successful when:**

- ✅ Pipeline runs without errors
- ✅ SAST jobs produce `gl-sast-report.json`
- ✅ Kilocode CLI installs successfully
- ✅ Kilocode reads the SAST report
- ✅ Kilocode provides vulnerability summary
- ✅ Job log shows clear output

## 🔗 Links

- **Pipeline**: [View Pipelines](https://gitlab.com/gl-demo-ultimate-fsieverding/cli-agents-in-git-lab-ci/-/pipelines)
- **Kilocode**: [kilocode.ai](https://kilocode.ai)
- **GitLab SAST**: [SAST Documentation](https://docs.gitlab.com/ee/user/application_security/sast/)

---

**Last Updated**: 2025-10-28
**Current Iteration**: 1 - Basic Integration
**Philosophy**: Keep it simple. Iterate fast. 🚀
