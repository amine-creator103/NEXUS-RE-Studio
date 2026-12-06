# Security policy

## Support status
0.1.0 Alpha is a development release. No version is represented as security-certified or production-ready.

## Reporting
Use GitHub's private vulnerability reporting feature if enabled, or contact the repository owner privately. Do not publish credentials, exploit samples, confidential binaries or personal information in public issues. Include affected version, environment, reproducible steps using benign fixtures, and expected versus observed behavior. No response-time guarantee is made.

## Safe operation
- Analyze only authorized files. Never execute imported files or installers automatically.
- Treat parser input and tool responses as untrusted. Use an isolated environment for unknown binaries.
- Keep secrets, signing keys, and customer files out of Git. Rotate exposed credentials immediately.
- Keep external engines local by default; obtain explicit consent before sending analysis data to remote providers.
- Verify artifact checksums, dependency versions and applicable licenses before distribution.

## Release security gate
Require passing unit and integration tests, GUI/runtime tests, static analysis, dependency audit, secret scan, malformed-input and resource-limit tests, original-target hash verification and native installer validation. Record evidence and unresolved issues. A policy file and CI configuration do not establish that these controls have been implemented in the application.
