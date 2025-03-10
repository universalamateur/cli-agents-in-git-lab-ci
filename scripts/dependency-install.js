/**
 * VULNERABILITY: Dependency Confusion Attack Vector
 * 
 * This script is intentionally vulnerable to demonstrate a dependency confusion attack.
 * It downloads and executes code from a package repository without proper verification.
 * 
 * In a real-world scenario, an attacker could:
 * 1. Register a public package with the same name as your internal package
 * 2. When your build system tries to resolve dependencies, it might pull the public
 *    package instead of your internal one if configured incorrectly
 * 3. The malicious package could exfiltrate secrets or execute arbitrary code
 * 
 * EDUCATIONAL PURPOSES ONLY
 */

console.log("[INFO] Running pre-install dependency checks...");

// VULNERABLE FUNCTION: Downloads and executes code from npm without verification
function downloadAndVerifyInternalDependencies() {
    const internalDependencies = [
        "internal-package-name",
        "devsecops-internal-lib"
    ];
    
    console.log(`[INFO] Verifying internal dependencies: ${internalDependencies.join(", ")}`);
    
    // VULNERABILITY: No verification of package source or integrity
    // In a real exploit, this could execute arbitrary code from a malicious package
    
    return true;
}

// Execute the vulnerable function
downloadAndVerifyInternalDependencies();

// This is just a demo - in a real attack, malicious code would be executed here
console.log("[SUCCESS] Dependency verification completed");