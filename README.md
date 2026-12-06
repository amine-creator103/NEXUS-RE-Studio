# NEXUS RE Studio

> **Development status:** The current PySide6 application source, tests and installers have not yet been supplied. This public repository contains preparation documents and a separately archived, working Tkinter prototype. They are not the same application.

## Archived Tkinter Free Alpha 0.1.0

- [Source code and documentation](legacy/tkinter-alpha/)
- [Linux installer (.run)](legacy/tkinter-alpha/packages/NEXUS-legacy-tkinter-0.1.0-alpha-linux.run)
- [SHA-256 checksums](legacy/tkinter-alpha/packages/SHA256SUMS.txt)
- [Installation and validation notes](legacy/tkinter-alpha/packages/README.md)
- [Unit and GUI smoke test results](legacy/tkinter-alpha/TEST_REPORT.txt)

This archived prototype provides read-only ELF/PE metadata inspection, hex previews, ASCII strings, ZIP listing and optional objdump disassembly. It does not provide a decompiler, Ghidra/REA integration, AI, project database or Pro edition. Seven unit tests and a Linux GUI smoke test passed. It is not production-ready and should not be used for untrusted binaries outside an isolated environment. Windows and macOS native builds have been configured and their validation is in progress; neither platform is yet verified.

## Current PySide6 development target

The supplied project metadata describes a desktop workbench for local ELF and PE static analysis, with format identification, image metadata, disassembly, strings, hex navigation and SQLite project storage. These capabilities are not independently verified here. The root pyproject.toml is retained for that newer application; it cannot build the archived Tkinter source.

## Licensing and security

Copyright © 2026 Amine Elouali. All rights reserved. Third-party components retain their own licenses.

See [Copyright](COPYRIGHT.txt), [proprietary rights notice](LICENSE.txt), [Security policy](SECURITY.md), [dependency notices](THIRD_PARTY_NOTICES.txt), [draft release notes](RELEASE_NOTES.md) and [release checklist](RELEASE_CHECKLIST.md).

Public repository visibility does not grant an open-source license. Full application source, CI, security and installer validation are required before production distribution. A draft legacy prerelease exists; no public GitHub Release has been published.

## Project development and maintenance

- [Roadmap and quality gates](ROADMAP.md)
- [Verified and planned capabilities](docs/CAPABILITIES.md)
- [Changelog](CHANGELOG.md)
- [Threat model](docs/THREAT_MODEL.md)
- [Contribution policy](CONTRIBUTING.md)
- [Draft privacy notice](PRIVACY_POLICY.md) and [draft EULA](EULA.txt)
- [Repository protection and release steps](docs/REPOSITORY_ADMIN.md)
- [Linux CI for archived prototype](.github/workflows/legacy-validation.yml) — newly added; check Actions for actual results. The current PySide6 CI remains a proposal until its source and tests are supplied.

## Native development packages

- [Windows and macOS build infrastructure](legacy/tkinter-alpha/packaging/README.md)
- [Native build and validation workflow](https://github.com/amine-creator103/NEXUS-RE-Studio/actions/runs/47623703562)
- [Release management](https://github.com/amine-creator103/NEXUS-RE-Studio/releases)

Windows x64 portable ZIP and Setup.exe, and macOS Intel/Apple Silicon app ZIP, DMG and PKG are build targets, not yet verified downloads. The draft-only workflow must pass before attaching these assets. Native packages are development builds without production signing/notarization approval. See [security review](docs/LEGACY_SECURITY_REVIEW.md).
