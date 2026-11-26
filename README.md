# CLI Agents in GitLab CI/CD - POC

![Project logo](./logo.png)

[Lead repository on GitLab](https://gitlab.com/universalamateur1/cli-agents-in-git-lab-ci)

[![Pipeline Status](https://gitlab.com/gl-demo-ultimate-fsieverding/cli-agents-in-git-lab-ci/badges/main/pipeline.svg)](https://gitlab.com/gl-demo-ultimate-fsieverding/cli-agents-in-git-lab-ci/-/pipelines)

## 🎥 Demo Video

**Watch the complete walkthrough:** [Kilocode CLI as GitLab Duo Third-Party Agent](https://www.youtube.com/watch?v=aq2yOdkcMDc)

This video demonstrates both integration patterns, comprehensive permission model, timeout optimizations, and production-ready configurations. It extends the official [GitLab Third-Party Agent Documentation](https://docs.gitlab.com/user/duo_agent_platform/agents/third_party/) with real-world implementation patterns.

**Key Topics Covered:**

- ✅ CI/CD Pipeline Integration (automated security analysis)
- ✅ GitLab Duo Flow Agent (@mention triggers)
- ✅ Production permission model (53 allowed, 55 denied glab commands)
- ✅ Timeout optimization strategies (1-2 hours → 5-10 minutes)
- ✅ Complete authentication and service account setup

**Author**: Falko Sieverding | GitLab Solutions Architect

---

## Project Goal

This project demonstrates **two distinct POC implementations** of Kilocode CLI as an autonomous agent in GitLab:

1. **POC #1: CI/CD Pipeline Integration** - Automated security analysis on every pipeline run
2. **POC #2: GitLab Duo Flow Agent** - On-demand AI assistance via @kilocode mentions in issues/MRs

Both implementations showcase Kilocode as a third-party CLI agent that can autonomously interact with GitLab using comprehensive glab CLI permissions

## Current Status - Iteration 1.5

**Status**: Both POCs operational and optimized - Ready for production testing

### What's Working ✅

**POC #1:** CI/CD Pipeline Integration

- Security scanning and analysis pipeline complete
- Kilocode analyzes SAST + Dependency scanning reports
- Optimized from 1-hour timeout → 5-10 minute execution
- HTML report artifacts generated successfully
- Comprehensive glab permissions implemented (53 allowed, 55 denied)

**POC #2:** GitLab Duo Flow Agent

- Configuration complete and syntax validated
- Optimized from 2-hour timeout → <10 minute execution
- glab CLI integration with authentication
- Ready for testing via @kilocode mentions
- Same comprehensive glab permissions as CI/CD

### Recent Optimizations (Oct-Nov 2025)

- **Prompt simplification**: Reduced AI reasoning complexity to prevent timeouts
- **Timeout protection**: Command-level and job-level timeouts added
- **Permission model**: Comprehensive glab command allowlist/denylist implemented
- **Security hardening**: Deny all destructive operations, allow read-only + note posting
- **Documentation**: Complete technical documentation for both POCs

### What We're NOT Doing Yet

- Auto-fixing vulnerabilities (Iteration 2)
- Creating merge requests (Iteration 2)
- Git push operations (Iteration 2)

## Architecture

### POC #1: CI/CD Pipeline (Automated)

```text
┌─────────────────────────────────────┐
│  Security Scanning Jobs (test)      │
│  - gitlab-advanced-sast              │
│  - gemnasium-dependency-scanning     │
└────────┬────────────────────────────┘
         │ produces artifacts:
         │ - gl-sast-report.json
         │ - gl-dependency-scanning-report.json
         ▼
┌─────────────────────────────────────┐
│ kilocode:analyse-vulnerability      │
│                                     │
│ 1. Install Dependencies             │
│    - System: git, jq, curl, bash    │
│    - Kilocode CLI (npm global)      │
│    - glab CLI (wakemeops)           │
│                                     │
│ 2. Configure Tools                  │
│    - Kilocode: API token + model    │
│    - glab: GITLAB_TOKEN_CLAUDE      │
│                                     │
│ 3. Debug & Verify Reports           │
│    - List all artifacts             │
│    - Show file sizes                │
│    - Display content preview        │
│    - Count vulnerabilities          │
│                                     │
│ 4. Invoke Kilocode AI               │
│    - Autonomous mode (--auto)       │
│    - Simple prompt (1 line)         │
│    - Analyze security reports       │
│    - Generate HTML report           │
│    - Save as pipeline artifact      │
│                                     │
│ Timeout: 45 min (job) + 10 min (cmd)│
└─────────────────────────────────────┘
```

### POC #2: GitLab Duo Flow Agent (On-Demand)

```text
┌─────────────────────────────────────┐
│  User mentions @kilocode in         │
│  issue or merge request comment     │
└────────┬────────────────────────────┘
         │ triggers Flow workload
         │ with AI_FLOW_* variables
         ▼
┌─────────────────────────────────────┐
│ GitLab Duo Flow: kilocode.yaml      │
│                                     │
│ 1. Install Dependencies             │
│    - System: git, curl, wget, gpg   │
│    - Kilocode CLI (npm global)      │
│    - glab CLI (wakemeops)           │
│                                     │
│ 2. Configure Tools                  │
│    - Kilocode: API token + model    │
│    - glab: GITLAB_TOKEN_KILOCODE    │
│                                     │
│ 3. Debug Flow Context               │
│    - Display AI_FLOW_CONTEXT        │
│    - Display AI_FLOW_EVENT          │
│    - Display AI_FLOW_INPUT          │
│    - Verify glab authentication     │
│                                     │
│ 4. Invoke Kilocode AI               │
│    - Autonomous mode (--auto)       │
│    - Multi-line prompt with context │
│    - Execute requested task         │
│    - Use glab CLI for GitLab data   │
│    - Post results as note/comment   │
│                                     │
│ Timeout: 10 min (command wrapper)   │
└─────────────────────────────────────┘
```

## Pipeline Configuration

### Stages

1. **test**: Security scanning (gitlab-advanced-sast, dependency-scanning)
2. **agent**: Kilocode AI analysis

### Security Scanners Enabled

- **gitlab-advanced-sast**: Static application security testing
- **gemnasium-dependency-scanning**: Dependency vulnerability scanning
- **semgrep-sast**: Disabled (explicitly excluded)

### Key Job: `kilocode:analyse-vulnerability`

**Image**: `node:25-slim` (Debian-based)

**Dependencies**:

- System packages: git, jq, curl, bash, wget, gpg
- Kilocode CLI: Installed via npm
- glab CLI: Installed via wakemeops repository

**Kilocode Configuration** (Updated Nov 1, 2025):

```json
{
  "version": "1.0.0",
  "mode": "code",
  "provider": "default",
  "providers": [{
    "id": "default",
    "provider": "kilocode",
    "kilocodeToken": "${KILOCODE_API_TOKEN}",
    "kilocodeModel": "x-ai/grok-code-fast-1"
  }],
  "autoApproval": {
    "enabled": true,
    "read": { "enabled": true, "outside": true },
    "write": { "enabled": true, "outside": false, "protected": false },
    "execute": {
      "enabled": true,
      "allowed": [
        "cat", "grep", "find", "ls", "pwd",
        "git status", "git diff", "git log", "git add",
        "python3", "pip3", "npm", "pytest",
        "glab api", "glab auth status",
        "glab ci list", "glab ci get", "glab ci status", "glab ci view", "glab ci trace", "glab ci lint", "glab ci run",
        "glab incident list", "glab incident view", "glab incident note",
        "glab issue list", "glab issue view", "glab issue board", "glab issue note",
        "glab mr list", "glab mr view", "glab mr diff", "glab mr issues", "glab mr approvers", "glab mr note",
        "glab repo view", "glab repo list", "glab repo contributors", "glab repo search",
        "glab release list", "glab release view", "glab release download",
        "glab variable list", "glab variable get",
        "glab version"
        /* ... 53 commands total */
      ],
      "denied": [
        "rm -rf", "sudo", "curl | bash",
        "git push", "git commit", "git reset --hard",
        "glab auth login", "glab auth logout", "glab auth configure-docker",
        "glab ci delete", "glab ci cancel",
        "glab issue create", "glab issue close", "glab issue delete",
        "glab mr create", "glab mr merge", "glab mr close", "glab mr delete",
        "glab repo create", "glab repo delete", "glab repo fork",
        "glab token create", "glab token revoke", "glab token rotate",
        "glab variable set", "glab variable delete"
        /* ... 55 commands total */
      ]
    }
  }
}
```

**Security Philosophy**:

- **Allow**: Read-only operations (observability), note posting (feedback loop), pipeline triggering (automation)
- **Deny**: All destructive operations, security-sensitive operations, repository modifications
- **read.outside: true**: Allows reading system files, logs, and artifacts outside project directory
- **53 allowed commands**: Comprehensive read-only access to GitLab via glab CLI
- **55 denied commands**: Blocks all operations that could damage the system or compromise security

**Output Artifacts**:

- `KiloCode_report.html`: HTML-formatted security analysis report

## Two POC Implementations Explained

### POC #1: CI/CD Pipeline Integration

**File**: `.gitlab-ci.yml` (job: `kilocode:analyse-vulnerability`)

**Purpose**: Automated security analysis on every pipeline run

**How it works**:

1. Triggered automatically by GitLab workflow rules (MR, tag, protected branch)
2. Security scanners run first (gitlab-advanced-sast, gemnasium-dependency-scanning)
3. Kilocode analyzes the resulting JSON reports
4. Generates HTML report saved as pipeline artifact

**Use cases**:

- Continuous security monitoring
- Compliance reporting
- Automated vulnerability assessment
- Zero-touch analysis on every code change

**Output**: `KiloCode_report.html` artifact (downloadable from pipeline)

### POC #2: GitLab Duo Flow Agent

**File**: `.gitlab/duo/flows/kilocode.yaml`

**Purpose**: On-demand AI assistance for GitLab operations

**How it works**:

1. User mentions `@kilocode` in an issue or merge request comment
2. GitLab triggers the Flow workload with context (AI_FLOW_CONTEXT, AI_FLOW_INPUT, AI_FLOW_EVENT)
3. Kilocode executes the requested task using glab CLI
4. Posts results back as a note/comment in the issue/MR

**Use cases**:

- Interactive issue/MR analysis
- On-demand security investigation
- GitLab operation assistance (list issues, view MRs, etc.)
- Ad-hoc queries and investigations

**Output**: Posted as comment/note in the issue/MR discussion

### When to Use Which POC

| Scenario | Use POC #1 (CI/CD) | Use POC #2 (Flow) |
|----------|-------------------|-------------------|
| **Automatic analysis on every commit** | ✅ Yes | ❌ No |
| **On-demand investigation** | ❌ No | ✅ Yes |
| **Generate compliance reports** | ✅ Yes | ❌ No |
| **Interactive Q&A about GitLab items** | ❌ No | ✅ Yes |
| **Artifact files needed** | ✅ Yes | ❌ No |
| **Discussion thread visibility** | ❌ No | ✅ Yes |

## Required CI/CD Variables

Set these in **GitLab Project Settings → CI/CD → Variables**:

| Variable | Description | Used By | Type | Masked | Protected |
|----------|-------------|---------|------|--------|-----------|
| `KILOCODE_API_TOKEN` | Kilocode API authentication token | Both POCs | Variable | Yes | Yes |
| `GITLAB_TOKEN_CLAUDE` | GitLab Personal Access Token for glab CLI | POC #1 (CI/CD) | Variable | Yes | Yes |
| `GITLAB_TOKEN_KILOCODE` | GitLab Personal Access Token for glab CLI | POC #2 (Flow) | Variable | Yes | Yes |
| `GITLAB_HOST` | GitLab instance hostname (optional, defaults to gitlab.com) | Both POCs | Variable | No | No |

**Note**: Two separate GitLab tokens are used to distinguish between CI/CD pipeline operations and Flow agent operations, enabling separate permission scopes and audit trails if needed.

## Iteration Philosophy

Iterate fast. Prove basics first. Build incrementally.

### Iteration 1 (Current)

**Goal**: Prove basic integration and analysis works

**Status**:

- Pipeline infrastructure: Complete
- Tool installation: Working
- Authentication: Working
- Report analysis: Working
- Debug logging: Enhanced
- Artifact generation: Added

**Challenges**:

- Current codebase has 0 vulnerabilities in reports
- Testing with dependency scanning to find real issues
- Verifying Kilocode can provide meaningful analysis

### Iteration 2 (Next)

- Have Kilocode propose specific vulnerability fixes
- Test proposed fixes don't break functionality
- Save fixes as separate artifacts for review

### Iteration 3 (Future)

- Auto-create feature branches with fixes
- Auto-create merge requests
- Add security review checklists

## How to Test

### POC #1: CI/CD Pipeline Testing

1. **Trigger pipeline**: Push code or create merge request
2. **Wait for test stage**: Security scanners complete (1-2 minutes)
3. **Check agent stage**: Kilocode analysis job runs (5-10 minutes expected)
4. **Review outputs**:
   - **Job log**: Detailed debug information with 9 sections
   - **Pipeline artifacts**: Download `KiloCode_report.html` from Browse button
5. **Verify**: Check that HTML report contains vulnerability analysis

**Expected behavior**:

- Job completes in 5-10 minutes (timeout at 45 minutes)
- HTML report artifact generated successfully
- No permission errors in logs

### POC #2: GitLab Duo Flow Agent Testing

- **Create or open an issue/MR** in the project
- **Mention the agent**: Add a comment with `@kilocode` followed by your request

```text
  @kilocode list all open issues

  @kilocode summarize this merge request

  @kilocode show the latest pipeline status

  @kilocode list recent commits on main branch
```

- **Wait for response**: Agent processes request (<10 minutes expected)
- **Review output**: Agent posts analysis/summary back as a note in the same discussion
- **Check job logs** (optional): View detailed execution at Project → CI/CD → Jobs (look for Flow workload jobs)

**Expected behavior**:

- Agent completes in <10 minutes (timeout at 10 minutes)
- Response posted as comment/note in the issue/MR
- No permission errors in logs
- glab commands execute successfully

## Project Structure

```text
.
├── .gitlab-ci.yml                      # Pipeline configuration
├── .gitlab/duo/                        # GitLab Duo Agent configurations
│   ├── flows/kilocode.yaml             # Kilocode agent flow (for @kilocode mentions)
│   ├── flows/claude.yaml               # Claude agent flow
│   ├── chat-rules.md                   # Chat behavior rules
│   └── mcp.json                        # MCP server configuration
├── README.md                           # This file
├── app.py                              # Demo Flask application
├── requirements.txt                    # Python dependencies
├── Dockerfile                          # Container configuration
└── LICENSE                             # Project license
```

## Debug Information

The Kilocode job includes extensive debug logging:

1. **File listing**: Shows all downloaded artifacts
2. **Report verification**: Checks for security report files
3. **Content preview**: Displays first 500 bytes of each report
4. **Vulnerability counts**: Summarizes findings by severity
5. **Configuration verification**: Confirms tool setup

## Success Criteria

**Iteration 1 is successful when**:

- Pipeline runs without errors
- Security scanners produce valid JSON reports
- Kilocode CLI authenticates successfully
- Kilocode reads and analyzes report files
- HTML report artifact is generated
- Job log shows clear debug output

## Links

**Project Resources**:

- **Demo Video**: [Watch on YouTube](https://www.youtube.com/watch?v=aq2yOdkcMDc)
- **Repository**: [GitLab Project](https://gitlab.com/gl-demo-ultimate-fsieverding/cli-agents-in-git-lab-ci)
- **Pipeline**: [View Pipelines](https://gitlab.com/gl-demo-ultimate-fsieverding/cli-agents-in-git-lab-ci/-/pipelines)
- **Reference Documentation**: [THIRD_PARTY_AGENT_REFERENCE.md](THIRD_PARTY_AGENT_REFERENCE.md)

**GitLab Documentation**:

- **Third-Party Agents**: [Official Guide](https://docs.gitlab.com/user/duo_agent_platform/agents/third_party/)
- **GitLab Duo Agent Platform**: [Platform Overview](https://docs.gitlab.com/user/duo_agent_platform/)
- **SAST**: [Documentation](https://docs.gitlab.com/ee/user/application_security/sast/)
- **Dependency Scanning**: [Documentation](https://docs.gitlab.com/ee/user/application_security/dependency_scanning/)

**External Tools**:

- **Kilocode**: [kilocode.ai](https://kilocode.ai)
- **glab CLI**: [GitLab CLI Repository](https://gitlab.com/gitlab-org/cli)

---

**Last Updated**: 2025-11-01
**Current Iteration**: 1.5 - Dual POC Implementation Complete
**Status**: Both POCs operational and optimized - Production reference implementation with demo video
**Philosophy**: Iterate fast. Prove basics. Build incrementally. Keep prompts simple.
