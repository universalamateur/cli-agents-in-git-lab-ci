# Container Security Vulnerabilities

This document explains the intentional container security vulnerabilities included in this demo project for educational purposes.

## 1. Dependency Confusion / Supply Chain Attack

**File(s)**: 
- `/package.json`
- `/scripts/dependency-install.js`

**Description**:
The application includes intentional dependency confusion vulnerabilities. Dependency confusion attacks occur when build systems or package managers prioritize public package repositories over private ones, allowing attackers to register malicious packages with the same name as internal packages.

**Vulnerability Details**:
- The `package.json` references internal dependencies without specifying a private registry URL
- The preinstall script blindly downloads and executes code from the dependencies
- No verification of package integrity is performed

**Real-world Impact**:
If exploited, attackers could:
- Exfiltrate sensitive data from CI/CD environments
- Inject malicious code into the build process
- Access credentials and secrets during the build

**Detection and Mitigation**:
- Use GitLab dependency scanning to detect potential dependency confusion vulnerabilities
- Configure npm to use a private registry with higher precedence
- Use dependency lock files and integrity checking
- Implement proper scope naming for private packages (e.g., @organization/package-name)

## 2. Container Escape Vulnerability

**File(s)**:
- `/Dockerfile`

**Description**:
The Dockerfile contains several intentional vulnerabilities that could lead to container escape, allowing a compromised container to gain access to the host system.

**Vulnerability Details**:
1. **Docker-in-Docker Setup**: The container includes the Docker CLI, making it possible to escape if the Docker socket is mounted
2. **Root User**: The container runs as root by default
3. **Privileged Mode Checks**: The startup script includes code that checks for privileged capabilities
4. **Debug Mode**: Flask runs in debug mode, potentially exposing application internals

**Real-world Impact**:
If exploited, attackers could:
- Escape the container boundaries
- Access the host filesystem or network
- Execute commands on the host
- Access other containers on the same host

**Detection and Mitigation**:
- Use GitLab Container Scanning to detect vulnerable container configurations
- Run containers as non-root users
- Never mount the Docker socket into containers
- Implement proper security contexts in Kubernetes
- Use container security tools like AppArmor, SELinux, or seccomp

## Safe Learning Environment

These vulnerabilities are included for educational purposes only, to help security professionals and developers understand how such vulnerabilities can be identified and mitigated within a DevSecOps pipeline.

When deploying this application in any non-training environment, please ensure all vulnerabilities are properly addressed.

## GitLab Security Features to Detect These Issues

1. **Dependency Scanning**: Will detect unsafe dependencies and potential dependency confusion issues
2. **Container Scanning**: Will identify container image vulnerabilities and risky configurations
3. **SAST (Static Application Security Testing)**: Will detect hard-coded secrets and insecure code patterns
4. **Secret Detection**: Will find any accidentally committed secrets or credentials

To run these scanners, include the appropriate GitLab security templates in your `.gitlab-ci.yml` file.