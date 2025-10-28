# CLI Agents in GitLab CI/CD - POC

[![Pipeline Status](https://gitlab.com/gl-demo-ultimate-fsieverding/cli-agents-in-git-lab-ci/badges/main/pipeline.svg)](https://gitlab.com/gl-demo-ultimate-fsieverding/cli-agents-in-git-lab-ci/-/pipelines)

## Project Goal

Prove that **Kilocode CLI** can be used as an autonomous agent in GitLab CI/CD pipelines to analyze security findings from GitLab security scanners.

## Current Status - Iteration 1

**Status**: Testing - Basic integration proven, enhancing coverage

### What We've Proven

- Kilocode CLI can be installed and configured in GitLab CI/CD
- Kilocode can authenticate and run in autonomous mode
- Kilocode can read and analyze security artifacts
- glab CLI integration works for GitLab API access

### Current Focus

- Testing with multiple security scanners (SAST + Dependency Scanning)
- Debugging artifact generation and content
- Generating HTML reports as pipeline artifacts

### What We're NOT Doing Yet

- Auto-fixing vulnerabilities (Iteration 2)
- Creating merge requests (Iteration 2)
- Git push operations (Iteration 2)

## Architecture

```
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
│    - glab: GitLab authentication    │
│                                     │
│ 3. Debug & Verify Reports           │
│    - List all artifacts             │
│    - Show file sizes                │
│    - Display content preview        │
│    - Count vulnerabilities          │
│                                     │
│ 4. Invoke Kilocode AI               │
│    - Autonomous mode (--auto)       │
│    - Analyze both reports           │
│    - Generate HTML report           │
│    - Save as pipeline artifact      │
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

**Kilocode Configuration**:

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
    "read": { "enabled": true, "outside": false },
    "write": { "enabled": true, "outside": false, "protected": false },
    "execute": {
      "enabled": true,
      "allowed": ["git status", "git diff", "git add", "cat", "grep", "find", "ls", "pwd", "python3", "pip3", "npm", "pytest"],
      "denied": ["rm -rf", "sudo", "git push", "curl | bash"]
    }
  }
}
```

**Output Artifacts**:

- `KiloCode_report.html`: HTML-formatted security analysis report

## Required CI/CD Variables

Set these in **GitLab Project Settings → CI/CD → Variables**:

| Variable | Description | Type | Masked | Protected |
|----------|-------------|------|--------|-----------|
| `KILOCODE_API_TOKEN` | Kilocode API authentication token | Variable | Yes | Yes |
| `GITLAB_TOKEN_CLAUDE` | GitLab Personal Access Token for glab CLI | Variable | Yes | Yes |
| `GITLAB_HOST` | GitLab instance hostname (optional, defaults to gitlab.com) | Variable | No | No |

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

1. **Trigger pipeline**: Push code or create merge request
2. **Wait for test stage**: Security scanners complete (1-2 minutes)
3. **Check agent stage**: Kilocode analysis job runs (1-2 minutes)
4. **Review outputs**:
   - Job log: Detailed debug information and analysis
   - Pipeline artifacts: Download `KiloCode_report.html`

## Project Structure

```
.
├── .gitlab-ci.yml              # Pipeline configuration
├── .gitlab/duo/                # GitLab Duo Agent configurations
│   ├── flows/kilocode.yaml     # Kilocode agent flow (for @kilocode mentions)
│   ├── flows/claude.yaml       # Claude agent flow
│   ├── chat-rules.md           # Chat behavior rules
│   └── mcp.json                # MCP server configuration
├── README.md                   # This file
├── CLAUDE.md                   # Internal technical documentation
├── app.py                      # Demo Flask application
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Container configuration
└── LICENSE                     # Project license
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

- **Pipeline**: [View Pipelines](https://gitlab.com/gl-demo-ultimate-fsieverding/cli-agents-in-git-lab-ci/-/pipelines)
- **Kilocode**: [kilocode.ai](https://kilocode.ai)
- **GitLab SAST**: [SAST Documentation](https://docs.gitlab.com/ee/user/application_security/sast/)
- **GitLab Dependency Scanning**: [Dependency Scanning Documentation](https://docs.gitlab.com/ee/user/application_security/dependency_scanning/)

---

**Last Updated**: 2025-10-28
**Current Iteration**: 1 - Basic Integration with Enhanced Debug Logging
**Philosophy**: Iterate fast. Prove basics. Build incrementally.
