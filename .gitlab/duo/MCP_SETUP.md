# MCP (Model Context Protocol) Configuration

This document explains how to securely configure MCP servers for the DevSecOps App without exposing sensitive tokens in version control.

## Quick Start

1. **Activate the environment with automatic .env loading:**
   ```bash
   source activate.sh
   ```
   This script will:
   - Create and activate the Python virtual environment
   - Load environment variables from `.env`
   - Show which MCP services are configured

2. **Configure your tokens:**
   ```bash
   cp .env.example .env
   # Edit .env and add your actual tokens
   ```

## Architecture

The MCP configuration uses environment variables instead of hardcoded tokens:

```
┌─────────────────┐
│   activate.sh   │ ─── Loads ──→ ┌──────────┐
└─────────────────┘               │  .env    │
                                  └──────────┘
                                        ↓
                                  Environment
                                   Variables
                                        ↓
┌─────────────────┐               ┌──────────┐
│  mcp.json       │ ← References ─│  Docker  │
└─────────────────┘               └──────────┘
```

## Files Overview

### `.env` (Not in Git)
Contains your actual tokens and secrets:
```bash
SONARQUBE_TOKEN=your-actual-token-here
SONARQUBE_ORG=devsecops-demo-1
GITLAB_TOKEN=your-gitlab-token
```

### `.env.example` (In Git)
Template file showing required environment variables without sensitive data.

### `activate.sh`
Convenience script that:
- Activates Python virtual environment
- Loads environment variables from `.env`
- Shows configuration status

### `mcp_wrapper.py`
Python wrapper for starting MCP servers with loaded environment variables.

### `.gitlab/duo/mcp.json`
MCP configuration file that references environment variables (no hardcoded tokens).

## Security Best Practices

1. **Never commit `.env` file** - It's in `.gitignore`
2. **Use `.env.example` as template** - Shows structure without secrets
3. **Rotate tokens regularly** - Update `.env` when tokens change
4. **Use minimal permissions** - Create tokens with only necessary access

## Manual Setup (Alternative)

If you prefer manual setup without the convenience scripts:

1. **Create virtual environment:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Export environment variables:**
   ```bash
   export SONARQUBE_TOKEN="your-token"
   export SONARQUBE_ORG="your-org"
   ```

3. **Run MCP servers:**
   ```bash
   docker run -i --rm \
     -e SONARQUBE_TOKEN \
     -e SONARQUBE_ORG \
     mcp/sonarqube
   ```

## Troubleshooting

### Environment variables not loading
- Check `.env` file exists and has correct format
- Ensure no spaces around `=` in `.env` file
- Try `source activate.sh` instead of `./activate.sh`

### Docker not seeing environment variables
- Verify variables are exported: `echo $SONARQUBE_TOKEN`
- Check Docker has `-e` flags for each variable
- Use `docker run --env-file .env` as alternative

### MCP server connection issues
- Verify tokens are valid and not expired
- Check network connectivity to services
- Review Docker logs for detailed errors

## Integration with GitLab CI/CD

For CI/CD pipelines, add tokens as GitLab CI/CD variables:

1. Go to Project → Settings → CI/CD → Variables
2. Add variables (masked and protected):
   - `SONARQUBE_TOKEN`
   - `SONARQUBE_ORG`
   - `GITLAB_TOKEN`

3. Reference in `.gitlab-ci.yml`:
   ```yaml
   sonarqube-scan:
     script:
       - docker run -e SONARQUBE_TOKEN=$SONARQUBE_TOKEN ...
   ```

## Additional Security Measures

### Using macOS Keychain (Optional)
Store tokens in Keychain for extra security:
```bash
# Store token
security add-generic-password \
  -a "sonarqube" \
  -s "SONARQUBE_TOKEN" \
  -w "your-token"

# Retrieve in script
export SONARQUBE_TOKEN=$(security find-generic-password \
  -a "sonarqube" \
  -s "SONARQUBE_TOKEN" \
  -w)
```

### Using 1Password CLI (Optional)
If using 1Password:
```bash
# In .env
SONARQUBE_TOKEN=op://vault/sonarqube/token

# Load with 1Password
eval $(op inject -i .env)
```

## Support

For issues or questions about MCP configuration, check:
- [MCP Documentation](https://github.com/anthropics/mcp)
- [GitLab Duo Documentation](https://docs.gitlab.com/ee/user/gitlab_duo/)
- [SonarQube Docker Documentation](https://docs.sonarqube.org/latest/setup/install-server/)
