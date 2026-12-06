# Owner-only repository settings and release publication

These settings are not asserted to be enabled. Review them in GitHub Settings as the owner.

- Protect main using an appropriate ruleset: prohibit force pushes and branch deletion; require passing CI and pull requests once a working CI baseline exists. Select reviewer requirements that do not lock out a solo maintainer.
- Enable available Dependabot alerts and security updates, secret scanning, push protection and private vulnerability reporting.
- Require least-privilege Actions tokens, review third-party actions and pin immutable revisions. Never expose secrets to untrusted pull requests.
- Enable account two-factor authentication; use scoped credentials and rotate exposed keys.
- Do not add real signing keys to the repository. Configure signing outside the source tree with appropriate access controls.
- Review licenses and generate a complete SBOM from the actual distribution.

## First release

After reviewing the legacy installer and validation evidence, the owner may create a draft prerelease using a distinct tag such as v0.1.0-alpha-legacy. Attach the actual .run and SHA256SUMS.txt from legacy/tkinter-alpha/packages/. State that this is the old Tkinter prototype, not PySide6 or Pro. Do not claim cross-platform verification. Publish only after the applicable release gate and owner approval.

The current PySide6 release is blocked by missing source and tests. See RELEASE_CHECKLIST.md. No release is created by these documents.
